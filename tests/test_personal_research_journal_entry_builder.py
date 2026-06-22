"""Test v97.1: Personal Research Journal Entry Builder."""
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_journal import (
    build_journal_entry,
    summarize_journal_reviews,
    summarize_journal_gaps,
    summarize_journal_theses,
    summarize_journal_evidence,
    summarize_journal_timeline,
    validate_journal_entry,
)


class TestJournalEntryBuilder(unittest.TestCase):

    def setUp(self):
        self.workspace = {
            "workspace_id": "ws1", "symbol": "AAPL", "purpose": "Q review",
            "reviews": [{"review_id": "r1", "title": "Q1 review", "created_at": "2026-01-01T00:00:00Z"}],
            "gaps": [
                {"gap_id": "g1", "description": "missing data", "status": "open"},
                {"gap_id": "g2", "description": "fixed", "status": "resolved"},
            ],
            "theses": [{"thesis_id": "t1", "statement": "growth thesis", "status": "active"}],
            "evidence_items": [
                {"evidence_id": "e1", "source": "10-K", "type": "filing", "created_at": "2026-01-01T00:00:00Z"},
                {"evidence_id": "e2", "source": "Bloomberg", "type": "news", "created_at": "2026-01-02T00:00:00Z"},
            ],
            "timeline_events": [
                {"event_id": "ev1", "description": "earnings", "created_at": "2026-01-15T00:00:00Z"},
                {"event_id": "ev2", "description": "product launch", "created_at": "2026-01-10T00:00:00Z"},
            ],
            "sessions": [], "journal_entries": [],
        }

    def test_build_journal_entry(self):
        entry = build_journal_entry(self.workspace)
        self.assertEqual(entry["workspace_id"], "ws1")
        self.assertEqual(entry["symbol"], "AAPL")
        self.assertIn("reviews_summary", entry)
        self.assertIn("gaps_summary", entry)
        self.assertIn("theses_summary", entry)
        self.assertIn("evidence_summary", entry)
        self.assertIn("timeline_summary", entry)

    def test_review_summary(self):
        s = summarize_journal_reviews(self.workspace)
        self.assertEqual(s["total"], 1)

    def test_gap_summary_resolved_count(self):
        s = summarize_journal_gaps(self.workspace)
        self.assertEqual(s["total"], 2)
        self.assertEqual(s["resolved"], 1)
        self.assertEqual(s["unresolved"], 1)

    def test_thesis_summary(self):
        s = summarize_journal_theses(self.workspace)
        self.assertEqual(s["total"], 1)

    def test_evidence_summary_by_type(self):
        s = summarize_journal_evidence(self.workspace)
        self.assertEqual(s["total"], 2)
        self.assertIn("filing", s["by_type"])
        self.assertIn("news", s["by_type"])

    def test_timeline_summary_sorted(self):
        s = summarize_journal_timeline(self.workspace)
        self.assertEqual(s["total"], 2)
        self.assertEqual(s["items"][0]["event_id"], "ev2")

    def test_validate_clean_entry(self):
        entry = build_journal_entry(self.workspace)
        violations = validate_journal_entry(entry)
        self.assertEqual(len(violations), 0)

    def test_validate_forbidden_fields(self):
        bad_entry = {"entry_id": "x", "recommendation": "buy AAPL"}
        violations = validate_journal_entry(bad_entry)
        self.assertGreater(len(violations), 0)

    def test_no_forbidden_language_in_output(self):
        entry = build_journal_entry(self.workspace)
        text = str(entry).lower()
        forbidden = ["buy", "sell", "hold", "score", "rank", "target_price",
                     "prediction", "signal"]
        for word in forbidden:
            self.assertNotIn(word, text, f"Forbidden word in journal: {word}")


if __name__ == "__main__":
    unittest.main()
