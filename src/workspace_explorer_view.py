"""Workspace Explorer View — GUI-agnostic view model layer.

Returns view models only. No binding to any specific GUI framework.
"""
from __future__ import annotations

from typing import Dict, List

from personal_research_workspace_explorer import build_workspace_explorer
from personal_research_detail_explorer import (
    get_session_detail, get_review_detail, get_gap_detail,
    get_thesis_detail, get_evidence_detail, get_timeline_detail,
    get_journal_detail,
)
from personal_research_link_explorer import build_object_graph, find_missing_links


def build_explorer_view_model(workspaces: List[dict],
                              journal_store_path: str = "") -> dict:
    """Build complete explorer view model for GUI rendering."""
    explorer = build_workspace_explorer(workspaces, journal_store_path)
    graph = build_object_graph(workspaces, journal_store_path)
    missing = find_missing_links(workspaces)

    return {
        "view_type": "WorkspaceExplorerView",
        "summary": {
            "total_workspaces": len(workspaces),
            "total_sessions": len(explorer["sessions"]),
            "total_reviews": len(explorer["reviews"]),
            "total_gaps": len(explorer["gaps"]),
            "total_theses": len(explorer["theses"]),
            "total_evidence": explorer["evidence"].get("total_items", 0),
            "total_timeline_events": explorer["timeline_events"].get("by_symbol", {}).get("total_symbols", 0),
            "total_unlinked": len(graph["unlinked"]),
            "total_orphaned": len(graph["orphaned"]),
            "total_missing_links": len(missing),
        },
        "explorer": explorer,
        "graph": graph,
        "missing_links": missing,
    }


def build_detail_view_model(workspaces: List[dict],
                            object_type: str,
                            object_id: str,
                            journal_store_path: str = "") -> dict:
    """Build a detail view model for a single object."""
    detail = None
    if object_type == "session":
        detail = get_session_detail(workspaces, object_id)
    elif object_type == "review":
        detail = get_review_detail(workspaces, object_id)
    elif object_type == "gap":
        detail = get_gap_detail(workspaces, object_id)
    elif object_type == "thesis":
        detail = get_thesis_detail(workspaces, object_id)
    elif object_type == "evidence":
        detail = get_evidence_detail(workspaces, object_id)
    elif object_type == "timeline":
        detail = get_timeline_detail(workspaces, object_id)
    elif object_type == "journal":
        detail = get_journal_detail(journal_store_path, object_id)

    return {
        "view_type": "DetailView",
        "object_type": object_type,
        "object_id": object_id,
        "found": detail is not None,
        "detail": detail,
    }
