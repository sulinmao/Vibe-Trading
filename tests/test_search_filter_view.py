"""Test v104.3: Search Filter View."""
import sys, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from search_filter_view import (
    build_search_view_model, build_filter_view_model,
    build_filtered_explorer_view,
)

class TestSearchFilterView(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL", "updated_at": now.isoformat(),
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [{"review_id": "r1", "title": "Q1 review", "created_at": now.isoformat()}],
            "gaps": [{"gap_id": "g1", "description": "missing data", "status": "open", "created_at": now.isoformat()}],
            "theses": [{"thesis_id": "t1", "statement": "growth", "status": "active", "created_at": now.isoformat()}],
            "evidence_items": [{"evidence_id": "e1", "source": "10-K", "type": "filing", "symbol": "AAPL", "thesis_id": "t1"}],
            "timeline_events": [{"event_id": "ev1", "description": "earnings", "symbol": "AAPL", "created_at": now.isoformat(), "session_id": "s1"}],
        }]

    def test_search_view(self):
        vm = build_search_view_model(self.ws, "earnings")
        self.assertEqual(vm["view_type"], "SearchView")
        self.assertGreaterEqual(vm["result_count"], 1)

    def test_filter_view(self):
        vm = build_filter_view_model(self.ws)
        self.assertEqual(vm["view_type"], "FilterView")
        self.assertIn("open_sessions", vm)

    def test_filtered_explorer(self):
        vm = build_filtered_explorer_view(self.ws, "sessions", "s1")
        self.assertEqual(vm["view_type"], "FilteredExplorerView")

    def test_no_gui_imports(self):
        src = (PROJECT_ROOT / "src" / "search_filter_view.py").read_text()
        for imp in ["tkinter", "PySide", "PyQt", "react", "flask"]:
            self.assertNotIn(imp, src.lower())

if __name__ == "__main__":
    unittest.main()
