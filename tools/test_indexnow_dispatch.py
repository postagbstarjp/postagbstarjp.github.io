from contextlib import closing
from datetime import datetime, timezone
from email.message import Message
import json
import sqlite3
import unittest
from unittest.mock import Mock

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

    def test_refuses_unpublished_main(self):
        sha = "a" * 40
        lookup = Mock(side_effect=[{"object": {"sha": sha}},
                                   {"workflow_runs": [{"path": live.pages.PAGES_WORKFLOW, "status": "in_progress"}]}])
        self.assertIsNone(live.latest_release(lookup))


if __name__ == "__main__":
    unittest.main()
