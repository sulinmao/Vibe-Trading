"""Test v101.1: Dashboard Timeline View."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_dashboard_timeline import (
    build_timeline_view,
    display_recent_events,
    display_event_groups,
    display_missing_coverage,
)


class TestDashboardTimeline(unittest.TestCase):

    def setUp(self):
        now = datetime.now(timezone.utc)
        self.events = [
            {"event_id": "ev1", "symbol": "AAPL", "description": "Q1 earnings",
             "created_at": "2026-01-15T00:00:00Z", "session_id": "s1"},
            {"event_id": "ev2", "symbol": "AAPL", "description": "Product launch",
             "created_at": "2026-03-10T00:00:00Z", "thesis_id": "t1"},
            {"event_id": "ev3", "symbol": "MSFT", "description": "Acquisition",
             "created_at": "2026-02-01T00:00:00Z"},
        ]

    def test_recent_events(self):
        recent = display_recent_events(self.events)
        self.assertEqual(len(recent), 3)
        self.assertEqual(recent[0]["event_id"], "ev2")  # most recent

    def test_event_groups(self):
        groups = display_event_groups(self.events)
        self.assertEqual(groups["by_symbol"]["AAPL"], 2)
        self.assertEqual(groups["by_symbol"]["MSFT"], 1)

    def test_missing_coverage(self):
        mc = display_missing_coverage(self.events)
        self.assertIn("unlinked_events", mc)
        self.assertIn("timeline_gaps", mc)
        self.assertEqual(len(mc["unlinked_events"]), 1)  # ev3

    def test_build_view(self):
        view = build_timeline_view(self.events)
        self.assertIn("recent_events", view)
        self.assertIn("event_groups", view)
        self.assertIn("missing_coverage", view)
        self.assertIn("activity_summary", view)

    def test_empty_handled(self):
        view = build_timeline_view([])
        self.assertEqual(view["activity_summary"]["total_events"], 0)

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" /
               "personal_research_dashboard_timeline.py").read_text()
        for imp in ["research_os", "opend"]:
            self.assertNotIn(f"import {imp}", src.lower())


if __name__ == "__main__":
    unittest.main()
