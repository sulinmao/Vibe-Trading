# Dead Architecture Registry v94.9

> Generated: 2026-06-21 | Central registry | No deletions, no migrations

## ABANDONED

| Identifier | Category | Source Document | Reason |
|-----------|----------|----------------|--------|
| gtja191-alpha-108 | factor | agent/src/factors/zoo/gtja191/alpha_108.py | Placeholder formula (`* 0`), no real computation |

## SUPERSEDED

| Identifier | Category | Source Document | Reason |
|-----------|----------|----------------|--------|
| behavioral-finance-skill | analysis-skill | agent/src/skills/behavioral-finance/SKILL.md | SKILL.md interpreted by LLM agent; no Python runtime needed |
| commodity-analysis-skill | analysis-skill | agent/src/skills/commodity-analysis/SKILL.md | SKILL.md interpreted by LLM agent |
| credit-analysis-skill | analysis-skill | agent/src/skills/credit-analysis/SKILL.md | SKILL.md interpreted by LLM agent |
| earnings-forecast-skill | analysis-skill | agent/src/skills/earnings-forecast/SKILL.md | SKILL.md interpreted by LLM agent |
| earnings-revision-skill | analysis-skill | agent/src/skills/earnings-revision/SKILL.md | SKILL.md interpreted by LLM agent |
| global-macro-skill | analysis-skill | agent/src/skills/global-macro/SKILL.md | SKILL.md interpreted by LLM agent |
| market-microstructure-skill | analysis-skill | agent/src/skills/market-microstructure/SKILL.md | SKILL.md interpreted by LLM agent |
| quant-statistics-skill | analysis-skill | agent/src/skills/quant-statistics/SKILL.md | SKILL.md interpreted by LLM agent |
| valuation-model-skill | analysis-skill | agent/src/skills/valuation-model/SKILL.md | SKILL.md interpreted by LLM agent |
| sentiment-analysis-skill | analysis-skill | agent/src/skills/sentiment-analysis/SKILL.md | SKILL.md interpreted by LLM agent |

## UNREFERENCED

| Identifier | Category | Source Document | Reason |
|-----------|----------|----------------|--------|
| event-driven-skill | strategy-skill | agent/src/skills/event-driven/SKILL.md | SKILL.md exists, no signal engine |
| execution-model-skill | strategy-skill | agent/src/skills/execution-model/SKILL.md | SKILL.md exists, no signal engine |
| ml-strategy-skill | strategy-skill | agent/src/skills/ml-strategy/SKILL.md | SKILL.md exists, no signal engine |
| strategy-generate-skill | strategy-skill | agent/src/skills/strategy-generate/SKILL.md | SKILL.md exists, no signal engine |

## FROZEN

| Identifier | Category | Source Document | Reason |
|-----------|----------|----------------|--------|
| alpha-compare | cli-feature | agent/src/factors/cli_handlers.py | W4 roadmap; stub returns "not yet implemented" |
| alpha-universe-loaders | factor-engine | agent/src/tools/alpha_bench_tool.py | W4 roadmap; partial market coverage |
| trade-journal-strategy | tool | agent/src/tools/trade_journal_tool.py | Phase 4c placeholder |
| trade-journal-behavior | tool | agent/src/tools/trade_journal_tool.py | Phase 4b placeholder |
| shadow-account-price-features | shadow-account | agent/src/shadow_account/extractor.py | Price data dependency; features stubbed |
| robinhood-broker-catalog | connector | agent/src/live/enforcement.py | Live runtime dependency; TODO markers |
| live-mandate-hardcaps | runtime | agent/src/live/runtime/flatten.py | Live runtime maturity; TODO marker |
| live-broker-reconciliation | runtime | agent/src/live/runtime/reconcile.py | Broker catalog dependency; TODO marker |

## NEVER_IMPLEMENTED

| Identifier | Category | Source Document | Reason |
|-----------|----------|----------------|--------|
| See v94.6 complete table | - | docs/never_implemented_architecture_audit_v94_6.md | 27 items catalogued |

## Summary Counts

| Category | Count |
|----------|-------|
| ABANDONED | 1 |
| SUPERSEDED | 10 |
| UNREFERENCED | 4 |
| FROZEN | 8 |
| NEVER_IMPLEMENTED | 27 |
| **Total** | **50** |

## Boundary Compliance

- [x] NO deletions
- [x] NO migrations
- [x] Registry only
