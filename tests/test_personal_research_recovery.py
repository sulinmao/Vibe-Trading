"""Test v96.2: Personal Research Recovery."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_recovery import (
    recover_workspace_by_session_id,
    recover_recent_workspaces,
    summarize_recovered_workspace,
    detect_incomplete_workspace_links,
    build_recovery_options,
)


class TestRecovery(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.store_path = os.path.join(self.tmp, "store.json")
        sample = [
            {
                "workspace_id": "ws1",
                "symbol": "AAPL",
                "purpose": "Q1 review",
                "created_at": "2026-01-01T00:00:00+00:00",
                "updated_at": "2026-01-15T00:00:00+00:00",
                "sessions": [{"session_id": "sess1"}, {"session_id": "sess2"}],
                "reviews": [{"review_id": "r1", "title": "Q1 results"}],
                "gaps": [{"gap_id": "g1", "description": "missing data"}],
                "theses": [{"thesis_id": "t1", "statement": "growth"}],
                "evidence_items": [
                    {"evidence_id": "e1", "source": "10-K", "thesis_id": "t1"},
                    {"evidence_id": "e2", "source": "news", "gap_id": "g99"},
                    {"evidence_id": "e3", "source": "blog"},
                ],
                "timeline_events": [
                    {"event_id": "ev1", "description": "earnings", "session_id": "sessX"},
                ],
                "journal_entries": [],
            },
            {
                "workspace_id": "ws2",
                "symbol": "MSFT",
                "purpose": "annual review",
                "created_at": "2026-01-01T00:00:00+00:00",
                "updated_at": "2026-02-01T00:00:00+00:00",
                "sessions": [],
                "reviews": [],
                "gaps": [],
                "theses": [],
                "evidence_items": [],
                "timeline_events": [],
                "journal_entries": [],
            },
        ]
        Path(self.store_path).write_text(json.dumps(sample), encoding="utf-8")

    def test_recover_by_session_id_found(self):
        ws = recover_workspace_by_session_id(self.store_path, "sess1")
        self.assertIsNotNone(ws)
        self.assertEqual(ws["workspace_id"], "ws1")

    def test_recover_by_session_id_not_found(self):
        ws = recover_workspace_by_session_id(self.store_path, "nonexistent")
        self.assertIsNone(ws)

    def test_missing_store_handled(self):
        ws = recover_workspace_by_session_id("/nonexistent/path.json", "sess1")
        self.assertIsNone(ws)

    def test_recover_recent_workspaces(self):
        recent = recover_recent_workspaces(self.store_path, limit=10)
        self.assertEqual(len(recent), 2)
        self.assertEqual(recent[0]["workspace_id"], "ws2")

    def test_summarize_recovered(self):
        ws = recover_workspace_by_session_id(self.store_path, "sess1")
        summary = summarize_recovered_workspace(ws)
        self.assertEqual(summary["symbol"], "AAPL")
        self.assertEqual(summary["session_count"], 2)

    def test_detect_incomplete_links(self):
        ws = recover_workspace_by_session_id(self.store_path, "sess1")
        findings = detect_incomplete_workspace_links(ws)
        self.assertGreaterEqual(len(findings), 2)
        types = {f["type"] for f in findings}
        self.assertIn("dangling_gap_link", types)

    def test_build_recovery_options(self):
        opts = build_recovery_options(self.store_path)
        self.assertEqual(opts["total_available"], 2)
        self.assertEqual(len(opts["workspaces"]), 2)

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" / "personal_research_recovery.py").read_text()
        forbidden = ["research_os", "opend", "broker"]
        for imp in forbidden:
            self.assertNotIn(f"import {imp}", src.lower())

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
