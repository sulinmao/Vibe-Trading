# Project Status

**Current version**: v95.0  
**Phase**: Dead Architecture Discovery — CLOSED  
**Last updated**: 2026-06-21

## Active Capabilities

- Backtesting (7 engines: ChinaA, GlobalEquity, Crypto, ChinaFutures, GlobalFutures, Forex, Options)
- Factor analysis (452 pre-built alphas: qlib158, alpha101, gtja191, academic)
- 77 finance skills (18 with runtime, 55 documentation-only)
- 29 multi-agent swarm teams
- Shadow Account loop (extract → backtest → report)
- 7 data sources (tushare, yfinance, okx, akshare, mootdx, ccxt, futu)
- MCP server, CLI, Web UI (FastAPI + React)

## Architecture Health

| Metric | Value |
|--------|-------|
| Runtime modules | 517 |
| Test files | 107 |
| Skills (total) | 77 |
| Skills (active) | 18 |
| Skills (doc-only) | 55 |
| Skills (unreferenced) | 4 |
| Swarm presets | 29 |
| Dead architecture items | 50 catalogued |

## Known Gaps

See `docs/dead_architecture_registry_v94_9.md` for full registry.

## Hard Boundaries

- No trading, recommendation, prediction, ranking, scoring
- No target price, portfolio PnL, strategy, auto signal
- Enterprise/Factory/Institutional gates disabled
