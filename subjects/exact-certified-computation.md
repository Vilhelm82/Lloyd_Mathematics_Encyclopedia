# Exact computation as mathematics: certificates and error algebra

**Teaching overview**

Exact computation, treated mathematically rather than as engineering practice,
is the study of certificates: finite, replayable pieces of algebra that
establish a computational claim without appeal to numerical tolerance. A
regular sequence of generators, real emptiness of a semialgebraic set,
termination of a case-split descent, the inertia of a quadratic form — each
has a classical exact criterion, and this body of work collects, corrects,
and machine-checks those criteria for a working exact-arithmetic kernel. A
recurring theme is the floor doctrine: coefficient-level invariants (traces,
symmetric functions, determinants) are polynomial in the input and exactly
replay-certifiable, and are exhausted before any access to spectrum-level
data such as root ordering — an invariant-theoretic hierarchy that keeps as
much of a claim as possible on the cheap, exact side of the ledger.

A second strand is an exact error algebra for floating-point and rational
computation: a "two-species" account (the source material's own name) that
separates *measurement* defects (drift in a base point or input) from
*representation* defects (drift in how a state is re-expressed under a gauge
transformation). The two species compose differently — representation drift
is additive and reconstructible, while a defective base point contaminates
measurement and splits, via an exact closed-form cross-term, into an
invisible radial part and a visible wedge part. An exact-parameter theorem
shows that for regular inputs this account is order-independent under any
interleaving of the two kinds of translation, and an "owned holonomy" law
shows that discrepancies between two evaluation routes to the same quantity,
tracked through an error-free floating-point transform, equal exactly the
difference of the routes' residue accounts in $\mathbb{Q}$ — with a certified
example showing zero holonomy does not imply a trivial ledger.

A third strand corrects two general-purpose exact-certification tools: the
real-emptiness certificate for semialgebraic sets is the Krivine–Stengle
preordering identity with arbitrary polynomial multipliers on equalities and
sums of squares only on inequality products — an earlier formula requiring
every multiplier to be a sum of squares is withdrawn as wrong, not merely
loose, and the all-SOS (quadratic-module) form is reinstated only under a
certified Archimedean hypothesis. Termination of a stratification descent
(a STOP/DESCEND/SPLIT case tree over an ideal's zero locus) is proved by
Noetherian induction on $V(\sqrt I)$ under strict closed inclusion, after an
explicit counterexample (two lines through a point splitting into two lines,
both dimension 1) refuted dimension as the primary termination measure.

Smaller results round out the calculus: a Sylvester-inertia classifier
computes exact rational signature by congruence reduction with no floating
eigendecomposition; a restricted composition lemma tracks signed local
arithmetic defects and nonlinear cross-terms through two fixed
straight-line evaluation programs for period kernels, up to one bounded
terminal remainder; and several demonstrated (non-machine-verified) findings
connect exact-rational computation to classical number-theoretic phenomena —
a 2-adic valuation threshold governing when repeated exact-rational
refinement of a floating-point orbit collapses, an exact residue-sum
accounting of the discretization defect in finite-sampling failures of
Clairaut/Schwarz symmetry, and the domain boundary (a single affine chart)
on which additive residue constructions stay well-defined on $\mathbb{P}^1(\mathbb{Q})$.

Two general-purpose composition questions are flagged as still open rather
than closed by the corpus: whether structural factorability of an expression
DAG is decidable from the DAG alone (a decidability theorem was proposed,
then its evidence base was invalidated), and whether the two fixed-kernel
composition lemma generalizes to a certified-arithmetic composition calculus
for arbitrary straight-line programs. A separate proposed identification —
that the Kummer/cover, gauge, and chart arms of the framework are three
readouts of one holonomy operator — was examined and withdrawn for lack of
an exhibited intertwiner.

## Entries

### E-0148 · Additive residue boundary on $\mathbb{P}^1(\mathbb{Q})$
**Corpus alias.** called "additive residue boundary on P^1(Q)" in source material
**In plain terms.** A residue-representative bookkeeping scheme that adds up cleanly only works while you stay on one affine coordinate chart of the projective line; as soon as a computation needs to cross to a different chart, the additive account starts depending on which representative you picked, even though the actual points (via the Möbius/PGL$_2$ action) have not changed.
**Precise statement.** On $\mathbb{P}^1(\mathbb{Q})$, an additive residue-representative construction is well-defined only on a single affine chart (a free $\mathbb{Q}$-module) and becomes representative-dependent at points requiring a chart change, while the corresponding Möbius ($\mathrm{PGL}_2$) action maps equal points to equal points — bounding the domain of validity of additive residue accounts.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md`
**Connections.** B-043

### E-0142 · Base-point defect law (radial/wedge carrier decomposition)
**Corpus alias.** called "base-defect cross-term F1", "radial/wedge decomposition", "attribution theorem" in source material
**In plain terms.** If the reference point you measure from is itself slightly wrong, the resulting error in the tracked quantity has an exact closed form, and that error splits cleanly into a part that is invisible to the carrier (it only rescales) and a part that genuinely distorts it (a wedge/rotation component) — so a gauge step taken from a defective base point is real state damage, not something that can be explained away as pure re-representation.
**Precise statement.** Under a defective base $g' = g + e$, the carrier discrepancy has the exact closed form $O_{g',ij}(H) - O_{g,ij}(H) = (w_{ij}/2)[H_{jj}/(g_j g'_j) - H_{ii}/(g_i g'_i)]$ with $w_{ij} = g_i e_j - g_j e_i$ (depending only on $\mathrm{diag}\,H$); the carrier depends only on the ray of $g$, so a base defect splits into an invisible radial part and a visible wedge part, and a gauge step executed at a defective base is genuine state damage, not representable as pure representation motion (attribution theorem).
**Status.** machine-verified
**Evidence.** `cella:research/campaigns/G02_two_species_account/stage_b/battery_stage_b.py` · `cella:research/campaigns/G02_two_species_account/stage_b/STAGE_B_CLOSE.md` · `cella:research/campaigns/G02_two_species_account/stage_b/PREREG.md`
**Connections.** (none recorded)

### E-0147 · Clairaut/Schwarz symmetry defect as an exact residue account
**Corpus alias.** called "Clairaut defect account" in source material
**In plain terms.** When mixed second partial derivatives are computed by exact rational sampling on a lattice rather than in the continuum, the classical Clairaut/Schwarz symmetry can fail; that failure is not a loose numerical artifact but equals, exactly, a signed difference of two residue sums, with nothing left unexplained.
**Precise statement.** In exact rational arithmetic sampled on a lattice, the observed defect in equality of mixed second partial derivatives (the finite-sampling failure of Clairaut/Schwarz symmetry) equals exactly a signed difference of two residue sums — an exact algebraic accounting of the discretization defect with zero unexplained residual.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md`
**Connections.** (none recorded)

### E-0143 · Defect-species asymmetry and quotient laws
**Corpus alias.** called "asymmetry law", "no multiplicative escape", "fixed-base additivity" in source material
**In plain terms.** A defective gauge-parameter direction stays firmly on the representation side of the ledger and never contaminates reconstruction, whereas a defective base point does contaminate measurement; at a fixed, regular base the state quotient is additive on representatives, and even a multiplicative perturbation of the function turns out, at the level of the jet, to be an additive correction to the Hessian — so nothing on the covered class can dodge additive accounting by going multiplicative.
**Precise statement.** A defective gauge-parameter direction stays representation-species ($G_g(a+d) = G_g(a) + G_g(d)$ in the gauge image, leaving reconstruction untouched) while a defective base point generates measurement-species contamination; at fixed regular base the state quotient is additive on representatives, with base drift crossed exactly by the F1 correction; relative-error chains compose additively exactly when residues are evaluated at the current input, and a multiplicative perturbation $\mu = 1 + a^Tx$ of the function lands additively at the jet level, $\mathrm{Hess}(\mu F)|_0 = H + ga^T + ag^T$ — so no multiplicative escape from additive accounting occurs on the covered class.
**Status.** machine-verified
**Evidence.** `cella:research/campaigns/G02_two_species_account/stage_c/battery_stage_c.py` · `cella:research/campaigns/G02_two_species_account/stage_c/STAGE_C_CLOSE.md` · `cella:research/campaigns/G02_two_species_account/stage_c/PREREG.md`
**Connections.** (none recorded)

### E-0144 · Dyadic death: 2-adic valuation collapse of exact-rational orbits
**Corpus alias.** called "dyadic death" in source material
**In plain terms.** When a floating-point-derived orbit is refined step by step into exact rationals, its denominators eventually collapse, and the point at which they collapse coincides exactly with the classical rule that an integer sequence collapses once its 2-adic valuation reaches the window size.
**Precise statement.** Under repeated exact-rational refinement of a floating-point-derived orbit, the observed denominator collapse coincides exactly with the classical rule that an integer sequence collapses once its 2-adic valuation reaches the window size — the exact-rational orbit inherits the 2-adic valuation threshold law of the corresponding integer sequence.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md`
**Connections.** (none recorded)

### E-0145 · Exact-parameter account theorem (T-A)
**Corpus alias.** called "two-species account", "exact-parameter theorem T-A" in source material
**In plain terms.** For exact, regular inputs, it does not matter in what order you interleave measurement-defect corrections and representation-gauge corrections — the final combined account comes out the same, invariants of the corrected state carry no leftover representation drift, and the two ways of splitting the error (by pedigree, or geometrically) convert into each other by an explicit formula; the whole exact-parameter class has zero holonomy.
**Precise statement.** For exact regular $g$, every interleaving of measurement-defect translations ($E \in \mathrm{Sym}_n$) and representation translations (through the gauge generator $G_g$) produces the same canonical account $H_{\mathrm{final}} = H_0 + \rho_M + G_g(\rho_R)$ independent of ordering; the corrected carrier $O(H_{\mathrm{final}} - \rho_M) = O(H_0)$ exactly, invariants of the corrected state are free of $\rho_R$, the pedigree and geometric splittings are exactly interconvertible via $\alpha(D) = \rho_R + a^*(\rho_M)$, and the exact-parameter class has zero holonomy — proved symbolically at $n=3,4,5$ and over all 720 interleavings of a six-step exact chain.
**Status.** machine-verified
**Evidence.** `cella:research/campaigns/G02_two_species_account/stage_a/battery_stage_a.py` · `cella:research/campaigns/G02_two_species_account/stage_a/STAGE_A_CLOSE.md` · `cella:research/campaigns/G02_two_species_account/stage_a/PREREG.md` · `cella:research/campaigns/G02_two_species_account/BRIEF.md`
**Connections.** (none recorded)

### E-0152 · Exact rational inertia classifier (Sylvester's law of inertia)
**Corpus alias.** called "exact rational inertia classifier" in source material
**In plain terms.** The signature type (how many positive, negative, and zero directions) of a symmetric bilinear form over the rationals can be read off by exact congruence reduction using only $1\times1$ and $2\times2$ pivots, with no floating-point eigendecomposition anywhere, and this works even when the quadratic part degenerates.
**Precise statement.** Symmetric-form inertia over $\mathbb{Q}$ is computed exactly by congruence reduction with $1\times1$ and $2\times2$ (hyperbolic) pivots and Sylvester's law of inertia, with no floating eigendecomposition; degenerate quadratic parts still yield a certified $(\mathrm{rank}, \mathrm{signature}, \mathrm{nullity})$, and further classification along null directions is a separately typed outcome beyond the quadratic jet.
**Status.** proved
**Evidence.** `cella:docs/architecture/CELLA_ARCHITECTURE_v1.3.md` · `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2_DELTA.md` · `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r1_DELTA.md`
**Connections.** (none recorded)

### E-0146 · Floor doctrine: coefficient data before spectral data
**Corpus alias.** called "floor doctrine" in source material
**In plain terms.** Anything that can be settled from coefficient-level data — traces, symmetric functions, determinants, characteristic-polynomial coefficients — is polynomial in the input and exactly replay-certifiable, and this cheap layer is exhausted before ever touching spectrum-level facts such as root ordering or selection, which are used only when the claim is genuinely about roots as such.
**Precise statement.** Coefficient-level invariants (traces, elementary symmetric functions, determinants, characteristic-polynomial coefficients) are polynomial in the input and exactly replay-certifiable, and are exhausted before any spectrum-level access (real root isolation, ordering, selection), which is used only when the claim concerns roots as such — an invariant-theoretic hierarchy separating symmetric-function data from spectral data.
**Status.** proved
**Evidence.** `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2_DELTA.md`
**Connections.** (none recorded)

### E-0149 · Owned holonomy and the residue ledger
**Corpus alias.** called "owned holonomy", "TwoSum", "residue ledger" in source material
**In plain terms.** If two calculation routes should reach the same true value and every floating-point subtraction along both routes is tracked exactly by an error-free transform, then the discrepancy between the two routes' final values equals exactly, in $\mathbb{Q}$, the difference of their residue accounts; it vanishes on the all-exact class, provably fails if a residue term is dropped, and — perhaps surprisingly — a route pair can show zero net discrepancy while still carrying nonzero individual ledgers.
**Precise statement.** For two evaluation routes to the same true quantity with floating-point subtractions tracked exactly by the TwoSum error-free transform, the value discrepancy equals exactly, in $\mathbb{Q}$, the difference of the routes' residue accounts ($v_A - v_B = \rho_B - \rho_A$); it vanishes identically on the all-exact class, fails provably if one residue is dropped, and in mixed float/exact chains the representation ledger is order-invariant while the value gap equals the measurement-ledger gap exactly — with a certified fixture class showing zero holonomy with nonzero ledgers (zero holonomy does not imply a trivial ledger).
**Status.** machine-verified
**Evidence.** `cella:research/verification/recert_holonomy.py` · `cella:research/campaigns/G02_two_species_account/stage_c/battery_stage_c.py` · `cella:research/campaigns/G02_two_species_account/stage_0/RC3_HOLONOMY_NOTE.md` · `cella:research/campaigns/G02_two_species_account/stage_c/STAGE_C_CLOSE.md`
**Connections.** (none recorded)

### E-0150 · Real emptiness of semialgebraic sets: Krivine–Stengle preordering certificate
**Corpus alias.** called "REAL_EMPTY_PREORDERING" in source material
**In plain terms.** To certify that a system of polynomial equalities and inequalities has no real solution, the correct general recipe allows arbitrary polynomial multipliers on the equality constraints and requires sums of squares only on products of the inequality constraints; a stronger-looking recipe that demanded every multiplier be a sum of squares is wrong in general and only valid under an extra, separately certified boundedness (Archimedean) hypothesis.
**Precise statement.** Real emptiness of a semialgebraic set $\{f_i = 0, g_j \ge 0\}$ is certified in general by a Krivine–Stengle preordering identity $-1 = \sum h_i f_i + \sum_\alpha \sigma_\alpha \prod_j g_j^{\alpha_j}$ with arbitrary polynomial multipliers on the equalities and sums of squares only on the inequality products; the all-multipliers-SOS (quadratic-module) form is valid only under a certified Archimedean hypothesis — correcting an earlier formula that wrongly required every multiplier to be a sum of squares.
**Status.** proved
**Evidence.** `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r_DELTA.md`
**Connections.** B-041

### E-0141 · Regular sequences from fresh-variable monic generators
**Corpus alias.** called "fresh-variable monic sequence" in source material
**In plain terms.** If you build a sequence of polynomial generators such that each one is monic in a variable that has not appeared in any earlier generator, that sequence is automatically a regular sequence over any coefficient ring at all — no domain hypothesis is needed — and this gives a clean structural route to exact complete-intersection degree counts.
**Precise statement.** A generator sequence in which each element is monic in a fresh variable not occurring in earlier elements is a regular sequence over any coefficient ring (a monic polynomial in a fresh variable is a non-zero-divisor with no domain hypothesis), giving structural regular-sequence certificates for complete-intersection degree counts.
**Status.** proved
**Evidence.** `cella:docs/architecture/CELLA_ARCHITECTURE_v1.3.md` · `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1.0.md` · `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r_DELTA.md`
**Connections.** (none recorded)

### E-0151 · Restricted composition lemma for accounted arithmetic
**Corpus alias.** called "restricted composition lemma", "accounted arithmetic" in source material
**In plain terms.** For the two specific straight-line evaluation programs used by the period kernels, the signed local arithmetic errors and the nonlinear cross-terms coming from reciprocal and square-root operations combine into an exact decomposition of each evaluation's full error into "what was read" plus "what was accounted for," up to one explicitly bounded leftover term, with exact positivity witnesses discharging every domain obligation along the way.
**Precise statement.** For the two fixed straight-line evaluation programs of the period kernels, signed local arithmetic defects and the nonlinear cross terms of reciprocal and square-root operations compose to an exact reading-plus-account decomposition of each evaluation DAG, up to one named rigorously bounded terminal remainder, with conservative exact domain-positivity witnesses (e.g. $P_+ \ge 1/8$) discharging every intermediate-domain obligation.
**Status.** demonstrated
**Evidence.** `cella:engine/src/cella/native_periods/account.py` · `cella:engine/src/cella/native_periods/quadrature.py` · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_BUILD_SPEC_v1.0.md`
**Connections.** B-045

### E-0153 · Termination measure for stratification descent (Noetherian induction)
**Corpus alias.** called "termination measure", "zero-divisor SPLIT", "V(sqrt(I)) order" in source material
**In plain terms.** A case-split descent algorithm over an ideal's zero locus (a STOP/DESCEND/SPLIT decision tree) is proved to terminate by Noetherian induction on the closed sets $V(\sqrt I)$ under strict inclusion; dimension cannot serve as the measure of progress, since an explicit example splits two lines meeting at a point into two lines of the same dimension, and a zero-divisor witness $gh \in \sqrt I$, with $g, h \notin \sqrt I$, proves the split $V(I) = V(I+\langle g\rangle) \cup V(I+\langle h\rangle)$ with both children strictly smaller, without ever computing minimal primes.
**Precise statement.** Termination of a stratification descent (STOP/DESCEND/SPLIT case tree over an ideal's zero locus) is proved by Noetherian induction on $V(\sqrt I)$ under strict closed inclusion, with non-membership witnesses certifying strict decrease on both DESCEND and SPLIT edges; dimension cannot serve as the primary measure — an explicit counterexample (two lines through a point split into two lines, both dimension 1) shows a zero-divisor SPLIT need not lower dimension — and the zero-divisor certificate $gh \in \sqrt I$, $g,h \notin \sqrt I$ proves $V(I) = V(I+\langle g\rangle) \cup V(I+\langle h\rangle)$ with both children proper, without computing minimal primes.
**Status.** proved
**Evidence.** `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r1_DELTA.md` · `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r_DELTA.md` · `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2_DELTA.md`
**Connections.** B-042

## Further established results

- A coefficient object polynomial of known degree $k$ in a parameter is exactly reconstructed by evaluation at $k+1$ integer nodes and an exact Vandermonde solve, certified by replaying the defining identity. Status: proved. Evidence: `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2_DELTA.md`
- A decidable structural factorability predicate over an operation-DAG was proposed as the audit's most novel computational item, its evidence base was later invalidated, and an equivalent characterization line (type-only predicate plus additive-closure analysis) was set aside in favour of object-level multi-channel invariants; the predicate remains an open re-derivation target. Status: open. Evidence: `cella:archive/pre-canon/LEVER_AUDIT.md` · `cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md`
- A finite quotient/truncation negative-membership certificate (N2) requires the certified subspace to contain the entire image of the ideal under the quotient map, not merely sampled elements. Status: proved. Evidence: `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r_DELTA.md`
- A ring automorphism with generator-wise containment $\sigma(f_i) \in I$ forces $\sigma(I) = I$ by Noetherian ascending-chain stabilization; outside the Noetherian setting the inverse containment must be checked explicitly. Status: proved. Evidence: `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r_DELTA.md`
- A route-selection kernel natively reproduces, as exact re-checks, previously established anchor values: parity-matrix ranks 10 and 15, the keystone channel-triple anchor $-1/5625$, the parity-fixed coefficient $-14$ at $m=2$, a Sturm root count of 0, a Newton-corner value $-84$ with balanced support 2, and the Lorentzian signature $(2,1)$ of $2I - J$. Status: machine-verified. Evidence: `cella:engine/tests/gate_pathfinder_typed_core.py` · `cella:engine/tests/gate_pathfinder_providers_geometry.py` · `cella:engine/tests/gate_pathfinder_providers_kummer.py` · `cella:docs/pathfinder/BUILD_REPORT_2026-07-12.md`
- A separating ring-map non-membership witness (N1) may target the base field only when a rational point exists; otherwise a certified algebraic extension or structured quotient is required — treating rational-point existence as a theorem is a recurring trap. Status: proved. Evidence: `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r1_DELTA.md`
- An earlier termination argument for the stratification descent (holonomy-readout classification without a strict-decrease proof for SPLIT, then dimension as primary measure) was refuted in two rounds before the closed-set measure was proved. Status: refuted. Evidence: `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2_DELTA.md` · `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r_DELTA.md`
- Certificate warrant axes compose per-axis by explicit tables rather than an unqualified lattice meet, with the proof DAG retained, comparison-only absorbing, and any pinned-unverified dependency forcing the relative-certificate state. Status: proved. Evidence: `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r1_DELTA.md`
- Certified integration uses composite Simpson quadrature on dyadic panels with the classical fourth-derivative remainder bound and bisection under budget, mesh agreement serving only as a diagnostic. Status: demonstrated. Evidence: `cella:engine/src/cella/native_periods/quadrature.py` · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_BUILD_SPEC_v1.0.md`
- Channel displacements under gauge composition are non-additive (witness $dC(a_1+a_2) \ne dC(a_1) + dC(a_2)$ in exact rationals), which is why the residue ledger must carry the gauge parameter explicitly. Status: machine-verified. Evidence: `cella:research/campaigns/G02_two_species_account/stage_a/battery_stage_a.py` · `cella:research/campaigns/G02_two_species_account/BRIEF.md`
- Eight mathematical gaps are explicitly open across the corpus: projective front-face coefficient classification, codimension $\ge 3$ Newton corner laws, promotion of generic augmented wreath closure to a rotated function-field closure, iterated intermediate wreaths for non-coprime coupled trinomials, nonemptiness of higher-codimension collision strata, native certified elliptic third-kind evaluation, general-$(n,r)$ loss-shape carrier decomposition for $n \ge 5$, and wild (residue characteristic 2) inertia. Status: open. Evidence: `cella:docs/pathfinder/GAP_LEDGER.md`
- The G0.2 two-species-account conjecture is demonstrated on its covered class (order-2 symmetric-tensor slot, translation actions, rational data, fixed or F1-corrected drifting base) with every dependency re-proven and byte-stable double runs throughout. Status: demonstrated. Evidence: `cella:research/campaigns/G02_two_species_account/stage_c/battery_stage_c.py` · `cella:research/campaigns/G02_two_species_account/stage_c/STAGE_C_CLOSE.md`
- The proposed identification of the Kummer parity matrix as a holonomy matrix of one gauge-fibre operator unifying the cover, gauge and chart arms was withdrawn: resemblance without an exhibited intertwiner does not license identification, and each arm's content is scoped to its own domain. Status: refuted. Evidence: `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2_DELTA.md` · `cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r_DELTA.md`

## Newly catalogued results

### Theorems, propositions, corollaries, lemmas

**U-0759 · Good-specialization certificate route** — a carefully chosen good rational specialization can give an independent certificate route: if a specialized closure group reaches the full permitted upper bound, then, after recording good-specialization hypotheses, it forces generic maximality; useful as a certificate but not a replacement for the generic divisor/Kummer explanation.
Tag: (none recorded)
Source: `cella:docs/files/GALOIS_K_ELLIPSE_STRATEGIC_DIRECTION_MEMO_2026-07-10.md`

**U-0829 · Holonomy is not literally $A_c$** — the earlier conjecture that holonomy equals $A_c$ cannot hold literally because $A_c$ is continuous while monodromy is discrete; the honest bridge would relate $A_c$'s residue near a boundary to monodromy cycle type.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

### Definitions and notation

**U-1212 · Scoring axes** — Proof (PROVEN / CERTIFIED / EMPIRICAL / OPEN), Transfer (distance from theorem to running sensor, 0-3), Blindness statement (ships a provable can't-see set), Invariance (ships a provable can't-move-it group), Prior-art (CLEAR / ADJACENT / SWEEP OWED), and Reuse (how many engine layers consume it).
Tag: (none recorded)
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-1228 · Standing selection rule (high-lever criterion)** — the tell for a high lever is derived impossibility plus constructive completion in one object; candidates are scored against that pattern first, and levers with only elegance and no blindness statement are presumption, not product; re-rank at every proof-status change.
Tag: (none recorded)
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

### Formulas, constructions, examples

**U-1205 · ROI formula** — $\mathrm{ROI} = \text{novelty potential} + \text{proof accessibility} + \text{structural depth} + \text{reuse} - \text{ambiguity}$.
Tag: (none recorded)
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-0764 · T·S sheet certificate** — $T_+S_+ = -T_-S_- = \sqrt\Delta/2M$, verified True/True.
Tag: "verified"
Source: `cella:docs/files/RESEARCH_LOG.md`

**U-1266 · Two-species residue account (M + R)** — transport is PROVEN; single-account composition is a design conjecture; scored at Transfer 0 (is the substrate of the layer), Blindness "yes by construction," Prior-art ADJACENT (arithmetic known, account discipline candidate-new), Reuse L0 (everything); Gate G0.2 certifies or refutes it, the highest structural stake in Layer 0.
Tag: "transport PROVEN; single-account composition = DESIGN CONJECTURE"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

## The shelf — reusable formulas, definitions & notation

**U-1205 · ROI formula** (formula) — $$\mathrm{ROI} = \text{novelty potential} + \text{proof accessibility} + \text{structural depth} + \text{reuse} - \text{ambiguity}.$$
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-1212 · Scoring axes** (definition) — **Proof** — status of the load-bearing statement: PROVEN / CERTIFIED (exact, finite) / EMPIRICAL / OPEN. **Transfer** — distance from theorem to running sensor: 0 (is the sensor) → 3 (research programme away). **Blindness stmt** — does the lever ship a provable can't-see set? (Required for the credibility story.) **Invariance** — does it ship a provable can't-move-it group? **Prior-art** — proximity of adjacent literature: CLEAR / ADJACENT (named) / SWEEP OWED. **Reuse** — how many engine layers consume it.
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-1228 · Standing selection rule (high-lever criterion)** (definition) — The tell for a high lever is **derived impossibility + constructive completion** in one object. Score candidates against that pattern first; levers with only elegance and no blindness statement are presumption, not product. Re-rank at every proof-status change; an OPEN → PROVEN move in Tier 2 usually outranks polishing anything in Tier 1.
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-0764 · T·S sheet certificate** (formula) — $$T_+S_+ = -T_-S_- = \frac{\sqrt\Delta}{2M},$$ verified True/True.
Source: `cella:docs/files/RESEARCH_LOG.md`

## Open problems & live directions

- B-041 (settled): the correct general real-emptiness certificate is the Krivine–Stengle preordering form with arbitrary equality multipliers, quadratic-module form only under certified Archimedeanity — the all-multipliers-SOS formula is withdrawn as wrong, not merely loose.
- B-042 (settled): the correct well-founded measure for the stratification descent is $V(\sqrt I)$ under strict closed inclusion, with dimension demoted to a heuristic after a refuting counterexample.
- B-043 (live): whether membership in a computational factoring class is decidable in advance from the operation-DAG, or only discoverable empirically, remains open after the proposed decidable predicate's evidence base was invalidated — a clean re-derivation target: prove or refute decidability of structural factorability of expression DAGs, with an independent referee check.
- B-044 (settled): the proposed identification of the Kummer/cover, gauge, and chart arms as three readouts of one gauge-fibre holonomy operator is withdrawn, each arm scoped to its own domain; it would only reopen with an explicit intertwiner.
- B-045 (live): whether the restricted composition lemma proved for the two fixed period-kernel programs generalizes to a general certified-arithmetic composition calculus for arbitrary straight-line programs remains open and deferred.

## Sources

`cella:docs/architecture/CELLA_ARCHITECTURE_v1.3.md`
`cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1.0.md`
`cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2_DELTA.md`
`cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r_DELTA.md`
`cella:docs/architecture/CELLA_PATHFINDER_KERNEL_ARCHITECTURE_v1_2r1_DELTA.md`
`cella:research/campaigns/G02_two_species_account/stage_a/battery_stage_a.py`
`cella:research/campaigns/G02_two_species_account/stage_a/STAGE_A_CLOSE.md`
`cella:research/campaigns/G02_two_species_account/stage_a/PREREG.md`
`cella:research/campaigns/G02_two_species_account/BRIEF.md`
`cella:research/campaigns/G02_two_species_account/stage_b/battery_stage_b.py`
`cella:research/campaigns/G02_two_species_account/stage_b/STAGE_B_CLOSE.md`
`cella:research/campaigns/G02_two_species_account/stage_b/PREREG.md`
`cella:research/campaigns/G02_two_species_account/stage_c/battery_stage_c.py`
`cella:research/campaigns/G02_two_species_account/stage_c/STAGE_C_CLOSE.md`
`cella:research/campaigns/G02_two_species_account/stage_c/PREREG.md`
`cella:research/campaigns/G02_two_species_account/stage_0/RC3_HOLONOMY_NOTE.md`
`cella:research/verification/recert_holonomy.py`
`cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md`
`cella:engine/src/cella/native_periods/account.py`
`cella:engine/src/cella/native_periods/quadrature.py`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_BUILD_SPEC_v1.0.md`
`cella:archive/pre-canon/LEVER_AUDIT.md`
`cella:docs/files/GALOIS_K_ELLIPSE_STRATEGIC_DIRECTION_MEMO_2026-07-10.md`
`cella:docs/files/RESEARCH_LOG.md`
`cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`
`cella:docs/pathfinder/GAP_LEDGER.md`
`cella:engine/tests/gate_pathfinder_typed_core.py`
`cella:engine/tests/gate_pathfinder_providers_geometry.py`
`cella:engine/tests/gate_pathfinder_providers_kummer.py`
`cella:docs/pathfinder/BUILD_REPORT_2026-07-12.md`
