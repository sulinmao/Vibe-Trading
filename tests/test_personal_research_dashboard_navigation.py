"""Test v100.7: Dashboard Navigation Layer."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_dashboard_navigation import (
    navigate_sessions, navigate_reviews, navigate_gaps,
    navigate_theses, navigate_evidence, navigate_timeline,
    navigate_journal,
)


class TestDashboardNavigation(unittest.TestCase):

    def setUp(self):
        now = datetime.now(timezone.utc)
        self.workspaces = [
            {
                "workspace_id": "ws1", "symbol": "AAPL", "purpose": "review",
                "sessions": [{"session_id": "s1", "status": "open",
                              "created_at": now.isoformat()}],
                "reviews": [{"review_id": "r1", "title": "R1", "status": "pending",
                             "created_at": now.isoformat()}],
                "gaps": [{"gap_id": "g1", "description": "G1", "status": "open",
                          "created_at": now.isoformat()}],
                "theses": [{"thesis_id": "t1", "statement": "growth",
                            "status": "active", "created_at": now.isoformat()}],
                "evidence_items": [
                    {"evidence_id": "e1", "symbol": "AAPL", "source": "10-K",
                     "type": "filing", "thesis_id": "t1", "session_id": "s1"},
                ],
                "timeline_events": [
                    {"event_id": "ev1", "symbol": "AAPL", "description": "earnings",
                     "created_at": now.isoformat(), "session_id": "s1"},
                ],
                "journal_entries": [],
            },
        ]

    def test_navigate_sessions(self):
        result = navigate_sessions(self.workspaces)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["symbol"], "AAPL")

    def test_navigate_reviews(self):
        result = navigate_reviews(self.workspaces)
        self.assertEqual(len(result), 1)

    def test_navigate_gaps(self):
        result = navigate_gaps(self.workspaces)
        self.assertEqual(len(result), 1)

    def test_navigate_theses(self):
        result = navigate_theses(self.workspaces)
        self.assertEqual(len(result), 1)

    def test_navigate_evidence(self):
        all_evidence = []
        for ws in self.workspaces:
            all_evidence.extend(ws["evidence_items"])
        result = navigate_evidence(all_evidence)
        self.assertEqual(result["total_items"], 1)

    def test_navigate_timeline(self):
        all_events = []
        for ws in self.workspaces:
            all_events.extend(ws["timeline_events"])
        result = navigate_timeline(all_events)
        self.assertIn("by_symbol", result)

    def test_navigate_journal(self):
        entries = [{"entry_id": "j1", "symbol": "AAPL", "created_at": "2026-01-01T00:00:00Z"}]
        result = navigate_journal(entries)
        self.assertEqual(result["total_entries"], 1)
        self.assertIn("AAPL", result["by_symbol"])

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" /
               "personal_research_dashboard_navigation.py").read_text()
        for imp in ["research_os", "opend"]:
            self.assertNotIn(f"import {imp}", src.lower())


if __name__ == "__main__":
    unittest.main()
