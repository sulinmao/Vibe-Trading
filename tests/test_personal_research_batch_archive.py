"""Test v108.1: Batch Archive Runtime."""
import sys, tempfile, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_batch_archive import (
    archive_sessions, archive_gaps, archive_workspace,
)

class TestBatchArchive(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1"}, {"session_id": "s2"}],
            "gaps": [{"gap_id": "g1", "description": "G1"}],
            "reviews": [], "theses": [], "evidence_items": [], "timeline_events": [],
        }]

    def test_archive_sessions(self):
        paths = archive_sessions(self.tmp, self.ws)
        self.assertEqual(len(paths), 2)

    def test_archive_gaps(self):
        paths = archive_gaps(self.tmp, self.ws)
        self.assertEqual(len(paths), 1)

    def test_archive_workspace(self):
        result = archive_workspace(self.tmp, self.ws)
        self.assertEqual(result["archived_workspace_count"], 1)

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()
