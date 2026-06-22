"""Test v110.4: Snapshot CLI."""
import sys, subprocess, json, os, tempfile, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CLI = PROJECT_ROOT / "scripts" / "snapshot_cli.py"

class TestSnapshotCLI(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.store = os.path.join(self.tmp, "store.json")
        Path(self.store).write_text(json.dumps([{
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [], "reviews": [], "gaps": [], "theses": [],
            "evidence_items": [], "timeline_events": [],
        }]), encoding="utf-8")
        self.archive_base = os.path.join(self.tmp, "archive")

    def _run(self, *args):
        r = subprocess.run([sys.executable, str(CLI), "--store", self.store,
                          "--base", self.archive_base] + list(args),
                          capture_output=True, text=True, cwd=str(PROJECT_ROOT))
        return r.stdout.strip()

    def test_create(self):
        out = self._run("create")
        data = json.loads(out)
        self.assertEqual(data["workspace_count"], 1)

    def test_archive(self):
        out = self._run("archive")
        data = json.loads(out)
        self.assertIn("archived_workspace_count", data)

    def test_restore(self):
        self._run("archive")
        out = self._run("restore")
        data = json.loads(out)
        self.assertIn("workspace_ids", data)

    def test_history(self):
        self._run("archive")
        out = self._run("history")
        data = json.loads(out)
        self.assertIn("workspace_count", data)

    def test_health(self):
        out = self._run("health")
        data = json.loads(out)
        self.assertIn("open_items", data)

    def tearDown(self):
        import shutil; shutil.rmtree(self.tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()
