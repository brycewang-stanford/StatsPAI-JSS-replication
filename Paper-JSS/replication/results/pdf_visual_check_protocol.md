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
- PDF pages: `52`
- Sampled pages from machine render audit: `1, 2, 26, 52`
- Manual visual check status: `PENDING_MANUAL_REVIEW`
- Full-document machine scan pages: `52`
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
| `page_count_matches_audits` | Confirm that the viewer reports 52 pages and that the count matches pdf_render_audit and jss_full_audit. | observed page count |
| `archive_manifest_crosscheck` | Before accepting the visual review, confirm that the PDF was opened from `Paper-JSS/manuscript/main.pdf` after extracting `build/statspai-jss-submission.zip`, then compare the archive size and file count with `build/statspai-jss-submission-manifest.md` or the final verifier output. | archive size, file count, PDF member path, and manifest/verifier source |
| `use_page_inventory` | Use the generated page inventory below to jump to front matter, section starts, tables, figures, references, and boundary-text pages before the full page-by-page scan. | pages checked from inventory plus any mismatch |
| `all_pages_nonblank` | Inspect pages 1 through 52 for blank pages, missing content, or unexpected dark/empty pages. | first failing page if any |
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
| 1 | 1913 | front_matter | -- | validation_tier |
| 2 | 3097 | introduction | Listing 1 | -- |
| 3 | 3795 | -- | Figure 3, Table 1, Table 16, Table 2 | -- |
| 4 | 3410 | -- | Table 1, Table 2, Table 8 | -- |
| 5 | 3305 | software_architecture | Listing 2 | -- |
| 6 | 2842 | references | Listing 2 | -- |
| 7 | 2695 | agent_registry_api | Listing 3 | -- |
| 8 | 2918 | agent_interface_checks | Listing 3 | -- |
| 9 | 2754 | worked_examples | Table 3, Table 4 | -- |
| 10 | 2234 | -- | Listing 1, Listing 4, Table 4 | -- |
| 11 | 2522 | -- | Listing 1, Listing 4, Table 10 | -- |
| 12 | 2775 | -- | Listing 1, Listing 5, Listing 6 | -- |
| 13 | 2494 | -- | Figure 1, Listing 7, Listing 8, Table 5 | -- |
| 14 | 1791 | -- | Figure 1, Listing 7, Listing 8, Table 10, Table 5 | -- |
| 15 | 2649 | -- | Listing 8, Listing 9, Table 10, Table 6 | -- |
| 16 | 3329 | -- | Listing 10, Listing 9, Table 6 | -- |
| 17 | 3188 | -- | Figure 2, Listing 10 | -- |
| 18 | 1712 | -- | Figure 2, Listing 11 | -- |
| 19 | 2988 | -- | Listing 11, Listing 12 | -- |
| 20 | 2707 | -- | Listing 12, Listing 13, Table 7 | -- |
| 21 | 3681 | validation_evidence | Table 7 | -- |
| 22 | 2981 | -- | Figure 3, Table 1, Table 8 | -- |
| 23 | 2775 | -- | Table 10, Table 8 | -- |
| 24 | 2963 | -- | Table 10, Table 9 | -- |
| 25 | 3329 | -- | Table 10, Table 16 | -- |
| 26 | 3200 | -- | Listing 14, Table 11, Table 16, Table 5 | -- |
| 27 | 3191 | -- | Table 11, Table 12, Table 19, Table 5 | -- |
| 28 | 3190 | -- | Table 12, Table 14 | -- |
| 29 | 3541 | -- | Table 13, Table 15, Table 20 | -- |
| 30 | 3406 | -- | Table 13, Table 14 | -- |
| 31 | 2447 | -- | Table 14 | -- |
| 32 | 3077 | -- | Table 15, Table 16, Table 20 | -- |
| 33 | 4282 | -- | Table 12, Table 16 | -- |
| 34 | 3091 | performance | Figure 4, Table 17 | -- |
| 35 | 3018 | computational_details | Table 17 | -- |
| 36 | 2448 | -- | Figure 4, Table 17 | -- |
| 37 | 2912 | -- | Table 18 | -- |
| 38 | 3356 | discussion | Table 18 | -- |
| 39 | 2346 | references | -- | -- |
| 40 | 2702 | -- | -- | -- |
| 41 | 2705 | -- | -- | -- |
| 42 | 2768 | -- | -- | -- |
| 43 | 2693 | -- | -- | -- |
| 44 | 2904 | -- | -- | -- |
| 45 | 2863 | -- | -- | -- |
| 46 | 2586 | -- | -- | -- |
| 47 | 3112 | -- | Table 19 | -- |
| 48 | 4257 | -- | Table 19 | -- |
| 49 | 3776 | -- | Table 19, Table 20 | -- |
| 50 | 5011 | -- | Table 20 | -- |
| 51 | 5006 | -- | Table 20 | -- |
| 52 | 795 | -- | -- | -- |

## Metrics

- `page_count`: `52`
- `sampled_pages`: `[1, 2, 26, 52]`
- `checklist_item_count`: `12`
- `pdf_render_status`: `PASS`
- `pdf_render_failure_count`: `0`
- `full_document_machine_scan_pages`: `52`
- `full_document_machine_scan_failures`: `0`
- `full_document_machine_scan_not_human_review`: `True`
- `page_inventory_count`: `52`
- `page_inventory_text_pages`: `52`
- `page_inventory_min_text_chars`: `795`
- `page_inventory_section_markers`: `['agent_interface_checks', 'agent_registry_api', 'computational_details', 'discussion', 'front_matter', 'introduction', 'performance', 'references', 'software_architecture', 'validation_evidence', 'worked_examples']`
- `page_inventory_float_marker_count`: `92`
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
