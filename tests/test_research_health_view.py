"""Test v107.4: Health View Adapter."""
import sys, unittest
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from research_health_view import (
    build_health_dashboard_view, build_integrity_panel,
    build_health_panel, build_coverage_panel,
)

class TestHealthView(unittest.TestCase):
    def setUp(self):
        now = datetime.now(timezone.utc)
        self.ws = [{
            "workspace_id": "ws1", "symbol": "AAPL", "updated_at": now.isoformat(),
            "sessions": [{"session_id": "s1", "status": "open"}],
            "reviews": [], "gaps": [], "theses": [],
            "evidence_items": [], "timeline_events": [],
        }]

    def test_integrity_panel(self):
        p = build_integrity_panel(self.ws)
        self.assertEqual(p["view_type"], "IntegrityPanel")

    def test_health_panel(self):
        p = build_health_panel(self.ws)
        self.assertEqual(p["view_type"], "HealthPanel")

    def test_coverage_panel(self):
        p = build_coverage_panel(self.ws)
        self.assertEqual(p["view_type"], "CoveragePanel")

    def test_dashboard_view(self):
        v = build_health_dashboard_view(self.ws)
        self.assertEqual(v["view_type"], "HealthDashboard")
        for key in ["integrity", "health", "coverage", "orphans", "stale"]:
            self.assertIn(key, v)

    def test_no_gui_imports(self):
        src = (PROJECT_ROOT / "src" / "research_health_view.py").read_text()
        for imp in ["tkinter", "PySide", "PyQt", "react"]:
            self.assertNotIn(imp, src.lower())

if __name__ == "__main__":
    unittest.main()
