"""Test v98.1: Evidence Navigation Runtime."""
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from evidence_navigation import (
    list_evidence_by_symbol, list_evidence_by_session,
    list_evidence_by_thesis, list_evidence_by_gap,
    list_unlinked_evidence, summarize_evidence_coverage,
    build_evidence_navigation_index,
)

class TestEvidenceNavigation(unittest.TestCase):
    def setUp(self):
        self.items = [
            {"evidence_id": "e1", "symbol": "AAPL", "type": "filing",
             "thesis_id": "t1", "session_id": "s1"},
            {"evidence_id": "e2", "symbol": "AAPL", "type": "news",
             "gap_id": "g1", "session_id": "s1"},
            {"evidence_id": "e3", "symbol": "MSFT", "type": "filing",
             "thesis_id": "t2"},
            {"evidence_id": "e4", "symbol": "GOOGL", "type": "news"},
        ]

    def test_by_symbol(self):
        self.assertEqual(len(list_evidence_by_symbol(self.items, "AAPL")), 2)
        self.assertEqual(len(list_evidence_by_symbol(self.items, "MSFT")), 1)

    def test_by_session(self):
        self.assertEqual(len(list_evidence_by_session(self.items, "s1")), 2)

    def test_by_thesis(self):
        self.assertEqual(len(list_evidence_by_thesis(self.items, "t1")), 1)

    def test_by_gap(self):
        self.assertEqual(len(list_evidence_by_gap(self.items, "g1")), 1)

    def test_unlinked(self):
        unlinked = list_unlinked_evidence(self.items)
        self.assertEqual(len(unlinked), 1)
        self.assertEqual(unlinked[0]["evidence_id"], "e4")

    def test_coverage_summary(self):
        s = summarize_evidence_coverage(self.items)
        self.assertEqual(s["total"], 4)
        self.assertEqual(s["linked"], 3)
        self.assertEqual(s["unlinked"], 1)

    def test_navigation_index(self):
        idx = build_evidence_navigation_index(self.items)
        self.assertEqual(idx["total_items"], 4)
        self.assertIn("AAPL", idx["by_symbol"])
        self.assertEqual(len(idx["unlinked_ids"]), 1)

    def test_defensive_copies(self):
        result = list_evidence_by_symbol(self.items, "AAPL")
        result[0]["symbol"] = "MODIFIED"
        self.assertEqual(self.items[0]["symbol"], "AAPL", "Original mutated")

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" / "evidence_navigation.py").read_text()
        for imp in ["research_os", "opend", "trading"]:
            self.assertNotIn(f"import {imp}", src.lower())

if __name__ == "__main__":
    unittest.main()
