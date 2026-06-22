"""Test v105.3: Reporting View Adapter."""
import sys, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from reporting_view import build_report_view_model, build_export_view_model

class TestReportingView(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [], "gaps": [], "theses": [],
            "evidence_items": [], "timeline_events": [],
        }]

    def test_report_view(self):
        vm = build_report_view_model(self.ws)
        self.assertEqual(vm["view_type"], "ReportView")
        for key in ["workspace", "sessions", "gaps", "theses", "evidence", "timeline"]:
            self.assertIn(key, vm)

    def test_export_view(self):
        vm = build_export_view_model(self.ws)
        self.assertEqual(vm["view_type"], "ExportView")
        self.assertIn("json", vm["available_formats"])

    def test_no_gui_imports(self):
        src = (PROJECT_ROOT / "src" / "reporting_view.py").read_text()
        for imp in ["tkinter", "PySide", "PyQt", "react"]:
            self.assertNotIn(imp, src.lower())

if __name__ == "__main__":
    unittest.main()
