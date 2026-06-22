"""Evidence Navigation — read-only evidence navigation helpers.

No ranking, no scoring, no buy/sell interpretation, no prediction.
"""
from __future__ import annotations

from typing import Any, Dict, List


def list_evidence_by_symbol(evidence_items: List[dict], symbol: str) -> List[dict]:
    return [dict(e) for e in evidence_items if e.get("symbol") == symbol]


def list_evidence_by_session(evidence_items: List[dict], session_id: str) -> List[dict]:
    return [dict(e) for e in evidence_items if e.get("session_id") == session_id]


def list_evidence_by_thesis(evidence_items: List[dict], thesis_id: str) -> List[dict]:
    return [dict(e) for e in evidence_items if e.get("thesis_id") == thesis_id]


def list_evidence_by_gap(evidence_items: List[dict], gap_id: str) -> List[dict]:
    return [dict(e) for e in evidence_items if e.get("gap_id") == gap_id]


def list_unlinked_evidence(evidence_items: List[dict]) -> List[dict]:
    return [dict(e) for e in evidence_items
            if not e.get("thesis_id") and not e.get("gap_id")]


def summarize_evidence_coverage(evidence_items: List[dict]) -> dict:
    items = [dict(e) for e in evidence_items]
    by_type: Dict[str, int] = {}
    by_symbol: Dict[str, int] = {}
    linked = 0
    unlinked = 0
    for e in items:
        t = e.get("type", "unknown")
        by_type[t] = by_type.get(t, 0) + 1
        s = e.get("symbol", "unknown")
        by_symbol[s] = by_symbol.get(s, 0) + 1
        if e.get("thesis_id") or e.get("gap_id"):
            linked += 1
        else:
            unlinked += 1
    return {
        "total": len(items),
        "linked": linked,
        "unlinked": unlinked,
        "by_type": by_type,
        "by_symbol": by_symbol,
    }


def build_evidence_navigation_index(evidence_items: List[dict]) -> dict:
    items = [dict(e) for e in evidence_items]
    by_symbol: Dict[str, List[str]] = {}
    by_thesis: Dict[str, List[str]] = {}
    by_gap: Dict[str, List[str]] = {}
    by_session: Dict[str, List[str]] = {}
    unlinked: List[str] = []

    for e in items:
        eid = e.get("evidence_id", "")
        sym = e.get("symbol", "unknown")
        by_symbol.setdefault(sym, []).append(eid)
        tid = e.get("thesis_id")
        gid = e.get("gap_id")
        sid = e.get("session_id")
        if tid:
            by_thesis.setdefault(tid, []).append(eid)
        if gid:
            by_gap.setdefault(gid, []).append(eid)
        if sid:
            by_session.setdefault(sid, []).append(eid)
        if not tid and not gid:
            unlinked.append(eid)

    return {
        "total_items": len(items),
        "by_symbol": by_symbol,
        "by_thesis": by_thesis,
        "by_gap": by_gap,
        "by_session": by_session,
        "unlinked_ids": unlinked,
    }
