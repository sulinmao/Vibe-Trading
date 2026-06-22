"""Personal Research Search — local, read-only search across all workspace objects.

Deterministic. No network, no OpenD, no AI.
"""
from __future__ import annotations
from typing import Any, Dict, List


def search_research_objects(workspaces: List[dict], query: str) -> List[dict]:
    """Full-text search across all object types. Case-insensitive."""
    q = query.lower()
    results = []
    for ws in workspaces:
        ws_id = ws.get("workspace_id", "")
        sym = ws.get("symbol", "")
        for s in ws.get("sessions", []):
            if q in str(s).lower():
                results.append(_hit("session", s.get("session_id"), ws_id, sym, {"status": s.get("status")}))
        for r in ws.get("reviews", []):
            if q in str(r).lower():
                results.append(_hit("review", r.get("review_id"), ws_id, sym, {"title": r.get("title")}))
        for g in ws.get("gaps", []):
            if q in str(g).lower():
                results.append(_hit("gap", g.get("gap_id"), ws_id, sym, {"description": g.get("description")}))
        for t in ws.get("theses", []):
            if q in str(t).lower():
                results.append(_hit("thesis", t.get("thesis_id"), ws_id, sym, {"statement": t.get("statement")}))
        for e in ws.get("evidence_items", []):
            if q in str(e).lower():
                results.append(_hit("evidence", e.get("evidence_id"), ws_id, e.get("symbol", sym), {"source": e.get("source"), "type": e.get("type")}))
        for evt in ws.get("timeline_events", []):
            if q in str(evt).lower():
                results.append(_hit("timeline", evt.get("event_id"), ws_id, sym, {"description": evt.get("description")}))
    return results


def search_by_symbol(workspaces: List[dict], symbol: str) -> List[dict]:
    return search_research_objects(workspaces, symbol)


def search_by_text(workspaces: List[dict], text: str) -> List[dict]:
    return search_research_objects(workspaces, text)


def search_by_tag(workspaces: List[dict], tag: str) -> List[dict]:
    q = tag.lower()
    results = []
    for ws in workspaces:
        ws_id = ws.get("workspace_id", "")
        sym = ws.get("symbol", "")
        for obj_type, collection, id_key in [
            ("evidence", ws.get("evidence_items", []), "evidence_id"),
            ("timeline", ws.get("timeline_events", []), "event_id"),
            ("review", ws.get("reviews", []), "review_id"),
            ("gap", ws.get("gaps", []), "gap_id"),
            ("thesis", ws.get("theses", []), "thesis_id"),
        ]:
            for obj in collection:
                tags = obj.get("tags", [])
                if isinstance(tags, list) and any(q in str(t).lower() for t in tags):
                    results.append(_hit(obj_type, obj.get(id_key), ws_id, sym, {}))
    return results


def build_search_index(workspaces: List[dict]) -> dict:
    """Build a deterministic search index keyed by object ID."""
    index: Dict[str, dict] = {}
    for ws in workspaces:
        ws_id = ws.get("workspace_id", "")
        sym = ws.get("symbol", "")
        for obj_type, collection, id_key in [
            ("session", ws.get("sessions", []), "session_id"),
            ("review", ws.get("reviews", []), "review_id"),
            ("gap", ws.get("gaps", []), "gap_id"),
            ("thesis", ws.get("theses", []), "thesis_id"),
            ("evidence", ws.get("evidence_items", []), "evidence_id"),
            ("timeline", ws.get("timeline_events", []), "event_id"),
        ]:
            for obj in collection:
                oid = obj.get(id_key)
                if oid:
                    index[oid] = {
                        "object_type": obj_type,
                        "object_id": oid,
                        "workspace_id": ws_id,
                        "symbol": sym,
                        "text": str(obj).lower(),
                    }
    return index


def _hit(obj_type: str, obj_id: str, ws_id: str, symbol: str, extra: dict) -> dict:
    return {"object_type": obj_type, "object_id": obj_id, "workspace_id": ws_id, "symbol": symbol, **extra}
