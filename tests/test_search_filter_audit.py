"""Test v104.0: Search & Filter Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "search_filter_audit_v104_0.md"

class TestSearchFilterAudit(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_all_objects_audited(self):
        text = DOC.read_text(encoding="utf-8")
        for obj in ["Session", "Review", "Gap", "Thesis", "Evidence", "Timeline", "Journal"]:
            self.assertIn(obj, text, f"Missing: {obj}")

    def test_gaps_identified(self):
        self.assertIn("Gap Analysis", DOC.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
