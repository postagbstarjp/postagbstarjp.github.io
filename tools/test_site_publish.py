import contextlib
from datetime import datetime
from html import unescape
import io
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET

import site_publish as publish


NOW = datetime.fromisoformat("2026-11-29T15:00:00+08:00")
CHANNELS = ("/", "/profile/", "/thoughts/", "/paper-watch/", "/astronomy-news/", "/updates/", "/archive/")
FIRST = "/thoughts/a/"
SECOND = "/thoughts/b/"
WATCH = "/paper-watch/example/"
ISSUE = "/astronomy-news/2026/issue/"


class PublishingTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        for path in CHANNELS[:-2]:
            body = '<p id="research-watch-summary">旧集計</p>' if path in {"/", "/paper-watch/"} else ""
            self.write_page(path, body)
        self.register()

    def register(self, *pages):
        entries = "".join(f"<url><loc>{publish.SITE + url}</loc></url>" for url in CHANNELS + pages)
        (self.root / "sitemap.xml").write_bytes(f'<urlset xmlns="{publish.SITEMAP}">{entries}</urlset>'.encode())

    def write_page(self, path, body="", head="", title="仮記事", description="概要"):
        file = self.root / publish.source_path(path)
        file.parent.mkdir(parents=True, exist_ok=True)
        header = '<header><nav class="home-nav"><a href="/profile/">プロフィール</a></nav></header>' if path == "/" else ""
        footer = '<footer class="site-footer"><div class="footer-inner"><p>既存フッター</p></div></footer>'
        html = (
            f'<html lang="ja"><head><link rel="canonical" href="{publish.SITE + path}">'
            f'<meta name="description" content="{description}">{head}</head>'
            f'<body>{header}<main><h1>{title}</h1>{body}</main>{footer}'
            f'<script src="{publish.BEACON}"></script></body></html>\n'
        )
        file.write_bytes(html.encode())

    def build(self):
        return publish.build(self.root, NOW)

    def items(self, outputs, filename="rss.xml"):
        return ET.fromstring(outputs[Path(filename)]).findall("channel/item")

    def schema(self, outputs, path):
        html = outputs[publish.source_path(path)].decode()
        payload = re.search(r'<script type="application/ld\+json">(.*?)</script>', html)
        return json.loads(payload[1])["@graph"]

    def test_profile_identity_links(self):
        profile = "/profile/"
        graph = self.schema(self.build(), profile)
        self.assertNotIn("sameAs", graph[1])
        self.assertNotIn("identifier", graph[1])

        self.write_page("/", (
            '<p id="research-watch-summary">旧集計</p>'
            '<a data-profile-identity href="https://example.org/home">Home</a>'
        ))
        links = (
            '<a href="https://example.org/university">大学</a>'
            '<a href="https://example.org/paper">論文</a>'
            '<a href="https://example.org/other">他のリンク</a>'
            '<a data-profile-identity href="https://example.org/author?id=1&amp;lang=ja">Author</a>'
        )
        self.write_page(profile, links)
        person = self.schema(self.build(), profile)[1]
        author = "https://example.org/author?id=1&lang=ja"
        self.assertEqual(person["sameAs"], [author])
        self.assertNotIn("identifier", person)

        orcid = "https://orcid.org/0000-0003-3324-9462"
        self.write_page(profile, links + f'<a data-profile-identity href="{orcid}">ORCID</a>')
        outputs = self.build()
        graph = self.schema(outputs, profile)
        self.assertEqual([node["@type"] for node in graph], ["ProfilePage", "Person"])
        page, person = graph
        self.assertEqual(page["mainEntity"], {"@id": publish.PERSON})
        self.assertNotIn("sameAs", page)
        self.assertEqual(person["@id"], publish.PERSON)
        self.assertEqual(person["sameAs"], [author, orcid])
        self.assertEqual(person["identifier"], "0000-0003-3324-9462")
        self.assertEqual(person["jobTitle"], "天文学者・大学教授")
        self.assertEqual(len(person["knowsAbout"]), 7)
        self.assertEqual(self.schema(outputs, "/")[0]["about"], page["mainEntity"])

    def test_invalid_profile_identity_links(self):
        for href in ("", "/relative", "http://example.org", "https:///missing",
                     "https://user:pass@example.org", "https://example.org/#person",
                     "https://example.org/a b"):
            with self.subTest(href=href):
                link = f'<a data-profile-identity href="{href}">Author</a>'
                with self.assertRaisesRegex(ValueError, "Invalid researcher identity URL"):
                    publish.Page("/profile/", link)
        link = '<a data-profile-identity href="https://example.org/author">Author</a>'
        with self.assertRaisesRegex(ValueError, "Duplicate researcher identity URL"):
            publish.Page("/profile/", link + link)

    def test_add_revise_remove_and_republish(self):
        body = '<p class="thoughts-meta"><time datetime="2026-11-28">11月28日</time> · 映画評論</p>'
        self.write_page(SECOND, body)
        self.write_page(FIRST, body)
        self.register(SECOND, FIRST)
        outputs = self.build()
        items = self.items(outputs)
        urls = [item.findtext("guid") for item in items]
        self.assertEqual(urls, [publish.SITE + FIRST, publish.SITE + SECOND])
        self.assertEqual(items[0].findtext("category"), "映画評論")
        self.assertIsNone(items[0].find("pubDate"))
        self.assertEqual(items[0].findtext(f"{{{publish.DC}}}date"), "2026-11-28")
        self.assertNotIn(b"\r", outputs[Path("sitemap.txt")])
        self.assertTrue(outputs[Path("sitemap.txt")].endswith((publish.SITE + FIRST + "\n").encode()))
        self.assertEqual([item.findtext("guid") for item in self.items(outputs, "thoughts/rss.xml")], urls)
        self.assertEqual(self.schema(outputs, FIRST)[1]["datePublished"], "2026-11-28")
        self.assertIn(publish.SITE + FIRST, outputs[Path("updates/index.html")].decode())

        self.write_page(FIRST, body + '<p>改訂日 <time class="modified" datetime="2026-11-29">11月29日</time></p>')
        revised = self.build()
        updated = self.items(revised)[0]
        self.assertEqual(updated.findtext("guid"), urls[0])
        self.assertEqual(updated.findtext(f"{{{publish.DCTERMS}}}modified"), "2026-11-29")
        self.assertEqual(self.schema(revised, FIRST)[1]["dateModified"], "2026-11-29")

        self.register(SECOND)
        (self.root / publish.source_path(FIRST)).unlink()
        removed = self.build()
        self.assertNotIn(urls[0], removed[Path("sitemap.txt")].decode())
        self.assertNotIn(urls[0], removed[Path("updates/index.html")].decode())
        self.assertEqual([i.findtext("guid") for i in self.items(removed)], urls[1:])
        self.assertEqual(len(self.items(removed, "thoughts/rss.xml")), 1)
        self.write_page(FIRST, body)
        self.register(SECOND, FIRST)
        self.assertEqual(self.build(), outputs)

    def test_issue_date_author_roles_and_escaping(self):
        self.write_page(
            ISSUE,
            '<p class="news-meta">対象期間 <time datetime="2026-11-21">11月21日</time></p>'
            '<p class="news-meta">公開日 <time datetime="2026-11-29T12:30:00+08:00">11月29日</time></p>'
            '<article id="one"><p class="news-meta">発表 <time datetime="2026-11-25">11月25日</time></p></article>'
            '<article id="two"><img src="missing.png" alt="図"></article>'
            '<p class="site-editor">編集：中島淳一</p><p class="site-author">執筆：日本 &amp; A</p>',
            title="天文 &amp; &lt;号&gt; 🔭",
            description="概要 &amp; &lt;b&gt; ]]>",
        )
        self.register(ISSUE)
        outputs = self.build()
        issue, = self.items(outputs, "astronomy-news/rss.xml")
        self.assertEqual(issue.findtext("title"), "天文 & <号> 🔭")
        self.assertEqual(unescape(issue.findtext("description")), "概要 & <b> ]]>")
        self.assertEqual(issue.findtext("pubDate"), "Sun, 29 Nov 2026 12:30:00 +0800")
        self.assertEqual(issue.findtext(f"{{{publish.DC}}}creator"), "日本 & A")
        self.assertEqual(issue.findtext("guid"), publish.SITE + ISSUE)
        article = self.schema(outputs, ISSUE)[1]
        self.assertEqual(article["author"]["name"], "日本 & A")
        self.assertEqual(article["editor"]["@id"], publish.PERSON)
        self.assertNotIn("image", article)
        self.assertNotIn(b"missing.png", outputs[Path("updates/index.html")])

    def test_excludes_missing_date_and_ignores_paper_date(self):
        self.write_page(WATCH, '<p class="paper-status">原著公開 <time datetime="2026-11-28">11月28日</time></p>')
        self.register(WATCH)
        warning = io.StringIO()
        with contextlib.redirect_stderr(warning):
            outputs = self.build()
        self.assertIn(WATCH, warning.getvalue())
        self.assertEqual(self.items(outputs), [])
        self.assertEqual(self.schema(outputs, WATCH)[0]["@type"], "WebPage")

    def test_future_and_unconfirmed_timestamps_fail(self):
        self.register(WATCH)
        for value in ("2026-11-30", "2026-11-29T19:00:00+08:00", "2026-11-29T13:00:00"):
            with self.subTest(value=value):
                self.write_page(WATCH, f'<p class="article-date">記事公開：<time datetime="{value}">公開日</time></p>')
                with self.assertRaisesRegex(ValueError, "Future|explicit UTC offset"):
                    self.build()

    def test_duplicate_urls_and_bad_canonical_fail(self):
        self.register(FIRST, FIRST)
        with self.assertRaisesRegex(ValueError, "Duplicate sitemap loc"):
            self.build()
        self.register(FIRST)
        self.write_page(FIRST, head='<meta name="robots" content="noindex">')
        with self.assertRaisesRegex(ValueError, "self-canonical"):
            self.build()

    def test_existing_structured_data_and_repeat_generation(self):
        self.write_page(FIRST, '<p class="thoughts-meta"><time datetime="2026-11-28">11月28日</time></p>',
                        head='<script type="application/ld+json">{"@type":"BlogPosting"}</script>')
        file = self.root / publish.source_path(FIRST)
        before = file.read_bytes().replace(b"\n", b"\r\n")
        file.write_bytes(before)
        self.register(FIRST)
        with contextlib.redirect_stderr(io.StringIO()):
            outputs = self.build()
            for path, content in outputs.items():
                publish.write_generated(self.root / path, content)
            self.assertEqual(self.build(), outputs)
        after = file.read_bytes().decode()
        self.assertEqual(after.count('type="application/ld+json"'), 1)
        clean = publish.without_block(publish.without_block(after, publish.HEAD_MARKER), publish.FOOTER_MARKER)
        clean = publish.without_block(clean, publish.ANALYTICS_MARKER)
        self.assertEqual(clean.encode(), before)

    def test_shared_navigation_is_generated_in_the_header_and_footers(self):
        home = self.root / "index.html"
        legacy = f"<!-- {publish.HOME_MARKER} -->\n<p>旧リンク群</p>\n<!-- /{publish.HOME_MARKER} -->\n"
        home.write_bytes(home.read_bytes().replace(b"</main>", legacy.encode() + b"</main>"))
        outputs = self.build()
        links = ["/updates/", "/rss.xml", "/archive/"]
        for url in CHANNELS:
            with self.subTest(url=url):
                html = outputs[publish.source_path(url)].decode()
                foot = html.split('<footer class="site-footer">')[1].split("</footer>")[0]
                self.assertEqual(re.findall(r'<li><a href="([^"]+)">', foot), links + ["/privacy/"])
                self.assertEqual(foot.count('id="analytics-settings" hidden'), 1)
                self.assertEqual(html.split("</head>")[0].count('src="/analytics-consent.js?v=20261206.2" defer'), 1)
                self.assertEqual(html.count('class="site-common-nav"'), 2 if url == "/" else 1)
                if url == "/":
                    self.assertNotIn("旧リンク群", html)
                    head = html.split('<nav class="home-nav"')[1].split("</header>")[0]
                    self.assertEqual(re.findall(r'<li><a href="([^"]+)">', head), links)
        for file, content in outputs.items():
            publish.write_generated(self.root / file, content)
        self.assertEqual(self.build(), outputs)

    def test_channel_limits_leave_full_updates_list(self):
        pages = [f"/paper-watch/item-{i:02d}/" for i in range(61)]
        for path in pages:
            self.write_page(path, '<p class="article-date">記事公開：<time datetime="2026-11-28">11月28日</time></p>')
        self.register(*pages)
        outputs = self.build()
        self.assertEqual(len(self.items(outputs)), 60)
        self.assertEqual(len(self.items(outputs, "paper-watch/rss.xml")), 50)
        self.assertEqual(len(self.schema(outputs, "/updates/")[2]["itemListElement"]), 61)

    def test_standalone_articles_join_general_feed_with_original_date(self):
        research = "/research/example/"
        note = "/notes/example/"
        guide = "/resources/guide/"
        self.write_page(research, '<p class="article-date">記事公開日：<time datetime="2026-11-28">11月28日</time></p>',
                        title='星を探す、<br class="title-break">電波の手がかり')
        self.write_page(note, '<p><time class="published" datetime="2026-11-27">11月27日</time></p>')
        self.write_page(guide, '<p class="article-date">情報確認：<time datetime="2026-11-29">11月29日</time></p>')
        self.register(research, note, guide)
        outputs = self.build()
        items = self.items(outputs)
        self.assertEqual([i.findtext("link") for i in items], [publish.SITE + research, publish.SITE + note])
        self.assertEqual(items[0].findtext("title"), "星を探す、電波の手がかり")
        self.assertEqual([i.findtext("category") for i in items], ["研究成果", "研究・計算ノート"])
        self.assertEqual([i.findtext(f"{{{publish.DC}}}date") for i in items], ["2026-11-28", "2026-11-27"])
        self.assertEqual(self.items(outputs, "paper-watch/rss.xml"), [])

    def test_home_watch_caps_links_only_in_editorial_order(self):
        paths = [f"/paper-watch/item-{n}/" for n in range(26)]
        for path in paths:
            self.write_page(path, '<p class="article-date">記事公開：<time datetime="2026-11-28">公開日</time></p>')
        self.register(*paths)
        items = [f'<li><a href=".{path}">{path}</a></li>' for path in reversed(paths)]
        other = '<ul class="other">' + "".join(items) + '</ul>'
        for count in (3, 8, 9, 26):
            with self.subTest(count=count):
                topics = '<ul class="watch-topics">' + "\n".join(items[:count]) + '</ul>'
                self.write_page("/", '<p id="research-watch-summary"></p>' + topics + other)
                outputs = self.build()
                home = outputs[Path("index.html")].decode()
                expected = "\n".join(items[:min(count, 8)])
                self.assertIn(f'<ul class="watch-topics">{expected}</ul>' + other, home)
                self.assertIn("に26本を追加。全26記事。", home)
                self.assertEqual(len(self.items(outputs, "paper-watch/rss.xml")), 26)
                self.assertEqual(publish.limit_home_watch(home), home)

    def test_research_watch_summary_counts_latest_day_and_check_detects_stale_home(self):
        dated_pages = (
            (WATCH, "2026-11-21"),
            ("/paper-watch/latest-a/", "2026-11-28"),
            ("/paper-watch/latest-b/", "2026-11-28T09:00:00+08:00"),
        )
        for path, day in dated_pages:
            self.write_page(path, f'<p class="article-date">記事公開：<time datetime="{day}">公開日</time></p>')
        self.write_page(FIRST, '<p class="thoughts-meta"><time datetime="2026-11-29">公開日</time></p>')
        self.register(*(path for path, _ in dated_pages), FIRST)

        outputs = self.build()
        home = Path("index.html")
        self.assertIn('<time datetime="2026-11-28">2026年11月28日</time>に2本を追加。全3記事。',
                      outputs[home].decode())
        self.assertIn('全3記事 · 更新 <time datetime="2026-11-28">2026.11.28</time>',
                      outputs[Path("paper-watch/index.html")].decode())
        for path, content in outputs.items():
            publish.write_generated(self.root / path, content)
        stale = outputs[home].decode().replace("に2本を追加。全3記事。", "に1本を追加。全2記事。")
        (self.root / home).write_bytes(stale.encode())
        errors = io.StringIO()
        with (patch.object(publish, "ROOT", self.root), patch.object(publish, "check_html_coverage"),
              patch.object(publish.sys, "argv", ["site_publish.py", "check"]), contextlib.redirect_stderr(errors)):
            self.assertEqual(publish.main(), 1)
        self.assertEqual(errors.getvalue(), "Stale generated files:\nindex.html\n")


if __name__ == "__main__":
    unittest.main()
