# StatsPAI JSS Source Snapshot Manifest

Package metadata version: `1.61.0`
Source `__version__`: `1.61.0`
Committed schema-bundle version: `1.61.0`
Package-source git commit: `3845f06a4`
Package-source branch: `detached-or-unknown`
Paper git commit: `9b3eb5e`
Paper branch: `reanchor-1.61`
Package-source tags at HEAD: `none`
Clean working tree: `False`
Version-consistent inside source: `True`
Ready for final publication release: `False`
Unreleased CHANGELOG nonempty: `False`
Final-publication gate blocker paths: `5` (source=4, paper=1, generated=30)

Interpretation:
Source snapshot evidence; synchronize with a tagged release before final publication or keep these rows explicitly labelled as source-snapshot evidence.

JSS submission archive status:
Audited source-snapshot submission archive; the failing final-publication release gate is a tag/changelog synchronization gate, not a JSS upload reproducibility failure.

Display path redactions:
Active external-review filenames are omitted from the JSS source-snapshot gate, and retired external-review filenames are displayed under retired-external aliases.

Final publication checklist:
- FAIL `clean_combined_worktree` -- 5 hand-edited final-publication gate paths; 30 generated dirty paths
- FAIL `package_tag_at_head` -- no package-source tag at HEAD
- PASS `versions_consistent` -- pyproject, __version__, and schema bundle agree
- PASS `unreleased_changelog_finalized` -- 0 non-empty lines across 0 headings; 0 MIGRATION.md Unreleased sections
- FAIL `source_paths_finalized` -- 4 source/test/docs paths still dirty
- FAIL `paper_paths_finalized` -- 1 Paper-JSS paths still dirty

Final-publication gate blocker breakdown:
- Hand-edited status counts: `{'M': 5}`
- Generated status counts: `{'M': 30}`
- Package code/script paths: `0`
- Package docs paths: `1`
- Validation test/data paths: `3`
- Paper manuscript paths: `0`
- Paper replication paths: `0`
- Paper other paths: `1`

Final-publication gate source paths:
- `M docs/guides/stability.md`
- `M tests/coverage_monte_carlo/mechanisms/results_rd_drawwise.json`
- `M tests/jss_review_freeze.json`
- `M tests/test_jss_release_manifest.py`

Final-publication gate Paper-JSS paths:
- `M Paper-JSS/cover-letter.md`

Generated dirty paths:
- `M Paper-JSS/replication/results/data_provenance_audit.json`
- `M Paper-JSS/replication/results/data_provenance_audit.md`
- `M Paper-JSS/replication/results/editor_screening_checklist.json`
- `M Paper-JSS/replication/results/editor_screening_checklist.md`
- `M Paper-JSS/replication/results/jss_formal_compliance_audit.json`
- `M Paper-JSS/replication/results/jss_formal_compliance_audit.md`
- `M Paper-JSS/replication/results/jss_full_audit.json`
- `M Paper-JSS/replication/results/jss_full_audit.md`
- `M Paper-JSS/replication/results/release_boundary_audit.json`
- `M Paper-JSS/replication/results/release_boundary_audit.md`
- `M Paper-JSS/replication/results/reproduce_tier1_output.txt`
- `M Paper-JSS/replication/results/reviewer_evidence_map.json`
- `M Paper-JSS/replication/results/reviewer_evidence_map.md`
- `M Paper-JSS/replication/results/source_snapshot_manifest.json`
- `M Paper-JSS/replication/results/source_snapshot_manifest.md`
- `M Paper-JSS/replication/results/submission_risk_ledger.json`
- `M Paper-JSS/replication/results/submission_risk_ledger.md`
- `M tests/perf/figures/track_c_loglog.pdf`
- `M tests/perf/figures/track_c_loglog.png`
- `M tests/perf/results/01_hdfe_R.json`
- `M tests/perf/results/01_hdfe_py.json`
- `M tests/perf/results/02_csdid_R.json`
- `M tests/perf/results/02_csdid_py.json`
- `M tests/perf/results/03_scm_R.json`
- `M tests/perf/results/03_scm_py.json`
- `M tests/perf/results/04_dml_doubleml_py.json`
- `M tests/perf/results/04_dml_py.json`
- `M tests/perf/results/_timed_path.json`
- `M tests/perf/results/perf_table.md`
- `M tests/perf/results/perf_table.tex`

Final publication gate:
`python Paper-JSS/replication/scripts/source_snapshot_manifest.py --strict-release`

Machine-readable detail: `source_snapshot_manifest.json`
