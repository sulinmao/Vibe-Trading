"""Test v109.2: Migration Runtime."""
import sys, unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))
from personal_research_migration import (
    migrate_workspace, migrate_session, migrate_gap, migrate_evidence,
    migrate_all_workspace,
)

class TestMigration(unittest.TestCase):
    def setUp(self):
        self.ws = {
            "workspace_id": "ws1", "symbol": "AAPL",
            "sessions": [{"session_id": "s1", "status": "open"}],
            "gaps": [{"gap_id": "g1", "description": "G1"}],
            "evidence_items": [{"evidence_id": "e1", "source": "10-K"}],
            "reviews": [], "theses": [], "timeline_events": [],
        }

    def test_migrate_workspace_adds_version(self):
        ws = migrate_workspace(self.ws)
        self.assertEqual(ws["schema_version"], "1.0.0")
        self.assertIn("migrated_to", ws)

    def test_original_not_mutated(self):
        orig = self.ws.copy()
        migrate_workspace(self.ws)
        self.assertNotIn("schema_version", orig)

    def test_migrate_session(self):
        s = migrate_session({"session_id": "s1"})
        self.assertEqual(s["schema_version"], "1.0.0")

    def test_migrate_gap(self):
        g = migrate_gap({"gap_id": "g1", "description": "G1"})
        self.assertEqual(g["schema_version"], "1.0.0")

    def test_migrate_evidence(self):
        e = migrate_evidence({"evidence_id": "e1"})
        self.assertEqual(e["schema_version"], "1.0.0")

    def test_migrate_all_workspace(self):
        ws = migrate_all_workspace(self.ws)
        self.assertEqual(ws["schema_version"], "1.0.0")
        self.assertEqual(ws["sessions"][0]["schema_version"], "1.0.0")

    def test_idempotent(self):
        ws = migrate_workspace(self.ws)
        ws2 = migrate_workspace(ws)
        self.assertEqual(ws["schema_version"], ws2["schema_version"])

if __name__ == "__main__":
    unittest.main()
