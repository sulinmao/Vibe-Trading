"""Test v100.9: Dashboard Journal View."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_dashboard_journal import (
    build_journal_view,
    display_recent_entries,
    display_journal_history,
    display_session_activity,
)
from personal_research_journal import save_journal_entry, build_journal_entry


class TestDashboardJournal(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.store_path = os.path.join(self.tmp, "journal.json")
        ws = {
            "workspace_id": "ws1", "symbol": "AAPL", "purpose": "test",
            "reviews": [], "gaps": [], "theses": [], "evidence_items": [],
            "timeline_events": [], "sessions": [], "journal_entries": [],
        }
        entry = build_journal_entry(ws)
        entry["session_id"] = "s1"
        save_journal_entry(self.store_path, entry)

    def test_display_recent_entries(self):
        entries = display_recent_entries(self.store_path)
        self.assertGreaterEqual(len(entries), 1)

    def test_display_journal_history(self):
        history = display_journal_history(self.store_path)
        self.assertGreaterEqual(history["total_entries"], 1)
        self.assertIn("AAPL", history["symbols_covered"])

    def test_display_session_activity(self):
        activity = display_session_activity(self.store_path)
        self.assertGreaterEqual(len(activity), 1)

    def test_build_journal_view(self):
        view = build_journal_view(self.store_path)
        self.assertIn("recent_entries", view)
        self.assertIn("history", view)
        self.assertIn("session_activity", view)

    def test_missing_store_handled(self):
        view = build_journal_view("/nonexistent/path.json")
        self.assertIsInstance(view, dict)
        self.assertEqual(view["history"]["total_entries"], 0)

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" /
               "personal_research_dashboard_journal.py").read_text()
        for imp in ["research_os", "opend"]:
            self.assertNotIn(f"import {imp}", src.lower())

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
