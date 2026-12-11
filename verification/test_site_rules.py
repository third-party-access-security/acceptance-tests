"""Links on the generated site that lead to other sites must open in a new tab,
every page must carry link-preview tags that point at a real image, and the
downloadable checklist must match the current core cases.

These checks call the site builder's link rule directly and also scan the
committed pages in site/.
"""
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from build_site import external_links  # noqa: E402


class ExternalLinkRule(unittest.TestCase):
    def test_external_links_open_in_new_tab_and_internal_links_do_not(self):
        text = ('<a href="https://example.org/x">x</a> <a class="read" href="http://example.org">y</a> '
                '<a href="tpa-2.html">z</a> <a href="#items">w</a>')
        out = external_links(text)
        self.assertEqual(out.count('target="_blank" rel="noopener noreferrer"'), 2)
        self.assertIn('<a href="tpa-2.html">', out)
        self.assertIn('<a href="#items">', out)
        self.assertEqual(external_links(out), out)

    def test_committed_pages_have_no_external_link_without_new_tab(self):
        tag = re.compile(r'<a\b[^>]*\bhref="https?://[^"]*"[^>]*>')
        missing = [(page.name, link) for page in sorted((ROOT / "site").glob("*.html"))
                   for link in tag.findall(page.read_text())
                   if 'target="_blank"' not in link or 'rel="noopener noreferrer"' not in link]
        self.assertEqual(missing, [])


class LinkPreview(unittest.TestCase):
    def test_every_page_has_preview_tags_and_the_image_exists(self):
        image = ROOT / "site" / "og.png"
        header = image.read_bytes()[:24]
        self.assertEqual(header[:8], b"\x89PNG\r\n\x1a\n")
        self.assertEqual((int.from_bytes(header[16:20], "big"), int.from_bytes(header[20:24], "big")), (1200, 627))
        for page in sorted((ROOT / "site").glob("*.html")):
            text = page.read_text()
            for tag in ('property="og:title"', 'property="og:description"',
                        'property="og:image" content="https://thirdpartyaccess.org/og.png"',
                        'name="twitter:card" content="summary_large_image"', 'rel="canonical"'):
                self.assertIn(tag, text, page.name)


class Checklist(unittest.TestCase):
    def test_checklist_files_match_the_core_cases(self):
        import subprocess
        run = subprocess.run([sys.executable, "-I", str(ROOT / "tools/build_checklist.py"), "--check"],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)


class StandardsCorrespondence(unittest.TestCase):
    def test_standards_page_matches_crosswalk_and_covers_every_item(self):
        import subprocess
        run = subprocess.run([sys.executable, "-I", str(ROOT / "tools/render_standards.py"), "--check"],
                             capture_output=True, text=True)
        self.assertEqual(run.returncode, 0, run.stdout + run.stderr)


class Sitemap(unittest.TestCase):
    def test_sitemap_lists_each_canonical_page_once_and_no_duplicates(self):
        import xml.etree.ElementTree as ET
        ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
        root = ET.parse(ROOT / "site" / "sitemap.xml").getroot()
        self.assertEqual(root.tag, ns + "urlset")
        urls = [loc.text for loc in root.iter(ns + "loc")]
        self.assertEqual(len(urls), len(set(urls)))
        canonical = re.compile(r'<link rel="canonical" href="([^"]+)">')
        expected = {canonical.search((ROOT / "site" / name).read_text()).group(1)
                    for name in ["index.html", "mapping.html", "glossary.html"]
                    + ["tpa-%d.html" % n for n in range(1, 11)]}
        self.assertEqual(set(urls), expected)
        self.assertNotIn("https://thirdpartyaccess.org/index.html", urls)
        self.assertNotIn("https://thirdpartyaccess.org/print.html", urls)


class DeployWorker(unittest.TestCase):
    def test_worker_serves_every_site_file(self):
        worker = (ROOT / "deploy/worker.js").read_text()
        block = worker[worker.index("const FILES = {"):worker.index("};", worker.index("const FILES = {"))]
        listed = set(re.findall(r'^  "([^"]+)": "', block, re.M))
        present = {p.name for p in (ROOT / "site").iterdir() if p.is_file()}
        self.assertEqual(sorted(present - listed), [], "site files the Worker would not serve")
        self.assertEqual(sorted(listed - present), [], "Worker lists files that site/ does not have")


if __name__ == "__main__":
    unittest.main()
