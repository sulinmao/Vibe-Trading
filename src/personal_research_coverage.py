"""Personal Research Coverage — evidence/timeline/review coverage analysis.

Observation only. No recommendations.
"""
from __future__ import annotations
from typing import List


def build_coverage_summary(workspaces: List[dict]) -> dict:
    return {
        "evidence_coverage": calculate_evidence_coverage(workspaces),
        "timeline_coverage": calculate_timeline_coverage(workspaces),
        "review_coverage": calculate_review_coverage(workspaces),
        "coverage_gaps": identify_coverage_gaps(workspaces),
    }


def calculate_evidence_coverage(workspaces: List[dict]) -> dict:
    total_gaps = total_theses = 0
    covered_gaps = covered_theses = 0
    for ws in workspaces:
        total_gaps += len(ws.get("gaps", []))
        total_theses += len(ws.get("theses", []))
        gap_ids = {g.get("gap_id") for g in ws.get("gaps", [])}
        thesis_ids = {t.get("thesis_id") for t in ws.get("theses", [])}
        ev_gap_ids = set()
        ev_thesis_ids = set()
        for e in ws.get("evidence_items", []):
            gid = e.get("gap_id")
            tid = e.get("thesis_id")
            if gid: ev_gap_ids.add(gid)
            if tid: ev_thesis_ids.add(tid)
        covered_gaps += len(ev_gap_ids & gap_ids)
        covered_theses += len(ev_thesis_ids & thesis_ids)
    return {
        "total_gaps": total_gaps,
        "gaps_with_evidence": covered_gaps,
        "total_theses": total_theses,
        "theses_with_evidence": covered_theses,
    }


def calculate_timeline_coverage(workspaces: List[dict]) -> dict:
    total_events = total_sessions = 0
    linked_events = 0
    for ws in workspaces:
        total_events += len(ws.get("timeline_events", []))
        total_sessions += len(ws.get("sessions", []))
        linked_events += sum(1 for e in ws.get("timeline_events", [])
                             if e.get("session_id"))
    return {
        "total_events": total_events,
        "linked_to_session": linked_events,
        "unlinked_events": total_events - linked_events,
        "total_sessions": total_sessions,
    }


def calculate_review_coverage(workspaces: List[dict]) -> dict:
    total_reviews = 0
    pending = 0
    for ws in workspaces:
        reviews = ws.get("reviews", [])
        total_reviews += len(reviews)
        pending += sum(1 for r in reviews if r.get("status") in (None, "pending", "draft"))
    return {"total_reviews": total_reviews, "pending": pending}


def identify_coverage_gaps(workspaces: List[dict]) -> List[dict]:
    gaps = []
    for ws in workspaces:
        ws_id = ws.get("workspace_id", "?")
        sym = ws.get("symbol", "?")
        gids = {g.get("gap_id") for g in ws.get("gaps", [])}
        tids = {t.get("thesis_id") for t in ws.get("theses", [])}
        ev_gids = {e.get("gap_id") for e in ws.get("evidence_items", []) if e.get("gap_id")}
        ev_tids = {e.get("thesis_id") for e in ws.get("evidence_items", []) if e.get("thesis_id")}
        for gid in gids - ev_gids:
            gaps.append({"workspace_id": ws_id, "symbol": sym,
                        "type": "gap_without_evidence", "gap_id": gid})
        for tid in tids - ev_tids:
            gaps.append({"workspace_id": ws_id, "symbol": sym,
                        "type": "thesis_without_evidence", "thesis_id": tid})
    return gaps
