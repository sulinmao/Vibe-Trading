"""Migration — deterministic migration between schema versions.

Currently v1.0.0 → v1.0.0 (identity migration). No data loss.
"""
from __future__ import annotations
import copy
from typing import Optional

from personal_research_schema_version import CURRENT_SCHEMA_VERSION


def _add_version(obj: dict) -> dict:
    if "schema_version" not in obj:
        obj["schema_version"] = CURRENT_SCHEMA_VERSION
    return obj


def migrate_workspace(workspace: dict, target_version: Optional[str] = None) -> dict:
    target = target_version or CURRENT_SCHEMA_VERSION
    ws = copy.deepcopy(workspace)
    ws = _add_version(ws)
    ws["migrated_to"] = target
    return ws


def migrate_session(session: dict, target_version: Optional[str] = None) -> dict:
    s = copy.deepcopy(session)
    s = _add_version(s)
    return s


def migrate_review(review: dict, target_version: Optional[str] = None) -> dict:
    r = copy.deepcopy(review)
    r = _add_version(r)
    return r


def migrate_gap(gap: dict, target_version: Optional[str] = None) -> dict:
    g = copy.deepcopy(gap)
    g = _add_version(g)
    return g


def migrate_thesis(thesis: dict, target_version: Optional[str] = None) -> dict:
    t = copy.deepcopy(thesis)
    t = _add_version(t)
    return t


def migrate_evidence(evidence: dict, target_version: Optional[str] = None) -> dict:
    e = copy.deepcopy(evidence)
    e = _add_version(e)
    return e


def migrate_timeline(event: dict, target_version: Optional[str] = None) -> dict:
    evt = copy.deepcopy(event)
    evt = _add_version(evt)
    return evt


def migrate_all_workspace(workspace: dict) -> dict:
    ws = copy.deepcopy(workspace)
    ws = _add_version(ws)
    for key in ["sessions", "reviews", "gaps", "theses", "evidence_items", "timeline_events"]:
        ws[key] = [_add_version(copy.deepcopy(obj)) for obj in ws.get(key, [])]
    return ws
