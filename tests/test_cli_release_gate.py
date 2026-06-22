"""Test v110.5: CLI Release Gate."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

class TestCLIReleaseGate(unittest.TestCase):
    def test_all_cli_exist(self):
        for m in ["workspace_cli.py", "search_cli.py", "reporting_cli.py", "snapshot_cli.py"]:
            self.assertTrue((PROJECT_ROOT / "scripts" / m).exists(), f"Missing: {m}")

    def test_docs_exist(self):
        for d in ["cli_workspace_audit_v110_0.md", "cli_release_snapshot_v110_5.md"]:
            self.assertTrue((PROJECT_ROOT / "docs" / d).exists(), f"Missing: {d}")

    def test_contract_exists(self):
        self.assertTrue((PROJECT_ROOT / "contracts" / "cli_release_gate_contract.md").exists())

if __name__ == "__main__":
    unittest.main()
