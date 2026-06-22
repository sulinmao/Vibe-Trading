"""Test v100.0: Personal Research Dashboard UX Plan."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

class TestDashboardUXPlan(unittest.TestCase):
    def test_plan_exists(self):
        self.assertTrue((PROJECT_ROOT / "docs/personal_research_dashboard_ux_plan_v100_0.md").exists())

    def test_allowed_sections(self):
        text = (PROJECT_ROOT / "docs/personal_research_dashboard_ux_plan_v100_0.md").read_text(encoding="utf-8")
        allowed = ["Open sessions", "Unresolved gaps", "Recent evidence",
                   "Recent timeline events", "Journal entries", "Stale research",
                   "Unlinked evidence", "Incomplete workspace links", "Daily loop summary"]
        for section in allowed:
            self.assertIn(section, text, f"Missing allowed section: {section}")

    def test_boundary_compliance(self):
        text = (PROJECT_ROOT / "docs/personal_research_dashboard_ux_plan_v100_0.md").read_text(encoding="utf-8")
        self.assertIn("[x] No trading", text)

if __name__ == "__main__":
    unittest.main()
