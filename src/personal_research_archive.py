"""Personal Research Archive — persist snapshots to local JSON archive.

Deterministic, local-only. No network.
"""
from __future__ import annotations
import json, os
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _safe_timestamp() -> str:
    """Return a filesystem-safe timestamp (no colons)."""
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S")


def _write_json(path: str, data: dict) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(data, indent=2, default=str), encoding="utf-8")


def _archive_dir(base: str, ws_id: str, sub: str = "") -> str:
    return os.path.join(base, ws_id, sub) if sub else os.path.join(base, ws_id)


def archive_workspace(base_path: str, workspace: dict) -> str:
    from personal_research_snapshot import create_workspace_snapshot
    snap = create_workspace_snapshot(workspace)
    path = os.path.join(_archive_dir(base_path, workspace.get("workspace_id", "?")),
                        f"workspace_{_safe_timestamp()}.json")
    _write_json(path, snap)
    return path


def archive_session(base_path: str, workspace: dict, session_id: str) -> Optional[str]:
    from personal_research_snapshot import create_session_snapshot
    snap = create_session_snapshot(workspace, session_id)
    if not snap: return None
    path = os.path.join(_archive_dir(base_path, workspace.get("workspace_id", "?"), "sessions"),
                        f"{session_id}_{_safe_timestamp()}.json")
    _write_json(path, snap)
    return path


def archive_review(base_path: str, workspace: dict, review_id: str) -> Optional[str]:
    from personal_research_snapshot import create_review_snapshot
    snap = create_review_snapshot(workspace, review_id)
    if not snap: return None
    path = os.path.join(_archive_dir(base_path, workspace.get("workspace_id", "?"), "reviews"),
                        f"{review_id}_{_safe_timestamp()}.json")
    _write_json(path, snap)
    return path


def archive_gap(base_path: str, workspace: dict, gap_id: str) -> Optional[str]:
    from personal_research_snapshot import create_gap_snapshot
    snap = create_gap_snapshot(workspace, gap_id)
    if not snap: return None
    path = os.path.join(_archive_dir(base_path, workspace.get("workspace_id", "?"), "gaps"),
                        f"{gap_id}_{_safe_timestamp()}.json")
    _write_json(path, snap)
    return path


def archive_thesis(base_path: str, workspace: dict, thesis_id: str) -> Optional[str]:
    from personal_research_snapshot import create_thesis_snapshot
    snap = create_thesis_snapshot(workspace, thesis_id)
    if not snap: return None
    path = os.path.join(_archive_dir(base_path, workspace.get("workspace_id", "?"), "theses"),
                        f"{thesis_id}_{_safe_timestamp()}.json")
    _write_json(path, snap)
    return path


def archive_evidence(base_path: str, workspace: dict, evidence_id: str) -> Optional[str]:
    from personal_research_snapshot import create_evidence_snapshot
    snap = create_evidence_snapshot(workspace, evidence_id)
    if not snap: return None
    path = os.path.join(_archive_dir(base_path, workspace.get("workspace_id", "?"), "evidence"),
                        f"{evidence_id}_{_safe_timestamp()}.json")
    _write_json(path, snap)
    return path


def archive_timeline(base_path: str, workspace: dict, event_id: str) -> Optional[str]:
    from personal_research_snapshot import create_timeline_snapshot
    snap = create_timeline_snapshot(workspace, event_id)
    if not snap: return None
    path = os.path.join(_archive_dir(base_path, workspace.get("workspace_id", "?"), "timeline"),
                        f"{event_id}_{_safe_timestamp()}.json")
    _write_json(path, snap)
    return path


def archive_all_workspace(base_path: str, workspace: dict) -> dict:
    paths = {}
    paths["workspace"] = archive_workspace(base_path, workspace)
    for obj_type, collection_key, id_key in [
        ("sessions", "sessions", "session_id"),
        ("reviews", "reviews", "review_id"),
        ("gaps", "gaps", "gap_id"),
        ("theses", "theses", "thesis_id"),
        ("evidence", "evidence_items", "evidence_id"),
        ("timeline", "timeline_events", "event_id"),
    ]:
        paths[obj_type] = []
        for obj in workspace.get(collection_key, []):
            oid = obj.get(id_key)
            if oid:
                fn = globals().get(f"archive_{obj_type.rstrip('s')}")
                if fn:
                    p = fn(base_path, workspace, oid)
                    if p: paths[obj_type].append(p)
    return {"archived_at": _now_iso(), "workspace_id": workspace.get("workspace_id"),
            "paths": paths}
