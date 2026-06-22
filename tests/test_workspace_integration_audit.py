"""Test v100.1: Workspace Integration Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
AUDIT_DOC = PROJECT_ROOT / "docs" / "workspace_integration_audit_v100_1.md"

class TestWorkspaceIntegrationAudit(unittest.TestCase):
    def test_audit_exists(self):
        self.assertTrue(AUDIT_DOC.exists())

    def test_all_workflow_links_covered(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        links = ["Session", "Review", "Gap", "Thesis", "Evidence",
                 "Timeline", "Journal", "Daily Loop", "Recovery"]
        for link in links:
            self.assertIn(link, text, f"Missing workflow link: {link}")

    def test_all_modules_inspected(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        modules = ["research_session.py", "research_review.py", "information_gap.py",
                   "research_thesis.py", "evidence_registry.py", "research_timeline.py",
                   "personal_research_workspace_facade.py", "personal_research_recovery.py",
                   "personal_research_daily_loop.py", "personal_research_journal.py",
                   "evidence_navigation.py", "research_timeline_review.py"]
        for mod in modules:
            self.assertIn(mod, text, f"Missing module: {mod}")

    def test_ownership_boundaries_documented(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("Ownership", text)
        self.assertIn("Inputs", text)
        self.assertIn("Outputs", text)

    def test_persistence_paths_documented(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("Persistence Path", text)

    def test_recovery_paths_documented(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("Recovery Path", text)

    def test_missing_integrations_identified(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("Missing Integration", text)

    def test_boundary_compliance(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("[x] No trading", text)
        self.assertIn("[x] No new architecture", text)

if __name__ == "__main__":
    unittest.main()
