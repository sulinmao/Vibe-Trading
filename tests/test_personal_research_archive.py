"""Test v106.2: Archive Runtime."""
import sys, os, tempfile, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_archive import (
    archive_workspace, archive_session, archive_gap, archive_all_workspace,
)

class TestArchive(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        now = datetime.now(timezone.utc)
        self.ws = {
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [], "gaps": [{"gap_id": "g1", "description": "G1"}],
            "theses": [], "evidence_items": [], "timeline_events": [],
        }

    def test_archive_workspace(self):
        path = archive_workspace(self.tmp, self.ws)
        self.assertTrue(Path(path).exists())
        data = __import__("json").loads(Path(path).read_text())
        self.assertEqual(data["symbol"], "AAPL")

    def test_archive_session(self):
        path = archive_session(self.tmp, self.ws, "s1")
        self.assertTrue(Path(path).exists())

    def test_archive_gap(self):
        path = archive_gap(self.tmp, self.ws, "g1")
        self.assertTrue(Path(path).exists())

    def test_archive_missing_returns_none(self):
        path = archive_session(self.tmp, self.ws, "nonexistent")
        self.assertIsNone(path)

    def test_archive_all(self):
        result = archive_all_workspace(self.tmp, self.ws)
        self.assertIn("workspace_id", result)
        self.assertIn("paths", result)

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()
