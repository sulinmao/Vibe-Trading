"""Dashboard Timeline View — display recent events and coverage.

Observation only.
"""
from __future__ import annotations

from typing import List

from research_timeline_review import (
    summarize_timeline_activity,
    summarize_timeline_by_symbol,
    find_unlinked_timeline_events,
    find_timeline_gaps,
)


def display_recent_events(events: List[dict], limit: int = 20) -> List[dict]:
    """Display most recent timeline events."""
    sorted_events = sorted(events, key=lambda e: e.get("created_at", ""), reverse=True)
    return sorted_events[:limit]


def display_event_groups(events: List[dict]) -> dict:
    """Group events by symbol."""
    by_symbol: dict = {}
    for e in events:
        sym = e.get("symbol", "unknown")
        by_symbol.setdefault(sym, []).append({
            "event_id": e.get("event_id"),
            "description": e.get("description"),
            "created_at": e.get("created_at"),
        })
    return {"by_symbol": {k: len(v) for k, v in by_symbol.items()},
            "total_events": len(events)}


def display_missing_coverage(events: List[dict]) -> dict:
    """Display unlinked events and timeline gaps."""
    return {
        "unlinked_events": find_unlinked_timeline_events(events),
        "timeline_gaps": find_timeline_gaps(events),
    }


def build_timeline_view(events: List[dict]) -> dict:
    """Build the complete timeline view for dashboard display."""
    return {
        "recent_events": display_recent_events(events),
        "event_groups": display_event_groups(events),
        "missing_coverage": display_missing_coverage(events),
        "activity_summary": summarize_timeline_activity(events),
    }
