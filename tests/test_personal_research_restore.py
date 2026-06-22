"""Test v106.3: Restore Runtime."""
import sys, os, tempfile, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_archive import archive_workspace, archive_session, archive_gap
from personal_research_restore import (
    restore_workspace, restore_session, restore_gap,
    restore_evidence, list_restorable_workspaces,
)

class TestRestore(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.ws = {
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [], "gaps": [{"gap_id": "g1", "description": "G1"}],
            "theses": [], "evidence_items": [], "timeline_events": [],
        }
        archive_workspace(self.tmp, self.ws)
        archive_session(self.tmp, self.ws, "s1")
        archive_gap(self.tmp, self.ws, "g1")

    def test_restore_workspace(self):
        ws = restore_workspace(self.tmp, "ws1")
        self.assertIsNotNone(ws)
        self.assertEqual(ws["symbol"], "AAPL")

    def test_restore_session(self):
        snap = restore_session(self.tmp, "ws1", "s1")
        self.assertIsNotNone(snap)

    def test_restore_gap(self):
        snap = restore_gap(self.tmp, "ws1", "g1")
        self.assertIsNotNone(snap)

    def test_restore_missing(self):
        self.assertIsNone(restore_evidence(self.tmp, "ws1", "missing"))
        self.assertIsNone(restore_workspace(self.tmp, "nonexistent"))

    def test_list_restorable(self):
        ws_list = list_restorable_workspaces(self.tmp)
        self.assertIn("ws1", ws_list)

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()
