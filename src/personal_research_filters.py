"""Personal Research Filters — pre-defined local, read-only filters.

Deterministic. No ranking/scoring/recommendation.
"""
from __future__ import annotations
from datetime import datetime, timedelta, timezone
from typing import List, Optional


def _parse_date(iso: Optional[str]) -> Optional[datetime]:
    if not iso: return None
    try: return datetime.fromisoformat(iso.replace("Z", "+00:00"))
    except: return None


def filter_open_sessions(workspaces: List[dict]) -> List[dict]:
    r = []
    for ws in workspaces:
        for s in ws.get("sessions", []):
            if s.get("status") != "closed":
                r.append({"session_id": s.get("session_id"), "workspace_id": ws.get("workspace_id"),
                          "symbol": ws.get("symbol"), "status": s.get("status")})
    return r


def filter_unresolved_gaps(workspaces: List[dict]) -> List[dict]:
    r = []
    for ws in workspaces:
        for g in ws.get("gaps", []):
            if g.get("status") != "resolved":
                r.append({"gap_id": g.get("gap_id"), "workspace_id": ws.get("workspace_id"),
                          "symbol": ws.get("symbol"), "description": g.get("description"),
                          "status": g.get("status", "open")})
    return r


def filter_unlinked_evidence(workspaces: List[dict]) -> List[dict]:
    r = []
    for ws in workspaces:
        for e in ws.get("evidence_items", []):
            if not e.get("thesis_id") and not e.get("gap_id"):
                r.append({"evidence_id": e.get("evidence_id"), "workspace_id": ws.get("workspace_id"),
                          "symbol": ws.get("symbol"), "source": e.get("source")})
    return r


def filter_stale_items(workspaces: List[dict], as_of_date: Optional[str] = None) -> List[dict]:
    as_of = _parse_date(as_of_date) or datetime.now(timezone.utc)
    threshold = as_of - timedelta(days=30)
    r = []
    for ws in workspaces:
        updated = _parse_date(ws.get("updated_at"))
        if updated and updated < threshold:
            has_open = any(s.get("status") != "closed" for s in ws.get("sessions", []))
            has_unresolved = any(g.get("status") != "resolved" for g in ws.get("gaps", []))
            if has_open or has_unresolved:
                r.append({"workspace_id": ws.get("workspace_id"), "symbol": ws.get("symbol"),
                          "last_updated": ws.get("updated_at")})
    return r


def filter_by_object_type(workspaces: List[dict], object_type: str) -> List[dict]:
    mapping = {
        "session": ("sessions", "session_id"),
        "review": ("reviews", "review_id"),
        "gap": ("gaps", "gap_id"),
        "thesis": ("theses", "thesis_id"),
        "evidence": ("evidence_items", "evidence_id"),
        "timeline": ("timeline_events", "event_id"),
    }
    if object_type not in mapping:
        return []
    collection_key, id_key = mapping[object_type]
    r = []
    for ws in workspaces:
        for obj in ws.get(collection_key, []):
            r.append({"id": obj.get(id_key), "workspace_id": ws.get("workspace_id"),
                      "symbol": ws.get("symbol"), "object_type": object_type})
    return r


def filter_by_date_range(workspaces: List[dict], start: Optional[str] = None,
                         end: Optional[str] = None) -> List[dict]:
    start_dt = _parse_date(start)
    end_dt = _parse_date(end)
    r = []
    for ws in workspaces:
        for collection_key, id_key, obj_type in [
            ("sessions", "session_id", "session"),
            ("reviews", "review_id", "review"),
            ("gaps", "gap_id", "gap"),
            ("theses", "thesis_id", "thesis"),
            ("evidence_items", "evidence_id", "evidence"),
            ("timeline_events", "event_id", "timeline"),
        ]:
            for obj in ws.get(collection_key, []):
                created = _parse_date(obj.get("created_at"))
                if created:
                    if start_dt and created < start_dt: continue
                    if end_dt and created > end_dt: continue
                    r.append({"id": obj.get(id_key), "object_type": obj_type,
                              "workspace_id": ws.get("workspace_id"),
                              "symbol": ws.get("symbol"), "created_at": obj.get("created_at")})
    return r
