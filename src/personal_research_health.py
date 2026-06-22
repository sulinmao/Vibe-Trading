"""Personal Research Health — health summary and counts.

Observation only. No financial advice.
"""
from __future__ import annotations
from datetime import datetime, timedelta, timezone
from typing import List

from personal_research_integrity import validate_link_integrity


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _parse_date(iso):
    if not iso: return None
    try: return datetime.fromisoformat(iso.replace("Z", "+00:00"))
    except: return None


def count_open_items(workspaces: List[dict]) -> int:
    n = 0
    for ws in workspaces:
        n += sum(1 for s in ws.get("sessions", []) if s.get("status") != "closed")
        n += sum(1 for g in ws.get("gaps", []) if g.get("status") != "resolved")
    return n


def count_unresolved_items(workspaces: List[dict]) -> int:
    n = 0
    for ws in workspaces:
        n += sum(1 for g in ws.get("gaps", []) if g.get("status") != "resolved")
    return n


def count_stale_items(workspaces: List[dict], stale_days: int = 30) -> int:
    threshold = datetime.now(timezone.utc) - timedelta(days=stale_days)
    n = 0
    for ws in workspaces:
        updated = _parse_date(ws.get("updated_at"))
        if updated and updated < threshold:
            has_active = (any(s.get("status") != "closed" for s in ws.get("sessions", [])) or
                          any(g.get("status") != "resolved" for g in ws.get("gaps", [])))
            if has_active:
                n += 1
    return n


def count_orphans(workspaces: List[dict]) -> int:
    n = 0
    for ws in workspaces:
        findings = validate_link_integrity(ws)
        n += sum(1 for f in findings if "orphan" in f.get("type", ""))
    return n


def count_unlinked_items(workspaces: List[dict]) -> int:
    n = 0
    for ws in workspaces:
        findings = validate_link_integrity(ws)
        n += sum(1 for f in findings if "unlinked" in f.get("type", ""))
    return n


def build_health_summary(workspaces: List[dict]) -> dict:
    return {
        "report_type": "HealthSummary",
        "generated_at": _now_iso(),
        "workspace_count": len(workspaces),
        "open_items": count_open_items(workspaces),
        "unresolved_gaps": count_unresolved_items(workspaces),
        "stale_workspaces": count_stale_items(workspaces),
        "orphans": count_orphans(workspaces),
        "unlinked_items": count_unlinked_items(workspaces),
        "total_objects": sum(
            len(ws.get("sessions", [])) + len(ws.get("reviews", [])) +
            len(ws.get("gaps", [])) + len(ws.get("theses", [])) +
            len(ws.get("evidence_items", [])) + len(ws.get("timeline_events", []))
            for ws in workspaces
        ),
    }
