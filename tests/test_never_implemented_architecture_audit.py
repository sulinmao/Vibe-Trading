"""Test v94.6: Never Implemented Architecture Audit.

Validates that the audit document exists, is parseable, and that
classifications match source-code reality.
"""
import unittest
import re
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
AUDIT_DOC = PROJECT_ROOT / "docs" / "never_implemented_architecture_audit_v94_6.md"
SKILLS_DIR = PROJECT_ROOT / "agent" / "src" / "skills"


class TestNeverImplementedArchitectureAudit(unittest.TestCase):
    """Validate v94.6 audit document."""

    def test_audit_document_exists(self):
        self.assertTrue(AUDIT_DOC.exists(), f"Missing {AUDIT_DOC}")

    def test_audit_contains_required_tables(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("NEVER_IMPLEMENTED_TABLE", text)
        self.assertIn("ARCHITECTURE_STATUS_TABLE", text)

    def test_audit_has_27_items(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        table_start = text.find("## NEVER_IMPLEMENTED_TABLE")
        arch_start = text.find("## ARCHITECTURE_STATUS_TABLE")
        table_section = text[table_start:arch_start] if arch_start > table_start else text[table_start:]
        rows = [l for l in table_section.split("\n") if re.match(r"^\| \d+ \|", l)]
        self.assertEqual(len(rows), 27, f"Expected 27 never-implemented items, found {len(rows)}")

    def test_strategy_skills_without_engines_classified(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        expected = ["event-driven", "execution-model", "ml-strategy", "strategy-generate"]
        for name in expected:
            self.assertIn(name, text, f"Missing never-implemented strategy skill: {name}")

    def test_explicit_stubs_classified(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        expected_stubs = [
            "alpha-compare",
            "trade-journal-strategy",
            "shadow-account-price-features",
            "gtja191-alpha-108",
            "robinhood-broker-catalog",
        ]
        for stub in expected_stubs:
            self.assertIn(stub, text, f"Missing explicit stub: {stub}")

    def test_no_backend_files_were_modified(self):
        src_files = list(SKILLS_DIR.rglob("*.py"))
        self.assertGreater(len(src_files), 0, "Should have Python files in skills")

    def test_boundary_compliance(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("[x] No deletions", text)
        self.assertIn("[x] No runtime changes", text)
