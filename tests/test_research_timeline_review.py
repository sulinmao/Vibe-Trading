"""Test v99.1: Research Timeline Review."""
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from research_timeline_review import (
    build_timeline_review,
    summarize_timeline_by_symbol,
    summarize_timeline_by_session,
    find_timeline_gaps,
    find_unlinked_timeline_events,
    summarize_timeline_activity,
)

class TestTimelineReview(unittest.TestCase):
    def setUp(self):
        self.events = [
            {"event_id": "ev1", "symbol": "AAPL", "description": "Q1 earnings",
             "created_at": "2026-01-15T00:00:00Z", "session_id": "s1"},
            {"event_id": "ev2", "symbol": "AAPL", "description": "Product launch",
             "created_at": "2026-03-10T00:00:00Z", "thesis_id": "t1"},
            {"event_id": "ev3", "symbol": "MSFT", "description": "Acquisition",
             "created_at": "2026-02-01T00:00:00Z"},
        ]

    def test_build_review_sorted(self):
        review = build_timeline_review(self.events)
        self.assertEqual(review["total_events"], 3)
        self.assertEqual(review["events"][0]["event_id"], "ev1")

    def test_summarize_by_symbol(self):
        s = summarize_timeline_by_symbol(self.events)
        self.assertEqual(s["by_symbol"]["AAPL"], 2)
        self.assertEqual(s["by_symbol"]["MSFT"], 1)

    def test_summarize_by_session(self):
        s = summarize_timeline_by_session(self.events)
        self.assertIn("s1", s["by_session"])
        self.assertIn("unlinked", s["by_session"])

    def test_find_timeline_gaps(self):
        gaps = find_timeline_gaps(self.events)
        self.assertEqual(len(gaps), 2)

    def test_find_unlinked(self):
        unlinked = find_unlinked_timeline_events(self.events)
        self.assertEqual(len(unlinked), 1)
        self.assertEqual(unlinked[0]["event_id"], "ev3")

    def test_summarize_activity(self):
        s = summarize_timeline_activity(self.events)
        self.assertEqual(s["total_events"], 3)
        self.assertEqual(s["date_range"]["earliest"], "2026-01-15T00:00:00Z")
        self.assertGreater(s["unlinked_count"], 0)

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" / "research_timeline_review.py").read_text()
        for imp in ["research_os", "opend"]:
            self.assertNotIn(f"import {imp}", src.lower())

if __name__ == "__main__":
    unittest.main()
