"""Personal Research Recovery — session recovery helpers.

Reopen previous research sessions from a local JSON store.
No Research OS store import. No OpenD dependency.
"""
from __future__ import annotations

import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def recover_workspace_by_session_id(store_path: str, session_id: str) -> Optional[dict]:
    """Recover a workspace by its session ID from the JSON store.

    Returns None if not found.
    """
    sp = Path(store_path)
    if not sp.exists():
        return None
    try:
        data = json.loads(sp.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None
    workspaces = data if isinstance(data, list) else data.get("workspaces", [])
    for ws in workspaces:
        sessions = ws.get("sessions", [])
        for s in sessions:
            if s.get("session_id") == session_id:
                return ws
    return None


def recover_recent_workspaces(store_path: str, limit: int = 10) -> List[dict]:
    """Return the most recently updated workspaces, up to limit."""
    sp = Path(store_path)
    if not sp.exists():
        return []
    try:
        data = json.loads(sp.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []
    workspaces = data if isinstance(data, list) else data.get("workspaces", [])
    sorted_ws = sorted(workspaces,
                       key=lambda w: w.get("updated_at", ""),
                       reverse=True)
    return sorted_ws[:limit]


def summarize_recovered_workspace(workspace: dict) -> dict:
    """Produce an observational summary of a recovered workspace."""
    return {
        "workspace_id": workspace.get("workspace_id"),
        "symbol": workspace.get("symbol"),
        "purpose": workspace.get("purpose"),
        "created_at": workspace.get("created_at"),
        "updated_at": workspace.get("updated_at"),
        "session_count": len(workspace.get("sessions", [])),
        "review_count": len(workspace.get("reviews", [])),
        "gap_count": len(workspace.get("gaps", [])),
        "thesis_count": len(workspace.get("theses", [])),
        "evidence_count": len(workspace.get("evidence_items", [])),
        "timeline_event_count": len(workspace.get("timeline_events", [])),
        "journal_entry_count": len(workspace.get("journal_entries", [])),
    }


def detect_incomplete_workspace_links(workspace: dict) -> List[dict]:
    """Detect incomplete or missing links within a workspace.

    Returns list of observational findings. Never recommends actions.
    """
    findings = []
    evidence_items = workspace.get("evidence_items", [])
    thesis_ids = {t.get("thesis_id") for t in workspace.get("theses", [])}
    gap_ids = {g.get("gap_id") for g in workspace.get("gaps", [])}
    for ev in evidence_items:
        linked_thesis = ev.get("thesis_id")
        linked_gap = ev.get("gap_id")
        if not linked_thesis and not linked_gap:
            findings.append({
                "type": "unlinked_evidence",
                "evidence_id": ev.get("evidence_id"),
                "description": "Evidence not linked to any thesis or gap",
            })
        elif linked_thesis and linked_thesis not in thesis_ids:
            findings.append({
                "type": "dangling_thesis_link",
                "evidence_id": ev.get("evidence_id"),
                "thesis_id": linked_thesis,
                "description": "Evidence links to non-existent thesis",
            })
        elif linked_gap and linked_gap not in gap_ids:
            findings.append({
                "type": "dangling_gap_link",
                "evidence_id": ev.get("evidence_id"),
                "gap_id": linked_gap,
                "description": "Evidence links to non-existent gap",
            })
    session_ids = {s.get("session_id") for s in workspace.get("sessions", [])}
    for evt in workspace.get("timeline_events", []):
        linked_session = evt.get("session_id")
        if linked_session and linked_session not in session_ids:
            findings.append({
                "type": "dangling_session_link",
                "event_id": evt.get("event_id"),
                "session_id": linked_session,
                "description": "Timeline event links to non-existent session",
            })
    return findings


def build_recovery_options(store_path: str) -> dict:
    """List available workspaces for recovery selection.

    Returns observational summary, never recommends which to open.
    """
    recent = recover_recent_workspaces(store_path, limit=20)
    options = []
    for ws in recent:
        options.append({
            "workspace_id": ws.get("workspace_id"),
            "symbol": ws.get("symbol"),
            "purpose": ws.get("purpose"),
            "last_updated": ws.get("updated_at"),
            "session_count": len(ws.get("sessions", [])),
        })
    return {
        "total_available": len(recent),
        "workspaces": options,
        "store_path": store_path,
        "checked_at": _now_iso(),
    }
