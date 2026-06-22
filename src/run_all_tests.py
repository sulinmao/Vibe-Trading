"""Run all test suites and return aggregated results."""
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

TEST_MODULES = [
    "tests.test_never_implemented_architecture_audit",
    "tests.test_contract_usage_audit",
    "tests.test_governance_density_audit",
    "tests.test_dead_architecture_registry",
    "tests.test_dead_architecture_release_gate",
    "tests.test_architecture_freeze_baseline",
    "tests.test_legacy_family_freeze_gate",
    "tests.test_governance_recovery_gate",
]

def main():
    cmd = [sys.executable, "-m", "unittest"] + TEST_MODULES + ["-v"]
    result = subprocess.run(cmd, cwd=str(PROJECT_ROOT))
    return result.returncode

if __name__ == "__main__":
    sys.exit(main())
