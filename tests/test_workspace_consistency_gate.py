"""Test v100.3: Workspace Consistency Gate."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "workspace_consistency_gate_v100_3.md"

class TestConsistencyGate(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_id_verification_section(self):
        text = DOC.read_text(encoding="utf-8")
        for id_type in ["Session ID", "Review ID", "Gap ID", "Thesis ID",
                         "Evidence ID", "Timeline Event ID", "Journal Entry ID",
                         "Workflow ID", "Workspace ID"]:
            self.assertIn(id_type, text, f"Missing: {id_type}")

    def test_cross_reference_section(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("Cross-Reference Integrity", text)

    def test_serialization_section(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("Serialization Consistency", text)

    def test_orphan_detection_section(self):
        text = DOC.read_text(encoding="utf-8")
        for orphan in ["Unlinked evidence", "Unlinked timeline events",
                        "Dangling thesis links", "Dangling gap links"]:
            self.assertIn(orphan, text)

    def test_consistency_gaps_identified(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("Consistency Gaps", text)

if __name__ == "__main__":
    unittest.main()
