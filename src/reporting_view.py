"""Reporting View — GUI-agnostic view models for reports and exports.

No GUI framework dependency. Returns view models only.
"""
from __future__ import annotations
from typing import List

from personal_research_reporting import (
    report_workspace_summary, report_session_summary,
    report_gap_summary, report_thesis_summary,
    report_evidence_summary, report_timeline_summary,
)
from personal_research_export import (
    export_workspace_snapshot, export_research_summary,
    export_timeline_summary,
)


def build_report_view_model(workspaces: List[dict]) -> dict:
    return {
        "view_type": "ReportView",
        "workspace": report_workspace_summary(workspaces),
        "sessions": report_session_summary(workspaces),
        "gaps": report_gap_summary(workspaces),
        "theses": report_thesis_summary(workspaces),
        "evidence": report_evidence_summary(workspaces),
        "timeline": report_timeline_summary(workspaces),
    }


def build_export_view_model(workspaces: List[dict],
                            journal_store_path: str = "") -> dict:
    return {
        "view_type": "ExportView",
        "available_formats": ["json", "markdown"],
        "snapshot_preview": {
            "workspace_count": len(workspaces),
            "symbols": list({ws.get("symbol") for ws in workspaces}),
        },
        "summary_preview": report_workspace_summary(workspaces),
    }
