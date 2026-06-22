"""Test v97.0: Research Journal UX Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
AUDIT_DOC = PROJECT_ROOT / "docs" / "research_journal_ux_audit_v97_0.md"

class TestResearchJournalUXAudit(unittest.TestCase):
    def test_audit_exists(self):
        self.assertTrue(AUDIT_DOC.exists())

    def test_all_capabilities_listed(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        caps = ["Session summary", "Review summary", "Gap summary",
                "Thesis summary", "Evidence summary", "Timeline summary",
                "Relationship summary", "Unresolved item summary",
                "Daily journal entry", "Historical journal recovery"]
        for c in caps:
            self.assertIn(c, text, f"Missing capability: {c}")

    def test_boundary_clauses(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("[x] No trading", text)
        self.assertIn("[x] No Research OS revival", text)

if __name__ == "__main__":
    unittest.main()
