"""Checks public resource paths, catalog and Pages source without network."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import csv
import json
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
REPO = "https://github.com/autonomylife/autonomy/blob/main/"
BASE = "https://autonomylife.github.io/autonomy/"

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.description = False
        self.title = False
        self.lang = False
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == "a" or tag == "link":
            self.links.append(d.get("href", ""))
        if tag == "script" and "src" in d:
            self.links.append(d["src"])
        if tag == "meta" and d.get("name") == "description":
            self.description = bool(d.get("content"))
        if tag == "title":
            self.title = True
        if tag == "html":
            self.lang = d.get("lang") == "en"

pages = sorted(DOCS.rglob("*.html"))
assert len(pages) >= 5
for path in pages:
    data = path.read_text()
    parser = Page()
    parser.feed(data)
    assert parser.description and parser.title and parser.lang, path
    for target in parser.links:
        parsed = urlsplit(target)
        if not parsed.scheme and not parsed.netloc and parsed.path:
            resolved = (path.parent / parsed.path).resolve()
            assert resolved.is_relative_to(DOCS) and resolved.exists(), (path, target)
    for value in re.findall(r'<script type="application/ld\+json">(.*?)</script>', data):
        json.loads(value)
print(f"PASS: {len(pages)} static HTML pages with metadata and valid local links")

catalog = json.loads((ROOT / "resources.json").read_text())
assert len(catalog["resources"]) == 4
assert len({r["id"] for r in catalog["resources"]}) == 4
for resource in catalog["resources"]:
    for key in ["source_url", "download_url", "tool_url"]:
        if key in resource:
            url = resource[key]
            assert url.startswith(REPO) and (ROOT / url.removeprefix(REPO)).is_file(), url
print("PASS: resource catalog, four distinct entries and all source files")

for relative in ("llms.txt", "resources.json", "downloads/household-readiness-review.csv", "tools/power-runtime/index.html"):
    assert (ROOT / relative).read_bytes() == (DOCS / relative).read_bytes(), relative
print("PASS: four exact public resource mirrors")

ns = {"s":"http://www.sitemaps.org/schemas/sitemap/0.9"}
locs = [x.text for x in ET.parse(DOCS / "sitemap.xml").findall("s:url/s:loc", ns)]
assert len(locs) == len(set(locs)) == len(pages)
for url in locs:
    assert url.startswith(BASE)
    assert (DOCS / (url.removeprefix(BASE) or "index.html")).is_file(), url
print("PASS: sitemap, all five unique pages")

with (ROOT / "downloads/household-readiness-review.csv").open(newline="") as f:
    rows = list(csv.reader(f))
assert len(rows) == 5 and all(len(row) == 6 for row in rows)
assert all(not any(row) for row in rows[1:])
print("PASS: blank CSV, no household data")

for path in sorted(ROOT.glob("*.md")) + sorted((ROOT / "guides").glob("*.md")):
    for target in re.findall(r'\]\(([^)]+)\)', path.read_text()):
        parsed = urlsplit(target)
        if not parsed.scheme and parsed.path:
            assert (path.parent / parsed.path).exists(), (path, target)
print("PASS: Markdown resource links")
