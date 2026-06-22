"""Personal Research Daily Loop — deterministic daily workflow summary.

Observational only. Never produces buy/sell/hold, target price, score, rank,
signal, alpha, expected return, or strategy.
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


def build_daily_research_loop(records: List[dict],
                              as_of_date: Optional[str] = None) -> dict:
    """Build a daily research loop summary from workspace records.

    records: list of workspace dicts.
    """
    as_of = as_of_date or _now_iso()
    as_of_dt = _parse_date(as_of) or datetime.now(timezone.utc)
    stale_threshold = as_of_dt - timedelta(days=30)

    open_sessions = list_open_research_sessions(records)
    unresolved_gaps = list_unresolved_research_gaps(records)
    recent_evidence = list_recent_evidence_items(records, as_of_dt)
    recent_events = list_recent_timeline_events(records, as_of_dt)
    stale_items = list_stale_research_items(records, stale_threshold)

    loop = {
        "as_of_date": as_of,
        "open_sessions": open_sessions,
        "unresolved_gaps": unresolved_gaps,
        "recent_evidence": recent_evidence,
        "recent_timeline_events": recent_events,
        "stale_items": stale_items,
    }
    loop["summary"] = summarize_daily_research_loop(loop)
    return loop


def list_open_research_sessions(records: List[dict]) -> List[dict]:
    """List sessions that are not closed."""
    result = []
    for ws in records:
        for s in ws.get("sessions", []):
            if s.get("status") != "closed":
                result.append({
                    "session_id": s.get("session_id"),
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "status": s.get("status", "unknown"),
                    "created_at": s.get("created_at"),
                })
    return result


def list_unresolved_research_gaps(records: List[dict]) -> List[dict]:
    """List gaps that are not resolved."""
    result = []
    for ws in records:
        for g in ws.get("gaps", []):
            if g.get("status") != "resolved":
                result.append({
                    "gap_id": g.get("gap_id"),
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "description": g.get("description"),
                    "status": g.get("status", "open"),
                    "created_at": g.get("created_at"),
                })
    return result


def list_recent_evidence_items(records: List[dict],
                               as_of_dt: datetime,
                               days: int = 7) -> List[dict]:
    """List evidence items created within the last N days."""
    cutoff = as_of_dt - timedelta(days=days)
    result = []
    for ws in records:
        for e in ws.get("evidence_items", []):
            created = _parse_date(e.get("created_at"))
            if created and created >= cutoff:
                result.append({
                    "evidence_id": e.get("evidence_id"),
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "source": e.get("source"),
                    "type": e.get("type"),
                    "created_at": e.get("created_at"),
                })
    return result


def list_recent_timeline_events(records: List[dict],
                                as_of_dt: datetime,
                                days: int = 30) -> List[dict]:
    """List timeline events within the last N days."""
    cutoff = as_of_dt - timedelta(days=days)
    result = []
    for ws in records:
        for evt in ws.get("timeline_events", []):
            created = _parse_date(evt.get("created_at"))
            if created and created >= cutoff:
                result.append({
                    "event_id": evt.get("event_id"),
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "description": evt.get("description"),
                    "created_at": evt.get("created_at"),
                })
    return result


def list_stale_research_items(records: List[dict],
                              stale_threshold: datetime) -> List[dict]:
    """List items that haven't been updated since stale_threshold."""
    result = []
    for ws in records:
        updated = _parse_date(ws.get("updated_at"))
        is_stale = updated and updated < stale_threshold
        has_unresolved = any(
            g.get("status") != "resolved" for g in ws.get("gaps", [])
        )
        has_open_sessions = any(
            s.get("status") != "closed" for s in ws.get("sessions", [])
        )
        if is_stale and (has_unresolved or has_open_sessions):
            result.append({
                "workspace_id": ws.get("workspace_id"),
                "symbol": ws.get("symbol"),
                "purpose": ws.get("purpose"),
                "last_updated": ws.get("updated_at"),
                "open_sessions": has_open_sessions,
                "unresolved_gaps": has_unresolved,
            })
    return result


def summarize_daily_research_loop(loop: dict) -> dict:
    """Summarize the daily loop with observational counts only."""
    return {
        "open_sessions": len(loop.get("open_sessions", [])),
        "unresolved_gaps": len(loop.get("unresolved_gaps", [])),
        "recent_evidence_items": len(loop.get("recent_evidence", [])),
        "recent_timeline_events": len(loop.get("recent_timeline_events", [])),
        "stale_research_items": len(loop.get("stale_items", [])),
    }
