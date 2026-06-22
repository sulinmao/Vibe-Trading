"""Test v98.0: Evidence Navigation UX Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

class TestEvidenceNavUXAudit(unittest.TestCase):
    def test_audit_exists(self):
        self.assertTrue((PROJECT_ROOT / "docs/evidence_navigation_ux_audit_v98_0.md").exists())

    def test_all_capabilities(self):
        text = (PROJECT_ROOT / "docs/evidence_navigation_ux_audit_v98_0.md").read_text(encoding="utf-8")
        for cap in ["by symbol", "by session", "by thesis", "by gap",
                    "unlinked evidence", "conflicting evidence",
                    "evidence coverage", "missing evidence links"]:
            self.assertIn(cap, text, f"Missing: {cap}")

if __name__ == "__main__":
    unittest.main()
