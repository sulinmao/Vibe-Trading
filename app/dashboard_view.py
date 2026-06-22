"""Dashboard Main View — GUI-agnostic view adapter.

Wraps the dashboard renderer into view data structures
that any GUI (Tkinter, web, terminal) could render.
Read-only. No OpenD. No network. No prediction/recommendation.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from personal_research_dashboard_renderer import render_dashboard_projection
from personal_research_daily_loop import build_daily_research_loop
from personal_research_workflow import build_research_status


def build_dashboard_view(workspaces: List[dict],
                         journal_store_path: Optional[str] = None,
                         recovery_store_path: Optional[str] = None) -> dict:
    """Build the complete dashboard view for GUI rendering.

    Returns a dict with sections organized by widget type.
    Each section has: title, items (list), summary (dict).
    """
    projection = render_dashboard_projection(
        workspaces,
        journal_store_path=journal_store_path,
        recovery_store_path=recovery_store_path,
    )

    view = {
        "view_type": "DashboardView",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "widgets": {},
    }

    # Organize widgets into display-ready sections
    widget_configs = {
        "open_sessions": {"icon": "session", "color": "blue"},
        "pending_reviews": {"icon": "review", "color": "amber"},
        "open_gaps": {"icon": "gap", "color": "orange"},
        "recent_evidence": {"icon": "evidence", "color": "green"},
        "timeline_activity": {"icon": "timeline", "color": "purple"},
        "journal_activity": {"icon": "journal", "color": "teal"},
        "stale_research": {"icon": "stale", "color": "red"},
        "recovery_alerts": {"icon": "alert", "color": "rose"},
    }

    for widget_id, config in widget_configs.items():
        widget_data = projection.get("widgets", {}).get(widget_id, {})
        view["widgets"][widget_id] = {
            "id": widget_id,
            "title": widget_data.get("title", widget_id.replace("_", " ").title()),
            "icon": config["icon"],
            "color": config["color"],
            "count": widget_data.get("count", 0),
            "items": widget_data.get("items", []),
        }

    view["summary"] = projection.get("summary", {})
    return view


def get_widget_summaries(view: dict) -> List[dict]:
    """Return a flat list of widget summaries for menu/list display."""
    summaries = []
    for wid, widget in view.get("widgets", {}).items():
        summaries.append({
            "id": wid,
            "title": widget["title"],
            "icon": widget["icon"],
            "color": widget["color"],
            "count": widget["count"],
        })
    return summaries


def get_dashboard_tab_data(workspaces: List[dict]) -> dict:
    """Prepare minimal tab-level data for dashboard navigation."""
    daily = build_daily_research_loop(workspaces)
    summary = daily.get("summary", {})
    return {
        "label": "Dashboard",
        "open_sessions": summary.get("open_sessions", 0),
        "unresolved_gaps": summary.get("unresolved_gaps", 0),
        "has_alerts": summary.get("stale_items", 0) > 0,
    }
