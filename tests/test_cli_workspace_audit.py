"""Test v110.0: CLI Workspace Audit."""
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DOC = PROJECT_ROOT / "docs" / "cli_workspace_audit_v110_0.md"

class TestCLIAudit(unittest.TestCase):
    def test_doc_exists(self):
        self.assertTrue(DOC.exists())

    def test_all_modules_audited(self):
        text = DOC.read_text(encoding="utf-8")
        for mod in ["search", "filter", "report", "export", "snapshot",
                     "archive", "restore", "health", "integrity"]:
            self.assertIn(mod, text, f"Missing: {mod}")

if __name__ == "__main__":
    unittest.main()
