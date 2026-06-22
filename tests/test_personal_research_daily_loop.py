"""Test v96.3: Personal Research Daily Loop."""
import sys
import unittest
from pathlib import Path
from datetime import datetime, timedelta, timezone

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_daily_loop import (
    build_daily_research_loop,
    list_open_research_sessions,
    list_unresolved_research_gaps,
    list_recent_evidence_items,
    list_recent_timeline_events,
    list_stale_research_items,
    summarize_daily_research_loop,
)


class TestDailyLoop(unittest.TestCase):

    def setUp(self):
        now = datetime.now(timezone.utc)
        self.records = [
            {
                "workspace_id": "ws1", "symbol": "AAPL", "purpose": "Q review",
                "created_at": "2025-06-01T00:00:00+00:00",
                "updated_at": now.isoformat(),
                "sessions": [
                    {"session_id": "s1", "status": "open", "created_at": now.isoformat()},
                    {"session_id": "s2", "status": "closed", "created_at": "2025-06-01T00:00:00+00:00"},
                ],
                "gaps": [
                    {"gap_id": "g1", "description": "missing Q2 data", "status": "open", "created_at": now.isoformat()},
                    {"gap_id": "g2", "description": "fixed", "status": "resolved", "created_at": now.isoformat()},
                ],
                "evidence_items": [
                    {"evidence_id": "e1", "source": "10-Q", "type": "filing", "created_at": now.isoformat()},
                    {"evidence_id": "e2", "source": "old", "type": "news", "created_at": "2024-01-01T00:00:00+00:00"},
                ],
                "timeline_events": [
                    {"event_id": "ev1", "description": "earnings call", "created_at": now.isoformat()},
                ],
                "reviews": [], "theses": [], "journal_entries": [],
            },
            {
                "workspace_id": "ws2", "symbol": "MSFT", "purpose": "stale review",
                "created_at": "2024-01-01T00:00:00+00:00",
                "updated_at": "2024-03-01T00:00:00+00:00",
                "sessions": [{"session_id": "s3", "status": "open", "created_at": "2024-01-01T00:00:00+00:00"}],
                "gaps": [{"gap_id": "g3", "description": "old gap", "status": "open", "created_at": "2024-01-01T00:00:00+00:00"}],
                "evidence_items": [], "timeline_events": [], "reviews": [], "theses": [], "journal_entries": [],
            },
        ]

    def test_list_open_sessions(self):
        sessions = list_open_research_sessions(self.records)
        self.assertEqual(len(sessions), 2)  # s1 (open) + s3 (open, stale)

    def test_list_unresolved_gaps(self):
        gaps = list_unresolved_research_gaps(self.records)
        self.assertEqual(len(gaps), 2)  # g1 (open) + g3 (open, stale)

    def test_list_recent_evidence(self):
        now = datetime.now(timezone.utc)
        evidence = list_recent_evidence_items(self.records, now, days=30)
        self.assertEqual(len(evidence), 1)  # e1 is recent

    def test_list_recent_timeline_events(self):
        now = datetime.now(timezone.utc)
        events = list_recent_timeline_events(self.records, now, days=30)
        self.assertEqual(len(events), 1)

    def test_list_stale_items(self):
        threshold = datetime.now(timezone.utc) - timedelta(days=365)
        stale = list_stale_research_items(self.records, threshold)
        self.assertGreaterEqual(len(stale), 1)

    def test_build_daily_loop(self):
        loop = build_daily_research_loop(self.records)
        self.assertIn("as_of_date", loop)
        self.assertIn("summary", loop)
        self.assertIn("open_sessions", loop["summary"])
        self.assertIn("unresolved_gaps", loop["summary"])

    def test_summary_no_forbidden_language(self):
        loop = build_daily_research_loop(self.records)
        text = str(loop).lower()
        forbidden = ["buy", "sell", "hold", "target_price", "score", "rank",
                     "signal", "alpha", "expected_return", "strategy"]
        for word in forbidden:
            self.assertNotIn(word, text, f"Forbidden word '{word}' in output")

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" / "personal_research_daily_loop.py").read_text()
        forbidden = ["research_os", "opend"]
        for imp in forbidden:
            self.assertNotIn(f"import {imp}", src.lower())


if __name__ == "__main__":
    unittest.main()
