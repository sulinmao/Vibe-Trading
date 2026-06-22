"""Batch Restore — restore all objects of a type across workspaces."""
from __future__ import annotations
import json, os, glob as _glob
from pathlib import Path
from typing import List

from personal_research_restore import list_restorable_workspaces
from personal_research_restore import restore_workspace as _restore_ws


def _load_json(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def _list_subdir(base_path: str, ws_id: str, sub: str) -> List[str]:
    d = os.path.join(base_path, ws_id, sub)
    if os.path.isdir(d):
        return sorted(_glob.glob(os.path.join(d, "*.json")))
    return []


def restore_sessions(base_path: str, ws_id: str) -> List[dict]:
    return [_load_json(f) for f in _list_subdir(base_path, ws_id, "sessions")]


def restore_reviews(base_path: str, ws_id: str) -> List[dict]:
    return [_load_json(f) for f in _list_subdir(base_path, ws_id, "reviews")]


def restore_gaps(base_path: str, ws_id: str) -> List[dict]:
    return [_load_json(f) for f in _list_subdir(base_path, ws_id, "gaps")]


def restore_theses(base_path: str, ws_id: str) -> List[dict]:
    return [_load_json(f) for f in _list_subdir(base_path, ws_id, "theses")]


def restore_evidence(base_path: str, ws_id: str) -> List[dict]:
    return [_load_json(f) for f in _list_subdir(base_path, ws_id, "evidence")]


def restore_timelines(base_path: str, ws_id: str) -> List[dict]:
    return [_load_json(f) for f in _list_subdir(base_path, ws_id, "timeline")]


def restore_workspace(base_path: str) -> dict:
    results = {}
    for ws_id in list_restorable_workspaces(base_path):
        ws = _restore_ws(base_path, ws_id)
        if ws:
            results[ws_id] = ws
    return {"restored_count": len(results), "workspaces": results}
