"""Test v96.1: Personal Research Workspace Facade."""
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_workspace_facade import (
    start_research_workspace,
    add_review_to_workspace,
    add_gap_to_workspace,
    add_thesis_to_workspace,
    add_evidence_to_workspace,
    add_timeline_event_to_workspace,
    build_workspace_summary,
    validate_workspace_boundary,
)


class TestWorkspaceFacade(unittest.TestCase):

    def test_start_workspace(self):
        ws = start_research_workspace("AAPL", "quarterly review")
        self.assertEqual(ws["symbol"], "AAPL")
        self.assertEqual(ws["purpose"], "quarterly review")
        self.assertIn("workspace_id", ws)
        self.assertEqual(len(ws["reviews"]), 0)
        self.assertEqual(len(ws["evidence_items"]), 0)

    def test_add_review(self):
        ws = start_research_workspace("MSFT", "test")
        ws = add_review_to_workspace(ws, {"title": "Q1 earnings review", "notes": "Revenue up"})
        self.assertEqual(len(ws["reviews"]), 1)
        self.assertEqual(ws["reviews"][0]["title"], "Q1 earnings review")

    def test_add_gap(self):
        ws = start_research_workspace("GOOGL", "test")
        ws = add_gap_to_workspace(ws, {"description": "Missing competitive analysis"})
        self.assertEqual(len(ws["gaps"]), 1)

    def test_add_thesis(self):
        ws = start_research_workspace("AMZN", "test")
        ws = add_thesis_to_workspace(ws, {"statement": "AWS growth will accelerate"})
        self.assertEqual(len(ws["theses"]), 1)

    def test_add_evidence(self):
        ws = start_research_workspace("NVDA", "test")
        ws = add_evidence_to_workspace(ws, {"source": "10-K filing", "type": "filing"})
        self.assertEqual(len(ws["evidence_items"]), 1)

    def test_add_timeline_event(self):
        ws = start_research_workspace("TSLA", "test")
        ws = add_timeline_event_to_workspace(ws, {"description": "Product launch announced"})
        self.assertEqual(len(ws["timeline_events"]), 1)

    def test_duplicates_ignored(self):
        ws = start_research_workspace("AAPL", "test")
        review = {"review_id": "abc123", "title": "test review"}
        ws = add_review_to_workspace(ws, review)
        ws = add_review_to_workspace(ws, review)
        self.assertEqual(len(ws["reviews"]), 1, "Duplicate should be ignored")

    def test_summary_includes_counts(self):
        ws = start_research_workspace("AAPL", "test")
        ws = add_review_to_workspace(ws, {"title": "R1"})
        ws = add_gap_to_workspace(ws, {"description": "G1"})
        summary = build_workspace_summary(ws)
        self.assertEqual(summary["counts"]["reviews"], 1)
        self.assertEqual(summary["counts"]["gaps"], 1)

    def test_summary_includes_linked_ids(self):
        ws = start_research_workspace("AAPL", "test")
        ws = add_evidence_to_workspace(ws, {"source": "S1", "type": "news"})
        summary = build_workspace_summary(ws)
        self.assertIn("evidence_ids", summary["linked_ids"])

    def test_forbidden_fields_rejected_in_objects(self):
        ws = start_research_workspace("AAPL", "test")
        with self.assertRaises(ValueError):
            add_review_to_workspace(ws, {"title": "bad", "score": 95})

    def test_forbidden_fields_rejected_in_workspace(self):
        violations = validate_workspace_boundary({"workspace_id": "x", "score": 5})
        self.assertGreater(len(violations), 0)

    def test_clean_workspace_no_violations(self):
        ws = start_research_workspace("AAPL", "test")
        violations = validate_workspace_boundary(ws)
        self.assertEqual(len(violations), 0)

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" / "personal_research_workspace_facade.py").read_text()
        forbidden_imports = ["research_os", "opend", "broker", "trading_executor",
                            "enterprise", "factory", "portal", "hub"]
        for imp in forbidden_imports:
            self.assertNotIn(f"import {imp}", src.lower(), f"Forbidden import: {imp}")

    def test_deterministic_output(self):
        ws1 = start_research_workspace("AAPL", "test", created_at="2026-01-01T00:00:00+00:00")
        ws2 = start_research_workspace("AAPL", "test", created_at="2026-01-01T00:00:00+00:00")
        self.assertEqual(ws1["symbol"], ws2["symbol"])
        self.assertEqual(ws1["purpose"], ws2["purpose"])
        self.assertEqual(ws1["created_at"], ws2["created_at"])


if __name__ == "__main__":
    unittest.main()
