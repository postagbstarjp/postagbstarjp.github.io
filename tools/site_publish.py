"""Regenerate public discovery metadata from registered HTML and sitemap.xml."""

import argparse
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from email.utils import format_datetime
from html import escape
from html.parser import HTMLParser
import json
from pathlib import Path
from tempfile import NamedTemporaryFile
import re
import subprocess
import sys
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://postagbstarjp.github.io"
WEBSITE = SITE + "/#website"
PERSON = SITE + "/profile/#person"
ORCID = "0000-0003-3324-9462"
UPDATES = "/updates/"
ARCHIVE = "/archive/"
ARCHIVE_TITLE = "サイト総目録"
ARCHIVE_DESCRIPTION = "プロフィール、研究、教育、資料、記事など、サイト内の公開ページを分野別に探せます。"
WEB_SUB_ENABLED = True
WEB_SUB_HUB = "https://pubsubhubbub.appspot.com/"
UPDATES_TITLE = "新着記事"
UPDATES_DESCRIPTION = "研究成果、研究・計算ノート、中島の研究ウォッチ、天文学ニュースウォッチ、雑感の新着記事を公開日順に掲載します。"
SITE_NAME = "中島淳一"
BLOG = SITE + UPDATES + "#blog"
FEEDS = {
    UPDATES: ("/rss.xml", UPDATES_TITLE, 60),
    "/thoughts/": ("/thoughts/rss.xml", "雑感", 50),
    "/paper-watch/": ("/paper-watch/rss.xml", "中島の研究ウォッチ", 50),
    "/astronomy-news/": ("/astronomy-news/rss.xml", "天文学ニュースウォッチ", 50),
}
ATOM = "http://www.w3.org/2005/Atom"
DC = "http://purl.org/dc/elements/1.1/"
DCTERMS = "http://purl.org/dc/terms/"
SITEMAP = "http://www.sitemaps.org/schemas/sitemap/0.9"
SITE_ZONE = timezone(timedelta(hours=8))
HEAD_MARKER = "site-publish head"
HOME_MARKER = "site-publish links"
HOME_WATCH_LIMIT = 8
FOOTER_MARKER = "site-publish footer navigation"
ANALYTICS_MARKER = "site-publish analytics"
BEACON = "https://static.cloudflareinsights.com/beacon.min.js"

for prefix, uri in (("atom", ATOM), ("dc", DC), ("dcterms", DCTERMS)):
    ET.register_namespace(prefix, uri)


def compact(text):
    return " ".join(text.split())


@dataclass
class TextBlock:
    tag: str
    kind: str
    parts: list = field(default_factory=list)
    times: list = field(default_factory=list)

    @property
    def text(self):
        return compact("".join(self.parts))


class Page(HTMLParser):
    """Read only the site's relevant HTML fields without rewriting the DOM."""

    def __init__(self, path, source):
        super().__init__()
        self.path = path
        self.url = SITE + path
        self.source = source
        self.in_head = False
        self.language = ""
        self.canonicals = []
        self.descriptions = []
        self.blocks = []
        self.active = []
        self.beacons = []
        self.structured = False
        self.excluded = False
        self.rss = []
        self.profile_identity_urls = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = {key: value or "" for key, value in attrs}
        if self.path == "/profile/" and tag == "a" and "data-profile-identity" in attrs:
            href = attrs.get("href", "")
            parsed = urlsplit(href)
            if (parsed.scheme != "https" or not parsed.hostname or "@" in parsed.netloc
                    or "#" in href or any(c.isspace() for c in href)):
                raise ValueError("Invalid researcher identity URL")
            if href in self.profile_identity_urls:
                raise ValueError("Duplicate researcher identity URL")
            self.profile_identity_urls.append(href)
        classes = set(attrs.get("class", "").split())
        kind = None
        if tag == "html":
            self.language = attrs.get("lang", "")
        elif tag == "head":
            self.in_head = True
        elif tag == "link" and self.in_head:
            if "canonical" in attrs.get("rel", "").lower().split():
                self.canonicals.append(attrs.get("href", ""))
            if attrs.get("type", "").lower() == "application/rss+xml":
                self.rss.append(attrs.get("href", ""))
        elif tag == "meta" and self.in_head:
            name = attrs.get("name", "").lower()
            content = attrs.get("content", "")
            if name == "description":
                self.descriptions.append(content)
            if name in {"robots", "googlebot", "bingbot"}:
                self.excluded |= bool(re.search(r"\b(?:noindex|none)\b", content, re.I))
            self.excluded |= attrs.get("http-equiv", "").lower() == "refresh"

        rdfa_property = attrs.get("property", "")
        self.structured |= (
            attrs.get("type", "").lower() == "application/ld+json"
            or bool(attrs.keys() & {"itemscope", "itemtype", "itemprop", "vocab", "typeof"})
            or bool(rdfa_property and not rdfa_property.startswith(("og:", "article:", "twitter:")))
        )
        if tag == "script" and attrs.get("src") == BEACON:
            self.beacons.append(self.get_starttag_text())

        if tag == "h1":
            kind = "h1"
        elif tag == "p":
            for name in ("thoughts-meta", "article-date", "news-meta", "site-author", "site-editor"):
                if name in classes:
                    kind = name
                    break
        elif tag == "time":
            for block in self.active:
                block.times.append((block.text, attrs.get("datetime", "")))
            if "published" in classes:
                kind = "published"
            elif "modified" in classes:
                kind = "modified"
        elif tag == "br":
            if not ("title-break" in classes and self.active and self.active[-1].kind == "h1"
                    and self.active[-1].text.endswith(("、", "。"))):
                self.handle_data(" ")

        if kind:
            block = TextBlock(tag, kind)
            if tag == "time":
                block.times.append(("", attrs.get("datetime", "")))
            self.blocks.append(block)
            self.active.append(block)

    def handle_endtag(self, tag):
        if tag == "head":
            self.in_head = False
        if self.active and self.active[-1].tag == tag:
            self.active.pop()

    def handle_data(self, data):
        for block in self.active:
            block.parts.append(data)

    def select(self, kind):
        return [block for block in self.blocks if block.kind == kind]

    @property
    def title(self):
        return self.select("h1")[0].text

    @property
    def description(self):
        return compact(self.descriptions[0])


def source_path(path):
    return Path(path.lstrip("/")) / "index.html"


def read_sitemap(source):
    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    tree = ET.parse(source, parser=parser)
    if tree.getroot().tag != f"{{{SITEMAP}}}urlset":
        raise ValueError("sitemap.xml must be a sitemap urlset")
    entries = {}
    for entry in tree.findall(f"{{{SITEMAP}}}url"):
        locs = entry.findall(f"{{{SITEMAP}}}loc")
        url = locs[0].text if len(locs) == 1 else None
        if not url or not re.fullmatch(re.escape(SITE) + r"/(?:[A-Za-z0-9_-]+/)*", url):
            raise ValueError(f"Invalid canonical sitemap loc: {url!r}")
        path = urlsplit(url).path
        if path.startswith("/postagbstarjp/"):
            raise ValueError(f"Legacy URL in sitemap: {url}")
        if path in entries:
            raise ValueError(f"Duplicate sitemap loc: {path}")
        dates = entry.findall(f"{{{SITEMAP}}}lastmod")
        evidence = [
            child.text.strip().partition(":")[2].strip()
            for child in entry if child.tag is ET.Comment
            and child.text and child.text.strip().startswith("lastmod:")
        ]
        if len(dates) > 1 or (dates and (len(evidence) != 1 or not evidence[0])) or (evidence and not dates):
            raise ValueError(f"{path}: lastmod requires one matching evidence comment")
        entries[path] = (dates[0].text or "", evidence[0]) if dates else (None, None)
    if not entries:
        raise ValueError("sitemap.xml contains no URLs")
    return entries


def publishing_entries(root):
    entries = read_sitemap(root / "sitemap.xml")
    required = {"/", "/profile/", ARCHIVE} | set(FEEDS)
    if missing := required.difference(entries):
        raise ValueError(f"Missing publishing pages in sitemap: {', '.join(sorted(missing))}")
    return entries


def without_block(source, marker):
    begin, end = f"<!-- {marker} -->", f"<!-- /{marker} -->"
    if begin not in source and end not in source:
        return source
    pattern = re.escape(begin) + r"[\s\S]*?" + re.escape(end) + r"\r?\n"
    result, count = re.subn(pattern, "", source)
    if count != 1 or begin in result or end in result:
        raise ValueError(f"Malformed {marker} markers")
    return result


def insert_block(source, anchor, marker, content, *, after=False):
    if source.count(anchor) != 1:
        raise ValueError(f"Expected one {anchor!r} insertion point for {marker}")
    newline = "\r\n" if "\r\n" in source else "\n"
    block = newline.join((f"<!-- {marker} -->", content, f"<!-- /{marker} -->", ""))
    return source.replace(anchor, anchor + block if after else block + anchor, 1)


def common_navigation(source, *, header=False):
    if header:
        pattern = r'<nav class="home-nav"[^>]*>[\s\S]*?</nav>(?:\r?\n)?'
        marker = HOME_MARKER
        label = "サイト共通メニュー"
        indent = "      "
    else:
        pattern = r'<footer class="site-footer">\s*<div class="footer-inner">(?:\r?\n)?'
        marker = FOOTER_MARKER
        label = "フッターのサイト共通メニュー"
        indent = "      "
    anchors = re.findall(pattern, source)
    if len(anchors) != 1:
        raise ValueError(f"Expected one navigation insertion point for {marker}")
    newline = "\r\n" if "\r\n" in source else "\n"
    privacy_links = () if header else (
        '    <li><a href="/privacy/">プライバシーポリシー</a></li>',
        '    <li id="analytics-settings" hidden><button type="button">アクセス解析の設定</button></li>',
    )
    markup = newline.join((
        f'<nav class="site-common-nav" aria-label="{label}">',
        "  <ul>",
        '    <li><a href="/updates/">新着記事</a></li>',
        '    <li><a href="/rss.xml">RSSで購読</a></li>',
        '    <li><a href="/archive/">サイト総目録</a></li>',
        *privacy_links,
        "  </ul>",
        "</nav>",
    ))
    return insert_block(source, anchors[0], marker, indent + markup.replace(newline, newline + indent), after=True)


def analytics_head(source):
    source = without_block(source, ANALYTICS_MARKER)
    return insert_block(source, "</head>", ANALYTICS_MARKER,
                        '  <script src="/analytics-consent.js?v=20261206.2" defer></script>')


def read_page(root, path):
    source = (root / source_path(path)).read_bytes().decode("utf-8")
    clean = without_block(without_block(source, HEAD_MARKER), HOME_MARKER)
    page = Page(path, without_block(clean, FOOTER_MARKER))
    if page.canonicals != [page.url] or page.excluded:
        raise ValueError(f"{path}: expected a self-canonical, indexable page")
    if len(page.select("h1")) != 1 or not page.title:
        raise ValueError(f"{path}: expected one visible h1")
    if len(page.descriptions) != 1 or not page.description or not page.language:
        raise ValueError(f"{path}: missing or ambiguous description/language")
    if len(page.beacons) != 1:
        raise ValueError(f"{path}: expected one Cloudflare Web Analytics tag")
    return page


def article_feed(path):
    for pattern, channel in (
        (r"/thoughts/[^/]+/", "/thoughts/"),
        (r"/paper-watch/[^/]+/", "/paper-watch/"),
        (r"/astronomy-news/[0-9]{4}/[^/]+/", "/astronomy-news/"),
    ):
        if re.fullmatch(pattern, path):
            return channel
    return None


def timestamp(value):
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return date.fromisoformat(value)
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:Z|[+-](?:[01]\d|2[0-3]):[0-5]\d)", value):
        raise ValueError(f"Use YYYY-MM-DD or a datetime with seconds and an explicit UTC offset: {value!r}")
    return datetime.fromisoformat(value)


def calendar_day(value):
    return value.date() if isinstance(value, datetime) else value


def same_publication(first, second):
    if isinstance(first, datetime) and isinstance(second, datetime):
        return first == second
    return calendar_day(first) == calendar_day(second)


def validate_date(value, now):
    future = value > now if isinstance(value, datetime) else value > now.date()
    if future:
        raise ValueError(f"Future publication or revision date: {value.isoformat()}")


def labelled_time(blocks, label):
    return [value for block in blocks for prefix, value in block.times if re.search(label, prefix)]


def publication_values(page, channel):
    if channel == "/thoughts/":
        return [value for block in page.select("thoughts-meta") for _, value in block.times]
    if channel == "/astronomy-news/":
        return labelled_time(page.select("news-meta"), r"^公開日[：:]?$")
    return labelled_time(page.select("article-date"), r"(?:記事公開日?|初版公開)[：:]$")


def explicit_text(page, kind):
    blocks = page.select(kind)
    if not blocks:
        return None
    label = r"^(?:著者|執筆|編集)[：:]\s*"
    if len(blocks) != 1 or not blocks[0].text:
        raise ValueError(f"{page.path}: ambiguous {kind}")
    return re.sub(label, "", blocks[0].text)


@dataclass
class Article:
    page: Page
    channel: str | None
    section: str | None
    published: date | datetime | None
    modified: date | datetime | None
    author: str | None
    editor: str | None


def read_article(page, now):
    channel = article_feed(page.path)
    dates = publication_values(page, channel)
    standalone_article = not channel and bool(dates or page.select("published"))
    if not channel and not standalone_article:
        return None
    explicit = [block.times[0][1] for block in page.select("published")]
    if explicit:
        if len(explicit) != 1 or any(
            not same_publication(timestamp(value), timestamp(explicit[0])) for value in dates
        ):
            raise ValueError(f"{page.path}: conflicting publication dates")
        dates = explicit
    if len(dates) > 1:
        raise ValueError(f"{page.path}: ambiguous publication date")
    published = timestamp(dates[0]) if dates else None
    revisions = [block.times[0][1] for block in page.select("modified")]
    if len(revisions) > 1:
        raise ValueError(f"{page.path}: ambiguous revision date")
    modified = timestamp(revisions[0]) if revisions else None
    for value in (published, modified):
        if value is not None:
            validate_date(value, now)
    if published is not None and modified is not None:
        backwards = calendar_day(modified) < calendar_day(published)
        if isinstance(published, datetime) and isinstance(modified, datetime):
            backwards = modified < published
        if backwards:
            raise ValueError(f"{page.path}: revision precedes publication")
    section = FEEDS[channel][1] if channel else archive_section(page.path)
    if page.path.startswith(("/notes/", "/resources/")) or page.path == "/research/athenapp-mhd-experiments/":
        section = "研究・計算ノート"
    if channel == "/thoughts/" and (blocks := page.select("thoughts-meta")):
        category = blocks[0].text.partition("·")[2].strip()
        section = category or section
    author = explicit_text(page, "site-author")
    if standalone_article and not author:
        bylines = [
            match[1].strip()
            for block in page.select("article-date")
            if (match := re.match(r"^著者[：:](.+?)\s*初版公開[：:]", block.text))
        ]
        if len(bylines) == 1:
            author = bylines[0]
    return Article(page, channel, section, published, modified, author, explicit_text(page, "site-editor"))


def ordered_articles(articles):
    # Unknown times use canonical order. Rank exact instants only if the whole
    # day has exact times, so mixed-precision items never imply a time of day.
    days = {}
    for article in articles:
        days.setdefault(calendar_day(article.published), []).append(article)
    result = []
    for day in sorted(days, reverse=True):
        group = sorted(days[day], key=lambda entry: entry.page.url)
        if all(isinstance(entry.published, datetime) for entry in group):
            group.sort(key=lambda entry: entry.published, reverse=True)
        result.extend(group)
    return result


def watch_summary(source, text):
    pattern = r'(<p id="research-watch-summary">)[\s\S]*?(</p>)'
    updated, count = re.subn(pattern, lambda match: match[1] + text + match[2], source)
    if count != 1:
        raise ValueError("Expected one Research Watch summary paragraph")
    return updated


def limit_home_watch(source):
    # Preserve the editor's order. Only the homepage teaser has a display limit.
    def trim(match):
        items = list(re.finditer(r"<li\b[^>]*>.*?</li>", match[2], re.S))
        if len(items) <= HOME_WATCH_LIMIT:
            return match[0]
        return match[1] + match[2][:items[HOME_WATCH_LIMIT - 1].end()] + match[2][items[-1].end():] + match[3]

    return re.sub(r'(<ul class="watch-topics"[^>]*>)(.*?)(</ul>)', trim, source, flags=re.S)


def rss_link(channel):
    path, name, _ = FEEDS[channel]
    return f'<link rel="alternate" type="application/rss+xml" title="{escape(name)}（RSS）" href="{SITE + path}">'


def rss(channel, articles, page):
    path, name, limit = FEEDS[channel]
    root = ET.Element("rss", version="2.0")
    container = ET.SubElement(root, "channel")
    ET.SubElement(container, "title").text = name
    ET.SubElement(container, "link").text = SITE + channel
    ET.SubElement(container, "description").text = (
        UPDATES_DESCRIPTION if page is None else page.description
    ) + " 公開時刻が不明な記事は日付のみを記載します。"
    ET.SubElement(container, "language").text = page.language if page else "ja"
    ET.SubElement(container, f"{{{ATOM}}}link", href=SITE + path, rel="self", type="application/rss+xml")
    if channel == UPDATES and WEB_SUB_ENABLED:
        ET.SubElement(container, f"{{{ATOM}}}link", href=WEB_SUB_HUB, rel="hub")
    for article in articles[:limit]:
        item = ET.SubElement(container, "item")
        ET.SubElement(item, "title").text = article.page.title
        ET.SubElement(item, "link").text = article.page.url
        ET.SubElement(item, "guid", isPermaLink="true").text = article.page.url
        # RSS readers interpret descriptions as HTML inside the XML text node.
        ET.SubElement(item, "description").text = escape(article.page.description, quote=False)
        ET.SubElement(item, "category").text = article.section
        ET.SubElement(item, f"{{{DC}}}date").text = article.published.isoformat()
        if isinstance(article.published, datetime):
            ET.SubElement(item, "pubDate").text = format_datetime(article.published)
        if article.author:
            ET.SubElement(item, f"{{{DC}}}creator").text = article.author
        if article.modified:
            ET.SubElement(item, f"{{{DCTERMS}}}modified").text = article.modified.isoformat()
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="utf-8", xml_declaration=True) + b"\n"


def ref(value):
    return {"@id": value}


def schema_script(nodes):
    graph = json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False,
                       separators=(",", ":"))
    # Prevent data derived from HTML text from terminating the raw-text element.
    graph = graph.replace("<", r"\u003c")
    return f'<script type="application/ld+json">{graph}</script>'


def person(name):
    if name == SITE_NAME:
        return ref(PERSON)
    return {"@type": "Person", "name": name}


def page_schema(page, article):
    url = page.url
    data = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": page.title,
            "description": page.description, "inLanguage": page.language, "isPartOf": ref(WEBSITE)}
    nodes = [data]
    if page.path == "/":
        nodes.append({"@type": "WebSite", "@id": WEBSITE, "url": url, "name": SITE_NAME,
                      "inLanguage": page.language, "about": ref(PERSON)})
        data["about"] = ref(PERSON)
    elif page.path == "/profile/":
        data.update({"@type": "ProfilePage", "mainEntity": ref(PERSON)})
        identity = {
            "@type": "Person", "@id": PERSON, "name": SITE_NAME,
            "alternateName": "Jun-ichi Nakashima", "url": url,
            "jobTitle": "天文学者・大学教授",
            "knowsAbout": ["天文学", "電波天文学", "晩期型星", "恒星質量放出",
                           "星周エンベロープ", "天体メーザー", "分子天体物理"],
        }
        if page.profile_identity_urls:
            identity["sameAs"] = page.profile_identity_urls
            if f"https://orcid.org/{ORCID}" in page.profile_identity_urls:
                identity["identifier"] = ORCID
        nodes.append(identity)
    elif page.path in FEEDS or page.path in {
        "/resources/", "/resources/observatories/", "/resources/learning/",
        "/resources/ai-tools/", "/resources/review-guides/", "/resources/numerical-astrophysics/",
    }:
        data["@type"] = "CollectionPage"
    elif article and (article.published or article.channel is None):
        article_id = url + "#article"
        data["mainEntity"] = ref(article_id)
        node = {"@type": "BlogPosting" if article.channel in {"/thoughts/", "/paper-watch/"} else "Article",
                "@id": article_id, "url": url, "headline": page.title, "description": page.description,
                "inLanguage": page.language, "mainEntityOfPage": ref(data["@id"])}
        if article.channel:
            node["isPartOf"] = ref(BLOG)
        if article.section:
            node["articleSection"] = article.section
        if article.published:
            node["datePublished"] = article.published.isoformat()
        if article.modified:
            node["dateModified"] = article.modified.isoformat()
        if article.author:
            node["author"] = person(article.author)
        if article.editor:
            node["editor"] = person(article.editor)
        nodes.append(node)
    return nodes


def updates_html(articles, beacon):
    url = SITE + UPDATES
    breadcrumbs = url + "#breadcrumbs"
    listing = url + "#list"
    nodes = [
        {"@type": "CollectionPage", "@id": url + "#webpage", "url": url, "name": UPDATES_TITLE,
         "description": UPDATES_DESCRIPTION, "inLanguage": "ja", "isPartOf": ref(WEBSITE),
         "mainEntity": ref(listing), "about": ref(BLOG), "breadcrumb": ref(breadcrumbs)},
        {"@type": "Blog", "@id": BLOG, "url": url, "name": UPDATES_TITLE, "inLanguage": "ja",
         "isPartOf": ref(WEBSITE)},
        {"@type": "ItemList", "@id": listing, "itemListElement": [
            {"@type": "ListItem", "position": i, "url": article.page.url, "name": article.page.title}
            for i, article in enumerate(articles, 1)
        ]},
        {"@type": "BreadcrumbList", "@id": breadcrumbs, "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ホーム", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": UPDATES_TITLE, "item": url},
        ]},
    ]
    entries = "\n".join(
        f'      <li class="research-entry">\n'
        f'        <p class="article-date"><time datetime="{article.published.isoformat()}">'
        f'{calendar_day(article.published).isoformat()}</time> · {escape(article.section)}</p>\n'
        f'        <h2><a href="{escape(article.page.path)}">{escape(article.page.title)}</a></h2>\n'
        f'        <p>{escape(article.page.description)}</p>\n'
        f'      </li>'
        for article in articles
    )
    return f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(UPDATES_DESCRIPTION)}">
  <title>{UPDATES_TITLE}｜{SITE_NAME}</title>
  <link rel="canonical" href="{url}">
  <link rel="stylesheet" href="/styles.css">
  <link rel="icon" href="/favicon.ico">
  <style>
    .updates-list {{ list-style: none; padding: 0; margin: 2.5rem 0 4rem; }}
    .updates-list .research-entry h2 {{ font-size: clamp(1.1rem, 2.6vw, 1.4rem); line-height: 1.65; }}
    .updates-list .research-entry .article-date {{ margin-bottom: .45rem; }}
  </style>
  {rss_link(UPDATES)}
  {schema_script(nodes)}
</head>
<body class="research-page">
  <a class="skip-link" href="#main">本文へ移動</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="site-name" href="/" aria-label="中島淳一 ホーム"><span lang="ja">中島淳一</span><span lang="en">Jun-ichi Nakashima</span></a>
      <p class="site-description" lang="en">Research · Teaching · Archive</p>
    </div>
  </header>
  <main id="main" class="research-main" tabindex="-1">
    <nav class="article-nav" aria-label="現在の位置"><a href="/">ホーム</a><span aria-hidden="true"> / </span><span aria-current="page">{UPDATES_TITLE}</span></nav>
    <header class="article-header">
      <h1>{UPDATES_TITLE}</h1>
      <p><a class="section-link" href="/rss.xml">RSSで購読</a> · <a class="section-link" href="/archive/">サイト総目録</a></p>
    </header>
    <ol class="research-entries updates-list" role="list">
{entries}
    </ol>
  </main>
  <footer class="site-footer"><div class="footer-inner"><p>© {SITE_NAME}</p></div></footer>
<!-- Cloudflare Web Analytics -->{beacon}</script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""


def archive_section(path):
    if path in {"/", UPDATES, ARCHIVE, "/privacy/"}:
        return "サイト案内"
    if path == "/research/research-program/":
        return "研究計画"
    return {
        "profile": "プロフィール", "research": "研究成果", "education": "教育・講義",
        "resources": "研究資料", "notes": "研究資料", "thoughts": "雑感",
        "paper-watch": "中島の研究ウォッチ", "astronomy-news": "天文学ニュースウォッチ",
        "reviews": "文化評論",
    }.get(path.strip("/").split("/")[0], "その他")


def archive_html(paths, pages, beacon):
    url = SITE + ARCHIVE
    titles = {UPDATES: UPDATES_TITLE, ARCHIVE: ARCHIVE_TITLE}
    titles.update({path: page.title for path, page in pages.items()})
    groups = {name: [] for name in (
        "サイト案内", "プロフィール", "研究計画", "研究成果", "教育・講義", "研究資料",
        "雑感", "中島の研究ウォッチ", "天文学ニュースウォッチ", "文化評論", "その他",
    )}
    for path in paths:
        groups[archive_section(path)].append(path)
    sections = []
    for section, members in groups.items():
        if not members:
            continue
        links = "\n".join(
            f'        <li><a href="{escape(path)}">{escape(titles[path])}</a></li>'
            for path in members
        )
        sections.append(f"    <section><h2>{escape(section)}</h2>\n      <ul>\n{links}\n      </ul>\n    </section>")
    body = "\n".join(sections)
    listing, crumbs = url + "#list", url + "#breadcrumbs"
    listed_paths = [path for members in groups.values() for path in members]
    schema = schema_script([
        {"@type": "CollectionPage", "@id": url + "#webpage", "url": url, "name": ARCHIVE_TITLE,
         "description": ARCHIVE_DESCRIPTION, "inLanguage": "ja", "isPartOf": ref(WEBSITE),
         "mainEntity": ref(listing), "breadcrumb": ref(crumbs)},
        {"@type": "ItemList", "@id": listing, "itemListElement": [
            {"@type": "ListItem", "position": i, "name": titles[path], "url": SITE + path}
            for i, path in enumerate(listed_paths, 1)
        ]},
        {"@type": "BreadcrumbList", "@id": crumbs, "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "ホーム", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": ARCHIVE_TITLE, "item": url},
        ]},
    ])
    return f"""<!doctype html>
<html lang="ja">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{ARCHIVE_DESCRIPTION}">
  <title>{ARCHIVE_TITLE}｜{SITE_NAME}</title>
  <link rel="canonical" href="{url}">
  <link rel="stylesheet" href="/styles.css">
  <link rel="icon" href="/favicon.ico">
  {schema}
  <style>
    .archive-index {{ margin: 2rem 0 4rem; }}
    .archive-index section {{ padding-block: 1.3rem; border-bottom: 1px solid var(--line); }}
    .archive-index h2 {{ font-size: 1.25rem; }}
    .archive-index li {{ margin-block: .35rem; }}
  </style>
</head>
<body class="research-page">
  <a class="skip-link" href="#main">本文へ移動</a>
  <header class="site-header">
    <div class="header-inner">
      <a class="site-name" href="/" aria-label="中島淳一 ホーム"><span lang="ja">中島淳一</span><span lang="en">Jun-ichi Nakashima</span></a>
      <p class="site-description" lang="en">Research · Teaching · Archive</p>
    </div>
  </header>
  <main id="main" class="research-main" tabindex="-1">
    <nav class="article-nav" aria-label="現在の位置"><a href="/">ホーム</a><span aria-hidden="true"> / </span><span aria-current="page">{ARCHIVE_TITLE}</span></nav>
    <header class="article-header"><h1>{ARCHIVE_TITLE}</h1></header>
    <div class="archive-index">
{body}
    </div>
  </main>
  <footer class="site-footer"><div class="footer-inner"><p>© {SITE_NAME}</p></div></footer>
<!-- Cloudflare Web Analytics -->{beacon}</script><!-- End Cloudflare Web Analytics -->
</body>
</html>
"""


def validate_lastmod(path, raw, article, now):
    value = timestamp(raw)
    validate_date(value, now)
    if article:
        for known in (article.published, article.modified):
            if known is None:
                continue
            earlier = (value < known if isinstance(value, datetime) and isinstance(known, datetime)
                       else calendar_day(value) < calendar_day(known))
            if earlier:
                raise ValueError(f"{path}: sitemap lastmod precedes the visible publication or revision")


def build(root, now, date_rows=None):
    entries = publishing_entries(root)
    paths = list(entries)
    pages = {path: read_page(root, path) for path in paths if path not in {UPDATES, ARCHIVE}}
    articles = {}
    for path, page in pages.items():
        try:
            if article := read_article(page, now):
                articles[path] = article
        except ValueError as exc:
            raise ValueError(f"{path}: {exc}") from exc

    for path, (lastmod, evidence) in entries.items():
        article = articles.get(path)
        if lastmod is not None:
            validate_lastmod(path, lastmod, article, now)
        if date_rows is not None:
            date_rows.append({
                "url": SITE + path,
                "published": article.published.isoformat() if article and article.published else "",
                "modified": article.modified.isoformat() if article and article.modified else "",
                "lastmod": lastmod or "",
                "evidence": evidence or "",
            })

    candidates = list(articles.values())
    ordered = ordered_articles(a for a in candidates if a.published is not None)
    watch_articles = [article for article in candidates if article.channel == "/paper-watch/"]
    watch_dates = [calendar_day(article.published) for article in watch_articles if article.published is not None]
    latest_watch_date = max(watch_dates, default=None)
    watch_total = f"全{len(watch_articles)}記事"
    home_watch = watch_total + "。"
    listing_watch = watch_total
    if latest_watch_date is not None:
        day = latest_watch_date
        published = f'<time datetime="{day.isoformat()}">{day.year}年{day.month}月{day.day}日</time>'
        home_watch = f"{published}に{watch_dates.count(day)}本を追加。{home_watch}"
        listing_watch += f' · 更新 <time datetime="{day.isoformat()}">{day:%Y.%m.%d}</time>'
    for article in candidates:
        if article.published is None:
            print(f"Excluded from feeds and updates (no publication date): {article.page.path}", file=sys.stderr)

    outputs = {Path("sitemap.txt"): "".join(SITE + path + "\n" for path in paths).encode("utf-8")}
    for channel, (path, _, _) in FEEDS.items():
        entries = ordered if channel == UPDATES else [a for a in ordered if a.channel == channel]
        outputs[Path(path.lstrip("/"))] = rss(channel, entries, pages.get(channel))
    beacon = pages["/"].beacons[0]
    outputs[source_path(UPDATES)] = analytics_head(common_navigation(updates_html(ordered, beacon))).encode("utf-8")
    outputs[source_path(ARCHIVE)] = analytics_head(common_navigation(archive_html(paths, pages, beacon))).encode("utf-8")
    for path, page in pages.items():
        additions = []
        if not page.structured:
            additions.append(schema_script(page_schema(page, articles.get(path))))
        else:
            print(f"Existing structured data retained: {path}", file=sys.stderr)
        channel = UPDATES if path == "/" else path if path in FEEDS else article_feed(path)
        if channel:
            if not page.rss:
                additions.append(rss_link(channel))
            elif page.rss != [SITE + FEEDS[channel][0]]:
                raise ValueError(f"{path}: conflicting RSS autodiscovery")
        source = page.source
        if additions:
            newline = "\r\n" if "\r\n" in source else "\n"
            source = insert_block(source, "</head>", HEAD_MARKER, newline.join(additions))
        if path == "/":
            source = common_navigation(source, header=True)
            source = limit_home_watch(watch_summary(source, home_watch))
        elif path == "/paper-watch/":
            source = watch_summary(source, listing_watch)
        outputs[source_path(path)] = analytics_head(common_navigation(source)).encode("utf-8")
    return outputs


def write_generated(target, content):
    target.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=target.parent, delete=False) as temporary:
        path = Path(temporary.name)
    try:
        path.write_bytes(content)
        path.replace(target)
    finally:
        path.unlink(missing_ok=True)


def check_html_coverage(root):
    """Flag newly tracked HTML omitted from the canonical registry."""
    entries = publishing_entries(root)
    registered = {source_path(path).as_posix() for path in entries}
    raw = subprocess.check_output(["git", "-C", str(root), "ls-files", "-z", "--", "*.html"])
    unresolved = []
    for file in raw.decode("utf-8").split(chr(0)):
        if not file or file in registered:
            continue
        html = (root / file).read_text(encoding="utf-8")
        path = "/" + file.removesuffix("index.html")
        page = Page(path, html)
        name = Path(file).name
        if re.fullmatch(r"google[0-9a-f]+\.html", name) and html.strip() == "google-site-verification: " + name:
            continue
        if file.startswith("postagbstarjp/") and page.excluded:
            target = path.removeprefix("/postagbstarjp")
            if target in entries and page.canonicals == [SITE + target]:
                continue
        if (file == "resources/ai-tools/numerical-astrophysics/index.html" and page.excluded
                and page.canonicals == [SITE + "/resources/numerical-astrophysics/"]):
            continue
        if page.excluded and re.search(r"<!-- site-publish exclude: \S[^\n]* -->", html):
            continue
        unresolved.append(file)
    if unresolved:
        raise ValueError("Unclassified tracked HTML outside sitemap: " + ", ".join(unresolved))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("command", choices=("generate", "check", "dates"))
    args = cli.parse_args()
    try:
        if args.command == "check":
            check_html_coverage(ROOT)
        date_rows = [] if args.command == "dates" else None
        outputs = build(ROOT, datetime.now(SITE_ZONE), date_rows)
        if date_rows is not None:
            print(json.dumps(date_rows, ensure_ascii=False, indent=2))
            return 0
        changed = []
        for path, content in outputs.items():
            target = ROOT / path
            if target.is_file() and target.read_bytes() == content:
                continue
            changed.append(path.as_posix())
        if changed and args.command == "check":
            print("Stale generated files:\n" + "\n".join(changed), file=sys.stderr)
            return 1
        for name in changed:
            path = Path(name)
            target = ROOT / path
            write_generated(target, outputs[path])
        print(f"{args.command}: {len(outputs)} files checked, {len(changed)} regenerated")
        return 0
    except (ValueError, OSError, ET.ParseError, subprocess.SubprocessError) as exc:
        print(exc, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
