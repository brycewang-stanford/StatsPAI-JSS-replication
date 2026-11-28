# StatsPAI JSS Source Snapshot Manifest

Package metadata version: `1.46.7`
Source `__version__`: `1.46.7`
Committed schema-bundle version: `1.46.7`
Package-source git commit: `b19703981`
Package-source branch: `detached-or-unknown`
Paper git commit: `8ac55e5`
Paper branch: `jss-improve-2026-11`
Package-source tags at HEAD: `v1.46.7`
Clean working tree: `False`
Version-consistent inside source: `True`
Ready for final publication release: `False`
Unreleased CHANGELOG nonempty: `False`
Final-publication gate blocker paths: `3` (source=0, paper=3, generated=32)

Interpretation:
Source snapshot evidence; synchronize with a tagged release before final publication or keep these rows explicitly labelled as source-snapshot evidence.

JSS submission archive status:
Audited source-snapshot submission archive; the failing final-publication release gate is a tag/changelog synchronization gate, not a JSS upload reproducibility failure.

Display path redactions:
Active external-review filenames are omitted from the JSS source-snapshot gate, and retired external-review filenames are displayed under retired-external aliases.

Final publication checklist:
- FAIL `clean_combined_worktree` -- 3 hand-edited final-publication gate paths; 32 generated dirty paths
- PASS `package_tag_at_head` -- v1.46.7
- PASS `versions_consistent` -- pyproject, __version__, and schema bundle agree
- PASS `unreleased_changelog_finalized` -- 0 non-empty lines across 0 headings; 0 MIGRATION.md Unreleased sections
- PASS `source_paths_finalized` -- 0 source/test/docs paths still dirty
- FAIL `paper_paths_finalized` -- 3 Paper-JSS paths still dirty

Final-publication gate blocker breakdown:
- Hand-edited status counts: `{'M': 3}`
- Generated status counts: `{'M': 32}`
- Package code/script paths: `0`
- Package docs paths: `0`
- Validation test/data paths: `0`
- Paper manuscript paths: `0`
- Paper replication paths: `2`
- Paper other paths: `1`

Final-publication gate source paths:
- none

Final-publication gate Paper-JSS paths:
- `M Paper-JSS/README.md`
- `M Paper-JSS/replication/scripts/build_arxiv.py`
- `M Paper-JSS/replication/scripts/listings_execute_audit.py`

Generated dirty paths:
- `M Paper-JSS/replication/results/data_provenance_audit.json`
- `M Paper-JSS/replication/results/editor_screening_checklist.json`
- `M Paper-JSS/replication/results/editor_screening_checklist.md`
- `M Paper-JSS/replication/results/experiment_triage.json`
- `M Paper-JSS/replication/results/experiment_triage.md`
- `M Paper-JSS/replication/results/jss_formal_compliance_audit.json`
- `M Paper-JSS/replication/results/jss_formal_compliance_audit.md`
- `M Paper-JSS/replication/results/jss_full_audit.json`
- `M Paper-JSS/replication/results/jss_full_audit.md`
- `M Paper-JSS/replication/results/listings_execute_audit.json`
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
