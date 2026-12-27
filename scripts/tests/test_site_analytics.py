"""One pinned, institutional counter on the public pages."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[2]

class InstitutionalAudience(unittest.TestCase):
    def test_exactly_one_pinned_script(self):
        config = (ROOT / "observablehq.config.js").read_text(encoding="utf-8")
        self.assertIn('root: "app"', config)
        self.assertIn('base: "/dashboard-gobierno/"', config)
        self.assertEqual(config.count("audiencia-v1.js"), 1)
        self.assertRegex(config, r'<script defer src="https://idealab2026\.github\.io/audiencia-v1\.js" integrity="sha384-[a-zA-Z0-9+/]{64}" crossorigin="anonymous" referrerpolicy="no-referrer"></script>')
        self.assertNotRegex(config.lower(), r'cloudflareinsights|data-cf-beacon|goatcounter|google-analytics|googletagmanager|visitor_id|apikey')

    def test_no_other_counters_on_pages(self):
        self.assertFalse((ROOT / "app/components/site-analytics.js").exists())
        for page in (ROOT / "app").glob("*.md"):
            self.assertNotRegex(page.read_text(encoding="utf-8").lower(), r'installsiteanalytics|site-analytics\.js|audiencia-v1\.js|goatcounter|cloudflareinsights')
        self.assertIn("Google Apps Script", (ROOT / "app/metodologia.md").read_text())

    def test_custom_sankey_events_are_only_local_hooks(self):
        code = (ROOT / "app/components/public-finance-sankey.js").read_text()
        self.assertIn('new CustomEvent("idealab:analytics"', code)
        self.assertNotRegex(code, r'goatcounter|audiencia-v1\.js|script\.google\.com')
