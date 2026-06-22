"""Personal Research Workflow — canonical workflow runtime.

Wraps the workspace facade into a complete research workflow.
No GUI, no OpenD, no external model, no network.
No ranking, score, recommendation, prediction.
"""
from __future__ import annotations

import copy
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from personal_research_workspace_facade import (
    start_research_workspace,
    add_review_to_workspace,
    add_gap_to_workspace,
    add_thesis_to_workspace,
    add_evidence_to_workspace,
    add_timeline_event_to_workspace,
    build_workspace_summary,
    validate_workspace_boundary,
)


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def create_research_workflow(symbol: str, purpose: str) -> dict:
    """Initialize a complete research workflow for a symbol."""
    ws = start_research_workspace(symbol, purpose)
    return {
        "workflow_id": ws["workspace_id"],
        "workspace": ws,
        "created_at": ws["created_at"],
        "updated_at": ws["updated_at"],
        "status": "active",
    }


def attach_review(workflow: dict, review: dict) -> dict:
    """Attach a review to the workflow's workspace."""
    wf = copy.deepcopy(workflow)
    wf["workspace"] = add_review_to_workspace(wf["workspace"], review)
    wf["updated_at"] = _now_iso()
    return wf


def attach_gap(workflow: dict, gap: dict) -> dict:
    """Attach an information gap to the workflow's workspace."""
    wf = copy.deepcopy(workflow)
    wf["workspace"] = add_gap_to_workspace(wf["workspace"], gap)
    wf["updated_at"] = _now_iso()
    return wf


def attach_thesis(workflow: dict, thesis: dict) -> dict:
    """Attach a thesis to the workflow's workspace."""
    wf = copy.deepcopy(workflow)
    wf["workspace"] = add_thesis_to_workspace(wf["workspace"], thesis)
    wf["updated_at"] = _now_iso()
    return wf


def attach_evidence(workflow: dict, evidence: dict) -> dict:
    """Attach evidence to the workflow's workspace."""
    wf = copy.deepcopy(workflow)
    wf["workspace"] = add_evidence_to_workspace(wf["workspace"], evidence)
    wf["updated_at"] = _now_iso()
    return wf


def attach_timeline_event(workflow: dict, event: dict) -> dict:
    """Attach a timeline event to the workflow's workspace."""
    wf = copy.deepcopy(workflow)
    wf["workspace"] = add_timeline_event_to_workspace(wf["workspace"], event)
    wf["updated_at"] = _now_iso()
    return wf


def build_workflow_summary(workflow: dict) -> dict:
    """Summarize a workflow's workspace state."""
    ws = workflow.get("workspace", {})
    return {
        "workflow_id": workflow.get("workflow_id"),
        "status": workflow.get("status"),
        "created_at": workflow.get("created_at"),
        "updated_at": workflow.get("updated_at"),
        "workspace_summary": build_workspace_summary(ws),
    }


def validate_workflow(workflow: dict) -> List[str]:
    """Validate a workflow for forbidden fields."""
    violations = []
    violations.extend(validate_workspace_boundary(workflow.get("workspace", {})))
    _FORBIDDEN = frozenset({
        "score", "rank", "signal", "recommendation", "target_price",
        "prediction", "action", "buy", "sell", "hold",
    })
    for key in workflow:
        if key.lower() in _FORBIDDEN:
            violations.append(f"Forbidden key '{key}' in workflow")
    return violations


def list_unresolved_items(workflow: dict) -> dict:
    """List all unresolved items in the workflow."""
    ws = workflow.get("workspace", {})
    return {
        "open_sessions": [s for s in ws.get("sessions", [])
                          if s.get("status") != "closed"],
        "unresolved_gaps": [g for g in ws.get("gaps", [])
                            if g.get("status") != "resolved"],
        "inactive_theses": [t for t in ws.get("theses", [])
                            if t.get("status") == "inactive"],
        "unlinked_evidence": [e for e in ws.get("evidence_items", [])
                              if not e.get("thesis_id") and not e.get("gap_id")],
        "unlinked_timeline_events": [evt for evt in ws.get("timeline_events", [])
                                     if not evt.get("session_id")],
    }


def build_research_status(workflow: dict) -> dict:
    """Build observational research status — never recommends actions."""
    unresolved = list_unresolved_items(workflow)
    ws = workflow.get("workspace", {})
    return {
        "workflow_id": workflow.get("workflow_id"),
        "symbol": ws.get("symbol"),
        "purpose": ws.get("purpose"),
        "status": workflow.get("status"),
        "updated_at": workflow.get("updated_at"),
        "counts": {
            "sessions": len(ws.get("sessions", [])),
            "reviews": len(ws.get("reviews", [])),
            "gaps": len(ws.get("gaps", [])),
            "theses": len(ws.get("theses", [])),
            "evidence_items": len(ws.get("evidence_items", [])),
            "timeline_events": len(ws.get("timeline_events", [])),
        },
        "unresolved_counts": {
            "open_sessions": len(unresolved["open_sessions"]),
            "unresolved_gaps": len(unresolved["unresolved_gaps"]),
            "inactive_theses": len(unresolved["inactive_theses"]),
            "unlinked_evidence": len(unresolved["unlinked_evidence"]),
            "unlinked_timeline_events": len(unresolved["unlinked_timeline_events"]),
        },
    }
