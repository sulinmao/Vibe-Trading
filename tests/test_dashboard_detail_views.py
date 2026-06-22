"""Test v102.3: Dashboard Detail Views."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "app"))
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from dashboard_detail_views import (
    get_session_detail,
    get_gap_detail,
    get_evidence_detail,
    get_timeline_detail,
    get_journal_detail,
    build_detail_view,
)


class TestDashboardDetailViews(unittest.TestCase):

    def setUp(self):
        now = datetime.now(timezone.utc)
        self.workspaces = [
            {
                "workspace_id": "ws1", "symbol": "AAPL", "purpose": "review",
                "sessions": [{"session_id": "s1", "status": "open",
                              "created_at": now.isoformat()}],
                "gaps": [{"gap_id": "g1", "description": "test gap", "status": "open"}],
                "evidence_items": [
                    {"evidence_id": "e1", "symbol": "AAPL", "source": "10-K",
                     "type": "filing", "session_id": "s1", "gap_id": "g1",
                     "created_at": now.isoformat()},
                ],
                "timeline_events": [
                    {"event_id": "ev1", "symbol": "AAPL", "description": "earnings",
                     "session_id": "s1", "created_at": now.isoformat()},
                ],
                "theses": [], "reviews": [], "journal_entries": [],
            },
        ]

    def test_get_session_detail_found(self):
        detail = get_session_detail(self.workspaces, "s1")
        self.assertEqual(detail["session_id"], "s1")
        self.assertEqual(detail["symbol"], "AAPL")

    def test_get_session_detail_not_found(self):
        detail = get_session_detail(self.workspaces, "nonexistent")
        self.assertIn("error", detail)

    def test_get_gap_detail_found(self):
        detail = get_gap_detail(self.workspaces, "g1")
        self.assertEqual(detail["gap_id"], "g1")

    def test_get_evidence_detail_found(self):
        items = sum((ws.get("evidence_items", []) for ws in self.workspaces), [])
        detail = get_evidence_detail(items, "e1")
        self.assertEqual(detail["evidence_id"], "e1")

    def test_get_timeline_detail_found(self):
        events = sum((ws.get("timeline_events", []) for ws in self.workspaces), [])
        detail = get_timeline_detail(events, "ev1")
        self.assertEqual(detail["event_id"], "ev1")

    def test_get_journal_detail_found(self):
        entries = [{"entry_id": "j1", "symbol": "AAPL", "content": "test entry",
                    "created_at": "2026-01-01T00:00:00Z"}]
        detail = get_journal_detail(entries, "j1")
        self.assertEqual(detail["entry_id"], "j1")

    def test_get_journal_detail_not_found(self):
        detail = get_journal_detail([], "nonexistent")
        self.assertIsNone(detail)

    def test_build_detail_view_dispatches(self):
        result = build_detail_view(self.workspaces, "session", "s1")
        self.assertEqual(result["session_id"], "s1")

    def test_build_detail_view_unknown_type(self):
        result = build_detail_view(self.workspaces, "unknown", "x")
        self.assertIn("error", result)

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "app" / "dashboard_detail_views.py").read_text()
        for imp in ["tkinter", "opend", "research_os"]:
            self.assertNotIn(f"import {imp}", src.lower())


if __name__ == "__main__":
    unittest.main()
