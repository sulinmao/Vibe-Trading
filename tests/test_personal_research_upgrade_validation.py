"""Test v109.4: Upgrade Validation Runtime."""
import sys, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_upgrade_validation import (
    validate_upgrade, validate_post_upgrade_integrity,
    validate_post_upgrade_links, build_upgrade_report,
)

class TestUpgradeValidation(unittest.TestCase):
    def setUp(self):
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "theses": [{"thesis_id": "t1", "statement": "growth"}],
            "evidence_items": [{"evidence_id": "e1", "source": "10-K", "thesis_id": "t1"}],
            "reviews": [], "gaps": [], "timeline_events": [],
        }]

    def test_validate_upgrade(self):
        r = validate_upgrade(self.ws)
        self.assertEqual(r["report_type"], "UpgradeValidation")
        self.assertTrue(r["migration_success"])
        self.assertTrue(r["upgrade_safe"])

    def test_post_upgrade_integrity(self):
        findings = validate_post_upgrade_integrity(self.ws[0])
        self.assertEqual(len(findings), 0)

    def test_post_upgrade_links(self):
        findings = validate_post_upgrade_links(self.ws[0])
        self.assertEqual(len(findings), 0)

    def test_upgrade_report(self):
        r = build_upgrade_report(self.ws)
        self.assertIn("details", r)

if __name__ == "__main__":
    unittest.main()
