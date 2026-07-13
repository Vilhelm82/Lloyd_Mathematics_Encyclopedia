# Verification Follow-ups

When a `machine-verified` artifact does not resolve, or a claim cannot be
confirmed against its cited source, the entry is **kept**; its status is
downgraded to what the remaining evidence supports (`machine-verified` →
`proved`/`demonstrated`/`conjectured` as appropriate, or `conjectured` if no
artifact survives), and a row is added below. This list is the maintainer's
cleanup queue: nothing is silently dropped, and every provisional status is
enumerated with the exact action that would upgrade it. A high count here is
a finding about evidence hygiene, not a reason to remove mathematics.

## Row template

```markdown
## VF-NNN · <entry id / claim>
raised:      <date> (audit run)
claimed:     machine-verified
found:       <what the artifact-existence check actually found>
now-status:  <downgraded status the entry currently carries>
recheck:     <machine-checkable predicate that would close this VF>
to-restore:  <what would re-substantiate: locate/rebuild the artifact, or supply a proof>
status:      open               # open | resolved | accepted
resolution:  null               # when resolved: what satisfied `recheck` + the new status
```

## Rows

## VF-001 · claim 5e85e3a243e5 (further_results, constraint-curvature-channels)
raised:      2026-07-13 (artifact-existence audit)
claimed:     machine-verified
found:       `evidence_artifacts` is empty in synthesis.json — no re-runnable artifact
             was cited for "Exact monodromy census of the cubic x1-role cover: three
             finite (2,1)-type branch permutations whose Hurwitz product matches the
             large loop exactly, with all 14 certificate checks passing...". The only
             pointer is a narrative report, `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/CENSUS.md`
             (confirmed to exist), which describes the census and its 14 checks but is
             not itself a re-runnable artifact.
now-status:  demonstrated
recheck:     a re-runnable script/certificate reproducing the Hurwitz-product census
             and the 14 checks appears under `cella:research/verification/**` or
             `cella:engine/**` and is added to `evidence_artifacts`
to-restore:  locate or rebuild the census-generating script/certificate cited by
             CENSUS.md and add its path to `evidence_artifacts`
status:      open
resolution:  null

## VF-002 · claim d4b2014780e2 (further_results, constraint-curvature-channels)
raised:      2026-07-13 (artifact-existence audit)
claimed:     machine-verified
found:       `evidence_artifacts` is empty in synthesis.json — no re-runnable artifact
             was cited for the keystone-surface channel triple
             (kappa_c, kappa_s, kappa_int) = (-1/49, 1/49, -3/49), K_G = -3/49. Three
             narrative sources are cited (`cella:archive/Reference_Material/campaign_outputs/three_channel_kg/FIXTURES.md`,
             `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`,
             `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`,
             all confirmed to exist) but none is a re-runnable artifact.
now-status:  demonstrated
recheck:     a re-runnable script/certificate computing the exact channel triple at
             (1,1,1) appears under `cella:research/verification/**` or `cella:engine/**`
             and is added to `evidence_artifacts`
to-restore:  locate or rebuild the fixture-generating computation cited by
             FIXTURES.md and add its path to `evidence_artifacts`
status:      open
resolution:  null

## VF-003 · claim 73671f22ccf0 (further_results, constraint-curvature-channels)
raised:      2026-07-13 (artifact-existence audit)
claimed:     machine-verified
found:       `evidence_artifacts` is empty in synthesis.json — no re-runnable artifact
             was cited for "Ten deliberately corrupted variants of the gauge-normal-form
             and injectivity engine are each caught by the corresponding check...".
             The only pointer is a narrative report,
             `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/MUTATION_REPORT.md`
             (confirmed to exist), which is not itself a re-runnable artifact (mutation
             test harness/script not cited).
now-status:  demonstrated
recheck:     the mutation-testing harness/script that produced the ten corrupted
             variants and their catch results appears under
             `cella:research/verification/**` or `cella:engine/**` and is added to
             `evidence_artifacts`
to-restore:  locate or rebuild the mutation harness cited by MUTATION_REPORT.md and
             add its path to `evidence_artifacts`
status:      open
resolution:  null

## VF-004 · claim 7ec2ea561c9f (further_results, constraint-curvature-channels)
raised:      2026-07-13 (artifact-existence audit)
claimed:     machine-verified
found:       `evidence_artifacts` is empty in synthesis.json — no re-runnable artifact
             was cited for the r=1/r=2 channel parity claim and closed-form channel
             formulas. The only pointer is a narrative report,
             `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/SYMBOLIC_ROLECHSPEC_FORMULAS.md`
             (confirmed to exist), which records the formulas but is not itself a
             re-runnable artifact (symbolic derivation script not cited).
now-status:  demonstrated
recheck:     a re-runnable symbolic-derivation script reproducing the closed-form
             channel formulas appears under `cella:research/verification/**` or
             `cella:engine/**` and is added to `evidence_artifacts`
to-restore:  locate or rebuild the symbolic derivation cited by
             SYMBOLIC_ROLECHSPEC_FORMULAS.md and add its path to `evidence_artifacts`
status:      open
resolution:  null

## VF-005 · claim fc75da52a85a (further_results, symmetric-group-carriers)
raised:      2026-07-13 (artifact-existence audit)
claimed:     machine-verified
found:       `evidence_artifacts` is empty in synthesis.json — no re-runnable artifact
             was cited for the S_3/S_4/S_5 derived-series and carrier-shape-transition
             claim. The two pointers are narrative calc logs,
             `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`
             and `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
             (both confirmed to exist), which record the computation but are not
             themselves re-runnable artifacts.
now-status:  demonstrated
recheck:     a re-runnable script computing the derived series of S_3, S_4, S_5 and
             the carrier-shape transition appears under
             `cella:research/verification/**` or `cella:engine/**` and is added to
             `evidence_artifacts`
to-restore:  locate or rebuild the group-theory computation cited by the calc logs
             and add its path to `evidence_artifacts`
status:      open
resolution:  null

## VF-006 · E-0108 · self-glue wreath law (cyclic vs symmetric product-cover monodromy)
raised:      2026-07-13 (30-entry stratified sample re-check, entries spanning all 12
             subjects and all 5 status levels)
claimed:     machine-verified
found:       `evidence_artifacts` cites only
             `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex` — a prose
             paper describing a numerically-certified monodromy measurement (motion-ratio
             rejection gates, root-residual bounds, permutation-group order computation) with no
             accompanying re-runnable script anywhere in the corpus: a corpus-wide search for
             `self_glue*` and `*wreath*monodromy*` under any code extension (`.py`/`.m2`/`.sage`)
             returns only `.tex`/`.pdf`/`.txt`/`.md` files. The paper itself proves fullness of
             both wreath laws by a spanning-tree argument (Lemma A/B — a written proof, not
             machine-checked), but the specific order-81 measurement at `m_P=3` that settles
             `C_3≀C_3` against `Sym(3)≀Sym(3)` is reported as a one-off numerical measurement, not
             something re-run from a surviving artifact.
now-status:  demonstrated       # numerical/experimental evidence (the reported measurement +
             the written spanning-tree proof of fullness), no re-runnable artifact survives
recheck:     exists_file(cella:research/verification/**self_glue**.{py,m2,sage} OR
             cella:**wreath**monodromy**.{py,m2,sage}) that reproduces the m_P=3 order-81
             product-cover measurement
to-restore:  recover or rebuild the monodromy-measurement script and land it under
             `research/verification/`, or supply a machine-checked (not just written) proof of
             the order-81 result
status:      open
resolution:  null

## VF-007 · E-0097 · n=2 GTD/DBP structure-tier tower closure (Kerr–Christodoulou rescale)
raised:      2026-07-13 (30-entry stratified sample re-check, entries spanning all 12
             subjects and all 5 status levels)
claimed:     machine-verified
found:       `evidence_artifacts` cites only `cella:research/reports/RC5_SCOPING.md`, which is a
             scoping spike explicitly self-marked "NOT a certificate — a scoping report. Nothing
             here is citable as verified" and which states outright that "nothing becomes citable
             until RC-5 exists as `verification/recert_gtd_dbp_n2.py` with byte-stable ×2 output."
             As cited, the claim rests on a source that disclaims itself as evidence. However,
             that exact script now exists in the corpus at
             `cella:research/verification/recert_gtd_dbp_n2.py` and was re-run during this audit
             (`python3 research/verification/recert_gtd_dbp_n2.py`): 11/11 checks PASS —
             Christodoulou fixture M(8,6)=5/2, Davies quartic, the 2-jet (a,b,A,B,C), the three
             role channels, radical cancellation to rationals, `g^DBP` positive-definite at the
             fixture, and boundary = chart-singularity — matching the claim text exactly. The
             synthesis record's evidence pointer is simply wrong/incomplete, not the underlying
             mathematics.
now-status:  machine-verified   # the claim is genuinely supported; only the citation is wrong
recheck:     entry E-0097's `evidence_artifacts` includes
             `cella:research/verification/recert_gtd_dbp_n2.py`
to-restore:  correct `evidence_artifacts` on E-0097 to cite
             `cella:research/verification/recert_gtd_dbp_n2.py` (in place of, or alongside,
             `RC5_SCOPING.md`, which should be downgraded to a `sources` note only — it is
             explicitly non-citable at origin)
status:      open
resolution:  null

## VF-008 · N-001 · a_d(n) stabilization → representation stability (nomenclature)
raised:      2026-07-13 (full nomenclature audit, 122/122 rows, definition-vs-definition)
claimed:     relationship: special-case-of Church-Ellenberg-Farb (CEF) representation
             stability, nearest-neighbor CEF, confidence: low (self-flagged at extraction)
found:       The cited basis, `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/CLAIM_LEDGER.md`
             row CL-F4, defines `a_d(n)` as a bare numerical count — the number of d-edge
             multigraph isomorphism classes with support ≤ n — that becomes eventually constant
             at n = 2d ("a₁=1, a₂=3 (n≥4), a₃=8 (n≥6)"). This is ordinary eventual-constancy of
             an enumerative sequence. CEF representation stability is a much more specific
             claim: a compatible family of S_n-representations V_n (not raw counts) whose
             decomposition into irreducibles stabilizes in the FI-module sense. No S_n-module
             structure, no irreducible decomposition, and no FI-module language appears
             anywhere in the cited row or its immediate context (checked with `grep -n -i
             -C4` across the full CLAIM_LEDGER.md F4 block). The mapping matches on the word
             "stabilization" (surface resemblance), not on the object being classified — the
             audit's own governing rule (definition-vs-definition, not surface resemblance) is
             not satisfied by the cited evidence.
now-status:  relationship set to `disputed-pending` on N-001 in `audit/synthesis.json`
             (also carries a `verification_note` field with this finding inline)
recheck:     a passage in the corpus (in CLAIM_LEDGER.md, F4_THEOREM.md, or elsewhere in
             shape_witness/) that exhibits `a_d(n)` as the dimension/multiplicity of an
             explicit S_n-representation family with a demonstrated FI-module or
             representation-stability structure, cited as N-001's basis
to-restore:  either locate/author that representation-theoretic grounding and re-cite it, or
             reclassify N-001 with a standard description matching what is actually shown
             (e.g. "eventual constancy of a graded enumerative sequence," relationship
             `identical-to`/`novel` as appropriate — no CEF claim without CEF-level evidence)
status:      open
resolution:  null

## VF-009 · N-025 · D_static factorability predicate (nomenclature — retired object)
raised:      2026-07-13 (full nomenclature audit, 122/122 rows, definition-vs-definition)
claimed:     relationship: novel, nearest-neighbor straight-line-program factorization /
             circuit decomposability, basis `cella:archive/pre-canon/LEVER_AUDIT.md Tier 2`,
             confidence: low (self-flagged at extraction)
found:       Two independent problems. (1) Citation does not support the claim: the cited file,
             `archive/pre-canon/LEVER_AUDIT.md`, contains no occurrence of "D_static" or
             "factorability" anywhere in its text (checked by direct read of the full file,
             55 lines) — Tier 2 of that document is about codimension≥2 constraint systems,
             global completeness, deficit audit rows, stratum typing, and the parity law, none
             of which is D_static. (2) The object's actual status in the corpus contradicts
             treating it as citable, settled content: `cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md`
             row 139 states D_static/D_dynamic (from the "WARP" workstream) were
             "RETIRED 2026-06-26 (Will's ruling)" with the explicit finding "nothing distinct
             survives to bank (`D_static` is upstream scaffolding for a question c001 answered
             properly...)" and lists "the deciders D_static/D_dynamic" among named
             "Restart traps still live (do NOT re-run under any of these — cite this
             retirement, do not restart)". Independently,
             `cella:research/reports/REVIEW_Exact_Role_Channel_Geometry.md` (line 70-74) says
             D_static "must be treated as reverted / open, not settled" and that any citation
             treating "D_static as settled" should be "marked reverted." A definition does
             exist elsewhere in the corpus (CL-W1: `D_static(C) ⟺ C factors`, a genuine
             biconditional structural predicate), so the *mathematical content* behind the
             internal term is real, but the corpus's own governing record disclaims it as an
             object fit to catalogue as settled/citable at this time.
now-status:  relationship set to `disputed-pending` on N-025 in `audit/synthesis.json`
             (also carries a `verification_note` field with this finding inline)
to-restore:  (a) re-cite N-025's basis to the actual defining source
             (`cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md` row 139,
             CL-W1/CL-W2 in the WARP stage reports) rather than LEVER_AUDIT.md; and
             (b) resolve the retirement conflict with the maintainer before promoting this row
             out of `disputed-pending` — either the encyclopedia notes D_static explicitly as
             retired/superseded-by-c001 scaffolding (mirroring the corpus's own honest
             record), or the maintainer overrules the retirement for encyclopedia purposes
recheck:     N-025's `basis` field in synthesis.json points into HISTORICAL_RECORD.md row 139
             or a WARP stage report, and its note documents the retirement rather than
             presenting D_static as uncomplicated settled novel content
status:      open
resolution:  null
