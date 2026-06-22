"""Test v103.0: Workspace Explorer Architecture Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "workspace_explorer_audit_v103_0.md"

class TestWorkspaceExplorerAudit(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_all_objects_audited(self):
        text = DOC.read_text(encoding="utf-8")
        for obj in ["Workspace", "Session", "Review", "Gap", "Thesis",
                     "Evidence", "Timeline", "Journal"]:
            self.assertIn(obj, text, f"Missing: {obj}")

    def test_gaps_identified(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("Gaps Found", text)

    def test_boundary_compliance(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("[x] No runtime changes", text)

if __name__ == "__main__":
    unittest.main()
