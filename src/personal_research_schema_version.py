"""Schema Version — version management for workspace objects.

All objects share the same schema family.
"""
from __future__ import annotations

CURRENT_SCHEMA_VERSION = "1.0.0"
SUPPORTED_VERSIONS = ["1.0.0"]

OBJECT_SCHEMAS = {
    "session": {"required": ["session_id"], "optional": ["status", "created_at"]},
    "review": {"required": ["review_id"], "optional": ["title", "status", "created_at"]},
    "gap": {"required": ["gap_id", "description"], "optional": ["status", "created_at"]},
    "thesis": {"required": ["thesis_id", "statement"], "optional": ["status", "created_at"]},
    "evidence": {"required": ["evidence_id"], "optional": ["source", "type", "thesis_id", "gap_id", "session_id", "symbol", "created_at"]},
    "timeline": {"required": ["event_id", "description"], "optional": ["session_id", "thesis_id", "gap_id", "symbol", "created_at"]},
    "journal": {"required": ["entry_id", "workspace_id"], "optional": ["symbol", "as_of_date", "created_at"]},
    "workspace": {"required": ["workspace_id", "symbol"], "optional": ["purpose", "created_at", "updated_at"]},
}


def get_schema_version() -> str:
    return CURRENT_SCHEMA_VERSION


def validate_schema_version(version: str) -> bool:
    return version in SUPPORTED_VERSIONS


def build_version_summary() -> dict:
    return {
        "current_version": CURRENT_SCHEMA_VERSION,
        "supported_versions": SUPPORTED_VERSIONS,
        "object_count": len(OBJECT_SCHEMAS),
        "objects": list(OBJECT_SCHEMAS.keys()),
    }


def compare_versions(v1: str, v2: str) -> str:
    """Return 'older', 'newer', or 'same'."""
    if v1 == v2:
        return "same"
    p1 = [int(x) for x in v1.split(".")]
    p2 = [int(x) for x in v2.split(".")]
    for a, b in zip(p1, p2):
        if a < b: return "older"
        if a > b: return "newer"
    if len(p1) < len(p2): return "older"
    if len(p1) > len(p2): return "newer"
    return "same"


def get_object_schema(object_type: str) -> dict:
    return OBJECT_SCHEMAS.get(object_type, {})
