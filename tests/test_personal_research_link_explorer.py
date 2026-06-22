"""Test v103.3: Cross-Link Explorer."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_link_explorer import build_object_graph, find_missing_links


class TestLinkExplorer(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.workspaces = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [{"review_id": "r1", "title": "R1"}],
            "gaps": [{"gap_id": "g1", "description": "G1", "status": "open"}],
            "theses": [{"thesis_id": "t1", "statement": "T1", "status": "active"}],
            "evidence_items": [
                {"evidence_id": "e1", "source": "10-K", "type": "filing",
                 "thesis_id": "t1"},
                {"evidence_id": "e2", "source": "blog", "type": "news"},
                {"evidence_id": "e3", "source": "news", "type": "news",
                 "gap_id": "g999"},
            ],
            "timeline_events": [
                {"event_id": "ev1", "description": "E1", "session_id": "s1"},
                {"event_id": "ev2", "description": "E2"},
            ],
        }]

    def test_build_graph(self):
        g = build_object_graph(self.workspaces)
        self.assertIn("workspaces", g)
        self.assertIn("unlinked", g)
        self.assertIn("orphaned", g)
        self.assertEqual(len(g["workspaces"]), 1)

    def test_unlinked_evidence(self):
        g = build_object_graph(self.workspaces)
        self.assertGreaterEqual(len(g["unlinked"]), 1)

    def test_orphaned_timeline(self):
        g = build_object_graph(self.workspaces)
        self.assertGreaterEqual(len(g["orphaned"]), 1)

    def test_missing_links(self):
        missing = find_missing_links(self.workspaces)
        self.assertGreaterEqual(len(missing), 1)


if __name__ == "__main__":
    unittest.main()
