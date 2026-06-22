"""Test v103.5: Workspace Explorer Release Gate."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


class TestWorkspaceExplorerReleaseGate(unittest.TestCase):
    def test_all_modules_exist(self):
        for m in ["personal_research_workspace_explorer.py",
                  "personal_research_detail_explorer.py",
                  "personal_research_link_explorer.py",
                  "workspace_explorer_view.py"]:
            self.assertTrue((PROJECT_ROOT / "src" / m).exists(), f"Missing: {m}")

    def test_all_docs_exist(self):
        for d in ["workspace_explorer_audit_v103_0.md",
                  "workspace_explorer_release_snapshot_v103_5.md"]:
            self.assertTrue((PROJECT_ROOT / "docs" / d).exists(), f"Missing: {d}")

    def test_contract_exists(self):
        self.assertTrue((PROJECT_ROOT / "contracts" /
                         "workspace_explorer_release_gate_contract.md").exists())

    def test_no_gui_imports_in_view(self):
        src = (PROJECT_ROOT / "src" / "workspace_explorer_view.py").read_text()
        for imp in ["tkinter", "PySide", "PyQt", "react"]:
            self.assertNotIn(imp, src.lower())


if __name__ == "__main__":
    unittest.main()
