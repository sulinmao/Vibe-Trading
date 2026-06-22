"""Test v103.2: Workspace Detail Explorer."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_detail_explorer import (
    get_session_detail, get_review_detail, get_gap_detail,
    get_thesis_detail, get_evidence_detail, get_timeline_detail,
    get_journal_detail,
)


class TestDetailExplorer(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.workspaces = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open",
                          "created_at": now.isoformat()}],
            "reviews": [{"review_id": "r1", "title": "R1", "status": "pending",
                         "created_at": now.isoformat()}],
            "gaps": [{"gap_id": "g1", "description": "G1", "status": "open",
                      "created_at": now.isoformat()}],
            "theses": [{"thesis_id": "t1", "statement": "T1", "status": "active",
                        "created_at": now.isoformat()}],
            "evidence_items": [{"evidence_id": "e1", "source": "10-K", "type": "filing",
                                "thesis_id": "t1", "session_id": "s1", "symbol": "AAPL"}],
            "timeline_events": [{"event_id": "ev1", "description": "E1",
                                 "created_at": now.isoformat(), "session_id": "s1"}],
        }]

    def test_session_detail(self):
        d = get_session_detail(self.workspaces, "s1")
        self.assertEqual(d["session_id"], "s1")
        self.assertEqual(d["symbol"], "AAPL")

    def test_review_detail(self):
        d = get_review_detail(self.workspaces, "r1")
        self.assertEqual(d["title"], "R1")

    def test_gap_detail(self):
        d = get_gap_detail(self.workspaces, "g1")
        self.assertEqual(d["description"], "G1")

    def test_thesis_detail(self):
        d = get_thesis_detail(self.workspaces, "t1")
        self.assertEqual(d["statement"], "T1")

    def test_evidence_detail(self):
        d = get_evidence_detail(self.workspaces, "e1")
        self.assertEqual(d["source"], "10-K")
        self.assertEqual(d["thesis_id"], "t1")

    def test_timeline_detail(self):
        d = get_timeline_detail(self.workspaces, "ev1")
        self.assertEqual(d["description"], "E1")

    def test_missing_returns_none(self):
        self.assertIsNone(get_session_detail(self.workspaces, "missing"))

    def test_linked_evidence_in_gap_detail(self):
        d = get_gap_detail(self.workspaces, "g1")
        self.assertIn("linked_evidence", d)


if __name__ == "__main__":
    unittest.main()
