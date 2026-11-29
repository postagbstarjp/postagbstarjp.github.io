from contextlib import closing
from datetime import datetime, timezone
from email.message import Message
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import sqlite3
import unittest
from unittest.mock import Mock, patch

import indexnow_dispatch as live
import indexnow_plan as plan


class IndexNowDispatchTests(unittest.TestCase):
    def test_fixed_endpoint_and_wire_format(self):
        headers = Message()
        headers["Retry-After"] = "120"
        http = Mock(return_value=(429, headers, b""))
        message = plan.payload("synthetic-key", ["/updates/"])
        self.assertEqual(live.send_to_indexnow(plan.ENDPOINT, message, http), (429, "120"))
        self.assertEqual(json.loads(http.call_args.kwargs["data"]), message)
        with self.assertRaises(OSError):
            live.send_to_indexnow("https://example.invalid/", message, http)
        self.assertEqual(http.call_count, 1)

    def test_initial_scope_and_no_duplicate(self):
        now = datetime.now(timezone.utc)
        with closing(sqlite3.connect(":memory:")) as db:
            plan.open_ledger(db)
            db.execute("INSERT INTO snapshots VALUES(?,?,?,?,?)", ("s", "1", now.isoformat(), plan.FORMAT, "{}"))
            for path in ("/updates/", "/unapproved/"):
                db.execute("INSERT INTO candidates(sha,path,kind,state) VALUES(?,?,?,?)", ("s", path, "added", "ready"))
                db.execute("INSERT INTO checks VALUES(?,?,?,?,?,?)", ("s", path, "s", now.isoformat(), 1, 200))
            db.commit()
            sender = Mock(return_value=(200, None))
            verify = Mock()
            self.assertEqual(live.dispatch(db, 1, "s", "synthetic-key", now, ["/updates/"], verify, sender), 1)
            self.assertEqual(live.dispatch(db, 1, "s", "synthetic-key", now, ["/updates/"], verify, sender), 0)
            self.assertEqual(sender.call_args.args[1]["urlList"], [plan.SITE + "/updates/"])
            self.assertEqual(db.execute("SELECT state FROM candidates WHERE path='/unapproved/'").fetchone()[0], "ready")

    def test_key_comes_from_published_git_not_local_credentials(self):
        key = "a" * 64
        filename = key + ".txt"
        headers = Message()
        headers["Content-Type"] = "text/plain"
        read = Mock(return_value=key.encode())
        get = Mock(return_value=(200, headers, key.encode()))
        self.assertEqual(live.deployed_key("s", list_names=lambda _: ("sitemap.txt", filename),
                                           read=read, get=get), key)
        read.assert_called_once_with("s", filename)
        get.assert_called_once_with("/" + filename)
        with self.assertRaises(ValueError):
            live.deployed_key("s", list_names=lambda _: (filename, "b" * 64 + ".txt"), read=read, get=get)
        get.return_value = (200, headers, b"other")
        with self.assertRaises(ValueError):
            live.deployed_key("s", list_names=lambda _: (filename,), read=read, get=get)

    def test_no_new_ledger_or_transport_on_migration_dry_run(self):
        with TemporaryDirectory() as temp:
            directory = Path(temp)
            with self.assertRaises(ValueError):
                live.run_release("1", "sha", directory, dry_run=False)
            state = directory / "indexnow.sqlite"
            now = datetime.now(timezone.utc)
            with closing(sqlite3.connect(state)) as db:
                plan.open_ledger(db)
                db.execute("INSERT INTO snapshots VALUES(?,?,?,?,?)", ("first", "1", now.isoformat(), plan.FORMAT, "{}"))
                db.commit()
            with patch.object(live.pages, "verify_deployment"), patch.object(live, "deployed_key"), \
                    patch.object(live.plan, "dry_run", return_value={}), patch.object(live, "dispatch") as send:
                self.assertEqual(live.run_release("1", "sha", directory, dry_run=True), 0)
                send.assert_not_called()

if __name__ == "__main__":
    unittest.main()
