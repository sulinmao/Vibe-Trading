"""Reporting Integration — Explorer → Search → Filter → Reporting → Export pipeline.

Read-only, local, deterministic.
"""
from __future__ import annotations
from typing import List

from personal_research_workspace_explorer import build_workspace_explorer
from personal_research_search import search_research_objects
from personal_research_filters import filter_by_object_type
from personal_research_reporting import (
    report_workspace_summary, report_gap_summary, report_evidence_summary,
)
from personal_research_export import _to_json, _to_markdown


def explore_then_report(workspaces: List[dict]) -> dict:
    explorer = build_workspace_explorer(workspaces)
    return {
        "explorer_summary": {k: len(v) if isinstance(v, list) else v.get("total_items", 0)
                            for k, v in explorer.items()},
        "report": report_workspace_summary(workspaces),
    }


def search_then_report(workspaces: List[dict], query: str) -> dict:
    results = search_research_objects(workspaces, query)
    return {
        "query": query,
        "result_count": len(results),
        "results": results[:20],
        "report": report_workspace_summary(workspaces),
    }


def filter_then_report(workspaces: List[dict], object_type: str) -> dict:
    filtered = filter_by_object_type(workspaces, object_type)
    return {
        "object_type": object_type,
        "filtered_count": len(filtered),
        "report": report_workspace_summary(workspaces),
    }


def full_reporting_pipeline(workspaces: List[dict], query: str = "",
                            object_type: str = "", fmt: str = "json") -> dict:
    explorer = build_workspace_explorer(workspaces)
    results = search_research_objects(workspaces, query) if query else []
    filtered = filter_by_object_type(workspaces, object_type) if object_type else []
    report = {
        "workspace": report_workspace_summary(workspaces),
        "gaps": report_gap_summary(workspaces),
        "evidence": report_evidence_summary(workspaces),
    }
    export_data = {
        "pipeline": "Explorer→Search→Filter→Report→Export",
        "explorer_summary": {k: len(v) if isinstance(v, list) else v.get("total_items", 0)
                            for k, v in explorer.items()},
        "search_count": len(results),
        "filter_count": len(filtered),
        "report": report,
    }
    if fmt == "markdown":
        export_data["markdown_preview"] = _to_markdown(export_data)[:500]
    else:
        export_data["json_preview"] = _to_json(export_data)[:500]
    return export_data
