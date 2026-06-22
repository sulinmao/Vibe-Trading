"""Test v100.8: Dashboard Recovery View."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_dashboard_recovery import (
    build_recovery_view,
    display_incomplete_links,
    display_stale_sessions,
    display_unresolved_gaps,
)


class TestDashboardRecovery(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.store_path = os.path.join(self.tmp, "store.json")
        now = datetime.now(timezone.utc)
        old = now - timedelta(days=60)
        sample = [
            {
                "workspace_id": "ws1", "symbol": "AAPL", "purpose": "review",
                "created_at": old.isoformat(), "updated_at": old.isoformat(),
                "sessions": [
                    {"session_id": "s1", "status": "open",
                     "created_at": old.isoformat()},
                ],
                "gaps": [
                    {"gap_id": "g1", "description": "open gap",
                     "status": "open"},
                ],
                "evidence_items": [
                    {"evidence_id": "e1", "source": "blog", "type": "news"},
                    {"evidence_id": "e2", "source": "10-K", "type": "filing",
                     "gap_id": "g99"},
                ],
                "reviews": [], "theses": [], "timeline_events": [],
                "journal_entries": [],
            },
        ]
        Path(self.store_path).write_text(json.dumps(sample), encoding="utf-8")

    def test_build_recovery_view(self):
        view = build_recovery_view(self.store_path)
        self.assertIn("incomplete_links", view)
        self.assertIn("stale_sessions", view)
        self.assertIn("unresolved_gaps", view)
        self.assertIn("recovery_options", view)

    def test_incomplete_links_detected(self):
        links = display_incomplete_links(self.store_path)
        self.assertGreaterEqual(len(links), 1)

    def test_stale_sessions_detected(self):
        sessions = display_stale_sessions(self.store_path)
        self.assertGreaterEqual(len(sessions), 1)

    def test_unresolved_gaps_detected(self):
        gaps = display_unresolved_gaps(self.store_path)
        self.assertGreaterEqual(len(gaps), 1)

    def test_missing_store_handled(self):
        view = build_recovery_view("/nonexistent/path.json")
        self.assertIsInstance(view, dict)

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" /
               "personal_research_dashboard_recovery.py").read_text()
        for imp in ["research_os", "opend", "trading"]:
            self.assertNotIn(f"import {imp}", src.lower())

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
