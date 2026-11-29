from datetime import datetime, timedelta, timezone
from email.message import Message
import sqlite3
from tempfile import TemporaryDirectory
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

import google_inspection as google
import indexnow_plan as indexnow
import pages_deploy as pages
from site_publish import SITE, SITEMAP

NOW = datetime(2026, 11, 29, 7, tzinfo=timezone.utc)
KEY = "fixture-test-key"


def raw(**fields):
    return {"inspectionResult": {"indexStatusResult": fields}}


def headers(mime, **fields):
    result = Message()
    result["Content-Type"] = mime
    for key, value in fields.items():
        result[key] = value
    return result


def site_files(article="更新前", asset=b"image-a", add=False, remove=False, auto_head="", lastmod=""):
    url = SITE + "/"
    body = (
        f'<html lang="ja"><head><link rel="canonical" href="{url}">{auto_head}</head>'
        f'<body><main><h1>Title</h1><p>{article}</p><img src="/img.png"></main></body></html>'
    )
    files = {"index.html": body.encode("utf-8"), "img.png": asset}
    locs = []
    if not remove:
        locs.append(f"<url><loc>{url}</loc>{lastmod}</url>")
    if add or remove:
        locs.append(f"<url><loc>{SITE}/new/</loc></url>")
        files["new/index.html"] = body.replace(url, SITE + "/new/").encode("utf-8")
    files["sitemap.xml"] = ("<urlset xmlns='" + SITEMAP + "'>" + "".join(locs) + "</urlset>").encode()
    return files


class GoogleAuditTests(unittest.TestCase):
    def test_unknown_api_and_canonicals_remain_separate(self):
        url = SITE + "/"
        responses = iter([
            (403, None, "HTTP 403"),
            (200, raw(verdict="VERDICT_UNSPECIFIED"), None),
            (200, raw(verdict="PASS", userCanonical=url), None),
            (200, raw(verdict="PASS", userCanonical=url, googleCanonical=url), None),
            (200, raw(verdict="PASS", googleCanonical=SITE + "/other/"), None),
        ])
        actual = []
        for _ in range(5):
            actual.extend(google.inspect_urls(["/"], lambda _: next(responses)))
        self.assertEqual([x["canonical_status"] for x in actual],
                         ["api_unavailable", "missing", "partial", "match_confirmed", "mismatch"])
        self.assertEqual([x["canonical_mismatch"] for x in actual], [None, None, None, False, True])
        counts = google.summary(actual)
        self.assertEqual(counts["api_unavailable"], 1)
        self.assertEqual(counts["recognition_unknown_in_successful_api"], 1)
        self.assertEqual(counts["canonical_match_confirmed"], 1)
        self.assertEqual(counts["canonical_missing"], 1)

    def test_baseline_supplement_excluded_and_sitemap_metadata_retained(self):
        with TemporaryDirectory() as directory:
            inspect = Mock(return_value=(200, raw(verdict="PASS"), None))
            metadata = Mock(return_value={"sitemap.xml": {"http_status": 200}})
            out = Path(directory)
            report = google.weekly(out, "baseline", ["/"], inspect, NOW, supplemental=(google.SUPPLEMENT,),
                                   sitemap_status=metadata, sitemap_hash="test-sha")
            self.assertEqual(report["metrics"]["total"], 1)
            self.assertEqual(report["supplemental"][0]["scope"], "supplemental")
            self.assertEqual(report["sitemap_status"]["sitemap.xml"]["http_status"], 200)
            self.assertEqual(report["sitemap_sha256"], "test-sha")
            self.assertEqual(inspect.call_count, 2)
            self.assertIn("サイトマップ集計外", next(out.glob("*/report.md")).read_text(encoding="utf-8"))


class IndexNowTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        indexnow.open_ledger(self.db)
        self.a = site_files()
        self.b = site_files(article="実質変更", add=True)
        self.c = site_files(remove=True)
        self.checked = NOW + timedelta(minutes=1)

    def observe(self, sha, files, at=NOW):
        snapshot = indexnow.snapshot(files.__getitem__)
        old, _ = indexnow.latest(self.db)
        return indexnow.capture(self.db, sha, "1", at, snapshot, old), snapshot

    def response(self, files, missing=404):
        def get(path):
            file = path.lstrip("/") + ("index.html" if path.endswith("/") else "")
            content = files.get(file)
            if content is None:
                return missing, headers("text/html"), b"not found"
            return 200, headers("text/html" if file.endswith(".html") else "image/png"), content
        return get

    def test_baseline_no_bulk_content_diff_and_deleted_visibility(self):
        self.assertEqual(self.observe("a", self.a)[0], "baseline_seeded_without_candidates")
        self.assertEqual(indexnow.ready(self.db, NOW), [])
        _, b = self.observe("b", self.b)
        self.assertEqual([entry[2] for entry in indexnow.ready(self.db, NOW)], ["updated", "added"])
        checks = indexnow.verify_queue(self.db, "b", b, self.checked, self.response(self.b))
        self.assertEqual([row[4] for row in checks], [True, True])
        self.assertEqual(self.observe("b", self.b)[0], "already_observed")
        # Leaving a former canonical URL at 200 holds it out of the batch.
        _, c = self.observe("c", self.c)
        self.assertIn(("c", "/", "deleted"), indexnow.ready(self.db, NOW))
        self.assertFalse(indexnow.public_candidate("/", "deleted", None, self.response(self.b))[0])
        self.assertTrue(indexnow.public_candidate("/", "deleted", None, self.response({}, 410))[0])

    def test_header_noise_ignored_and_asset_change_detected(self):
        before = indexnow.snapshot(self.a.__getitem__)
        noise = '<!-- site-publish head -->\n<script type="application/ld+json">{"a":1}</script>\n<!-- /site-publish head -->\n'
        only = site_files(auto_head=noise, lastmod="<lastmod>2026-11-28</lastmod><!-- lastmod: fixture -->")
        self.assertEqual(indexnow.changes(before, indexnow.snapshot(only.__getitem__)), [])
        changed = site_files(asset=b"image-b")
        self.assertEqual(indexnow.changes(before, indexnow.snapshot(changed.__getitem__)), [("/", "updated")])
        self.assertFalse(indexnow.public_candidate("/", "updated", before["/"], self.response(changed))[0])

    def test_response_lifecycle_deduplication_and_public_evidence(self):
        self.observe("a", self.a)
        _, b = self.observe("b", self.b)
        transport = Mock(return_value=(429, "3600"))
        self.assertEqual(indexnow.dispatch_batch(self.db, "b", KEY, transport, self.checked), 0)
        indexnow.verify_queue(self.db, "b", b, self.checked, self.response(self.b))
        self.assertEqual(indexnow.dispatch_batch(self.db, "b", KEY, transport, self.checked), 2)
        msg = transport.call_args.args[1]
        self.assertEqual(msg["host"], "postagbstarjp.github.io")
        self.assertEqual(msg["keyLocation"], SITE + "/" + KEY + ".txt")
        self.assertEqual(indexnow.ready(self.db, self.checked + timedelta(minutes=45)), [])
        later = self.checked + timedelta(hours=1)
        self.assertEqual(indexnow.dispatch_batch(self.db, "b", KEY, transport, later), 0)
        indexnow.verify_queue(self.db, "b", b, later, self.response(self.b))
        transport.return_value = 202, None
        self.assertEqual(indexnow.dispatch_batch(self.db, "b", KEY, transport, later), 2)
        self.assertEqual(indexnow.dispatch_batch(self.db, "b", KEY, transport, later), 0)
        self.assertEqual(self.db.execute("SELECT DISTINCT http,result FROM history ORDER BY http").fetchall(),
                         [(202, "accepted_pending_key"), (429, "retry")])
        self.assertEqual(indexnow.response_state(403, None, 1, NOW), ("blocked", None))
        self.assertEqual(indexnow.response_state(422, None, 1, NOW), ("blocked", None))
        self.assertEqual(indexnow.response_state(400, None, 1, NOW), ("blocked", None))
        self.assertEqual(indexnow.response_state(503, None, 3, NOW), ("blocked", None))
        self.assertEqual(indexnow.response_state(None, None, 1, NOW), ("ambiguous", None))

    def test_unsubmitted_edit_reverted_to_accepted_version(self):
        self.observe("a", self.a)
        _, b = self.observe("b", self.b)
        indexnow.verify_queue(self.db, "b", b, self.checked, self.response(self.b))
        send = Mock(return_value=(200, None))
        self.assertEqual(indexnow.dispatch_batch(self.db, "b", KEY, send, self.checked), 2)
        self.observe("c", site_files(article="次の変更", add=True))
        self.observe("d", self.b)
        self.assertEqual(indexnow.ready(self.db, NOW), [])
        self.assertIn(("already_accepted",),
                      self.db.execute("SELECT state FROM candidates WHERE sha='d'").fetchall())
        self.assertEqual(send.call_count, 1)

    def test_key_file_and_approved_deployed_body(self):
        with TemporaryDirectory() as directory:
            key = Path(directory) / (KEY + ".txt")
            key.write_bytes(KEY.encode("ascii"))
            get = Mock(return_value=(200, headers("text/plain"), KEY.encode()))
            with patch.object(indexnow, "git_blob", return_value=KEY.encode()):
                self.assertEqual(indexnow.verify_key(key, "release", get), KEY)
            with patch.object(indexnow, "git_blob", return_value=b"other"):
                with self.assertRaises(ValueError):
                    indexnow.verify_key(key, "release", get)
            get.return_value = (302, headers("text/plain"), b"")
            with self.assertRaises(ValueError):
                indexnow.verify_key(key, "release", get)

    def test_deployment_ref_and_exact_public_bytes(self):
        with self.assertRaises(ValueError):
            pages.verify_deployment("bad-request", "a" * 40)
        sha = "a" * 40
        official = {"head_branch": "main", "head_sha": sha, "status": "completed", "conclusion": "success",
                    "event": "dynamic", "path": pages.PAGES_WORKFLOW,
                    "repository": {"full_name": pages.REPOSITORY}}
        with patch.object(pages, "github_json", side_effect=[official, {"object": {"sha": sha}}]):
            pages.verify_deployment("123", sha)
        with patch.object(pages, "github_json", side_effect=[official, {"object": {"sha": "b" * 40}}]):
            with self.assertRaises(ValueError):
                pages.verify_deployment("123", sha)
        with self.assertRaises(ValueError):
            pages.verify_bytes(200, headers("application/xml"), b"old", b"new", pages.XML_MIME)


if __name__ == "__main__":
    unittest.main()
