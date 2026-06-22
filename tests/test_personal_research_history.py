"""Test v106.4: History Runtime."""
import sys, os, tempfile, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_archive import archive_workspace
from personal_research_history import (
    list_snapshots, list_archives, list_restorable_items,
    build_history_timeline, build_change_summary,
)

class TestHistory(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        ws1 = {"workspace_id": "ws1", "symbol": "AAPL",
               "sessions": [], "reviews": [], "gaps": [], "theses": [],
               "evidence_items": [], "timeline_events": []}
        ws2 = {"workspace_id": "ws2", "symbol": "MSFT",
               "sessions": [], "reviews": [], "gaps": [], "theses": [],
               "evidence_items": [], "timeline_events": []}
        archive_workspace(self.tmp, ws1)
        archive_workspace(self.tmp, ws2)

    def test_list_snapshots(self):
        snaps = list_snapshots(self.tmp)
        self.assertGreaterEqual(len(snaps), 2)

    def test_list_archives(self):
        arch = list_archives(self.tmp)
        self.assertIn("ws1", arch)
        self.assertIn("ws2", arch)

    def test_list_restorable(self):
        items = list_restorable_items(self.tmp)
        self.assertGreaterEqual(len(items), 2)

    def test_history_timeline(self):
        timeline = build_history_timeline(self.tmp)
        self.assertGreaterEqual(timeline["workspace_count"], 2)

    def test_change_summary(self):
        summary = build_change_summary(self.tmp, "ws1")
        self.assertEqual(summary["workspace_id"], "ws1")

    def test_empty_base_path(self):
        timeline = build_history_timeline("/nonexistent/path")
        self.assertEqual(timeline["workspace_count"], 0)

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()
