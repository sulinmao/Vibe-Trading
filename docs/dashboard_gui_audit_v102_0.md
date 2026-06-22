# Dashboard GUI Audit v102.0

> Generated: 2026-06-21 | Observation only | No runtime changes

## Objective
Audit the existing GUI structure to determine where a dashboard view can be integrated.

## GUI Framework Inventory

| Aspect | Finding |
|--------|---------|
| GUI Framework | None (project uses FastAPI/React web + CLI, no Tkinter) |
| app/ directory | ❌ Does not exist — will be created |
| Tkinter windows | ❌ Not present anywhere in the codebase |
| Main menu structure | ❌ No main.py exists |
| Current rendering pattern | React components in frontend/, no Python GUI |

## Dashboard Integration Strategy

Since no Tkinter application exists, the `app/` modules will serve as **GUI-agnostic view adapters**:

- Call existing `src/personal_research_dashboard_renderer.py` and other dashboard runtime modules
- Return data structures that any GUI (Tkinter, web, terminal) could render
- No tkinter import in any module
- No GUI framework dependency

## Best Dashboard Insertion Point

| Criterion | Recommendation |
|-----------|---------------|
| New `app/` package | ✅ Created for dashboard views |
| `app/main.py` | Main dashboard entry point + navigation |
| `app/dashboard_view.py` | Main dashboard view adapter |
| `app/dashboard_detail_views.py` | Detail view adapters |
| `app/dashboard_refresh.py` | Refresh layer |

## Existing Assets That Will Be Used

| Asset | Path | Purpose |
|-------|------|---------|
| Dashboard Renderer | src/personal_research_dashboard_renderer.py | Generates DashboardProjection |
| Dashboard Navigation | src/personal_research_dashboard_navigation.py | Navigate all research objects |
| Dashboard Recovery | src/personal_research_dashboard_recovery.py | Recovery alerts view |
| Dashboard Journal | src/personal_research_dashboard_journal.py | Journal display |
| Dashboard Evidence | src/personal_research_dashboard_evidence.py | Evidence display |
| Dashboard Timeline | src/personal_research_dashboard_timeline.py | Timeline display |
| Daily OS | src/daily_research_operating_system.py | Daily state computation |
| Workflow | src/personal_research_workflow.py | Workflow runtime |

## Integration Path

```
app/main.py ──→ app/dashboard_view.py ──→ src/dashboard_renderer
    │               │
    │               └──→ src/dashboard_navigation
    │               └──→ src/dashboard_recovery
    │               └──→ src/dashboard_journal
    │               └──→ src/dashboard_evidence
    │               └──→ src/dashboard_timeline
    │
    app/dashboard_detail_views.py ──→ same sources
    app/dashboard_refresh.py ──→ re-calls renderer
```

## Boundary Compliance
- [x] No new architecture
- [x] No new platform
- [x] No new runtime families
- [x] No OpenD dependency
- [x] No Research OS dependency
- [x] No prediction, recommendation, scoring, ranking

## Next
v102.1 — create main dashboard view.
