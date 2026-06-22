"""Test v110.3: Reporting CLI."""
import sys, subprocess, json, os, tempfile, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CLI = PROJECT_ROOT / "scripts" / "reporting_cli.py"

class TestReportingCLI(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.store = os.path.join(self.tmp, "store.json")
        Path(self.store).write_text(json.dumps([{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [], "reviews": [], "gaps": [], "theses": [],
            "evidence_items": [{"evidence_id": "e1", "source": "10-K", "type": "filing", "symbol": "AAPL"}],
            "timeline_events": [],
        }]), encoding="utf-8")

    def _run(self, *args):
        r = subprocess.run([sys.executable, str(CLI), "--store", self.store] + list(args),
                          capture_output=True, text=True, cwd=str(PROJECT_ROOT))
        return r.stdout.strip()

    def test_report_workspace(self):
        out = self._run("workspace")
        data = json.loads(out)
        self.assertIn("report", data)

    def test_report_evidence(self):
        out = self._run("evidence")
        data = json.loads(out)
        self.assertIn("report", data)

    def test_export_json(self):
        path = os.path.join(self.tmp, "export.json")
        out = self._run("export", "--format", "json", "--output", path)
        self.assertTrue(Path(path).exists())

    def tearDown(self):
        import shutil; shutil.rmtree(self.tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()
