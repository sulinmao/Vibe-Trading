"""Personal Research Export — local-only JSON and Markdown export.

No external libraries. Read-only.
"""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional

from personal_research_reporting import (
    report_workspace_summary, report_session_summary,
    report_gap_summary, report_thesis_summary,
    report_evidence_summary, report_timeline_summary,
)


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def export_workspace_snapshot(workspaces: List[dict],
                              output_path: Optional[str] = None) -> dict:
    snapshot = {
        "export_type": "WorkspaceSnapshot",
        "exported_at": _now_iso(),
        "workspace_count": len(workspaces),
        "summary": report_workspace_summary(workspaces),
        "workspaces": workspaces,
    }
    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_text(json.dumps(snapshot, indent=2, default=str), encoding="utf-8")
    return snapshot


def export_research_summary(workspaces: List[dict],
                            output_path: Optional[str] = None,
                            fmt: str = "json") -> dict:
    data = {
        "export_type": "ResearchSummary",
        "exported_at": _now_iso(),
        "workspace": report_workspace_summary(workspaces),
        "sessions": report_session_summary(workspaces),
        "gaps": report_gap_summary(workspaces),
        "theses": report_thesis_summary(workspaces),
        "evidence": report_evidence_summary(workspaces),
        "timeline": report_timeline_summary(workspaces),
    }
    if output_path:
        content = _to_json(data) if fmt == "json" else _to_markdown(data)
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_text(content, encoding="utf-8")
    return data


def export_journal_summary(store_path: str,
                           output_path: Optional[str] = None,
                           fmt: str = "json") -> dict:
    from personal_research_journal import list_journal_entries, summarize_journal_history
    entries = list_journal_entries(store_path)
    data = {
        "export_type": "JournalSummary",
        "exported_at": _now_iso(),
        "history": summarize_journal_history(entries),
        "entries": entries,
    }
    if output_path:
        content = _to_json(data) if fmt == "json" else _to_markdown(data)
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_text(content, encoding="utf-8")
    return data


def export_timeline_summary(workspaces: List[dict],
                            output_path: Optional[str] = None,
                            fmt: str = "json") -> dict:
    data = {
        "export_type": "TimelineSummary",
        "exported_at": _now_iso(),
        **report_timeline_summary(workspaces),
    }
    if output_path:
        content = _to_json(data) if fmt == "json" else _to_markdown(data)
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        Path(output_path).write_text(content, encoding="utf-8")
    return data


def _to_json(data: dict) -> str:
    return json.dumps(data, indent=2, default=str)


def _to_markdown(data: dict) -> str:
    lines = [f"# {data.get('export_type', 'Export')}",
             f"Exported: {data.get('exported_at', '')}", ""]
    for key, value in data.items():
        if key in ("export_type", "exported_at"):
            continue
        if isinstance(value, dict):
            lines.append(f"## {key}")
            for k, v in value.items():
                if isinstance(v, dict):
                    lines.append(f"### {k}")
                    for k2, v2 in v.items():
                        lines.append(f"- **{k2}**: {v2}")
                elif isinstance(v, list):
                    lines.append(f"- **{k}**: {len(v)} items")
                else:
                    lines.append(f"- **{k}**: {v}")
            lines.append("")
        elif isinstance(value, list):
            lines.append(f"## {key} ({len(value)} items)")
            for item in value[:20]:
                if isinstance(item, dict):
                    lines.append(f"- {json.dumps(item, default=str)[:120]}")
            lines.append("")
    return "\n".join(lines)
