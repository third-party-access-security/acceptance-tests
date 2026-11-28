"""Links on the generated site that lead to other sites must open in a new tab.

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


if __name__ == "__main__":
    unittest.main()
