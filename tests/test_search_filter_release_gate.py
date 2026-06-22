"""Test v104.5: Search & Filter Release Gate."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class TestSearchFilterReleaseGate(unittest.TestCase):
    def test_all_modules_exist(self):
        for m in ["personal_research_search.py", "personal_research_filters.py",
                  "search_filter_view.py", "personal_research_search_integration.py"]:
            self.assertTrue((PROJECT_ROOT / "src" / m).exists(), f"Missing: {m}")

    def test_docs_exist(self):
        for d in ["search_filter_audit_v104_0.md", "search_filter_release_snapshot_v104_5.md"]:
            self.assertTrue((PROJECT_ROOT / "docs" / d).exists(), f"Missing: {d}")

    def test_contract_exists(self):
        self.assertTrue((PROJECT_ROOT / "contracts" / "search_filter_release_gate_contract.md").exists())

    def test_no_forbidden_in_search(self):
        src = (PROJECT_ROOT / "src" / "personal_research_search.py").read_text().lower()
        for word in ["score", "rank", "recommendation", "prediction", "signal"]:
            self.assertNotIn(word, src)


if __name__ == "__main__":
    unittest.main()
