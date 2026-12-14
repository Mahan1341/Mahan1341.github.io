"""Verify the generated pages, navigation and local assets offline."""
from html.parser import HTMLParser
import json
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).parent
SITE = ROOT / "docs"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.urls = []
        self.ids = set()
        self.headings = 0
        self.cards = []
        self.lang = None
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == 'html':
            self.lang = values['lang']
        if tag == 'h1':
            self.headings += 1
        if tag == 'article':
            self.cards.append(values['data-group'])
        if 'id' in values:
            assert values['id'] not in self.ids
            self.ids.add(values['id'])
        for key in ('href','src'):
            if key in values:
                self.urls.append(values[key])


projects = json.loads((ROOT / "projects.json").read_text(encoding="utf-8"))
pages = {"/" + p.relative_to(SITE).as_posix().removesuffix("index.html"): Page(p)
         for p in SITE.rglob("index.html")}
assert len(pages) == 2 * len(projects)
assert next(item['year'] for item in projects if item['slug'] == 'segmentation') == 2025
for prefix in ('', 'en/'):
    detail = (SITE / prefix / 'projects/segmentation/index.html').read_text(encoding="utf-8")
    assert 'Computer Vision &nbsp;/&nbsp; 2025' in detail
for path, page in pages.items():
    lang = 'en' if path.startswith('/en/') else 'ru'
    assert page.lang == lang and page.headings == 1, path
    if path in ('/', '/en/'):
        assert page.cards == [p['group'] for p in projects]
    for href in page.urls:
        u = urlsplit(href)
        assert u.scheme in ('', 'mailto', 'https'), href
        if u.scheme or u.path == '/retail-spend-forecast/':
            continue
        target = u.path or path
        if target in pages:
            assert not u.fragment or u.fragment in pages[target].ids, href
        else:
            assert (SITE / target.lstrip('/')).is_file(), href
for file in SITE.rglob("*.svg"):
    ElementTree.parse(file)
print(f"Verified {len(pages)} pages and {len(projects)} projects per language.")
