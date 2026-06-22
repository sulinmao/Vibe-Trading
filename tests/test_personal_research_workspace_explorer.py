"""Test v103.1: Workspace Explorer Runtime."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_workspace_explorer import (
    list_sessions, list_reviews, list_gaps, list_theses,
    list_evidence, list_timeline_events, build_workspace_explorer,
)


class TestWorkspaceExplorer(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.workspaces = [{
            "workspace_id": "ws1", "symbol": "AAPL", "purpose": "test",
            "sessions": [{"session_id": "s1", "status": "open",
                          "created_at": now.isoformat()}],
            "reviews": [{"review_id": "r1", "title": "R1", "status": "pending",
                         "created_at": now.isoformat()}],
            "gaps": [{"gap_id": "g1", "description": "G1", "status": "open",
                      "created_at": now.isoformat()}],
            "theses": [{"thesis_id": "t1", "statement": "T1", "status": "active",
                        "created_at": now.isoformat()}],
            "evidence_items": [{"evidence_id": "e1", "symbol": "AAPL",
                                "source": "10-K", "type": "filing",
                                "thesis_id": "t1"}],
            "timeline_events": [{"event_id": "ev1", "symbol": "AAPL",
                                 "description": "E1", "created_at": now.isoformat(),
                                 "session_id": "s1"}],
        }]

    def test_list_sessions(self):
        self.assertEqual(len(list_sessions(self.workspaces)), 1)

    def test_list_reviews(self):
        self.assertEqual(len(list_reviews(self.workspaces)), 1)

    def test_list_gaps(self):
        self.assertEqual(len(list_gaps(self.workspaces)), 1)

    def test_list_theses(self):
        self.assertEqual(len(list_theses(self.workspaces)), 1)

    def test_list_evidence(self):
        self.assertEqual(list_evidence(self.workspaces)["total_items"], 1)

    def test_list_timeline(self):
        self.assertIn("by_symbol", list_timeline_events(self.workspaces))

    def test_build_explorer(self):
        explorer = build_workspace_explorer(self.workspaces)
        for key in ["sessions", "reviews", "gaps", "theses",
                     "evidence", "timeline_events", "journal"]:
            self.assertIn(key, explorer)


if __name__ == "__main__":
    unittest.main()
