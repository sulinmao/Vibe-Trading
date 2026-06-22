"""Test v110.2: Search CLI."""
import sys, subprocess, json, os, tempfile, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
CLI = PROJECT_ROOT / "scripts" / "search_cli.py"

class TestSearchCLI(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.store = os.path.join(self.tmp, "store.json")
        Path(self.store).write_text(json.dumps([{
            "workspace_id": "ws1", "symbol": "AAPL", "purpose": "test",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "gaps": [{"gap_id": "g1", "description": "missing data AAPL"}],
            "reviews": [], "theses": [], "evidence_items": [], "timeline_events": [],
        }]), encoding="utf-8")

    def _run(self, *args):
        r = subprocess.run([sys.executable, str(CLI), "--store", self.store] + list(args),
                          capture_output=True, text=True, cwd=str(PROJECT_ROOT))
        return r.stdout.strip()

    def test_search_text(self):
        out = self._run("text", "missing")
        data = json.loads(out)
        self.assertGreaterEqual(data["count"], 1)

    def test_search_symbol(self):
        out = self._run("symbol", "AAPL")
        data = json.loads(out)
        self.assertGreater(data["count"], 0)

    def test_filter_open(self):
        out = self._run("open")
        data = json.loads(out)
        self.assertGreaterEqual(data["count"], 1)

    def test_filter_stale(self):
        out = self._run("stale")
        data = json.loads(out)
        self.assertIn("count", data)

    def tearDown(self):
        import shutil; shutil.rmtree(self.tmp, ignore_errors=True)

if __name__ == "__main__":
    unittest.main()
