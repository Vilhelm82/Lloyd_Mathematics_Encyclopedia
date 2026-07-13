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

## Newly catalogued results

### Theorems, propositions, corollaries, lemmas

**U-1586 · analytic corridor (cor:interior)** — The scalar curvature of $g_F(0)$ is analytic on $W_+$, including the Davies surface, and its singular support in the closure is contained in $\{T=0\}\cup\{\Omega=0\}\cup\{\Phi_e=0\}$.
Tag: "Conditional"
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0029 · Candidate B (carrier-pullback primary) refuted** — the carrier-pullback primary below was REFUTED (Candidate B: wrong pole orders)
Tag: "REFUTED"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0901 · Candidate D (sum-then-invert) refuted** — as was sum-then-invert (Candidate D: misses the reflection faces)
Tag: "REFUTED"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0756 · Extremal N_ext gate closed (C_ext<0 sign result)** — the extremal `N_ext` gate is **CLOSED** — `C_ext<0` at every open point of `T=0` (`verification/lead7_test8_extremal_gate_graphnorm.py`, full-edge coefficient-positivity certificate, byte-stable ×2).
Tag: "CLOSED, byte-stable ×2"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1632 · family-relative Kerr--Newman selection (thm:metricselection)** — Within the displayed weighted family: (i) each $\eta>0$ produces an interior metric and curvature pole at a coordinate-coordinate coupling zero; (ii) each $\eta<0$ loses positive definiteness near that zero; (iii) $\eta=0$ is positive definite and interior-regular on $W_+$, while retaining the desired mass-coordinate boundary divergences. Thus $g_F(0)$ is the unique admissible member of this family.
Tag: "Realization"
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1042 · Generic δ⁻³ Laurent lemma with A₂>0** — extremal order-3 via the generic δ⁻³ Laurent lemma + A₂>0 (A₂ = δ²-coeff of G_S identically) + C_ext<0
Tag: "fully symbolic (no fitted exponents)"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0292 · GTD-DBP complementarity law (n=2)** — The complementarity law is already verified across Kerr, Reissner-Nordström, and van der Waals: GTD-II carries an order-2 pole on the instability/transition locus, while DBP carries order-3 poles on generic role boundaries and order-4 poles where a boundary is reflection-fixed.
Tag: "verified"
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0414 · Metric positivity and singularity report (n=2)** — this metric is positive-definite on the Kerr wedge, singular on the role boundaries, and that its curvature detects boundaries where conventional GTD-II is blind
Tag: (none recorded)
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-1681 · open-stratum inverse-channel complementarity (thm:344)** — For the selected metric $g_F(0)$: (i) scalar curvature is analytic in the open outer wedge, including on the Davies surface; (ii) on the open generic extremal stratum $T=0$, away from its intersections with reflection faces, curvature has exact pole order three; (iii) on the open reflection-fixed strata $\Omega=0$ and $\Phi_e=0$, away from further intersections, curvature has exact pole order four and leading coefficient $-14/B$; (iv) the verified Schwarzschild intersection $\Omega=\Phi_e=0$ has a direction-dependent Newton wedge.
Tag: "Conditional"
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1144 · Order-4 pole on reflection-fixed loci Ω=0, Φ_e=0** — its scalar curvature obeys the full complementarity law: order-3 pole on extremal `T=0` (generic), order-4 on `Ω=0` and `Φ_e=0` (reflection-fixed).
Tag: "full complementarity law"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0528 · prop:chargezero (Role-role interior zero)** — By (cited equation) with $U_{JQ}=0$, the $Q$-chart role-role coupling is $\Lambda_{Q,\{S,J\}}=-D_{Q,\{S,J\}}/U_Q^3$ with $D_{Q,\{S,J\}}=-\frac{J\big(12\pi^3J^2Q^2+4\pi^2J^2S+3\pi^3Q^6+5\pi^2Q^4S+\pi Q^2S^2-S^3\big)}{2S^4}$. The bracket has indefinite sign (through the $-S^3$ term), so $\Lambda_{Q,\{S,J\}}$ vanishes on an interior curve of $W_+$. On the $M=2$ slice this occurs at $J\approx0.826$, $Q\approx1.699$ (with $S=S_+\approx28.266$, so $\mathrm{disc}/M^4\approx0.236$); on the same $M,J$ slice the Davies point occurs at $Q\approx1.656$. The two loci are distinct: the role-role zero is a channel-isotropy stratum, not a role boundary.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1520 · prop:corner (Corner order and Newton wedge)** — Along $Q=\epsilon$, $J=\rho\epsilon^{a}$ the scalar curvature diverges as $R\sim\epsilon^{-m(a)}$ with $m(a)=\max(4a-2,\ 4-2a)$, a Newton polygon with vertex $(a,m)=(1,2)$ and edges $m=4-2a$ ($0\le a\le1$, the $\Phi_e$ side, $m(0)=4$) and $m=4a-2$ ($a\ge1$, the $\Omega$ side). The minimum over all directions is $m=2$, attained only on the balanced diagonal: $\epsilon^2R\to R_c(s,\rho)<0$, finite. The double-reflection corner is thus the mildest point of the boundary—the two order-$4$ collapses partially cancel to order $2$.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1178 · prop:denpos (Extremal denominator positivity)** — Every factor of (cited equation) is positive on the open edge $S>\pi Q^2$. In particular, with $t=S/(\pi Q^2)>1$ the last factor equals $Q^{10}\pi^3\big[1+t+\pi^2t^2\,h(t)\big]$ with $h(t)=t^3+5t^2+3t-9$; since $h(1)=0$ and $h'(t)=3t^2+10t+3>0$, one has $h(t)>0$ for $t>1$, so the bracket is a sum of positive terms.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1521 · prop:massfactor (Mass-role zeros occur only at role divisors)** — On $W_+$ every mass-role coupling is finite and nonzero. In the closure $\overline{W_+}$ the zero locus of each mass-role coupling, and the polar locus of each, is contained in $\{J=0\}\cup\{Q=0\}\cup\{U_S=0\}$.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1179 · prop:W (Transverse monotonicity)** — On the open extremal edge, written as $Q>0$, $S>\pi Q^2$ after eliminating $J$, one has $W(S,Q)<0$. Consequently $R_{\mathrm{ext}}<0$ there, and the extremal pole has exact order $3$ at every open point.
Tag: "Certificate-assisted proof"
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0607 · Simplified selection rule against Candidate D(t)** — Reflection-fixed pole order requires zero-sensitive channel assembly. Positive norm aggregation is zero-blind. Therefore Candidate D(t)-type metrics cannot be the n = 3 DBP metric.
Tag: "Simpler version"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1241 · Test 4 theorem — analyticity/positive-definiteness on W+** — On the outer physical wedge `W₊={S,J,Q>0,U_S>0}` the metric is analytic positive-definite with finite curvature interior (Test 4 theorem)
Tag: "Test 4 theorem"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0651 · Theorem-shaped negative result on norm-before-inversion metrics** — No norm-before-inversion diagonal metric can reproduce the full n = 3 reflection-boundary complementarity law whenever the reflection singularity is carried by an individual channel zero masked by another nonzero channel in the same output chart.
Tag: "theorem-shaped negative result"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1256 · THM-002** — Sheet-oriented thermodynamic data transforms as covariants under the deck action
Tag: "PROVED in both founding realizations [v0.2]: `tau(Shat_±)=Shat_∓`, `tau(T_+)=T_-` (mixed), `Theta=S*T` anti-invariant; native form LEAD"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1566 · thm:clean (Interior regularity)** — $R[g_F]$ is finite and analytic on the interior of $W_+$; its only singular support in $\overline{W_+}$ is $U_S\,J\,Q=0$, the three role divisors.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1567 · thm:law (n=3 complementarity law)** — On the open wedge $W_+$, $R[g_F]$ is finite and analytic, including on the Davies surface. As one approaches the boundary role divisors in $\overline{W_+}$, the scalar curvature has the leading behaviours $R\sim R_{\mathrm{ext}}\,\delta^{-3}$ ($T=0$), $R\sim C_\Omega\,J^{-4}$ ($\Omega=0$), $R\sim C_\Phi\,Q^{-4}$ ($\Phi_e=0$), with $R_{\mathrm{ext}}$ rational in $(S,Q,\pi)$, positive denominator, and $R_{\mathrm{ext}}<0$ on the open edge (transverse-monotonicity proposition), and $C_\Omega,C_\Phi$ given by the closed forms above.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1258 · thm:rational (Rationality)** — On $W_+$ the metric entries $G_S,G_J,G_Q$ of (cited equation), and hence the scalar curvature $R[g_F]$, are rational functions of $(S,J,Q,\pi)$.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0652 · thm:selection (Selection of u=0)** — Sum-then-invert fails the complementarity law: its scalar curvature is finite on the reflection-fixed faces $\Omega=0$ and $\Phi_e=0$ for every role-role weight. Invert-then-sum with $u>0$ reproduces the boundary divergences with the correct orders $3/4/4$ but develops a spurious interior curvature pole on the locus $\Lambda_{Q,\{S,J\}}=0$, which lies in the interior of $W_+$ and is distinct from the Davies surface. The choice $u=0$ removes the interior pole while retaining all boundary divergences, and is the unique member of (cited equation) that is both positive definite and interior-regular on $W_+$: any $u>0$ develops a pole at the role-role zero, any $u<0$ loses positive definiteness there.
Tag: "Certificate-assisted proof"
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0668 · Uniqueness of u=0 for the n=3 DBP metric** — u=0 is uniquely selected.
Tag: "RESOLVED (central question)"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1571 · unnamed proposition (positivity of D_Omega, D_Phi and sign of C_Omega, C_Phi)** — $D_{\Omega,1},D_{\Omega,2}>0$ and $D_{\Phi,1},D_{\Phi,2}>0$ for $S,J,Q>0$. Hence $C_\Omega<0$ on $\Omega=0$ away from the corner $S=\pi Q^2$, and $C_\Phi<0$ on $\Phi_e=0$ away from the corner $S=2\pi J$; at those corners—the intersections $\Omega=0\cap T=0$ and $\Phi_e=0\cap T=0$—the coefficient vanishes to second order.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

### Definitions and notation

**U-0033 · Candidate E weight choices** — with either inverse-channel weights: W_i,{a,b} = 1 / C_i,{a,b} or direct-channel weights: W_i,{a,b} = C_i,{a,b} depending on whether the channel should collapse or pole in that direction.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0035 · Candidate F naming** — Candidate F: elementary pair-channel inverse metric
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0044 · Canonicity criteria for candidate n=3 channel form h_3** — 1. reduce exactly to the n = 2 channel-inverse construction 2. be S3-symmetric on the three charge roles 3. factor through O or directional normal-curvature objects, not raw H 4. have controlled sign / definiteness on the physical Kerr-Newman wedge 5. degenerate or blow up on the physical role-boundary divisors: T = 0, Ω = 0, Φ_e = 0 6. be testable against the n = 3 Davies surface D3
Tag: (none recorded)
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0938 · def:davies (Davies surface)** — The Davies surface referred to below is the fixed-$(J,Q)$ heat-capacity divergence locus, $\partial_S T\big|_{J,Q}=0\quad\Longleftrightarrow\quad 2U\,U_{SS}-U_S^2=0$, which lies in the interior of $W_+$ for the relevant parameter range. It serves here as an interior comparison locus—the transition where the $n=2$ information/GTD curvatures diverge—not as a role divisor.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0939 · def:wedge (Outer physical wedge)** — $$W_+=\{S,J,Q>0,\ U_S>0\}=\{S,J,Q>0,\ S^2>\pi^2(4J^2+Q^4)\}.$$ Equivalently $W_+$ is the outer-horizon branch $S=S_+:=\pi\big(2M^2-Q^2+2\sqrt{\mathrm{disc}}\,\big)$, $\mathrm{disc}:=M^4-M^2Q^2-J^2>0$, on which $T>0$; the inner branch is $S=S_-:=\pi(2M^2-Q^2-2\sqrt{\mathrm{disc}}\,)$.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0171 · Elementary channel strength C_i,{a,b}** — Define the positive elementary channel strengths: C_i,{a,b} = Λ_i,{a,b}^2 / q_i^2 with: q_i = 1 + |∇f_i|^2
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1057 · Incidence one-forms θ_i,{M,j} and θ_i,{j,k}** — The key unresolved choice is the incidence one-form: θ_i,{M,j} and: θ_i,{j,k} The charge-charge pair should probably not be assigned only to: dE_i It should likely carry an incidence form such as: dE_j - dE_k
Tag: "unresolved choice"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0399 · LEAD-7 brief: Candidate F primary designation** — CANDIDATE F — elementary pair-channel inverse metric [PRIMARY NEXT] For each output charge Ei, compute every elementary off-diagonal coupling channel in that output chart. Invert each elementary channel strength before assembling. This is the direct n = 3 generalization of the paper's inverse-channel metric. It preserves the role-boundary valuation law and reduces exactly to the n = 2 metric. Its risk is spurious interior poles from elementary channel zeros.
Tag: "PRIMARY NEXT"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0428 · n=2 DBP channel-inverse metric** — g_DBP = -h^(-1) h = Σ_i κ_{c,i} dE_i ⊗ dE_i
Tag: (none recorded)
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-1132 · NS-005 Covariants** — Odd and mixed branch-oriented thermodynamic quantities
Tag: "EVIDENCE"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1140 · Omega** — Thermodynamic differential/covariant data
Tag: "LEAD"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-0464 · Output charge functional form and elementary pair couplings** — For each output charge: E_i = f_i(M, E_j, E_k) there are three input-pair couplings: Λ_i,{M,j} Λ_i,{M,k} Λ_i,{j,k}
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1197 · REM-003** — Thermodynamic meaning of invariants and anti-invariants
Tag: "EVIDENCE"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-0613 · Six canonicity constraints for h_3** — Canonicity constraints (all six bind): (1) exact reduction to the n=2 construction; (2) S3-symmetry on the three roles; (3) factors through the carrier O, never raw H; (4) controlled sign/definiteness on the physical Kerr-Newman wedge; (5) degenerates or blows up exactly on the role-boundary divisors T=0, Ω=0, Φ_e=0; (6) testable against the Kerr-Newman Davies surface D3.
Tag: "canonicity constraints"
Source: `cella:archive/pre-canon/LEADS.md`

### Formulas, constructions, examples, worked results

**U-0026 · Bottom-line zero-sensitivity criterion** — A valid n = 3 DBP complementarity metric must be zero-sensitive at the elementary pair-channel level. Aggregating channels by a positive norm before inversion is too coarse.
Tag: "theorem-shaped criterion"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0899 · Candidate B extremal pole order mismatch** — This difference explains why Candidate B produced an extremal pole around order 8 and missed Schwarzschild.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0900 · Candidate B pullback metric** — g_B = (dO)^T (dO)
Tag: "failed for a structural reason too"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0030 · Candidate B reclassification data** — CANDIDATE B — carrier-pullback information metric [REFUTED for paper lift] Fails n = 2 pole-order retrodiction: extremal order ~8, Schwarzschild no pole. Useful as a separate sensitivity geometry, not as the DBP complementarity metric.
Tag: "REFUTED for paper lift"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1438 · Candidate B valuation scaling near role boundary** — O_or_κ ~ t^(-2) Then: dO_or_dκ ~ t^(-3) So the pullback metric behaves like: g_B ~ t^(-6)
Tag: "typically behaves like"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0031 · Candidate C reclassification data** — CANDIDATE C — three-channel pullback [BENCH] Complementary but wrong extremal order. May be a distinct geometry, not the paper metric.
Tag: "BENCH"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0902 · Candidate D aggregation-then-inversion metric** — C_i = sum of Λ_i,pair^2 / q_i^2 and then inverts: g_ii = 1 / C_i
Tag: "failed for a precise structural reason"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0903 · Candidate D diagonal metric with weight t** — Candidate D did: g_D,ii = 1 / ( C_i,{M,j} + C_i,{M,k} + t*C_i,{j,k} )
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0032 · Candidate D(t) reclassification data** — CANDIDATE D(t) — output-channel norm inverse [REFUTED for full n = 3 complementarity] Passes n = 2 reduction and extremal n = 3 divergence. Fails reflection-fixed faces Ω = 0 and Φ_e = 0 for all tested t. Useful as evidence that norm-before-inversion aggregation is zero-blind.
Tag: "REFUTED for full n = 3 complementarity"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0904 · Candidate E tensor definition** — Define: g_E = Σ_i Σ_{a<b in inputs(i)} W_i,{a,b} * θ_i,{a,b} ⊗ θ_i,{a,b}
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0034 · Candidate E: pair-channel incidence tensor** — Candidate E: pair-channel incidence tensor
Tag: "should stay on the bench"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0905 · Candidate F diagonal metric, single relative weight u** — or, with one relative weight: g_F,ii = 1 / C_i,{M,j} + 1 / C_i,{M,k} + u / C_i,{j,k}
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0906 · Candidate F diagonal metric, weighted form** — Candidate F instead does: g_F,ii = w_MQ / C_i,{M,j} + w_MQ / C_i,{M,k} + w_QQ / C_i,{j,k}
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0907 · Candidate F metric expressed via Λ** — this is: g_F,ii = q_i^2 * [ 1 / Λ_i,{M,j}^2 + 1 / Λ_i,{M,k}^2 + u / Λ_i,{j,k}^2 ]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0036 · Candidate F preserves individual channel zeros** — It also preserves the thing Candidate D erased: individual channel zeros At a reflection-fixed boundary, the order-4 divergence is tied to a symmetry-forced cross-derivative vanishing. Candidate D sums squared channels, so a zero channel can be masked. Candidate F inverts each elementary channel separately, so a zero elementary channel gives: 1 / C_i,{a,b} -> infinity
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0037 · Candidate F reduces to paper metric at n = 2** — At `n = 2`, each output chart has only one off-diagonal pair coupling, so Candidate F becomes: g_F,ii = 1 / C_i which is exactly the channel-inverse metric: g_DBP = -h^(-1)
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0095 · Consequence if Candidate F passes** — The correct n = 3 lift is not output-norm inverse. It is elementary pair-channel inverse geometry. The reflection-fixed order law forces preservation of individual channel zeros.
Tag: "If Candidate F passes, it gives a stronger result than Candidate D"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1452 · Corner residues and mixed-channel excess** — $$\kappa_\Omega(s)=\lim_{Q\to0}\frac{C_\Omega}{Q^2}=-\frac{3584\pi^3 s}{(16\pi s+1)^2},\qquad \kappa_\Phi(s)=\lim_{J\to0}\frac{C_\Phi}{J^2}=-\frac{14336\pi^5}{s(16\pi s+1)^2}.$$ with $\rho^4R_c\to \kappa_\Omega(s)$ as $\rho\to 0$ and $R_c/\rho^2\to \kappa_\Phi(s)$ as $\rho\to \infty$. But $R_c$ is not the two-face superposition: $R_c(s,\rho)-\kappa_\Omega(s)\rho^{-4}-\kappa_\Phi(s)\rho^2$ is a nonzero mixed-channel term (numerically $R_c(1,1)=-1801.25$ against the superposition $-1711.56$, an excess $-89.70$), the curvature signature of the cross term in $G_S$'s denominator that neither single face resolves.
Tag: "certificate lead7_test9 (exact-partial curvature; the kappa's are exact residues of the closed forms C_Omega, C_Phi)"
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0145 · DBP curvature complementarity law** — DBP curvature: finite on transition / Davies loci order-3 poles on generic role boundaries order-4 poles at reflection-fixed role boundaries
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0940 · Deficit audit rows (coupled-system spectra; thermodynamic-geometry summaries)** — Deficit audit rows (coupled-system spectra; thermodynamic-geometry summaries) | pattern CERTIFIED once (shape moment); rows OPEN | 2 | Each row matures the category-making meta-layer; the GTD row is the physics-novelty channel. **Priority #3.** | audit layer, discovery loop
Tag: "pattern CERTIFIED once (shape moment); rows OPEN"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-0158 · Diagnosis of Candidate D's reflection-face failure** — Candidate D failing exactly at the reflection-fixed faces indicates that norm aggregation erased the channel-zero mechanism responsible for the order-4 pole.
Tag: "indicates"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0975 · eq:A2 (extremal collapsing coefficient)** — $$A_2=\left.\frac{(4U+U_J^2+U_Q^2)^2}{4U}\left(\frac1{U_J^2}+\frac1{U_Q^2}\right)\right|_{S=S_{\mathrm{ext}}}>0,$$ the $U_S^2$ term of $q_S$ dropping since $U_S=0$ at extremality.
Tag: "certified symbolically (lead7_test7)"
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0976 · eq:Cext (extremal coefficient R_ext)** — $$R_{\mathrm{ext}}=\frac1{A_2}\left(\frac{P_1}{P_0}+\frac{R_1}{R_0}\right) =\frac1{A_2}\left.\partial_S\log(G_JG_Q)\right|_{S=S_{\mathrm{ext}}}.$$
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0977 · eq:COmega (reflection coefficient C_Omega)** — $$B_J=\frac{D_{\Omega,1}D_{\Omega,2}^2}{256 Q^2S^5\pi^3(S-\pi Q^2)^2},\quad D_{\Omega,1}=(S-\pi Q^2)^2+16\pi^2Q^2S^2,\quad D_{\Omega,2}=D_{\Omega,1}+16\pi S^3,$$ so that $C_\Omega=-14/B_J$, i.e. $$C_\Omega(S,Q)=-\frac{3584 Q^2S^5\pi^3(S-\pi Q^2)^2}{D_{\Omega,1}D_{\Omega,2}^2}.$$
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1468 · eq:cornermetric (corner metric limits on balanced diagonal a=1)** — $$\epsilon^6 G_S\to \frac{N_0^2 s^5}{\pi(s+8\pi\rho^2)^2} =\frac{(16\pi s+1)^2 s^5}{256\pi^5(s+8\pi\rho^2)^2},\quad G_J\to \frac{N_0^2\pi\rho^2}{s},\quad G_Q\to \frac{N_0^2 s}{4\pi\rho^2}.$$ so $G_S$ collapses as $\epsilon^{6}$ while $G_J,G_Q$ are $\epsilon$-independent and scale as $\rho^{\pm2}$ (their product $G_JG_Q\to N_0^4/4$ is $\rho$-independent).
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0177 · eq:couplings (mass-role coupling)** — $$\Lambda_{i,\{M,a\}}=\frac{2M D_{i,a}}{U_i^3},\qquad\text{so}\qquad \Lambda_{i,\{M,a\}}^2=\frac{4U D_{i,a}^2}{U_i^6}.$$
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0978 · eq:CPhi (reflection coefficient C_Phi)** — $$C_\Phi(S,J)=-\frac{14336 J^2S^5\pi^5(S-2\pi J)^2(S+2\pi J)^2(4\pi^2J^2+S^2)}{D_{\Phi,1}D_{\Phi,2}^2},$$ with $D_{\Phi,1}=(S^2-4\pi^2J^2)^2+64\pi^4J^2S^2$ and $D_{\Phi,2}=D_{\Phi,1}+64\pi^3J^2S^3+16\pi S^5$.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0979 · eq:denext (extremal denominator factorization)** — $$\mathrm{den}\ \propto\ Q^2\pi(3Q^2\pi+S)(Q^4\pi+Q^2S-Q^2\pi+S)(Q^4\pi^2+4Q^2S^2\pi^2-2Q^2S\pi+S^2)\times(Q^4\pi^2+Q^2S\pi-Q^2\pi^2+2S^2+S\pi)^3\times(Q^{10}\pi^3+Q^8S\pi^2-9Q^6S^2\pi^3+3Q^4S^3\pi^2+5Q^2S^4\pi+S^5).$$
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0178 · eq:Dfactors (six mass-role numerator factorizations)** — $$D_{S,J}=\frac{J(4\pi^2J^2+\pi^2Q^4+S^2)}{2S^4},\ D_{S,Q}=\frac{Q(4\pi^2J^2Q^2+8\pi J^2S+\pi^2Q^6+2\pi Q^4S+Q^2S^2)}{4S^4},$$ $$D_{J,S}=\frac{4\pi^2J^2-\pi^2Q^4+S^2}{2S^3},\ D_{J,Q}=\frac{2\pi Q(S+\pi Q^2)}{S^2},\ D_{Q,J}=\frac{2\pi J(S+3\pi Q^2)}{S^2},\ D_{Q,S}=\frac{(S+\pi Q^2)^3-4\pi^2J^2(S+3\pi Q^2)}{4\pi S^3}.$$
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1469 · eq:divisors (role divisors on Wp)** — $$T=0\iff U_S=0,\qquad \Omega=0\iff J=0,\qquad \Phi_e=0\iff Q=0.$$
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0980 · eq:family (the weighted family g_F(u))** — $$g_F(u)_{ii}=q_i^2\left(\frac1{\Lambda_{i,\{M,j\}}^2}+\frac1{\Lambda_{i,\{M,k\}}^2} +\frac{u}{\Lambda_{i,\{j,k\}}^2}\right).$$ Both assembly rules reduce to (cited equation) at $n=2$ (a single mass-role pair, no role-role pair), so all satisfy the $n=2$ reduction constraint.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0981 · eq:Gi (diagonal entries G_i of g_F)** — $$G_i:=g_F{}_{ii}=q_i^2\left(\Lambda_{i,\{M,j\}}^{-2}+\Lambda_{i,\{M,k\}}^{-2}\right) =\frac{(U_i^2+4U+U_a^2+U_b^2)^2 U_i^2}{4U}\left(\frac1{D_{i,a}^2}+\frac1{D_{i,b}^2}\right).$$ The second equality is the radical-free form obtained from (cited equation)--(cited equation) (the $M=\sqrt U$ cancels).
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0179 · eq:n2metric (n=2 DBP channel metric)** — $$h=\sum_i \kappa_{c,i}\,dE^i\otimes dE^i,\qquad g^{\mathrm{DBP}}=-h^{-1},$$ where $\kappa_{c,i}=-\Lambda_i^2/q_i^2$ is the (single) coupling channel of chart $i$.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0180 · eq:qi (chart norm and role-coupling numerators)** — $$q_i=1+|\nabla f_i|^2=1+\frac{4U+U_a^2+U_b^2}{U_i^2}=\frac{U_i^2+4U+U_a^2+U_b^2}{U_i^2},\qquad D_{i,a}=U_{ii}U_a-U_iU_{ia}.$$
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0181 · eq:rr (role-role coupling)** — $$\Lambda_{i,\{a,b\}}=\frac{\partial^2 f_i}{\partial E_a\partial E_b} =-\frac{D_{i,\{a,b\}}}{U_i^3},\qquad D_{i,\{a,b\}}=U_i^2U_{ab}-U_i(U_aU_{ib}+U_bU_{ia})+U_aU_bU_{ii}.$$
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0982 · eq:U (Kerr-Newman fundamental relation)** — $$U(S,J,Q)=\frac{S}{4\pi}+\frac{\pi J^2}{S}+\frac{Q^2}{2}+\frac{\pi Q^4}{4S}.$$
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0983 · eq:U1 (first derivatives of U and conjugate potentials)** — $$U_S=\frac{S^2-\pi^2(4J^2+Q^4)}{4\pi S^2},\qquad U_J=\frac{2\pi J}{S},\qquad U_Q=\frac{Q(S+\pi Q^2)}{S}.$$ The conjugate potentials are $T=\partial M/\partial S=U_S/2M$, $\Omega=U_J/2M$, $\Phi_e=U_Q/2M$.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0984 · eq:Wsign (transverse monotonicity function W)** — $$W(S,Q):=\left[\partial_{\tilde S}(G_JG_Q)(\tilde S,J,Q)\right]_{\tilde S=S,\ J^2=(S^2-\pi^2Q^4)/(4\pi^2)},\qquad S>\pi Q^2.$$ Thus whether the order-$3$ extremal pole can cancel is exactly the question of whether the transverse metric product $G_JG_Q$ (the role-frame transverse density) has a critical point under outward entropy displacement from extremality.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0998 · Expected behavior: Davies D3 finiteness** — Davies D3: R finite.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0999 · Expected behavior: extremal T=0 pole order** — extremal T = 0: R diverges, expected generic order 3.
Tag: "expected"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0212 · Expected behavior: Kerr limit Q->0 reduction** — Kerr limit Q -> 0: reduces cleanly to the n = 2 Kerr channel-inverse metric.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1000 · Expected behavior: n=2 reduction** — n = 2 reduction: exactly reproduces Candidate A / paper metric.
Tag: "expected"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1001 · Expected behavior: Φ_e=0 reflection-fixed pole order** — Φ_e = 0: R diverges, expected reflection-fixed order 4.
Tag: "expected"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1002 · Expected behavior: Ω=0 reflection-fixed pole order** — Ω = 0: R diverges, expected reflection-fixed order 4.
Tag: "expected"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1022 · First test case u = 1 (Frobenius-dual version)** — Use the first test case: u = 1 This gives the simplest Frobenius-dual version.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1023 · First testable Candidate E version** — A first testable Candidate E version: θ_i,{M,j} = dE_i θ_i,{M,k} = dE_i θ_i,{j,k} = dE_j - dE_k But only open Candidate E if Candidate F fails.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0293 · GTD-II curvature law** — GTD-II curvature: order-2 poles on transition / Davies loci finite on role boundaries
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0340 · Interior-pole scan gate for Candidate F** — Because it inverts each elementary channel separately, it will blow up wherever any elementary channel vanishes: Λ_i,{a,b} = 0 This could introduce interior singularities. That is not automatically bad. It may mean those are real channel-isotropy strata. But for the GTD complementarity metric, spurious interior curvature poles would be a failure unless they coincide with known role, Davies, or phase strata. So Candidate F must include this gate: Interior-pole scan: factor or sample all Λ_i,{a,b}=0 loci inside the physical KN wedge. If R[g_F] has interior singularities away from Davies/role strata: Candidate F fails as the complementarity metric, but identifies channel-isotropy singularities for LEAD-2.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1490 · Inverse-channel valuation law principle** — Carrier faithfulness is not enough to define the DBP metric. The metric must preserve the inverse-channel valuation law.
Tag: "Bank this lesson"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1653 · Kerr--Newman weighted inverse-channel metric family $g_F(\eta)$** — For the Kerr-Newman relation $M^2=U(S,J,Q)$, each output coordinate $i$ carries two mass-coordinate couplings and one coordinate-coordinate coupling. Denote the coordinate-coordinate weight by $\eta$: $$g_F(\eta)_{ii} =q_i^2\left( \Lambda_{i,\{M,j\}}^{-2} +\Lambda_{i,\{M,k\}}^{-2} +\eta\Lambda_{i,\{j,k\}}^{-2} \right).$$ Let $W_+=\{S,J,Q>0:U_S>0\}$ be the outer physical wedge.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0454 · Numerical complementarity confirmation for carrier-pullback candidate on Kerr** — Complementarity CONFIRMED numerically on Kerr (diverges on extremal & Schwarzschild, finite on Davies; `reports/LEAD7_pullback_probe.md`).
Tag: "CONFIRMED numerically"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1147 · Output charts (appendix): outer branches S(M,J,Q), J(M,S,Q), Q(M,S,J)** — $$S=\pi\left(2M^2-Q^2+2\sqrt{M^4-M^2Q^2-J^2}\right),\quad J=\sqrt{M^4-M^2Q^2-w^2},\ w:=\frac{S}{2\pi}-M^2+\frac{Q^2}{2},\quad Q=\sqrt{-\frac{S}{\pi}+\frac{2}{\pi}\sqrt{\pi S M^2-\pi^2J^2}}.$$
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1513 · Paper (DBP/Candidate A) inverse-channel valuation** — The paper metric instead uses inverse channel values, so the collapsing component behaves like: g_A ~ t^2
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1164 · Power-mean assembly family** — g_i^(α) = [ Σ_p w_p * C_i,p^α ]^(-1/α)
Tag: "controlled family"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1165 · Power-mean limiting case: direct reciprocal sum (Candidate F)** — direct reciprocal sum: Candidate F, strongest zero-sensitive version.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1166 · Power-mean special case α=1 (Candidate D)** — α = 1: Candidate D, norm-before-inversion.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1167 · Power-mean special case α→-1 (harmonic assembly)** — α -> -1: harmonic assembly, zero-sensitive.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0552 · RC-5 scoping — no tower obstruction, exact-ℚ fixture** — no tower obstruction — π absorbs by frame rescale, the radical closes (fixture demonstrated exact-ℚ end-to-end through K[g^DBP] at (σ,J)=(8,6)); frame subtlety recorded (structure tier in ℚ vs retrodiction tier in ℚ(π))
Tag: "PRICED"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0553 · RC-5 structure tier certified facts (n=2 GTD/DBP)** — RC-5 structure tier DONE (`verification/recert_gtd_dbp_n2.py` `d047d21b`, 11/11 ×2: Christodoulou, Davies, jet+channels at fixture (8,6), radical cancellation, `g^DBP` pos-def, boundary=chart-singularity).
Tag: "DONE, 11/11 ×2"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0554 · Reciprocal channel-strength identity** — Since: 1 / C_i,{a,b} = q_i^2 / Λ_i,{a,b}^2
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1192 · Reflection-fixed face conditions for Candidate D failure** — the metric saw the extremal boundary but failed to make the intrinsic curvature diverge on the two reflection-fixed faces: Ω = 0 Φ_e = 0
Tag: "matches the Candidate D report"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1198 · rem:domain (Why Wp and not {disc>0})** — The region $\{\mathrm{disc}>0\}$ also contains the inner branch $S=S_-$, on which $U_S<0$; there some of the positivity below fails. For instance at $(S,J,Q)=(\pi\sqrt3/2,\ \tfrac14,\ 1)$ one has $\mathrm{disc}=\tfrac1{48}>0$ but $U_S=-\tfrac1{6\pi}<0$, and a coupling numerator vanishes. All theorems are stated on $W_+$.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0761 · rem:interlock (Interlock)** — The degree-ten factor of (cited equation) is exactly the numerator factor carried by $R_0=G_Q|_{S_{\mathrm{ext}}}$ (certificate `lead7_test7`): the same object whose positivity Prop. (cited) settles via $h$ controls both the extremal denominator and the transverse metric value $P_0,R_0>0$ that Lemma (cited) needs. The order-$3$ conclusion is thus entirely symbolic: Lemma (cited) (the $\delta^{-3}$ normal form) together with $A_2>0$ (cited equation) and $R_{\mathrm{ext}}<0$ (Prop. (cited)) give exact order $3$ at every open point, with no fitted exponent.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0566 · Repair principle: invert elementary channels before assembling** — Do not invert the norm of the channels. Invert the elementary channel values first, then assemble.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1557 · Table of local singular types (divisor / local type / pole order / leading coefficient)** — divisor & local type & pole order & leading coefficient\\ $T=0$ (extremal) & generic collapse & $3$ & $R_{\mathrm{ext}}=A_2^{-1}\,\partial_S\log(G_JG_Q)|_{S_{\mathrm{ext}}}<0$\\ $\Omega=0$ (spin) & parity-fixed reflection & $4$ & $C_\Omega=-14/B_J$\\ $\Phi_e=0$ (charge) & parity-fixed reflection & $4$ & $C_\Phi=-14/B_Q$\\ $\Omega=\Phi_e=0$ (Schwarzschild) & double corner & wedge, $\min 2$ & mixed stratum ($R_c$)
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1242 · Test F0: n=2 identity check** — Test F0: Implement Candidate F with u = 1. Check n = 2: must equal paper Candidate A exactly.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1243 · Test F1: Kerr-Newman boundary pole-order targets** — Test F1: Run Kerr-Newman boundaries. Targets: T = 0 R pole order 3 Ω = 0 R pole order 4 Φ_e = 0 R pole order 4 D3 R finite
Tag: "Targets"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0637 · Test F2: Kretschmann scalar target** — Test F2: Run Kretschmann. Target: K diverges at all role boundaries, finite on D3.
Tag: "Target"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1244 · Test F3: interior singularity scan target** — Test F3: Interior singularity scan. Target: no unapproved curvature poles in the physical wedge.
Tag: "Target"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0855 · Test F4: Q->0 Kerr reduction target** — Test F4: Q -> 0 Kerr reduction. Target: recovers the n = 2 metric or conformal class strongly enough to preserve the exact pole coefficients.
Tag: "Target"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1245 · Test F5: weight u sensitivity question** — Test F5: If F works, try weight u. Question: is u = 1 forced, or does every positive u work? If every u works, find the canonical selector.
Tag: "Question"
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1272 · Universal −14/B identity and C_ext closed form** — All three leading coefficients are in exact closed form (`C_Ω`, `C_Φ` via the universal −14/B identity; `C_ext` rational in `(S,Q,π)`)
Tag: "exact closed form"
Source: `cella:archive/pre-canon/LEADS.md`

## The shelf — reusable formulas, definitions & notation

**U-0026 · Bottom-line zero-sensitivity criterion** (prediction) — A valid n = 3 DBP complementarity metric must be zero-sensitive at the elementary pair-channel level. Aggregating channels by a positive norm before inversion is too coarse.
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0900 · Candidate B pullback metric** (construction) — g_B = (dO)^T (dO)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1438 · Candidate B valuation scaling near role boundary** (worked-result) — O_or_κ ~ t^(-2) Then: dO_or_dκ ~ t^(-3) So the pullback metric behaves like: g_B ~ t^(-6)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0902 · Candidate D aggregation-then-inversion metric** (construction) — C_i = sum of Λ_i,pair^2 / q_i^2 and then inverts: g_ii = 1 / C_i
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0903 · Candidate D diagonal metric with weight t** (formula) — Candidate D did: g_D,ii = 1 / ( C_i,{M,j} + C_i,{M,k} + t*C_i,{j,k} )
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0904 · Candidate E tensor definition** (formula) — Define: g_E = Σ_i Σ_{a<b in inputs(i)} W_i,{a,b} * θ_i,{a,b} ⊗ θ_i,{a,b}
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0033 · Candidate E weight choices** (definition) — with either inverse-channel weights: W_i,{a,b} = 1 / C_i,{a,b} or direct-channel weights: W_i,{a,b} = C_i,{a,b} depending on whether the channel should collapse or pole in that direction.
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0034 · Candidate E: pair-channel incidence tensor** (construction) — Candidate E: pair-channel incidence tensor
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0905 · Candidate F diagonal metric, single relative weight u** (formula) — or, with one relative weight: g_F,ii = 1 / C_i,{M,j} + 1 / C_i,{M,k} + u / C_i,{j,k}
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0906 · Candidate F diagonal metric, weighted form** (formula) — Candidate F instead does: g_F,ii = w_MQ / C_i,{M,j} + w_MQ / C_i,{M,k} + w_QQ / C_i,{j,k}
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0907 · Candidate F metric expressed via Λ** (formula) — this is: g_F,ii = q_i^2 * [ 1 / Λ_i,{M,j}^2 + 1 / Λ_i,{M,k}^2 + u / Λ_i,{j,k}^2 ]
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0035 · Candidate F naming** (definition) — Candidate F: elementary pair-channel inverse metric
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0037 · Candidate F reduces to paper metric at n = 2** (prediction) — At `n = 2`, each output chart has only one off-diagonal pair coupling, so Candidate F becomes: g_F,ii = 1 / C_i which is exactly the channel-inverse metric: g_DBP = -h^(-1)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0044 · Canonicity criteria for candidate n=3 channel form h_3** (definition) — 1. reduce exactly to the n = 2 channel-inverse construction 2. be S3-symmetric on the three charge roles 3. factor through O or directional normal-curvature objects, not raw H 4. have controlled sign / definiteness on the physical Kerr-Newman wedge 5. degenerate or blow up on the physical role-boundary divisors: T = 0, Ω = 0, Φ_e = 0 6. be testable against the n = 3 Davies surface D3
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-1452 · Corner residues and mixed-channel excess** (worked-result) — $$\kappa_\Omega(s)=\lim_{Q\to0}\frac{C_\Omega}{Q^2}=-\frac{3584\pi^3 s}{(16\pi s+1)^2},\qquad \kappa_\Phi(s)=\lim_{J\to0}\frac{C_\Phi}{J^2}=-\frac{14336\pi^5}{s(16\pi s+1)^2}.$$ with $\rho^4R_c\to \kappa_\Omega(s)$ as $\rho\to 0$ and $R_c/\rho^2\to \kappa_\Phi(s)$ as $\rho\to \infty$. But $R_c$ is not the two-face superposition: $R_c(s,\rho)-\kappa_\Omega(s)\rho^{-4}-\kappa_\Phi(s)\rho^2$ is a nonzero mixed-channel term (numerically $R_c(1,1)=-1801.25$ against the superposition $-1711.56$, an excess $-89.70$), the curvature signature of the cross term in $G_S$'s denominator that neither single face resolves.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0145 · DBP curvature complementarity law** (formula) — DBP curvature: finite on transition / Davies loci order-3 poles on generic role boundaries order-4 poles at reflection-fixed role boundaries
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0938 · def:davies (Davies surface)** (definition) — The Davies surface referred to below is the fixed-$(J,Q)$ heat-capacity divergence locus, $\partial_S T\big|_{J,Q}=0\quad\Longleftrightarrow\quad 2U\,U_{SS}-U_S^2=0$, which lies in the interior of $W_+$ for the relevant parameter range. It serves here as an interior comparison locus—the transition where the $n=2$ information/GTD curvatures diverge—not as a role divisor.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0939 · def:wedge (Outer physical wedge)** (definition) — $$W_+=\{S,J,Q>0,\ U_S>0\}=\{S,J,Q>0,\ S^2>\pi^2(4J^2+Q^4)\}.$$ Equivalently $W_+$ is the outer-horizon branch $S=S_+:=\pi\big(2M^2-Q^2+2\sqrt{\mathrm{disc}}\,\big)$, $\mathrm{disc}:=M^4-M^2Q^2-J^2>0$, on which $T>0$; the inner branch is $S=S_-:=\pi(2M^2-Q^2-2\sqrt{\mathrm{disc}}\,)$.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0171 · Elementary channel strength C_i,{a,b}** (definition) — Define the positive elementary channel strengths: C_i,{a,b} = Λ_i,{a,b}^2 / q_i^2 with: q_i = 1 + |∇f_i|^2
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0975 · eq:A2 (extremal collapsing coefficient)** (formula) — $$A_2=\left.\frac{(4U+U_J^2+U_Q^2)^2}{4U}\left(\frac1{U_J^2}+\frac1{U_Q^2}\right)\right|_{S=S_{\mathrm{ext}}}>0,$$ the $U_S^2$ term of $q_S$ dropping since $U_S=0$ at extremality.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0976 · eq:Cext (extremal coefficient R_ext)** (formula) — $$R_{\mathrm{ext}}=\frac1{A_2}\left(\frac{P_1}{P_0}+\frac{R_1}{R_0}\right) =\frac1{A_2}\left.\partial_S\log(G_JG_Q)\right|_{S=S_{\mathrm{ext}}}.$$
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0977 · eq:COmega (reflection coefficient C_Omega)** (formula) — $$B_J=\frac{D_{\Omega,1}D_{\Omega,2}^2}{256 Q^2S^5\pi^3(S-\pi Q^2)^2},\quad D_{\Omega,1}=(S-\pi Q^2)^2+16\pi^2Q^2S^2,\quad D_{\Omega,2}=D_{\Omega,1}+16\pi S^3,$$ so that $C_\Omega=-14/B_J$, i.e. $$C_\Omega(S,Q)=-\frac{3584 Q^2S^5\pi^3(S-\pi Q^2)^2}{D_{\Omega,1}D_{\Omega,2}^2}.$$
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1468 · eq:cornermetric (corner metric limits on balanced diagonal a=1)** (formula) — $$\epsilon^6 G_S\to \frac{N_0^2 s^5}{\pi(s+8\pi\rho^2)^2} =\frac{(16\pi s+1)^2 s^5}{256\pi^5(s+8\pi\rho^2)^2},\quad G_J\to \frac{N_0^2\pi\rho^2}{s},\quad G_Q\to \frac{N_0^2 s}{4\pi\rho^2}.$$ so $G_S$ collapses as $\epsilon^{6}$ while $G_J,G_Q$ are $\epsilon$-independent and scale as $\rho^{\pm2}$ (their product $G_JG_Q\to N_0^4/4$ is $\rho$-independent).
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0177 · eq:couplings (mass-role coupling)** (formula) — $$\Lambda_{i,\{M,a\}}=\frac{2M D_{i,a}}{U_i^3},\qquad\text{so}\qquad \Lambda_{i,\{M,a\}}^2=\frac{4U D_{i,a}^2}{U_i^6}.$$
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0978 · eq:CPhi (reflection coefficient C_Phi)** (formula) — $$C_\Phi(S,J)=-\frac{14336 J^2S^5\pi^5(S-2\pi J)^2(S+2\pi J)^2(4\pi^2J^2+S^2)}{D_{\Phi,1}D_{\Phi,2}^2},$$ with $D_{\Phi,1}=(S^2-4\pi^2J^2)^2+64\pi^4J^2S^2$ and $D_{\Phi,2}=D_{\Phi,1}+64\pi^3J^2S^3+16\pi S^5$.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0979 · eq:denext (extremal denominator factorization)** (formula) — $$\mathrm{den}\ \propto\ Q^2\pi(3Q^2\pi+S)(Q^4\pi+Q^2S-Q^2\pi+S)(Q^4\pi^2+4Q^2S^2\pi^2-2Q^2S\pi+S^2)\times(Q^4\pi^2+Q^2S\pi-Q^2\pi^2+2S^2+S\pi)^3\times(Q^{10}\pi^3+Q^8S\pi^2-9Q^6S^2\pi^3+3Q^4S^3\pi^2+5Q^2S^4\pi+S^5).$$
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0178 · eq:Dfactors (six mass-role numerator factorizations)** (formula) — $$D_{S,J}=\frac{J(4\pi^2J^2+\pi^2Q^4+S^2)}{2S^4},\ D_{S,Q}=\frac{Q(4\pi^2J^2Q^2+8\pi J^2S+\pi^2Q^6+2\pi Q^4S+Q^2S^2)}{4S^4},$$ $$D_{J,S}=\frac{4\pi^2J^2-\pi^2Q^4+S^2}{2S^3},\ D_{J,Q}=\frac{2\pi Q(S+\pi Q^2)}{S^2},\ D_{Q,J}=\frac{2\pi J(S+3\pi Q^2)}{S^2},\ D_{Q,S}=\frac{(S+\pi Q^2)^3-4\pi^2J^2(S+3\pi Q^2)}{4\pi S^3}.$$
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1469 · eq:divisors (role divisors on Wp)** (formula) — $$T=0\iff U_S=0,\qquad \Omega=0\iff J=0,\qquad \Phi_e=0\iff Q=0.$$
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0980 · eq:family (the weighted family g_F(u))** (construction) — $$g_F(u)_{ii}=q_i^2\left(\frac1{\Lambda_{i,\{M,j\}}^2}+\frac1{\Lambda_{i,\{M,k\}}^2} +\frac{u}{\Lambda_{i,\{j,k\}}^2}\right).$$ Both assembly rules reduce to (cited equation) at $n=2$ (a single mass-role pair, no role-role pair), so all satisfy the $n=2$ reduction constraint.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0981 · eq:Gi (diagonal entries G_i of g_F)** (formula) — $$G_i:=g_F{}_{ii}=q_i^2\left(\Lambda_{i,\{M,j\}}^{-2}+\Lambda_{i,\{M,k\}}^{-2}\right) =\frac{(U_i^2+4U+U_a^2+U_b^2)^2 U_i^2}{4U}\left(\frac1{D_{i,a}^2}+\frac1{D_{i,b}^2}\right).$$ The second equality is the radical-free form obtained from (cited equation)--(cited equation) (the $M=\sqrt U$ cancels).
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0179 · eq:n2metric (n=2 DBP channel metric)** (formula) — $$h=\sum_i \kappa_{c,i}\,dE^i\otimes dE^i,\qquad g^{\mathrm{DBP}}=-h^{-1},$$ where $\kappa_{c,i}=-\Lambda_i^2/q_i^2$ is the (single) coupling channel of chart $i$.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0180 · eq:qi (chart norm and role-coupling numerators)** (formula) — $$q_i=1+|\nabla f_i|^2=1+\frac{4U+U_a^2+U_b^2}{U_i^2}=\frac{U_i^2+4U+U_a^2+U_b^2}{U_i^2},\qquad D_{i,a}=U_{ii}U_a-U_iU_{ia}.$$
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0181 · eq:rr (role-role coupling)** (formula) — $$\Lambda_{i,\{a,b\}}=\frac{\partial^2 f_i}{\partial E_a\partial E_b} =-\frac{D_{i,\{a,b\}}}{U_i^3},\qquad D_{i,\{a,b\}}=U_i^2U_{ab}-U_i(U_aU_{ib}+U_bU_{ia})+U_aU_bU_{ii}.$$
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0982 · eq:U (Kerr-Newman fundamental relation)** (formula) — $$U(S,J,Q)=\frac{S}{4\pi}+\frac{\pi J^2}{S}+\frac{Q^2}{2}+\frac{\pi Q^4}{4S}.$$
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0983 · eq:U1 (first derivatives of U and conjugate potentials)** (formula) — $$U_S=\frac{S^2-\pi^2(4J^2+Q^4)}{4\pi S^2},\qquad U_J=\frac{2\pi J}{S},\qquad U_Q=\frac{Q(S+\pi Q^2)}{S}.$$ The conjugate potentials are $T=\partial M/\partial S=U_S/2M$, $\Omega=U_J/2M$, $\Phi_e=U_Q/2M$.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0984 · eq:Wsign (transverse monotonicity function W)** (formula) — $$W(S,Q):=\left[\partial_{\tilde S}(G_JG_Q)(\tilde S,J,Q)\right]_{\tilde S=S,\ J^2=(S^2-\pi^2Q^4)/(4\pi^2)},\qquad S>\pi Q^2.$$ Thus whether the order-$3$ extremal pole can cancel is exactly the question of whether the transverse metric product $G_JG_Q$ (the role-frame transverse density) has a critical point under outward entropy displacement from extremality.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-0756 · Extremal N_ext gate closed (C_ext<0 sign result)** (corollary) — the extremal `N_ext` gate is **CLOSED** — `C_ext<0` at every open point of `T=0` (`verification/lead7_test8_extremal_gate_graphnorm.py`, full-edge coefficient-positivity certificate, byte-stable ×2).
Source: `cella:archive/pre-canon/LEADS.md`

**U-1023 · First testable Candidate E version** (construction) — A first testable Candidate E version: θ_i,{M,j} = dE_i θ_i,{M,k} = dE_i θ_i,{j,k} = dE_j - dE_k But only open Candidate E if Candidate F fails.
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1042 · Generic δ⁻³ Laurent lemma with A₂>0** (lemma) — extremal order-3 via the generic δ⁻³ Laurent lemma + A₂>0 (A₂ = δ²-coeff of G_S identically) + C_ext<0
Source: `cella:archive/pre-canon/LEADS.md`

**U-0293 · GTD-II curvature law** (formula) — GTD-II curvature: order-2 poles on transition / Davies loci finite on role boundaries
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1057 · Incidence one-forms θ_i,{M,j} and θ_i,{j,k}** (notation) — The key unresolved choice is the incidence one-form: θ_i,{M,j} and: θ_i,{j,k} The charge-charge pair should probably not be assigned only to: dE_i It should likely carry an incidence form such as: dE_j - dE_k
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1490 · Inverse-channel valuation law principle** (prediction) — Carrier faithfulness is not enough to define the DBP metric. The metric must preserve the inverse-channel valuation law.
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1653 · Kerr--Newman weighted inverse-channel metric family $g_F(\eta)$** (construction) — For the Kerr-Newman relation $M^2=U(S,J,Q)$, each output coordinate $i$ carries two mass-coordinate couplings and one coordinate-coordinate coupling. Denote the coordinate-coordinate weight by $\eta$: $$g_F(\eta)_{ii} =q_i^2\left( \Lambda_{i,\{M,j\}}^{-2} +\Lambda_{i,\{M,k\}}^{-2} +\eta\Lambda_{i,\{j,k\}}^{-2} \right).$$ Let $W_+=\{S,J,Q>0:U_S>0\}$ be the outer physical wedge.
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0428 · n=2 DBP channel-inverse metric** (definition) — g_DBP = -h^(-1) h = Σ_i κ_{c,i} dE_i ⊗ dE_i
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-1132 · NS-005 Covariants** (definition) — Odd and mixed branch-oriented thermodynamic quantities
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1140 · Omega** (notation) — Thermodynamic differential/covariant data
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1144 · Order-4 pole on reflection-fixed loci Ω=0, Φ_e=0** (corollary) — its scalar curvature obeys the full complementarity law: order-3 pole on extremal `T=0` (generic), order-4 on `Ω=0` and `Φ_e=0` (reflection-fixed).
Source: `cella:archive/pre-canon/LEADS.md`

**U-0464 · Output charge functional form and elementary pair couplings** (definition) — For each output charge: E_i = f_i(M, E_j, E_k) there are three input-pair couplings: Λ_i,{M,j} Λ_i,{M,k} Λ_i,{j,k}
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1147 · Output charts (appendix): outer branches S(M,J,Q), J(M,S,Q), Q(M,S,J)** (construction) — $$S=\pi\left(2M^2-Q^2+2\sqrt{M^4-M^2Q^2-J^2}\right),\quad J=\sqrt{M^4-M^2Q^2-w^2},\ w:=\frac{S}{2\pi}-M^2+\frac{Q^2}{2},\quad Q=\sqrt{-\frac{S}{\pi}+\frac{2}{\pi}\sqrt{\pi S M^2-\pi^2J^2}}.$$
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1513 · Paper (DBP/Candidate A) inverse-channel valuation** (formula) — The paper metric instead uses inverse channel values, so the collapsing component behaves like: g_A ~ t^2
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1164 · Power-mean assembly family** (formula) — g_i^(α) = [ Σ_p w_p * C_i,p^α ]^(-1/α)
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1165 · Power-mean limiting case: direct reciprocal sum (Candidate F)** (formula) — direct reciprocal sum: Candidate F, strongest zero-sensitive version.
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1166 · Power-mean special case α=1 (Candidate D)** (formula) — α = 1: Candidate D, norm-before-inversion.
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-1167 · Power-mean special case α→-1 (harmonic assembly)** (formula) — α -> -1: harmonic assembly, zero-sensitive.
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0552 · RC-5 scoping — no tower obstruction, exact-ℚ fixture** (worked-result) — no tower obstruction — π absorbs by frame rescale, the radical closes (fixture demonstrated exact-ℚ end-to-end through K[g^DBP] at (σ,J)=(8,6)); frame subtlety recorded (structure tier in ℚ vs retrodiction tier in ℚ(π))
Source: `cella:archive/pre-canon/LEADS.md`

**U-0553 · RC-5 structure tier certified facts (n=2 GTD/DBP)** (worked-result) — RC-5 structure tier DONE (`verification/recert_gtd_dbp_n2.py` `d047d21b`, 11/11 ×2: Christodoulou, Davies, jet+channels at fixture (8,6), radical cancellation, `g^DBP` pos-def, boundary=chart-singularity).
Source: `cella:archive/pre-canon/LEADS.md`

**U-0554 · Reciprocal channel-strength identity** (formula) — Since: 1 / C_i,{a,b} = q_i^2 / Λ_i,{a,b}^2
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0566 · Repair principle: invert elementary channels before assembling** (prediction) — Do not invert the norm of the channels. Invert the elementary channel values first, then assemble.
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0607 · Simplified selection rule against Candidate D(t)** (corollary) — Reflection-fixed pole order requires zero-sensitive channel assembly. Positive norm aggregation is zero-blind. Therefore Candidate D(t)-type metrics cannot be the n = 3 DBP metric.
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0613 · Six canonicity constraints for h_3** (definition) — Canonicity constraints (all six bind): (1) exact reduction to the n=2 construction; (2) S3-symmetry on the three roles; (3) factors through the carrier O, never raw H; (4) controlled sign/definiteness on the physical Kerr-Newman wedge; (5) degenerates or blows up exactly on the role-boundary divisors T=0, Ω=0, Φ_e=0; (6) testable against the Kerr-Newman Davies surface D3.
Source: `cella:archive/pre-canon/LEADS.md`

**U-1557 · Table of local singular types (divisor / local type / pole order / leading coefficient)** (construction) — divisor & local type & pole order & leading coefficient\\ $T=0$ (extremal) & generic collapse & $3$ & $R_{\mathrm{ext}}=A_2^{-1}\,\partial_S\log(G_JG_Q)|_{S_{\mathrm{ext}}}<0$\\ $\Omega=0$ (spin) & parity-fixed reflection & $4$ & $C_\Omega=-14/B_J$\\ $\Phi_e=0$ (charge) & parity-fixed reflection & $4$ & $C_\Phi=-14/B_Q$\\ $\Omega=\Phi_e=0$ (Schwarzschild) & double corner & wedge, $\min 2$ & mixed stratum ($R_c$)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1241 · Test 4 theorem — analyticity/positive-definiteness on W+** (theorem) — On the outer physical wedge `W₊={S,J,Q>0,U_S>0}` the metric is analytic positive-definite with finite curvature interior (Test 4 theorem)
Source: `cella:archive/pre-canon/LEADS.md`

**U-0651 · Theorem-shaped negative result on norm-before-inversion metrics** (proposition) — No norm-before-inversion diagonal metric can reproduce the full n = 3 reflection-boundary complementarity law whenever the reflection singularity is carried by an individual channel zero masked by another nonzero channel in the same output chart.
Source: `cella:archive/Reference_Material/papers/current/LEAD7_Candidate_F_Elementary_Pair_Channel_Inverse_Metric.md`

**U-0668 · Uniqueness of u=0 for the n=3 DBP metric** (theorem) — u=0 is uniquely selected.
Source: `cella:archive/pre-canon/LEADS.md`

**U-1272 · Universal −14/B identity and C_ext closed form** (formula) — All three leading coefficients are in exact closed form (`C_Ω`, `C_Φ` via the universal −14/B identity; `C_ext` rational in `(S,Q,π)`)
Source: `cella:archive/pre-canon/LEADS.md`

## Open problems & live directions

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
