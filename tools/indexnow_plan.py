"""Capture deployed IndexNow candidates and verify them by GET. No live submission."""

import argparse
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from hashlib import sha256
from html.parser import HTMLParser
from io import BytesIO
import json
import re
import sqlite3
import subprocess
import sys
from urllib.parse import quote, unquote, urljoin, urlsplit
import xml.etree.ElementTree as ET

from audit_io import private_path
from pages_deploy import XML_MIME, git_blob, site_get, verify_bytes, verify_deployment
from site_publish import HEAD_MARKER, HOME_MARKER, ROOT, SITE, Page, read_sitemap, source_path, without_block

ENDPOINT = "https://api.indexnow.org/indexnow"
HOST = urlsplit(SITE).netloc
MAX_BATCH = 10
MAX_ATTEMPTS = 3
FORMAT = 1


def digest(value):
    return sha256(value).hexdigest()


def as_json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


class Content(HTMLParser):
    def __init__(self, source, path):
        super().__init__()
        self.base = SITE + path
        self.main = False
        self.ignored = None
        self.events = []
        self.assets = []
        self.schema = []
        self.schema_text = None
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "main":
            self.main = True
        if tag in {"script", "style"}:
            self.ignored = tag
            if tag == "script" and a.get("type") == "application/ld+json":
                self.schema_text = []
        if not self.main or self.ignored:
            return
        if tag in {"p", "li", "h1", "h2", "h3", "h4", "td", "th", "br"}:
            self.events.append((tag, ""))
        if tag == "a" and a.get("href"):
            self.events.append(("link", urljoin(self.base, a["href"])))
        for attr in {"img": ("src",), "video": ("src", "poster"), "source": ("src",)}.get(tag, ()):
            if not a.get(attr):
                continue
            url = urlsplit(urljoin(self.base, a[attr]))
            self.events.append((attr, url.geturl()))
            if url.scheme == "https" and url.netloc == HOST:
                self.assets.append(unquote(url.path.lstrip("/")))

    def handle_endtag(self, tag):
        if tag == "main":
            self.main = False
        if tag == self.ignored:
            self.ignored = None
            if self.schema_text is not None:
                self.schema.append(json.loads("".join(self.schema_text)))
                self.schema_text = None

    def handle_data(self, data):
        if self.schema_text is not None:
            self.schema_text.append(data)
        if self.main and not self.ignored:
            value = " ".join(data.split())
            if value:
                if self.events and self.events[-1][0] == "text":
                    name, previous = self.events[-1]
                    self.events[-1] = (name, previous + " " + value)
                else:
                    self.events.append(("text", value))


def snapshot(read):
    paths = read_sitemap(BytesIO(read("sitemap.xml")))
    pages, asset_hashes = {}, {}
    for path, (lastmod, _) in paths.items():
        name = source_path(path).as_posix()
        wire = read(name)
        source = wire.decode("utf-8")
        clean = without_block(without_block(source, HEAD_MARKER), HOME_MARKER)
        content = Content(clean, path)
        page = Page(path, clean)
        if not content.events:
            raise ValueError(f"No main content found: {path}")
        assets = {}
        for file in sorted(set(content.assets)):
            if file not in asset_hashes:
                asset_hashes[file] = digest(read(file))
            assets[file] = asset_hashes[file]
        pages[path] = {
            "meaning": digest(as_json([content.events, content.schema, page.descriptions, assets])),
            "html": digest(wire), "assets": assets, "lastmod": lastmod,
        }
    return pages


def changes(before, after):
    result = []
    for path in sorted(before.keys() | after.keys()):
        if path not in before:
            result.append((path, "added"))
        elif path not in after:
            result.append((path, "deleted"))
        elif before[path]["meaning"] != after[path]["meaning"]:
            result.append((path, "updated"))
    return result


def public_candidate(path, kind, expected, get=site_get, asset_cache=None):
    status, headers, body = get(path)
    if kind == "deleted":
        return status in {404, 410}, status
    if status != 200 or headers.get_content_type() != "text/html" or digest(body) != expected["html"]:
        return False, status
    page = Page(path, body.decode("utf-8"))
    headers_robots = ",".join(headers.get_all("X-Robots-Tag", []))
    if page.canonicals != [SITE + path] or page.excluded or re.search(r"\b(?:noindex|none)\b", headers_robots, re.I):
        return False, status
    asset_cache = {} if asset_cache is None else asset_cache
    for file, asset_hash in expected["assets"].items():
        if file not in asset_cache:
            code, _, asset = get("/" + quote(file, safe="/"))
            asset_cache[file] = digest(asset) if code == 200 else None
        if asset_cache[file] != asset_hash:
            return False, status
    return True, status


def key_bytes(key_file):
    name = key_file.name
    if not re.fullmatch(r"[A-Za-z0-9-]{8,128}\.txt", name):
        raise ValueError("Root key filename must satisfy IndexNow format")
    key = name[:-4]
    wire = key_file.read_bytes()
    if wire not in {key.encode("ascii"), (key + "\n").encode("ascii"), (key + "\r\n").encode("ascii")}:
        raise ValueError("Key file must contain the same key as its filename")
    return key, wire


def verify_key(key_file, sha, get=site_get):
    key, wire = key_bytes(key_file)
    path = "/" + key_file.name
    status, headers, remote = get(path)
    verify_bytes(status, headers, remote, wire, {"text/plain"})
    if remote != git_blob(sha, key_file.name):
        raise ValueError("Published key differs from the deployed Git blob")
    return key


def payload(key, paths):
    if not re.fullmatch(r"[A-Za-z0-9-]{8,128}", key) or not 1 <= len(paths) <= MAX_BATCH:
        raise ValueError("Invalid key or batch size")
    if len(set(paths)) != len(paths) or any(not re.fullmatch(r"/(?:[A-Za-z0-9_-]+/)*", path) for path in paths):
        raise ValueError("Use distinct canonical site paths")
    return {
        "host": HOST, "key": key, "keyLocation": f"{SITE}/{key}.txt",
        "urlList": [SITE + path for path in paths],
    }


def open_ledger(db):
    with db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS snapshots (
            sha TEXT PRIMARY KEY, run_id TEXT NOT NULL, observed TEXT NOT NULL, format INTEGER NOT NULL,
            pages TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS candidates (
            sha TEXT NOT NULL, path TEXT NOT NULL, kind TEXT NOT NULL, state TEXT NOT NULL,
            attempts INTEGER NOT NULL DEFAULT 0, retry_at TEXT,
            PRIMARY KEY (sha,path)
        );
        CREATE TABLE IF NOT EXISTS checks (
            sha TEXT NOT NULL, path TEXT NOT NULL, candidate_sha TEXT NOT NULL, checked TEXT NOT NULL,
            valid INTEGER NOT NULL, http INTEGER, PRIMARY KEY (sha,path,candidate_sha)
        );
        CREATE TABLE IF NOT EXISTS history (
            sha TEXT NOT NULL, path TEXT NOT NULL, sent TEXT NOT NULL, result TEXT NOT NULL,
            http INTEGER, retry_at TEXT, PRIMARY KEY (sha,path,sent)
        );
        """)


def latest(db):
    previous = db.execute("SELECT sha, format, pages FROM snapshots ORDER BY rowid DESC LIMIT 1").fetchone()
    if previous and previous[1] != FORMAT:
        raise ValueError("Snapshot format changed; review before seeding a new baseline")
    return (previous[0], json.loads(previous[2])) if previous else (None, {})


def last_accepted_page(db, path):
    record = db.execute("""
        SELECT snapshots.pages FROM candidates JOIN snapshots USING (sha)
        WHERE candidates.path=? AND candidates.state IN ('accepted','accepted_pending_key')
        ORDER BY snapshots.rowid DESC LIMIT 1
    """, (path,)).fetchone()
    if not record:
        return False, None
    return True, json.loads(record[0]).get(path)


def capture(db, sha, run_id, now, pages, predecessor):
    with db:
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT 1 FROM snapshots WHERE sha=?", (sha,)).fetchone():
            return "already_observed"
        latest_sha, previous = latest(db)
        if latest_sha != predecessor:
            raise ValueError("Snapshot advanced concurrently; rerun dry-run")
        db.execute("INSERT INTO snapshots VALUES(?,?,?,?,?)",
                   (sha, str(run_id), now.isoformat(), FORMAT, as_json(pages).decode("utf-8")))
        if latest_sha is None:
            return "baseline_seeded_without_candidates"
        for path, kind in changes(previous, pages):
            unresolved = db.execute(
                "SELECT 1 FROM candidates WHERE path=? AND state IN ('inflight','ambiguous')", (path,)
            ).fetchone()
            db.execute("UPDATE candidates SET state='superseded' WHERE path=? AND state IN ('ready','retry')", (path,))
            found, accepted = last_accepted_page(db, path)
            observed = pages.get(path)
            same = found and (accepted or {}).get("meaning") == (observed or {}).get("meaning")
            state = "manual_review" if unresolved else "already_accepted" if same else "ready"
            db.execute("INSERT INTO candidates(sha,path,kind,state) VALUES(?,?,?,?)", (sha, path, kind, state))
        return "observed"


def ready(db, now):
    if db.execute("SELECT 1 FROM candidates WHERE state IN ('inflight','ambiguous','blocked')").fetchone():
        return []
    if db.execute("SELECT 1 FROM candidates WHERE state='retry' AND retry_at>?", (now.isoformat(),)).fetchone():
        return []
    return db.execute("""
        SELECT sha,path,kind FROM candidates
        WHERE state='ready' OR (state='retry' AND retry_at<=?) ORDER BY sha,path
    """, (now.isoformat(),)).fetchall()


def verify_queue(db, sha, pages, now, get=site_get):
    checks, assets = [], {}
    for candidate_sha, path, kind in ready(db, now):
        try:
            valid, status = public_candidate(path, kind, pages.get(path), get, assets)
        except (ValueError, OSError):
            valid, status = False, None
        checks.append((sha, path, candidate_sha, now.isoformat(), valid, status))
    with db:
        db.executemany("INSERT OR REPLACE INTO checks VALUES (?,?,?,?,?,?)", checks)
    return checks


def dispatch_batch(db, sha, key, send, now, paths=None):
    """Reserve and send one eligible batch, with an optional allowlist."""
    with db:
        db.execute("BEGIN IMMEDIATE")
        if latest(db)[0] != sha:
            raise ValueError("Checks belong to a superseded deployment")
        eligible = []
        for origin, path, _ in ready(db, now):
            if paths is not None and path not in paths:
                continue
            check = db.execute("SELECT valid,checked FROM checks WHERE sha=? AND path=? AND candidate_sha=?",
                               (sha, path, origin)).fetchone()
            if check and check[0] and timedelta(0) <= now - datetime.fromisoformat(check[1]) <= timedelta(minutes=10):
                eligible.append((origin, path))
        eligible = eligible[:MAX_BATCH]
        if not eligible:
            return 0
        message = payload(key, [path for _, path in eligible])
        db.executemany("UPDATE candidates SET state='inflight', attempts=attempts+1 WHERE sha=? AND path=?", eligible)
        db.executemany("INSERT INTO history VALUES(?,?,?,?,NULL,NULL)",
                       [(origin, path, now.isoformat(), "inflight") for origin, path in eligible])
    try:
        status, retry_after = send(ENDPOINT, message)
    except OSError:
        status, retry_after = None, None
    with db:
        for origin, path in eligible:
            attempts = db.execute("SELECT attempts FROM candidates WHERE sha=? AND path=?", (origin, path)).fetchone()[0]
            state, retry_at = response_state(status, retry_after, attempts, now)
            db.execute("UPDATE candidates SET state=?,retry_at=? WHERE sha=? AND path=?",
                       (state, retry_at, origin, path))
            db.execute("UPDATE history SET result=?,http=?,retry_at=? WHERE sha=? AND path=? AND sent=?",
                       (state, status, retry_at, origin, path, now.isoformat()))
    return len(eligible)


def response_state(status, retry_after, attempts, now):
    if status in {200, 202}:
        return ("accepted" if status == 200 else "accepted_pending_key"), None
    if status is None:
        return "ambiguous", None
    if status == 429 or 500 <= status <= 599:
        if attempts >= MAX_ATTEMPTS:
            return "blocked", None
        delay = timedelta(minutes=(30 if status == 429 else 15) * 2 ** (attempts - 1))
        when = now + delay
        if retry_after:
            try:
                proposed = (now + timedelta(seconds=int(retry_after)) if str(retry_after).isdigit()
                            else parsedate_to_datetime(retry_after))
                if proposed.tzinfo is not None:
                    when = max(when, proposed)
            except (ValueError, TypeError, OverflowError):
                pass
        return "retry", when.astimezone(timezone.utc).isoformat()
    return "blocked", None


def dry_run(run_id, sha, state, key_file=None):
    verify_deployment(run_id, sha)
    verify_bytes(*site_get("/sitemap.xml"), git_blob(sha, "sitemap.xml"), XML_MIME)
    if key_file is not None:
        verify_key(key_file, sha)
    pages = snapshot(lambda name: git_blob(sha, name))
    timestamp = datetime.now(timezone.utc)
    state.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(state)
    try:
        open_ledger(db)
        old, _ = latest(db)
        if old and old != sha and subprocess.run(
            ["git", "-C", str(ROOT), "merge-base", "--is-ancestor", old, sha],
            capture_output=True, check=False,
        ).returncode != 0:
            raise ValueError("Deployment history diverged from the ledger")
        verify_deployment(run_id, sha)
        state_name = capture(db, sha, run_id, timestamp, pages, old)
        checks = verify_queue(db, sha, pages, timestamp)
        return {"mode": "dry-run", "sha": sha, "snapshot": state_name, "registered": len(pages),
                "key_verified": key_file is not None, "verified_candidates": sum(row[4] for row in checks),
                "held_http_checks": sum(not row[4] for row in checks),
                "states": dict(db.execute("SELECT state, COUNT(*) FROM candidates GROUP BY state"))}
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--sha", required=True)
    parser.add_argument("--state", required=True, help="Local private SQLite file")
    parser.add_argument("--check-key-file", help="Private copy of the approved, already deployed root key file")
    args = parser.parse_args()
    try:
        state = private_path(args.state)
        key_file = private_path(args.check_key_file) if args.check_key_file else None
        print(json.dumps(dry_run(args.run_id, args.sha, state, key_file)))
        return 0
    except (ValueError, OSError, sqlite3.Error, ET.ParseError, subprocess.SubprocessError) as exc:
        # A key is part of a URL and could occur in a transport exception or a filename.
        print(f"IndexNow dry-run stopped: {type(exc).__name__}. Check the deployed SHA, site and private files.",
              file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
