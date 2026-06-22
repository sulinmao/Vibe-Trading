# CLI Workspace Audit v110.0

> Observation only. No runtime changes.

## CLI-Exposable Module Audit

| Module | Safe for CLI? | Recommended Commands |
|--------|-------------|---------------------|
| personal_research_workspace_facade | ✅ | workspace list, summary |
| personal_research_workspace_explorer | ✅ | workspace explorer |
| personal_research_search | ✅ | search text/symbol/tag |
| personal_research_filters | ✅ | filter open/unresolved/stale/orphan |
| personal_research_reporting | ✅ | report workspace/session/gap/evidence/timeline |
| personal_research_export | ✅ | export json/markdown |
| personal_research_snapshot | ✅ | snapshot create |
| personal_research_archive | ✅ | archive create |
| personal_research_restore | ✅ | restore item |
| personal_research_history | ✅ | history list |
| personal_research_health | ✅ | health report |
| personal_research_integrity | ✅ | integrity report |
| personal_research_coverage | ✅ | coverage report |

## CLI Architecture

- All scripts in `scripts/` directory
- Each uses argparse for argument parsing
- Import from `src/` modules (add `sys.path` preamble)
- Print JSON to stdout (deterministic)
- No network, no OpenD, no AI

## Gaps
1. No CLI entry points exist
2. No `scripts/` content beyond dev

## Boundary
- [x] No runtime changes
