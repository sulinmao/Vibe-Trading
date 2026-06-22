"""Test v107.1: Integrity Runtime."""
import sys, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_integrity import (
    validate_workspace_integrity, validate_link_integrity,
    validate_reference_integrity, validate_object_integrity,
    build_integrity_report,
)

class TestIntegrity(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.ws_good = {
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "theses": [{"thesis_id": "t1", "statement": "growth"}],
            "gaps": [{"gap_id": "g1", "description": "G1"}],
            "evidence_items": [{"evidence_id": "e1", "source": "10-K", "thesis_id": "t1"}],
            "reviews": [], "timeline_events": [],
        }
        self.ws_bad = {
            "workspace_id": "ws2", "symbol": "MSFT",
            "sessions": [], "gaps": [], "theses": [], "reviews": [],
            "evidence_items": [{"evidence_id": "e1", "source": "blog", "thesis_id": "t999"}],
            "timeline_events": [
                {"event_id": "ev1", "description": "E1"},
                {"event_id": "ev1", "description": "duplicate"},
            ],
        }

    def test_good_workspace_clean(self):
        f = validate_workspace_integrity(self.ws_good)
        self.assertEqual(len(f), 0)

    def test_bad_dangling_thesis(self):
        f = validate_link_integrity(self.ws_bad)
        types = {x["type"] for x in f}
        self.assertIn("dangling_thesis_ref", types)

    def test_bad_orphaned_timeline(self):
        f = validate_link_integrity(self.ws_bad)
        types = {x["type"] for x in f}
        self.assertIn("orphaned_timeline", types)

    def test_duplicate_id(self):
        f = validate_reference_integrity(self.ws_bad)
        self.assertGreaterEqual(len(f), 1)

    def test_build_integrity_report(self):
        r = build_integrity_report([self.ws_good, self.ws_bad])
        self.assertEqual(r["workspace_count"], 2)
        self.assertGreater(r["total_findings"], 0)

if __name__ == "__main__":
    unittest.main()
