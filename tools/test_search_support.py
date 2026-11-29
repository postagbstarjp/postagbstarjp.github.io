from datetime import datetime, timedelta, timezone
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import Mock, patch

import google_inspection as inspection
from audit_io import private_path
import pages_deploy
import site_publish as publish
import test_site_publish as fixture_site

FIRST, NOW = fixture_site.FIRST, fixture_site.NOW
import websub_publish as websub

URL = publish.SITE + FIRST


class ArchiveAndLastmodTests(unittest.TestCase):
    def setUp(self):
        fixture = fixture_site.PublishingTests()
        fixture.setUp()
        self.addCleanup(fixture.doCleanups)
        self.fixture = fixture
        self.xml = fixture.root / "sitemap.xml"
        self.outputs = fixture.build()

    def test_archive_exact_coverage_and_link_updates(self):
        fixture = self.fixture
        fixture.write_page(FIRST, title="A &amp; B")
        self.assertNotIn(FIRST.encode(), self.outputs[Path("archive/index.html")])
        fixture.register(FIRST)
        updated = fixture.build()[Path("archive/index.html")]
        self.assertIn(b'<a href="/thoughts/a/">A &amp; B</a>', updated)
        for path in publish.read_sitemap(self.xml):
            self.assertIn(f'<li><a href="{path}">'.encode(), updated)
        fixture.register()
        self.assertEqual(fixture.build()[Path("archive/index.html")], self.outputs[Path("archive/index.html")])

    def test_editorial_lastmod_lifecycle(self):
        fixture = self.fixture
        body = '<p class="thoughts-meta"><time datetime="2026-11-27">11月27日</time></p>'
        fixture.write_page(FIRST, body)
        fixture.register(FIRST)
        original = self.xml.read_bytes()
        self.assertEqual(publish.read_sitemap(self.xml)[FIRST], (None, None))

        def set_lastmod(date, reason):
            old = f"<loc>{URL}</loc>".encode()
            tag = f"<lastmod>{date}</lastmod>"
            if reason:
                tag += f"<!-- lastmod: {reason} -->"
            self.xml.write_bytes(original.replace(old, old + tag.encode()))

        set_lastmod("2026-11-27", "verified initial publication")
        first = fixture.build()
        self.assertEqual(fixture.build(), first)
        fixture.write_page(FIRST, body + '<time class="modified" datetime="2026-11-28">11月28日</time>')
        with self.assertRaisesRegex(ValueError, "precedes"):
            fixture.build()
        set_lastmod("2026-11-28", "verified article correction")
        dates = []
        publish.build(fixture.root, NOW, dates)
        self.assertEqual(dates[-1]["modified"], "2026-11-28")
        self.assertEqual(dates[-1]["lastmod"], "2026-11-28")
        self.assertEqual(fixture.build()[Path("sitemap.txt")], first[Path("sitemap.txt")])
        set_lastmod("2026-11-30", "invalid future date")
        with self.assertRaisesRegex(ValueError, "Future"):
            fixture.build()
        set_lastmod("2026-11-29", "")
        with self.assertRaisesRegex(ValueError, "evidence"):
            fixture.build()
        fixture.register()
        self.assertNotIn(URL.encode(), fixture.build()[Path("sitemap.txt")])

    def test_future_article_uses_actual_time_and_rejects_conflicts(self):
        fixture = self.fixture
        fixture.register(FIRST)
        fixture.write_page(FIRST, '<p class="thoughts-meta"><time class="published" datetime="2026-11-28T14:25:00+09:00">14:25</time> · 雑感</p>')
        item, = fixture.items(fixture.build())
        self.assertEqual(item.findtext("pubDate"), "Sat, 28 Nov 2026 14:25:00 +0900")
        fixture.write_page(FIRST, '<p class="thoughts-meta"><time datetime="2026-11-28T14:25:00+09:00">14:25</time></p>'
                           '<time class="published" datetime="2026-11-28T14:30:00+09:00">14:30</time>')
        with self.assertRaisesRegex(ValueError, "conflicting"):
            fixture.build()

    def test_ci_reports_unclassified_html_and_honors_explicit_exclusion(self):
        fixture = self.fixture
        fixture.write_page(FIRST)
        with patch.object(publish.subprocess, "check_output", return_value=b"thoughts/a/index.html\0"):
            with self.assertRaisesRegex(ValueError, "Unclassified"):
                publish.check_html_coverage(fixture.root)
            fixture.write_page(FIRST, head='<meta name="robots" content="noindex">'
                               '<!-- site-publish exclude: editorial decision -->')
            publish.check_html_coverage(fixture.root)


class InspectionTests(unittest.TestCase):
    def test_classes_and_missing_status(self):
        cases = [
            ({"verdict": "PASS"}, "indexed", True),
            ({"verdict": "NEUTRAL", "coverageState": "Crawled - currently not indexed"}, "crawled", True),
            ({"verdict": "NEUTRAL", "coverageState": "Discovered – currently not indexed"}, "discovered", True),
            ({"verdict": "NEUTRAL", "coverageState": "URL is unknown to Google"}, "unknown_to_google", False),
            ({"verdict": "PASS", "googleCanonical": publish.SITE + "/"}, "canonical", True),
            ({"verdict": "NEUTRAL", "coverageState": "Not found (404)"}, "excluded", None),
            ({}, "inconclusive", None),
            ({"verdict": "VERDICT_UNSPECIFIED", "coverageState": "New provider wording"}, "inconclusive", None),
        ]
        for raw, state, recognized in cases:
            with self.subTest(state=state):
                self.assertEqual(inspection.classify(URL, raw)[:2], (state, recognized))

    def test_weekly_snapshots_and_errors(self):
        ok = [200, {"inspectionResult": {"indexStatusResult": {
            "verdict": "PASS", "coverageState": "Indexed", "referringUrls": ["https://example.invalid/?x=<script>"],
        }}}, None]
        with TemporaryDirectory() as directory:
            out = Path(directory)
            first = Mock(side_effect=[ok, [429, None, "HTTP 429"]])
            report = inspection.weekly(out, "fixture", ["/", FIRST, "/archive/"], first, NOW)
            self.assertEqual(first.call_count, 2)
            self.assertEqual(report["metrics"]["indexed"], 1)
            self.assertEqual(report["metrics"]["recognition_unknown"], 2)
            self.assertIn("lastCrawlTime", report["rows"][0]["missing_fields"])
            self.assertEqual(report["rows"][0]["raw_response"], ok[1])
            self.assertEqual(report["rows"][-1]["error"], "skipped_after_429")
            self.assertIsNone(inspection.weekly(out, "fixture", ["/"], first, NOW))
            self.assertEqual(first.call_count, 2)
            later = inspection.weekly(out, "fixture", ["/", "/updates/"], lambda url: ok, NOW + timedelta(days=7))
            self.assertEqual(later["changes"]["added"], [publish.SITE + "/updates/"])
            self.assertEqual(later["changes"]["removed"], [publish.SITE + "/archive/", URL])
            html = list(out.glob("*/report.html"))[0].read_text(encoding="utf-8")
            self.assertIn("&lt;script&gt;", html)
            self.assertNotIn("<script>", html)
            self.assertEqual(len(list(out.glob("*/audit.csv"))), 2)
            self.assertEqual(len(list(out.glob("*/report.md"))), 2)

    def test_private_destination_rejects_repo(self):
        with self.assertRaisesRegex(ValueError, "outside Git"):
            private_path(publish.ROOT / "reports")


class WebSubTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        websub.init(self.db)
        self.send = Mock(return_value=204)
        self.now = datetime(2026, 11, 29, tzinfo=timezone.utc)

    def event(self, action, sha, digest, hours=0):
        return websub.record_or_publish(self.db, action, sha, "1234", digest, self.send,
                                        self.now + timedelta(hours=hours))

    def test_baseline_change_deduplication_and_cooldown(self):
        self.assertEqual(self.event("publish", "a", "d0"), ("needs_seed", None))
        self.assertEqual(self.event("seed", "a", "d0"), ("seed", None))
        self.assertEqual(self.event("publish", "b", "d0"), ("unchanged_or_already_attempted", None))
        self.assertEqual(self.event("check", "b", "d1"), ("publish", None))
        self.send.assert_not_called()
        self.assertEqual(self.event("publish", "b", "d1"), ("accepted", 204))
        self.assertEqual(self.event("publish", "b", "d1"), ("recorded_sha", None))
        self.assertEqual(self.event("publish", "c", "d2"), ("cooldown", None))
        self.assertEqual(self.event("publish", "c", "d0", 2), ("accepted", 204))
        self.assertEqual(self.send.call_count, 2)

    def test_no_retry_on_ambiguity_or_throttle(self):
        self.event("seed", "a", "d0")
        self.send.side_effect = TimeoutError
        self.assertEqual(self.event("publish", "b", "d1"), ("ambiguous", None))
        self.assertEqual(self.event("publish", "c", "d1", 25), ("unchanged_or_already_attempted", None))
        self.assertEqual(self.event("publish", "c", "d2", 1), ("cooldown", None))
        self.send.side_effect = None
        self.send.return_value = 429
        self.assertEqual(self.event("publish", "c", "d2", 25), ("rejected", 429))
        self.assertEqual(self.event("publish", "c", "d2", 60), ("recorded_sha", None))
        self.assertEqual(self.send.call_count, 2)

    def test_feed_metadata_and_deployment_gate(self):
        with patch.object(publish, "WEB_SUB_ENABLED", False):
            plain = publish.rss(publish.UPDATES, [], None)
        with patch.object(publish, "WEB_SUB_ENABLED", True):
            enabled = publish.rss(publish.UPDATES, [], None)
        self.assertEqual(websub.feed_digest(plain, False), websub.feed_digest(enabled, True))
        with self.assertRaisesRegex(ValueError, "approved hub"):
            websub.feed_digest(plain, True)
        run = {"head_branch": "main", "head_sha": "a", "status": "completed", "conclusion": "success",
               "path": "dynamic/pages/pages-build-deployment", "event": "dynamic",
               "repository": {"full_name": "postagbstarjp/postagbstarjp.github.io"}}
        pages_deploy.verify_run(run, "a", "a")
        with self.assertRaises(ValueError):
            pages_deploy.verify_run(run, "b", "a")
        for key, value in (("conclusion", "failure"), ("head_branch", "other"), ("path", "custom")):
            with self.subTest(key=key), self.assertRaises(ValueError):
                pages_deploy.verify_run({**run, key: value}, "a", "a")


if __name__ == "__main__":
    unittest.main()
