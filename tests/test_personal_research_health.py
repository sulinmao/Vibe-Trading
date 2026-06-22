"""Test v107.2: Health Runtime."""
import sys, unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_health import (
    build_health_summary, count_open_items, count_unresolved_items,
    count_stale_items, count_orphans, count_unlinked_items,
)

class TestHealth(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        old = now - timedelta(days=60)
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL", "updated_at": old.isoformat(),
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [], "gaps": [{"gap_id": "g1", "description": "open", "status": "open"}],
            "theses": [{"thesis_id": "t1", "statement": "growth"}],
            "evidence_items": [
                {"evidence_id": "e1", "source": "10-K", "thesis_id": "t1"},
                {"evidence_id": "e2", "source": "blog"},
            ],
            "timeline_events": [{"event_id": "ev1", "description": "E1"}],
        }]

    def test_count_open(self):
        self.assertGreaterEqual(count_open_items(self.ws), 2)

    def test_count_unresolved(self):
        self.assertGreaterEqual(count_unresolved_items(self.ws), 1)

    def test_count_stale(self):
        self.assertGreaterEqual(count_stale_items(self.ws, stale_days=1), 1)

    def test_count_orphans(self):
        self.assertGreaterEqual(count_orphans(self.ws), 1)

    def test_count_unlinked(self):
        self.assertGreaterEqual(count_unlinked_items(self.ws), 1)

    def test_health_summary(self):
        s = build_health_summary(self.ws)
        self.assertIn("open_items", s)
        self.assertIn("orphans", s)

if __name__ == "__main__":
    unittest.main()
