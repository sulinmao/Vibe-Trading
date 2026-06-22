"""Run all test suites and return aggregated results."""
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent

TEST_MODULES = [
    # v94.6–v95.0 Dead Architecture
    "tests.test_never_implemented_architecture_audit",
    "tests.test_contract_usage_audit",
    "tests.test_governance_density_audit",
    "tests.test_dead_architecture_registry",
    "tests.test_dead_architecture_release_gate",
    "tests.test_architecture_freeze_baseline",
    "tests.test_legacy_family_freeze_gate",
    "tests.test_governance_recovery_gate",
    # v96.0 Workspace UX
    "tests.test_workspace_ux_gap_audit",
    # v96.1 Facade
    "tests.test_personal_research_workspace_facade",
    # v96.2 Recovery
    "tests.test_personal_research_recovery",
    "tests.test_research_workspace_save_load_integration",
    "tests.test_json_store_unification_contract",
    # v96.3 Daily Loop
    "tests.test_personal_research_daily_loop",
    "tests.test_research_workspace_brief",
    # v97.0 Journal UX
    "tests.test_research_journal_ux_audit",
    # v97.1 Journal Entry
    "tests.test_personal_research_journal_entry_builder",
    # v97.2 Journal Persistence
    "tests.test_personal_research_journal_persistence",
    # v98.0 Evidence UX
    "tests.test_evidence_navigation_ux_audit",
    # v98.1 Evidence Navigation
    "tests.test_evidence_navigation",
    "tests.test_evidence_binder_relationship_summary",
    "tests.test_evidence_inbox_normalization",
    # v99.0 Timeline UX
    "tests.test_timeline_usability_audit",
    # v99.1 Timeline Review
    "tests.test_research_timeline_review",
    "tests.test_research_timeline_navigation",
    "tests.test_timeline_system_completion_audit",
    # v100.0 Dashboard Plan
    "tests.test_personal_research_dashboard_ux_plan",
    # v100.1 Integration Audit
    "tests.test_workspace_integration_audit",
    # v100.2 Workflow
    "tests.test_personal_research_workflow",
    # v100.3 Consistency Gate
    "tests.test_workspace_consistency_gate",
    # v100.4 Daily OS
    "tests.test_daily_research_operating_system",
    # v100.5 Dashboard Projection
    "tests.test_dashboard_data_projection_audit",
    # v100.6 Dashboard Renderer
    "tests.test_personal_research_dashboard_renderer",
    # v100.7 Dashboard Navigation
    "tests.test_personal_research_dashboard_navigation",
    # v100.8 Dashboard Recovery
    "tests.test_personal_research_dashboard_recovery",
    # v100.9 Dashboard Journal
    "tests.test_personal_research_dashboard_journal",
    # v101.0 Dashboard Evidence
    "tests.test_personal_research_dashboard_evidence",
    # v101.1 Dashboard Timeline
    "tests.test_personal_research_dashboard_timeline",
    # v101.2 Integration Audit
    "tests.test_dashboard_integration_audit",
    # v101.3 Consistency Gate
    "tests.test_dashboard_consistency_gate",
    # v101.4 Release Snapshot
    "tests.test_dashboard_release_snapshot",
    # v101.5 Release Gate
    "tests.test_dashboard_release_gate",
    # v102.0 GUI Audit
    "tests.test_dashboard_gui_audit",
    # v102.1 Dashboard View
    "tests.test_dashboard_view",
    # v102.2 Navigation Integration
    "tests.test_dashboard_navigation_integration",
    # v102.3 Detail Views
    "tests.test_dashboard_detail_views",
    # v102.4 Refresh Layer
    "tests.test_dashboard_refresh",
    # v102.5 GUI Release Gate
    "tests.test_dashboard_gui_release_gate",
    # v103.0 Explorer Audit
    "tests.test_workspace_explorer_audit",
    # v103.1 Explorer Runtime
    "tests.test_personal_research_workspace_explorer",
    # v103.2 Detail Explorer
    "tests.test_personal_research_detail_explorer",
    # v103.3 Link Explorer
    "tests.test_personal_research_link_explorer",
    # v103.4 Explorer View
    "tests.test_workspace_explorer_view",
    # v103.5 Release Gate
    "tests.test_workspace_explorer_release_gate",
    # v104.0 Search Audit
    "tests.test_search_filter_audit",
    # v104.1 Search Runtime
    "tests.test_personal_research_search",
    # v104.2 Filter Runtime
    "tests.test_personal_research_filters",
    # v104.3 Search View
    "tests.test_search_filter_view",
    # v104.4 Search Integration
    "tests.test_personal_research_search_integration",
    # v104.5 Release Gate
    "tests.test_search_filter_release_gate",
    # v105.0 Reporting Audit
    "tests.test_reporting_export_audit",
    # v105.1 Reporting
    "tests.test_personal_research_reporting",
    # v105.2 Export
    "tests.test_personal_research_export",
    # v105.3 Reporting View
    "tests.test_reporting_view",
    # v105.4 Reporting Integration
    "tests.test_personal_research_reporting_integration",
    # v105.5 Release Gate
    "tests.test_reporting_release_gate",
    # v106.0 Snapshot Audit
    "tests.test_workspace_snapshot_audit",
    # v106.1 Snapshot
    "tests.test_personal_research_snapshot",
    # v106.2 Archive
    "tests.test_personal_research_archive",
    # v106.3 Restore
    "tests.test_personal_research_restore",
    # v106.4 History
    "tests.test_personal_research_history",
    # v106.5 Release Gate
    "tests.test_workspace_snapshot_release_gate",
    # v107.0 Health Audit
    "tests.test_research_health_audit",
    # v107.1 Integrity
    "tests.test_personal_research_integrity",
    # v107.2 Health
    "tests.test_personal_research_health",
    # v107.3 Coverage
    "tests.test_personal_research_coverage",
    # v107.4 Health View
    "tests.test_research_health_view",
    # v107.5 Release Gate
    "tests.test_research_health_release_gate",
    # v108.0 Batch Audit
    "tests.test_batch_operations_audit",
    # v108.1 Batch Archive
    "tests.test_personal_research_batch_archive",
    # v108.2 Batch Restore
    "tests.test_personal_research_batch_restore",
    # v108.3 Batch Export
    "tests.test_personal_research_batch_export",
    # v108.4 Maintenance
    "tests.test_personal_research_maintenance",
    # v108.5 Release Gate
    "tests.test_batch_operations_release_gate",
    # v109.0 Migration Audit
    "tests.test_workspace_migration_audit",
    # v109.1 Schema Version
    "tests.test_personal_research_schema_version",
    # v109.2 Migration
    "tests.test_personal_research_migration",
    # v109.3 Compatibility
    "tests.test_personal_research_compatibility",
    # v109.4 Upgrade Validation
    "tests.test_personal_research_upgrade_validation",
    # v109.5 Release Gate
    "tests.test_workspace_migration_release_gate",
    # v110.0 CLI Audit
    "tests.test_cli_workspace_audit",
    # v110.1 Workspace CLI
    "tests.test_workspace_cli",
    # v110.2 Search CLI
    "tests.test_search_cli",
    # v110.3 Reporting CLI
    "tests.test_reporting_cli",
    # v110.4 Snapshot CLI
    "tests.test_snapshot_cli",
    # v110.5 Release Gate
    "tests.test_cli_release_gate",
]

def main():
    cmd = [sys.executable, "-m", "unittest"] + TEST_MODULES + ["-v"]
    result = subprocess.run(cmd, cwd=str(PROJECT_ROOT))
    return result.returncode

if __name__ == "__main__":
    sys.exit(main())
