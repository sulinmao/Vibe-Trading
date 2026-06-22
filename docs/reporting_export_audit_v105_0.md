# Reporting & Export Audit v105.0

> Observation only. No runtime changes.

## Exportable Object Audit

| Object | JSON-serializable? | Has summary? | Exportable fields | Gaps |
|--------|-------------------|-------------|-------------------|------|
| Session | ✅ | ❌ | id, status, created_at | No standalone summary |
| Review | ✅ | ❌ | id, title, status, created_at | No standalone summary |
| Gap | ✅ | ❌ | id, description, status | No standalone summary |
| Thesis | ✅ | ❌ | id, statement, status | No standalone summary |
| Evidence | ✅ | ✅ (summarize_evidence_coverage) | id, source, type, links | — |
| Timeline | ✅ | ✅ (summarize_timeline_activity) | id, description, created_at | — |
| Journal | ✅ | ✅ (summarize_journal_history) | id, symbol, summaries | — |

## Export Format Audit

| Format | Available? | Module |
|--------|-----------|--------|
| JSON dict | ✅ in-memory | All modules |
| JSON file | ✅ journal persistence | personal_research_journal |
| Markdown | ❌ | Not yet |
| HTML | ❌ | Not yet (future) |
| PDF | ❌ | Forbidden (no external deps) |

## Gaps
1. No Markdown export for any object
2. No unified workspace snapshot export
3. No reporting pipeline (Explorer→Report→Export)
4. Session/Review/Gap/Thesis lack standalone summaries

## Boundary
- [x] No runtime changes
