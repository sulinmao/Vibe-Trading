"""Dashboard Recovery View — display incomplete links and issues.

Observation only. Never recommends actions.
"""
from __future__ import annotations

from typing import List

from personal_research_recovery import (
    detect_incomplete_workspace_links,
    recover_recent_workspaces,
    build_recovery_options,
)


def display_incomplete_links(store_path: str) -> List[dict]:
    """Display all incomplete links across recent workspaces."""
    all_findings = []
    try:
        recent = recover_recent_workspaces(store_path, limit=20)
        for ws in recent:
            findings = detect_incomplete_workspace_links(ws)
            for f in findings:
                f["workspace_id"] = ws.get("workspace_id")
                f["symbol"] = ws.get("symbol")
            all_findings.extend(findings)
    except Exception:
        pass
    return all_findings


def display_missing_evidence(store_path: str) -> List[dict]:
    """Display evidence that is missing or unlinked."""
    return [f for f in display_incomplete_links(store_path)
            if f.get("type", "").startswith("unlinked_evidence")]


def display_stale_sessions(store_path: str) -> List[dict]:
    """Display workspaces with stale sessions."""
    result = []
    try:
        recent = recover_recent_workspaces(store_path, limit=20)
        from datetime import datetime, timedelta, timezone
        threshold = datetime.now(timezone.utc) - timedelta(days=30)
        for ws in recent:
            for s in ws.get("sessions", []):
                created = s.get("created_at", "")
                if created:
                    try:
                        dt = datetime.fromisoformat(created.replace("Z", "+00:00"))
                        if dt < threshold and s.get("status") != "closed":
                            result.append({
                                "session_id": s.get("session_id"),
                                "workspace_id": ws.get("workspace_id"),
                                "symbol": ws.get("symbol"),
                                "status": s.get("status"),
                                "created_at": created,
                            })
                    except (ValueError, TypeError):
                        pass
    except Exception:
        pass
    return result


def display_unresolved_gaps(store_path: str) -> List[dict]:
    """Display unresolved gaps across workspaces."""
    result = []
    try:
        recent = recover_recent_workspaces(store_path, limit=20)
        for ws in recent:
            for g in ws.get("gaps", []):
                if g.get("status") != "resolved":
                    result.append({
                        "gap_id": g.get("gap_id"),
                        "workspace_id": ws.get("workspace_id"),
                        "symbol": ws.get("symbol"),
                        "description": g.get("description"),
                        "status": g.get("status", "open"),
                    })
    except Exception:
        pass
    return result


def build_recovery_view(store_path: str) -> dict:
    """Build the complete recovery view for dashboard display."""
    return {
        "incomplete_links": display_incomplete_links(store_path),
        "missing_evidence": display_missing_evidence(store_path),
        "stale_sessions": display_stale_sessions(store_path),
        "unresolved_gaps": display_unresolved_gaps(store_path),
        "recovery_options": build_recovery_options(store_path),
    }
