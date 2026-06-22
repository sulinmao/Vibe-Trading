"""Test v107.0: Research Health Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "research_health_audit_v107_0.md"

class TestResearchHealthAudit(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_all_objects_audited(self):
        text = DOC.read_text(encoding="utf-8")
        for obj in ["Session", "Review", "Gap", "Thesis", "Evidence", "Timeline", "Journal"]:
            self.assertIn(obj, text, f"Missing: {obj}")

    def test_dimensions_covered(self):
        text = DOC.read_text(encoding="utf-8")
        for dim in ["Missing Links", "Stale", "Orphan", "Unresolved"]:
            self.assertIn(dim, text, f"Missing dimension: {dim}")

    def test_gaps_identified(self):
        self.assertIn("Identified Gaps", DOC.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
