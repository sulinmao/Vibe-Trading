"""Snapshot, Archive, Restore, History, Health CLI."""
import sys, json, argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from personal_research_batch_archive import archive_workspace as batch_archive
from personal_research_history import build_history_timeline
from personal_research_health import build_health_summary


def _load(store_path):
    if not store_path or not Path(store_path).exists(): return []
    data = json.loads(Path(store_path).read_text(encoding="utf-8"))
    return data if isinstance(data, list) else data.get("workspaces", [])


def _print(data): print(json.dumps(data, indent=2, default=str))


def cmd_snapshot(args):
    ws = _load(args.store)
    _print({"command": "snapshot create", "workspace_count": len(ws),
            "symbols": [w.get("symbol") for w in ws]})


def cmd_archive(args):
    ws = _load(args.store)
    base = args.base or "archive"
    result = batch_archive(base, ws)
    _print({"command": "archive create", **result})


def cmd_restore(args):
    base = args.base or "archive"
    from personal_research_restore import list_restorable_workspaces
    ids = list_restorable_workspaces(base)
    _print({"command": "restore list", "workspace_ids": ids})


def cmd_history(args):
    base = args.base or "archive"
    timeline = build_history_timeline(base)
    _print({"command": "history list", **timeline})


def cmd_health(args):
    ws = _load(args.store)
    _print({"command": "health report", **build_health_summary(ws)})


def main():
    p = argparse.ArgumentParser(prog="snapshot")
    p.add_argument("--store", default=None)
    p.add_argument("--base", default="archive")
    sub = p.add_subparsers(dest="command")
    sub.add_parser("create")
    sub.add_parser("archive")
    sub.add_parser("restore")
    sub.add_parser("history")
    sub.add_parser("health")
    args = p.parse_args()
    commands = {"create": cmd_snapshot, "archive": cmd_archive,
                "restore": cmd_restore, "history": cmd_history, "health": cmd_health}
    fn = commands.get(args.command)
    if fn: fn(args)
    else: p.print_help()


if __name__ == "__main__":
    main()
