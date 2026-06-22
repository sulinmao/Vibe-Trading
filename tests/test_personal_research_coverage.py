"""Test v107.3: Coverage Runtime."""
import sys, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_coverage import (
    build_coverage_summary, calculate_evidence_coverage,
    calculate_timeline_coverage, identify_coverage_gaps,
)

class TestCoverage(unittest.TestCase):
    def setUp(self):
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1"}],
            "gaps": [{"gap_id": "g1", "description": "G1"},
                     {"gap_id": "g2", "description": "G2"}],
            "theses": [{"thesis_id": "t1", "statement": "T1"}],
            "evidence_items": [{"evidence_id": "e1", "thesis_id": "t1"}],
            "timeline_events": [
                {"event_id": "ev1", "session_id": "s1"},
                {"event_id": "ev2"},
            ],
            "reviews": [{"review_id": "r1", "status": "pending"}],
        }]

    def test_evidence_coverage(self):
        cov = calculate_evidence_coverage(self.ws)
        self.assertEqual(cov["total_gaps"], 2)
        self.assertEqual(cov["gaps_with_evidence"], 0)

    def test_timeline_coverage(self):
        cov = calculate_timeline_coverage(self.ws)
        self.assertEqual(cov["total_events"], 2)
        self.assertEqual(cov["linked_to_session"], 1)

    def test_coverage_gaps(self):
        gaps = identify_coverage_gaps(self.ws)
        self.assertGreaterEqual(len(gaps), 2)

    def test_build_summary(self):
        s = build_coverage_summary(self.ws)
        self.assertIn("evidence_coverage", s)
        self.assertIn("coverage_gaps", s)

if __name__ == "__main__":
    unittest.main()
