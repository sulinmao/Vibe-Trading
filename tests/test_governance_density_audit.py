"""Test v94.8: Governance Density Audit."""
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
AUDIT_DOC = PROJECT_ROOT / "docs" / "governance_density_audit_v94_8.md"


class TestGovernanceDensityAudit(unittest.TestCase):
    """Validate v94.8 audit document."""

    def test_audit_document_exists(self):
        self.assertTrue(AUDIT_DOC.exists())

    def test_contains_required_tables(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("Raw Counts", text)
        self.assertIn("Ratios", text)

    def test_ratios_present(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("contracts/runtime", text)
        self.assertIn("tests/runtime", text)
        self.assertIn("governance/runtime", text)
        self.assertIn("docs/runtime", text)

    def test_no_recommendations(self):
        text = AUDIT_DOC.read_text(encoding="utf-8")
        self.assertIn("[x] NO recommendations", text)
        self.assertIn("Observation only", text)
