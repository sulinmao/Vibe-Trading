"""Personal Research Journal — entry builder and summarizer.

Descriptive only. May say: recorded, observed, updated, unresolved, linked
evidence, pending review.
May NOT say: recommendation, buy/sell/hold, score/rank, target price,
prediction, signal.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def build_journal_entry(workspace: dict,
                        as_of_date: Optional[str] = None) -> dict:
    """Build a journal entry from workspace objects."""
    as_of = as_of_date or _now_iso()
    entry = {
        "entry_id": workspace.get("workspace_id", "") + "-" +
                     datetime.now(timezone.utc).strftime("%Y%m%d"),
        "workspace_id": workspace.get("workspace_id"),
        "symbol": workspace.get("symbol"),
        "as_of_date": as_of,
        "created_at": _now_iso(),
        "reviews_summary": summarize_journal_reviews(workspace),
        "gaps_summary": summarize_journal_gaps(workspace),
        "theses_summary": summarize_journal_theses(workspace),
        "evidence_summary": summarize_journal_evidence(workspace),
        "timeline_summary": summarize_journal_timeline(workspace),
    }
    return entry


def summarize_journal_reviews(workspace: dict) -> dict:
    reviews = workspace.get("reviews", [])
    return {
        "total": len(reviews),
        "items": [{"review_id": r.get("review_id"), "title": r.get("title"),
                   "created_at": r.get("created_at")} for r in reviews],
    }


def summarize_journal_gaps(workspace: dict) -> dict:
    gaps = workspace.get("gaps", [])
    resolved = [g for g in gaps if g.get("status") == "resolved"]
    unresolved = [g for g in gaps if g.get("status") != "resolved"]
    return {
        "total": len(gaps),
        "resolved": len(resolved),
        "unresolved": len(unresolved),
        "unresolved_items": [{"gap_id": g.get("gap_id"),
                              "description": g.get("description"),
                              "status": g.get("status", "open")}
                             for g in unresolved],
    }


def summarize_journal_theses(workspace: dict) -> dict:
    theses = workspace.get("theses", [])
    return {
        "total": len(theses),
        "items": [{"thesis_id": t.get("thesis_id"),
                   "statement": t.get("statement"),
                   "status": t.get("status", "active"),
                   "created_at": t.get("created_at")} for t in theses],
    }


def summarize_journal_evidence(workspace: dict) -> dict:
    evidence = workspace.get("evidence_items", [])
    return {
        "total": len(evidence),
        "by_type": _count_by_key(evidence, "type"),
        "items": [{"evidence_id": e.get("evidence_id"),
                   "source": e.get("source"),
                   "type": e.get("type"),
                   "created_at": e.get("created_at")} for e in evidence],
    }


def summarize_journal_timeline(workspace: dict) -> dict:
    events = workspace.get("timeline_events", [])
    sorted_events = sorted(events, key=lambda e: e.get("created_at", ""))
    return {
        "total": len(events),
        "items": [{"event_id": e.get("event_id"),
                   "description": e.get("description"),
                   "created_at": e.get("created_at")} for e in sorted_events],
    }


def _count_by_key(items: List[dict], key: str) -> dict:
    counts: Dict[str, int] = {}
    for item in items:
        val = item.get(key, "unknown")
        counts[val] = counts.get(val, 0) + 1
    return counts


def validate_journal_entry(entry: dict) -> List[str]:
    """Check journal entry for forbidden language. Returns violations."""
    FORBIDDEN = frozenset({
        "recommendation", "buy", "sell", "hold", "score", "rank",
        "target_price", "prediction", "signal",
    })
    violations = []

    def _check(data, path="entry"):
        if isinstance(data, dict):
            for k, v in data.items():
                if k.lower() in FORBIDDEN:
                    violations.append(f"Forbidden key '{k}' at {path}")
                _check(v, f"{path}.{k}")
        elif isinstance(data, list):
            for i, item in enumerate(data):
                _check(item, f"{path}[{i}]")

    _check(entry)
    return violations


# ── Persistence (v97.2) ─────────────────────────────────────────────────

def save_journal_entry(store_path: str, entry: dict) -> bool:
    """Persist a journal entry to the canonical JSON store."""
    from pathlib import Path
    import json

    sp = Path(store_path)
    existing = []
    if sp.exists():
        try:
            existing = json.loads(sp.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            existing = []
    if not isinstance(existing, list):
        existing = []

    entry_id = entry.get("entry_id")
    existing = [e for e in existing if e.get("entry_id") != entry_id]
    existing.append(entry)
    sp.parent.mkdir(parents=True, exist_ok=True)
    sp.write_text(json.dumps(existing, indent=2, default=str), encoding="utf-8")
    return True


def load_journal_entry(store_path: str, journal_id: str) -> Optional[dict]:
    """Load a specific journal entry by ID."""
    from pathlib import Path
    import json

    sp = Path(store_path)
    if not sp.exists():
        return None
    try:
        entries = json.loads(sp.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None
    if not isinstance(entries, list):
        return None
    for e in entries:
        if e.get("entry_id") == journal_id:
            return e
    return None


def list_journal_entries(store_path: str, symbol: Optional[str] = None) -> List[dict]:
    """List journal entries, optionally filtered by symbol."""
    from pathlib import Path
    import json

    sp = Path(store_path)
    if not sp.exists():
        return []
    try:
        entries = json.loads(sp.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return []
    if not isinstance(entries, list):
        return []
    if symbol:
        entries = [e for e in entries if e.get("symbol") == symbol]
    return sorted(entries, key=lambda e: e.get("created_at", ""), reverse=True)


def summarize_journal_history(entries: List[dict]) -> dict:
    """Summarize a list of journal entries."""
    symbols = list({e.get("symbol") for e in entries if e.get("symbol")})
    return {
        "total_entries": len(entries),
        "symbols_covered": symbols,
        "date_range": {
            "earliest": min((e.get("created_at", "") for e in entries), default=""),
            "latest": max((e.get("created_at", "") for e in entries), default=""),
        },
    }


def find_journal_entries_for_session(entries: List[dict],
                                     session_id: str) -> List[dict]:
    """Filter journal entries linked to a specific session."""
    return [e for e in entries if e.get("session_id") == session_id]
