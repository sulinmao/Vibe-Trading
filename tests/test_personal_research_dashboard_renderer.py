"""Test v100.6: Personal Research Dashboard Renderer."""
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_dashboard_renderer import render_dashboard_projection


class TestDashboardRenderer(unittest.TestCase):

    def setUp(self):
        now = datetime.now(timezone.utc)
        self.workspaces = [
            {
                "workspace_id": "ws1", "symbol": "AAPL", "purpose": "review",
                "created_at": now.isoformat(), "updated_at": now.isoformat(),
                "sessions": [
                    {"session_id": "s1", "status": "open",
                     "created_at": now.isoformat()},
                ],
                "gaps": [
                    {"gap_id": "g1", "description": "open gap",
                     "status": "open"},
                ],
                "reviews": [
                    {"review_id": "r1", "title": "pending",
                     "status": "pending", "created_at": now.isoformat()},
                ],
                "evidence_items": [
                    {"evidence_id": "e1", "source": "10-K", "type": "filing",
                     "created_at": now.isoformat(), "thesis_id": "t1"},
                    {"evidence_id": "e2", "source": "blog", "type": "news",
                     "created_at": now.isoformat()},
                ],
                "timeline_events": [
                    {"event_id": "ev1", "description": "earnings",
                     "created_at": now.isoformat(), "session_id": "s1"},
                ],
                "theses": [], "journal_entries": [],
            },
        ]

    def test_projection_has_all_widgets(self):
        proj = render_dashboard_projection(self.workspaces)
        widgets = proj["widgets"]
        for name in ["open_sessions", "pending_reviews", "open_gaps",
                     "recent_evidence", "timeline_activity", "journal_activity",
                     "stale_research", "recovery_alerts"]:
            self.assertIn(name, widgets, f"Missing widget: {name}")

    def test_projection_type(self):
        proj = render_dashboard_projection(self.workspaces)
        self.assertEqual(proj["projection_type"], "DashboardProjection")

    def test_open_sessions_count(self):
        proj = render_dashboard_projection(self.workspaces)
        self.assertEqual(proj["widgets"]["open_sessions"]["count"], 1)

    def test_open_gaps_count(self):
        proj = render_dashboard_projection(self.workspaces)
        self.assertEqual(proj["widgets"]["open_gaps"]["count"], 1)

    def test_recovery_alerts_without_store(self):
        proj = render_dashboard_projection(self.workspaces)
        self.assertEqual(proj["widgets"]["recovery_alerts"]["count"], 0)

    def test_summary_present(self):
        proj = render_dashboard_projection(self.workspaces)
        self.assertIn("summary", proj)
        self.assertIn("open_sessions", proj["summary"])

    def test_no_forbidden_language(self):
        proj = render_dashboard_projection(self.workspaces)
        text = str(proj).lower()
        for word in ["buy", "sell", "hold", "signal", "target_price",
                     "expected_return", "ranking", "score",
                     "recommendation", "prediction"]:
            self.assertNotIn(word, text, f"Forbidden: {word}")

    def test_deterministic_same_input(self):
        p1 = render_dashboard_projection(self.workspaces)
        p2 = render_dashboard_projection(self.workspaces)
        self.assertEqual(p1["widgets"]["open_sessions"]["count"],
                         p2["widgets"]["open_sessions"]["count"])

    def test_no_forbidden_imports(self):
        src = (PROJECT_ROOT / "src" /
               "personal_research_dashboard_renderer.py").read_text()
        for imp in ["research_os", "opend", "trading", "broker", "flask",
                    "react", "django", "fastapi"]:
            self.assertNotIn(f"import {imp}", src.lower())


if __name__ == "__main__":
    unittest.main()
