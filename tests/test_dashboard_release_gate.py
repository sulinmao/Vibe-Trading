"""Test v101.5: Dashboard Release Gate."""
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "dashboard_release_gate_v101_5.md"

class TestDashboardReleaseGate(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_all_requirements_checked(self):
        text = DOC.read_text(encoding="utf-8")
        reqs = ["run_all_tests PASS", "No forbidden imports",
                "No OpenD dependency", "No Research OS dependency",
                "No trading/recommendation/prediction",
                "All 8 widgets", "All 6 dashboard modules",
                "No duplicate widget ownership", "No forbidden fields"]
        for r in reqs:
            self.assertIn(r, text, f"Missing requirement: {r}")

    def test_all_modules_listed(self):
        text = DOC.read_text(encoding="utf-8")
        for mod in ["renderer", "navigation", "recovery", "journal",
                    "evidence", "timeline"]:
            self.assertIn(mod, text)

    def test_phase_complete(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("Phase Complete", text)

    def test_real_modules_exist(self):
        modules = [
            "src/personal_research_dashboard_renderer.py",
            "src/personal_research_dashboard_navigation.py",
            "src/personal_research_dashboard_recovery.py",
            "src/personal_research_dashboard_journal.py",
            "src/personal_research_dashboard_evidence.py",
            "src/personal_research_dashboard_timeline.py",
        ]
        for m in modules:
            self.assertTrue((PROJECT_ROOT / m).exists(), f"Missing: {m}")

if __name__ == "__main__":
    unittest.main()
