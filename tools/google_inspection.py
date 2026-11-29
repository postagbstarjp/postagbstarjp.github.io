"""Read Search Console index state and write weekly reports outside Git."""

import argparse
from collections import Counter
import csv
from datetime import datetime
from hashlib import sha256
from html import escape
from io import BytesIO, StringIO
import json
import re
from time import sleep
import sys
from urllib.parse import quote, urlsplit

from audit_io import private_path, request
from site_publish import SITE, SITE_ZONE, read_sitemap, write_generated

ENDPOINT = "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect"
GSC = "https://www.googleapis.com/webmasters/v3/sites/"
SUPPLEMENT = "/research/athenapp-mhd-experiments/"
SCOPE = "https://www.googleapis.com/auth/webmasters.readonly"
FIELDS = (
    "verdict", "coverageState", "lastCrawlTime", "crawledAs", "pageFetchState",
    "robotsTxtState", "indexingState", "userCanonical", "googleCanonical", "referringUrls", "sitemap",
)
LABELS = {
    "indexed": "インデックス登録済み",
    "crawled": "クロール済み・未登録",
    "discovered": "発見済み・未クロール",
    "unknown_to_google": "Google が認識していない",
    "canonical": "canonical 不一致",
    "excluded": "その他の除外・問題",
    "inconclusive": "判定不能・API 取得失敗",
}


def now():
    return datetime.now(SITE_ZONE)


def canonical_status(url, result):
    if not result:
        return "api_unavailable"
    canonicals = []
    for key in ("userCanonical", "googleCanonical"):
        value = result.get(key)
        if isinstance(value, str) and value.startswith(("https://", "http://")):
            try:
                if urlsplit(value).hostname:
                    canonicals.append(value)
            except ValueError:
                continue
    if any(value != url for value in canonicals):
        return "mismatch"
    return {0: "missing", 1: "partial", 2: "match_confirmed"}[len(canonicals)]


def classify(url, result):
    canonical = canonical_status(url, result)
    if not result:
        return "inconclusive", None, None, canonical
    coverage = result.get("coverageState")
    coverage = coverage if isinstance(coverage, str) else ""
    coverage = coverage.casefold().replace("–", "-").replace("—", "-").replace("’", "'")
    coverage = " ".join(coverage.split())
    verdict = result.get("verdict")
    invalid = verdict in {"FAIL", "NEUTRAL"}
    google = result.get("googleCanonical")

    recognized, indexed = None, None
    if verdict == "PASS":
        recognized, indexed = True, not (google and google != url)
    elif invalid:
        indexed = False
        if coverage in {"url is unknown to google", "unknown to google"}:
            recognized = False
        elif (coverage in {"crawled - currently not indexed", "discovered - currently not indexed"}
              or any(result.get(field) for field in ("lastCrawlTime", "referringUrls", "sitemap", "googleCanonical"))):
            recognized = True
    if canonical == "mismatch":
        state = "canonical"
    elif indexed:
        state = "indexed"
    elif invalid and recognized is False:
        state = "unknown_to_google"
    elif invalid and coverage == "crawled - currently not indexed":
        state = "crawled"
    elif invalid and coverage == "discovered - currently not indexed":
        state = "discovered"
    elif invalid and coverage:
        state = "excluded"
    else:
        state = "inconclusive"
    return state, recognized, indexed, canonical


def production_sitemap():
    status, headers, body = request(SITE + "/sitemap.xml")
    if status != 200 or headers.get_content_type() not in {"application/xml", "text/xml"}:
        raise ValueError("Public sitemap must return HTTP 200 and XML")
    return BytesIO(body)


def authorized_inspector(credential_file):
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import AuthorizedSession

    credentials = Credentials.from_authorized_user_file(str(credential_file), scopes=[SCOPE])
    session = AuthorizedSession(credentials, max_refresh_attempts=0)

    def retrieve(method, url, **kwargs):
        try:
            with session.request(method, url, timeout=20, allow_redirects=False, **kwargs) as response:
                status = response.status_code
                try:
                    data = response.json()
                except ValueError:
                    data = None
                if status != 200:
                    error = data.get("error", {}) if isinstance(data, dict) else {}
                    code = error.get("status") if isinstance(error, dict) else None
                    if not isinstance(code, str) or not re.fullmatch(r"[A-Z_]{1,50}", code):
                        code = None
                    # Error bodies can include provider authentication diagnostics.
                    return status, None, f"HTTP {status}" + (f" {code}" if code else "")
                return status, data, None if data is not None else "invalid_json"
        except Exception as exc:
            # Exception strings can include OAuth request details.
            return None, None, type(exc).__name__

    def inspect(url):
        sleep(0.25)
        return retrieve("POST", ENDPOINT, json={
            "inspectionUrl": url, "siteUrl": SITE + "/", "languageCode": "en-US",
        })

    def sitemap_status():
        base = GSC + quote(SITE + "/", safe="")
        results = {}
        for label, endpoint in (
            ("property", base),
            ("sitemap.xml", base + "/sitemaps/" + quote(SITE + "/sitemap.xml", safe="")),
            ("sitemap.txt", base + "/sitemaps/" + quote(SITE + "/sitemap.txt", safe="")),
        ):
            status, data, error = retrieve("GET", endpoint)
            results[label] = {"http_status": status, "raw_response": data, "error": error}
            if status in {401, 429} or (label == "property" and status in {403, None}):
                break
        return results

    return inspect, sitemap_status, session.close


def inspect_urls(paths, inspect):
    rows = []
    halted, server_errors = None, 0
    for path in paths:
        url = SITE + path
        if halted:
            status, raw, error = None, None, f"skipped_after_{halted}"
        else:
            status, raw, error = inspect(url)
            server_errors = server_errors + 1 if status is None or status >= 500 else 0
            if status in {401, 403, 429}:
                halted = status
            elif server_errors >= 3:
                halted = "repeated_transport_or_server_errors"
        inspection = raw.get("inspectionResult", {}) if status == 200 and not error and isinstance(raw, dict) else {}
        result = inspection.get("indexStatusResult") if isinstance(inspection, dict) else None
        if not isinstance(result, dict):
            result = {}
        if not result and not error:
            error = "missing_indexStatusResult"
        state, recognized, indexed, canonical = classify(url, result)
        rows.append({
            "url": url, "checked_at": now().isoformat(), "http_status": status,
            "api_success": status == 200 and not error, "error": error, "state": state,
            "recognized": recognized, "indexed": indexed, "canonical_status": canonical,
            "canonical_mismatch": {"mismatch": True, "match_confirmed": False}.get(canonical),
            "missing_fields": [name for name in FIELDS if name not in result or result[name] is None],
            **{name: result.get(name) for name in FIELDS}, "raw_response": raw,
        })
    return rows


def summary(rows):
    return {
        "total": len(rows),
        "api_success": sum(row["api_success"] for row in rows),
        "recognized": sum(row["recognized"] is True for row in rows),
        "recognition_unknown": sum(row["recognized"] is None for row in rows),
        "known_unrecognized": sum(row["recognized"] is False for row in rows),
        "indexed": sum(row["indexed"] is True for row in rows),
        "not_indexed": sum(row["indexed"] is False for row in rows),
        "index_status_unknown": sum(row["indexed"] is None for row in rows),
        "api_unavailable": sum(not row["api_success"] for row in rows),
        "recognition_unknown_in_successful_api": sum(row["api_success"] and row["recognized"] is None for row in rows),
        **{
            "canonical_" + state: sum(row["canonical_status"] == state for row in rows)
            for state in ("match_confirmed", "mismatch", "partial", "missing", "api_unavailable")
        },
        "states": dict(Counter(row["state"] for row in rows)),
    }


def changes(rows, previous):
    before = {row["url"]: row for row in previous}
    after = {row["url"]: row for row in rows}
    keys = ("state", "indexed", "recognized", "canonical_status", "googleCanonical", "userCanonical")
    return {
        "added": sorted(after.keys() - before.keys()), "removed": sorted(before.keys() - after.keys()),
        "changed": [{"url": url, "before": {k: before[url].get(k) for k in keys},
                     "after": {k: after[url].get(k) for k in keys}}
                    for url in sorted(before.keys() & after.keys())
                    if any(before[url].get(k) != after[url].get(k) for k in keys)],
    }


def render(report, history):
    rows, metrics = report["rows"], report["metrics"]
    extra = report.get("supplemental", [])
    keys = list(rows[0].keys() - {"raw_response"})
    keys = ["url"] + sorted(k for k in keys if k != "url")
    csv_output = StringIO()
    writer = csv.DictWriter(csv_output, fieldnames=keys, lineterminator="\n")
    writer.writeheader()
    for row in rows + extra:
        cells = {key: row[key] for key in keys}
        for key, value in cells.items():
            if isinstance(value, list):
                cells[key] = json.dumps(value, ensure_ascii=False)
            elif isinstance(value, str) and value.lstrip().startswith(("=", "+", "-", "@")):
                cells[key] = "'" + value
        writer.writerow(cells)
    log = []
    for point in history:
        counts = point["metrics"]
        total = counts["total"]
        log.append(
            f'{point["period"]} | {counts["api_success"]}/{total} | '
            f'{counts["recognized"]}/{total} ({counts["recognized"] / total:.1%}) | '
            f'{counts["indexed"]}/{total} ({counts["indexed"] / total:.1%}) | '
            + " · ".join(f'{label} {counts["states"].get(key, 0)}' for key, label in LABELS.items())
        )
    heading = "URL Inspection 監査（模擬）" if report["mode"] == "fixture" else "URL Inspection 監査"
    delta = report["changes"]
    change_line = ("初回のため比較なし。" if delta is None else
                   f'追加 {len(delta["added"])} 件、除去 {len(delta["removed"])} 件、状態等の変化 {len(delta["changed"])} 件。')
    details = "\n".join(f"- {key} {value}/{metrics['total']}" for key, value in metrics.items() if isinstance(value, int))
    md = (
        f"# {heading}\n\n{report['checked_at']}\n\n"
        f"{details}\n\n{change_line}\n\n"
        "| 期間 | API 成功 | 認識確認 | 登録 | 分類別件数 |\n|---|---|---|---|---|\n"
        + "\n".join(f"| {line} |" for line in log) + "\n\n"
        "1 URL を 1 件として、全対象 URL を共通の分母に使用。状態の変化には取得失敗への遷移を含む。\n"
    )
    body = []
    for row in rows + extra:
        visible = {k: v for k, v in row.items() if k not in {"raw_response", "url", "state"}}
        detail = json.dumps(visible, ensure_ascii=False, indent=2)
        body.append(f'<details><summary>{escape(row["url"])} · {LABELS[row["state"]]}</summary>'
                    f'<pre>{escape(detail)}</pre></details>')
    if extra:
        md += "\n## サイトマップ集計外の個別調査\n\n" + "\n".join(
            f'- {row["url"]} · {LABELS[row["state"]]}' for row in extra
        ) + "\n"
    if report.get("sitemap_status"):
        md += "\nXML・TXT の Search Console 応答とプロパティ権限は audit.json の sitemap_status に保存。\n"
    page = (
        '<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width">'
        '<meta name="robots" content="noindex"><title>URL Inspection 監査</title>'
        '<style>body{font:1rem/1.65 system-ui,sans-serif;max-width:68rem;margin:2rem auto;padding:0 1rem}'
        'pre{white-space:pre-wrap;overflow-wrap:anywhere}summary{overflow-wrap:anywhere}</style>'
        f'<main><h1>{heading}</h1><pre>{escape(md)}</pre>{"".join(body)}</main></html>\n'
    )
    return {
        "audit.json": json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        "audit.csv": csv_output.getvalue(),
        "report.html": page, "report.md": md,
        "history.json": json.dumps(history, ensure_ascii=False, indent=2) + "\n",
    }


def weekly(out, mode, paths, inspect, started, *, supplemental=(), sitemap_status=None, sitemap_hash=None):
    year, week, _ = started.isocalendar()
    period = f"{year}-W{week:02}"
    out.mkdir(parents=True, exist_ok=True)
    target = out / f"{mode}-{period}"
    if target.exists():
        return None
    lock = out / f".{mode}-{period}.running"
    try:
        lock.mkdir()
    except FileExistsError:
        if target.exists():
            return None
        raise ValueError("Audit is running or its interrupted run needs review") from None
    finished = False
    try:
        if target.exists():
            finished = True
            return None
        previous = [
            json.loads(file.read_text(encoding="utf-8"))
            for file in sorted(out.glob(f"{mode}-????-W??/audit.json"))
            if file.parent.name < target.name
        ]
        inspected = inspect_urls(list(paths) + list(supplemental), inspect)
        rows, extras = inspected[:len(paths)], inspected[len(paths):]
        for row in rows:
            row["scope"] = "sitemap"
        for row in extras:
            row["scope"] = "supplemental"
        metrics = summary(rows)
        report = {"mode": mode, "site": SITE + "/", "period": period, "checked_at": started.isoformat(),
                  "metrics": metrics, "changes": changes(rows, previous[-1]["rows"]) if previous else None,
                  "rows": rows, "supplemental": extras, "sitemap_sha256": sitemap_hash}
        statuses = {row["http_status"] for row in inspected}
        if sitemap_status and not statuses.intersection({401, 429}) and statuses != {None}:
            report["sitemap_status"] = sitemap_status()
        history = [{k: snapshot[k] for k in ("period", "metrics")} for snapshot in previous + [report]]
        for name, value in render(report, history).items():
            write_generated(lock / name, value.encode("utf-8"))
        lock.rename(target)
        finished = True
        return report
    finally:
        if finished and lock.exists():
            lock.rmdir()


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--output", required=True, help="Private directory outside Git")
    mode = cli.add_mutually_exclusive_group(required=True)
    mode.add_argument("--credentials", help="Existing approved read-only ADC credential file, outside Git")
    mode.add_argument("--fixture", help="Private JSON fixture keyed by canonical URL")
    cli.add_argument("--sitemap", help="Fixture XML only. Live audits fetch the published sitemap.")
    cli.add_argument("--pre-release-sha256", help="Run a separate baseline for the exact published 78-URL sitemap")
    args = cli.parse_args()
    if args.pre_release_sha256 and (args.fixture or not re.fullmatch(r"[A-Fa-f0-9]{64}", args.pre_release_sha256)):
        cli.error("--pre-release-sha256 requires live credentials and a SHA-256")
    close = None
    try:
        out = private_path(args.output)
        started = now()
        if bool(args.fixture) != bool(args.sitemap):
            cli.error("--sitemap is required for --fixture and forbidden for live audits")
        mode_name = "fixture" if args.fixture else "baseline" if args.pre_release_sha256 else "live"
        supplement, sitemap_status, sitemap_hash = (), None, None
        year, week, _ = started.isocalendar()
        if (out / f"{mode_name}-{year}-W{week:02}").is_dir():
            print("Weekly report already exists; no inspection requests sent.")
            return 0
        if args.fixture:
            payload = json.loads(private_path(args.fixture).read_text(encoding="utf-8"))

            def inspect(url):
                return payload.get(url, [None, None, "fixture_missing_url"])

            paths = read_sitemap(args.sitemap)
        else:
            credentials = private_path(args.credentials)
            if not credentials.is_file():
                raise ValueError("Approved credential file not found")
            wire = production_sitemap().getvalue()
            sitemap_hash = sha256(wire).hexdigest()
            paths = read_sitemap(BytesIO(wire))
            if args.pre_release_sha256:
                if sitemap_hash != args.pre_release_sha256.lower() or len(paths) != 78 or SUPPLEMENT in paths:
                    raise ValueError("Published sitemap changed since the recorded baseline")
                supplement = (SUPPLEMENT,)
            if len(paths) > 2000:
                raise ValueError("Published sitemap exceeds the documented daily per-site quota")
            inspect, sitemap_status, close = authorized_inspector(credentials)
        report = weekly(out, mode_name, paths, inspect, started, supplemental=supplement,
                        sitemap_status=sitemap_status, sitemap_hash=sitemap_hash)
        if report is None:
            print("Weekly report already exists; no inspection requests sent.")
            return 0
        counts = report["metrics"]
        print(f'{mode_name} {report["period"]}: {counts["api_success"]}/{counts["total"]} API results')
        return 0 if counts["api_success"] == counts["total"] and all(
            row["api_success"] for row in report["supplemental"]
        ) else 1
    except Exception as exc:
        print(f"Audit stopped: {type(exc).__name__}. Check sitemap, authentication and private output.", file=sys.stderr)
        return 1
    finally:
        if close is not None:
            close()


if __name__ == "__main__":
    sys.exit(main())
