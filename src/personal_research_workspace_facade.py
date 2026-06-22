"""Personal Research Workspace Facade — local-only command facade.

Provides pure helpers to operate the research workflow through one module.
No network, no OpenD, no external model calls, no GUI, no Research OS.
"""
from __future__ import annotations

import copy
import json
import uuid
from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

# ── Forbidden field names ──────────────────────────────────────────────
_FORBIDDEN_FIELDS = frozenset({
    "score", "rank", "signal", "recommendation", "target_price",
    "prediction", "action", "buy", "sell", "hold", "upside", "downside",
    "alpha", "expected_return", "strategy", "portfolio", "pnl",
})


def _make_id() -> str:
    return uuid.uuid4().hex[:12]


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _validate_no_forbidden(data: dict, path: str = "root") -> None:
    """Recursively reject forbidden fields."""
    for key in data:
        if key.lower() in _FORBIDDEN_FIELDS:
            raise ValueError(f"Forbidden field '{key}' at {path}")
    for key, value in data.items():
        if isinstance(value, dict):
            _validate_no_forbidden(value, f"{path}.{key}")
        elif isinstance(value, list):
            for i, item in enumerate(value):
                if isinstance(item, dict):
                    _validate_no_forbidden(item, f"{path}.{key}[{i}]")


# ── Workspace data structures ──────────────────────────────────────────

def start_research_workspace(symbol: str, purpose: str,
                             created_at: Optional[str] = None) -> dict:
    """Create a new research workspace for a symbol.

    Returns a workspace dict with empty collections.
    """
    created = created_at or _now_iso()
    workspace = {
        "workspace_id": _make_id(),
        "symbol": symbol,
        "purpose": purpose,
        "created_at": created,
        "updated_at": created,
        "sessions": [],
        "reviews": [],
        "gaps": [],
        "theses": [],
        "evidence_items": [],
        "timeline_events": [],
        "journal_entries": [],
    }
    _validate_no_forbidden(workspace)
    return workspace


def add_review_to_workspace(workspace: dict, review: dict) -> dict:
    """Attach a review to the workspace (defensive copy)."""
    ws = copy.deepcopy(workspace)
    _validate_no_forbidden(review, "review")
    review_copy = copy.deepcopy(review)
    review_copy.setdefault("review_id", _make_id())
    review_copy.setdefault("created_at", _now_iso())
    existing_ids = {r.get("review_id") for r in ws["reviews"]}
    if review_copy["review_id"] not in existing_ids:
        ws["reviews"].append(review_copy)
    ws["updated_at"] = _now_iso()
    return ws


def add_gap_to_workspace(workspace: dict, gap: dict) -> dict:
    """Attach an information gap to the workspace."""
    ws = copy.deepcopy(workspace)
    _validate_no_forbidden(gap, "gap")
    gap_copy = copy.deepcopy(gap)
    gap_copy.setdefault("gap_id", _make_id())
    gap_copy.setdefault("created_at", _now_iso())
    existing_ids = {g.get("gap_id") for g in ws["gaps"]}
    if gap_copy["gap_id"] not in existing_ids:
        ws["gaps"].append(gap_copy)
    ws["updated_at"] = _now_iso()
    return ws


def add_thesis_to_workspace(workspace: dict, thesis: dict) -> dict:
    """Attach a research thesis to the workspace."""
    ws = copy.deepcopy(workspace)
    _validate_no_forbidden(thesis, "thesis")
    thesis_copy = copy.deepcopy(thesis)
    thesis_copy.setdefault("thesis_id", _make_id())
    thesis_copy.setdefault("created_at", _now_iso())
    existing_ids = {t.get("thesis_id") for t in ws["theses"]}
    if thesis_copy["thesis_id"] not in existing_ids:
        ws["theses"].append(thesis_copy)
    ws["updated_at"] = _now_iso()
    return ws


def add_evidence_to_workspace(workspace: dict, evidence: dict) -> dict:
    """Attach an evidence item to the workspace."""
    ws = copy.deepcopy(workspace)
    _validate_no_forbidden(evidence, "evidence")
    ev_copy = copy.deepcopy(evidence)
    ev_copy.setdefault("evidence_id", _make_id())
    ev_copy.setdefault("created_at", _now_iso())
    existing_ids = {e.get("evidence_id") for e in ws["evidence_items"]}
    if ev_copy["evidence_id"] not in existing_ids:
        ws["evidence_items"].append(ev_copy)
    ws["updated_at"] = _now_iso()
    return ws


def add_timeline_event_to_workspace(workspace: dict, event: dict) -> dict:
    """Attach a timeline event to the workspace."""
    ws = copy.deepcopy(workspace)
    _validate_no_forbidden(event, "timeline_event")
    evt_copy = copy.deepcopy(event)
    evt_copy.setdefault("event_id", _make_id())
    evt_copy.setdefault("created_at", _now_iso())
    existing_ids = {e.get("event_id") for e in ws["timeline_events"]}
    if evt_copy["event_id"] not in existing_ids:
        ws["timeline_events"].append(evt_copy)
    ws["updated_at"] = _now_iso()
    return ws


def build_workspace_summary(workspace: dict) -> dict:
    """Produce an observational summary of the workspace."""
    return {
        "workspace_id": workspace.get("workspace_id"),
        "symbol": workspace.get("symbol"),
        "purpose": workspace.get("purpose"),
        "counts": {
            "sessions": len(workspace.get("sessions", [])),
            "reviews": len(workspace.get("reviews", [])),
            "gaps": len(workspace.get("gaps", [])),
            "theses": len(workspace.get("theses", [])),
            "evidence_items": len(workspace.get("evidence_items", [])),
            "timeline_events": len(workspace.get("timeline_events", [])),
            "journal_entries": len(workspace.get("journal_entries", [])),
        },
        "linked_ids": {
            "review_ids": [r.get("review_id") for r in workspace.get("reviews", [])],
            "gap_ids": [g.get("gap_id") for g in workspace.get("gaps", [])],
            "thesis_ids": [t.get("thesis_id") for t in workspace.get("theses", [])],
            "evidence_ids": [e.get("evidence_id") for e in workspace.get("evidence_items", [])],
            "event_ids": [e.get("event_id") for e in workspace.get("timeline_events", [])],
        },
    }


def validate_workspace_boundary(workspace: dict) -> List[str]:
    """Check workspace for forbidden fields. Returns list of violations."""
    violations = []
    forbidden_lower = {f.lower() for f in _FORBIDDEN_FIELDS}

    def _check(data: dict, path: str = "root") -> None:
        for key in data:
            if key.lower() in forbidden_lower:
                violations.append(f"Forbidden field '{key}' at {path}")
        for key, value in data.items():
            if isinstance(value, dict):
                _check(value, f"{path}.{key}")
            elif isinstance(value, list):
                for i, item in enumerate(value):
                    if isinstance(item, dict):
                        _check(item, f"{path}.{key}[{i}]")

    _check(workspace)
    return violations
