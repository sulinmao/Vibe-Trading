"""Upgrade Validation — validate post-upgrade workspace integrity."""
from __future__ import annotations
from typing import List

from personal_research_integrity import build_integrity_report
from personal_research_migration import migrate_all_workspace
from personal_research_compatibility import build_compatibility_report


def validate_upgrade(workspaces: List[dict]) -> dict:
    migrated = [migrate_all_workspace(ws) for ws in workspaces]
    integrity = build_integrity_report(migrated)
    compatibility = build_compatibility_report(migrated)
    return {
        "report_type": "UpgradeValidation",
        "workspace_count": len(workspaces),
        "migration_success": all(ws.get("schema_version") for ws in migrated),
        "integrity_findings": integrity["total_findings"],
        "compatibility_findings": compatibility["findings_count"],
        "upgrade_safe": integrity["total_findings"] == 0,
    }


def validate_post_upgrade_integrity(workspace: dict) -> List[dict]:
    from personal_research_integrity import validate_workspace_integrity
    migrated = migrate_all_workspace(workspace)
    return validate_workspace_integrity(migrated)


def validate_post_upgrade_links(workspace: dict) -> List[dict]:
    from personal_research_integrity import validate_link_integrity
    migrated = migrate_all_workspace(workspace)
    return validate_link_integrity(migrated)


def build_upgrade_report(workspaces: List[dict]) -> dict:
    report = validate_upgrade(workspaces)
    details = []
    for ws in workspaces:
        post_int = validate_post_upgrade_integrity(ws)
        post_link = validate_post_upgrade_links(ws)
        details.append({"workspace_id": ws.get("workspace_id"),
                        "post_upgrade_integrity_issues": len(post_int),
                        "post_upgrade_link_issues": len(post_link)})
    report["details"] = details
    return report
