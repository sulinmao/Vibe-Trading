"""Test v94.7: Contract Usage Audit."""
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
AUDIT_DOC = PROJECT_ROOT / "docs" / "contract_usage_audit_v94_7.md"
SKILLS_DIR = PROJECT_ROOT / "agent" / "src" / "skills"


class TestContractUsageAudit(unittest.TestCase):
    """Validate v94.7 audit document."""

    def test_audit_document_exists(self):
        self.assertTrue(AUDIT_DOC.exists())

    def test_all_skills_accounted(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        skill_dirs = [d.name for d in sorted(SKILLS_DIR.iterdir()) if d.is_dir()]
        for skill in skill_dirs:
            self.assertIn(skill, text, f"Skill {skill} not found in audit")

    def test_77_total_contracts(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("**Total** | **77**", text)

    def test_4_unreferenced(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("UNREFERENCED", text)
        unreferenced = ["event-driven", "execution-model", "ml-strategy", "strategy-generate"]
        for u in unreferenced:
            self.assertIn(u, text)

    def test_status_counts(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("ACTIVE (with runtime) | 18", text)
        self.assertIn("DOCUMENT_ONLY | 55", text)
        self.assertIn("UNREFERENCED (strategy, no runtime) | 4", text)
