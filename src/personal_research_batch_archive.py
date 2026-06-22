"""Batch Archive — archive all objects of a type across workspaces.

Thin wrappers around personal_research_archive.
"""
from __future__ import annotations
from typing import List
from personal_research_archive import (
    archive_session, archive_review, archive_gap,
    archive_thesis, archive_evidence, archive_timeline,
    archive_workspace as _archive_ws, archive_all_workspace,
)


def archive_sessions(base_path: str, workspaces: List[dict]) -> List[str]:
    r = []
    for ws in workspaces:
        for s in ws.get("sessions", []):
            p = archive_session(base_path, ws, s.get("session_id", ""))
            if p: r.append(p)
    return r


def archive_reviews(base_path: str, workspaces: List[dict]) -> List[str]:
    r = []
    for ws in workspaces:
        for rev in ws.get("reviews", []):
            p = archive_review(base_path, ws, rev.get("review_id", ""))
            if p: r.append(p)
    return r


def archive_gaps(base_path: str, workspaces: List[dict]) -> List[str]:
    r = []
    for ws in workspaces:
        for g in ws.get("gaps", []):
            p = archive_gap(base_path, ws, g.get("gap_id", ""))
            if p: r.append(p)
    return r


def archive_theses(base_path: str, workspaces: List[dict]) -> List[str]:
    r = []
    for ws in workspaces:
        for t in ws.get("theses", []):
            p = archive_thesis(base_path, ws, t.get("thesis_id", ""))
            if p: r.append(p)
    return r


def archive_evidence(base_path: str, workspaces: List[dict]) -> List[str]:
    r = []
    for ws in workspaces:
        for e in ws.get("evidence_items", []):
            p = archive_evidence(base_path, ws, e.get("evidence_id", ""))
            if p: r.append(p)
    return r


def archive_timelines(base_path: str, workspaces: List[dict]) -> List[str]:
    r = []
    for ws in workspaces:
        for evt in ws.get("timeline_events", []):
            p = archive_timeline(base_path, ws, evt.get("event_id", ""))
            if p: r.append(p)
    return r


def archive_workspace(base_path: str, workspaces: List[dict]) -> dict:
    results = {}
    for ws in workspaces:
        wid = ws.get("workspace_id", "?")
        results[wid] = archive_all_workspace(base_path, ws)
    return {"archived_workspace_count": len(results), "results": results}
