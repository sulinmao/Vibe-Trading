"""Test v102.4: Dashboard Refresh Layer."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "app"))
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from dashboard_refresh import (
    refresh_dashboard,
    refresh_widget,
    refresh_all_views,
    get_refresh_state,
    DashboardRefreshState,
)


class TestDashboardRefresh(unittest.TestCase):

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
        # Reset refresh state
        get_refresh_state().invalidate()

    def test_refresh_dashboard(self):
        result = refresh_dashboard(self.workspaces, force=True)
        self.assertTrue(result["refreshed"])
        self.assertIn("widgets", result)

    def test_refresh_dashboard_caches(self):
        r1 = refresh_dashboard(self.workspaces, force=True)
        r2 = refresh_dashboard(self.workspaces)  # Should use cache
        self.assertFalse(r2["refreshed"])

    def test_refresh_widget(self):
        result = refresh_widget(self.workspaces, "open_sessions", force=True)
        self.assertEqual(result["widget_id"], "open_sessions")

    def test_refresh_all_views(self):
        result = refresh_all_views(self.workspaces)
        self.assertTrue(result["refreshed"])
        self.assertIn("dashboard", result)
        self.assertIn("tab_status", result)

    def test_refresh_state_needs_refresh_initially(self):
        state = DashboardRefreshState()
        self.assertTrue(state.needs_refresh())
        self.assertTrue(state.needs_refresh("open_sessions"))

    def test_refresh_state_after_mark(self):
        state = DashboardRefreshState()
        state.mark_refreshed()
        self.assertFalse(state.needs_refresh(max_age_seconds=99999))

    def test_invalidate_clears_cache(self):
        state = DashboardRefreshState()
        state.mark_refreshed()
        state.cached_view = {"test": "data"}
        state.invalidate()
        self.assertIsNone(state.last_full_refresh)
        self.assertIsNone(state.cached_view)

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "app" / "dashboard_refresh.py").read_text()
        for imp in ["tkinter", "opend", "research_os", "scheduler",
                    "threading", "asyncio"]:
            self.assertNotIn(f"import {imp}", src.lower())


if __name__ == "__main__":
    unittest.main()
