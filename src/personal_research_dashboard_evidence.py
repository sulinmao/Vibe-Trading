"""Dashboard Evidence View — display evidence coverage and linkage.

Observation only.
"""
from __future__ import annotations

from typing import List

from evidence_navigation import (
    summarize_evidence_coverage,
    list_unlinked_evidence,
    build_evidence_navigation_index,
)


def display_evidence_coverage(evidence_items: List[dict]) -> dict:
    """Display evidence coverage summary."""
    return summarize_evidence_coverage(evidence_items)


def display_evidence_linkage(evidence_items: List[dict]) -> dict:
    """Display which evidence is linked vs unlinked."""
    linked = [e for e in evidence_items if e.get("thesis_id") or e.get("gap_id")]
    unlinked = list_unlinked_evidence(evidence_items)
    return {
        "total": len(evidence_items),
        "linked_count": len(linked),
        "unlinked_count": len(unlinked),
        "unlinked_items": [{"evidence_id": e.get("evidence_id"),
                            "source": e.get("source"),
                            "symbol": e.get("symbol")}
                           for e in unlinked],
    }


def display_unlinked_evidence(evidence_items: List[dict]) -> List[dict]:
    """Display unlinked evidence items."""
    return [{"evidence_id": e.get("evidence_id"),
             "source": e.get("source"),
             "symbol": e.get("symbol"),
             "type": e.get("type")}
            for e in list_unlinked_evidence(evidence_items)]


def build_evidence_view(evidence_items: List[dict]) -> dict:
    """Build the complete evidence view for dashboard display."""
    return {
        "coverage": display_evidence_coverage(evidence_items),
        "linkage": display_evidence_linkage(evidence_items),
        "unlinked": display_unlinked_evidence(evidence_items),
        "navigation_index": build_evidence_navigation_index(evidence_items),
    }
