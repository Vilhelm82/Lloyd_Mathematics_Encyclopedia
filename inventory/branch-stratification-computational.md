# Inventory — Computational algebraic geometry of the branch-incidence cover

_13 consolidated items (9 duplicate/restated units folded in as cross-references). Companion to the [subject article](../subjects/branch-stratification-computational.md)._

[← master inventory](../INVENTORY.md) · [subject article →](../subjects/branch-stratification-computational.md)


## Theorems

### U-1697 · Realization-poset certificate (Thm 9.1 / thm:realization) · 🔧 shelf
After saturation by $2MP\prod_{a<b}(N_a^2-N_b^2)$, every named stratum is nonempty with the displayed codimension and degree. The difference ideal $I_Z=I_X+\bigl(P+8J^2-u^2-u e_2(w)-e_4(w)\bigr)$ is prime, reduced, and irreducible over $\Q$; its minimal-prime and primary decompositions each consist of $I_Z$ alone. The intersection $I_R+I_Z$ has a single irreducible support. Even contact--difference intersections are supported on $J=0$ with multiplicity two.

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: Difference ideal I_Z (eq:iz) (U-1620, `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`)
- *restatement*: Macaulay2 stratum codimension/degree table (U-1670, `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`)
- *restatement*: Macaulay2 realization certificate (U-1669, `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`)
- *restatement*: All named poset nodes nonempty after generic saturation (U-1288, `cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v1_1_2026-07-11.md`)
- *restatement*: IR intersect IZ has codimension-two irreducible support (U-1347, `cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v1_1_2026-07-11.md`)
- *restatement*: Scheme structure of even contact–difference nodes (U-1398, `cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v1_1_2026-07-11.md`)

### U-1910 · Static strict-chamber exact root transport and contact-wall specialization · 🔧 shelf
Exact rational polygonal continuation is valid throughout the full static strict chamber. Concavity checks the chamber inequality on every segment, affine nonvanishing of N_i-N_j and N_i+N_j checks H2, Sturm isolators transport fixed-charge routes, and charge-magnitude ordering supplies labels on multivariable routes. The wall classifier separates simple physical contact from zero-charge signed-sheet coincidence. — *COMPLETE*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/08_cce7_horizon/CCE_7_STAGE_REPORT_v1.0.md`

### U-0858 · THM-004
Collapse walls are detected by norms of distinguished cover coordinates — *EVIDENCE*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`


## Propositions

### U-1104 · loci reduction (Branch H corrections)
MATHEMATICAL CORRECTIONS (Branch H): locus 6 ≡ locus 2 identically (z^2 = gamma - 4P); statically 1 ≡ 2 ≡ 6 by AM-GM (alpha >= P, equality iff m=0, since beta > 0); locus 5 (gamma=0) never on the real physical branch (gamma >= 4P > 0). Six loci reduce to four on the static family.

Source: `cella:docs/files/RESEARCH_LOG.md`

### U-1405 · Sixteen wall equations are not discriminant components
The sixteen wall equations are not components of the mass discriminant. The exact all-plus witness in R9 proves this for one wall, and independent sign changes `N_a -> +/-N_a` preserve the mass polynomial while carrying the all-plus wall to every signed wall. — *proves*

Source: `cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v1_1_2026-07-11.md`


## Definitions

### U-1649 · Incidence cover X (eq:incidence) · 🔧 shelf
That realization question was computed on the incidence cover X:\quad w_i^2-u-N_i^2=0\ (1\le i\le4),\qquad \sum_iw_i=4M. Its relative Jacobian determinant is $8e_3(w)$.

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: Relative ramification determinant (U-1384, `cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v1_1_2026-07-11.md`)

### U-1537 · REM-004
Norm-wall divisor with both algebraic and physical roles — *EVIDENCE*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`
- *restatement*: W (U-1281, `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`)


## Worked-Results

### U-1287 · All 16 contact images are exactly the signed walls
all 16 contact images:  exactly the signed walls; — *certified*

Source: `cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v1_1_2026-07-11.md`

### U-1624 · Discriminant of projected quintic is not the branch divisor
The computation also shows why the discriminant of the projected quintic is not the branch divisor: at $N_1=N_2$ it acquires five extra squared factors from unramified crossings, whereas the true Jacobian branch image contains only the genuine factors. Ramification must be computed on the normalized incidence cover, not inferred from the projected eliminant discriminant.

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: Equal-charge slice: discriminant overcounts ramification (U-1319, `cella:docs/files/WREATH_COVER_INERTIA_BRANCH_STRATIFICATION_v1_1_2026-07-11.md`)

### U-0961 · E-004
Norm of `u` splits into sixteen signed BPS-type wall factors — *PROVED*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0965 · E-008
Discriminant has collision and critical-sheet mechanisms — *PROVED [v0.2]*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`


## Predictions

### U-0499 · Part VI — P-F3 chassis verdict + split law
all 9 slices (8 registered + fresh perturbed s8) of the two-Cayley chassis CERTIFIED rational-point-free ×2 (dual independent certificates on 6). Tie locus per slice: deg 704 = two Q-irreducible Galois orbits of 352 [CERTIFIED 9/9, intrinsic + slate-generic + gauge-stable]; interiors independent full S_352 [EMPIRICAL, 120-prime Frobenius battery]; square-lead law is D-borne (dies under separating-form change) [CERTIFIED discriminating test]; 3 = chassis structural prime (factor 27 in tie generators, all slices). Identity target: class of N(D1·D2) in Q*/(Q*)². Authority: `campaigns/shape_witness/HUNT_ADDENDUM_v2_4.md` + `SPLIT_PROBE_PREDECL.md` (+A1/A2) + `rabinowitsch_records/`. Mechanism [OPEN]: formula-level factorization of the elimination — sole surviving class. Currency S-2026-07-05b: split probe FULLY GRADED (3a: pointwise-h REFUTED, norm-level identity; 3b.2: PER-DENOMINATOR, no cross-term law; A6/A7: all signs +1 ⟹ **N(D1)=+□, N(D2)=+□ individually at s1; N(D1·D2)=+□ all nine slices**); remaining OPEN = proof of the norm identity + formula origin (3b.3 miniature, gated). — *[GROUNDED — Will "accept defaults" S-2026-07-05]; internal sub-verdicts CERTIFIED / EMPIRICAL / REFUTED / OPEN as quoted*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`


## Open Problems

### U-1911 · Complex loop and braid realization on the normalized incidence cover
Construct exact based complex loop representatives, execute their braids upstairs on the normalized incidence cover, prove refinement independence, and compare the resulting action with the calibrated DBP route groupoid. — *ACTIVE_PROOF*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/08_cce7_horizon/CCE_7_NORMALIZED_INCIDENCE_INERTIA_IMPORT_REPORT_v1.0.md`
