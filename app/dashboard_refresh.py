"""Dashboard Refresh Layer — manual refresh for dashboard data.

Local only. Deterministic. No scheduler. Manual refresh only.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from dashboard_view import build_dashboard_view
from main import get_dashboard_tab_status, DASHBOARD_NAV_ENTRIES
from dashboard_detail_views import build_detail_view
from personal_research_dashboard_renderer import render_dashboard_projection


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class DashboardRefreshState:
    """Tracks the last refresh time and caches the last view."""

    def __init__(self):
        self.last_full_refresh: Optional[str] = None
        self.last_widget_refresh: Dict[str, str] = {}
        self.cached_view: Optional[dict] = None

    def needs_refresh(self, widget_id: Optional[str] = None,
                      max_age_seconds: int = 300) -> bool:
        """Check if data needs refresh based on age."""
        if widget_id:
            last = self.last_widget_refresh.get(widget_id)
        else:
            last = self.last_full_refresh
        if last is None:
            return True
        try:
            dt = datetime.fromisoformat(last.replace("Z", "+00:00"))
            age = (datetime.now(timezone.utc) - dt).total_seconds()
            return age > max_age_seconds
        except (ValueError, TypeError):
            return True

    def mark_refreshed(self, widget_id: Optional[str] = None):
        """Mark a widget or full dashboard as refreshed."""
        now = _now_iso()
        if widget_id:
            self.last_widget_refresh[widget_id] = now
        else:
            self.last_full_refresh = now

    def invalidate(self):
        """Force all data to be stale."""
        self.last_full_refresh = None
        self.last_widget_refresh.clear()
        self.cached_view = None


# Module-level state
_refresh_state = DashboardRefreshState()


def get_refresh_state() -> DashboardRefreshState:
    """Get the singleton refresh state tracker."""
    return _refresh_state


def refresh_dashboard(workspaces: List[dict],
                      journal_store_path: Optional[str] = None,
                      recovery_store_path: Optional[str] = None,
                      force: bool = False) -> dict:
    """Refresh the full dashboard view.

    If force=False and data is fresh, returns cached view.
    """
    state = get_refresh_state()
    if not force and not state.needs_refresh() and state.cached_view:
        result = dict(state.cached_view)
        result["refreshed"] = False
        result["cached_at"] = state.last_full_refresh
        return result

    view = build_dashboard_view(
        workspaces,
        journal_store_path=journal_store_path,
        recovery_store_path=recovery_store_path,
    )
    view["refreshed"] = True
    view["refreshed_at"] = _now_iso()

    state.cached_view = view
    state.mark_refreshed()
    return view


def refresh_widget(workspaces: List[dict],
                   widget_id: str,
                   journal_store_path: Optional[str] = None,
                   recovery_store_path: Optional[str] = None,
                   force: bool = False) -> dict:
    """Refresh a single widget."""
    state = get_refresh_state()
    if not force and not state.needs_refresh(widget_id):
        if state.cached_view:
            widget = state.cached_view.get("widgets", {}).get(widget_id)
            if widget:
                return {"widget_id": widget_id, "refreshed": False,
                        "data": widget}

    view = build_dashboard_view(
        workspaces,
        journal_store_path=journal_store_path,
        recovery_store_path=recovery_store_path,
    )
    widget = view.get("widgets", {}).get(widget_id, {})
    state.mark_refreshed(widget_id)
    if state.cached_view:
        state.cached_view["widgets"][widget_id] = widget

    return {"widget_id": widget_id, "refreshed": True,
            "refreshed_at": _now_iso(), "data": widget}


def refresh_all_views(workspaces: List[dict],
                      journal_store_path: Optional[str] = None,
                      recovery_store_path: Optional[str] = None) -> dict:
    """Force refresh the entire dashboard and all views."""
    state = get_refresh_state()
    state.invalidate()

    view = refresh_dashboard(
        workspaces,
        journal_store_path=journal_store_path,
        recovery_store_path=recovery_store_path,
        force=True,
    )

    return {
        "refreshed": True,
        "refreshed_at": _now_iso(),
        "dashboard": view,
        "tab_status": get_dashboard_tab_status(workspaces),
    }
