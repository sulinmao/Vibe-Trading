"""Test v94.9: Dead Architecture Registry."""
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
REGISTRY_DOC = PROJECT_ROOT / "docs" / "dead_architecture_registry_v94_9.md"


class TestDeadArchitectureRegistry(unittest.TestCase):
    """Validate v94.9 registry document."""

    def test_registry_exists(self):
        self.assertTrue(REGISTRY_DOC.exists())

    def test_registry_has_five_sections(self):
        text = REGISTRY_DOC.read_text(encoding="utf-8")
        self.assertIn("## ABANDONED", text)
        self.assertIn("## SUPERSEDED", text)
        self.assertIn("## UNREFERENCED", text)
        self.assertIn("## FROZEN", text)
        self.assertIn("## NEVER_IMPLEMENTED", text)

    def test_every_entry_has_required_fields(self):
        text = REGISTRY_DOC.read_text(encoding="utf-8")
        for section in ["ABANDONED", "SUPERSEDED", "UNREFERENCED", "FROZEN"]:
            section_start = text.find(f"## {section}")
            section_text = text[section_start:text.find("##", section_start + 3)] if text.find("##", section_start + 3) > 0 else text[section_start:]
            self.assertIn("Identifier", section_text)
            self.assertIn("Category", section_text)
            self.assertIn("Source Document", section_text)
            self.assertIn("Reason", section_text)

    def test_summary_counts(self):
        text = REGISTRY_DOC.read_text(encoding="utf-8")
        self.assertIn("ABANDONED | 1", text)
        self.assertIn("SUPERSEDED | 10", text)
        self.assertIn("UNREFERENCED | 4", text)
        self.assertIn("FROZEN | 8", text)
        self.assertIn("NEVER_IMPLEMENTED | 27", text)

    def test_no_deletions_clause(self):
        text = REGISTRY_DOC.read_text(encoding="utf-8")
        self.assertIn("[x] NO deletions", text)
        self.assertIn("[x] NO migrations", text)
