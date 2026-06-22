"""Dashboard Main Entry Point — navigation integration.

Provides the main dashboard navigation surface.
No startup dependency on any GUI framework.
Dashboard opens independently.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from dashboard_view import build_dashboard_view, get_widget_summaries, get_dashboard_tab_data


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


# ── Dashboard navigation entries ──────────────────────────────────────

DASHBOARD_NAV_ENTRIES = [
    {"id": "overview", "label": "Dashboard Overview", "icon": "dashboard"},
    {"id": "sessions", "label": "Open Sessions", "icon": "session"},
    {"id": "gaps", "label": "Open Gaps", "icon": "gap"},
    {"id": "reviews", "label": "Pending Reviews", "icon": "review"},
    {"id": "evidence", "label": "Evidence", "icon": "evidence"},
    {"id": "timeline", "label": "Timeline", "icon": "timeline"},
    {"id": "journal", "label": "Journal", "icon": "journal"},
    {"id": "recovery", "label": "Recovery Alerts", "icon": "alert"},
    {"id": "stale", "label": "Stale Research", "icon": "stale"},
]


def get_dashboard_navigation() -> List[dict]:
    """Return the dashboard navigation menu structure."""
    return list(DASHBOARD_NAV_ENTRIES)


# ── Navigation to widget ID mapping ──────────────────────────────────

NAV_TO_WIDGET = {
    "overview": None,
    "sessions": "open_sessions",
    "gaps": "open_gaps",
    "reviews": "pending_reviews",
    "evidence": "recent_evidence",
    "timeline": "timeline_activity",
    "journal": "journal_activity",
    "recovery": "recovery_alerts",
    "stale": "stale_research",
}


def open_dashboard(workspaces: List[dict],
                   journal_store_path: Optional[str] = None,
                   recovery_store_path: Optional[str] = None,
                   target_view: Optional[str] = None) -> dict:
    """Open the dashboard and return view data.

    If target_view is specified, returns a filtered/modal view.
    If None, returns the full dashboard overview.
    """
    view = build_dashboard_view(
        workspaces,
        journal_store_path=journal_store_path,
        recovery_store_path=recovery_store_path,
    )

    result = {
        "action": "open_dashboard",
        "timestamp": _now_iso(),
        "navigation": DASHBOARD_NAV_ENTRIES,
    }

    if target_view and target_view != "overview":
        # Map navigation ID to widget ID
        widget_id = NAV_TO_WIDGET.get(target_view)
        widget = view.get("widgets", {}).get(widget_id) if widget_id else None
        if widget:
            result["view_type"] = target_view
            result["widget"] = widget
        else:
            result["view_type"] = "overview"
            result["widgets"] = view.get("widgets", {})
            result["summary"] = view.get("summary", {})
    else:
        result["view_type"] = "overview"
        result["widgets"] = view.get("widgets", {})
        result["summary"] = view.get("summary", {})

    return result


def navigate_to_view(workspaces: List[dict],
                     view_id: str,
                     journal_store_path: Optional[str] = None,
                     recovery_store_path: Optional[str] = None) -> dict:
    """Navigate to a specific dashboard view by ID."""
    return open_dashboard(
        workspaces,
        journal_store_path=journal_store_path,
        recovery_store_path=recovery_store_path,
        target_view=view_id,
    )


def get_dashboard_tab_status(workspaces: List[dict]) -> dict:
    """Get dashboard tab-level status for UI rendering."""
    tab_data = get_dashboard_tab_data(workspaces)
    return {
        "tab_label": tab_data.get("label", "Dashboard"),
        "badge_count": tab_data.get("open_sessions", 0),
        "has_alerts": tab_data.get("has_alerts", False),
        "timestamp": _now_iso(),
    }
