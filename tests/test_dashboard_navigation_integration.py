"""Test v102.2: Dashboard Navigation Integration."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "app"))
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from main import (
    get_dashboard_navigation,
    open_dashboard,
    navigate_to_view,
    get_dashboard_tab_status,
    DASHBOARD_NAV_ENTRIES,
)


class TestDashboardNavigationIntegration(unittest.TestCase):

    def setUp(self):
        now = datetime.now(timezone.utc)
        self.workspaces = [
            {
                "workspace_id": "ws1", "symbol": "AAPL", "purpose": "review",
                "created_at": now.isoformat(), "updated_at": now.isoformat(),
                "sessions": [{"session_id": "s1", "status": "open",
                              "created_at": now.isoformat()}],
                "gaps": [{"gap_id": "g1", "description": "open gap", "status": "open"}],
                "reviews": [{"review_id": "r1", "title": "pending",
                             "status": "pending", "created_at": now.isoformat()}],
                "evidence_items": [
                    {"evidence_id": "e1", "source": "10-K", "type": "filing",
                     "created_at": now.isoformat(), "thesis_id": "t1"},
                ],
                "timeline_events": [
                    {"event_id": "ev1", "description": "earnings",
                     "created_at": now.isoformat(), "session_id": "s1"},
                ],
                "theses": [], "journal_entries": [],
            },
        ]

    def test_navigation_entries(self):
        nav = get_dashboard_navigation()
        self.assertEqual(len(nav), 9)
        ids = [e["id"] for e in nav]
        self.assertIn("overview", ids)
        self.assertIn("sessions", ids)

    def test_open_dashboard_overview(self):
        result = open_dashboard(self.workspaces)
        self.assertEqual(result["action"], "open_dashboard")
        self.assertEqual(result["view_type"], "overview")
        self.assertIn("widgets", result)
        self.assertIn("summary", result)

    def test_open_dashboard_target_view(self):
        result = open_dashboard(self.workspaces, target_view="sessions")
        self.assertEqual(result["view_type"], "sessions")
        self.assertIn("widget", result)

    def test_navigate_to_view(self):
        result = navigate_to_view(self.workspaces, "gaps")
        self.assertEqual(result["view_type"], "gaps")

    def test_navigate_to_nonexistent_view_falls_back(self):
        result = navigate_to_view(self.workspaces, "nonexistent")
        self.assertEqual(result["view_type"], "overview")

    def test_tab_status(self):
        status = get_dashboard_tab_status(self.workspaces)
        self.assertEqual(status["tab_label"], "Dashboard")
        self.assertIn("timestamp", status)

    def test_navigation_id_uniqueness(self):
        ids = [e["id"] for e in DASHBOARD_NAV_ENTRIES]
        self.assertEqual(len(ids), len(set(ids)), "Duplicate navigation IDs")

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "app" / "main.py").read_text()
        for imp in ["tkinter", "opend", "research_os", "trading"]:
            self.assertNotIn(f"import {imp}", src.lower())


if __name__ == "__main__":
    unittest.main()
