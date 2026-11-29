"""Finish a verified Pages release using portable private notification state."""

import argparse
from contextlib import closing
from datetime import datetime, timezone
import json
import re
import sqlite3
import subprocess
import sys
import xml.etree.ElementTree as ET

from audit_io import private_path, request
import indexnow_plan as plan
import pages_deploy as pages
from site_publish import ROOT
import websub_publish as websub


def deployed_key(sha, *, list_names=None, read=pages.git_blob, get=pages.site_get):
    if list_names is None:
        list_names = lambda revision: subprocess.check_output(
            ["git", "-C", str(ROOT), "ls-tree", "--name-only", "-z", revision]
        ).decode("utf-8").split("\0")
    candidates = [name for name in list_names(sha) if re.fullmatch(r"[a-f0-9]{64}\.txt", name)]
    if len(candidates) != 1:
        raise ValueError("Expected one root ownership artifact in the deployed revision")
    name = candidates[0]
    key = name[:-4]
    wire = read(sha, name)
    if wire.rstrip(b"\r\n") != key.encode("ascii"):
        raise ValueError("Ownership artifact content does not match its filename")
    pages.verify_bytes(*get("/" + name), wire, {"text/plain"})
    return key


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
            verify(run, sha)
        except (OSError, ValueError, KeyError) as exc:
            raise OSError("The deployed revision could not be confirmed") from exc
        if scope is not None and not set(message["urlList"]) <= {plan.SITE + path for path in scope}:
            raise OSError("Batch outside approved scope")
        return send(endpoint, message)

    return plan.dispatch_batch(db, sha, key, transport, now, paths=scope)


def inspect_websub(run, sha, state):
    if not state.is_file():
        return "pilot_ledger_unavailable"
    try:
        digest = websub.verified_digest(run, sha, require_hub=True)
        with closing(sqlite3.connect(state.as_uri() + "?mode=ro", uri=True)) as db:
            return websub.decide(db, sha, digest, "check", datetime.now(timezone.utc))
    except (OSError, ValueError, sqlite3.Error, ET.ParseError, subprocess.SubprocessError):
        return "pilot_verification_held"


def run_release(run, sha, directory, *, dry_run, limits=()):
    state = private_path(directory / "indexnow.sqlite")
    if not state.is_file():
        raise ValueError("Restore the existing IndexNow ledger before processing a release")
    with closing(sqlite3.connect(state.as_uri() + "?mode=ro", uri=True)) as db:
        parent, _ = plan.latest(db)
    if parent is None:
        raise ValueError("IndexNow ledger has no migration baseline")

    pages.verify_deployment(run, sha)
    key = deployed_key(sha)
    if limits:
        plan.payload(key, limits)
    result = plan.dry_run(run, sha, state)
    result["key_verified"] = True
    print(json.dumps(result))
    total, outcomes = 0, {}
    if not dry_run:
        with closing(sqlite3.connect(state)) as db:
            while True:
                now = datetime.now(timezone.utc)
                count = dispatch(db, run, sha, key, now, limits)
                status = dict(db.execute("SELECT result,COUNT(*) FROM history WHERE sent=? GROUP BY result",
                                         (now.isoformat(),)))
                total += count
                for name, amount in status.items():
                    outcomes[name] = outcomes.get(name, 0) + amount
                if count < plan.MAX_BATCH or set(status) - {"accepted", "accepted_pending_key"}:
                    break
    pilot = inspect_websub(run, sha, private_path(directory / "websub.sqlite"))
    with closing(sqlite3.connect(state.as_uri() + "?mode=ro", uri=True)) as db:
        remaining = dict(db.execute("SELECT state, COUNT(*) FROM candidates GROUP BY state"))
    print(json.dumps({"attempted_urls": total, "outcomes": outcomes, "ledger_states": remaining,
                      "websub_pilot": pilot, "websub_sent": False}))
    return int(any(name in remaining for name in ("ambiguous", "blocked", "inflight", "manual_review")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-id", required=True, help="Successful official Pages run for this release")
    parser.add_argument("--sha", required=True, help="Exact official deployed main SHA")
    parser.add_argument("--state-dir", required=True, help="Private portable folder with the existing ledgers")
    parser.add_argument("--dry-run", action="store_true", help="Verify the release and candidates without sending")
    parser.add_argument("--only", action="append", help="Limit recovery to these verified canonical paths")
    args = parser.parse_args()
    origin = subprocess.check_output(["git", "-C", str(ROOT), "remote", "get-url", "origin"], text=True).strip()
    if origin not in {f"https://github.com/{pages.REPOSITORY}", f"https://github.com/{pages.REPOSITORY}.git"}:
        raise ValueError("The dedicated checkout must track the official repository")
    if not re.fullmatch(r"[a-f0-9]{40}", args.sha) or not re.fullmatch(r"[0-9]+", args.run_id):
        parser.error("Use a numeric run ID and a full deployed SHA")
    if subprocess.run(["git", "-C", str(ROOT), "cat-file", "-e", args.sha + "^{commit}"],
                      stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode:
        raise ValueError("Fetch official main into the dedicated checkout first")
    return run_release(args.run_id, args.sha, private_path(args.state_dir), dry_run=args.dry_run,
                       limits=args.only or ())


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as exc:
        print(f"Release processing stopped: {type(exc).__name__}. Check the deployed SHA, API access and private state.",
              file=sys.stderr)
        sys.exit(1)
