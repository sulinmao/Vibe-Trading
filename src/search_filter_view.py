"""Search & Filter View — GUI-agnostic view models.

No GUI framework dependency. Returns view models only.
"""
from __future__ import annotations
from typing import List
from personal_research_search import (
    search_research_objects, build_search_index,
)
from personal_research_filters import (
    filter_open_sessions, filter_unresolved_gaps,
    filter_unlinked_evidence, filter_stale_items,
    filter_by_object_type, filter_by_date_range,
)
from personal_research_detail_explorer import (
    get_session_detail, get_review_detail, get_gap_detail,
    get_thesis_detail, get_evidence_detail, get_timeline_detail,
)
from personal_research_workspace_explorer import build_workspace_explorer


def build_search_view_model(workspaces: List[dict], query: str = "") -> dict:
    results = search_research_objects(workspaces, query) if query else []
    return {
        "view_type": "SearchView",
        "query": query,
        "result_count": len(results),
        "results": results[:50],
        "index_size": len(build_search_index(workspaces)),
    }


def build_filter_view_model(workspaces: List[dict]) -> dict:
    return {
        "view_type": "FilterView",
        "open_sessions": filter_open_sessions(workspaces),
        "unresolved_gaps": filter_unresolved_gaps(workspaces),
        "unlinked_evidence": filter_unlinked_evidence(workspaces),
        "stale_items": filter_stale_items(workspaces),
    }


def build_filtered_explorer_view(workspaces: List[dict],
                                 object_type: str = "",
                                 query: str = "") -> dict:
    explorer = build_workspace_explorer(workspaces)
    filtered = explorer.copy()
    if object_type and object_type in filtered:
        items = filtered[object_type]
        if isinstance(items, list) and query:
            filtered[object_type] = [i for i in items if query.lower() in str(i).lower()]
    search_results = search_research_objects(workspaces, query) if query else []
    return {
        "view_type": "FilteredExplorerView",
        "object_type": object_type or "all",
        "query": query,
        "filtered_explorer": filtered,
        "search_results": search_results,
    }
