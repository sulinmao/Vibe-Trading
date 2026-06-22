"""Personal Research History — snapshot/archive listing and change summary.

Read-only, local, deterministic.
"""
from __future__ import annotations
import os, glob as _glob
from datetime import datetime, timezone
from typing import List

from personal_research_restore import list_restorable_workspaces, _read_json


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def list_snapshots(base_path: str) -> List[dict]:
    result = []
    for ws_id in list_restorable_workspaces(base_path):
        d = os.path.join(base_path, ws_id)
        for f in sorted(_glob.glob(os.path.join(d, "workspace_*.json"))):
            data = _read_json(f)
            if data:
                result.append({"workspace_id": ws_id, "snapshot_at": data.get("snapshot_at"),
                               "symbol": data.get("symbol"), "file": f})
    return sorted(result, key=lambda r: r.get("snapshot_at", ""), reverse=True)


def list_archives(base_path: str) -> dict:
    result = {}
    for ws_id in list_restorable_workspaces(base_path):
        ws_result = {}
        for sub in ["sessions", "reviews", "gaps", "theses", "evidence", "timeline"]:
            d = os.path.join(base_path, ws_id, sub)
            if os.path.isdir(d):
                ws_result[sub] = len(_glob.glob(os.path.join(d, "*.json")))
        result[ws_id] = ws_result
    return result


def list_restorable_items(base_path: str) -> List[dict]:
    items = []
    for ws_id in list_restorable_workspaces(base_path):
        d = os.path.join(base_path, ws_id)
        if os.path.isdir(d):
            for f in sorted(_glob.glob(os.path.join(d, "*.json"))):
                items.append({"workspace_id": ws_id, "file": f,
                             "type": "workspace_snapshot"})
        for sub, obj_type in [("sessions", "session"), ("reviews", "review"),
                              ("gaps", "gap"), ("theses", "thesis"),
                              ("evidence", "evidence"), ("timeline", "timeline")]:
            sd = os.path.join(base_path, ws_id, sub)
            if os.path.isdir(sd):
                for f in sorted(_glob.glob(os.path.join(sd, "*.json"))):
                    items.append({"workspace_id": ws_id, "file": f, "type": obj_type})
    return sorted(items, key=lambda i: i.get("file", ""))


def build_history_timeline(base_path: str) -> dict:
    snapshots = list_snapshots(base_path)
    archives = list_archives(base_path)
    return {
        "generated_at": _now_iso(),
        "workspace_count": len(list_restorable_workspaces(base_path)),
        "snapshot_count": len(snapshots),
        "snapshots": snapshots[:20],
        "archives": archives,
    }


def build_change_summary(base_path: str, ws_id: str) -> dict:
    files = sorted(_glob.glob(os.path.join(base_path, ws_id, "workspace_*.json")))
    if len(files) < 2:
        return {"workspace_id": ws_id, "snapshot_count": len(files),
                "can_compare": False}
    first = _read_json(files[0])
    last = _read_json(files[-1])
    if not first or not last:
        return {"workspace_id": ws_id, "error": "Could not read snapshots"}
    return {
        "workspace_id": ws_id,
        "snapshot_count": len(files),
        "can_compare": True,
        "first_snapshot": first.get("snapshot_at"),
        "last_snapshot": last.get("snapshot_at"),
        "symbol": first.get("symbol", "unchanged"),
    }
