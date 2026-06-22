"""Search & Filter CLI."""
import sys, json, argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from personal_research_search import search_research_objects
from personal_research_filters import (
    filter_open_sessions, filter_unresolved_gaps,
    filter_stale_items, filter_by_object_type,
)


def _load_workspaces(store_path):
    if not store_path or not Path(store_path).exists():
        return []
    data = json.loads(Path(store_path).read_text(encoding="utf-8"))
    return data if isinstance(data, list) else data.get("workspaces", [])


def cmd_search_text(args):
    ws = _load_workspaces(args.store)
    results = search_research_objects(ws, args.query)
    print(json.dumps({"command": "search text", "query": args.query,
                      "count": len(results), "results": results[:20]}, indent=2, default=str))


def cmd_search_symbol(args):
    ws = _load_workspaces(args.store)
    results = search_research_objects(ws, args.symbol)
    print(json.dumps({"command": "search symbol", "symbol": args.symbol,
                      "count": len(results), "results": results[:20]}, indent=2, default=str))


def cmd_filter_open(args):
    ws = _load_workspaces(args.store)
    r = filter_open_sessions(ws)
    print(json.dumps({"command": "filter open", "count": len(r), "items": r}, indent=2, default=str))


def cmd_filter_unresolved(args):
    ws = _load_workspaces(args.store)
    r = filter_unresolved_gaps(ws)
    print(json.dumps({"command": "filter unresolved", "count": len(r), "items": r}, indent=2, default=str))


def cmd_filter_stale(args):
    ws = _load_workspaces(args.store)
    r = filter_stale_items(ws)
    print(json.dumps({"command": "filter stale", "count": len(r), "items": r}, indent=2, default=str))


def cmd_filter_orphan(args):
    ws = _load_workspaces(args.store)
    from personal_research_integrity import validate_link_integrity
    all_orphans = []
    for w in ws:
        for f in validate_link_integrity(w):
            if "orphan" in f.get("type", ""):
                f["workspace_id"] = w.get("workspace_id")
                all_orphans.append(f)
    print(json.dumps({"command": "filter orphan", "count": len(all_orphans),
                      "items": all_orphans}, indent=2, default=str))


def main():
    parser = argparse.ArgumentParser(prog="search")
    parser.add_argument("--store", default=None)
    sub = parser.add_subparsers(dest="command")
    p = sub.add_parser("text"); p.add_argument("query")
    p = sub.add_parser("symbol"); p.add_argument("symbol")
    sub.add_parser("open")
    sub.add_parser("unresolved")
    sub.add_parser("stale")
    sub.add_parser("orphan")
    args = parser.parse_args()
    mapping = {"text": cmd_search_text, "symbol": cmd_search_symbol,
               "open": cmd_filter_open, "unresolved": cmd_filter_unresolved,
               "stale": cmd_filter_stale, "orphan": cmd_filter_orphan}
    fn = mapping.get(args.command)
    if fn: fn(args)
    else: parser.print_help()


if __name__ == "__main__":
    main()
