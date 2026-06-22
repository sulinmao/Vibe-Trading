"""Test v106.0: Workspace Snapshot Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "workspace_snapshot_audit_v106_0.md"

class TestSnapshotAudit(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_all_objects_audited(self):
        text = DOC.read_text(encoding="utf-8")
        for obj in ["Workspace", "Session", "Review", "Gap", "Thesis", "Evidence", "Timeline"]:
            self.assertIn(obj, text, f"Missing: {obj}")

    def test_gaps_identified(self):
        self.assertIn("Current Gaps", DOC.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
