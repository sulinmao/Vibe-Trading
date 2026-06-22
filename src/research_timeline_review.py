"""Research Timeline Review — timeline review helpers.

Historical/descriptive only. May not forecast, predict, score, rank, or signal.
"""
from __future__ import annotations

from typing import Any, Dict, List


def build_timeline_review(events: List[dict],
                          relationships: Optional[dict] = None) -> dict:
    events_copy = [dict(e) for e in events]
    sorted_events = sorted(events_copy, key=lambda e: e.get("created_at", ""))
    return {
        "total_events": len(sorted_events),
        "events": sorted_events,
        "relationships": relationships or {},
    }


def summarize_timeline_by_symbol(events: List[dict]) -> dict:
    by_symbol: Dict[str, int] = {}
    for e in events:
        sym = e.get("symbol", "unknown")
        by_symbol[sym] = by_symbol.get(sym, 0) + 1
    return {"by_symbol": by_symbol, "total_symbols": len(by_symbol)}


def summarize_timeline_by_session(events: List[dict]) -> dict:
    by_session: Dict[str, int] = {}
    for e in events:
        sid = e.get("session_id", "unlinked")
        by_session[sid] = by_session.get(sid, 0) + 1
    return {"by_session": by_session}


def find_timeline_gaps(events: List[dict]) -> List[dict]:
    """Identify temporal gaps between consecutive events."""
    sorted_events = sorted([dict(e) for e in events],
                          key=lambda e: e.get("created_at", ""))
    gaps = []
    for i in range(1, len(sorted_events)):
        prev = sorted_events[i - 1]
        curr = sorted_events[i]
        gaps.append({
            "between_event_ids": [prev.get("event_id"), curr.get("event_id")],
            "prev_date": prev.get("created_at"),
            "curr_date": curr.get("created_at"),
            "description": f"Gap between {prev.get('event_id')} and {curr.get('event_id')}",
        })
    return gaps


def find_unlinked_timeline_events(events: List[dict]) -> List[dict]:
    return [dict(e) for e in events
            if not e.get("session_id") and not e.get("thesis_id") and not e.get("gap_id")]


def summarize_timeline_activity(events: List[dict]) -> dict:
    sorted_events = sorted([dict(e) for e in events],
                          key=lambda e: e.get("created_at", ""))
    return {
        "total_events": len(sorted_events),
        "date_range": {
            "earliest": sorted_events[0].get("created_at") if sorted_events else "",
            "latest": sorted_events[-1].get("created_at") if sorted_events else "",
        },
        "unlinked_count": len(find_unlinked_timeline_events(sorted_events)),
    }
