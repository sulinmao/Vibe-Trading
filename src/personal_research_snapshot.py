"""Personal Research Snapshot — create point-in-time snapshots of workspace objects.

Read-only relative to source data. Deterministic.
"""
from __future__ import annotations
import copy
from datetime import datetime, timezone
from typing import List


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def create_workspace_snapshot(workspace: dict) -> dict:
    ws = copy.deepcopy(workspace)
    ws["snapshot_id"] = f"snap-{ws.get('workspace_id','?')}-{_now_iso()}"
    ws["snapshot_at"] = _now_iso()
    return ws


def create_session_snapshot(workspace: dict, session_id: str) -> dict:
    for s in workspace.get("sessions", []):
        if s.get("session_id") == session_id:
            return {"snapshot_at": _now_iso(), "workspace_id": workspace.get("workspace_id"),
                    "symbol": workspace.get("symbol"), "session": copy.deepcopy(s)}
    return {}


def create_review_snapshot(workspace: dict, review_id: str) -> dict:
    for r in workspace.get("reviews", []):
        if r.get("review_id") == review_id:
            return {"snapshot_at": _now_iso(), "workspace_id": workspace.get("workspace_id"),
                    "symbol": workspace.get("symbol"), "review": copy.deepcopy(r)}
    return {}


def create_gap_snapshot(workspace: dict, gap_id: str) -> dict:
    for g in workspace.get("gaps", []):
        if g.get("gap_id") == gap_id:
            return {"snapshot_at": _now_iso(), "workspace_id": workspace.get("workspace_id"),
                    "symbol": workspace.get("symbol"), "gap": copy.deepcopy(g)}
    return {}


def create_thesis_snapshot(workspace: dict, thesis_id: str) -> dict:
    for t in workspace.get("theses", []):
        if t.get("thesis_id") == thesis_id:
            return {"snapshot_at": _now_iso(), "workspace_id": workspace.get("workspace_id"),
                    "symbol": workspace.get("symbol"), "thesis": copy.deepcopy(t)}
    return {}


def create_evidence_snapshot(workspace: dict, evidence_id: str) -> dict:
    for e in workspace.get("evidence_items", []):
        if e.get("evidence_id") == evidence_id:
            return {"snapshot_at": _now_iso(), "workspace_id": workspace.get("workspace_id"),
                    "symbol": workspace.get("symbol"), "evidence": copy.deepcopy(e)}
    return {}


def create_timeline_snapshot(workspace: dict, event_id: str) -> dict:
    for evt in workspace.get("timeline_events", []):
        if evt.get("event_id") == event_id:
            return {"snapshot_at": _now_iso(), "workspace_id": workspace.get("workspace_id"),
                    "symbol": workspace.get("symbol"), "timeline_event": copy.deepcopy(evt)}
    return {}
