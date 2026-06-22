"""Personal Research Dashboard Renderer — local-only projection engine.

Read-only. Deterministic. No GUI framework, no OpenD, no network.
Produces DashboardProjection dicts from existing research modules.
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from personal_research_workspace_facade import build_workspace_summary
from personal_research_recovery import detect_incomplete_workspace_links
from personal_research_daily_loop import build_daily_research_loop
from personal_research_journal import list_journal_entries
from evidence_navigation import summarize_evidence_coverage, list_unlinked_evidence
from research_timeline_review import summarize_timeline_activity
from daily_research_operating_system import build_daily_state
from personal_research_workflow import list_unresolved_items


def render_dashboard_projection(workspaces: List[dict],
                                journal_store_path: Optional[str] = None,
                                recovery_store_path: Optional[str] = None) -> dict:
    """Produce a complete DashboardProjection from all data sources.

    Returns a deterministic, JSON-serializable dict.
    """
    daily_state = build_daily_state(workspaces, [])

    projection: Dict[str, Any] = {
        "projection_type": "DashboardProjection",
        "widgets": {},
    }

    # Widget: Open Sessions
    projection["widgets"]["open_sessions"] = {
        "title": "Open Sessions",
        "count": daily_state["summary"]["open_sessions"],
        "items": daily_state["open_sessions"],
    }

    # Widget: Pending Reviews
    projection["widgets"]["pending_reviews"] = {
        "title": "Pending Reviews",
        "count": daily_state["summary"]["pending_reviews"],
        "items": daily_state["pending_reviews"],
    }

    # Widget: Open Gaps
    projection["widgets"]["open_gaps"] = {
        "title": "Open Gaps",
        "count": daily_state["summary"]["open_gaps"],
        "items": daily_state["open_gaps"],
    }

    # Widget: Recent Evidence
    projection["widgets"]["recent_evidence"] = {
        "title": "Recent Evidence",
        "count": daily_state["summary"]["recent_evidence"],
        "items": daily_state["recent_evidence"],
    }

    # Widget: Timeline Activity
    projection["widgets"]["timeline_activity"] = {
        "title": "Timeline Activity",
        "count": daily_state["summary"]["recent_timeline_activity"],
        "items": daily_state["recent_timeline_activity"],
    }

    # Widget: Journal Activity (from store if available)
    journal_entries = []
    if journal_store_path:
        try:
            journal_entries = list_journal_entries(journal_store_path)
        except Exception:
            journal_entries = []
    projection["widgets"]["journal_activity"] = {
        "title": "Journal Activity",
        "count": len(journal_entries),
        "items": journal_entries[:20],
    }

    # Widget: Stale Research
    projection["widgets"]["stale_research"] = {
        "title": "Stale Research",
        "count": daily_state["summary"]["stale_items"],
        "items": daily_state["stale_items"],
    }

    # Widget: Recovery Alerts (from recovery if store available)
    recovery_alerts: List[dict] = []
    if recovery_store_path:
        try:
            from personal_research_recovery import recover_recent_workspaces
            recent = recover_recent_workspaces(recovery_store_path, limit=10)
            for ws in recent:
                findings = detect_incomplete_workspace_links(ws)
                for f in findings:
                    f["workspace_id"] = ws.get("workspace_id")
                    f["symbol"] = ws.get("symbol")
                recovery_alerts.extend(findings)
        except Exception:
            pass
    projection["widgets"]["recovery_alerts"] = {
        "title": "Recovery Alerts",
        "count": len(recovery_alerts),
        "items": recovery_alerts[:20],
    }

    # Aggregate summary
    projection["summary"] = daily_state["summary"]
    projection["summary"]["recovery_alerts"] = len(recovery_alerts)

    return projection
