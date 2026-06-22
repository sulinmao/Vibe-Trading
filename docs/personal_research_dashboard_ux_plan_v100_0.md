# Personal Research Dashboard UX Plan v100.0

> Generated: 2026-06-21 | Planning only | No GUI implementation

## Dashboard May Show

| Section | Data Source | Status |
|---------|------------|--------|
| Open sessions | personal_research_daily_loop.list_open_research_sessions | ✅ Ready |
| Unresolved gaps | personal_research_daily_loop.list_unresolved_research_gaps | ✅ Ready |
| Recent evidence | personal_research_daily_loop.list_recent_evidence_items | ✅ Ready |
| Recent timeline events | personal_research_daily_loop.list_recent_timeline_events | ✅ Ready |
| Journal entries | personal_research_journal.list_journal_entries | ✅ Ready |
| Stale research | personal_research_daily_loop.list_stale_research_items | ✅ Ready |
| Unlinked evidence | evidence_navigation.list_unlinked_evidence | ✅ Ready |
| Incomplete workspace links | personal_research_recovery.detect_incomplete_workspace_links | ✅ Ready |
| Daily loop summary | personal_research_daily_loop.summarize_daily_research_loop | ✅ Ready |

## Dashboard May NOT Show

- ❌ buy/sell/hold
- ❌ target price
- ❌ ranking
- ❌ score
- ❌ prediction
- ❌ expected return
- ❌ signal
- ❌ portfolio/PnL
- ❌ strategy action

## Implementation Notes

- Local-only dashboard projection
- JSON-serializable output for terminal or lightweight HTML
- No React/Web Portal dependency
- No OpenD auto connection
- All data from already-built modules (v96.1–v99.1)

## Boundary Compliance
- [x] No trading, recommendation, prediction, ranking, scoring
- [x] No target price, signal, strategy
- [x] No Research OS revival
- [x] No Enterprise / Factory / Portal / Hub

## Next
v100.1: implement dashboard renderer.
