"""Test v101.2: Dashboard Integration Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "dashboard_integration_audit_v101_2.md"

class TestDashboardIntegrationAudit(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_modules_audited(self):
        text = DOC.read_text(encoding="utf-8")
        for mod in ["dashboard_renderer", "dashboard_navigation",
                    "dashboard_recovery", "dashboard_journal",
                    "dashboard_evidence", "dashboard_timeline"]:
            self.assertIn(mod, text, f"Missing: {mod}")

    def test_boundary_compliance(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("[x] No trading", text)
        self.assertIn("[x] No Research OS", text)

if __name__ == "__main__":
    unittest.main()
