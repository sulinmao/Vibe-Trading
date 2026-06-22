"""Test v103.4: Explorer View Layer."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from workspace_explorer_view import (
    build_explorer_view_model, build_detail_view_model,
)


class TestExplorerView(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.workspaces = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [{"review_id": "r1", "title": "R1", "status": "pending",
                         "created_at": now.isoformat()}],
            "gaps": [{"gap_id": "g1", "description": "G1", "status": "open",
                      "created_at": now.isoformat()}],
            "theses": [{"thesis_id": "t1", "statement": "T1", "status": "active",
                        "created_at": now.isoformat()}],
            "evidence_items": [{"evidence_id": "e1", "source": "10-K", "type": "filing",
                                "symbol": "AAPL", "thesis_id": "t1"}],
            "timeline_events": [{"event_id": "ev1", "description": "E1", "symbol": "AAPL",
                                 "created_at": now.isoformat(), "session_id": "s1"}],
        }]

    def test_build_explorer_view_model(self):
        vm = build_explorer_view_model(self.workspaces)
        self.assertEqual(vm["view_type"], "WorkspaceExplorerView")
        self.assertIn("summary", vm)
        self.assertIn("explorer", vm)
        self.assertIn("graph", vm)
        self.assertIn("missing_links", vm)

    def test_build_session_detail(self):
        vm = build_detail_view_model(self.workspaces, "session", "s1")
        self.assertTrue(vm["found"])
        self.assertEqual(vm["detail"]["symbol"], "AAPL")

    def test_build_missing_detail(self):
        vm = build_detail_view_model(self.workspaces, "session", "missing")
        self.assertFalse(vm["found"])
        self.assertIsNone(vm["detail"])

    def test_no_gui_imports(self):
        src = (PROJECT_ROOT / "src" / "workspace_explorer_view.py").read_text()
        for imp in ["tkinter", "PySide", "PyQt", "react", "flask", "django"]:
            self.assertNotIn(f"import {imp}", src.lower())
            self.assertNotIn(f"from {imp}", src.lower())


if __name__ == "__main__":
    unittest.main()
