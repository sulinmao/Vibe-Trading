"""Test v104.1: Search Runtime."""
import sys, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_search import (
    search_research_objects, search_by_symbol, search_by_text,
    search_by_tag, build_search_index,
)

class TestSearch(unittest.TestCase):
    def setUp(self):
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [{"review_id": "r1", "title": "Q1 earnings review"}],
            "gaps": [{"gap_id": "g1", "description": "missing competitive data"}],
            "theses": [{"thesis_id": "t1", "statement": "Services growth accelerates"}],
            "evidence_items": [
                {"evidence_id": "e1", "source": "10-K filing", "type": "filing", "symbol": "AAPL"},
                {"evidence_id": "e2", "source": "Bloomberg report", "type": "news", "symbol": "AAPL", "tags": ["earnings", "q1"]},
            ],
            "timeline_events": [{"event_id": "ev1", "description": "Product launch event"}],
        }]

    def test_search_by_query(self):
        r = search_research_objects(self.ws, "earnings")
        self.assertGreaterEqual(len(r), 2)

    def test_search_case_insensitive(self):
        r = search_research_objects(self.ws, "EARNINGS")
        self.assertGreaterEqual(len(r), 2)

    def test_search_no_match(self):
        r = search_research_objects(self.ws, "zzz_nonexistent")
        self.assertEqual(len(r), 0)

    def test_search_by_symbol(self):
        r = search_by_symbol(self.ws, "AAPL")
        self.assertGreater(len(r), 0)

    def test_search_by_tag(self):
        r = search_by_tag(self.ws, "q1")
        self.assertGreaterEqual(len(r), 1)

    def test_build_search_index(self):
        idx = build_search_index(self.ws)
        self.assertIn("s1", idx)
        self.assertEqual(idx["s1"]["object_type"], "session")

    def test_deterministic(self):
        r1 = search_research_objects(self.ws, "growth")
        r2 = search_research_objects(self.ws, "growth")
        self.assertEqual(len(r1), len(r2))

if __name__ == "__main__":
    unittest.main()
