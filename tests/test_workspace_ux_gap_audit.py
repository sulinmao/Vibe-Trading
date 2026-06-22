"""Test v96.0: Workspace UX Gap Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
AUDIT_DOC = PROJECT_ROOT / "docs" / "workspace_ux_gap_audit_v96_0.md"

class TestWorkspaceUXGapAudit(unittest.TestCase):
    """Validate v96.0 audit document."""

    def test_audit_document_exists(self):
        self.assertTrue(AUDIT_DOC.exists(), f"Missing {AUDIT_DOC}")

    def test_all_12_steps_documented(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        steps = ["Create a session", "Attach evidence", "Write review",
                 "Create gap", "Create thesis", "Create timeline event",
                 "Build journal entry", "Save/load workspace",
                 "Reopen prior session", "Produce daily brief",
                 "View unresolved items", "Export/read a local summary"]
        for step in steps:
            self.assertIn(step, text, f"Missing step: {step}")

    def test_all_12_modules_listed(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        modules = ["research_workspace_session_flow", "research_workspace_navigator",
                   "research_workspace_persistence", "research_workspace_brief",
                   "personal_research_journal", "personal_workspace_adapter",
                   "research_session", "research_review", "information_gap",
                   "research_thesis", "evidence_registry", "research_timeline"]
        for mod in modules:
            self.assertIn(mod, text, f"Missing module: {mod}")

    def test_core_objects_documented(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        objects = ["Session", "Review", "Gap", "Thesis", "Evidence",
                   "Timeline Event", "Journal Entry", "Workspace", "Daily Brief"]
        for obj in objects:
            self.assertIn(obj, text, f"Missing object: {obj}")

    def test_boundary_compliance(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("[x] No trading", text)
        self.assertIn("[x] No recommendation", text)
        self.assertIn("[x] No Research OS revival", text)
        self.assertIn("[x] No Enterprise", text)

if __name__ == "__main__":
    unittest.main()
