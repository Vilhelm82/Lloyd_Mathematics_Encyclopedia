# Audit manifest -- corpus completeness proof

Every in-scope Cella Framework corpus file (per `audit/chunks.md`) appears below with its disposition: which entry (`E-`) or branch (`B-`) records its mathematical content fed, a `further-results` bucket for minor results, `content merged` when its result deduplicates onto a canonical claim already elevated from another file, or an explicit exclusion reason. Dispositions are derived mechanically from the Phase-1 finding records and the Phase-2 synthesis (`audit/synthesis.json`); no file is silently unread.

**Summary:** 347 files. elevated-to-entry-or-further-results: 178; content-merged-onto-canonical-claim: 102; trivial-only (manifest presence only): 4; excluded / reference-only: 63.


## C01

- `cella:archive/pre-canon/E_ATOM_DERIVATION.md` -- included -> E-0044, E-0045
- `cella:archive/pre-canon/LEADS.md` -- included -> E-0023, E-0080
- `cella:archive/pre-canon/LEVER_AUDIT.md` -- included -> E-0016
- `cella:archive/pre-canon/README.md` -- reference-only -> process-narrative
- `cella:docs/pathfinder/BUILD_REPORT_2026-07-12.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/pathfinder/BUILD_SPEC.md` -- reference-only -> no-math-content
- `cella:docs/pathfinder/GAP_LEDGER.md` -- included -> further-results (kummer-wreath-covers)
- `cella:docs/pathfinder/OWNERSHIP_MAP.md` -- reference-only -> no-math-content
- `cella:docs/pathfinder/REMAINING_ROUTE_FAMILY_TICKETS.md` -- reference-only -> process-narrative

## C02

- `cella:docs/architecture/CELLA_ARCHITECTURE_v1.3.md` -- included -> E-0077, E-0081, E-0082
- `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1.0.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2_DELTA.md` -- included -> E-0085
- `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r_DELTA.md` -- included -> E-0084
- `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r1_DELTA.md` -- included -> E-0083

## C03

- `cella:docs/m2_out_2026-07-10/REALIZATION_POSET_RUN_REPORT_2026-07-10.md` -- included -> E-0069
- `cella:docs/m2_out_2026-07-10/stage.zip` -- excluded -> duplicate-of:cella:docs/m2_out_2026-07-10/stage1_load_quintic.m2 (and the other stage1-6 .m2/.out.txt files, which the archive bundles verbatim)
- `cella:docs/m2_out_2026-07-10/stage1_load_quintic.m2` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/m2_out_2026-07-10/stage1_load_quintic.out.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/m2_out_2026-07-10/stage2_contact_walls.m2` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/m2_out_2026-07-10/stage2_contact_walls.out.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/m2_out_2026-07-10/stage3_IZ_decomp.m2` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/m2_out_2026-07-10/stage3_IZ_decomp.out.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/m2_out_2026-07-10/stage3b_IZ_slice_decomp.m2` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/m2_out_2026-07-10/stage3b_IZ_slice_decomp.out.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/m2_out_2026-07-10/stage4_table.m2` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/m2_out_2026-07-10/stage4_table.out.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/m2_out_2026-07-10/stage4b_minprimes.m2` -- included -> E-0076
- `cella:docs/m2_out_2026-07-10/stage4b_minprimes.out.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/m2_out_2026-07-10/stage5_slice.m2` -- included -> E-0076
- `cella:docs/m2_out_2026-07-10/stage5_slice.out.txt` -- included -> further-results (kummer-wreath-covers)
- `cella:docs/m2_out_2026-07-10/stage6_collision.m2` -- included -> E-0069
- `cella:docs/m2_out_2026-07-10/stage6_collision.out.txt` -- included -> further-results (galois-mass-inversion)

## C04

- `cella:research/derivations/README.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/derivations/legendre_native.py` -- included -> E-0044, E-0045
- `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md` -- included -> E-0049
- `cella:research/paper/Theorems/verify_dbp_landen_trace_theorem_v1_1.py` -- included -> E-0049, E-0050
- `cella:research/paper/lead7_kn_n3_dbp_metric.pdf` -- trivial-only -> manifest only, no page presence
- `cella:research/paper/lead7_kn_n3_dbp_metric.tex` -- included -> E-0035, E-0040
- `cella:research/paper/pfc_normal_forms.pdf` -- trivial-only -> manifest only, no page presence
- `cella:research/paper/pfc_normal_forms.tex` -- included -> content merged into canonical claim (dedup/superseded); see subject curation

## C05

- `cella:research/reports/arithmetic_track/ADDENDUM_2026-07-06_reduction.md` -- included -> further-results (elliptic-periods)
- `cella:research/reports/arithmetic_track/ARITH_I_STAGE_A_SESSION1.md` -- included -> further-results (elliptic-periods)
- `cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION1.md` -- included -> E-0057
- `cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION2.md` -- included -> further-results (higher-cohn-vossen)
- `cella:research/reports/arithmetic_track/DUAL_CONSTANT_CLOSEOFF.md` -- included -> E-0053
- `cella:research/reports/arithmetic_track/arith_i_stageA.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/reports/arithmetic_track/arith_i_stageA_family.py` -- included -> E-0058
- `cella:research/reports/arithmetic_track/arith_i_stageA_s2.py` -- included -> further-results (elliptic-periods)
- `cella:research/reports/arithmetic_track/arith_i_stageB_proof.py` -- included -> E-0055
- `cella:research/reports/arithmetic_track/arith_i_stageB_s1.py` -- included -> further-results (higher-cohn-vossen)
- `cella:research/reports/arithmetic_track/arith_i_stageB_s2.py` -- included -> E-0056
- `cella:research/reports/arithmetic_track/arith_i_stageB_verdict.py` -- included -> further-results (constraint-surface-curvature, higher-cohn-vossen)
- `cella:research/reports/arithmetic_track/stage3_certification_v2.py` -- included -> E-0046, E-0052
- `cella:research/reports/arithmetic_track/stage3_report_v2.json` -- included -> further-results (elliptic-periods)

## C06

- `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md` -- included -> further-results (constraint-surface-curvature)
- `cella:research/reports/LEAD7_masscharge_zeros_theorem.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/reports/LEAD7_pole_orders.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/reports/LEAD7_pullback_probe.md` -- included -> further-results (thermodynamic-curvature-metrics)
- `cella:research/reports/LEAD7_retrodiction_n3.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/reports/LEAD7_test2_candD_n3.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/reports/LEAD7_test3_candF_n3.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/reports/RC5_SCOPING.md` -- included -> further-results (galois-mass-inversion)
- `cella:research/reports/REVIEW_Exact_Role_Channel_Geometry.md` -- included -> further-results (role-orbit-calculus)
- `cella:research/reports/neutral_sweep/latest-report.json` -- reference-only -> process-narrative
- `cella:research/reports/pathfinder_hostile/mvp-report.json` -- reference-only -> process-narrative

## C07

- `cella:research/verification/arith_i_open_pins.py` -- included -> further-results (constraint-surface-curvature, kummer-wreath-covers)
- `cella:research/verification/cv_e1_lame_formula.py` -- included -> E-0006
- `cella:research/verification/cv_e2_canonical_gauge.py` -- included -> E-0034
- `cella:research/verification/lead7_test10_reflection_lemma.py` -- included -> E-0029
- `cella:research/verification/lead7_test1_candD_n2.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/verification/lead7_test2_candD_n3.py` -- included -> E-0042
- `cella:research/verification/lead7_test3_candF_n3.py` -- included -> E-0036
- `cella:research/verification/lead7_test4_masscharge_zeros.py` -- included -> E-0039
- `cella:research/verification/lead7_test5_pole_orders_n3.py` -- included -> E-0037
- `cella:research/verification/lead7_test6_pole_coeffs_n3.py` -- included -> E-0037
- `cella:research/verification/lead7_test7_extremal_coeff_n3.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/verification/lead7_test8_extremal_gate.py` -- included -> E-0037
- `cella:research/verification/lead7_test8_extremal_gate_graphnorm.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/verification/lead7_test8_extremal_gate_replacement.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/verification/lead7_test9_corner.py` -- included -> E-0038
- `cella:research/verification/pfc_test1_local_normal_forms.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/verification/pfc_test2_corner_valuation.py` -- included -> E-0031
- `cella:research/verification/pfc_test3_vertex_rule.py` -- included -> E-0031, E-0033
- `cella:research/verification/recert_gtd_dbp_n2.py` -- included -> E-0035
- `cella:research/verification/recert_holonomy.py` -- included -> E-0087
- `cella:research/verification/recert_localization.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/verification/recert_normal_form.py` -- included -> E-0009, E-0015
- `cella:research/verification/recert_numerator_tower.py` -- included -> E-0010
- `cella:research/verification/recert_role_channels.py` -- included -> E-0016, E-0017
- `cella:research/verification/recert_shape_moment.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/verification/recert_transport_law.py` -- included -> E-0008

## C08

- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/16-DBP_Curvature_Constants_Corrected_Formulation.md` -- included -> further-results (elliptic-periods)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/CODEX_HANDOFF_BUILD_DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR.md` -- included -> further-results (elliptic-periods)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_EVALUATOR_RELEASE_REPORT_v1.0.json` -- included -> further-results (elliptic-periods)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_EVALUATOR_RELEASE_REPORT_v1.0.md` -- included -> further-results (elliptic-periods)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_BUILD_KIT_MANIFEST_v1.0.md` -- reference-only -> process-narrative
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_BUILD_KIT_v1.0.zip` -- reference-only -> no mathematical content
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_BUILD_SPEC_v1.0.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_CONTRACTS_v1.0.json` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md` -- included -> further-results (elliptic-periods)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_landen.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/pathfinder_m1_scout.py` -- reference-only -> no mathematical content
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/periods.py` -- included -> E-0052
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem.py` -- included -> E-0048, E-0051
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem_v1_1.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_native_relative_period_route.py` -- included -> E-0054

## C09

- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/BRIEF.md` -- included -> further-results (constraint-surface-curvature)
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE.md` -- included -> E-0048, E-0055
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE_STAGE_A.md` -- excluded -> duplicate-of:cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_A_COMPLETE.md
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CORRECTION_2026-07-06_channel_normalization.md` -- included -> E-0056
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CORRECTION_2026-07-06_fabricated_stop_condition.md` -- excluded -> process-narrative
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/OPEN_B1_RESOLVED.md` -- included -> E-0057
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/PREREG.md` -- reference-only -> no mathematical content
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_A_COMPLETE.md` -- included -> E-0058
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_B_VERDICT.md` -- excluded -> duplicate-of:cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE.md
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/SYMBOLIC_PROOF_HANDOFF.md` -- included -> further-results (higher-cohn-vossen)
- `cella:research/campaigns/CODEX_HANDOFF_PATHFINDER_BUILD.md` -- excluded -> no-math-content
- `cella:research/campaigns/G02_two_species_account/BRIEF.md` -- included -> further-results (exact-certified-algebra)
- `cella:research/campaigns/G02_two_species_account/stage_0/RC2_NORMAL_FORM_NOTE.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G02_two_species_account/stage_0/RC3_HOLONOMY_NOTE.md` -- included -> E-0087
- `cella:research/campaigns/G02_two_species_account/stage_a/PREREG.md` -- included -> further-results (exact-certified-algebra)
- `cella:research/campaigns/G02_two_species_account/stage_a/STAGE_A_CLOSE.md` -- included -> E-0088
- `cella:research/campaigns/G02_two_species_account/stage_a/battery_stage_a.py` -- included -> E-0088
- `cella:research/campaigns/G02_two_species_account/stage_b/PREREG.md` -- included -> further-results (exact-certified-algebra)
- `cella:research/campaigns/G02_two_species_account/stage_b/STAGE_B_CLOSE.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G02_two_species_account/stage_b/battery_stage_b.py` -- included -> E-0094
- `cella:research/campaigns/G02_two_species_account/stage_c/PREREG.md` -- included -> further-results (exact-certified-algebra)
- `cella:research/campaigns/G02_two_species_account/stage_c/STAGE_C_CLOSE.md` -- included -> E-0093, E-0094
- `cella:research/campaigns/G02_two_species_account/stage_c/battery_stage_c.py` -- included -> E-0093

## C10

- `cella:research/campaigns/CV_curvature_valence.zip` -- reference-only -> duplicate-of:cella:research/campaigns/CV_curvature_valence/README.md
- `cella:research/campaigns/CV_curvature_valence/CLAIMS.md` -- excluded -> no-math-content
- `cella:research/campaigns/CV_curvature_valence/CV_HANDOFF_2026-07-09.md` -- included -> E-0032
- `cella:research/campaigns/CV_curvature_valence/LOG.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/CV_curvature_valence/README.md` -- excluded -> process-narrative
- `cella:research/campaigns/CV_curvature_valence/sweeps/README.md` -- reference-only -> external-reference
- `cella:research/campaigns/CV_curvature_valence/verify/cv_e1_lame_formula.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/CV_curvature_valence/verify/cv_e2_canonical_gauge.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G10_jets_carrier/BRIEF.md` -- included -> E-0015
- `cella:research/campaigns/G10_jets_carrier/PREREG.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G11_invariant_tower/BRIEF.md` -- included -> E-0009
- `cella:research/campaigns/G11_invariant_tower/PREREG.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G12_sensor_set/BRIEF.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G12_sensor_set/CLOSE.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G12_sensor_set/PREREG.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G12_sensor_set/stage_0/RC6_NUMERATOR_TOWER_NOTE.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G12_sensor_set/stage_0/RC7_SHAPE_MOMENT_NOTE.md` -- included -> E-0024
- `cella:research/campaigns/G12_sensor_set/stage_0/RC8_LOCALIZATION_NOTE.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G12_sensor_set/stage_a/NORMALIZATION.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G12_sensor_set/stage_a/REFERENCE_VALUES.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/G12_sensor_set/stage_a/normalization_pin.py` -- included -> E-0010
- `cella:research/campaigns/G12_sensor_set/stage_a/reference_values.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/LEAD7_dbp_metric/BRIEF.md` -- included -> further-results (thermodynamic-curvature-metrics)
- `cella:research/campaigns/PFC_local_calculus/BRIEF.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:research/campaigns/PFC_local_calculus/PREREG_PFC4_corner.md` -- included -> further-results (local-curvature-valuation)

## C11

- `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md` -- included -> E-0060, E-0066
- `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md` -- included -> E-0064, E-0065
- `cella:docs/files/AUDIT_REPORT_R6_R7_GENERIC_DESCENT.md` -- included -> further-results (galois-mass-inversion, kummer-wreath-covers, thermodynamic-curvature-metrics)
- `cella:docs/files/Archive.zip` -- reference-only -> external-reference
- `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.0.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.pdf` -- reference-only -> duplicate-of:cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex
- `cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex` -- included -> further-results (constraint-surface-curvature)
- `cella:docs/files/DEGREE_20_CROWN_CERTIFICATE_REPORT_2026-07-10.md` -- included -> E-0072, E-0077
- `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1.1.md` -- included -> E-0059, E-0061, E-0065
- `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_3.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_6.md` -- included -> further-results (galois-mass-inversion)
- `cella:docs/files/GALOIS_K_ELLIPSE_STRATEGIC_DIRECTION_MEMO_2026-07-10.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md` -- included -> E-0060
- `cella:docs/files/K5_GALOIS_GROUP_CERTIFICATE_REPORT_2026-07-10.md` -- included -> E-0068
- `cella:docs/files/KUMMER_MODULE_WREATH_LIFT_THEOREM_2026-07-10.md` -- included -> E-0070, E-0071
- `cella:docs/files/LANDEN_TYPE_THEOREM_SOURCE.md` -- included -> further-results (elliptic-periods)
- `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md` -- included -> further-results (constraint-surface-curvature)
- `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md` -- included -> E-0030, E-0033
- `cella:docs/files/LOG_ENTRY_DRAFT_PRED006_precision_flow_tuple.md` -- included -> E-0086

## C12

- `cella:docs/files/LOG_ENTRY_DRAFT_R5_total_reality.md` -- excluded -> duplicate-of:cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md
- `cella:docs/files/LOG_ENTRY_DRAFT_R6_R7_generic_descent.md` -- excluded -> duplicate-of:cella:docs/files/LOG_ENTRY_R6_R7_generic_descent_v2.md
- `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md` -- included -> E-0064
- `cella:docs/files/LOG_ENTRY_R6_R7_generic_descent_v2.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/files/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/files/MACAULAY2_REALIZATION_POSET_WORKFLOW_2026-07-10.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER.md` -- excluded -> process-narrative
- `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_2.md` -- excluded -> process-narrative
- `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md` -- excluded -> process-narrative
- `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_5.md` -- excluded -> process-narrative
- `cella:docs/files/R9_STATIC_CLOSURE_OPENING_DERIVATION_2026-07-10.md` -- included -> E-0072
- `cella:docs/files/RESEARCH_LOG.md` -- excluded -> process-narrative
- `cella:docs/files/ROTATING_KUMMER_RANK_JUMP_LEMMA_REPORT_2026-07-10.md` -- included -> E-0073, E-0074
- `cella:docs/files/ROTATING_THREE_CHANNEL_WREATH_CLOSURE_2026-07-10.md` -- included -> E-0073
- `cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v0_1_2026-07-10.md` -- excluded -> duplicate-of:cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v1_1_2026-07-11.md
- `cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v1_1_2026-07-11.md` -- included -> E-0071, E-0075
- `cella:docs/files/allk_certificates_output.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/files/allk_results.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/files/files.zip` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/files/galois_horizon_cover_v0_2.tex` -- included -> E-0061, E-0063, E-0067
- `cella:docs/files/horizon_wreath_inertia_model.m2` -- included -> E-0076
- `cella:docs/files/k5_N5_pointA.txt` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:docs/files/k5_certificate_output.txt` -- included -> E-0068
- `cella:docs/files/lead7_kn_n3_dbp_metric_v2.pdf` -- included -> E-0036, E-0040
- `cella:docs/files/mathematics_first_curvature_valuation_plan.md` -- included -> further-results (constraint-surface-curvature)
- `cella:docs/files/prior_art_report.txt` -- excluded -> process-narrative

## C13

- `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md` -- included -> E-0007
- `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constant_Summary.pdf` -- included -> further-results (elliptic-periods)
- `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md` -- included -> E-0053
- `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md` -- included -> further-results (local-curvature-valuation)
- `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md` -- included -> further-results (local-curvature-valuation)
- `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md` -- included -> E-0019
- `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex` -- included -> E-0013, E-0014
- `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex` -- included -> E-0059, E-0062, E-0063, E-0067, E-0070
- `cella:archive/Reference_Material/papers/current/gtd_vs_dbp.pdf` -- included -> E-0041, E-0043
- `cella:archive/Reference_Material/papers/current/role_channel_anisotropy.pdf` -- included -> E-0017, E-0018, E-0043
- `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex` -- included -> E-0078, E-0079, E-0080
- `cella:archive/Reference_Material/papers/current/self_glue_monodromy.txt` -- reference-only -> duplicate-of:cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex

## C14

- `cella:archive/Reference_Material/README.md` -- excluded -> process-narrative
- `cella:archive/Reference_Material/framework_design/Cella_Kernal_design.txt` -- excluded -> process-narrative
- `cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md` -- included -> E-0092
- `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md` -- excluded -> duplicate-of:cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex
- `cella:archive/Reference_Material/papers/current.zip` -- reference-only -> no-math-content
- `cella:archive/Reference_Material/papers/current (1).zip` -- reference-only -> no-math-content
- `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex` -- included -> E-0089, E-0090, E-0091

## C15

- `cella:archive/Reference_Material/archive/old_program_sources/30_GLOSSARY_DISAMBIGUATION.md` -- excluded -> process-narrative
- `cella:archive/Reference_Material/archive/old_program_sources/THE_ENGINE_CLAIM_LEDGER.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/constant_hunt_bytecode/__init__.cpython-314.pyc` -- excluded -> no-math-content
- `cella:archive/Reference_Material/archive/old_program_sources/constant_hunt_bytecode/alt_scalar.cpython-314.pyc` -- reference-only -> no-math-content
- `cella:archive/Reference_Material/archive/old_program_sources/constant_hunt_bytecode/dbp_total_curvature.cpython-314.pyc` -- reference-only -> no-math-content
- `cella:archive/Reference_Material/archive/old_program_sources/constant_hunt_bytecode/run_constant_hunt.cpython-314.pyc` -- reference-only -> no-math-content
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/dbp_carrier.py` -- included -> further-results (coupling-representation-theory)
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/harness.py` -- reference-only -> no-math-content
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/mutation_check.py` -- included -> further-results (coupling-representation-theory)
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/rep_utils.py` -- included -> E-0027
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/stage0_regression.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/stageA_sym_wedge_split.py` -- included -> E-0022
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/CL_ENG2_FAULT_SEMANTICS.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_BPRIME.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_DRAFT.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_ENG2.md` -- trivial-only -> manifest only, no page presence
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_v2.md` -- included -> further-results (coupling-representation-theory)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md` -- included -> E-0026
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/STAGE_BPRIME_REPORT.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/STAGE_B_REPORT.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/bprime_battery.py` -- included -> further-results (coupling-representation-theory)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/bprime_verdicts.json` -- reference-only -> no mathematical content
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/eng2_battery.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/fixtures_bprime.json` -- reference-only -> no mathematical content
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/fixtures_eng2.json` -- reference-only -> no mathematical content
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/fixtures_stageB.json` -- reference-only -> no mathematical content
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/freeze_pins.sha256` -- reference-only -> no-math-content
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/freeze_pins_bprime.sha256` -- reference-only -> no-math-content
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/freeze_pins_eng2.sha256` -- reference-only -> no-math-content
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/prediction_verdicts.json` -- reference-only -> no mathematical content
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/shadow_law_verify.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/stageB_battery.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/gauge_channel_transport_probe.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/BRIEF_v1_DRAFT.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/CLAIM_LEDGER.md` -- included -> further-results (coupling-representation-theory)
- `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/PROOF_CL_F1.md` -- included -> E-0027
- `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/WALL_VERDICT.md` -- included -> further-results (coupling-representation-theory)
- `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/WITNESS_PREDECL.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/theorem_8_1_curvature_orbit_probe.py` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/archive/old_program_sources/theorem_8_1_role_jet_probe.py` -- included -> E-0013
- `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md` -- included -> E-0022, E-0025
- `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v2 .md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v3.md` -- trivial-only -> manifest only, no page presence
- `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md` -- included -> E-0023, E-0025, E-0046, E-0047

## C16

- `cella:archive/Reference_Material/archive/older_versions/DBP STANDING RESULTS.md` -- included -> E-0024, E-0047
- `cella:archive/Reference_Material/archive/older_versions/DBP_RnD_Directions_Exact_Role_Channel_Geometry.md` -- reference-only -> process-narrative
- `cella:archive/Reference_Material/archive/older_versions/LEAD7_Candidate_D_Output_Channel_Norm_Inverse_Metric.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` -- included -> further-results (coupling-representation-theory, elliptic-periods)
- `cella:archive/Reference_Material/archive/older_versions/stage3_report_v2.json` -- included -> further-results (elliptic-periods)
- `cella:archive/Reference_Material/archive/older_versions/stage_3_certification_script_v2.py` -- included -> further-results (elliptic-periods)
- `cella:archive/Reference_Material/campaign_outputs/precision_flow/CAMPAIGN_REPORT-1.md` -- excluded -> process-narrative
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/EXCEPTIONAL_LOCUS_REPORT.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/FAITHFULNESS_SEARCH_REPORT.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/GAUGE_INVARIANCE_REPORT.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/GAUGE_NORMAL_FORM_PROOF.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/INJECTIVITY_IDEAL_REPORT.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/MUTATION_REPORT.md` -- included -> further-results (exact-certified-algebra)
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/RAW_CHART_ROLECHSPEC_REPORT.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/SELF_GLUE_STRESS_REPORT.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/SYMBOLIC_ROLECHSPEC_FORMULAS.md` -- included -> further-results (coupling-representation-theory)
- `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/CENSUS.md` -- included -> further-results (kummer-wreath-covers)
- `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/FIXTURES.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/SCHEMA.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/CLAIM_LEDGER.md` -- included -> E-0028
- `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md` -- reference-only -> process-narrative
- `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md` -- included -> E-0026
- `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/scripts/dual_constant_comp.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/scripts/stage3_report_corrected.json` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/scripts/stage_3_certification_script_corrected.py` -- included -> content merged into canonical claim (dedup/superseded); see subject curation

## C17

- `cella:archive/Reference_Material/Theorems and Papers Library/00_MASTER_INDEX.md` -- reference-only -> process-narrative
- `cella:archive/Reference_Material/Theorems and Papers Library/Audit Report Mean Curvature Decomposition.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md` -- included -> E-0011
- `cella:archive/Reference_Material/Theorems and Papers Library/Supporting_Documents/README.md` -- excluded -> no-math-content
- `cella:archive/Reference_Material/Theorems and Papers Library/Supporting_Documents/geometric_taxonomy_of_distortion.html` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/Theorems and Papers Library/Supporting_Documents/lloyd_recursive_report.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/CWRU_Empirical_Validation/README.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md` -- included -> E-0004
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md` -- included -> E-0005
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/README.md` -- included -> E-0001
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md` -- included -> E-0001
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/geometric_fault_localization_paperREV1-2.docx` -- included -> E-0012
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T4_Gradient_Irreducibility/Gradient_Irreducibility.md` -- included -> E-0002
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md` -- included -> E-0003
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/README.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.pdf` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.pdf.march_build_20260615_191620.bak` -- excluded -> duplicate-of:cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.pdf
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex` -- included -> E-0020
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex.pre_dichotomy_20260615_191620.bak` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1_proof.py` -- included -> E-0020
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1_proof.py.pre_dichotomy_20260615_191620.bak` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md` -- included -> further-results (local-curvature-valuation)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/gr_verification.py` -- included -> E-0011
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md` -- included -> further-results (local-curvature-valuation)
- `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/Theorems and Papers Library/coupling_native_KG_hypothesis.md` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/Theorems and Papers Library/decomposition_integration_report.md` -- excluded -> duplicate-of:cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md
- `cella:archive/Reference_Material/Theorems and Papers Library/self_glue_monodromy.tex` -- included -> E-0079

## C18

- `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf` -- included -> E-0021
- `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf` -- included -> further-results (constraint-surface-curvature)
- `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` -- included -> E-0012
- `cella:archive/Reference_Material/Theorems and Papers Library/Patents/README.md` -- excluded -> no-math-content
- `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx` -- reference-only -> duplicate-of:cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf
- `cella:archive/Reference_Material/Theorems and Papers Library/files.zip` -- reference-only -> duplicate-of:cella:archive/Reference_Material/Theorems and Papers Library/files/
- `cella:archive/Reference_Material/Theorems and Papers Library/files/dbp_orbit_calculus.pdf` -- included -> E-0004
- `cella:archive/Reference_Material/Theorems and Papers Library/files/dbp_orbit_calculus.tex` -- reference-only -> duplicate-of:cella:archive/Reference_Material/Theorems and Papers Library/files/dbp_orbit_calculus.pdf
- `cella:archive/Reference_Material/Theorems and Papers Library/files/gtd_vs_dbp.pdf` -- included -> further-results (thermodynamic-curvature-metrics)
- `cella:archive/Reference_Material/Theorems and Papers Library/files/role_channel_anisotropy.pdf` -- included -> content merged into canonical claim (dedup/superseded); see subject curation
- `cella:archive/Reference_Material/Theorems and Papers Library/files/self_glue_monodromy.pdf` -- included -> E-0078
- `cella:archive/Reference_Material/Theorems and Papers Library/isotropy_locus_map.png` -- excluded -> no-math-content
- `cella:archive/Reference_Material/Theorems and Papers Library/self_glue_monodromy.pdf` -- reference-only -> duplicate-of:cella:archive/Reference_Material/Theorems and Papers Library/files/self_glue_monodromy.pdf
