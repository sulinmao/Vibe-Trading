"""Cross-Link Explorer — show Session→Review→Gap→Thesis→Evidence→Timeline→Journal relationships.

Highlights: unlinked, missing, orphaned objects.
Read-only. No recommendations.
"""
from __future__ import annotations

from typing import Dict, List


def build_object_graph(workspaces: List[dict],
                       journal_store_path: str = "") -> dict:
    """Build a complete object relationship graph."""
    graph: Dict[str, List[dict]] = {
        "workspaces": [],
        "unlinked": [],
        "orphaned": [],
    }

    for ws in workspaces:
        ws_node = {
            "workspace_id": ws.get("workspace_id"),
            "symbol": ws.get("symbol"),
            "sessions": [],
            "orphaned_reviews": [],
            "orphaned_gaps": [],
            "orphaned_theses": [],
        }

        session_ids = set()
        for s in ws.get("sessions", []):
            sid = s.get("session_id")
            session_ids.add(sid)
            ws_node["sessions"].append({
                "session_id": sid,
                "status": s.get("status"),
                "linked_evidence": [e.get("evidence_id") for e in ws.get("evidence_items", [])
                                   if e.get("session_id") == sid],
                "linked_timeline": [evt.get("event_id") for evt in ws.get("timeline_events", [])
                                   if evt.get("session_id") == sid],
            })

        # Orphaned reviews (no session linking)
        for r in ws.get("reviews", []):
            ws_node["orphaned_reviews"].append({
                "review_id": r.get("review_id"),
                "title": r.get("title"),
                "reason": "No session linkage defined",
            })

        # Orphaned gaps
        for g in ws.get("gaps", []):
            gid = g.get("gap_id")
            linked_ev = [e.get("evidence_id") for e in ws.get("evidence_items", [])
                        if e.get("gap_id") == gid]
            ws_node["orphaned_gaps"].append({
                "gap_id": gid,
                "description": g.get("description"),
                "status": g.get("status"),
                "linked_evidence": linked_ev,
            })

        # Orphaned theses
        for t in ws.get("theses", []):
            tid = t.get("thesis_id")
            linked_ev = [e.get("evidence_id") for e in ws.get("evidence_items", [])
                        if e.get("thesis_id") == tid]
            ws_node["orphaned_theses"].append({
                "thesis_id": tid,
                "statement": t.get("statement"),
                "status": t.get("status"),
                "linked_evidence": linked_ev,
            })

        graph["workspaces"].append(ws_node)

    # Unlinked evidence
    for ws in workspaces:
        for e in ws.get("evidence_items", []):
            if not e.get("thesis_id") and not e.get("gap_id"):
                graph["unlinked"].append({
                    "evidence_id": e.get("evidence_id"),
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "source": e.get("source"),
                    "type": "unlinked_evidence",
                })

    # Orphaned timeline events (no session/thesis/gap)
    for ws in workspaces:
        for evt in ws.get("timeline_events", []):
            if not evt.get("session_id") and not evt.get("thesis_id") and not evt.get("gap_id"):
                graph["orphaned"].append({
                    "event_id": evt.get("event_id"),
                    "workspace_id": ws.get("workspace_id"),
                    "symbol": ws.get("symbol"),
                    "type": "orphaned_timeline_event",
                })

    return graph


def find_missing_links(workspaces: List[dict]) -> List[dict]:
    """Find evidence referencing non-existent thesis/gap IDs."""
    all_thesis_ids = set()
    all_gap_ids = set()
    for ws in workspaces:
        for t in ws.get("theses", []):
            all_thesis_ids.add(t.get("thesis_id"))
        for g in ws.get("gaps", []):
            all_gap_ids.add(g.get("gap_id"))

    missing = []
    for ws in workspaces:
        for e in ws.get("evidence_items", []):
            tid = e.get("thesis_id")
            gid = e.get("gap_id")
            if tid and tid not in all_thesis_ids:
                missing.append({"evidence_id": e.get("evidence_id"),
                                "missing_thesis_id": tid,
                                "type": "missing_thesis"})
            if gid and gid not in all_gap_ids:
                missing.append({"evidence_id": e.get("evidence_id"),
                                "missing_gap_id": gid,
                                "type": "missing_gap"})
    return missing
