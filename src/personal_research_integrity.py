"""Personal Research Integrity — validate workspace object consistency.

Deterministic, read-only, local.
"""
from __future__ import annotations
from typing import List


def validate_workspace_integrity(workspace: dict) -> List[dict]:
    """Run all integrity checks on a workspace. Returns list of findings."""
    findings = []
    findings.extend(validate_link_integrity(workspace))
    findings.extend(validate_reference_integrity(workspace))
    findings.extend(validate_object_integrity(workspace))
    return findings


def validate_link_integrity(workspace: dict) -> List[dict]:
    """Check cross-object link integrity."""
    f = []
    thesis_ids = {t.get("thesis_id") for t in workspace.get("theses", [])}
    gap_ids = {g.get("gap_id") for g in workspace.get("gaps", [])}
    session_ids = {s.get("session_id") for s in workspace.get("sessions", [])}

    for e in workspace.get("evidence_items", []):
        tid = e.get("thesis_id")
        gid = e.get("gap_id")
        if tid and tid not in thesis_ids:
            f.append({"type": "dangling_thesis_ref", "object": "evidence",
                      "id": e.get("evidence_id"), "refers_to": tid})
        if gid and gid not in gap_ids:
            f.append({"type": "dangling_gap_ref", "object": "evidence",
                      "id": e.get("evidence_id"), "refers_to": gid})
        if not tid and not gid:
            f.append({"type": "unlinked_evidence", "object": "evidence",
                      "id": e.get("evidence_id")})

    for evt in workspace.get("timeline_events", []):
        sid = evt.get("session_id")
        if sid and sid not in session_ids:
            f.append({"type": "dangling_session_ref", "object": "timeline",
                      "id": evt.get("event_id"), "refers_to": sid})
        if not sid and not evt.get("thesis_id") and not evt.get("gap_id"):
            f.append({"type": "orphaned_timeline", "object": "timeline",
                      "id": evt.get("event_id")})

    return f


def validate_reference_integrity(workspace: dict) -> List[dict]:
    """Check that referenced IDs exist within the workspace."""
    f = []
    all_ids = set()
    for coll, id_key in [("sessions", "session_id"), ("reviews", "review_id"),
                          ("gaps", "gap_id"), ("theses", "thesis_id"),
                          ("evidence_items", "evidence_id"),
                          ("timeline_events", "event_id")]:
        for obj in workspace.get(coll, []):
            oid = obj.get(id_key)
            if oid:
                if oid in all_ids:
                    f.append({"type": "duplicate_id", "id": oid, "collection": coll})
                all_ids.add(oid)
    return f


def validate_object_integrity(workspace: dict) -> List[dict]:
    """Check individual object integrity (required fields present)."""
    f = []
    for coll, id_key, required in [
        ("sessions", "session_id", ["session_id"]),
        ("reviews", "review_id", ["review_id"]),
        ("gaps", "gap_id", ["gap_id", "description"]),
        ("theses", "thesis_id", ["thesis_id", "statement"]),
        ("evidence_items", "evidence_id", ["evidence_id"]),
        ("timeline_events", "event_id", ["event_id", "description"]),
    ]:
        for obj in workspace.get(coll, []):
            for req in required:
                if not obj.get(req):
                    f.append({"type": "missing_required_field", "collection": coll,
                              "id": obj.get(id_key, "?"), "field": req})
    return f


def build_integrity_report(workspaces: List[dict]) -> dict:
    """Build integrity report across all workspaces."""
    all_findings = []
    for ws in workspaces:
        findings = validate_workspace_integrity(ws)
        for f in findings:
            f["workspace_id"] = ws.get("workspace_id")
            f["symbol"] = ws.get("symbol")
        all_findings.extend(findings)
    by_type = {}
    for f in all_findings:
        t = f.get("type", "unknown")
        by_type[t] = by_type.get(t, 0) + 1
    return {
        "report_type": "IntegrityReport",
        "workspace_count": len(workspaces),
        "total_findings": len(all_findings),
        "by_type": by_type,
        "findings": all_findings,
    }
