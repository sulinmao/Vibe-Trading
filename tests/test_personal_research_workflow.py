"""Test v100.2: Personal Research Workflow."""
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_workflow import (
    create_research_workflow,
    attach_review,
    attach_gap,
    attach_thesis,
    attach_evidence,
    attach_timeline_event,
    build_workflow_summary,
    validate_workflow,
    list_unresolved_items,
    build_research_status,
)


class TestWorkflow(unittest.TestCase):

    def test_create_workflow(self):
        wf = create_research_workflow("AAPL", "quarterly review")
        self.assertEqual(wf["status"], "active")
        self.assertIn("workflow_id", wf)
        ws = wf["workspace"]
        self.assertEqual(ws["symbol"], "AAPL")

    def test_attach_review(self):
        wf = create_research_workflow("MSFT", "test")
        wf = attach_review(wf, {"title": "Q1 review"})
        self.assertEqual(len(wf["workspace"]["reviews"]), 1)

    def test_attach_gap(self):
        wf = create_research_workflow("GOOGL", "test")
        wf = attach_gap(wf, {"description": "missing data"})
        self.assertEqual(len(wf["workspace"]["gaps"]), 1)

    def test_attach_thesis(self):
        wf = create_research_workflow("AMZN", "test")
        wf = attach_thesis(wf, {"statement": "growth"})
        self.assertEqual(len(wf["workspace"]["theses"]), 1)

    def test_attach_evidence(self):
        wf = create_research_workflow("NVDA", "test")
        wf = attach_evidence(wf, {"source": "10-K", "type": "filing"})
        self.assertEqual(len(wf["workspace"]["evidence_items"]), 1)

    def test_attach_timeline_event(self):
        wf = create_research_workflow("TSLA", "test")
        wf = attach_timeline_event(wf, {"description": "launch"})
        self.assertEqual(len(wf["workspace"]["timeline_events"]), 1)

    def test_full_workflow_chain(self):
        wf = create_research_workflow("AAPL", "complete test")
        wf = attach_review(wf, {"title": "R1"})
        wf = attach_gap(wf, {"description": "G1"})
        wf = attach_thesis(wf, {"statement": "T1"})
        thesis_id = wf["workspace"]["theses"][0].get("thesis_id", "t1")
        wf = attach_evidence(wf, {"source": "E1", "type": "filing", "thesis_id": thesis_id})
        wf = attach_timeline_event(wf, {"description": "EV1", "session_id": "s1"})
        summary = build_workflow_summary(wf)
        self.assertIn("workspace_summary", summary)

    def test_unresolved_items(self):
        wf = create_research_workflow("AAPL", "test")
        wf = attach_gap(wf, {"description": "open gap", "status": "open"})
        wf = attach_evidence(wf, {"source": "unlinked", "type": "news"})
        unresolved = list_unresolved_items(wf)
        self.assertEqual(len(unresolved["unresolved_gaps"]), 1)
        self.assertEqual(len(unresolved["unlinked_evidence"]), 1)

    def test_build_research_status(self):
        wf = create_research_workflow("AAPL", "test")
        wf = attach_review(wf, {"title": "R1"})
        status = build_research_status(wf)
        self.assertEqual(status["symbol"], "AAPL")
        self.assertEqual(status["counts"]["reviews"], 1)

    def test_validate_clean_workflow(self):
        wf = create_research_workflow("AAPL", "test")
        violations = validate_workflow(wf)
        self.assertEqual(len(violations), 0)

    def test_validate_forbidden_top_level(self):
        wf = create_research_workflow("AAPL", "test")
        wf["recommendation"] = "buy"
        violations = validate_workflow(wf)
        self.assertGreater(len(violations), 0)

    def test_validate_forbidden_in_workspace(self):
        wf = create_research_workflow("AAPL", "test")
        wf["workspace"]["score"] = 95
        violations = validate_workflow(wf)
        self.assertGreater(len(violations), 0)

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" / "personal_research_workflow.py").read_text()
        forbidden = ["research_os", "opend", "trading", "broker"]
        for imp in forbidden:
            self.assertNotIn(f"import {imp}", src.lower())

    def test_no_forbidden_language_in_status(self):
        wf = create_research_workflow("AAPL", "test")
        status = build_research_status(wf)
        text = str(status).lower()
        for word in ["buy", "sell", "hold", "recommendation", "target_price",
                     "score", "rank", "signal", "prediction"]:
            self.assertNotIn(word, text, f"Forbidden: {word}")


if __name__ == "__main__":
    unittest.main()
