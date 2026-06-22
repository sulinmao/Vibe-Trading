"""Test v105.4: Reporting Integration."""
import sys, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_reporting_integration import (
    explore_then_report, search_then_report, filter_then_report,
    full_reporting_pipeline,
)

class TestReportingIntegration(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [], "gaps": [{"gap_id": "g1", "description": "G1", "status": "open", "created_at": now.isoformat()}],
            "theses": [], "evidence_items": [], "timeline_events": [],
        }]

    def test_explore_then_report(self):
        r = explore_then_report(self.ws)
        self.assertIn("explorer_summary", r)
        self.assertIn("report", r)

    def test_search_then_report(self):
        r = search_then_report(self.ws, "open")
        self.assertGreaterEqual(r["result_count"], 1)

    def test_filter_then_report(self):
        r = filter_then_report(self.ws, "gap")
        self.assertGreaterEqual(r["filtered_count"], 1)

    def test_full_pipeline_json(self):
        r = full_reporting_pipeline(self.ws, query="G1", object_type="gap", fmt="json")
        self.assertIn("pipeline", r)
        self.assertIn("json_preview", r)

    def test_full_pipeline_markdown(self):
        r = full_reporting_pipeline(self.ws, fmt="markdown")
        self.assertIn("markdown_preview", r)

if __name__ == "__main__":
    unittest.main()
