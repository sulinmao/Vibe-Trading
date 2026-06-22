"""Reporting & Export CLI."""
import sys, json, argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from personal_research_reporting import (
    report_workspace_summary, report_gap_summary,
    report_evidence_summary, report_timeline_summary,
)
from personal_research_export import export_research_summary


def _load(store_path):
    if not store_path or not Path(store_path).exists(): return []
    data = json.loads(Path(store_path).read_text(encoding="utf-8"))
    return data if isinstance(data, list) else data.get("workspaces", [])


def _print(data): print(json.dumps(data, indent=2, default=str))


def cmd_workspace(args): _print({"report": report_workspace_summary(_load(args.store))})
def cmd_sessions(args): _print({"report": report_workspace_summary(_load(args.store))})
def cmd_gaps(args): _print({"report": report_gap_summary(_load(args.store))})
def cmd_evidence(args): _print({"report": report_evidence_summary(_load(args.store))})
def cmd_timeline(args): _print({"report": report_timeline_summary(_load(args.store))})
def cmd_export_json(args):
    ws = _load(args.store)
    out = args.output
    export_research_summary(ws, output_path=out, fmt="json") if out else _print(export_research_summary(ws))
    if out: _print({"status": "exported", "path": out, "format": "json"})
def cmd_export_md(args):
    ws = _load(args.store)
    out = args.output
    export_research_summary(ws, output_path=out, fmt="markdown") if out else _print(export_research_summary(ws, fmt="markdown"))
    if out: _print({"status": "exported", "path": out, "format": "markdown"})


def main():
    p = argparse.ArgumentParser(prog="report")
    p.add_argument("--store", default=None)
    sub = p.add_subparsers(dest="command")
    sub.add_parser("workspace")
    sub.add_parser("sessions")
    sub.add_parser("gaps")
    sub.add_parser("evidence")
    sub.add_parser("timeline")
    e = sub.add_parser("export"); e.add_argument("--format", choices=["json","markdown"], default="json"); e.add_argument("--output")
    args = p.parse_args()
    commands = {"workspace": cmd_workspace, "sessions": cmd_sessions,
                "gaps": cmd_gaps, "evidence": cmd_evidence, "timeline": cmd_timeline}
    if args.command in commands:
        commands[args.command](args)
    elif args.command == "export":
        if getattr(args, 'format', 'json') == 'markdown': cmd_export_md(args)
        else: cmd_export_json(args)
    else:
        p.print_help()


if __name__ == "__main__":
    main()
