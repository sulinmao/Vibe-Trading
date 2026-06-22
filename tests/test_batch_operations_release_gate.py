"""Test v108.5: Batch Operations Release Gate."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

class TestBatchOpsReleaseGate(unittest.TestCase):
    def test_all_modules_exist(self):
        for m in ["personal_research_batch_archive.py", "personal_research_batch_restore.py",
                  "personal_research_batch_export.py", "personal_research_maintenance.py"]:
            self.assertTrue((PROJECT_ROOT / "src" / m).exists(), f"Missing: {m}")

    def test_docs_exist(self):
        for d in ["batch_operations_audit_v108_0.md", "batch_operations_release_v108_5.md"]:
            self.assertTrue((PROJECT_ROOT / "docs" / d).exists(), f"Missing: {d}")

    def test_contract_exists(self):
        self.assertTrue((PROJECT_ROOT / "contracts" / "batch_operations_release_gate_contract.md").exists())

    def test_no_forbidden(self):
        src = (PROJECT_ROOT / "src" / "personal_research_maintenance.py").read_text().lower()
        for w in ["recommendation", "prediction", "signal", "delete", "remove"]:
            self.assertNotIn(w, src)

if __name__ == "__main__":
    unittest.main()
