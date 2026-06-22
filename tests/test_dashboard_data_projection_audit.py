"""Test v100.5: Dashboard Data Projection Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "dashboard_data_projection_audit_v100_5.md"

class TestDashboardProjectionAudit(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_all_data_sources_audited(self):
        text = DOC.read_text(encoding="utf-8")
        sources = ["personal_research_workspace_facade", "personal_research_recovery",
                   "personal_research_daily_loop", "personal_research_journal",
                   "evidence_navigation", "research_timeline_review",
                   "personal_research_workflow", "daily_research_operating_system"]
        for s in sources:
            self.assertIn(s, text, f"Missing data source: {s}")

    def test_all_allowed_widgets(self):
        text = DOC.read_text(encoding="utf-8")
        widgets = ["Open Sessions", "Pending Reviews", "Open Gaps",
                   "Recent Evidence", "Timeline Activity", "Journal Activity",
                   "Stale Research", "Recovery Alerts"]
        for w in widgets:
            self.assertIn(w, text, f"Missing widget: {w}")

    def test_forbidden_widgets_documented(self):
        text = DOC.read_text(encoding="utf-8")
        forbidden = ["Buy/Sell", "Target Price", "Portfolio", "PnL",
                     "Signal", "Ranking", "Prediction", "Expected Return",
                     "Auto Strategy"]
        for f in forbidden:
            self.assertIn(f, text, f"Missing forbidden: {f}")

    def test_dashboard_readiness(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("Dashboard is build-ready", text)

    def test_boundary_compliance(self):
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("[x] No trading", text)
        self.assertIn("[x] No GUI implementation", text)

if __name__ == "__main__":
    unittest.main()
