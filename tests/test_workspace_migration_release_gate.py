"""Test v109.5: Migration Release Gate."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

class TestMigrationReleaseGate(unittest.TestCase):
    def test_all_modules_exist(self):
        for m in ["personal_research_schema_version.py", "personal_research_migration.py",
                  "personal_research_compatibility.py", "personal_research_upgrade_validation.py"]:
            self.assertTrue((PROJECT_ROOT / "src" / m).exists(), f"Missing: {m}")

    def test_docs_exist(self):
        for d in ["workspace_migration_audit_v109_0.md", "workspace_migration_release_v109_5.md"]:
            self.assertTrue((PROJECT_ROOT / "docs" / d).exists(), f"Missing: {d}")

    def test_contract_exists(self):
        self.assertTrue((PROJECT_ROOT / "contracts" / "workspace_migration_release_gate_contract.md").exists())

    def test_no_forbidden(self):
        src = (PROJECT_ROOT / "src" / "personal_research_migration.py").read_text().lower()
        for w in ["delete", "remove", "recommendation", "prediction", "signal"]:
            self.assertNotIn(w, src)

if __name__ == "__main__":
    unittest.main()
