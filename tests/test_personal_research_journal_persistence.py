"""Test v97.2: Journal Persistence Integration."""
import json
import os
import shutil
import sys
import tempfile
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from personal_research_journal import (
    save_journal_entry,
    load_journal_entry,
    list_journal_entries,
    summarize_journal_history,
    find_journal_entries_for_session,
    build_journal_entry,
)


class TestJournalPersistence(unittest.TestCase):

    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.store_path = os.path.join(self.tmp, "journal_store.json")
        self.workspace = {
            "workspace_id": "ws1", "symbol": "AAPL", "purpose": "test",
            "reviews": [], "gaps": [], "theses": [], "evidence_items": [],
            "timeline_events": [], "sessions": [], "journal_entries": [],
        }

    def test_save_and_load(self):
        entry = build_journal_entry(self.workspace)
        self.assertTrue(save_journal_entry(self.store_path, entry))
        loaded = load_journal_entry(self.store_path, entry["entry_id"])
        self.assertIsNotNone(loaded)
        self.assertEqual(loaded["symbol"], "AAPL")

    def test_load_nonexistent(self):
        result = load_journal_entry(self.store_path, "nonexistent")
        self.assertIsNone(result)

    def test_list_by_symbol(self):
        entry1 = build_journal_entry(self.workspace)
        save_journal_entry(self.store_path, entry1)
        ws2 = dict(self.workspace, workspace_id="ws2", symbol="MSFT")
        entry2 = build_journal_entry(ws2)
        save_journal_entry(self.store_path, entry2)
        aapl_entries = list_journal_entries(self.store_path, symbol="AAPL")
        self.assertEqual(len(aapl_entries), 1)
        msft_entries = list_journal_entries(self.store_path, symbol="MSFT")
        self.assertEqual(len(msft_entries), 1)

    def test_list_all(self):
        entry = build_journal_entry(self.workspace)
        save_journal_entry(self.store_path, entry)
        all_entries = list_journal_entries(self.store_path)
        self.assertGreaterEqual(len(all_entries), 1)

    def test_summarize_history(self):
        entry = build_journal_entry(self.workspace)
        summary = summarize_journal_history([entry])
        self.assertEqual(summary["total_entries"], 1)
        self.assertIn("AAPL", summary["symbols_covered"])

    def test_find_by_session(self):
        entry = build_journal_entry(self.workspace)
        entry["session_id"] = "sess1"
        results = find_journal_entries_for_session([entry], "sess1")
        self.assertEqual(len(results), 1)
        empty = find_journal_entries_for_session([entry], "sess2")
        self.assertEqual(len(empty), 0)

    def test_deduplication_on_save(self):
        entry = build_journal_entry(self.workspace)
        save_journal_entry(self.store_path, entry)
        save_journal_entry(self.store_path, entry)
        all_entries = list_journal_entries(self.store_path)
        ids = [e["entry_id"] for e in all_entries]
        self.assertEqual(len(ids), len(set(ids)), "Duplicate entries found")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
