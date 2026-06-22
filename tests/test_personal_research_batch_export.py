"""Test v108.3: Batch Export Runtime."""
import sys, os, tempfile, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_batch_export import export_sessions, export_gaps, export_workspace

class TestBatchExport(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}, {"session_id": "s2"}],
            "gaps": [{"gap_id": "g1", "description": "G1"}],
            "reviews": [], "theses": [], "evidence_items": [], "timeline_events": [],
        }]
        self.tmp = tempfile.mkdtemp()

    def test_export_sessions_json(self):
        r = export_sessions(self.ws)
        self.assertEqual(r["count"], 2)

    def test_export_sessions_markdown(self):
        path = os.path.join(self.tmp, "sessions.md")
        r = export_sessions(self.ws, output_path=path, fmt="markdown")
        self.assertTrue(Path(path).exists())

    def test_export_gaps(self):
        r = export_gaps(self.ws)
        self.assertEqual(r["count"], 1)

    def test_export_workspace(self):
        r = export_workspace(self.ws)
        self.assertEqual(r["export_type"], "WorkspaceSnapshot")

    def tearDown(self):
        import shutil; shutil.rmtree(self.tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()
