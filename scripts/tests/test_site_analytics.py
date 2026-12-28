"""One pinned, institutional counter on the public pages."""
from pathlib import Path
import re
import subprocess
import unittest

ROOT = Path(__file__).resolve().parents[2]

class InstitutionalAudience(unittest.TestCase):
    def test_exactly_one_pinned_script(self):
        config = (ROOT / "observablehq.config.js").read_text(encoding="utf-8")
        self.assertIn('root: "app"', config)
        self.assertIn('base: "/dashboard-gobierno/"', config)
        self.assertEqual(config.count("audiencia-v2.js"), 1)
        self.assertRegex(config, r'counter\.integrity = "sha384-[a-zA-Z0-9+/]{64}"')
        self.assertNotRegex(config.lower(), r'cloudflareinsights|data-cf-beacon|goatcounter|google-analytics|googletagmanager|visitor_id|apikey')

    def test_async_public_origin_only(self):
        # A local build must work offline, even if GitHub Pages is unreachable.
        subprocess.run(["node", "--input-type=module", "-e", r"""
            import assert from "node:assert/strict";
            import vm from "node:vm";
            import config from "./observablehq.config.js";
            const loader = config.head.match(/<script>([\s\S]*?)<\/script>/)[1];
            for (const origin of ["http://127.0.0.1:8000", "https://example.org", "https://idealab2026.github.io"]) {
              const scripts = [];
              const document = {createElement: tag => ({tag}), head: {appendChild: s => scripts.push(s)}};
              vm.runInNewContext(loader, {location:{origin},document});
              if (origin === "https://idealab2026.github.io") {
                assert.equal(scripts.length, 1);
                const s = scripts[0];
                assert.equal(s.tag, "script");
                assert.equal(s.async, true);
                assert.equal(s.src, origin + "/audiencia-v2.js");
                assert.equal(s.integrity, "sha384-tyx3lApXxAONoR7s+d4IQcegDIUCnAzt3sMOL5oOiedXdRahQD/Wsqu0OQHtcJds");
                assert.equal(s.crossOrigin, "anonymous");
                assert.equal(s.referrerPolicy, "no-referrer");
              } else assert.equal(scripts.length, 0);
            }
        """], cwd=ROOT, check=True)

    def test_no_other_counters_on_pages(self):
        self.assertFalse((ROOT / "app/components/site-analytics.js").exists())
        for page in (ROOT / "app").glob("*.md"):
            self.assertNotRegex(page.read_text(encoding="utf-8").lower(), r'installsiteanalytics|site-analytics\.js|audiencia-v[12]\.js|goatcounter|cloudflareinsights')
        self.assertIn("Google Apps Script", (ROOT / "app/metodologia.md").read_text())

    def test_custom_sankey_events_are_only_local_hooks(self):
        code = (ROOT / "app/components/public-finance-sankey.js").read_text()
        self.assertIn('new CustomEvent("idealab:analytics"', code)
        self.assertNotRegex(code, r'goatcounter|audiencia-v[12]\.js|script\.google\.com')
