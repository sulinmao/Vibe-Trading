"""Test v102.5: Dashboard GUI Release Gate."""
import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT_DOC = PROJECT_ROOT / "docs" / "dashboard_gui_release_snapshot_v102_5.md"
CONTRACT_DOC = PROJECT_ROOT / "contracts" / "dashboard_gui_release_gate_contract.md"

sys.path.insert(0, str(PROJECT_ROOT / "app"))
sys.path.insert(0, str(PROJECT_ROOT / "src"))


class TestDashboardGUIReleaseGate(unittest.TestCase):

    def test_snapshot_exists(self):
        self.assertTrue(SNAPSHOT_DOC.exists())

    def test_contract_exists(self):
        self.assertTrue(CONTRACT_DOC.exists())

    def test_app_modules_exist(self):
        modules = [
            "app/__init__.py",
            "app/main.py",
            "app/dashboard_view.py",
            "app/dashboard_detail_views.py",
            "app/dashboard_refresh.py",
        ]
        for m in modules:
            self.assertTrue((PROJECT_ROOT / m).exists(), f"Missing: {m}")

    def test_main_exports(self):
        from main import get_dashboard_navigation, open_dashboard, navigate_to_view, get_dashboard_tab_status
        self.assertTrue(callable(get_dashboard_navigation))
        self.assertTrue(callable(open_dashboard))

    def test_dashboard_view_exports(self):
        from dashboard_view import build_dashboard_view, get_widget_summaries, get_dashboard_tab_data
        self.assertTrue(callable(build_dashboard_view))

    def test_detail_views_exports(self):
        from dashboard_detail_views import get_session_detail, get_gap_detail, get_evidence_detail
        self.assertTrue(callable(get_session_detail))

    def test_refresh_exports(self):
        from dashboard_refresh import refresh_dashboard, refresh_widget, refresh_all_views
        self.assertTrue(callable(refresh_dashboard))

    def test_no_forbidden_imports_in_app_modules(self):
        for mod_name in ["main.py", "dashboard_view.py", "dashboard_detail_views.py",
                          "dashboard_refresh.py"]:
            src = (PROJECT_ROOT / "app" / mod_name).read_text()
            for imp in ["tkinter", "opend", "research_os"]:
                self.assertNotIn(f"import {imp}", src.lower(),
                                 f"{mod_name} imports {imp}")

    def test_all_widgets_connected_in_snapshot(self):
        text = SNAPSHOT_DOC.read_text(encoding="utf-8")
        widgets = ["Open Sessions", "Pending Reviews", "Open Gaps",
                   "Recent Evidence", "Timeline Activity", "Journal Activity",
                   "Stale Research", "Recovery Alerts"]
        for w in widgets:
            self.assertIn(w, text, f"Missing widget: {w}")


if __name__ == "__main__":
    unittest.main()
