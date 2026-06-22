"""Personal Research Restore — restore archived snapshots into workspace dicts.

Deterministic, local-only.
"""
from __future__ import annotations
import json, os, glob as _glob
from pathlib import Path
from typing import List, Optional


def _read_json(path: str) -> Optional[dict]:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception:
        return None


def _list_archive_files(base_path: str, ws_id: str, sub: str = "") -> List[str]:
    d = os.path.join(base_path, ws_id, sub) if sub else os.path.join(base_path, ws_id)
    pattern = os.path.join(d, "*.json")
    return sorted(_glob.glob(pattern))


def restore_workspace(base_path: str, ws_id: str) -> Optional[dict]:
    files = _list_archive_files(base_path, ws_id)
    if not files: return None
    latest = files[-1]
    return _read_json(latest)


def restore_session(base_path: str, ws_id: str, session_id: str) -> Optional[dict]:
    files = _list_archive_files(base_path, ws_id, "sessions")
    for f in reversed(files):
        if session_id in os.path.basename(f):
            return _read_json(f)
    return None


def restore_review(base_path: str, ws_id: str, review_id: str) -> Optional[dict]:
    files = _list_archive_files(base_path, ws_id, "reviews")
    for f in reversed(files):
        if review_id in os.path.basename(f):
            return _read_json(f)
    return None


def restore_gap(base_path: str, ws_id: str, gap_id: str) -> Optional[dict]:
    files = _list_archive_files(base_path, ws_id, "gaps")
    for f in reversed(files):
        if gap_id in os.path.basename(f):
            return _read_json(f)
    return None


def restore_thesis(base_path: str, ws_id: str, thesis_id: str) -> Optional[dict]:
    files = _list_archive_files(base_path, ws_id, "theses")
    for f in reversed(files):
        if thesis_id in os.path.basename(f):
            return _read_json(f)
    return None


def restore_evidence(base_path: str, ws_id: str, evidence_id: str) -> Optional[dict]:
    files = _list_archive_files(base_path, ws_id, "evidence")
    for f in reversed(files):
        if evidence_id in os.path.basename(f):
            return _read_json(f)
    return None


def restore_timeline(base_path: str, ws_id: str, event_id: str) -> Optional[dict]:
    files = _list_archive_files(base_path, ws_id, "timeline")
    for f in reversed(files):
        if event_id in os.path.basename(f):
            return _read_json(f)
    return None


def list_restorable_workspaces(base_path: str) -> List[str]:
    if not os.path.isdir(base_path): return []
    return [d for d in os.listdir(base_path)
            if os.path.isdir(os.path.join(base_path, d))]
