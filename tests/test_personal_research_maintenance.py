"""Test v108.4: Workspace Maintenance Runtime."""
import sys, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_maintenance import (
    identify_stale_objects, identify_orphans,
    identify_unlinked_items, build_maintenance_report, summarize_workspace_health,
)

class TestMaintenance(unittest.TestCase):
    def setUp(self):
        old = "2020-01-01T00:00:00Z"
        now = datetime.now(timezone.utc)
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL", "updated_at": now.isoformat(),
            "sessions": [{"session_id": "s1", "status": "open", "created_at": old}],
            "reviews": [], "gaps": [], "theses": [],
            "evidence_items": [{"evidence_id": "e1", "source": "blog", "created_at": old}],
            "timeline_events": [{"event_id": "ev1", "description": "E1", "created_at": old}],
        }]

    def test_identify_stale(self):
        stale = identify_stale_objects(self.ws, stale_days=1)
        self.assertGreaterEqual(len(stale), 2)

    def test_identify_orphans(self):
        orphans = identify_orphans(self.ws)
        self.assertGreaterEqual(len(orphans), 1)

    def test_identify_unlinked(self):
        unlinked = identify_unlinked_items(self.ws)
        self.assertGreaterEqual(len(unlinked), 1)

    def test_maintenance_report(self):
        r = build_maintenance_report(self.ws)
        self.assertEqual(r["report_type"], "MaintenanceReport")
        self.assertIn("stale_objects", r)

    def test_summarize(self):
        s = summarize_workspace_health(self.ws)
        self.assertGreater(s["stale_count"], 0)

if __name__ == "__main__":
    unittest.main()
