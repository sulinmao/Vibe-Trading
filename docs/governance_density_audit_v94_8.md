# Governance Density Audit v94.8

> Generated: 2026-06-21 | Observation only | NO recommendations

## Raw Counts

| Metric | Count |
|--------|-------|
| Total docs (SKILL.md) | 77 |
| Total contracts (SWARM YAML presets) | 29 |
| Total tests (Python test files) | 107 |
| Total runtime modules (Python .py in src/) | 517 |
| Governance entries (SKILL.md frontmatter) | 77 |
| Registry entries (skill names) | 77 |

## Ratios

| Ratio | Value | Classification |
|-------|-------|---------------|
| contracts/runtime | 29/517 = 0.056 | LOW |
| tests/runtime | 107/517 = 0.207 | MEDIUM |
| governance/runtime | 77/517 = 0.149 | MEDIUM |
| docs/runtime | 77/517 = 0.149 | MEDIUM |

## Density Classification Scale

- LOW: < 0.10
- MEDIUM: 0.10 - 0.30
- HIGH: 0.30 - 0.60
- EXTREME: > 0.60

## Observations

- **contracts/runtime (LOW)**: 29 swarm presets serve 517 runtime modules. Each preset carries substantial weight; the low ratio reflects preset reuse, not under-specification.
- **tests/runtime (MEDIUM)**: ~1 test per 5 runtime modules. Acceptable for a research toolkit where many modules are thin factor definitions.
- **governance/runtime (MEDIUM)**: Each skill has one governance entry (SKILL.md frontmatter). 55 of 77 are DOCUMENT_ONLY per v94.7.
- **docs/runtime (MEDIUM)**: SKILL.md files are the primary documentation mechanism. Reference docs exist under many skills but are not counted as separate governance artifacts.

## Boundary Compliance

- [x] NO recommendations
- [x] Observation only
- [x] No deletions
