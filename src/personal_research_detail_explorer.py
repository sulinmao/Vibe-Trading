"""Workspace Detail Explorer — drill into individual objects by ID.

Read-only. Returns detail dicts for session, review, gap, thesis,
evidence, timeline event, and journal entry.
"""
from __future__ import annotations

from typing import List, Optional


def get_session_detail(workspaces: List[dict], session_id: str) -> Optional[dict]:
    for ws in workspaces:
        for s in ws.get("sessions", []):
            if s.get("session_id") == session_id:
                return {"session_id": s.get("session_id"),
                        "workspace_id": ws.get("workspace_id"),
                        "symbol": ws.get("symbol"),
                        "status": s.get("status"),
                        "created_at": s.get("created_at"),
                        "linked_reviews": [r.get("review_id") for r in ws.get("reviews", [])],
                        "linked_evidence": [e.get("evidence_id") for e in ws.get("evidence_items", [])
                                           if e.get("session_id") == session_id]}
    return None


def get_review_detail(workspaces: List[dict], review_id: str) -> Optional[dict]:
    for ws in workspaces:
        for r in ws.get("reviews", []):
            if r.get("review_id") == review_id:
                return {"review_id": r.get("review_id"),
                        "workspace_id": ws.get("workspace_id"),
                        "symbol": ws.get("symbol"),
                        "title": r.get("title"),
                        "status": r.get("status"),
                        "created_at": r.get("created_at")}
    return None


def get_gap_detail(workspaces: List[dict], gap_id: str) -> Optional[dict]:
    for ws in workspaces:
        for g in ws.get("gaps", []):
            if g.get("gap_id") == gap_id:
                return {"gap_id": g.get("gap_id"),
                        "workspace_id": ws.get("workspace_id"),
                        "symbol": ws.get("symbol"),
                        "description": g.get("description"),
                        "status": g.get("status"),
                        "created_at": g.get("created_at"),
                        "linked_evidence": [e.get("evidence_id") for e in ws.get("evidence_items", [])
                                           if e.get("gap_id") == gap_id]}
    return None


def get_thesis_detail(workspaces: List[dict], thesis_id: str) -> Optional[dict]:
    for ws in workspaces:
        for t in ws.get("theses", []):
            if t.get("thesis_id") == thesis_id:
                return {"thesis_id": t.get("thesis_id"),
                        "workspace_id": ws.get("workspace_id"),
                        "symbol": ws.get("symbol"),
                        "statement": t.get("statement"),
                        "status": t.get("status"),
                        "created_at": t.get("created_at"),
                        "linked_evidence": [e.get("evidence_id") for e in ws.get("evidence_items", [])
                                           if e.get("thesis_id") == thesis_id]}
    return None


def get_evidence_detail(workspaces: List[dict], evidence_id: str) -> Optional[dict]:
    for ws in workspaces:
        for e in ws.get("evidence_items", []):
            if e.get("evidence_id") == evidence_id:
                return {"evidence_id": e.get("evidence_id"),
                        "workspace_id": ws.get("workspace_id"),
                        "symbol": ws.get("symbol"),
                        "source": e.get("source"),
                        "type": e.get("type"),
                        "thesis_id": e.get("thesis_id"),
                        "gap_id": e.get("gap_id"),
                        "session_id": e.get("session_id"),
                        "created_at": e.get("created_at")}
    return None


def get_timeline_detail(workspaces: List[dict], event_id: str) -> Optional[dict]:
    for ws in workspaces:
        for evt in ws.get("timeline_events", []):
            if evt.get("event_id") == event_id:
                return {"event_id": evt.get("event_id"),
                        "workspace_id": ws.get("workspace_id"),
                        "symbol": ws.get("symbol"),
                        "description": evt.get("description"),
                        "session_id": evt.get("session_id"),
                        "thesis_id": evt.get("thesis_id"),
                        "created_at": evt.get("created_at")}
    return None


def get_journal_detail(store_path: str, entry_id: str) -> Optional[dict]:
    from personal_research_journal import load_journal_entry
    return load_journal_entry(store_path, entry_id)
