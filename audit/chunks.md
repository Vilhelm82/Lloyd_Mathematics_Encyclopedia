# Phase 0 Corpus Chunk Partition

This partitions every in-scope file of the Cella Framework corpus (per the encyclopedia build's
Global Constraints scope) into balanced chunks for Phase 1 extraction.

## Scope enumeration -- corrected for untracked files

The plan's Task 3 Step 1 command enumerates only **git-tracked** files:

```
cd "/home/wlloyd/Cella Framework"
git ls-files research docs/files docs/m2_out_2026-07-10 docs/architecture docs/pathfinder archive/pre-canon archive/Reference_Material > /tmp/enc_inscope.txt
wc -l /tmp/enc_inscope.txt   # 290 files
```

That undercounts the actual corpus: `git status --porcelain -uall` on the Cella repo shows 59
**untracked** files sitting inside the same in-scope directories -- most of them a substantial,
previously-uncounted subtree, `archive/Reference_Material/Theorems and Papers Library/` (50
files: patents, three tiers of theorem write-ups, supporting documents), plus 7 more untracked
files scattered in `docs/files/` and `archive/Reference_Material/{framework_design,papers}/`.
These are the maintainer's own work sitting in an in-scope directory (Global Constraints: all of
`archive/Reference_Material` is in-scope), so per-maintainer direction they are included in this
partition rather than silently dropped because of git-tracking status. Excluded: 2 files under
`research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/__pycache__/` -- compiled-bytecode
cache the repo's own `.gitignore` marks as "transient junk", redundant with the tracked `.py`
source already in scope.

```
cd "/home/wlloyd/Cella Framework"
find research docs/files docs/m2_out_2026-07-10 docs/architecture docs/pathfinder archive/pre-canon archive/Reference_Material -type f -not -path '*__pycache__*' | sort > /tmp/enc_inscope.txt
wc -l /tmp/enc_inscope.txt   # 347 files  (290 git-tracked + 57 untracked-in-scope)
```

**Total in-scope files: 347. Total content volume: 9,103,178 bytes.**
(290 originally git-tracked + 50 files under `Theorems and Papers Library/` + 7 other untracked
files: `framework_design/HISTORICAL_RECORD.md`, the standalone `transfer_function_exponent_family`
paper (.md + .tex), and 4 docs/files theorem-source markdown files.)

## Partition method

Files were grouped by area/subdirectory for reading coherence, then balanced by content volume
(byte size, as a proxy for text volume -- large `.md`/`.tex`/`.txt` files weigh more than tiny
`.json`/`.pyc` files) rather than by raw file count. `archive/Reference_Material` (including the
newly-counted `Theorems and Papers Library` subtree) is chunked by its own subdirectories like
any other area -- it is in-scope maintainer work, not external reference (see Global
Constraints). This yields 18 chunks (above the plan's 14-16 guidance, proportionate to the 20%
larger corpus once untracked files are included).

Several chunks are size-outliers for legitimate reasons and read lighter than their byte count
suggests: **C04** and **C11/C12** each carry one or two large PDFs of real papers (still read as
text); **C14** carries two multi-hundred-KB zip archives handled as list-contents-only; **C18**
is almost entirely binary (patents as PDF/docx, a `files.zip`, a PNG figure, and PDF/tex
duplicates of papers already read in full in C13) -- its 2.15 MB nominal size covers a fraction
of that in actual reading effort. Binary/PDF/zip/image/backup files each carry a per-file
handling note; likely duplicate sets carry a cross-reference note (non-binding -- Phase 1
extraction makes the final `duplicate_of` call per the finding-record schema).

| chunk | area | files | bytes |
|---|---|---:|---:|
| C01 | Pre-canon leads & Pathfinder build spec | 9 | 66,041 |
| C02 | Cella architecture specifications | 5 | 233,957 |
| C03 | Macaulay2 realization-poset run logs (Kummer wreath-lift theorem) | 18 | 86,370 |
| C04 | Formal papers (LEAD7 DBP metric, PFC normal forms) + period derivations | 9 | 649,048 |
| C05 | ARITH-I (higher Cohn-Vossen) stage reports | 14 | 88,944 |
| C06 | LEAD/RC/PFC research briefs and reports (non-ARITH-I) | 11 | 146,266 |
| C07 | Verification scripts (LEAD7, PFC, CV, recert batteries) | 26 | 239,087 |
| C08 | DBP native relative period evaluator campaign | 17 | 180,224 |
| C09 | ARITH-I and G02 two-species-account campaigns | 23 | 137,555 |
| C10 | G10/G11/G12 + CV curvature-valence + LEAD7/PFC campaign briefs | 25 | 123,818 |
| C11 | docs/files: certificates, audits, DBP spine draft, Landen/curvature theorem sources (A-L) | 20 | 762,278 |
| C12 | docs/files: LEAD7 metric, emergence ledgers, wreath/rotating reports (L-Z) | 26 | 745,259 |
| C13 | Reference Material: current papers (DBP curvature, role-channel, self-glue) | 17 | 711,637 |
| C14 | Reference Material: archival zips, root README, kernel design + historical record, standalone transfer-function paper | 7 | 1,132,695 |
| C15 | Reference Material: archived program sources (calc logs, eng2 fault semantics, involution evals, shape witness, bytecode) | 44 | 613,356 |
| C16 | Reference Material: campaign outputs, reference-state standing results, older versions, scripts | 26 | 360,400 |
| C17 | Reference Material / Theorems and Papers Library: root papers + Tier 1/2/3 theorem write-ups + supporting docs | 37 | 673,011 |
| C18 | Reference Material / Theorems and Papers Library: patents, PDF/zip paper duplicates, figure image | 13 | 2,153,232 |
| **total** | | **347** | **9,103,178** |

---

## C01 -- Pre-canon leads & Pathfinder build spec

9 files, 66,041 bytes.

- `cella:archive/pre-canon/E_ATOM_DERIVATION.md` (4,254 B)
- `cella:archive/pre-canon/LEADS.md` (22,295 B)
- `cella:archive/pre-canon/LEVER_AUDIT.md` (7,525 B)
- `cella:archive/pre-canon/README.md` (840 B)
- `cella:docs/pathfinder/BUILD_REPORT_2026-07-12.md` (9,488 B)
- `cella:docs/pathfinder/BUILD_SPEC.md` (5,649 B)
- `cella:docs/pathfinder/GAP_LEDGER.md` (3,732 B)
- `cella:docs/pathfinder/OWNERSHIP_MAP.md` (8,047 B)
- `cella:docs/pathfinder/REMAINING_ROUTE_FAMILY_TICKETS.md` (4,211 B)

## C02 -- Cella architecture specifications

5 files, 233,957 bytes.

- `cella:docs/architecture/CELLA_ARCHITECTURE_v1.3.md` (96,436 B)
- `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1.0.md` (54,345 B)
- `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2_DELTA.md` (28,860 B)
- `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r1_DELTA.md` (18,019 B)
- `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r_DELTA.md` (36,297 B)

## C03 -- Macaulay2 realization-poset run logs (Kummer wreath-lift theorem)

18 files, 86,370 bytes.

- `cella:docs/m2_out_2026-07-10/REALIZATION_POSET_RUN_REPORT_2026-07-10.md` (7,047 B)
- `cella:docs/m2_out_2026-07-10/stage.zip` (12,334 B) -- **zip -> list-contents only unless a member is uniquely cited elsewhere**
- `cella:docs/m2_out_2026-07-10/stage1_load_quintic.m2` (565 B)
- `cella:docs/m2_out_2026-07-10/stage1_load_quintic.out.txt` (51,365 B)
- `cella:docs/m2_out_2026-07-10/stage2_contact_walls.m2` (763 B)
- `cella:docs/m2_out_2026-07-10/stage2_contact_walls.out.txt` (752 B)
- `cella:docs/m2_out_2026-07-10/stage3_IZ_decomp.m2` (778 B)
- `cella:docs/m2_out_2026-07-10/stage3_IZ_decomp.out.txt` (689 B)
- `cella:docs/m2_out_2026-07-10/stage3b_IZ_slice_decomp.m2` (626 B)
- `cella:docs/m2_out_2026-07-10/stage3b_IZ_slice_decomp.out.txt` (551 B)
- `cella:docs/m2_out_2026-07-10/stage4_table.m2` (816 B)
- `cella:docs/m2_out_2026-07-10/stage4_table.out.txt` (1,137 B)
- `cella:docs/m2_out_2026-07-10/stage4b_minprimes.m2` (609 B)
- `cella:docs/m2_out_2026-07-10/stage4b_minprimes.out.txt` (864 B)
- `cella:docs/m2_out_2026-07-10/stage5_slice.m2` (1,324 B)
- `cella:docs/m2_out_2026-07-10/stage5_slice.out.txt` (2,829 B)
- `cella:docs/m2_out_2026-07-10/stage6_collision.m2` (1,392 B)
- `cella:docs/m2_out_2026-07-10/stage6_collision.out.txt` (1,929 B)

## C04 -- Formal papers (LEAD7 DBP metric, PFC normal forms) + period derivations

9 files, 649,048 bytes.

- `cella:research/derivations/README.md` (702 B)
- `cella:research/derivations/legendre_native.py` (10,733 B)
- `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` (12,476 B)
- `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md` (13,495 B)
- `cella:research/paper/Theorems/verify_dbp_landen_trace_theorem_v1_1.py` (7,294 B)
- `cella:research/paper/lead7_kn_n3_dbp_metric.pdf` (333,448 B) -- **pdf -> read text (extract/transcribe body text for content)**
- `cella:research/paper/lead7_kn_n3_dbp_metric.tex` (41,326 B)
- `cella:research/paper/pfc_normal_forms.pdf` (219,073 B) -- **pdf -> read text (extract/transcribe body text for content)**
- `cella:research/paper/pfc_normal_forms.tex` (10,501 B)

## C05 -- ARITH-I (higher Cohn-Vossen) stage reports

14 files, 88,944 bytes.

- `cella:research/reports/arithmetic_track/ADDENDUM_2026-07-06_reduction.md` (3,502 B)
- `cella:research/reports/arithmetic_track/ARITH_I_STAGE_A_SESSION1.md` (5,381 B)
- `cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION1.md` (4,835 B)
- `cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION2.md` (3,777 B)
- `cella:research/reports/arithmetic_track/DUAL_CONSTANT_CLOSEOFF.md` (5,567 B)
- `cella:research/reports/arithmetic_track/arith_i_stageA.py` (8,913 B)
- `cella:research/reports/arithmetic_track/arith_i_stageA_family.py` (6,328 B)
- `cella:research/reports/arithmetic_track/arith_i_stageA_s2.py` (7,462 B)
- `cella:research/reports/arithmetic_track/arith_i_stageB_proof.py` (6,084 B)
- `cella:research/reports/arithmetic_track/arith_i_stageB_s1.py` (7,272 B)
- `cella:research/reports/arithmetic_track/arith_i_stageB_s2.py` (6,057 B)
- `cella:research/reports/arithmetic_track/arith_i_stageB_verdict.py` (6,613 B)
- `cella:research/reports/arithmetic_track/stage3_certification_v2.py` (11,087 B)
- `cella:research/reports/arithmetic_track/stage3_report_v2.json` (6,066 B)

## C06 -- LEAD/RC/PFC research briefs and reports (non-ARITH-I)

11 files, 146,266 bytes.

- `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md` (23,262 B)
- `cella:research/reports/LEAD7_masscharge_zeros_theorem.md` (6,526 B)
- `cella:research/reports/LEAD7_pole_orders.md` (3,233 B)
- `cella:research/reports/LEAD7_pullback_probe.md` (2,915 B)
- `cella:research/reports/LEAD7_retrodiction_n3.md` (13,996 B)
- `cella:research/reports/LEAD7_test2_candD_n3.md` (6,010 B)
- `cella:research/reports/LEAD7_test3_candF_n3.md` (7,709 B)
- `cella:research/reports/RC5_SCOPING.md` (5,335 B)
- `cella:research/reports/REVIEW_Exact_Role_Channel_Geometry.md` (6,812 B)
- `cella:research/reports/neutral_sweep/latest-report.json` (21,817 B)
- `cella:research/reports/pathfinder_hostile/mvp-report.json` (48,651 B)

## C07 -- Verification scripts (LEAD7, PFC, CV, recert batteries)

26 files, 239,087 bytes.

- `cella:research/verification/arith_i_open_pins.py` (6,269 B)
- `cella:research/verification/cv_e1_lame_formula.py` (3,502 B)
- `cella:research/verification/cv_e2_canonical_gauge.py` (5,958 B)
- `cella:research/verification/lead7_test10_reflection_lemma.py` (5,338 B)
- `cella:research/verification/lead7_test1_candD_n2.py` (7,310 B)
- `cella:research/verification/lead7_test2_candD_n3.py` (10,829 B)
- `cella:research/verification/lead7_test3_candF_n3.py` (11,605 B)
- `cella:research/verification/lead7_test4_masscharge_zeros.py` (12,904 B)
- `cella:research/verification/lead7_test5_pole_orders_n3.py` (6,750 B)
- `cella:research/verification/lead7_test6_pole_coeffs_n3.py` (9,929 B)
- `cella:research/verification/lead7_test7_extremal_coeff_n3.py` (11,876 B)
- `cella:research/verification/lead7_test8_extremal_gate.py` (6,806 B)
- `cella:research/verification/lead7_test8_extremal_gate_graphnorm.py` (22,221 B)
- `cella:research/verification/lead7_test8_extremal_gate_replacement.py` (21,532 B)
- `cella:research/verification/lead7_test9_corner.py` (12,850 B)
- `cella:research/verification/pfc_test1_local_normal_forms.py` (8,007 B)
- `cella:research/verification/pfc_test2_corner_valuation.py` (10,517 B)
- `cella:research/verification/pfc_test3_vertex_rule.py` (9,436 B)
- `cella:research/verification/recert_gtd_dbp_n2.py` (6,650 B)
- `cella:research/verification/recert_holonomy.py` (7,016 B)
- `cella:research/verification/recert_localization.py` (4,367 B)
- `cella:research/verification/recert_normal_form.py` (5,504 B)
- `cella:research/verification/recert_numerator_tower.py` (8,157 B)
- `cella:research/verification/recert_role_channels.py` (8,578 B)
- `cella:research/verification/recert_shape_moment.py` (8,118 B)
- `cella:research/verification/recert_transport_law.py` (7,058 B)

## C08 -- DBP native relative period evaluator campaign

17 files, 180,224 bytes.

- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/16-DBP_Curvature_Constants_Corrected_Formulation.md` (12,486 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/CODEX_HANDOFF_BUILD_DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR.md` (8,034 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md` (13,696 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_EVALUATOR_RELEASE_REPORT_v1.0.json` (10,018 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_EVALUATOR_RELEASE_REPORT_v1.0.md` (8,282 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_BUILD_KIT_MANIFEST_v1.0.md` (2,993 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_BUILD_KIT_v1.0.zip` (43,618 B) -- **zip -> list-contents only unless a member is uniquely cited elsewhere**
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_BUILD_SPEC_v1.0.md` (14,187 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_CONTRACTS_v1.0.json` (7,096 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md` (8,482 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md` (5,287 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_landen.txt` (3,130 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/pathfinder_m1_scout.py` (3,738 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/periods.py` (11,714 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem.py` (15,896 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem_v1_1.py` (7,294 B)
- `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_native_relative_period_route.py` (4,273 B)

## C09 -- ARITH-I and G02 two-species-account campaigns

23 files, 137,555 bytes.

- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/BRIEF.md` (7,227 B)
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE.md` (3,927 B)
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE_STAGE_A.md` (5,819 B)
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CORRECTION_2026-07-06_channel_normalization.md` (4,293 B)
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CORRECTION_2026-07-06_fabricated_stop_condition.md` (3,259 B)
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/OPEN_B1_RESOLVED.md` (7,705 B)
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/PREREG.md` (7,413 B)
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_A_COMPLETE.md` (4,250 B)
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_B_VERDICT.md` (5,375 B)
- `cella:research/campaigns/ARITH_I_higher_cohn_vossen/SYMBOLIC_PROOF_HANDOFF.md` (7,193 B)
- `cella:research/campaigns/CODEX_HANDOFF_PATHFINDER_BUILD.md` (22,559 B)
- `cella:research/campaigns/G02_two_species_account/BRIEF.md` (7,019 B)
- `cella:research/campaigns/G02_two_species_account/stage_0/RC2_NORMAL_FORM_NOTE.md` (2,715 B)
- `cella:research/campaigns/G02_two_species_account/stage_0/RC3_HOLONOMY_NOTE.md` (2,237 B)
- `cella:research/campaigns/G02_two_species_account/stage_a/PREREG.md` (3,453 B)
- `cella:research/campaigns/G02_two_species_account/stage_a/STAGE_A_CLOSE.md` (2,555 B)
- `cella:research/campaigns/G02_two_species_account/stage_a/battery_stage_a.py` (8,118 B)
- `cella:research/campaigns/G02_two_species_account/stage_b/PREREG.md` (3,819 B)
- `cella:research/campaigns/G02_two_species_account/stage_b/STAGE_B_CLOSE.md` (2,487 B)
- `cella:research/campaigns/G02_two_species_account/stage_b/battery_stage_b.py` (7,950 B)
- `cella:research/campaigns/G02_two_species_account/stage_c/PREREG.md` (4,488 B)
- `cella:research/campaigns/G02_two_species_account/stage_c/STAGE_C_CLOSE.md` (3,636 B)
- `cella:research/campaigns/G02_two_species_account/stage_c/battery_stage_c.py` (10,058 B)

## C10 -- G10/G11/G12 + CV curvature-valence + LEAD7/PFC campaign briefs

25 files, 123,818 bytes.

- `cella:research/campaigns/CV_curvature_valence.zip` (12,215 B) -- **zip -> list-contents only unless a member is uniquely cited elsewhere**
- `cella:research/campaigns/CV_curvature_valence/CLAIMS.md` (178 B)
- `cella:research/campaigns/CV_curvature_valence/CV_HANDOFF_2026-07-09.md` (4,778 B)
- `cella:research/campaigns/CV_curvature_valence/LOG.md` (3,420 B)
- `cella:research/campaigns/CV_curvature_valence/README.md` (2,766 B)
- `cella:research/campaigns/CV_curvature_valence/sweeps/README.md` (1,352 B)
- `cella:research/campaigns/CV_curvature_valence/verify/cv_e1_lame_formula.py` (3,502 B)
- `cella:research/campaigns/CV_curvature_valence/verify/cv_e2_canonical_gauge.py` (5,958 B)
- `cella:research/campaigns/G10_jets_carrier/BRIEF.md` (4,538 B)
- `cella:research/campaigns/G10_jets_carrier/PREREG.md` (5,729 B)
- `cella:research/campaigns/G11_invariant_tower/BRIEF.md` (2,890 B)
- `cella:research/campaigns/G11_invariant_tower/PREREG.md` (5,476 B)
- `cella:research/campaigns/G12_sensor_set/BRIEF.md` (11,424 B)
- `cella:research/campaigns/G12_sensor_set/CLOSE.md` (3,047 B)
- `cella:research/campaigns/G12_sensor_set/PREREG.md` (3,028 B)
- `cella:research/campaigns/G12_sensor_set/stage_0/RC6_NUMERATOR_TOWER_NOTE.md` (4,266 B)
- `cella:research/campaigns/G12_sensor_set/stage_0/RC7_SHAPE_MOMENT_NOTE.md` (3,310 B)
- `cella:research/campaigns/G12_sensor_set/stage_0/RC8_LOCALIZATION_NOTE.md` (1,994 B)
- `cella:research/campaigns/G12_sensor_set/stage_a/NORMALIZATION.md` (2,588 B)
- `cella:research/campaigns/G12_sensor_set/stage_a/REFERENCE_VALUES.md` (4,251 B)
- `cella:research/campaigns/G12_sensor_set/stage_a/normalization_pin.py` (5,387 B)
- `cella:research/campaigns/G12_sensor_set/stage_a/reference_values.py` (4,430 B)
- `cella:research/campaigns/LEAD7_dbp_metric/BRIEF.md` (16,833 B)
- `cella:research/campaigns/PFC_local_calculus/BRIEF.md` (6,340 B)
- `cella:research/campaigns/PFC_local_calculus/PREREG_PFC4_corner.md` (4,118 B)

## C11 -- docs/files: certificates, audits, DBP spine draft, Landen/curvature theorem sources (A-L)

20 files, 762,278 bytes.

- `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md` (16,010 B)
- `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md` (26,949 B)
- `cella:docs/files/AUDIT_REPORT_R6_R7_GENERIC_DESCENT.md` (12,610 B)
- `cella:docs/files/Archive.zip` (83,388 B) -- **zip -> list-contents only unless a member is uniquely cited elsewhere**
- `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.0.md` (18,593 B)
- `cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.pdf` (292,089 B) -- **pdf -> read text (extract/transcribe body text for content)**
- `cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex` (38,274 B)
- `cella:docs/files/DEGREE_20_CROWN_CERTIFICATE_REPORT_2026-07-10.md` (11,247 B)
- `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1.1.md` (27,882 B)
- `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_3.md` (47,281 B)
- `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md` (62,192 B)
- `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_6.md` (13,261 B)
- `cella:docs/files/GALOIS_K_ELLIPSE_STRATEGIC_DIRECTION_MEMO_2026-07-10.md` (17,761 B)
- `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md` (8,183 B)
- `cella:docs/files/K5_GALOIS_GROUP_CERTIFICATE_REPORT_2026-07-10.md` (7,565 B)
- `cella:docs/files/KUMMER_MODULE_WREATH_LIFT_THEOREM_2026-07-10.md` (11,964 B)
- `cella:docs/files/LANDEN_TYPE_THEOREM_SOURCE.md` (10,193 B)
- `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md` (8,208 B)
- `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md` (26,540 B)
- `cella:docs/files/LOG_ENTRY_DRAFT_PRED006_precision_flow_tuple.md` (22,088 B)

## C12 -- docs/files: LEAD7 metric, emergence ledgers, wreath/rotating reports (L-Z)

26 files, 745,259 bytes.

- `cella:docs/files/LOG_ENTRY_DRAFT_R5_total_reality.md` (26,332 B)
- `cella:docs/files/LOG_ENTRY_DRAFT_R6_R7_generic_descent.md` (22,430 B)
- `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md` (25,487 B)
- `cella:docs/files/LOG_ENTRY_R6_R7_generic_descent_v2.md` (32,724 B)
- `cella:docs/files/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` (12,476 B)
- `cella:docs/files/MACAULAY2_REALIZATION_POSET_WORKFLOW_2026-07-10.md` (5,798 B)
- `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER.md` (23,915 B)
- `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_2.md` (31,215 B)
- `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md` (43,255 B)
- `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_5.md` (14,921 B)
- `cella:docs/files/R9_STATIC_CLOSURE_OPENING_DERIVATION_2026-07-10.md` (15,279 B)
- `cella:docs/files/RESEARCH_LOG.md` (10,156 B)
- `cella:docs/files/ROTATING_KUMMER_RANK_JUMP_LEMMA_REPORT_2026-07-10.md` (13,672 B)
- `cella:docs/files/ROTATING_THREE_CHANNEL_WREATH_CLOSURE_2026-07-10.md` (10,988 B)
- `cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v0_1_2026-07-10.md` (17,331 B)
- `cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v1_1_2026-07-11.md` (27,776 B)
- `cella:docs/files/allk_certificates_output.txt` (1,390 B)
- `cella:docs/files/allk_results.txt` (2,793 B)
- `cella:docs/files/files.zip` (12,149 B) -- **zip -> list-contents only unless a member is uniquely cited elsewhere**
- `cella:docs/files/galois_horizon_cover_v0_2.tex` (36,106 B)
- `cella:docs/files/horizon_wreath_inertia_model.m2` (5,973 B)
- `cella:docs/files/k5_N5_pointA.txt` (1,378 B)
- `cella:docs/files/k5_certificate_output.txt` (1,132 B)
- `cella:docs/files/lead7_kn_n3_dbp_metric_v2.pdf` (328,472 B) -- **pdf -> read text (extract/transcribe body text for content)**
- `cella:docs/files/mathematics_first_curvature_valuation_plan.md` (14,340 B)
- `cella:docs/files/prior_art_report.txt` (7,771 B)

## C13 -- Reference Material: current papers (DBP curvature, role-channel, self-glue)

17 files, 711,637 bytes.

- `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md` (5,451 B)
- `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constant_Summary.pdf` (81,479 B) -- **pdf -> read text (extract/transcribe body text for content)**
- `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md` (12,486 B)
- `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md` (28,693 B)
- `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex` (38,274 B)
- `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md` (6,607 B)
- `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md` (11,466 B)
- `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md` (21,677 B)
- `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md` (9,431 B)
- `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md` (16,785 B)
- `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md` (22,197 B)
- `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex` (30,543 B)
- `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex` (48,624 B)
- `cella:archive/Reference_Material/papers/current/gtd_vs_dbp.pdf` (164,168 B) -- **pdf -> read text (extract/transcribe body text for content)**
- `cella:archive/Reference_Material/papers/current/role_channel_anisotropy.pdf` (102,960 B) -- **pdf -> read text (extract/transcribe body text for content)**
- `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex` (62,546 B)
- `cella:archive/Reference_Material/papers/current/self_glue_monodromy.txt` (48,250 B)

## C14 -- Reference Material: archival zips, root README, kernel design + historical record, standalone transfer-function paper

7 files, 1,132,695 bytes.

- `cella:archive/Reference_Material/README.md` (14,363 B)
- `cella:archive/Reference_Material/framework_design/Cella_Kernal_design.txt` (7,650 B)
- `cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md` (143,563 B)
- `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md` (11,144 B)
- `cella:archive/Reference_Material/papers/current (1).zip` (468,219 B) -- **zip -> list-contents only unless a member is uniquely cited elsewhere**
- `cella:archive/Reference_Material/papers/current.zip` (450,162 B) -- **zip -> list-contents only unless a member is uniquely cited elsewhere**
- `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex` (37,594 B)

## C15 -- Reference Material: archived program sources (calc logs, eng2 fault semantics, involution evals, shape witness, bytecode)

44 files, 613,356 bytes.

- `cella:archive/Reference_Material/archive/old_program_sources/30_GLOSSARY_DISAMBIGUATION.md` (2,762 B)
- `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v2 .md` (87,002 B)
- `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v3.md` (97,671 B)
- `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md` (151,999 B)
- `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md` (37,553 B)
- `cella:archive/Reference_Material/archive/old_program_sources/THE_ENGINE_CLAIM_LEDGER.md` (2,112 B)
- `cella:archive/Reference_Material/archive/old_program_sources/constant_hunt_bytecode/__init__.cpython-314.pyc` (218 B) -- **binary (compiled Python bytecode) -> no readable source; record filename/size only**
- `cella:archive/Reference_Material/archive/old_program_sources/constant_hunt_bytecode/alt_scalar.cpython-314.pyc` (29,935 B) -- **binary (compiled Python bytecode) -> no readable source; record filename/size only**
- `cella:archive/Reference_Material/archive/old_program_sources/constant_hunt_bytecode/dbp_total_curvature.cpython-314.pyc` (12,521 B) -- **binary (compiled Python bytecode) -> no readable source; record filename/size only**
- `cella:archive/Reference_Material/archive/old_program_sources/constant_hunt_bytecode/run_constant_hunt.cpython-314.pyc` (21,199 B) -- **binary (compiled Python bytecode) -> no readable source; record filename/size only**
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/dbp_carrier.py` (12,045 B)
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/harness.py` (2,149 B)
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/mutation_check.py` (3,347 B)
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/rep_utils.py` (15,243 B)
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/stage0_regression.py` (8,299 B)
- `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/stageA_sym_wedge_split.py` (7,947 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/CL_ENG2_FAULT_SEMANTICS.md` (3,695 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_BPRIME.md` (4,016 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_DRAFT.md` (4,908 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_ENG2.md` (4,172 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_v2.md` (5,802 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md` (6,313 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/STAGE_BPRIME_REPORT.md` (3,084 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/STAGE_B_REPORT.md` (2,540 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/bprime_battery.py` (12,683 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/bprime_verdicts.json` (1,102 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/eng2_battery.py` (10,066 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/fixtures_bprime.json` (773 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/fixtures_eng2.json` (1,238 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/fixtures_stageB.json` (1,006 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/freeze_pins.sha256` (667 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/freeze_pins_bprime.sha256` (548 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/freeze_pins_eng2.sha256` (420 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/prediction_verdicts.json` (1,430 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/shadow_law_verify.py` (5,851 B)
- `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/stageB_battery.py` (11,721 B)
- `cella:archive/Reference_Material/archive/old_program_sources/gauge_channel_transport_probe.py` (2,554 B)
- `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/BRIEF_v1_DRAFT.md` (9,876 B)
- `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/CLAIM_LEDGER.md` (9,049 B)
- `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/PROOF_CL_F1.md` (3,144 B)
- `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/WALL_VERDICT.md` (4,091 B)
- `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/WITNESS_PREDECL.md` (3,847 B)
- `cella:archive/Reference_Material/archive/old_program_sources/theorem_8_1_curvature_orbit_probe.py` (3,386 B)
- `cella:archive/Reference_Material/archive/old_program_sources/theorem_8_1_role_jet_probe.py` (3,372 B)

## C16 -- Reference Material: campaign outputs, reference-state standing results, older versions, scripts

26 files, 360,400 bytes.

- `cella:archive/Reference_Material/archive/older_versions/DBP STANDING RESULTS.md` (16,373 B)
- `cella:archive/Reference_Material/archive/older_versions/DBP_RnD_Directions_Exact_Role_Channel_Geometry.md` (12,267 B)
- `cella:archive/Reference_Material/archive/older_versions/LEAD7_Candidate_D_Output_Channel_Norm_Inverse_Metric.md` (11,857 B)
- `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (18,806 B)
- `cella:archive/Reference_Material/archive/older_versions/stage3_report_v2.json` (6,066 B)
- `cella:archive/Reference_Material/archive/older_versions/stage_3_certification_script_v2.py` (11,087 B)
- `cella:archive/Reference_Material/campaign_outputs/precision_flow/CAMPAIGN_REPORT-1.md` (4,672 B)
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/EXCEPTIONAL_LOCUS_REPORT.md` (3,192 B)
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/FAITHFULNESS_SEARCH_REPORT.md` (3,163 B)
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/GAUGE_INVARIANCE_REPORT.md` (1,721 B)
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/GAUGE_NORMAL_FORM_PROOF.md` (1,563 B)
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/INJECTIVITY_IDEAL_REPORT.md` (2,696 B)
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/MUTATION_REPORT.md` (2,691 B)
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/RAW_CHART_ROLECHSPEC_REPORT.md` (5,244 B)
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/SELF_GLUE_STRESS_REPORT.md` (1,293 B)
- `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/SYMBOLIC_ROLECHSPEC_FORMULAS.md` (2,203 B)
- `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/CENSUS.md` (2,020 B)
- `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/CLAIM_LEDGER.md` (22,195 B)
- `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/FIXTURES.md` (3,591 B)
- `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/SCHEMA.md` (2,220 B)
- `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md` (31,369 B)
- `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md` (24,657 B)
- `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md` (151,999 B)
- `cella:archive/Reference_Material/scripts/dual_constant_comp.py` (1,051 B)
- `cella:archive/Reference_Material/scripts/stage3_report_corrected.json` (6,205 B)
- `cella:archive/Reference_Material/scripts/stage_3_certification_script_corrected.py` (10,199 B)

## C17 -- Reference Material / Theorems and Papers Library: root papers + Tier 1/2/3 theorem write-ups + supporting docs

37 files, 673,011 bytes.

- `cella:archive/Reference_Material/Theorems and Papers Library/00_MASTER_INDEX.md` (9,176 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Audit Report Mean Curvature Decomposition.md` (9,623 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md` (17,254 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Supporting_Documents/README.md` (1,798 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Supporting_Documents/geometric_taxonomy_of_distortion.html` (46,043 B) -- **html -> read text (strip markup, read content)**
- `cella:archive/Reference_Material/Theorems and Papers Library/Supporting_Documents/lloyd_recursive_report.md` (15,876 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/CWRU_Empirical_Validation/README.md` (2,010 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md` (1,843 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md` (2,063 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md` (2,052 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md` (1,435 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/README.md` (2,271 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md` (16,395 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/geometric_fault_localization_paperREV1-2.docx` (23,341 B) -- **docx -> read text (extract body text for content)**
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T4_Gradient_Irreducibility/Gradient_Irreducibility.md` (1,607 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md` (1,738 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/README.md` (2,501 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.pdf` (162,807 B) -- **pdf -> read text (extract/transcribe body text for content)**
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.pdf.march_build_20260615_191620.bak` (162,807 B) -- **backup snapshot (timestamped) -> likely duplicate-of the sibling file without the .bak suffix; verify at extraction, do not double-count content**
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex` (17,173 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex.pre_dichotomy_20260615_191620.bak` (14,378 B) -- **backup snapshot (timestamped) -> likely duplicate-of the sibling file without the .bak suffix; verify at extraction, do not double-count content**
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1_proof.py` (14,409 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1_proof.py.pre_dichotomy_20260615_191620.bak` (15,299 B) -- **backup snapshot (timestamped) -> likely duplicate-of the sibling file without the .bak suffix; verify at extraction, do not double-count content**
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md` (1,565 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md` (2,769 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md` (1,948 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md` (1,997 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md` (2,491 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md` (2,054 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md` (1,471 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md` (2,289 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/gr_verification.py` (20,303 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md` (2,171 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md` (29,824 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/coupling_native_KG_hypothesis.md` (19,474 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/decomposition_integration_report.md` (16,395 B) -- cf. cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md
- `cella:archive/Reference_Material/Theorems and Papers Library/self_glue_monodromy.tex` (24,361 B) -- cf. cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex

## C18 -- Reference Material / Theorems and Papers Library: patents, PDF/zip paper duplicates, figure image

13 files, 2,153,232 bytes.

- `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf` (54,266 B) -- **pdf -> read text (extract/transcribe body text for content)**
- `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (251,893 B) -- **pdf -> read text (extract/transcribe body text for content)**
- `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf` (225,440 B) -- **pdf -> read text (extract/transcribe body text for content)**
- `cella:archive/Reference_Material/Theorems and Papers Library/Patents/README.md` (1,526 B)
- `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx` (19,693 B) -- **docx -> read text (extract body text for content)**
- `cella:archive/Reference_Material/Theorems and Papers Library/files.zip` (483,328 B) -- **zip -> list-contents only unless a member is uniquely cited elsewhere**; likely zip bundle of the files/ subdir above -> list-contents only
- `cella:archive/Reference_Material/Theorems and Papers Library/files/dbp_orbit_calculus.pdf` (116,170 B) -- **pdf -> read text (extract/transcribe body text for content)**; cf. cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex
- `cella:archive/Reference_Material/Theorems and Papers Library/files/dbp_orbit_calculus.tex` (30,543 B) -- cf. cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex
- `cella:archive/Reference_Material/Theorems and Papers Library/files/gtd_vs_dbp.pdf` (164,168 B) -- **pdf -> read text (extract/transcribe body text for content)**; cf. cella:archive/Reference_Material/papers/current/gtd_vs_dbp.pdf
- `cella:archive/Reference_Material/Theorems and Papers Library/files/role_channel_anisotropy.pdf` (102,960 B) -- **pdf -> read text (extract/transcribe body text for content)**; cf. cella:archive/Reference_Material/papers/current/role_channel_anisotropy.pdf
- `cella:archive/Reference_Material/Theorems and Papers Library/files/self_glue_monodromy.pdf` (105,911 B) -- **pdf -> read text (extract/transcribe body text for content)**; cf. cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex
- `cella:archive/Reference_Material/Theorems and Papers Library/isotropy_locus_map.png` (353,943 B) -- **image -> figure asset, no extractable text; note presence/caption context only**
- `cella:archive/Reference_Material/Theorems and Papers Library/self_glue_monodromy.pdf` (243,391 B) -- **pdf -> read text (extract/transcribe body text for content)**; cf. cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex

