"""Test v104.2: Filter Runtime."""
import sys, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_filters import (
    filter_open_sessions, filter_unresolved_gaps, filter_unlinked_evidence,
    filter_stale_items, filter_by_object_type, filter_by_date_range,
)

class TestFilters(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL", "updated_at": now.isoformat(),
            "sessions": [
                {"session_id": "s1", "status": "open", "created_at": now.isoformat()},
                {"session_id": "s2", "status": "closed", "created_at": now.isoformat()},
            ],
            "gaps": [
                {"gap_id": "g1", "description": "G1", "status": "open", "created_at": now.isoformat()},
                {"gap_id": "g2", "description": "G2", "status": "resolved", "created_at": now.isoformat()},
            ],
            "evidence_items": [
                {"evidence_id": "e1", "source": "10-K", "type": "filing", "thesis_id": "t1", "created_at": now.isoformat()},
                {"evidence_id": "e2", "source": "blog", "type": "news", "created_at": now.isoformat()},
            ],
            "reviews": [], "theses": [], "timeline_events": [],
        }]

    def test_filter_open_sessions(self):
        self.assertEqual(len(filter_open_sessions(self.ws)), 1)
    def test_filter_unresolved_gaps(self):
        self.assertEqual(len(filter_unresolved_gaps(self.ws)), 1)
    def test_filter_unlinked_evidence(self):
        self.assertEqual(len(filter_unlinked_evidence(self.ws)), 1)
    def test_filter_stale(self):
        self.assertEqual(len(filter_stale_items(self.ws)), 0)
    def test_filter_by_object_type(self):
        self.assertEqual(len(filter_by_object_type(self.ws, "session")), 2)
    def test_filter_by_date_range(self):
        self.assertGreater(len(filter_by_date_range(self.ws, start="2020-01-01T00:00:00Z")), 0)
    def test_invalid_type(self):
        self.assertEqual(len(filter_by_object_type(self.ws, "nonexistent")), 0)

if __name__ == "__main__":
    unittest.main()
