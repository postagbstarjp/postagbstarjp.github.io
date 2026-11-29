"""Send verified Pages changes using the private IndexNow ledger."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
import json
import re
import sqlite3
import subprocess
import sys

from audit_io import private_path, request
import indexnow_plan as plan
import pages_deploy as pages
from site_publish import ROOT


def latest_release(get=pages.github_json):
    sha = get("/git/ref/heads/main").get("object", {}).get("sha", "")
    if not re.fullmatch(r"[a-f0-9]{40}", sha):
        raise ValueError("Unexpected main SHA")
    query = f"/actions/runs?branch=main&per_page=30&head_sha={sha}"
    for run in get(query).get("workflow_runs", []):
        if run.get("path") == pages.PAGES_WORKFLOW:
            if run.get("status") == "completed" and run.get("conclusion") == "success":
                return run["id"], sha
            break
    return None


def send_to_indexnow(endpoint, message, http=request):
    if endpoint != plan.ENDPOINT:
        raise OSError("Unexpected IndexNow endpoint")
    status, headers, _ = http(endpoint, data=json.dumps(message).encode("utf-8"), headers={
        "Content-Type": "application/json; charset=utf-8",
    })
    return status, headers.get("Retry-After")


def dispatch(db, run, sha, key, now, limits=(), verify=pages.verify_deployment, send=send_to_indexnow):
    scope = set(limits) if limits else None

    def transport(endpoint, message):
        try:
            # Verify again immediately before the only outbound write.
            verify(run, sha)
        except (OSError, ValueError, KeyError) as exc:
            raise OSError("The deployed revision could not be confirmed") from exc
        if scope is not None and not set(message["urlList"]) <= {plan.SITE + path for path in scope}:
            raise OSError("Batch outside approved scope")
        return send(endpoint, message)

    return plan.dispatch_batch(db, sha, key, transport, now, paths=scope)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--state", required=True, help="Persistent SQLite database outside Git")
    parser.add_argument("--key-dir", required=True, help="Private copy of the deployed root key")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--auto", action="store_true", help="Send verified changes")
    mode.add_argument("--only", action="append", help="Send only these verified canonical paths")
    args = parser.parse_args()
    state = private_path(args.state)
    directory = private_path(args.key_dir)
    keys = list(directory.glob("*.txt"))
    if len(keys) != 1 or not state.is_file():
        raise ValueError("One private key and an existing seed ledger are required")
    keyfile = private_path(keys[0])
    origin = subprocess.check_output(["git", "-C", str(ROOT), "remote", "get-url", "origin"], text=True).strip()
    if origin not in {f"https://github.com/{pages.REPOSITORY}", f"https://github.com/{pages.REPOSITORY}.git"}:
        raise ValueError("The dedicated checkout must track the official repository")

    release = latest_release()
    if release is None:
        print("Current main has no successful Pages deployment")
        return 0
    run, sha = release
    if subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", sha + "^{commit}"],
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
        subprocess.run(["git", "-C", str(ROOT), "fetch", "--quiet", "origin", "main"], check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    with closing(sqlite3.connect(state)) as db:
        plan.open_ledger(db)
        if plan.latest(db)[0] == sha and not plan.ready(db, datetime.now(timezone.utc)):
            held = dict(db.execute("SELECT state, COUNT(*) FROM candidates GROUP BY state"))
            print(json.dumps({"sha": sha, "due": 0, "states": held}))
            return int(any(state in held for state in ("ambiguous", "inflight", "blocked")))

    result = plan.dry_run(run, sha, state, keyfile)
    print(json.dumps(result))
    if not args.only and not args.auto:
        return 0
    key = plan.verify_key(keyfile, sha)
    if args.only:
        plan.payload(key, args.only)  # Validate approval paths before reserving a batch.
    with closing(sqlite3.connect(state)) as db:
        now = datetime.now(timezone.utc)
        attempted = dispatch(db, run, sha, key, now, args.only or ())
        states = dict(db.execute("SELECT result, COUNT(*) FROM history WHERE sent=? GROUP BY result",
                                 (now.isoformat(),)))
    print(json.dumps({"attempted_urls": attempted, "states": states}))
    return int(any(state in states for state in ("ambiguous", "blocked")))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        # The ownership key and its URL can be present in exception details.
        print(f"IndexNow stopped: {type(exc).__name__}. Check the deployment, key and private ledger.",
              file=sys.stderr)
        sys.exit(1)
