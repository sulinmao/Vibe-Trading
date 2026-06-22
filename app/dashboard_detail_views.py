"""Dashboard Detail Views — view adapters for individual research objects.

Navigation only. No editing. Read-only adapters.
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from personal_research_workflow import build_research_status, list_unresolved_items
from evidence_navigation import (
    list_evidence_by_session, list_evidence_by_thesis,
    list_evidence_by_gap, list_unlinked_evidence,
    summarize_evidence_coverage,
)
from research_timeline_review import (
    summarize_timeline_activity, summarize_timeline_by_session,
    find_unlinked_timeline_events,
)
from personal_research_daily_loop import list_open_research_sessions, list_unresolved_research_gaps


def get_session_detail(workspaces: List[dict], session_id: str) -> dict:
    """Get detail for a specific session."""
    for ws in workspaces:
        for s in ws.get("sessions", []):
            if s.get("session_id") == session_id:
                evidence = list_evidence_by_session(
                    ws.get("evidence_items", []), session_id)
                return {
                    "session_id": session_id,
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "status": s.get("status"),
                    "created_at": s.get("created_at"),
                    "evidence_count": len(evidence),
                    "evidence_items": evidence,
                }
    return {"session_id": session_id, "error": "Session not found"}


def get_gap_detail(workspaces: List[dict], gap_id: str) -> dict:
    """Get detail for a specific information gap."""
    for ws in workspaces:
        for g in ws.get("gaps", []):
            if g.get("gap_id") == gap_id:
                evidence = list_evidence_by_gap(
                    ws.get("evidence_items", []), gap_id)
                return {
                    "gap_id": gap_id,
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "description": g.get("description"),
                    "status": g.get("status", "open"),
                    "evidence_count": len(evidence),
                    "evidence_items": evidence,
                }
    return {"gap_id": gap_id, "error": "Gap not found"}


def get_evidence_detail(evidence_items: List[dict], evidence_id: str) -> dict:
    """Get detail for a specific evidence item."""
    for e in evidence_items:
        if e.get("evidence_id") == evidence_id:
            return {
                "evidence_id": evidence_id,
                "symbol": e.get("symbol"),
                "source": e.get("source"),
                "type": e.get("type"),
                "thesis_id": e.get("thesis_id"),
                "gap_id": e.get("gap_id"),
                "session_id": e.get("session_id"),
                "created_at": e.get("created_at"),
            }
    return {"evidence_id": evidence_id, "error": "Evidence not found"}


def get_timeline_detail(events: List[dict], event_id: str) -> dict:
    """Get detail for a specific timeline event."""
    for e in events:
        if e.get("event_id") == event_id:
            return {
                "event_id": event_id,
                "symbol": e.get("symbol"),
                "description": e.get("description"),
                "session_id": e.get("session_id"),
                "thesis_id": e.get("thesis_id"),
                "created_at": e.get("created_at"),
            }
    return {"event_id": event_id, "error": "Event not found"}


def get_journal_detail(journal_entries: List[dict], entry_id: str) -> Optional[dict]:
    """Get detail for a specific journal entry."""
    for e in journal_entries:
        if e.get("entry_id") == entry_id:
            return dict(e)
    return None


def get_recovery_detail(store_path: str) -> dict:
    """Get detailed recovery information."""
    from personal_research_dashboard_recovery import build_recovery_view
    return build_recovery_view(store_path)


def build_detail_view(workspaces: List[dict],
                      view_type: str,
                      object_id: str) -> dict:
    """Dispatch to the appropriate detail view based on type."""
    dispatcher = {
        "session": lambda: get_session_detail(workspaces, object_id),
        "gap": lambda: get_gap_detail(workspaces, object_id),
        "evidence": lambda: get_evidence_detail(
            sum((ws.get("evidence_items", []) for ws in workspaces), []),
            object_id,
        ),
        "timeline": lambda: get_timeline_detail(
            sum((ws.get("timeline_events", []) for ws in workspaces), []),
            object_id,
        ),
    }
    handler = dispatcher.get(view_type)
    if handler:
        return handler()
    return {"error": f"Unknown view type: {view_type}"}
