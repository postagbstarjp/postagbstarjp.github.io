"""Prepare and, only after approval, publish changes to the aggregate RSS hub."""

import argparse
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import re
import sqlite3
import subprocess
import sys
from urllib.parse import urlencode
import xml.etree.ElementTree as ET

from audit_io import private_path, request
from pages_deploy import XML_MIME, git_blob, site_get, verify_bytes, verify_deployment
from site_publish import ATOM, SITE, WEB_SUB_ENABLED, WEB_SUB_HUB

FEED = SITE + "/rss.xml"


def feed_digest(raw, require_hub):
    rss = ET.fromstring(raw)
    channels = rss.findall("channel")
    if rss.tag != "rss" or rss.get("version") != "2.0" or len(channels) != 1:
        raise ValueError("Expected one RSS 2.0 channel")
    channel = channels[0]
    links = channel.findall(f"{{{ATOM}}}link")
    if [link.get("href") for link in links if link.get("rel") == "self"] != [FEED]:
        raise ValueError("Feed does not advertise its canonical topic")
    hubs = [link for link in links if link.get("rel") == "hub"]
    if require_hub and [link.get("href") for link in hubs] != [WEB_SUB_HUB]:
        raise ValueError("Expected the approved hub in the published feed")
    # A hub configuration change alone does not represent a feed content update.
    for hub in hubs:
        channel.remove(hub)
    text = ET.canonicalize(ET.tostring(rss, encoding="unicode"), strip_text=True)
    return sha256(text.encode("utf-8")).hexdigest()


def verified_digest(run_id, sha, require_hub):
    verify_deployment(run_id, sha)
    wire = git_blob(sha, "rss.xml")
    verify_bytes(*site_get("/rss.xml"), wire, XML_MIME | {"application/rss+xml"})
    return feed_digest(wire, require_hub)


def init(db):
    with db:
        db.execute("""
        CREATE TABLE IF NOT EXISTS events (
            sha TEXT PRIMARY KEY, run_id TEXT NOT NULL, topic TEXT NOT NULL,
            digest TEXT NOT NULL, at TEXT NOT NULL, result TEXT NOT NULL, http INTEGER, error TEXT
        )
        """)


def decide(db, sha, digest, action, now):
    previous = db.execute("SELECT digest, at, result FROM events ORDER BY rowid DESC LIMIT 1").fetchone()
    if action == "seed":
        return "seed" if previous is None else "already_seeded"
    if previous is None:
        return "needs_seed"
    if db.execute("SELECT 1 FROM events WHERE sha=?", (sha,)).fetchone():
        return "recorded_sha"
    if previous[0] == digest:
        return "unchanged_or_already_attempted"
    state = previous[2]
    if state == "pending":
        return "review_pending"
    cooldown = timedelta(hours=1 if state in {"seeded", "accepted"} else 24)
    if state != "seeded" and now < datetime.fromisoformat(previous[1]) + cooldown:
        return "cooldown"
    return "publish"


def record_or_publish(db, action, sha, run_id, digest, send, now):
    db.execute("BEGIN IMMEDIATE")
    try:
        decision = decide(db, sha, digest, action, now)
        if action != "check" and decision in {"publish", "seed"}:
            db.execute("INSERT INTO events VALUES (?, ?, ?, ?, ?, ?, NULL, NULL)",
                       (sha, run_id, FEED, digest, now.isoformat(),
                        "seeded" if decision == "seed" else "pending"))
        db.commit()
    except Exception:
        db.rollback()
        raise
    if action != "publish" or decision != "publish":
        return decision, None

    try:
        status = send()
        result = "accepted" if 200 <= status < 300 else "rejected"
        error = None if result == "accepted" else f"HTTP {status}"
    except (OSError, TimeoutError) as exc:
        status, result, error = None, "ambiguous", type(exc).__name__
    with db:
        db.execute("UPDATE events SET result=?, http=?, error=? WHERE sha=?",
                   (result, status, error, sha))
    return result, status


def send_to_hub():
    data = urlencode({"hub.mode": "publish", "hub.url": FEED}).encode("ascii")
    status, _, _ = request(WEB_SUB_HUB, data=data, headers={
        "Content-Type": "application/x-www-form-urlencoded",
    })
    return status


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("action", choices=("check", "seed", "publish"))
    cli.add_argument("--run-id", required=True)
    cli.add_argument("--sha", required=True)
    cli.add_argument("--state", required=True, help="Private SQLite path outside Git")
    args = cli.parse_args()
    if not re.fullmatch(r"[0-9]+", args.run_id) or not re.fullmatch(r"[a-f0-9]{40}", args.sha):
        cli.error("Expected a numeric Pages run ID and a full SHA")
    if args.action == "publish" and not WEB_SUB_ENABLED:
        cli.error("WebSub publishing is disabled")
    try:
        state = private_path(args.state)
        digest = verified_digest(args.run_id, args.sha, require_hub=WEB_SUB_ENABLED and args.action != "seed")
        if args.action == "check" and not state.exists():
            print("Verified public feed; no baseline recorded")
            return 0
        if args.action != "check":
            state.parent.mkdir(parents=True, exist_ok=True)
        uri = state.as_uri() + "?mode=ro" if args.action == "check" else str(state)
        db = sqlite3.connect(uri, uri=args.action == "check")
        try:
            if args.action == "check":
                decision, status = decide(db, args.sha, digest, args.action, datetime.now(timezone.utc)), None
            else:
                init(db)
                decision, status = record_or_publish(db, args.action, args.sha, args.run_id,
                                                     digest, send_to_hub, datetime.now(timezone.utc))
        finally:
            db.close()
        print(f"{decision}; feed={FEED}; HTTP={status or '-'}")
        return 1 if decision in {"rejected", "ambiguous", "needs_seed", "review_pending"} else 0
    except (OSError, ValueError, ET.ParseError, sqlite3.Error, subprocess.SubprocessError) as exc:
        print(f"WebSub stopped: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
