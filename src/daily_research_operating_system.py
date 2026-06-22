"""Daily Research Operating System — single runtime summary.

Observational only. May say: Open, Pending, Stale, Recently Updated,
Unresolved, Linked, Unlinked.
May NOT say: Buy, Sell, Hold, Signal, Target Price, Expected Return,
Ranking, Score, Recommendation, Prediction.
"""
from __future__ import annotations

from datetime import datetime, timedelta, timezone
from typing import Any, Dict, List, Optional


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _parse_date(iso_str: Optional[str]) -> Optional[datetime]:
    if not iso_str:
        return None
    try:
        return datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
    except (ValueError, TypeError):
        return None


def build_daily_state(workspaces: List[dict],
                      journal_entries: List[dict],
                      as_of_date: Optional[str] = None) -> dict:
    """Build the complete daily research state from all sources."""
    as_of = as_of_date or _now_iso()
    as_of_dt = _parse_date(as_of) or datetime.now(timezone.utc)

    state = {
        "as_of_date": as_of,
        "open_sessions": list_open_sessions(workspaces),
        "open_gaps": list_open_gaps(workspaces),
        "pending_reviews": list_pending_reviews(workspaces),
        "recent_evidence": list_recent_evidence(workspaces, as_of_dt),
        "recent_timeline_activity": list_recent_timeline_activity(workspaces, as_of_dt),
        "stale_items": list_stale_items(workspaces, as_of_dt),
    }
    state["summary"] = build_daily_summary(state)
    return state


def list_open_sessions(workspaces: List[dict]) -> List[dict]:
    result = []
    for ws in workspaces:
        for s in ws.get("sessions", []):
            if s.get("status") != "closed":
                result.append({
                    "session_id": s.get("session_id"),
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "status": s.get("status", "open"),
                    "created_at": s.get("created_at"),
                })
    return result


def list_open_gaps(workspaces: List[dict]) -> List[dict]:
    result = []
    for ws in workspaces:
        for g in ws.get("gaps", []):
            if g.get("status") != "resolved":
                result.append({
                    "gap_id": g.get("gap_id"),
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "description": g.get("description"),
                    "status": g.get("status", "open"),
                })
    return result


def list_pending_reviews(workspaces: List[dict]) -> List[dict]:
    result = []
    for ws in workspaces:
        for r in ws.get("reviews", []):
            if r.get("status") in (None, "pending", "draft"):
                result.append({
                    "review_id": r.get("review_id"),
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "title": r.get("title"),
                    "created_at": r.get("created_at"),
                })
    return result


def list_recent_evidence(workspaces: List[dict],
                         as_of_dt: datetime,
                         days: int = 7) -> List[dict]:
    cutoff = as_of_dt - timedelta(days=days)
    result = []
    for ws in workspaces:
        for e in ws.get("evidence_items", []):
            created = _parse_date(e.get("created_at"))
            if created and created >= cutoff:
                result.append({
                    "evidence_id": e.get("evidence_id"),
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "source": e.get("source"),
                    "type": e.get("type"),
                    "linked": bool(e.get("thesis_id") or e.get("gap_id")),
                    "created_at": e.get("created_at"),
                })
    return result


def list_recent_timeline_activity(workspaces: List[dict],
                                  as_of_dt: datetime,
                                  days: int = 30) -> List[dict]:
    cutoff = as_of_dt - timedelta(days=days)
    result = []
    for ws in workspaces:
        for evt in ws.get("timeline_events", []):
            created = _parse_date(evt.get("created_at"))
            if created and created >= cutoff:
                result.append({
                    "event_id": evt.get("event_id"),
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "description": evt.get("description"),
                    "linked": bool(evt.get("session_id")),
                    "created_at": evt.get("created_at"),
                })
    return result


def list_stale_items(workspaces: List[dict],
                     as_of_dt: datetime,
                     stale_days: int = 30) -> List[dict]:
    threshold = as_of_dt - timedelta(days=stale_days)
    result = []
    for ws in workspaces:
        updated = _parse_date(ws.get("updated_at"))
        if updated and updated < threshold:
            has_active = (
                any(s.get("status") != "closed" for s in ws.get("sessions", [])) or
                any(g.get("status") != "resolved" for g in ws.get("gaps", []))
            )
            if has_active:
                result.append({
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "last_updated": ws.get("updated_at"),
                })
    return result


def build_daily_summary(state: dict) -> dict:
    """Observational summary — counts only, no recommendations."""
    return {
        "open_sessions": len(state.get("open_sessions", [])),
        "open_gaps": len(state.get("open_gaps", [])),
        "pending_reviews": len(state.get("pending_reviews", [])),
        "recent_evidence": len(state.get("recent_evidence", [])),
        "recent_timeline_activity": len(state.get("recent_timeline_activity", [])),
        "stale_items": len(state.get("stale_items", [])),
        "linked_evidence": sum(1 for e in state.get("recent_evidence", []) if e.get("linked")),
        "unlinked_evidence": sum(1 for e in state.get("recent_evidence", []) if not e.get("linked")),
        "linked_timeline": sum(1 for e in state.get("recent_timeline_activity", []) if e.get("linked")),
        "unlinked_timeline": sum(1 for e in state.get("recent_timeline_activity", []) if not e.get("linked")),
    }
