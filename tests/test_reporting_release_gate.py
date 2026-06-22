"""Test v105.5: Reporting & Export Release Gate."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class TestReportingReleaseGate(unittest.TestCase):
    def test_all_modules_exist(self):
        for m in ["personal_research_reporting.py", "personal_research_export.py",
                  "reporting_view.py", "personal_research_reporting_integration.py"]:
            self.assertTrue((PROJECT_ROOT / "src" / m).exists(), f"Missing: {m}")

    def test_docs_exist(self):
        for d in ["reporting_export_audit_v105_0.md", "reporting_release_snapshot_v105_5.md"]:
            self.assertTrue((PROJECT_ROOT / "docs" / d).exists(), f"Missing: {d}")

    def test_contract_exists(self):
        self.assertTrue((PROJECT_ROOT / "contracts" / "reporting_release_gate_contract.md").exists())

    def test_no_forbidden_in_reporting(self):
        src = (PROJECT_ROOT / "src" / "personal_research_reporting.py").read_text().lower()
        for word in ["recommendation", "prediction", "signal", "target_price"]:
            self.assertNotIn(word, src)

    def test_no_forbidden_in_export(self):
        src = (PROJECT_ROOT / "src" / "personal_research_export.py").read_text().lower()
        for word in ["pdf", "fpdf", "weasyprint", "reportlab"]:
            self.assertNotIn(word, src)


if __name__ == "__main__":
    unittest.main()
