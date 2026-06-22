# Contract Usage Audit v94.7

> Generated: 2026-06-21 | Scope: contracts, src, tests | No removals

## Summary

Audit of all 77 skill contracts (SKILL.md) and their runtime/test reference counts.

## Methodology

- **Contract ID**: Skill directory name (e.g., `elliott-wave`)
- **Registry Entry**: `agent/src/skills/{id}/SKILL.md` frontmatter `name` field
- **Governance Entry**: `agent/src/skills/{id}/SKILL.md` frontmatter `category` field
- **Runtime Reference Count**: grep for skill name in `agent/src/**/*.py` (excluding SKILL.md)
- **Test Reference Count**: grep for skill name in `agent/tests/**/*.py`

## CONTRACT_USAGE_TABLE (strategy skills with code)

| Contract ID | Registry | Governance | Runtime Refs | Test Refs | Status |
|-------------|----------|------------|-------------|-----------|--------|
| candlestick | candlestick | strategy | 1 (example_signal_engine.py) | 0 | ACTIVE |
| chanlun | chanlun | strategy | 1 | 0 | ACTIVE |
| cross-market-strategy | cross-market-strategy | strategy | 1 | 0 | ACTIVE |
| elliott-wave | elliott-wave | strategy | 1 | 0 | ACTIVE |
| fundamental-filter | fundamental-filter | flow | 1 | 1 | ACTIVE |
| harmonic | harmonic | strategy | 1 | 0 | ACTIVE |
| ichimoku | ichimoku | strategy | 1 | 0 | ACTIVE |
| minute-analysis | minute-analysis | strategy | 1 | 0 | ACTIVE |
| multi-factor | multi-factor | strategy | 2 | 0 | ACTIVE |
| pair-trading | pair-trading | strategy | 1 | 0 | ACTIVE |
| seasonal | seasonal | strategy | 1 | 0 | ACTIVE |
| smc | smc | strategy | 1 | 0 | ACTIVE |
| technical-basic | technical-basic | strategy | 1 | 0 | ACTIVE |
| volatility | volatility | strategy | 1 | 0 | ACTIVE |
| ashare-pre-st-filter | ashare-pre-st-filter | risk-analysis | 1 | 1 | ACTIVE |
| okx-market | okx-market | data-source | 2 | 0 | ACTIVE |
| tushare | tushare | data-source | 2 | 1 | ACTIVE |
| vnpy-export | vnpy-export | tool | 1 | 1 | ACTIVE |

## UNREFERENCED_CONTRACT_TABLE (SKILL.md-only, no Python runtime)

| Contract ID | Registry | Governance | Runtime Refs | Test Refs | Status |
|-------------|----------|------------|-------------|-----------|--------|
| adr-hshare | adr-hshare | flow | 0 | 0 | DOCUMENT_ONLY |
| akshare | akshare | data-source | 0 | 0 | DOCUMENT_ONLY |
| alpha-zoo | alpha-zoo | research | 0 | 0 | DOCUMENT_ONLY |
| asset-allocation | asset-allocation | asset-class | 0 | 0 | DOCUMENT_ONLY |
| backtest-diagnose | backtest-diagnose | tool | 0 | 0 | DOCUMENT_ONLY |
| behavioral-finance | behavioral-finance | analysis | 0 | 0 | DOCUMENT_ONLY |
| ccxt | ccxt | data-source | 0 | 0 | DOCUMENT_ONLY |
| commodity-analysis | commodity-analysis | analysis | 0 | 0 | DOCUMENT_ONLY |
| convertible-bond | convertible-bond | asset-class | 0 | 0 | DOCUMENT_ONLY |
| corporate-events | corporate-events | flow | 0 | 0 | DOCUMENT_ONLY |
| correlation-analysis | correlation-analysis | analysis | 0 | 0 | DOCUMENT_ONLY |
| credit-analysis | credit-analysis | analysis | 0 | 0 | DOCUMENT_ONLY |
| crypto-derivatives | crypto-derivatives | crypto | 0 | 0 | DOCUMENT_ONLY |
| data-routing | data-routing | data-source | 0 | 0 | DOCUMENT_ONLY |
| defi-yield | defi-yield | crypto | 0 | 0 | DOCUMENT_ONLY |
| dividend-analysis | dividend-analysis | analysis | 0 | 0 | DOCUMENT_ONLY |
| doc-reader | doc-reader | tool | 0 | 0 | DOCUMENT_ONLY |
| earnings-forecast | earnings-forecast | analysis | 0 | 0 | DOCUMENT_ONLY |
| earnings-revision | earnings-revision | analysis | 0 | 0 | DOCUMENT_ONLY |
| edgar-sec-filings | edgar-sec-filings | flow | 0 | 0 | DOCUMENT_ONLY |
| etf-analysis | etf-analysis | asset-class | 0 | 0 | DOCUMENT_ONLY |
| event-driven | event-driven | strategy | 0 | 0 | UNREFERENCED |
| execution-model | execution-model | strategy | 0 | 0 | UNREFERENCED |
| factor-research | factor-research | analysis | 0 | 0 | DOCUMENT_ONLY |
| financial-statement | financial-statement | flow | 0 | 0 | DOCUMENT_ONLY |
| fund-analysis | fund-analysis | asset-class | 0 | 0 | DOCUMENT_ONLY |
| geopolitical-risk | geopolitical-risk | tool | 0 | 0 | DOCUMENT_ONLY |
| global-macro | global-macro | analysis | 0 | 0 | DOCUMENT_ONLY |
| hedging-strategy | hedging-strategy | asset-class | 0 | 0 | DOCUMENT_ONLY |
| hk-connect-flow | hk-connect-flow | flow | 0 | 0 | DOCUMENT_ONLY |
| liquidation-heatmap | liquidation-heatmap | crypto | 0 | 0 | DOCUMENT_ONLY |
| macro-analysis | macro-analysis | analysis | 0 | 0 | DOCUMENT_ONLY |
| market-microstructure | market-microstructure | analysis | 0 | 0 | DOCUMENT_ONLY |
| ml-strategy | ml-strategy | strategy | 0 | 0 | UNREFERENCED |
| mootdx | mootdx | data-source | 0 | 0 | DOCUMENT_ONLY |
| onchain-analysis | onchain-analysis | crypto | 0 | 0 | DOCUMENT_ONLY |
| options-advanced | options-advanced | asset-class | 0 | 0 | DOCUMENT_ONLY |
| options-payoff | options-payoff | asset-class | 0 | 0 | DOCUMENT_ONLY |
| options-strategy | options-strategy | asset-class | 0 | 0 | DOCUMENT_ONLY |
| performance-attribution | performance-attribution | analysis | 0 | 0 | DOCUMENT_ONLY |
| perp-funding-basis | perp-funding-basis | crypto | 0 | 0 | DOCUMENT_ONLY |
| pine-script | pine-script | tool | 0 | 0 | DOCUMENT_ONLY |
| quant-statistics | quant-statistics | analysis | 0 | 0 | DOCUMENT_ONLY |
| regulatory-knowledge | regulatory-knowledge | tool | 0 | 0 | DOCUMENT_ONLY |
| report-generate | report-generate | tool | 0 | 0 | DOCUMENT_ONLY |
| research-goal | research-goal | flow | 0 | 0 | DOCUMENT_ONLY |
| risk-analysis | risk-analysis | analysis | 0 | 0 | DOCUMENT_ONLY |
| sector-rotation | sector-rotation | asset-class | 0 | 0 | DOCUMENT_ONLY |
| sentiment-analysis | sentiment-analysis | analysis | 0 | 0 | DOCUMENT_ONLY |
| shadow-account | shadow-account | analysis | 0 | 0 | DOCUMENT_ONLY |
| social-media-intelligence | social-media-intelligence | tool | 0 | 0 | DOCUMENT_ONLY |
| stablecoin-flow | stablecoin-flow | crypto | 0 | 0 | DOCUMENT_ONLY |
| strategy-generate | strategy-generate | strategy | 0 | 0 | UNREFERENCED |
| token-unlock-treasury | token-unlock-treasury | crypto | 0 | 0 | DOCUMENT_ONLY |
| trade-journal | trade-journal | tool | 0 | 0 | DOCUMENT_ONLY |
| us-etf-flow | us-etf-flow | flow | 0 | 0 | DOCUMENT_ONLY |
| valuation-model | valuation-model | analysis | 0 | 0 | DOCUMENT_ONLY |
| web-reader | web-reader | tool | 0 | 0 | DOCUMENT_ONLY |
| yfinance | yfinance | data-source | 0 | 0 | DOCUMENT_ONLY |

## Summary Statistics

| Status | Count | % |
|--------|-------|---|
| ACTIVE (with runtime) | 18 | 23.4% |
| DOCUMENT_ONLY | 55 | 71.4% |
| UNREFERENCED (strategy, no runtime) | 4 | 5.2% |
| **Total** | **77** | 100% |

## Success Metric

- [x] All UNREFERENCED contracts identified: 4 (event-driven, execution-model, ml-strategy, strategy-generate)
- [x] No removals
