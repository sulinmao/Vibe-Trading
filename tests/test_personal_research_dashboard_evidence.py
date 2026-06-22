"""Test v101.0: Dashboard Evidence View."""
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_dashboard_evidence import (
    build_evidence_view,
    display_evidence_coverage,
    display_evidence_linkage,
    display_unlinked_evidence,
)


class TestDashboardEvidence(unittest.TestCase):

    def setUp(self):
        self.items = [
            {"evidence_id": "e1", "symbol": "AAPL", "source": "10-K",
             "type": "filing", "thesis_id": "t1"},
            {"evidence_id": "e2", "symbol": "AAPL", "source": "news",
             "type": "news", "gap_id": "g1"},
            {"evidence_id": "e3", "symbol": "MSFT", "source": "blog",
             "type": "news"},
        ]

    def test_coverage(self):
        cov = display_evidence_coverage(self.items)
        self.assertEqual(cov["total"], 3)
        self.assertEqual(cov["linked"], 2)
        self.assertEqual(cov["unlinked"], 1)

    def test_linkage(self):
        linkage = display_evidence_linkage(self.items)
        self.assertEqual(linkage["linked_count"], 2)
        self.assertEqual(linkage["unlinked_count"], 1)

    def test_unlinked(self):
        unlinked = display_unlinked_evidence(self.items)
        self.assertEqual(len(unlinked), 1)
        self.assertEqual(unlinked[0]["evidence_id"], "e3")

    def test_build_view(self):
        view = build_evidence_view(self.items)
        self.assertIn("coverage", view)
        self.assertIn("linkage", view)
        self.assertIn("unlinked", view)
        self.assertIn("navigation_index", view)

    def test_empty_handled(self):
        view = build_evidence_view([])
        self.assertEqual(view["coverage"]["total"], 0)

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" /
               "personal_research_dashboard_evidence.py").read_text()
        for imp in ["research_os", "opend"]:
            self.assertNotIn(f"import {imp}", src.lower())


if __name__ == "__main__":
    unittest.main()
