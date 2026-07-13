# Inverse-channel metrics on thermodynamic state spaces

**Teaching overview**

A thermodynamic fundamental relation — mass (or internal energy) as a
function of extensive charges such as entropy, angular momentum, and electric
charge — carries a natural family of Riemannian metrics built from its second
derivatives, used to read off phase-transition loci as curvature
singularities. The classical members of that family (Weinhold, Ruppeiner,
Quevedo's geometrothermodynamics, "GTD") place a pole at the heat-capacity
divergence (the Davies point) and are otherwise blind to the physical role
boundaries — extremality, zero spin, zero charge — where the underlying
black-hole or fluid system genuinely degenerates. The body of work catalogued
here builds an alternative metric on the same state space (the source
material's internal name is the DBP metric, built by inverting rather than
summing the output-role coupling curvatures before assembling the line
element) whose curvature is finite exactly where GTD's is singular (the
Davies surface) and singular exactly on the physical role boundaries that
GTD's curvature misses.

At the two-charge level (Kerr, Reissner–Nordström, van der Waals) this
channel-inverse metric $g^{\mathrm{DBP}}=-h^{-1}$ is worked out completely: it
is positive-definite by construction, its Davies point coincides with a
partial-isotropy locus where two output-role coupling curvatures become
equal, and its curvature obeys a clean complementarity law against GTD-II —
order-2 poles for GTD-II on the transition locus against order-3 poles for
the DBP metric on generic role boundaries and order-4 poles on
reflection-fixed role boundaries, with the physical boundaries appearing as
plain chart singularities rather than built in by hand.

Extending the construction to three charges (Kerr–Newman, adding electric
charge) is not automatic, and much of the catalogued material is the record
of that search: a sequence of named candidate constructions (sum-then-invert,
carrier-pullback, output-channel-norm-inverse, and the elementary pair-channel
inverse) are tried and, except the last, refuted — each failure diagnosed for
a specific structural reason, chiefly that aggregating several coupling
channels by a positive norm before inverting is "zero-blind": it can mask an
individually vanishing channel that the reflection-fixed order-4 pole
structurally depends on. The surviving construction is a one-parameter
weighted family $g_F(u)$ (equivalently $g_F(\eta)$ in the later consolidating
account) built from mass–role couplings and a role–role coupling; a selection
theorem singles out the single member $u=0$, discarding the role-role channel
entirely, as the unique choice that is both positive-definite and free of
spurious interior curvature poles on the physical wedge $W_+$.

For that selected Kerr–Newman metric $g_F(0)$, the catalogued results
establish rationality (all radicals from $M=\sqrt U$ cancel, so the metric
entries and curvature are rational in $(S,J,Q,\pi)$), interior regularity
(the curvature's only singular support in the closure is the three role
divisors $T=0$, $\Omega=0$, $\Phi_e=0$), a mass-charge coupling zero-locus
theorem restricting the domain to the outer physical wedge, and the exact
"3/4/4" complementarity law itself: pole order 3 at the extremal divisor with
a coefficient certified negative by a Sturm-sequence argument, and pole order
4 at each reflection-fixed divisor with a universal $-14/B$ coefficient. At
the Schwarzschild corner where the two reflection-fixed faces meet, the
curvature does not simply add the two face behaviours: it forms a Newton
wedge whose mildest direction (order 2, on the balanced diagonal) is strictly
below either face, with a genuinely mixed, non-additive excess term.

A separate strand records how the $n=2$ story closes arithmetically: under
the rescaling $S=2\pi\sigma$ the Kerr Christodoulou relation becomes a
polynomial constraint, making the whole $n=2$ inverse-channel pipeline
rational, which separates a frame-robust "structure tier" from a
frame-pinned "retrodiction tier" carrying the original $\pi$-dependent
coefficients. Several catalogued units come from the draft
`cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`,
which presents a later, consolidating account of the Kerr–Newman selection
theorem, the interior-regularity corollary, and the open-stratum
complementarity theorem; that draft spine is presented here as the framing
account of those results, with the underlying realization
(`cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`)
cited as its origin, per the corpus's own absorption map. Whether a canonical, coordinate-free
carrier-pullback construction can reproduce the same complementarity law at
$n=3$ — which would replace the selection theorem's case-by-case
argument with a forced, all-$n$ construction — was left an open, live
question.

## Entries

### E-0094 · Davies point as a partial-isotropy locus; physical boundaries as chart singularities (Kerr, n=2)
**Corpus alias.** called "Davies partial isotropy" and "boundaries for free" in source material
**In plain terms.** The point where the classical heat-capacity divergence occurs turns out to be exactly the point where two of the metric's output-role coupling curvatures happen to coincide, and separately, the physical boundaries of the Kerr wedge (extremality, zero spin) fall out automatically as singularities of the role-chart construction, without any conformal-factor engineering to put them there.
**Precise statement.** The Davies point of the Kerr surface lies exactly on the partial-isotropy locus where two output-role coupling curvatures coincide ($\kappa_{c,D}=\kappa_{c,P}$), while the two role-singular loci of the role-chart construction reproduce exactly the extremal and Schwarzschild physical boundaries.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/papers/current/role_channel_anisotropy.pdf` · `cella:archive/Reference_Material/papers/current/gtd_vs_dbp.pdf` · `cella:archive/Reference_Material/Theorems and Papers Library/files/role_channel_anisotropy.pdf`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0093 · DBP channel-inverse metric and its 3/4/4 complementarity law with GTD-II (n=2)
**Corpus alias.** called "DBP metric $g^{\mathrm{DBP}}$" and "complementarity law" in source material
**In plain terms.** A metric built by inverting the output-role coupling curvatures (rather than summing them) is positive-definite by construction and, across three different physical surfaces, its curvature blows up at exactly the boundaries where the surface's role structure genuinely degenerates — order 3 generically, order 4 when a boundary carries an extra reflection symmetry — while remaining finite at the ordinary heat-capacity transition where the classical (GTD-II) curvature blows up instead.
**Precise statement.** The DBP channel-inverse metric $g^{\mathrm{DBP}}=-h^{-1}$ (with $h=\sum_i\kappa_{c,i}\,dE^i\otimes dE^i$ built from output-role coupling curvatures) is positive-definite by construction, and across Kerr, Reissner–Nordström and van der Waals surfaces its curvature diverges with order 3 on generic role boundaries and order 4 on reflection-fixed boundaries while staying finite at the Davies transition — singular loci exactly disjoint from GTD-II's. On Kerr the structural facts (Christodoulou relation, boundary identifications, Davies criterion $3J^4+6J^2\sigma^2-\sigma^4=0$, positive-definiteness) are re-derived from independent code.
**Status.** machine-verified
**Evidence.** `cella:research/verification/recert_gtd_dbp_n2.py` · `cella:archive/Reference_Material/papers/current/gtd_vs_dbp.pdf` · `cella:archive/Reference_Material/Theorems and Papers Library/files/gtd_vs_dbp.pdf` · `cella:research/verification/lead7_test1_candD_n2.py` · `cella:research/reports/LEAD7_pole_orders.md`
**Relationship to classical.** flagged for nomenclature mapping N-028, but that row is not yet populated in the supplied data.
**Connections.** (none recorded)

### E-0088 · Double-reflection corner Newton wedge at the Schwarzschild point (Kerr-Newman)
**Corpus alias.** called "double-reflection corner", "Newton wedge", and "mixed-channel excess" in source material
**In plain terms.** At the point where the Kerr–Newman thermodynamic surface's two singular "spin" and "charge" reflection faces meet (the Schwarzschild corner), the curvature blow-up is not simply the sum of what each face alone would give: approaching through both zeros at once produces a strictly milder singularity, and even that mildest value is not the naive two-face superposition.
**Precise statement.** At the corner $\Omega=\Phi_e=0$ where the two order-4 reflection faces meet, along the approach $Q=\epsilon$, $J=\rho\,\epsilon^{a}$ the curvature blow-up order is $m(a)=\max(4a-2,\,4-2a)$, a Newton wedge with minimum order 2 attained only on the balanced diagonal $a=1$; the corner is thus strictly milder than either face, and the balanced-diagonal value is not the two-face superposition $\kappa_\Omega\rho^{-4}+\kappa_\Phi\rho^2$ but carries a nonzero mixed-channel excess term.
**Status.** machine-verified
**Evidence.** `cella:research/verification/lead7_test9_corner.py` · `cella:research/reports/LEAD7_retrodiction_n3.md` · `cella:research/paper/lead7_kn_n3_dbp_metric.tex` · `cella:docs/files/lead7_kn_n3_dbp_metric_v2.pdf` · `cella:research/campaigns/LEAD7_dbp_metric/BRIEF.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0089 · GTD-II curvature poles at the Davies locus with extremal blindness (Kerr, n=3)
**Corpus alias.** called "GTD-II curvature" and "extremal blindness" in source material
**In plain terms.** The classical geometrothermodynamics curvature for the Kerr fundamental relation has an exact, fully factored denominator that vanishes only at the ordinary heat-capacity transition, not at extremality — so this curvature simply cannot see the extremal boundary, and the same blindness persists in the three-charge (Kerr–Newman) case.
**Precise statement.** For the Kerr fundamental relation, the Gaussian curvature of the conventional GTD-II equilibrium metric has denominator factoring exactly as $S(48\pi^4J^4+24\pi^2J^2S^2-S^4)^2$ — a double pole precisely on the Davies heat-capacity locus — and is not divisible by the extremal factor $S^2-4\pi^2J^2$, so GTD-II curvature is finite ("blind") on the extremal boundary; the analogous $n=3$ computation gives a single physical double pole on the $n=3$ Davies locus with the same extremal blindness.
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/papers/current/gtd_vs_dbp.pdf` · `cella:archive/Reference_Material/Theorems and Papers Library/files/gtd_vs_dbp.pdf`
**Relationship to classical.** flagged for nomenclature mapping N-058, but that row is not yet populated in the supplied data.
**Connections.** (none recorded)

### E-0090 · Mass-charge coupling zero-locus theorem (Kerr-Newman)
**Corpus alias.** called "mass-charge coupling zeros" and "outer physical wedge" in source material
**In plain terms.** On the physically sensible (outer, positive-temperature) branch of the Kerr–Newman surface, none of the metric's mass-coupling terms ever vanish or blow up in the interior; they only degenerate exactly at the surface's own role boundaries. This fails on the unphysical inner branch, which is why the theorem is stated only on the outer wedge.
**Precise statement.** On the outer physical wedge $W_+=\{S,J,Q>0,\,U_S>0\}$ of the Kerr–Newman relation $M^2=U(S,J,Q)$, every mass-charge coupling $\Lambda_{i,\{M,j\}}=2M(U_{ii}U_j-U_iU_{ij})/U_i^3$ is finite and nonzero, with zeros and poles in the closure supported exactly on the role divisors $\{J=0\}\cup\{Q=0\}\cup\{U_S=0\}$, proved by positive-coefficient factorizations of all six numerators; the domain restriction is sharp — an explicit inner-branch point with $\mathrm{disc}>0$ has a vanishing coupling numerator.
**Status.** machine-verified
**Evidence.** `cella:research/verification/lead7_test4_masscharge_zeros.py` · `cella:research/reports/LEAD7_masscharge_zeros_theorem.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** B-027

### E-0095 · n=3 complementarity law with Sturm-certified reflection and extremal coefficients (Kerr-Newman)
**Corpus alias.** called "3/4/4 complementarity law", "$C_{\mathrm{ext}}$", "$C_\Omega$", "$C_\Phi$" in source material
**In plain terms.** For the selected Kerr–Newman metric, the curvature's blow-up orders at the three physical boundaries are exactly 3 (extremal) and 4 (spin-zero, charge-zero), with the leading coefficients available in closed rational form; the sign of the trickiest one (the extremal coefficient) is pinned down over the whole boundary edge by an exact Sturm-sequence sign certificate, not by sampling.
**Precise statement.** The scalar curvature of the Kerr–Newman mass-charge inverse-channel metric has exact integer pole orders 3 at the extremal divisor $T=0$ and 4 at each reflection-fixed divisor $\Omega=0$ and $\Phi_e=0$, with reflection coefficients $C_\Omega(S,Q)$ and $C_\Phi(S,J)$ in exact closed rational form (each of shape $-14/B$, vanishing exactly at the extremal corner) and the extremal coefficient $C_{\mathrm{ext}}=\tfrac1{A_2}\partial_S\log(G_JG_Q)|_{\mathrm{ext}}$ proved strictly negative on the whole open extremal edge via positive-coefficient factorizations and Sturm-sequence certificates in the graph-normalized chart (which reproduces the pinned coefficient $-0.0660176096$ to 10 digits).
**Status.** machine-verified
**Evidence.** `cella:research/verification/lead7_test5_pole_orders_n3.py` · `cella:research/verification/lead7_test6_pole_coeffs_n3.py` · `cella:research/verification/lead7_test7_extremal_coeff_n3.py` · `cella:research/verification/lead7_test8_extremal_gate_graphnorm.py` · `cella:research/reports/LEAD7_retrodiction_n3.md` · `cella:research/paper/lead7_kn_n3_dbp_metric.tex` · `cella:docs/files/lead7_kn_n3_dbp_metric_v2.pdf` · `cella:research/verification/lead7_test8_extremal_gate.py` · `cella:research/verification/lead7_test8_extremal_gate_replacement.py` · `cella:research/campaigns/LEAD7_dbp_metric/BRIEF.md` · `cella:research/reports/LEAD7_pole_orders.md` · `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
**Relationship to classical.** flagged for nomenclature mapping N-017, but that row is not yet populated in the supplied data.
**Connections.** B-029

### E-0097 · Rational Christodoulou rescaling and tower closure for the n=2 pipeline (Kerr)
**Corpus alias.** called "tower closure" and "structure tier vs retrodiction tier" in source material
**In plain terms.** Rescaling the entropy coordinate turns the Kerr fundamental relation into a polynomial equation with no leftover transcendental factor, so the whole curvature pipeline can be checked using only rational (or, in general, quadratic-irrational) arithmetic; the coefficients in this rescaled frame are a different bookkeeping convention from the original ones, so results are tracked in two separate tiers to keep that distinction visible.
**Precise statement.** Under the rescale $S=2\pi\sigma$ the Kerr Christodoulou relation becomes the polynomial constraint $2\sigma M^2-\sigma^2-J^2=0$, making the fundamental relation, wedge and extremal/Davies loci fully rational, so the $n=2$ inverse-channel pipeline through the curvature scalar closes over $\mathbb Q$ at rational fixtures and over $\mathbb Q(\sqrt d)$ generally; quantities in the rescaled frame are a different gauge from the original $\pi$-frame coefficients, splitting verification into a frame-robust structure tier and a frame-pinned retrodiction tier.
**Status.** machine-verified
**Evidence.** `cella:research/reports/RC5_SCOPING.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0091 · Rationality and interior regularity of the selected inverse-channel metric (Kerr-Newman)
**Corpus alias.** called "rationality theorem" and "interior regularity" in source material
**In plain terms.** For the selected three-charge metric, every radical introduced by the mass function $M=\sqrt U$ cancels out, so the metric components and curvature are honest rational functions of the state variables; the curvature is completely smooth throughout the interior of the physical wedge, including at the ordinary heat-capacity transition, and only breaks down exactly at the three genuine physical boundaries.
**Precise statement.** On the outer physical wedge the selected metric entries $G_S,G_J,G_Q$ are rational in $(S,J,Q,\pi)$ (all radicals from $M=\sqrt U$ cancel), the scalar curvature $R[g_F]$ is finite and analytic on the open wedge including the Davies surface, and its singular support in the closure is exactly the role divisors $T=0$, $\Omega=0$, $\Phi_e=0$.
**Status.** machine-verified
**Evidence.** `cella:research/verification/lead7_test4_masscharge_zeros.py` · `cella:docs/files/lead7_kn_n3_dbp_metric_v2.pdf` · `cella:research/paper/lead7_kn_n3_dbp_metric.tex` · `cella:research/reports/LEAD7_masscharge_zeros_theorem.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0096 · Refutation of sum-before-invert and carrier-pullback aggregations as n=3 generalizations
**Corpus alias.** called "Candidate D", "carrier-pullback metric", and "zero-blind aggregation" in source material
**In plain terms.** Two natural-looking candidate generalizations to three charges both fail, for different but related reasons: summing the squared coupling channels before inverting hides an individually vanishing channel that the reflection-fixed pole structurally needs, so it never diverges on those boundaries; and pulling back the ambient carrier metric produces the wrong blow-up order at extremality and no divergence at all at the Schwarzschild point. Together these show that a metric component simply blowing up somewhere is not enough — it has to blow up at the right *order*.
**Precise statement.** The sum-before-invert aggregation (Candidate D) is refuted as the $n=3$ generalization: for every value of its free weight its Ricci and Kretschmann scalars diverge at the extremal boundary but remain finite at both reflection-fixed boundaries, because summing squared channels masks an individually vanishing channel; and the carrier-pullback metric $(dO)^T(dO)$ is refuted for producing the wrong valuation class (extremal blow-up order about 7.8 and no Schwarzschild divergence), establishing that metric-component divergence is necessary but not sufficient for a target curvature pole order.
**Status.** refuted
**Evidence.** `cella:research/verification/lead7_test2_candD_n3.py` · `cella:research/reports/LEAD7_test2_candD_n3.md` · `cella:research/reports/LEAD7_pole_orders.md` · `cella:research/reports/LEAD7_pullback_probe.md` · `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md` · `cella:archive/Reference_Material/archive/older_versions/LEAD7_Candidate_D_Output_Channel_Norm_Inverse_Metric.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** B-028

### E-0092 · Selection theorem at n=3: uniqueness of the mass-role-only inverse-channel metric (Kerr-Newman)
**Corpus alias.** called "selection theorem u=0", "$g_F(u)$ family", and "channel-isotropy stratum" in source material
**In plain terms.** Among a one-parameter family of candidate three-charge metrics that differ only in how much weight is given to the extra role-role coupling, exactly one choice — discarding that coupling entirely — is simultaneously positive-definite and free of any spurious interior curvature singularity; giving it any positive weight creates an unwanted interior pole, and giving it negative weight breaks positive-definiteness.
**Precise statement.** Among the weighted invert-then-sum family $g_F(u)$ of diagonal inverse-channel metrics, $u=0$ (mass-role channels only, the role-role channel discarded) is the unique member that is simultaneously positive definite and free of interior curvature poles on the physical wedge: sum-then-invert hides the reflection-face divergences; any $u>0$ creates a spurious interior pole at the role-role coupling's zero (a channel-isotropy stratum distinct from the Davies surface); and $u<0$ destroys positive-definiteness. $g_F(0)$ reduces exactly to the $n=2$ metric and reproduces all three boundary divergences.
**Status.** machine-verified
**Evidence.** `cella:research/verification/lead7_test3_candF_n3.py` · `cella:docs/files/lead7_kn_n3_dbp_metric_v2.pdf` · `cella:research/paper/lead7_kn_n3_dbp_metric.tex` · `cella:research/paper/lead7_kn_n3_dbp_metric.pdf` · `cella:research/reports/LEAD7_test3_candF_n3.md` · `cella:research/campaigns/LEAD7_dbp_metric/BRIEF.md` · `cella:archive/pre-canon/LEADS.md` · `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`
**Relationship to classical.** flagged for nomenclature mapping N-075, but that row is not yet populated in the supplied data.
**Connections.** B-028

## Further established results

- A family-relative selection statement for a one-parameter inverse-channel family (only the zero coupling weight is positive-definite and interior-regular with the desired boundary divergences) is recorded as realization-level, with its full symbolic certificate still owed. Status: conjectured. Evidence: `cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
- For Kerr–Newman with the signature-twisted conformal factor, the GTD-II metric block-decouples with a nondegenerate $(J,Q)$ block; the closed-form denominator of the $n=3$ curvature is not yet fully factored, though the structural facts do not depend on it. Status: conjectured. Evidence: `cella:archive/Reference_Material/papers/current/gtd_vs_dbp.pdf`
- The 3D Ricci-scalar machinery is validated against closed forms: flat $\mathbb R^3$ gives numerically zero and the round 3-sphere of radius $a$ gives exactly $6/a^2$. Status: machine-verified. Evidence: `cella:research/verification/lead7_test2_candD_n3.py`
- The carrier-pullback metric $(dO)^T(dO)$ is forced by the faithful carrier map, automatically $S_3$-equivariant, degenerates exactly on the isotropy/role-boundary loci, and generalizes to every $n$ with no coupling-arrangement ambiguity; it numerically reproduces the qualitative $n=2$ complementarity, but its $n=3$ Kerr–Newman complementarity test was never completed. Status: demonstrated. Evidence: `cella:research/reports/LEAD7_pullback_probe.md` · `cella:research/campaigns/LEAD7_dbp_metric/BRIEF.md`
- The no-"1+" chart-norm variant also satisfies the extremal sign gate, but is refuted as the correct metric because it fails to reproduce the pinned direct-curvature extremal coefficient (giving $-0.0656\ldots$ instead of $-0.0660176096$). Status: refuted. Evidence: `cella:research/verification/lead7_test8_extremal_gate_replacement.py`

## Catalogued results & reusable formulas

The complete itemised inventory for this subject — every catalogued result, definition, notation, and reusable formula, semantically consolidated — lives in the **[inventory](../inventory/thermodynamic-inverse-channel-geometry.md)** (see also the [master inventory](../INVENTORY.md)). The prose above is the consolidated current-state account; the inventory is the itemised, lookup-oriented companion.

## Open problems & live directions

**Open conjectures & directions (from the inventory):**

- Candidate F (elementary pair-channel inverse metric) is expected to satisfy the full complementarity pole-order law: R pole order 3 at T=0, pole order 4 at Ω=0  — *expected/Targets* · `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`
- Candidate D's failure to make curvature diverge on the reflection-fixed faces Ω=0 and Φ_e=0 indicates that its norm-aggregation-before-inversion erased the indi — *indicates* · `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`
- Carrier faithfulness alone is not sufficient for a correct DBP metric; the construction must also preserve the inverse-channel valuation law, i.e. invert elemen — *Bank this lesson* · `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`
- At n=2, Candidate F reduces exactly to the paper's channel-inverse metric g_DBP=-h^{-1}, and by inverting each elementary channel separately (rather than a summ · `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`
- If Candidate F passes its tests, the correct n=3 lift is not an output-norm inverse construction but elementary pair-channel inverse geometry, with the reflecti — *If Candidate F passes, it gives a stronger result than Candidate D* · `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`
- Because Candidate F inverts each elementary channel separately, it may blow up wherever any elementary channel Λ_i,{a,b}=0, introducing interior singularities;  · `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`
- If Candidate F works, is the weight exponent u=1 forced, or does every positive u work? If every positive u works, the canonical selector remains to be found. — *Question* · `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`
- A valid n=3 DBP complementarity metric must be zero-sensitive at the elementary pair-channel level; aggregating channels by a positive norm before inversion is  — *theorem-shaped criterion* · `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`


- **B-027.** Whether the mass-charge coupling zero-locus theorem holds beyond the outer positive-temperature wedge is settled: the theorem is restricted to $\{U_S>0\}$, with an explicit inner-branch counterexample bounding it, ruling out the naive domain $\{\mathrm{disc}>0\}$.
- **B-028.** Which canonical $n=3$ generalization of the two-role inverse-channel metric reproduces the full complementarity law remains live: the taken route is the invert-then-sum mass-role-only metric $g_F(0)$, uniquely selected by interior-cleanliness plus positive-definiteness, with the exact 3/4/4 pole law; still on the table are the carrier-pullback information metric $(dO)^T(dO)$ — canonical and $S_3$-equivariant, generalizing to all $n$ with zero ambiguity, but whose $n=3$ complementarity test was never completed — and a power-mean interpolation family, while the sum-then-invert and weighted variants are refuted. If the carrier-pullback metric passes the $n=3$ complementarity test it would replace an ad hoc selection with a forced construction valid for every $n$; if it fails, uniqueness of $g_F(0)$ is strengthened.
- **B-029.** Which chart normalization (with or without the graph "1+" term) defines the correct $n=3$ metric is settled: the graph/ambient norm $q_i=1+|\nabla f_i|^2$ is adopted because it reproduces the pinned direct-curvature extremal coefficient to 10 digits, against a no-"1+" variant whose sign gate also closes but which gives the wrong metric.

## Sources

`cella:archive/pre-canon/LEADS.md`
`cella:archive/pre-canon/LEVER_AUDIT.md`
`cella:archive/Reference_Material/archive/older_versions/LEAD7_Candidate_D_Output_Channel_Norm_Inverse_Metric.md`
`cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
`cella:archive/Reference_Material/papers/current/gtd_vs_dbp.pdf`
`cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`
`cella:archive/Reference_Material/papers/current/role_channel_anisotropy.pdf`
`cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`
`cella:archive/Reference_Material/Theorems and Papers Library/files/gtd_vs_dbp.pdf`
`cella:archive/Reference_Material/Theorems and Papers Library/files/role_channel_anisotropy.pdf`
`cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
`cella:docs/files/lead7_kn_n3_dbp_metric_v2.pdf`
`cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`
`cella:research/campaigns/LEAD7_dbp_metric/BRIEF.md`
`cella:research/paper/lead7_kn_n3_dbp_metric.pdf`
`cella:research/paper/lead7_kn_n3_dbp_metric.tex`
`cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
`cella:research/reports/LEAD7_masscharge_zeros_theorem.md`
`cella:research/reports/LEAD7_pole_orders.md`
`cella:research/reports/LEAD7_pullback_probe.md`
`cella:research/reports/LEAD7_retrodiction_n3.md`
`cella:research/reports/LEAD7_test2_candD_n3.md`
`cella:research/reports/LEAD7_test3_candF_n3.md`
`cella:research/reports/RC5_SCOPING.md`
`cella:research/verification/lead7_test1_candD_n2.py`
`cella:research/verification/lead7_test2_candD_n3.py`
`cella:research/verification/lead7_test3_candF_n3.py`
`cella:research/verification/lead7_test4_masscharge_zeros.py`
`cella:research/verification/lead7_test5_pole_orders_n3.py`
`cella:research/verification/lead7_test6_pole_coeffs_n3.py`
`cella:research/verification/lead7_test7_extremal_coeff_n3.py`
`cella:research/verification/lead7_test8_extremal_gate.py`
`cella:research/verification/lead7_test8_extremal_gate_graphnorm.py`
`cella:research/verification/lead7_test8_extremal_gate_replacement.py`
`cella:research/verification/lead7_test9_corner.py`
`cella:research/verification/recert_gtd_dbp_n2.py`
