"""Search + Explorer Integration — unified Explorer → Search → Filter → Detail pipeline.

Read-only, local, deterministic.
"""
from __future__ import annotations
from typing import List, Optional

from personal_research_workspace_explorer import build_workspace_explorer
from personal_research_search import search_research_objects
from personal_research_filters import filter_by_object_type
from personal_research_detail_explorer import (
    get_session_detail, get_review_detail, get_gap_detail,
    get_thesis_detail, get_evidence_detail, get_timeline_detail,
)


def explore_then_search(workspaces: List[dict], query: str) -> dict:
    return {
        "explorer_summary": {k: len(v) if isinstance(v, list) else v.get("total_items", 0)
                            for k, v in build_workspace_explorer(workspaces).items()},
        "search_results": search_research_objects(workspaces, query),
        "query": query,
    }


def search_then_detail(workspaces: List[dict], query: str) -> List[dict]:
    results = search_research_objects(workspaces, query)
    details = []
    for r in results:
        detail = _get_detail(workspaces, r["object_type"], r["object_id"])
        if detail:
            details.append({"search_result": r, "detail": detail})
    return details


def filter_then_explore(workspaces: List[dict], object_type: str) -> dict:
    filtered = filter_by_object_type(workspaces, object_type)
    return {"object_type": object_type, "filtered_count": len(filtered), "items": filtered}


def full_pipeline(workspaces: List[dict], query: str = "", object_type: str = "") -> dict:
    explorer = build_workspace_explorer(workspaces)
    search_results = search_research_objects(workspaces, query) if query else []
    filtered = filter_by_object_type(workspaces, object_type) if object_type else []
    details = []
    for r in search_results[:10]:
        d = _get_detail(workspaces, r["object_type"], r["object_id"])
        if d:
            details.append({"search_result": r, "detail": d})
    return {
        "pipeline": "Explorer→Search→Filter→Detail",
        "explorer_summary": {k: len(v) if isinstance(v, list) else v.get("total_items", 0)
                            for k, v in explorer.items()},
        "search_count": len(search_results),
        "filter_count": len(filtered),
        "detail_count": len(details),
        "top_details": details,
    }


def _get_detail(workspaces, obj_type, obj_id):
    mapping = {
        "session": get_session_detail,
        "review": get_review_detail,
        "gap": get_gap_detail,
        "thesis": get_thesis_detail,
        "evidence": get_evidence_detail,
        "timeline": get_timeline_detail,
    }
    fn = mapping.get(obj_type)
    return fn(workspaces, obj_id) if fn else None
