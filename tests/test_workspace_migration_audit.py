"""Test v109.0: Migration Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "workspace_migration_audit_v109_0.md"

class TestMigrationAudit(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_all_objects_audited(self):
        text = DOC.read_text(encoding="utf-8")
        for obj in ["Session", "Review", "Gap", "Thesis", "Evidence", "Timeline", "Journal"]:
            self.assertIn(obj, text, f"Missing: {obj}")

    def test_migration_requirements(self):
        text = DOC.read_text(encoding="utf-8")
        for req in ["schema version", "Migration", "compatibility"]:
            self.assertIn(req, text, f"Missing: {req}")

if __name__ == "__main__":
    unittest.main()
