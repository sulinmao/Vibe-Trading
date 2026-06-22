"""Test v106.5: Snapshot Release Gate."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

class TestSnapshotReleaseGate(unittest.TestCase):
    def test_all_modules_exist(self):
        for m in ["personal_research_snapshot.py", "personal_research_archive.py",
                  "personal_research_restore.py", "personal_research_history.py"]:
            self.assertTrue((PROJECT_ROOT / "src" / m).exists(), f"Missing: {m}")

    def test_docs_exist(self):
        for d in ["workspace_snapshot_audit_v106_0.md", "workspace_snapshot_release_v106_5.md"]:
            self.assertTrue((PROJECT_ROOT / "docs" / d).exists(), f"Missing: {d}")

    def test_contract_exists(self):
        self.assertTrue((PROJECT_ROOT / "contracts" /
                        "workspace_snapshot_release_gate_contract.md").exists())

    def test_no_forbidden_in_snapshot(self):
        src = (PROJECT_ROOT / "src" / "personal_research_snapshot.py").read_text().lower()
        for w in ["recommendation", "prediction", "signal", "target_price", "score", "rank"]:
            self.assertNotIn(w, src)

if __name__ == "__main__":
    unittest.main()
