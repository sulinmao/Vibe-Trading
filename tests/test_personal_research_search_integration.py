"""Test v104.4: Search + Explorer Integration."""
import sys, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_search_integration import (
    explore_then_search, search_then_detail, filter_then_explore, full_pipeline,
)

class TestSearchIntegration(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL", "updated_at": now.isoformat(),
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [{"review_id": "r1", "title": "Q1 earnings review", "created_at": now.isoformat()}],
            "gaps": [{"gap_id": "g1", "description": "missing", "status": "open", "created_at": now.isoformat()}],
            "theses": [{"thesis_id": "t1", "statement": "growth", "status": "active", "created_at": now.isoformat()}],
            "evidence_items": [{"evidence_id": "e1", "source": "10-K", "type": "filing", "symbol": "AAPL", "thesis_id": "t1"}],
            "timeline_events": [{"event_id": "ev1", "description": "earnings", "symbol": "AAPL", "created_at": now.isoformat(), "session_id": "s1"}],
        }]

    def test_explore_then_search(self):
        r = explore_then_search(self.ws, "earnings")
        self.assertIn("explorer_summary", r)
        self.assertGreaterEqual(len(r["search_results"]), 1)

    def test_search_then_detail(self):
        r = search_then_detail(self.ws, "earnings")
        self.assertGreaterEqual(len(r), 1)
        self.assertIn("detail", r[0])

    def test_filter_then_explore(self):
        r = filter_then_explore(self.ws, "session")
        self.assertEqual(r["filtered_count"], 1)

    def test_full_pipeline(self):
        r = full_pipeline(self.ws, query="earnings", object_type="session")
        self.assertEqual(r["pipeline"], "Explorer→Search→Filter→Detail")
        self.assertGreaterEqual(r["search_count"], 1)

if __name__ == "__main__":
    unittest.main()
