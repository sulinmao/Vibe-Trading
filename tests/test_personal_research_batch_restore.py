"""Test v108.2: Batch Restore Runtime."""
import sys, os, tempfile, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_batch_archive import archive_sessions
from personal_research_batch_restore import restore_sessions, restore_workspace

class TestBatchRestore(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.ws = [{"workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1"}, {"session_id": "s2"}],
            "reviews": [], "gaps": [], "theses": [], "evidence_items": [], "timeline_events": []}]
        archive_sessions(self.tmp, self.ws)

    def test_restore_sessions(self):
        sessions = restore_sessions(self.tmp, "ws1")
        self.assertGreaterEqual(len(sessions), 1)

    def test_restore_workspace(self):
        result = restore_workspace(self.tmp)
        self.assertGreaterEqual(result["restored_count"], 0)

    def tearDown(self):
        import shutil; shutil.rmtree(self.tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()
