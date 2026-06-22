"""Workspace Explorer — unified read-only explorer for all research objects.

Lists all objects across workspaces. Read-only, local, deterministic.
No network, no OpenD, no AI calls.
"""
from __future__ import annotations

from typing import List

from personal_research_dashboard_navigation import (
    navigate_sessions, navigate_reviews, navigate_gaps,
    navigate_theses, navigate_evidence, navigate_timeline,
    navigate_journal,
)
from personal_research_journal import list_journal_entries


def list_sessions(workspaces: List[dict]) -> List[dict]:
    return navigate_sessions(workspaces)


def list_reviews(workspaces: List[dict]) -> List[dict]:
    return navigate_reviews(workspaces)


def list_gaps(workspaces: List[dict]) -> List[dict]:
    return navigate_gaps(workspaces)


def list_theses(workspaces: List[dict]) -> List[dict]:
    return navigate_theses(workspaces)


def list_evidence(workspaces: List[dict]) -> dict:
    all_evidence = []
    for ws in workspaces:
        all_evidence.extend(ws.get("evidence_items", []))
    return navigate_evidence(all_evidence)


def list_timeline_events(workspaces: List[dict]) -> dict:
    all_events = []
    for ws in workspaces:
        all_events.extend(ws.get("timeline_events", []))
    return navigate_timeline(all_events)


def list_journal_entries_explorer(store_path: str = "") -> dict:
    entries = list_journal_entries(store_path) if store_path else []
    return navigate_journal(entries)


def build_workspace_explorer(workspaces: List[dict],
                             journal_store_path: str = "") -> dict:
    """Build the complete workspace explorer snapshot."""
    return {
        "sessions": list_sessions(workspaces),
        "reviews": list_reviews(workspaces),
        "gaps": list_gaps(workspaces),
        "theses": list_theses(workspaces),
        "evidence": list_evidence(workspaces),
        "timeline_events": list_timeline_events(workspaces),
        "journal": list_journal_entries_explorer(journal_store_path),
    }
