"""Dashboard Journal View — display recent entries and history.

Observation only. Journal entries are descriptive.
"""
from __future__ import annotations

from typing import List, Optional

from personal_research_journal import (
    list_journal_entries,
    summarize_journal_history,
)


def display_recent_entries(store_path: str, limit: int = 10) -> List[dict]:
    """Display most recent journal entries."""
    try:
        return list_journal_entries(store_path)[:limit]
    except Exception:
        return []


def display_journal_history(store_path: str) -> dict:
    """Display journal history summary."""
    try:
        entries = list_journal_entries(store_path)
        return summarize_journal_history(entries)
    except Exception:
        return {"total_entries": 0, "symbols_covered": [], "date_range": {}}


def display_session_activity(store_path: str) -> List[dict]:
    """Group journal entries by session."""
    try:
        entries = list_journal_entries(store_path)
    except Exception:
        return []
    by_session: dict = {}
    for e in entries:
        sid = e.get("session_id", "unlinked")
        by_session.setdefault(sid, []).append(e.get("entry_id"))
    return [{"session_id": k, "entry_count": len(v), "entry_ids": v}
            for k, v in by_session.items()]


def build_journal_view(store_path: str) -> dict:
    """Build the complete journal view for dashboard display."""
    return {
        "recent_entries": display_recent_entries(store_path),
        "history": display_journal_history(store_path),
        "session_activity": display_session_activity(store_path),
    }
