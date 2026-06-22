"""Workspace CLI — list, summary, health, explorer.

Usage:
  python scripts/workspace_cli.py list [--store PATH]
  python scripts/workspace_cli.py summary [--store PATH]
  python scripts/workspace_cli.py health [--store PATH]
  python scripts/workspace_cli.py explorer [--store PATH]
"""
import sys, json, os, argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from personal_research_workspace_facade import start_research_workspace
from personal_research_workspace_explorer import build_workspace_explorer
from personal_research_health import build_health_summary


def _load_workspaces(store_path):
    if not store_path or not os.path.exists(store_path):
        return []
    with open(store_path, encoding="utf-8") as f:
        data = json.load(f)
    return data if isinstance(data, list) else data.get("workspaces", [])


def cmd_list(args):
    workspaces = _load_workspaces(args.store)
    result = [{"workspace_id": ws.get("workspace_id"), "symbol": ws.get("symbol"),
               "purpose": ws.get("purpose"), "updated_at": ws.get("updated_at")}
              for ws in workspaces]
    print(json.dumps({"command": "workspace list", "count": len(result), "workspaces": result}, indent=2))


def cmd_summary(args):
    workspaces = _load_workspaces(args.store)
    explorer = build_workspace_explorer(workspaces)
    summary = {k: len(v) if isinstance(v, list) else v.get("total_items", 0)
               for k, v in explorer.items()}
    print(json.dumps({"command": "workspace summary", "summary": summary}, indent=2))


def cmd_health(args):
    workspaces = _load_workspaces(args.store)
    report = build_health_summary(workspaces)
    print(json.dumps({"command": "workspace health", **report}, indent=2))


def cmd_explorer(args):
    workspaces = _load_workspaces(args.store)
    explorer = build_workspace_explorer(workspaces)
    print(json.dumps({"command": "workspace explorer", **explorer}, indent=2, default=str))


def main():
    parser = argparse.ArgumentParser(prog="workspace")
    parser.add_argument("--store", default=None)
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("list")
    sub.add_parser("summary")
    sub.add_parser("health")
    sub.add_parser("explorer")
    args = parser.parse_args()
    {"list": cmd_list, "summary": cmd_summary, "health": cmd_health,
     "explorer": cmd_explorer}.get(args.command, lambda a: parser.print_help())(args)


if __name__ == "__main__":
    main()
