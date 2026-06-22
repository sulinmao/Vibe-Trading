"""Compatibility — backward/forward compatibility validation."""
from __future__ import annotations
from typing import List
from personal_research_schema_version import OBJECT_SCHEMAS, validate_schema_version


def validate_backward_compatibility(obj: dict, object_type: str,
                                    target_version: str = "1.0.0") -> List[str]:
    issues = []
    schema = OBJECT_SCHEMAS.get(object_type, {})
    for req in schema.get("required", []):
        if req not in obj:
            issues.append(f"Missing required field '{req}' for backward compat")
    return issues


def validate_forward_compatibility(obj: dict, object_type: str) -> List[str]:
    issues = []
    schema = OBJECT_SCHEMAS.get(object_type, {})
    known = set(schema.get("required", []) + schema.get("optional", []))
    for key in obj:
        if key not in known and not key.startswith("_"):
            issues.append(f"Unknown field '{key}' — may be ignored by newer tooling")
    return issues


def identify_incompatible_fields(obj: dict, object_type: str,
                                 target_version: str = "1.0.0") -> List[dict]:
    incompatible = []
    schema = OBJECT_SCHEMAS.get(object_type, {})
    known = set(schema.get("required", []) + schema.get("optional", []))
    for key, value in obj.items():
        if key.startswith("_"):
            continue
        if key not in known:
            incompatible.append({"field": key, "value_type": type(value).__name__,
                                 "reason": "unknown_field"})
    return incompatible


def build_compatibility_report(workspaces: list) -> dict:
    findings = []
    for ws in workspaces:
        for coll, obj_type in [("sessions", "session"), ("reviews", "review"),
                               ("gaps", "gap"), ("theses", "thesis"),
                               ("evidence_items", "evidence"),
                               ("timeline_events", "timeline")]:
            for obj in ws.get(coll, []):
                bw = validate_backward_compatibility(obj, obj_type)
                fw = validate_forward_compatibility(obj, obj_type)
                if bw or fw:
                    findings.append({"workspace_id": ws.get("workspace_id"),
                                     "object_type": obj_type,
                                     "object_id": obj.get(obj_type.rstrip("s") + "_id",
                                               obj.get("event_id", obj.get("entry_id", "?"))),
                                     "backward_issues": bw, "forward_issues": fw})
    return {"report_type": "CompatibilityReport", "findings_count": len(findings), "findings": findings}
