"""Test v102.0: Dashboard GUI Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
AUDIT_DOC = PROJECT_ROOT / "docs" / "dashboard_gui_audit_v102_0.md"

class TestDashboardGUIAudit(unittest.TestCase):
    def test_audit_exists(self):
        self.assertTrue(AUDIT_DOC.exists())

    def test_framework_inventory(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("GUI Framework", text)

    def test_integration_strategy_documented(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("GUI-agnostic view adapters", text)

    def test_all_referenced_modules_listed(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        modules = ["dashboard_renderer", "dashboard_navigation",
                    "dashboard_recovery", "dashboard_journal",
                    "dashboard_evidence", "dashboard_timeline"]
        for m in modules:
            self.assertIn(m, text, f"Missing: {m}")

    def test_insertion_points_documented(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        for point in ["app/main.py", "app/dashboard_view.py",
                       "app/dashboard_detail_views.py", "app/dashboard_refresh.py"]:
            self.assertIn(point, text, f"Missing: {point}")

    def test_boundary_compliance(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("[x] No new architecture", text)
        self.assertIn("[x] No prediction", text)

if __name__ == "__main__":
    unittest.main()
