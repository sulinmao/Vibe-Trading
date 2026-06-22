"""Test v110.1: Workspace CLI."""
import sys, subprocess, json, os, tempfile, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CLI = PROJECT_ROOT / "scripts" / "workspace_cli.py"

class TestWorkspaceCLI(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.store = os.path.join(self.tmp, "store.json")
        Path(self.store).write_text(json.dumps([{
            "workspace_id": "ws1", "symbol": "AAPL", "purpose": "test",
            "updated_at": "2026-01-01T00:00:00Z",
            "sessions": [], "reviews": [], "gaps": [], "theses": [],
            "evidence_items": [], "timeline_events": [],
        }]), encoding="utf-8")

    def _run(self, *args):
        r = subprocess.run([sys.executable, str(CLI), "--store", self.store] + list(args),
                          capture_output=True, text=True, cwd=str(PROJECT_ROOT))
        return r.stdout.strip()

    def test_list(self):
        out = self._run("list")
        data = json.loads(out)
        self.assertEqual(data["count"], 1)

    def test_summary(self):
        out = self._run("summary")
        data = json.loads(out)
        self.assertIn("summary", data)

    def test_health(self):
        out = self._run("health")
        data = json.loads(out)
        self.assertIn("open_items", data)

    def test_explorer(self):
        out = self._run("explorer")
        data = json.loads(out)
        self.assertIn("sessions", data)

    def tearDown(self):
        import shutil; shutil.rmtree(self.tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()
