"""Workspace Maintenance — identify stale, orphan, and unlinked objects.

Observation only. No deletion.
"""
from __future__ import annotations
from datetime import datetime, timedelta, timezone
from typing import List


def _parse_date(iso):
    if not iso: return None
    try: return datetime.fromisoformat(iso.replace("Z", "+00:00"))
    except: return None


def identify_stale_objects(workspaces: List[dict], stale_days: int = 30) -> List[dict]:
    threshold = datetime.now(timezone.utc) - timedelta(days=stale_days)
    r = []
    for ws in workspaces:
        for coll, id_key, label in [
            ("sessions", "session_id", "session"),
            ("reviews", "review_id", "review"),
            ("gaps", "gap_id", "gap"),
            ("theses", "thesis_id", "thesis"),
            ("evidence_items", "evidence_id", "evidence"),
            ("timeline_events", "event_id", "timeline"),
        ]:
            for obj in ws.get(coll, []):
                created = _parse_date(obj.get("created_at"))
                if created and created < threshold:
                    r.append({"object_type": label, "id": obj.get(id_key),
                              "workspace_id": ws.get("workspace_id"),
                              "symbol": ws.get("symbol"),
                              "created_at": obj.get("created_at"),
                              "stale_days": (datetime.now(timezone.utc) - created).days})
    return sorted(r, key=lambda x: x.get("stale_days", 0), reverse=True)


def identify_orphans(workspaces: List[dict]) -> List[dict]:
    from personal_research_integrity import validate_link_integrity
    r = []
    for ws in workspaces:
        findings = validate_link_integrity(ws)
        for f in findings:
            if "orphan" in f.get("type", ""):
                f["workspace_id"] = ws.get("workspace_id")
                f["symbol"] = ws.get("symbol")
                r.append(f)
    return r


def identify_unlinked_items(workspaces: List[dict]) -> List[dict]:
    from personal_research_integrity import validate_link_integrity
    r = []
    for ws in workspaces:
        findings = validate_link_integrity(ws)
        for f in findings:
            if "unlinked" in f.get("type", ""):
                f["workspace_id"] = ws.get("workspace_id")
                f["symbol"] = ws.get("symbol")
                r.append(f)
    return r


def build_maintenance_report(workspaces: List[dict]) -> dict:
    return {
        "report_type": "MaintenanceReport",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "workspace_count": len(workspaces),
        "stale_objects": identify_stale_objects(workspaces),
        "orphans": identify_orphans(workspaces),
        "unlinked_items": identify_unlinked_items(workspaces),
        "summary": summarize_workspace_health(workspaces),
    }


def summarize_workspace_health(workspaces: List[dict]) -> dict:
    return {
        "total_objects": sum(
            len(ws.get("sessions", [])) + len(ws.get("reviews", [])) +
            len(ws.get("gaps", [])) + len(ws.get("theses", [])) +
            len(ws.get("evidence_items", [])) + len(ws.get("timeline_events", []))
            for ws in workspaces
        ),
        "stale_count": len(identify_stale_objects(workspaces)),
        "orphan_count": len(identify_orphans(workspaces)),
        "unlinked_count": len(identify_unlinked_items(workspaces)),
    }
