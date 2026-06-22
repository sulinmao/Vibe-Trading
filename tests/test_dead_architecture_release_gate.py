"""Test v95.0: Dead Architecture Release Gate."""
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent


class TestDeadArchitectureReleaseGate(unittest.TestCase):
    """Validate v95.0 release gate."""

    def test_all_audit_docs_exist(self):
        docs = [
            "docs/never_implemented_architecture_audit_v94_6.md",
            "docs/contract_usage_audit_v94_7.md",
            "docs/governance_density_audit_v94_8.md",
            "docs/dead_architecture_registry_v94_9.md",
            "docs/release_snapshot_v95_0_dead_architecture.md",
        ]
        for doc in docs:
            self.assertTrue((PROJECT_ROOT / doc).exists(), f"Missing {doc}")

    def test_all_contracts_exist(self):
        contracts = [
            "contracts/dead_architecture_release_gate_contract.md",
        ]
        for c in contracts:
            self.assertTrue((PROJECT_ROOT / c).exists(), f"Missing {c}")

    def test_all_tests_exist(self):
        tests = [
            "tests/test_never_implemented_architecture_audit.py",
            "tests/test_contract_usage_audit.py",
            "tests/test_governance_density_audit.py",
            "tests/test_dead_architecture_registry.py",
            "tests/test_dead_architecture_release_gate.py",
        ]
        for t in tests:
            self.assertTrue((PROJECT_ROOT / t).exists(), f"Missing {t}")

    def test_release_snapshot_has_verification_table(self):
        text = (PROJECT_ROOT / "docs/release_snapshot_v95_0_dead_architecture.md").read_text(encoding="utf-8")
        self.assertIn("v94.6", text)
        self.assertIn("v94.7", text)
        self.assertIn("v94.8", text)
        self.assertIn("v94.9", text)
        self.assertIn("PASS", text)

    def test_release_gate_contract_has_contract_id(self):
        text = (PROJECT_ROOT / "contracts/dead_architecture_release_gate_contract.md").read_text(encoding="utf-8")
        self.assertIn("DEAD_ARCHITECTURE_RELEASE_GATE_CONTRACT", text)

    def test_project_status_exists(self):
        self.assertTrue((PROJECT_ROOT / "PROJECT_STATUS.md").exists())

    def test_validation_exists(self):
        self.assertTrue((PROJECT_ROOT / "VALIDATION.md").exists())

    def test_mandatory_findings_in_snapshot(self):
        text = (PROJECT_ROOT / "docs/release_snapshot_v95_0_dead_architecture.md").read_text(encoding="utf-8")
        self.assertIn("Abandoned items", text)
        self.assertIn("Superseded items", text)
        self.assertIn("Unreferenced contracts", text)
        self.assertIn("Frozen items", text)
