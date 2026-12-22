# Validation Evidence Audit

Status: PASS
Registry symbols: 2278
Certified/validated symbols: 1387 (certified=1216, validated=171)
Missing validation notes: 0
Evidence path references: 3675 refs / 1223 unique paths
Evidence path scope: certified/validated symbols only; the submission packager may include additional API-stable registry evidence files.
Missing evidence paths: 0
Certified without certified-grade evidence: 0
Validated without validated-grade evidence: 0
Supplemental-only certified/validated symbols: 0
Symbols with supplemental notes: 494
Symbols with limitations: 31

## Qualifying Evidence Note Kinds

- external_parity: 141 symbols (192 note instances)
- index_cross_language: 1216 symbols (1216 note instances)
- index_known_truth: 171 symbols (171 note instances)
- known_truth: 8 symbols (9 note instances)
- r_parity: 86 symbols (86 note instances)
- reference_parity: 766 symbols (1137 note instances)
- stata_parity: 82 symbols (82 note instances)

## Supplemental Evidence Note Kinds

These notes are reported for transparency but do not, by themselves, satisfy a certified or validated status label.
- api_unit_contract: 461 symbols (707 note instances)
- coverage_mc: 32 symbols (33 note instances)
- documented_parity_gap: 1 symbols (1 note instances)
- other: 224 symbols (285 note instances)
- variant_certification: 3 symbols (3 note instances)

## Symbols With Scoped Limitations

These rows keep certified/validated evidence scoped rather than presenting blanket parity or validation claims.

| Symbol | Status | Status-grade evidence kinds | Limitation scope |
| --- | --- | --- | --- |
| `bf_correlation` | certified | index_cross_language | one-sided values: the convention can differ from R's, whose one-sided values do not average to its own two-sided value (ours do) |
| `callaway_santanna` | certified | index_cross_language, r_parity, stata_parity | clustervars accepts a cluster that varies within unit only with panel=False (repeated cross-sections, as Stata csdid without ivar()); on a panel the influence functions are per unit |
| `causal_forest` | certified | index_cross_language, r_parity | The AIPW ATE/ATT are validated against grf on clean-overlap designs only; under severe propensity-overlap loss the AIPW influence function inflates the standard error (conservative, over-covering inference), so inspect the sp.audit overlap diagnostic before interpreting the ATE on that kind of sample; The forest is compared with grf only statistically, not bit-for-bit: the AIPW ATE/ATT by seed-replicated equivalence (T3, within 0.1 sampling SE at 500-8,000 trees), CATE RMSE, pointwise variances and coverage by a stochastic screen; given a fitted forest, the inference operators match grf / sandwich to 1e-14; Doubly-robust averages (average_treatment_effect, best_linear_projection, rate) are not implemented for fe= forests, which have no propensity score; use sp.did_forest for group-time averages; For fe= forests the calibration slope tests for heterogeneity only; it comes from a globally within-transformed regression and does not de-attenuate CATE predictions |
| `cevae` | validated | index_known_truth | no numerical evidence -- only API/unit tests; no known-truth or cross-package comparison in the parity index, and estimates depend on network initialisation, training schedule and seed. Treat intervals as unvalidated and report results across seeds |
| `cfrnet` | validated | index_known_truth | no numerical evidence -- only API/unit tests; no known-truth or cross-package comparison in the parity index, and estimates depend on network initialisation, training schedule and seed. Treat intervals as unvalidated and report results across seeds |
| `cgs_continuous_did` | certified | index_cross_language, r_parity | standard errors come from the per-cell influence function; contdid routes its own through the pte aggregation layer, which is not implemented here; staggered designs aggregate cells with StatsPAI's own treated-count weights; only the per-cell estimator is pinned against the reference; the cck (nonparametric) dose estimator is not implemented |
| `continuous_did` | certified | index_cross_language | method='cgs' is an MVP -- 2-period design, OR only, bootstrap SE; full CGS parity (cohort aggregation, DR/IPW, analytical IF variance) is on the roadmap (see docs/rfc/continuous_did_cgs.md). Other modes (twfe / att_gt / dose_response) are stable |
| `ddd_heterogeneous` | certified | index_cross_language, r_parity | the placebo joint test is only produced on the bootstrap path; se='analytic' reports None for it, because that test needs the joint covariance of the placebo arms rather than of the DDD; control_group='notyettreated' is only partially comparable to triplediff 0.2.4: its per-control-cohort estimates agree exactly, but the reference misindexes the influence functions it combines, so the combined numbers differ by convention on cells where the comparison does not span the whole panel; the aggregation convention differs from triplediff::agg_ddd(type='simple'): the default weights cohorts by treated-eligible units; pass weight_by='cohort' to match the R package |
| `deepiv` | validated | index_known_truth | no numerical evidence -- only API/unit tests; no known-truth or cross-package comparison in the parity index, and estimates depend on network initialisation, training schedule and seed. Treat intervals as unvalidated and report results across seeds |
| `did_balance` | certified | index_cross_language | pooled multi-cohort balance is not implemented: one table per treated cohort only, because the normalized difference is a two-group statistic; only the reliability-weight variance correction is implemented for the weighted panel; survey-design (replicate-weight) variances are not supported; inference is not implemented: the normalized difference is reported as a descriptive effect size with no standard error or test, by design; the weighted denominator convention differs from cobalt::col_w_smd, which holds the pooled SD at its unweighted value; this follows Baker et al. (2026) instead, and the two coincide when unweighted |
| `did_imputation` | certified | index_cross_language, r_parity, stata_parity | R/Stata parity is for the documented untreated-only TWFE and simple ATT aggregation convention only; event-study and SE rows are backend-specific diagnostics |
| `distributional_did` | certified | index_cross_language | reports point estimates and standard errors only; the reference runs no test here and neither does this; simultaneous (uniform) confidence bands over bins are not implemented; the standard errors are pointwise only, so reading several bins at once overstates joint confidence |
| `dml` | certified | index_cross_language, r_parity, stata_parity | external_predictions, store_oof, and observation_ids are Python-only and absent from JSON/MCP inputs; external records accept no dict, JSON string, or file path; store_oof=True retains individual-level records for get_oof() and get_residuals() in memory only; ordinary serialization omits them; Retained IRM needs at least 10 rows per treatment arm in each training fold or raises DataInsufficient instead of fallback; internal explicit fold_indices require n_rep=1, while external repeated IRM records are allowed when the explicit partition is equivalent for every repeat |
| `dragonnet` | validated | index_known_truth | no numerical evidence -- only API/unit tests; no known-truth or cross-package comparison in the parity index, and estimates depend on network initialisation, training schedule and seed. Treat intervals as unvalidated and report results across seeds |
| `etwfe` | certified | index_cross_language, r_parity, stata_parity | cgroup='nevertreated' combined with panel=False (repeated cross-sections) is not yet supported; pass either panel=True with cgroup='nevertreated' or panel=False with cgroup='notyet'; family='poisson'/'logit' with panel=False or weights= is not yet supported; these raise rather than being silently ignored; linear hettype= combined with fe='cohort', panel=False or weights= is not yet supported (the jwdid design absorbs unit effects); these raise; fe='cohort' with a categorical xvar keeps one period slope per level, while R etwfe 0.6.2 gives the levels a single summed period slope, so the numbers can differ (documented reference difference); response-scale SEs under fe='unit' use the profiled delta method; Stata jwdid's margins holds the absorbed effects fixed (documented convention difference, point estimates agree); family='poisson'/'logit' reports an average marginal effect on the response scale (counts / probability) rather than a link-scale coefficient -- the R etwfe::emfx convention; weights= is not yet supported together with xvar or with family='poisson'/'logit'; both combinations raise; cgroup='nevertreated' combined with panel=False (repeated cross-sections) is not yet supported. Use panel=True with cgroup='nevertreated' or panel=False with cgroup='notyet' |
| `factorial_design` | certified | index_cross_language | Mixed-level fractions only as columns of L18; other mixed-level orthogonal arrays are not implemented; Minimum-aberration search only up to about 15 factors in 32 runs or 12 in 64; beyond that generators= is required |
| `fect` | certified | index_cross_language, r_parity, stata_parity | Inference is resampling-only (unit bootstrap or jackknife on request); the default returns point estimates only; cv=True selects r / lam over random holdout folds, so the selection is reproducible only with a fixed random_state; cross-language parity covers only fits at a user-supplied r / lam (the selector is checked by per-fold score equality with fect and a stochastic screen of the selection, not an equivalence test) |
| `functional_form_test` | certified | index_cross_language, r_parity | a large p-value is only a failure to reject, not evidence FOR functional-form insensitivity: the test has little power with few units or coarse bins; standard errors and the critical value are asymptotic; a bootstrap variant is not implemented |
| `fuzzy_did` | certified | index_cross_language | fuzzydid lqte (quantile effects), partial (bounds without a stable group) and sieves are not implemented |
| `gnn_causal` | validated | index_known_truth | no numerical evidence -- only API/unit tests; no known-truth or cross-package comparison in the parity index, and estimates depend on network initialisation, training schedule and seed. Treat intervals as unvalidated and report results across seeds |
| `hal_tmle` | certified | index_cross_language | variant='projection' raises NotImplementedError -- the Riesz-projection targeting step from Li-Qiu-Wang-vdL (2025) §3.2 is not yet ported (the v1.11.x code path was a no-op on the point estimate; see CHANGELOG). The implementation roadmap and parity-test gates are in docs/rfc/hal_tmle_projection.md |
| `llm_dag_validate` | certified | index_cross_language | LLM output is a proposal, not evidence -- only a heuristic step: it is not reproducible across model versions or providers, has no numerical evidence, and must be checked against domain knowledge and data (e.g. sp.llm_dag_validate) before it constrains an analysis |
| `match` | certified | index_cross_language | greedy nearest-neighbour matching without replacement is order-dependent: the m_order convention can differ across packages and materially moves the estimate (>5x spread on MatchIt::lalonde with Mahalanobis distance). m_order='data' and 'closest' reproduce MatchIt exactly; m_order='farthest' is StatsPAI's own dynamic rule and is not MatchIt-equivalent; bias_correction=True follows a different convention from Matching::Match's BiasAdjust: StatsPAI regresses on the full covariate vector with unweighted OLS over all controls, the reference regresses on the matching variables weighted by match counts, so bias-corrected estimates can differ from it by about 0.1%. The uncorrected estimate and its Abadie-Imbens standard error are exact |
| `pretrends_equivalence` | certified | index_cross_language | the TOST is computed only when tost_threshold is supplied; there is no universal outcome-scale default, so it is not invented |
| `principal_strat` | certified | index_cross_language | Always-survivor SACE under encouragement design (Mealli & Pacini 2013, partial identification) is not yet implemented; only AIR / Wald LATE point estimates (τ_Y on outcome, τ_S on the post-treatment stratum) are reported when an instrument is supplied |
| `rddensity` | certified | index_cross_language, r_parity, stata_parity | Certified native reference-parity evidence covers the default rddensity::rddensity unrestricted triangular-kernel selector and test path on the JSS Lee/RD Senate fixture. Manual side-specific bandwidths follow an explicit user-control convention, not a reference-parity guarantee; backend='r' remains available when direct R package execution is required |
| `rdrobust` | certified | index_cross_language, r_parity, stata_parity | the weighted rbc bootstrap is not supported -- passing weights= with bootstrap='rbc' raises MethodIncompatibility; R-parity certification applies only to the configurations enumerated by sp.validation_scope(function='rdrobust') -- the default native mserd / triangular / p=1 / nn path (Track A 06), a manual bandwidth, and the weighted rows -- other selectors, kernels and vce choices are pinned for sp.rdbwselect or not at all for this entry point |
| `space_filling` | validated | index_known_truth | Qualitative factors only with method='maxpro' and without a constraint |
| `spillover_did` | certified | index_cross_language | there is no reference implementation, so this carries design-recovery evidence only and no cross-language parity; ring boundaries are the analyst's choice; there is no selector, and a too-wide outer ring silently contaminates the clean controls; covariate adjustment is not implemented |
| `synth` | certified | index_cross_language, r_parity, stata_parity | Classical SCM certification is specification-specific: ADH/Synth parity requires passing the same special_predictors recipe; the default outcome-only V=I path is a documented Kaul-style convention; Default native classical SCM can differ from Synth on Basque-style panels by a documented local-optimum convention (the outer V optimisation has multiple near-equivalent minima); use backend='synth' or canonical special_predictors when exact R parity is required |
| `tarnet` | validated | index_known_truth | no numerical evidence -- only API/unit tests; no known-truth or cross-package comparison in the parity index, and estimates depend on network initialisation, training schedule and seed. Treat intervals as unvalidated and report results across seeds |

## Validated-Tier Symbols

| Symbol | Status-grade evidence kinds | Evidence paths |
| --- | --- | --- |
| `BartikIV` | index_known_truth | tests/reference_parity/test_akm_collinear_shares_R_parity.py |
| `BayesianCausalForest` | index_known_truth | tests/reference_parity/test_bcf_parity.py |
| `DAG` | index_known_truth | tests/reference_parity/test_dag_instruments_dagitty_parity.py |
| `DoubleML` | index_known_truth | tests/reference_parity/test_dml_cluster_doubleml_parity.py |
| `HALClassifier` | index_known_truth | tests/reference_parity/test_hal_tmle_R_parity.py |
| `HALRegressor` | index_known_truth | tests/reference_parity/test_hal_tmle_R_parity.py |
| `RlassoRegressor` | index_known_truth | tests/reference_parity/test_yuksel_aydede_causal_ml_parity.py |
| `SuperLearner` | index_known_truth | tests/reference_parity/test_sl_tools_parity.py |
| `W` | index_known_truth | tests/reference_parity/test_spatial_gini_pointpattern_parity.py |
| `always_treat` | index_known_truth | tests/reference_parity/test_longitudinal_parity.py |
| `assign_placebo_dates` | index_known_truth, reference_parity | tests/reference_parity/test_placebo_dates_known_truth.py |
| `auto_cate` | index_known_truth | tests/reference_parity/test_ml_causal_recovery_parity.py |
| `auto_cate_tuned` | index_known_truth | tests/reference_parity/test_ml_causal_recovery_parity_round2.py |
| `balance_table` | index_known_truth, reference_parity | tests/external_parity/test_facure_causal_inference_in_python.py, tests/reference_parity/test_probe_econ_parity.py |
| `bandit_experiment` | index_known_truth | tests/reference_parity/test_oct2026_reanchor_known_truth.py, tests/test_wager_textbook_pass.py |
| `bayes_frontier` | index_known_truth | tests/reference_parity/test_bayes_frontier_likelihood_stata.py, tests/test_bayes_ts_samplers.py |
| `bayes_impute_po` | index_known_truth | tests/reference_parity/test_bayes2_exact_posterior.py, tests/test_bayes_impute_po.py |
| `bayes_ivqr` | index_known_truth | tests/reference_parity/test_bayes2_exact_posterior.py, tests/test_bayes_moment_models.py |
| `bayes_measurement_error` | index_known_truth | tests/reference_parity/test_bayes2_exact_posterior.py, tests/test_bayes_measurement.py |
| `bayes_mixlogit` | index_known_truth, reference_parity | tests/reference_parity/test_bayes_choice_joint_distribution.py, tests/reference_parity/test_bayes_choice_parity.py, tests/test_bayes_choice.py |
| `bayes_mswitch` | index_known_truth | tests/reference_parity/test_ts1_bayes_known_truth.py, tests/test_bayes_ts_exact.py |
| `bayes_nhlogit` | index_known_truth, reference_parity | tests/reference_parity/test_bayes2_exact_posterior.py, tests/reference_parity/test_bayes_choice_parity.py, tests/test_bayes_choice.py |
| `bayes_scale_usage` | index_known_truth, reference_parity | tests/reference_parity/test_bayes_choice_joint_distribution.py, tests/reference_parity/test_bayes_choice_parity.py, tests/test_bayes_choice.py |
| `bayes_sdid` | index_known_truth | tests/reference_parity/test_bayes2_exact_posterior.py, tests/test_bayes_sdid.py |
| `bayes_tar` | index_known_truth | tests/reference_parity/test_ts1_bayes_known_truth.py, tests/test_bayes_ts_exact.py |
| `bcf_factor_exposure` | index_known_truth | tests/reference_parity/test_bcf_factor_exposure_parity.py, tests/test_bcf_ordinal.py |
| `bcf_longitudinal` | index_known_truth | tests/reference_parity/test_oct2026_third_pass.py, tests/test_bcf_longitudinal.py |
| `bcf_ordinal` | index_known_truth | tests/reference_parity/test_oct2026_third_pass.py, tests/test_bcf_ordinal.py |
| `beveridge_nelson` | index_known_truth | tests/reference_parity/test_beveridge_nelson_parity.py |
| `blp_instruments` | index_known_truth | tests/reference_parity/test_berry_logit_pyblp_parity.py |
| `bradford_hill` | index_known_truth | tests/reference_parity/test_bradford_hill_parity.py, tests/test_epi.py |
| `breakdown_frontier` | index_known_truth | tests/reference_parity/test_breakdown_frontier_parity.py |
| `bridge` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py, tests/test_bridge.py, tests/test_bridge_full.py |
| `causal_bandit` | index_known_truth | tests/reference_parity/test_frontier_known_truth_recovery.py, tests/test_causal_rl_core.py |
| `causal_bert` | index_known_truth | tests/reference_parity/test_causal_bert_score_parity.py, tests/test_neural_graph_text.py |
| `causal_gap` | index_known_truth | tests/reference_parity/test_causal_gap_known_values.py |
| `causal_impact` | index_known_truth | tests/reference_parity/test_causal_impact_uncertainty.py, tests/test_causal_impact.py |
| `causal_policy_forest` | index_known_truth | tests/reference_parity/test_ope_parity.py, tests/test_ope_extensions.py |
| `causal_rl_benchmark` | index_known_truth | tests/reference_parity/test_causal_rl_benchmark_optimum.py |
| `cdlz_bunching` | index_known_truth | tests/external_parity/test_cdlz_bunching_table1.py |
| `cevae` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py, tests/test_neural_causal_exports.py, tests/test_ope_cevae.py |
| `cfrnet` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py, tests/test_neural_causal.py, tests/test_neural_causal_exports.py |
| `check_absorbing` | index_known_truth | tests/reference_parity/test_absorbing_reference.py |
| `choo_siow` | index_known_truth, reference_parity | tests/reference_parity/test_choo_siow_cupid_parity.py, tests/test_choo_siow.py |
| `coint_level_shift` | index_known_truth, reference_parity | tests/reference_parity/test_var_extensions_parity.py, tests/test_vecm_extensions.py |
| `compare_event_study_conventions` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py, tests/test_did_event_study_conventions.py |
| `conformal_debiased_ml` | index_known_truth | tests/reference_parity/test_frontier_known_truth_recovery.py |
| `conformal_density_ite` | index_known_truth | tests/reference_parity/test_frontier_known_truth_recovery.py |
| `conformal_interference` | index_known_truth | tests/reference_parity/test_conformal_cfcausal_r_parity.py, tests/test_conformal_extended.py |
| `contextual_bandit` | index_known_truth | tests/reference_parity/test_oct2026_reanchor_known_truth.py, tests/test_wager_textbook_pass.py |
| `continuous_iv_late` | index_known_truth | tests/reference_parity/test_continuous_iv_late_parity.py, tests/test_continuous_iv_late.py |
| `copula_opinion_pooling` | index_known_truth | tests/reference_parity/test_portfolio_views_parity.py, tests/test_portfolio.py |
| `copula_sensitivity` | index_known_truth | tests/reference_parity/test_closed_form_identities.py |
| `corr2data` | index_known_truth, reference_parity | tests/reference_parity/test_pcorr_corr2data_parity.py |
| `counterfactual_fairness` | index_known_truth | tests/reference_parity/test_fairness_parity.py, tests/test_fairness.py |
| `cs_report` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `ddc` | external_parity, index_known_truth | tests/external_parity/test_rust1987_bus.py, tests/test_ddc.py, tests/test_ddc_full_beta.py |
| `deci` | index_known_truth, known_truth | tests/reference_parity/test_deci_known_truth.py, tests/test_neural_graph_text.py |
| `deepiv` | index_known_truth | tests/reference_parity/test_neural_origin_invariance.py |
| `diagnose_result` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py, tests/test_diagnose_result_closed_loop.py, tests/test_workflow_sprint_b.py |
| `did_analysis` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py, tests/test_cov95_did_analysis.py, tests/test_did_imputation_branches.py |
| `did_bcf` | index_known_truth | tests/reference_parity/test_oct2026_second_pass.py, tests/test_cov95_did_r3_did_bcf.py, tests/test_did_frontiers.py |
| `did_calibrated_simulation` | index_known_truth | tests/reference_parity/test_oct2026_fourth_pass.py, tests/test_did_calibrated_simulation.py |
| `did_cluster_diagnostics` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py, tests/test_did_design_audit.py |
| `did_few_treated` | index_known_truth | tests/reference_parity/test_closed_form_identities.py, tests/test_did_few_treated.py |
| `did_forest` | index_known_truth | tests/reference_parity/test_panel_forest_recovery.py, tests/test_did_forest.py |
| `did_misclassified` | index_known_truth | tests/reference_parity/test_frontier_known_truth_recovery.py, tests/test_did_frontiers.py |
| `did_report` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `did_summary` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `discos_test` | index_known_truth | tests/reference_parity/test_oct2026_fourth_pass.py |
| `disparity_decompose` | index_known_truth | tests/reference_parity/test_closed_form_identities.py |
| `distance_to_feature` | index_known_truth | tests/reference_parity/test_oct2026_fourth_pass.py |
| `dl_propensity_score` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py, tests/test_overlap_did.py |
| `dml_sequence` | index_known_truth | tests/reference_parity/test_dml_sequence_parity.py, tests/test_dml_sequence.py |
| `dragonnet` | index_known_truth | tests/reference_parity/test_neural_aipw_core_r_parity.py, tests/test_neural_causal.py, tests/test_neural_causal_exports.py |
| `dynamic_dml` | index_known_truth | tests/reference_parity/test_dynamic_dml_econml_parity.py |
| `dynotears` | index_known_truth | tests/reference_parity/test_frontier_known_truth_recovery.py, tests/test_causal_discovery_ts.py |
| `ecdf` | index_known_truth | tests/reference_parity/test_ecdf_parity.py |
| `efc_welfare` | external_parity, index_known_truth | tests/external_parity/test_efc2010_appendix_table_a2.py, tests/test_adverse_selection.py, tests/test_efc_nonlinear_demand.py |
| `evidence_without_injustice` | index_known_truth | tests/reference_parity/test_fairness_parity.py, tests/test_api_stable_evidence.py |
| `expected_instrument` | index_known_truth | tests/reference_parity/test_expected_instrument_known_truth.py, tests/test_expected_instrument.py |
| `from_r` | index_known_truth | tests/reference_parity/test_accounting_research_parity.py |
| `from_stata` | index_known_truth | tests/reference_parity/test_bitest_stata_parity.py |
| `general_bunching` | index_known_truth | tests/reference_parity/test_bunching_closure_R_parity.py |
| `gnn_causal` | index_known_truth | tests/reference_parity/test_neural_aipw_core_r_parity.py |
| `immortal_time_check` | index_known_truth | tests/reference_parity/test_target_trial_parity.py |
| `kernel_iv` | index_known_truth | tests/reference_parity/test_oct2026_third_pass.py, tests/test_iv_frontiers.py, tests/test_kernel_iv.py |
| `kfold_split` | index_known_truth | tests/reference_parity/test_oct2026_reanchor_known_truth.py |
| `lasso_iv` | index_known_truth | tests/reference_parity/test_lasso_iv_parity.py |
| `leave_out_mean` | index_known_truth | tests/reference_parity/test_leave_out_mean_identity.py |
| `line_length_in_polygon` | index_known_truth | tests/reference_parity/test_oct2026_fourth_pass.py |
| `lisa_cluster_map` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `lpcmci` | index_known_truth | tests/reference_parity/test_frontier_known_truth_recovery.py, tests/test_causal_discovery_ts.py |
| `match_analyses` | index_known_truth, known_truth | tests/reference_parity/test_design2_postest_parity.py, tests/test_replay.py |
| `ml_bounds` | index_known_truth | tests/reference_parity/test_nonpar1_bounds_parity.py |
| `mmhc` | index_known_truth | tests/reference_parity/test_bootstrap_edges_bnlearn_parity.py |
| `mr_clust` | index_known_truth | tests/reference_parity/test_frontier_known_truth_recovery.py, tests/test_mr_frontier.py |
| `mr_lap` | index_known_truth | tests/reference_parity/test_mr_frontier_r_parity.py, tests/test_mr_frontier.py |
| `network_graph` | index_known_truth | tests/reference_parity/test_network_parity.py, tests/test_network.py |
| `network_hte` | index_known_truth | tests/reference_parity/test_frontier_known_truth_recovery.py, tests/test_interference_extensions.py |
| `never_treat` | index_known_truth | tests/reference_parity/test_longitudinal_parity.py |
| `npdens_test` | index_known_truth | tests/reference_parity/test_np_density_tests_parity.py, tests/test_np_hypothesis_tests.py |
| `npiv_cf` | index_known_truth | tests/reference_parity/test_np_semi_parity.py, tests/test_npiv_triangular.py |
| `nppanel` | index_known_truth | tests/reference_parity/test_np_semi_parity.py, tests/test_np_panel_shape.py |
| `offline_safe_policy` | index_known_truth | tests/reference_parity/test_causal_rl_core_parity.py |
| `outlier_indicator` | index_known_truth | tests/reference_parity/test_oct2026_third_pass.py |
| `panel_compare` | index_known_truth | tests/reference_parity/test_oct2026_fourth_pass.py, tests/test_api_stable_evidence.py |
| `parallel_trends_robustness` | index_known_truth | tests/external_parity/test_rebel_canal_published.py |
| `pcorr` | index_known_truth, reference_parity | tests/reference_parity/test_pcorr_corr2data_parity.py |
| `policy_weight_ate` | index_known_truth | tests/reference_parity/test_policy_weight_parity.py |
| `policy_weight_marginal` | index_known_truth | tests/reference_parity/test_policy_weight_parity.py |
| `policy_weight_prte` | index_known_truth | tests/reference_parity/test_oct2026_second_pass.py |
| `policy_weight_subsidy` | index_known_truth | tests/reference_parity/test_policy_weight_parity.py |
| `pooled_price_ratio` | index_known_truth | tests/reference_parity/test_pooled_price_ratio_closed_forms.py, tests/test_adverse_selection.py |
| `power_rd` | index_known_truth | tests/reference_parity/test_design2_power_parity.py |
| `pretrends_summary` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `pwcorr` | index_known_truth | tests/reference_parity/test_oct2026_third_pass.py |
| `random_sample` | index_known_truth, reference_parity | tests/reference_parity/test_dec20_design1_parity.py, tests/reference_parity/test_random_sample_randomizr_parity.py |
| `randomize` | index_known_truth | tests/reference_parity/test_closed_form_identities.py |
| `rank` | index_known_truth | tests/reference_parity/test_oct2026_third_pass.py |
| `rd_bayes_hte` | index_known_truth | tests/reference_parity/test_oct2026_third_pass.py |
| `rd_boost` | index_known_truth | tests/reference_parity/test_oct2026_correctness_fixes.py |
| `rd_cate_summary` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `rd_forest` | index_known_truth | tests/reference_parity/test_oct2026_correctness_fixes.py |
| `rd_interference` | index_known_truth | tests/reference_parity/test_oct2026_second_pass.py |
| `read_data` | index_known_truth | tests/external_parity/test_hansen_econometrics_logs.py |
| `redesign` | index_known_truth | tests/reference_parity/test_dec20_design1_parity.py, tests/test_declare_design.py |
| `refute` | index_known_truth | tests/external_parity/test_ness_causal_ai.py |
| `regime` | index_known_truth | tests/reference_parity/test_longitudinal_parity.py, tests/test_longitudinal.py |
| `regtable` | index_known_truth | tests/reference_parity/test_gaps_econ_parity.py, tests/test_regtable_round4_extensions.py, tests/test_regtable_snapshots.py |
| `result_card` | index_known_truth | tests/reference_parity/test_hdfe_fit_stats_reghdfe.py |
| `risk_class_selection` | index_known_truth, reference_parity | tests/reference_parity/test_risk_class_selection_known_truth.py |
| `rwd_rct_concordance` | index_known_truth | tests/reference_parity/test_closed_form_identities.py, tests/test_evidence_synthesis.py |
| `scalar_iv_projection` | index_known_truth | tests/reference_parity/test_oct2026_third_pass.py |
| `scigan` | index_known_truth | tests/reference_parity/test_oct2026_third_pass.py |
| `semiparametric_bayes` | index_known_truth | tests/reference_parity/test_semiparametric_bayes_exact_posterior.py |
| `sensitivity_rr` | index_known_truth | tests/reference_parity/test_oct2026_fourth_pass.py, tests/test_api_stable_evidence.py |
| `sequential_design` | index_known_truth | tests/reference_parity/test_oct2026_reanchor_known_truth.py, tests/test_doe.py |
| `share_within_buffer` | index_known_truth | tests/reference_parity/test_oct2026_fourth_pass.py |
| `smm` | index_known_truth | tests/reference_parity/test_smm_known_truth.py, tests/test_smm.py |
| `space_filling` | index_known_truth | tests/reference_parity/test_joseph_doe_parity.py |
| `ssc` | index_known_truth | tests/reference_parity/test_ssc_presets_Stata_parity.py |
| `stata` | index_known_truth | tests/reference_parity/test_bitest_stata_parity.py |
| `stochastic_dominance` | index_known_truth | tests/reference_parity/test_distributional_te_parity.py |
| `support_points` | index_known_truth | tests/reference_parity/test_dec20_design1_parity.py |
| `survival_sensitivity` | index_known_truth | tests/reference_parity/test_misc_sens_R_parity.py |
| `swig` | index_known_truth | tests/reference_parity/test_oct2026_second_pass.py, tests/test_dag_scm.py, tests/test_transport.py |
| `synth_compare` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `synth_experimental_design` | index_known_truth | tests/reference_parity/test_dec20_synth_R_parity.py, tests/test_api_stable_evidence.py |
| `synth_mde` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `synth_power` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `synth_recommend` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `synth_report` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `synth_sensitivity` | index_known_truth | tests/reference_parity/test_oct2026_fifth_pass.py |
| `synth_survival` | index_known_truth | tests/reference_parity/test_dec20_synth_R_parity.py, tests/test_synth_survival.py |
| `tab` | index_known_truth | tests/reference_parity/test_textbook_syllabus_stata_parity.py |
| `target_trial_checklist` | index_known_truth | tests/reference_parity/test_target_trial_parity.py, tests/test_api_stable_evidence.py |
| `target_trial_protocol` | index_known_truth | tests/reference_parity/test_target_trial_parity.py, tests/test_tierD_p2_target_trial_analytic.py, tests/test_v100_integration.py |
| `target_trial_report` | index_known_truth | tests/reference_parity/test_target_trial_parity.py, tests/test_api_stable_evidence.py |
| `tarnet` | index_known_truth | tests/reference_parity/test_oct2026_fourth_pass.py, tests/test_neural_causal.py, tests/test_neural_causal_exports.py |
| `te_rank` | index_known_truth | tests/reference_parity/test_closed_form_identities.py |
| `te_summary` | index_known_truth | tests/reference_parity/test_closed_form_identities.py |
| `translog_design` | index_known_truth | tests/reference_parity/test_translog_design_parity.py |
| `tune_causal_forest` | index_known_truth | tests/test_tune_causal_forest.py |
| `validation_scope` | index_known_truth | tests/reference_parity/test_cs_options_R_parity.py |
| `vcnet` | index_known_truth | tests/reference_parity/test_oct2026_third_pass.py |
| `vcov` | index_known_truth | tests/reference_parity/test_fixest_postestimation_parity.py |
| `vcov_compare` | index_known_truth | tests/reference_parity/test_vcov_refit_identity.py |
| `winsor` | index_known_truth, reference_parity | tests/external_parity/test_gow_ding_accounting.py, tests/reference_parity/test_accounting_research_parity.py, tests/reference_parity/test_winsor_pctile_parity.py, tests/reference_parity/test_winsor_winsor2_Stata_parity.py |
| `wooldridge_prod` | index_known_truth, reference_parity | tests/reference_parity/test_prodest_parity.py, tests/reference_parity/test_structural_parity.py, tests/test_prod_fn.py |
| `xlearner` | index_known_truth | tests/reference_parity/test_ml_causal_recovery_parity.py |

Machine-readable detail: `replication/results/validation_evidence_audit.json`
