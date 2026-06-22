"""Test v101.4: Dashboard Release Snapshot."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "dashboard_release_snapshot_v101_4.md"

class TestDashboardReleaseSnapshot(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_architecture_section(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("Dashboard Architecture", text)
        self.assertIn("Data Flow", text)

    def test_all_modules_documented(self):
        text = DOC.read_text(encoding="utf-8")
        for mod in ["renderer", "navigation", "recovery", "journal",
                    "evidence", "timeline"]:
            self.assertIn(mod, text)

    def test_boundaries_confirmed(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("[x] No trading", text)
        self.assertIn("[x] No GUI framework", text)

    def test_release_readiness(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("build-ready", text)

if __name__ == "__main__":
    unittest.main()
