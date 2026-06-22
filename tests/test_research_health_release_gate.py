"""Test v107.5: Health Release Gate."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

class TestHealthReleaseGate(unittest.TestCase):
    def test_all_modules_exist(self):
        for m in ["personal_research_integrity.py", "personal_research_health.py",
                  "personal_research_coverage.py", "research_health_view.py"]:
            self.assertTrue((PROJECT_ROOT / "src" / m).exists(), f"Missing: {m}")

    def test_docs_exist(self):
        for d in ["research_health_audit_v107_0.md", "research_health_release_v107_5.md"]:
            self.assertTrue((PROJECT_ROOT / "docs" / d).exists(), f"Missing: {d}")

    def test_contract_exists(self):
        self.assertTrue((PROJECT_ROOT / "contracts" /
                        "research_health_release_gate_contract.md").exists())

    def test_no_forbidden(self):
        src = (PROJECT_ROOT / "src" / "personal_research_health.py").read_text().lower()
        for w in ["recommendation", "prediction", "signal", "target_price", "score", "rank"]:
            self.assertNotIn(w, src)

if __name__ == "__main__":
    unittest.main()
