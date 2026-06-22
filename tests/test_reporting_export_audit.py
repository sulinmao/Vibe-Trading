"""Test v105.0: Reporting & Export Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "reporting_export_audit_v105_0.md"

class TestReportingExportAudit(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_all_objects_audited(self):
        text = DOC.read_text(encoding="utf-8")
        for obj in ["Session", "Review", "Gap", "Thesis", "Evidence", "Timeline", "Journal"]:
            self.assertIn(obj, text, f"Missing: {obj}")

    def test_export_formats_audited(self):
        text = DOC.read_text(encoding="utf-8")
        for fmt in ["JSON dict", "JSON file", "Markdown"]:
            self.assertIn(fmt, text, f"Missing format: {fmt}")

    def test_gaps_identified(self):
        self.assertIn("Gaps", DOC.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
