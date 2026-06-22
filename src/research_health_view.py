"""Research Health View — GUI-agnostic view models for integrity/health/coverage.

No GUI framework dependency.
"""
from __future__ import annotations
from typing import List

from personal_research_integrity import build_integrity_report
from personal_research_health import build_health_summary
from personal_research_coverage import build_coverage_summary


def build_integrity_panel(workspaces: List[dict]) -> dict:
    return {"view_type": "IntegrityPanel",
            **build_integrity_report(workspaces)}


def build_health_panel(workspaces: List[dict]) -> dict:
    return {"view_type": "HealthPanel",
            **build_health_summary(workspaces)}


def build_coverage_panel(workspaces: List[dict]) -> dict:
    return {"view_type": "CoveragePanel",
            **build_coverage_summary(workspaces)}


def build_orphan_panel(workspaces: List[dict]) -> dict:
    report = build_integrity_report(workspaces)
    orphans = [f for f in report["findings"] if "orphan" in f.get("type", "")]
    return {"view_type": "OrphanPanel", "count": len(orphans), "items": orphans}


def build_stale_panel(workspaces: List[dict]) -> dict:
    from personal_research_filters import filter_stale_items
    return {"view_type": "StalePanel", "items": filter_stale_items(workspaces)}


def build_health_dashboard_view(workspaces: List[dict]) -> dict:
    return {
        "view_type": "HealthDashboard",
        "integrity": build_integrity_panel(workspaces),
        "health": build_health_panel(workspaces),
        "coverage": build_coverage_panel(workspaces),
        "orphans": build_orphan_panel(workspaces),
        "stale": build_stale_panel(workspaces),
    }
