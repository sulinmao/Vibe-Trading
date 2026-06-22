"""Test v105.2: Export Runtime."""
import sys, json, os, tempfile, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_export import (
    export_workspace_snapshot, export_research_summary,
    export_journal_summary, export_timeline_summary,
)

class TestExport(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.tmp = tempfile.mkdtemp()
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open", "created_at": now.isoformat()}],
            "reviews": [], "gaps": [], "theses": [],
            "evidence_items": [{"evidence_id": "e1", "source": "10-K", "type": "filing", "symbol": "AAPL", "created_at": now.isoformat()}],
            "timeline_events": [{"event_id": "ev1", "description": "E1", "symbol": "AAPL", "created_at": now.isoformat()}],
        }]

    def test_export_workspace_snapshot_dict(self):
        r = export_workspace_snapshot(self.ws)
        self.assertEqual(r["export_type"], "WorkspaceSnapshot")
        self.assertEqual(r["workspace_count"], 1)

    def test_export_workspace_snapshot_json(self):
        path = os.path.join(self.tmp, "snapshot.json")
        r = export_workspace_snapshot(self.ws, output_path=path)
        self.assertTrue(Path(path).exists())

    def test_export_research_summary_json(self):
        r = export_research_summary(self.ws)
        self.assertIn("workspace", r)
        self.assertIn("sessions", r)

    def test_export_research_summary_markdown(self):
        path = os.path.join(self.tmp, "summary.md")
        r = export_research_summary(self.ws, output_path=path, fmt="markdown")
        content = Path(path).read_text(encoding="utf-8")
        self.assertIn("# ResearchSummary", content)

    def test_export_timeline_summary(self):
        r = export_timeline_summary(self.ws)
        self.assertEqual(r["export_type"], "TimelineSummary")

    def test_no_forbidden_in_markdown(self):
        path = os.path.join(self.tmp, "test.md")
        export_research_summary(self.ws, output_path=path, fmt="markdown")
        text = Path(path).read_text(encoding="utf-8").lower()
        for w in ["buy", "sell", "recommendation", "prediction"]:
            self.assertNotIn(w, text)

    def tearDown(self):
        import shutil
        shutil.rmtree(self.tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()
