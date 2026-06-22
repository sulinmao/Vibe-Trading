"""Test v99.0: Timeline Usability Audit."""
import unittest
from pathlib import Path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

class TestTimelineUsabilityAudit(unittest.TestCase):
    def test_audit_exists(self):
        self.assertTrue((PROJECT_ROOT / "docs/timeline_usability_audit_v99_0.md").exists())

    def test_capabilities(self):
        text = (PROJECT_ROOT / "docs/timeline_usability_audit_v99_0.md").read_text(encoding="utf-8")
        for cap in ["Event sorting", "Event filtering", "Event grouping",
                    "Session linkage", "Evidence linkage", "Gap/thesis linkage",
                    "Missing coverage", "Timeline summary", "Journal integration"]:
            self.assertIn(cap, text)

if __name__ == "__main__":
    unittest.main()
