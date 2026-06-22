"""Personal Research Reporting — build summary reports for all object types.

dict output only. Read-only, local, deterministic.
No forbidden features.
"""
from __future__ import annotations
from datetime import datetime, timezone
from typing import List


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def report_workspace_summary(workspaces: List[dict]) -> dict:
    total = {"sessions": 0, "reviews": 0, "gaps": 0, "theses": 0,
             "evidence": 0, "timeline": 0, "journal": 0}
    symbols = set()
    for ws in workspaces:
        symbols.add(ws.get("symbol", "unknown"))
        total["sessions"] += len(ws.get("sessions", []))
        total["reviews"] += len(ws.get("reviews", []))
        total["gaps"] += len(ws.get("gaps", []))
        total["theses"] += len(ws.get("theses", []))
        total["evidence"] += len(ws.get("evidence_items", []))
        total["timeline"] += len(ws.get("timeline_events", []))
    return {"report_type": "WorkspaceSummary", "generated_at": _now_iso(),
            "workspace_count": len(workspaces), "symbols": sorted(symbols),
            "totals": total}


def report_session_summary(workspaces: List[dict]) -> dict:
    open_s = closed_s = 0
    for ws in workspaces:
        for s in ws.get("sessions", []):
            if s.get("status") == "closed": closed_s += 1
            else: open_s += 1
    return {"report_type": "SessionSummary", "total": open_s + closed_s,
            "open": open_s, "closed": closed_s}


def report_review_summary(workspaces: List[dict]) -> dict:
    items = []
    for ws in workspaces:
        for r in ws.get("reviews", []):
            items.append({"review_id": r.get("review_id"), "title": r.get("title"),
                          "symbol": ws.get("symbol"), "status": r.get("status", "unknown"),
                          "created_at": r.get("created_at")})
    return {"report_type": "ReviewSummary", "total": len(items), "items": items}


def report_gap_summary(workspaces: List[dict]) -> dict:
    resolved = unresolved = 0
    unresolved_items = []
    for ws in workspaces:
        for g in ws.get("gaps", []):
            if g.get("status") == "resolved": resolved += 1
            else:
                unresolved += 1
                unresolved_items.append({"gap_id": g.get("gap_id"),
                    "symbol": ws.get("symbol"), "description": g.get("description"),
                    "status": g.get("status", "open")})
    return {"report_type": "GapSummary", "total": resolved + unresolved,
            "resolved": resolved, "unresolved": unresolved,
            "unresolved_items": unresolved_items}


def report_thesis_summary(workspaces: List[dict]) -> dict:
    active = inactive = 0
    items = []
    for ws in workspaces:
        for t in ws.get("theses", []):
            st = t.get("status", "active")
            if st == "active": active += 1
            else: inactive += 1
            items.append({"thesis_id": t.get("thesis_id"), "statement": t.get("statement"),
                          "symbol": ws.get("symbol"), "status": st})
    return {"report_type": "ThesisSummary", "total": active + inactive,
            "active": active, "inactive": inactive, "items": items}


def report_evidence_summary(workspaces: List[dict]) -> dict:
    from evidence_navigation import summarize_evidence_coverage
    all_ev = []
    for ws in workspaces:
        all_ev.extend(ws.get("evidence_items", []))
    cov = summarize_evidence_coverage(all_ev)
    cov["report_type"] = "EvidenceSummary"
    return cov


def report_timeline_summary(workspaces: List[dict]) -> dict:
    from research_timeline_review import summarize_timeline_activity
    all_evt = []
    for ws in workspaces:
        all_evt.extend(ws.get("timeline_events", []))
    s = summarize_timeline_activity(all_evt)
    s["report_type"] = "TimelineSummary"
    return s
