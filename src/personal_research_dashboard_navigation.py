"""Dashboard Navigation — navigate research objects by category.

Read-only wrappers around existing navigation modules.
No ranking, no scoring, no recommendations.
"""
from __future__ import annotations

from typing import Dict, List

from evidence_navigation import (
    list_evidence_by_symbol, list_evidence_by_session,
    list_evidence_by_thesis, list_evidence_by_gap,
    build_evidence_navigation_index,
)
from research_timeline_review import (
    summarize_timeline_by_symbol, summarize_timeline_by_session,
)


def navigate_sessions(workspaces: List[dict]) -> List[dict]:
    """List all sessions across workspaces with navigation context."""
    result = []
    for ws in workspaces:
        for s in ws.get("sessions", []):
            result.append({
                "session_id": s.get("session_id"),
                "workspace_id": ws.get("workspace_id"),
                "symbol": ws.get("symbol"),
                "status": s.get("status", "unknown"),
                "created_at": s.get("created_at"),
            })
    return result


def navigate_reviews(workspaces: List[dict]) -> List[dict]:
    """List all reviews across workspaces."""
    result = []
    for ws in workspaces:
        for r in ws.get("reviews", []):
            result.append({
                "review_id": r.get("review_id"),
                "workspace_id": ws.get("workspace_id"),
                "symbol": ws.get("symbol"),
                "title": r.get("title"),
                "status": r.get("status", "unknown"),
                "created_at": r.get("created_at"),
            })
    return result


def navigate_gaps(workspaces: List[dict]) -> List[dict]:
    """List all gaps across workspaces."""
    result = []
    for ws in workspaces:
        for g in ws.get("gaps", []):
            result.append({
                "gap_id": g.get("gap_id"),
                "workspace_id": ws.get("workspace_id"),
                "symbol": ws.get("symbol"),
                "description": g.get("description"),
                "status": g.get("status", "open"),
                "created_at": g.get("created_at"),
            })
    return result


def navigate_theses(workspaces: List[dict]) -> List[dict]:
    """List all theses across workspaces."""
    result = []
    for ws in workspaces:
        for t in ws.get("theses", []):
            result.append({
                "thesis_id": t.get("thesis_id"),
                "workspace_id": ws.get("workspace_id"),
                "symbol": ws.get("symbol"),
                "statement": t.get("statement"),
                "status": t.get("status", "active"),
                "created_at": t.get("created_at"),
            })
    return result


def navigate_evidence(evidence_items: List[dict]) -> dict:
    """Build evidence navigation index."""
    return build_evidence_navigation_index(evidence_items)


def navigate_timeline(events: List[dict]) -> dict:
    """Summarize timeline by symbol and session."""
    return {
        "by_symbol": summarize_timeline_by_symbol(events),
        "by_session": summarize_timeline_by_session(events),
    }


def navigate_journal(journal_entries: List[dict]) -> dict:
    """Summarize journal entries by symbol."""
    by_symbol: Dict[str, int] = {}
    for e in journal_entries:
        sym = e.get("symbol", "unknown")
        by_symbol[sym] = by_symbol.get(sym, 0) + 1
    return {
        "total_entries": len(journal_entries),
        "by_symbol": by_symbol,
    }
