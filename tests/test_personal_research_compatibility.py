"""Test v109.3: Compatibility Runtime."""
import sys, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_compatibility import (
    validate_backward_compatibility, validate_forward_compatibility,
    identify_incompatible_fields, build_compatibility_report,
)

class TestCompatibility(unittest.TestCase):
    def setUp(self):
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1"}],
            "reviews": [], "gaps": [], "theses": [],
            "evidence_items": [{"evidence_id": "e1", "unknown_field": "test"}],
            "timeline_events": [],
        }]

    def test_backward_clean(self):
        issues = validate_backward_compatibility({"session_id": "s1"}, "session")
        self.assertEqual(len(issues), 0)

    def test_backward_missing_required(self):
        issues = validate_backward_compatibility({"status": "open"}, "session")
        self.assertGreater(len(issues), 0)

    def test_forward_unknown_field(self):
        issues = validate_forward_compatibility({"session_id": "s1", "score": 5}, "session")
        self.assertGreater(len(issues), 0)

    def test_identify_incompatible(self):
        fields = identify_incompatible_fields({"session_id": "s1", "score": 5}, "session")
        self.assertGreater(len(fields), 0)

    def test_compatibility_report(self):
        r = build_compatibility_report(self.ws)
        self.assertGreaterEqual(r["findings_count"], 1)

if __name__ == "__main__":
    unittest.main()
