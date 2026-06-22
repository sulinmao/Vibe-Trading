"""Test v101.3: Dashboard Consistency Gate."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "dashboard_consistency_gate_v101_3.md"

class TestDashboardConsistencyGate(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_all_widgets_checked(self):
        text = DOC.read_text(encoding="utf-8")
        for w in ["Open Sessions", "Pending Reviews", "Open Gaps",
                  "Recent Evidence", "Timeline Activity", "Journal Activity",
                  "Stale Research", "Recovery Alerts"]:
            self.assertIn(w, text, f"Missing widget check: {w}")

    def test_forbidden_field_audit(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("Forbidden Field Audit", text)

    def test_consistency_verdict(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("[x] No duplicate widget", text)
        self.assertIn("[x] No forbidden fields", text)

if __name__ == "__main__":
    unittest.main()
