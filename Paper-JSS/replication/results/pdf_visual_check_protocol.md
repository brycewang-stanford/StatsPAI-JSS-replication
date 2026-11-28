# PDF Visual Check Protocol

Status: PASS

Protocol for the final full-document human visual spot-check before JSS upload; not a completed acceptance record.
This generated file does not certify that a human visual review has already been completed.

## Boundary

- Main PDF: `manuscript/main.pdf`
- PDF render audit: `replication/results/pdf_render_audit.json`
- Expected archive: `build/statspai-jss-submission.zip`
- Expected archive manifest: `build/statspai-jss-submission-manifest.md`
- Packaged PDF member: `Paper-JSS/manuscript/main.pdf`
- PDF pages: `53`
- Sampled pages from machine render audit: `1, 2, 27, 53`
- Manual visual check status: `PENDING_MANUAL_REVIEW`
- Full-document machine scan pages: `53`
- Full-document machine scan failures: `0`
- Full-document machine scan is not human review: `True`
- Claimed manual acceptance: `False`
- Recorded by this protocol: `False`
- Manual action required before upload: `True`
- Machine render is not human review: `True`
- JSS upload blocking: `False`

## Checklist

| Item | Action | Record |
|---|---|---|
| `open_packaged_pdf` | Open the packaged manuscript/main.pdf from the final JSS submission archive, not a stale working-tree copy. | viewer, archive filename, and archive timestamp |
| `page_count_matches_audits` | Confirm that the viewer reports 53 pages and that the count matches pdf_render_audit and jss_full_audit. | observed page count |
| `archive_manifest_crosscheck` | Before accepting the visual review, confirm that the PDF was opened from `Paper-JSS/manuscript/main.pdf` after extracting `build/statspai-jss-submission.zip`, then compare the archive size and file count with `build/statspai-jss-submission-manifest.md` or the final verifier output. | archive size, file count, PDF member path, and manifest/verifier source |
| `use_page_inventory` | Use the generated page inventory below to jump to front matter, section starts, tables, figures, references, and boundary-text pages before the full page-by-page scan. | pages checked from inventory plus any mismatch |
| `all_pages_nonblank` | Inspect pages 1 through 53 for blank pages, missing content, or unexpected dark/empty pages. | first failing page if any |
| `front_matter_and_metadata` | Check title, authors, affiliations, abstract, keywords, date, JSS class styling, and page headers. | front-matter issues if any |
| `text_and_equation_layout` | Scan every page for clipped text, overlapping lines, broken equations, unreadable code font, or orphaned headings. | page and object for each issue |
| `tables_figures_captions` | Check that all tables, figures, captions, and legends are readable and not split or clipped in a way that blocks review. | table or figure label for each issue |
| `links_references_citations` | Spot-check references, citations, URLs, and internal links for visible rendering and unresolved-marker drift. | marker, citation, or URL issue if any |
| `boundary_text_visible` | Confirm that validation-tier, source-snapshot, data-provenance, agent-claim, and final manual PDF visual-check boundary wording is visible. | missing boundary wording if any |
| `compare_machine_samples` | Compare the first, second, middle, and last pages against the Poppler sample pages named in pdf_render_audit. | sample-page mismatch if any |
| `record_human_acceptance` | After all checks pass, record reviewer name, date, viewer, archive name, and any accepted residual visual issue in the upload worklog. Do not change this generated protocol to claim acceptance unless the human review is actually done. | human reviewer/date in upload worklog |

## Page Inventory

| Page | Text chars | Section markers | Float markers | Boundary markers |
|---:|---:|---|---|---|
| 1 | 2539 | front_matter | -- | validation_tier |
| 2 | 3043 | introduction | Listing 1 | -- |
| 3 | 3860 | -- | Figure 3, Table 1 | -- |
| 4 | 3837 | -- | Table 1, Table 16, Table 2, Table 8 | -- |
| 5 | 3187 | software_architecture | Table 2 | -- |
| 6 | 3009 | -- | Listing 2 | -- |
| 7 | 3240 | -- | -- | -- |
| 8 | 2815 | agent_registry_api | Listing 3 | -- |
| 9 | 3444 | agent_interface_checks | -- | -- |
| 10 | 2558 | worked_examples | Listing 1, Listing 4, Table 3, Table 4 | agent_claim_boundary |
| 11 | 2153 | -- | Table 4 | -- |
| 12 | 2568 | -- | Listing 1, Listing 4, Table 10 | -- |
| 13 | 3176 | -- | Listing 1, Listing 5, Listing 6, Table 5 | -- |
| 14 | 2597 | -- | Figure 1, Listing 7, Listing 8, Table 10, Table 5 | -- |
| 15 | 1323 | -- | Figure 1, Listing 7, Listing 8, Table 5 | -- |
| 16 | 2900 | -- | Listing 8, Listing 9, Table 10, Table 6 | -- |
| 17 | 3666 | -- | Listing 10, Listing 9 | -- |
| 18 | 3165 | -- | Figure 2, Listing 10, Listing 11, Listing 8 | -- |
| 19 | 1192 | -- | Figure 2 | -- |
| 20 | 2920 | -- | Listing 11, Listing 12 | -- |
| 21 | 2759 | -- | Listing 12, Listing 13, Table 7 | -- |
| 22 | 3493 | validation_evidence | Figure 3, Table 7, Table 8 | -- |
| 23 | 2962 | -- | Figure 3, Table 1, Table 8 | -- |
| 24 | 2951 | -- | Table 10, Table 8, Table 9 | -- |
| 25 | 3147 | -- | Table 10, Table 9 | -- |
| 26 | 3463 | -- | Table 10, Table 16 | -- |
| 27 | 3200 | -- | Listing 14, Table 11, Table 16, Table 5 | -- |
| 28 | 3494 | -- | Table 11, Table 12, Table 19 | -- |
| 29 | 3281 | -- | Table 12, Table 14, Table 5 | -- |
| 30 | 4104 | -- | Table 13 | -- |
| 31 | 3417 | -- | Table 13, Table 14, Table 15, Table 20 | -- |
| 32 | 2785 | -- | Table 14 | -- |
| 33 | 3133 | -- | Figure 3, Table 15, Table 16, Table 20 | -- |
| 34 | 3948 | -- | Table 12, Table 16 | -- |
| 35 | 3215 | performance | -- | -- |
| 36 | 3781 | -- | Figure 4, Table 17 | -- |
| 37 | 3111 | computational_details | Table 17 | -- |
| 38 | 2297 | -- | Figure 4, Table 17 | -- |
| 39 | 3616 | discussion | Table 18 | -- |
| 40 | 3545 | -- | Table 18 | agent_claim_boundary |
| 41 | 2025 | references | -- | -- |
| 42 | 2699 | -- | -- | -- |
| 43 | 2713 | -- | -- | -- |
| 44 | 2677 | -- | -- | -- |
| 45 | 2662 | -- | -- | -- |
| 46 | 2978 | -- | -- | -- |
| 47 | 2691 | -- | -- | -- |
| 48 | 2645 | -- | -- | -- |
| 49 | 3130 | -- | Table 19 | -- |
| 50 | 4261 | -- | Table 19 | -- |
| 51 | 3588 | -- | Table 19, Table 20 | -- |
| 52 | 5011 | -- | Table 20 | -- |
| 53 | 2054 | -- | Table 20 | -- |

## Metrics

- `page_count`: `53`
- `sampled_pages`: `[1, 2, 27, 53]`
- `checklist_item_count`: `12`
- `pdf_render_status`: `PASS`
- `pdf_render_failure_count`: `0`
- `full_document_machine_scan_pages`: `53`
- `full_document_machine_scan_failures`: `0`
- `full_document_machine_scan_not_human_review`: `True`
- `page_inventory_count`: `53`
- `page_inventory_text_pages`: `53`
- `page_inventory_min_text_chars`: `1192`
- `page_inventory_section_markers`: `['agent_interface_checks', 'agent_registry_api', 'computational_details', 'discussion', 'front_matter', 'introduction', 'performance', 'references', 'software_architecture', 'validation_evidence', 'worked_examples']`
- `page_inventory_float_marker_count`: `95`
- `manual_visual_check_required`: `True`
- `manual_visual_check_status`: `PENDING_MANUAL_REVIEW`
- `claimed_manual_acceptance`: `False`
- `recorded_by_this_protocol`: `False`
- `manual_action_required_before_upload`: `True`
- `machine_render_not_human_review`: `True`
- `jss_upload_blocking`: `False`
- `archive_name`: `build/statspai-jss-submission.zip`
- `archive_manifest`: `build/statspai-jss-submission-manifest.md`
- `packaged_pdf_member`: `Paper-JSS/manuscript/main.pdf`
- `scope`: `Protocol for the final full-document human visual spot-check before JSS upload; not a completed acceptance record.`

Failures: none

Machine-readable detail: `replication/results/pdf_visual_check_protocol.json`
