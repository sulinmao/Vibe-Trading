"""Test v102.1: Dashboard Main View."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "app"))
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from dashboard_view import build_dashboard_view, get_widget_summaries, get_dashboard_tab_data


class TestDashboardView(unittest.TestCase):

    def setUp(self):
        now = datetime.now(timezone.utc)
        self.workspaces = [
            {
                "workspace_id": "ws1", "symbol": "AAPL", "purpose": "review",
                "created_at": now.isoformat(), "updated_at": now.isoformat(),
                "sessions": [{"session_id": "s1", "status": "open", "created_at": now.isoformat()}],
                "gaps": [{"gap_id": "g1", "description": "open gap", "status": "open"}],
                "reviews": [{"review_id": "r1", "title": "pending", "status": "pending",
                             "created_at": now.isoformat()}],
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

    def test_build_view_has_all_widgets(self):
        view = build_dashboard_view(self.workspaces)
        self.assertEqual(view["view_type"], "DashboardView")
        for wid in ["open_sessions", "pending_reviews", "open_gaps",
                     "recent_evidence", "timeline_activity", "journal_activity",
                     "stale_research", "recovery_alerts"]:
            self.assertIn(wid, view["widgets"], f"Missing widget: {wid}")

    def test_widget_has_display_properties(self):
        view = build_dashboard_view(self.workspaces)
        widget = view["widgets"]["open_sessions"]
        self.assertIn("icon", widget)
        self.assertIn("color", widget)
        self.assertIn("count", widget)
        self.assertIn("items", widget)

    def test_get_widget_summaries(self):
        view = build_dashboard_view(self.workspaces)
        summaries = get_widget_summaries(view)
        self.assertEqual(len(summaries), 8)

    def test_get_tab_data(self):
        data = get_dashboard_tab_data(self.workspaces)
        self.assertIn("label", data)
        self.assertIn("open_sessions", data)
        self.assertIn("has_alerts", data)

    def test_no_forbidden_language(self):
        view = build_dashboard_view(self.workspaces)
        text = str(view).lower()
        for word in ["buy", "sell", "hold", "signal", "target_price",
                     "expected_return", "ranking", "score",
                     "recommendation", "prediction"]:
            self.assertNotIn(word, text, f"Forbidden: {word}")

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "app" / "dashboard_view.py").read_text()
        for imp in ["tkinter", "opend", "research_os", "trading"]:
            self.assertNotIn(f"import {imp}", src.lower())


if __name__ == "__main__":
    unittest.main()
