"""Test v100.4: Daily Research Operating System."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from daily_research_operating_system import (
    build_daily_state,
    list_open_sessions,
    list_open_gaps,
    list_pending_reviews,
    list_recent_evidence,
    list_recent_timeline_activity,
    list_stale_items,
    build_daily_summary,
)


class TestDailyOS(unittest.TestCase):

    def setUp(self):
        now = datetime.now(timezone.utc)
        self.workspaces = [
            {
                "workspace_id": "ws1", "symbol": "AAPL", "purpose": "review",
                "created_at": now.isoformat(), "updated_at": now.isoformat(),
                "sessions": [
                    {"session_id": "s1", "status": "open", "created_at": now.isoformat()},
                    {"session_id": "s2", "status": "closed", "created_at": "2025-01-01T00:00:00Z"},
                ],
                "gaps": [
                    {"gap_id": "g1", "description": "open gap", "status": "open"},
                    {"gap_id": "g2", "description": "resolved", "status": "resolved"},
                ],
                "reviews": [
                    {"review_id": "r1", "title": "pending review", "status": "pending",
                     "created_at": now.isoformat()},
                ],
                "evidence_items": [
                    {"evidence_id": "e1", "source": "10-K", "type": "filing",
                     "created_at": now.isoformat(), "thesis_id": "t1"},
                    {"evidence_id": "e2", "source": "blog", "type": "news",
                     "created_at": now.isoformat()},
                ],
                "timeline_events": [
                    {"event_id": "ev1", "description": "earnings",
                     "created_at": now.isoformat(), "session_id": "s1"},
                ],
                "theses": [], "journal_entries": [],
            },
        ]

    def test_list_open_sessions(self):
        sessions = list_open_sessions(self.workspaces)
        self.assertEqual(len(sessions), 1)
        self.assertEqual(sessions[0]["session_id"], "s1")

    def test_list_open_gaps(self):
        gaps = list_open_gaps(self.workspaces)
        self.assertEqual(len(gaps), 1)
        self.assertEqual(gaps[0]["gap_id"], "g1")

    def test_list_pending_reviews(self):
        reviews = list_pending_reviews(self.workspaces)
        self.assertEqual(len(reviews), 1)

    def test_list_recent_evidence(self):
        now = datetime.now(timezone.utc)
        evidence = list_recent_evidence(self.workspaces, now, days=7)
        self.assertEqual(len(evidence), 2)

    def test_list_recent_timeline(self):
        now = datetime.now(timezone.utc)
        events = list_recent_timeline_activity(self.workspaces, now, days=30)
        self.assertEqual(len(events), 1)

    def test_list_stale_none_when_fresh(self):
        now = datetime.now(timezone.utc)
        stale = list_stale_items(self.workspaces, now, stale_days=30)
        self.assertEqual(len(stale), 0)

    def test_list_stale_when_old(self):
        from datetime import timedelta
        far_future = datetime.now(timezone.utc) + timedelta(days=365)
        stale = list_stale_items(self.workspaces, far_future, stale_days=30)
        self.assertGreater(len(stale), 0)

    def test_build_daily_state(self):
        state = build_daily_state(self.workspaces, [])
        self.assertIn("as_of_date", state)
        self.assertIn("summary", state)

    def test_summary_linked_unlinked(self):
        now = datetime.now(timezone.utc)
        state = build_daily_state(self.workspaces, [], as_of_date=now.isoformat())
        summary = state["summary"]
        self.assertEqual(summary["linked_evidence"], 1)
        self.assertEqual(summary["unlinked_evidence"], 1)

    def test_no_forbidden_language(self):
        state = build_daily_state(self.workspaces, [])
        text = str(state).lower()
        for word in ["buy", "sell", "hold", "signal", "target_price",
                     "expected_return", "ranking", "score", "recommendation",
                     "prediction"]:
            self.assertNotIn(word, text, f"Forbidden: {word}")

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" / "daily_research_operating_system.py").read_text()
        for imp in ["research_os", "opend", "trading"]:
            self.assertNotIn(f"import {imp}", src.lower())


if __name__ == "__main__":
    unittest.main()
