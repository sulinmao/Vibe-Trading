"""Test v105.1: Research Summary Report."""
import sys, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_reporting import (
    report_workspace_summary, report_session_summary, report_review_summary,
    report_gap_summary, report_thesis_summary, report_evidence_summary,
    report_timeline_summary,
)

class TestReporting(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [
                {"session_id": "s1", "status": "open", "created_at": now.isoformat()},
                {"session_id": "s2", "status": "closed", "created_at": now.isoformat()},
            ],
            "reviews": [{"review_id": "r1", "title": "Q1", "created_at": now.isoformat()}],
            "gaps": [
                {"gap_id": "g1", "description": "open", "status": "open", "created_at": now.isoformat()},
                {"gap_id": "g2", "description": "fixed", "status": "resolved", "created_at": now.isoformat()},
            ],
            "theses": [{"thesis_id": "t1", "statement": "growth", "status": "active", "created_at": now.isoformat()}],
            "evidence_items": [{"evidence_id": "e1", "source": "10-K", "type": "filing", "symbol": "AAPL", "thesis_id": "t1", "created_at": now.isoformat()}],
            "timeline_events": [{"event_id": "ev1", "description": "E1", "symbol": "AAPL", "created_at": now.isoformat()}],
        }]

    def test_workspace_summary(self):
        r = report_workspace_summary(self.ws)
        self.assertEqual(r["workspace_count"], 1)
        self.assertIn("AAPL", r["symbols"])

    def test_session_summary(self):
        r = report_session_summary(self.ws)
        self.assertEqual(r["total"], 2)
        self.assertEqual(r["open"], 1)

    def test_review_summary(self):
        r = report_review_summary(self.ws)
        self.assertEqual(r["total"], 1)

    def test_gap_summary(self):
        r = report_gap_summary(self.ws)
        self.assertEqual(r["resolved"], 1)
        self.assertEqual(r["unresolved"], 1)

    def test_thesis_summary(self):
        r = report_thesis_summary(self.ws)
        self.assertEqual(r["active"], 1)

    def test_evidence_summary(self):
        r = report_evidence_summary(self.ws)
        self.assertIn("total", r)

    def test_timeline_summary(self):
        r = report_timeline_summary(self.ws)
        self.assertIn("total_events", r)

    def test_no_forbidden_words(self):
        for fn in [report_workspace_summary, report_session_summary, report_gap_summary]:
            text = str(fn(self.ws)).lower()
            for w in ["buy", "sell", "recommendation", "prediction", "score", "rank", "signal"]:
                self.assertNotIn(w, text)

if __name__ == "__main__":
    unittest.main()
