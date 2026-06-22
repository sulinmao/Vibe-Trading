"""Test v106.1: Snapshot Runtime."""
import sys, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_snapshot import (
    create_workspace_snapshot, create_session_snapshot, create_review_snapshot,
    create_gap_snapshot, create_thesis_snapshot, create_evidence_snapshot,
    create_timeline_snapshot,
)

class TestSnapshot(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.ws = {
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [{"review_id": "r1", "title": "R1"}],
            "gaps": [{"gap_id": "g1", "description": "G1"}],
            "theses": [{"thesis_id": "t1", "statement": "T1"}],
            "evidence_items": [{"evidence_id": "e1", "source": "10-K"}],
            "timeline_events": [{"event_id": "ev1", "description": "E1"}],
        }

    def test_workspace_snapshot(self):
        snap = create_workspace_snapshot(self.ws)
        self.assertIn("snapshot_id", snap)
        self.assertIn("snapshot_at", snap)
        self.assertEqual(snap["symbol"], "AAPL")

    def test_session_snapshot(self):
        snap = create_session_snapshot(self.ws, "s1")
        self.assertIn("session", snap)

    def test_review_snapshot(self):
        snap = create_review_snapshot(self.ws, "r1")
        self.assertEqual(snap["review"]["title"], "R1")

    def test_gap_snapshot(self):
        snap = create_gap_snapshot(self.ws, "g1")
        self.assertEqual(snap["gap"]["description"], "G1")

    def test_thesis_snapshot(self):
        snap = create_thesis_snapshot(self.ws, "t1")
        self.assertEqual(snap["thesis"]["statement"], "T1")

    def test_evidence_snapshot(self):
        snap = create_evidence_snapshot(self.ws, "e1")
        self.assertEqual(snap["evidence"]["source"], "10-K")

    def test_timeline_snapshot(self):
        snap = create_timeline_snapshot(self.ws, "ev1")
        self.assertEqual(snap["timeline_event"]["description"], "E1")

    def test_missing_returns_empty(self):
        snap = create_session_snapshot(self.ws, "nonexistent")
        self.assertEqual(snap, {})

    def test_original_not_mutated(self):
        orig_symbol = self.ws["symbol"]
        create_workspace_snapshot(self.ws)
        self.assertEqual(self.ws["symbol"], orig_symbol)

if __name__ == "__main__":
    unittest.main()
