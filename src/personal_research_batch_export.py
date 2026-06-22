"""Batch Export — export all objects of a type to JSON or Markdown."""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Optional


def _now_iso(): return datetime.now(timezone.utc).isoformat()


def _write(path, data, fmt):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(data, indent=2, default=str) if fmt == "json" else _to_md(data)
    Path(path).write_text(content, encoding="utf-8")


def _to_md(data, level=1):
    lines = [f"{'#'*level} {data.get('export_type','Export')}", f"Exported: {data.get('exported_at','')}", ""]
    for k, v in data.items():
        if k in ("export_type", "exported_at"): continue
        if isinstance(v, dict):
            lines.append(f"{'#'*(level+1)} {k}")
            for k2, v2 in v.items():
                lines.append(f"- **{k2}**: {v2}")
            lines.append("")
        elif isinstance(v, list):
            lines.append(f"{'#'*(level+1)} {k} ({len(v)} items)")
            for item in v[:10]:
                lines.append(f"- {json.dumps(item, default=str)[:100]}")
            lines.append("")
    return "\n".join(lines)


def export_sessions(workspaces: List[dict], output_path: Optional[str] = None, fmt: str = "json") -> dict:
    items = []
    for ws in workspaces:
        for s in ws.get("sessions", []):
            items.append({"session_id": s.get("session_id"), "workspace_id": ws.get("workspace_id"),
                          "symbol": ws.get("symbol"), "status": s.get("status"),
                          "created_at": s.get("created_at")})
    data = {"export_type": "SessionsExport", "exported_at": _now_iso(), "count": len(items), "sessions": items}
    if output_path: _write(output_path, data, fmt)
    return data


def export_reviews(workspaces: List[dict], output_path: Optional[str] = None, fmt: str = "json") -> dict:
    items = []
    for ws in workspaces:
        for r in ws.get("reviews", []):
            items.append({"review_id": r.get("review_id"), "workspace_id": ws.get("workspace_id"),
                          "symbol": ws.get("symbol"), "title": r.get("title"),
                          "status": r.get("status", "unknown"), "created_at": r.get("created_at")})
    data = {"export_type": "ReviewsExport", "exported_at": _now_iso(), "count": len(items), "reviews": items}
    if output_path: _write(output_path, data, fmt)
    return data


def export_gaps(workspaces: List[dict], output_path: Optional[str] = None, fmt: str = "json") -> dict:
    items = []
    for ws in workspaces:
        for g in ws.get("gaps", []):
            items.append({"gap_id": g.get("gap_id"), "workspace_id": ws.get("workspace_id"),
                          "symbol": ws.get("symbol"), "description": g.get("description"),
                          "status": g.get("status", "open"), "created_at": g.get("created_at")})
    data = {"export_type": "GapsExport", "exported_at": _now_iso(), "count": len(items), "gaps": items}
    if output_path: _write(output_path, data, fmt)
    return data


def export_theses(workspaces: List[dict], output_path: Optional[str] = None, fmt: str = "json") -> dict:
    items = []
    for ws in workspaces:
        for t in ws.get("theses", []):
            items.append({"thesis_id": t.get("thesis_id"), "workspace_id": ws.get("workspace_id"),
                          "symbol": ws.get("symbol"), "statement": t.get("statement"),
                          "status": t.get("status", "active"), "created_at": t.get("created_at")})
    data = {"export_type": "ThesesExport", "exported_at": _now_iso(), "count": len(items), "theses": items}
    if output_path: _write(output_path, data, fmt)
    return data


def export_evidence(workspaces: List[dict], output_path: Optional[str] = None, fmt: str = "json") -> dict:
    items = []
    for ws in workspaces:
        items.extend(ws.get("evidence_items", []))
    data = {"export_type": "EvidenceExport", "exported_at": _now_iso(), "count": len(items), "evidence": items}
    if output_path: _write(output_path, data, fmt)
    return data


def export_timelines(workspaces: List[dict], output_path: Optional[str] = None, fmt: str = "json") -> dict:
    items = []
    for ws in workspaces:
        items.extend(ws.get("timeline_events", []))
    data = {"export_type": "TimelinesExport", "exported_at": _now_iso(), "count": len(items), "timeline_events": items}
    if output_path: _write(output_path, data, fmt)
    return data


def export_workspace(workspaces: List[dict], output_path: Optional[str] = None, fmt: str = "json") -> dict:
    from personal_research_export import export_workspace_snapshot
    return export_workspace_snapshot(workspaces, output_path)
