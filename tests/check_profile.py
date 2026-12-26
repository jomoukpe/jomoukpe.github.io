"""Offline checks for the profile served directly by GitHub Pages."""

import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
HOME = "https://jomoukpe.me/"


class Profile(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = []
        self.title = ""
        self.in_title = False
        self.feed((ROOT / "index.html").read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))
        self.in_title = tag == "title"

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title += data

    def find(self, tag, **attrs):
        return [a for t, a in self.tags if t == tag and a.items() >= attrs.items()]


class TestProfile(unittest.TestCase):
    def setUp(self):
        self.page = Profile()

    def test_profile(self):
        find = self.page.find
        page, = find("html", itemtype="https://schema.org/ProfilePage")
        person, = find("body", itemprop="mainEntity", itemtype="https://schema.org/Person")
        self.assertIn("itemscope", page)
        self.assertIn("itemscope", person)
        self.assertEqual(person["itemid"], HOME + "#bio")
        self.assertEqual(len(find("section", id="bio")), 1)
        self.assertEqual(len(find("h1", itemprop="name")), 1)
        self.assertEqual(len(find("strong", itemprop="alternateName")), 2)
        self.assertEqual(len(find("p", itemprop="description")), 1)
        links = [a["href"] for a in find("a", itemprop="sameAs")]
        self.assertEqual(len(links), len(set(links)))
        self.assertTrue(all(urlsplit(url).scheme == "https" for url in links))
        self.assertCountEqual([urlsplit(url).hostname for url in links], [
            "scholar.google.com", "orcid.org", "github.com", "www.linkedin.com",
            "huggingface.co", "x.com",
        ])

    def test_preview_fields_match_page(self):
        find = self.page.find

        def meta(**attrs):
            element, = find("meta", **attrs)
            return element["content"]

        for attrs in ({"rel": "canonical"}, {"itemprop": "url"}):
            link, = find("link", **attrs)
            self.assertEqual(link["href"], HOME)
        self.assertEqual(meta(property="og:url"), HOME)
        self.assertEqual(meta(property="og:type"), "profile")
        self.assertEqual(meta(property="og:title"), self.page.title)
        self.assertEqual(meta(property="og:description"), meta(name="description"))
        self.assertEqual(meta(name="twitter:card"), "summary")
        handle = meta(name="twitter:creator").removeprefix("@")
        self.assertEqual(len(find("a", itemprop="sameAs", href="https://x.com/" + handle)), 1)
        photo, = find("img", itemprop="image")
        self.assertIn(photo["alt"], meta(property="og:image:alt"))
        self.assertTrue((ROOT / photo["src"]).is_file())
        self.assertEqual(meta(property="og:image"), urljoin(HOME, photo["src"]))

    def test_sitemap(self):
        self.assertIn("Sitemap: " + HOME + "sitemap.xml", (ROOT / "robots.txt").read_text().splitlines())
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        tree = ElementTree.parse(ROOT / "sitemap.xml")
        urls = [loc.text for loc in tree.findall("s:url/s:loc", ns)]
        pages = [ROOT / "index.html", ROOT / "operating-manual.html",
                 *(ROOT / "literature").rglob("index.html")]
        expected = [HOME + p.relative_to(ROOT).as_posix().removesuffix("index.html") for p in pages]
        self.assertCountEqual(urls, expected)
        self.assertTrue(all(p.is_file() for p in pages))


if __name__ == "__main__":
    unittest.main()
