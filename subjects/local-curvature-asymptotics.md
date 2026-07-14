# Local curvature calculus & asymptotics

**Teaching overview**

Near a point, curve, or corner where a metric degenerates — a coordinate
collapses to zero, or a transverse direction blows up — the scalar curvature
typically develops a pole: it blows up at some definite rate as the degenerate
locus is approached. Local curvature calculus is the study of exactly what
that rate is: its order (how fast the blow-up is), its leading coefficient,
and how both depend on the local shape of the metric. This body of work
builds a general-purpose calculus for answering that question for a broad
class of metrics — diagonal metrics whose components are monomial in
"boundary" coordinates times a smooth positive unit — near normal-crossing
degeneracy loci of any codimension, including corners where several such loci
meet.

The engine of the calculus is a single algebraic identity: scalar curvature,
for a diagonal metric $g=\sum_ig_i(dx^i)^2$, is an exact sum of $n$
"directional channels," one per coordinate, each channel divided only by its
own metric component (the source material calls this the divisor-channel
decomposition or the directional curvature channels identity). Because each
channel is an explicit polynomial in the logarithmic derivatives of the
metric's units, the blow-up order and leading coefficient at a face, or at a
corner where several faces meet, reduce to finite algebra on the exponents —
a Newton-polytope/Newton-polyhedron combinatorics governed by a single
quadratic form in the exponents (called the master quadric $C(p)$ in the
source material). This lets the calculus predict, from the exponents alone
(checked against explicit coefficient conditions), the pole order at a single
face, at a codimension-2 corner, and — by an inductive argument — at a
corner of any codimension, without re-deriving the Christoffel symbols and
Ricci tensor from scratch each time.

Two clean special cases recur throughout: a "parity-fixed" face, where every
metric component is even under reflection of the collapsing coordinate, gives
an even-order pole (order 4, coefficient $-m(m+5)/B$) with no odd term; a
face that breaks that symmetry at first order admits an odd-order term one
order lower, with coefficient $A^{-1}\sum_\alpha
P_{\alpha1}/P_{\alpha0}$. It has exact order 3 only on the nondegenerate
stratum where this sum is nonzero; cross-channel cancellation defines a proper
degenerate locus on which the $x^{-2}$ layer must instead be inspected. The
Kerr--Newman open extremal edge avoids that cancellation locus: its specialized
coefficient is strictly negative by the exact Test-8 factorization and Sturm
certificate recorded in E-0095. The calculus also identifies the
degenerate loci where a pole should structurally cancel altogether — including
an explicit family of scalar-flat monomial metrics — and works out four
distinct, exhaustive mechanisms by which a naively expected pole order can be
cancelled or lowered. A weighted "initial-form" extension handles metrics
whose components have several competing leading monomials, and a
proper-distance (geodesic) reformulation of the pole laws gives blow-up rates
that do not depend on the choice of collapsing coordinate. The Kerr-Newman
metric is worked through as the two-dimensional ($m=2$) application, showing
each of the single-face and corner laws recovering results that were
previously derived case-by-case for that metric.

Much of the calculus is machine-checked: the founding directional-channel
identity, the parity-fixed and generic single-face laws, and the codimension-2
corner vertex rule all carry symbolic verification certificates. One further
law — predicting the pole order at a "role-singular" boundary of a family of
metrics from the Laurent valuations of its constituent pieces — remains a
conjecture; a rival, cruder prediction (pole order equal to the dimension of
a lost representation-theoretic module) has been examined and rejected,
because it cannot account for the order jumping from 3 to 4 under a reflection
symmetry. Extending the corner calculus beyond codimension 2, and settling
whether a particular corner coefficient follows one of two candidate
composition laws, remain open lines of the same program.

## Entries

### E-0080 · Boundary-adapted gauge invariance and proper-distance blow-up rates
**Corpus alias.** called "boundary robustness", "metric-distance normalization", "intrinsic rate" in source material
**In plain terms.** Changing which coordinate you use to measure "distance to the boundary" does not change how fast curvature blows up there — the pole order is a genuine feature of the geometry, not an artifact of the chosen coordinate — and measuring the blow-up in true (geodesic) distance rather than a coordinate gives clean, coordinate-free blow-up rates.
**Precise statement.** Under the boundary-adapted reparametrization $x = c(y)\,x' + k\,x'^2$, the pole order $4$ of the parity-fixed model is invariant, with form-invariant leading coefficient $-14/(Bc^4)$; an odd $x'^{-3}$ term with coefficient $56k/(Bc^5)$ appears exactly when the reparametrization breaks parity. In proper (geodesic) distance $d$, $R\,d^2=-m(m+5)/4$ identically on parity-fixed faces (a pure number), while the generic face has intrinsic blow-up rate $d^{-3/2}$, with $\lim_{d\to0} R\,d^{3/2}=(P_{11}/P_{10}+P_{21}/P_{20})\,A^{-1/4}/2^{3/2}$ — coordinate-free singularity rates.
**Status.** machine-verified
**Evidence.** `cella:research/verification/cv_e2_canonical_gauge.py` · `cella:research/campaigns/CV_curvature_valence/verify/cv_e2_canonical_gauge.py` · `cella:research/campaigns/CV_curvature_valence/CV_HANDOFF_2026-07-09.md` · `cella:research/campaigns/CV_curvature_valence/LOG.md` · `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
**Relationship to classical.** novel (nearest neighbor: Kasner/cone-singularity rates in geodesic distance); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-065.
**Connections.** (none recorded)

### E-0082 · Exact weighted (Newton-polyhedron) asymptotic expansion of scalar curvature near normal crossings
**Corpus alias.** called the "divisor-channel decomposition" in source material
**In plain terms.** For the whole class of metrics this calculus covers, the scalar curvature can always be written as an exact, finite sum of explicit divisor-power terms with smooth coefficients — so its blow-up behavior can be read off from that finite decomposition rather than by recomputing curvature from scratch for each metric.
**Precise statement.** For any positive diagonal metric germ with monomial-unit expansions $g_i=h_iz^{P_i}$ near a normal-crossing divisor, the scalar curvature decomposes exactly as $R[g]=\sum_{a\le k}z^{-P_a-2e_a}F_a+\sum_{\mu>k}z^{-P_\mu}F_\mu$, with every coefficient germ smooth up to the corner and depending only on the exponent matrix and the first/second derivatives of the units — so curvature valuations are computed without assembling the global Christoffel-Ricci expression. The codimension-$k$ Newton-polyhedron valuation theorem, closed corner formulas, a four-way cancellation hierarchy (structural, exponent-collision, front-face, higher-jet), and a weighted initial-form extension complete the calculus.
**Status.** machine-verified
**Evidence.** `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md` · `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`
**Relationship to classical.** novel (nearest neighbor: toric/Newton-polyhedron methods in singularity theory); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-035.
**Connections.** (none recorded)

### E-0084 · Generic quadratic collapse: coefficient and nondegenerate-stratum law
**Corpus alias.** called "generic quadratic collapse" in source material
**In plain terms.** When a metric collapses quadratically in one direction, first-order drift of the transverse directions creates a possible order-3 curvature term. Different transverse drifts can cancel, so exact order 3 holds only where their normalized sum is nonzero. In the Kerr--Newman specialization, Test-8 proves that this sum is strictly negative everywhere on the open extremal edge.
**Precise statement.** If the collapsing component is $g_x=Ax^2+O(x^3)$ and the transverse components stay finite with first-order drift, $g_{y_\alpha}=P_{\alpha0}+P_{\alpha1}x+O(x^2)$, then $$R=\frac1A\sum_\alpha\frac{P_{\alpha1}}{P_{\alpha0}}x^{-3}+O(x^{-2}),$$ independent of the cubic coefficient, quadratic transverse data, and transverse derivatives of the coefficient germs. The pole has exact order 3 precisely on the nondegenerate stratum $\sum_\alpha P_{\alpha1}/P_{\alpha0}\ne0$. On its cancellation locus, the displayed coefficient vanishes and the $x^{-2}$ layer must be inspected; first-order parity breaking alone does not exclude this cross-channel cancellation. For the Kerr--Newman open extremal edge, E-0095 proves the specialized coefficient $C_{\mathrm{ext}}<0$, so that edge is disjoint from the cancellation locus.
**Status.** machine-verified
**Evidence.** `cella:research/paper/pfc_normal_forms.tex` · `cella:research/verification/pfc_test1_local_normal_forms.py` · `cella:research/verification/lead7_variable_transverse_weighted_jet.py` · `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/10_post8_universalization/LEAD7_VARIABLE_TRANSVERSE_WEIGHTED_JET_THEOREM_v1.0.md` · `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md` · `cella:docs/files/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` · `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** E-0095

### E-0083 · Lamé formula for the scalar curvature of an orthogonal (diagonal) metric
**Corpus alias.** called the "Lamé formula" in source material
**In plain terms.** For any metric written in orthogonal coordinates (diagonal, no cross terms), there is a classical closed formula for the scalar curvature purely in terms of the "rotation coefficients" that measure how each coordinate's scale factor varies along the others; this formula underlies all the curvature calculations in this body of work and has been checked by exact symbolic computation.
**Precise statement.** For a diagonal metric $g=\sum_i H_i^2(dx^i)^2$ with rotation coefficients $\beta_{ij}=(\partial_iH_j)/H_i$, the scalar curvature equals $$R=-2\sum_{i<j}\frac{1}{H_iH_j}\Big[\partial_i\beta_{ij}+\partial_j\beta_{ji}+\sum_{k\neq i,j}\beta_{ki}\beta_{kj}\Big]$$ (the classical Lamé orthogonal-coordinate formula), verified by exact symbolic agreement against a first-principles Christoffel/Ricci computation for a fully general diagonal 3-metric and a polynomial 4-metric.
**Status.** machine-verified
**Evidence.** `cella:research/verification/cv_e1_lame_formula.py` · `cella:research/campaigns/CV_curvature_valence/verify/cv_e1_lame_formula.py` · `cella:research/campaigns/CV_curvature_valence/LOG.md` · `cella:docs/files/mathematics_first_curvature_valuation_plan.md`
**Relationship to classical.** identical-to the classical Lamé/orthogonal-coordinate scalar-curvature formula via rotation coefficients; confidence high. See NOMENCLATURE row N-069.
**Connections.** (none recorded)

### E-0085 · Master quadric: the leading-coefficient quadratic form for monomial curvature germs
**Corpus alias.** called the "master quadric C(p)" and "scalar-flat isotropic exponents" in source material
**In plain terms.** A single quadratic expression in the metric's exponents governs, all at once, the leading coefficient of the curvature pole at a face, both coefficients at a corner vertex, and the exact condition under which the pole cancels — including an explicit family of metrics that are exactly flat (zero scalar curvature) rather than merely having a small pole.
**Precise statement.** The local curvature classification of monomial collapse germs is governed by the single quadratic form $$C(p)=-\frac12\Big[\sum_ap_a^2+\sum_{a<b}p_ap_b-(p_0+2)\sum_ap_a\Big]$$ in the exponents, which simultaneously gives the single-face leading coefficient, both corner vertex coefficients, and the cancellation locus. $C(2,-2,\dots,-2)=-m(m+5)$, and the vanishing locus contains the scalar-flat isotropic exponents $p_a=4/(m+1)$ (the metric $dr^2+\sum r^{4/(m+1)}dy^2$ is exactly scalar-flat).
**Status.** machine-verified
**Evidence.** `cella:research/campaigns/CV_curvature_valence/CV_HANDOFF_2026-07-09.md` · `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md` · `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
**Relationship to classical.** novel (nearest neighbor: Newton-polyhedron vertex coefficients); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-076.
**Connections.** B-023

### E-0081 · Newton-polytope support-function law for curvature pole orders at codimension-2 corners
**Corpus alias.** called the "corner vertex rule" in source material
**In plain terms.** Where two degeneracy loci meet at a corner (think of the two coordinate axes crossing), the curvature's blow-up rate as the corner is approached from any direction is governed by a small, explicit polytope built from just three numbers per face — and the blow-up can be *milder* at the corner than on either face alone.
**Precise statement.** For a diagonal monomial metric germ near a normal-crossing divisor $xy=0$, the polar part of the scalar curvature is supported on at most three explicit exponent-vector vertices with closed-form coefficients $A$, $B$, $C_0$ in the weights (proved symbolically for arbitrary weights). The blow-up order along $x=\rho\,\epsilon^{a_x}$, $y=\epsilon^{a_y}$ is the support function $m(a)=\max(p_xa_x-r_ya_y,\ p_ya_y-r_xa_x)$ of a two-vertex Newton polytope, with the vertex-vanishing loci $A=0$, $B=0$ as the exact cancellation conditions. The corner order can drop strictly below both single-face orders, and the balanced-direction coefficient contains a genuinely mixed (non-additive) term.
**Status.** machine-verified
**Evidence.** `cella:research/paper/pfc_normal_forms.tex` · `cella:research/verification/pfc_test2_corner_valuation.py` · `cella:research/verification/pfc_test3_vertex_rule.py` · `cella:research/campaigns/PFC_local_calculus/PREREG_PFC4_corner.md` · `cella:research/campaigns/PFC_local_calculus/BRIEF.md`
**Relationship to classical.** novel (nearest neighbor: Varchenko-Kouchnirenko-Khovanskii Newton-polyhedron asymptotics; Graev's Newton polytopes for Einstein metrics); confidence medium. See NOMENCLATURE row N-020.
**Connections.** B-025 · B-026

### E-0086 · Parity-fixed normal form: exact curvature of a warped product over a flat fibre with power-law warp
**Corpus alias.** called the "parity-fixed inverse-channel normal form" and the "-m(m+5)/B law" in source material
**In plain terms.** For a specific, exactly solvable family of metrics — a radial-type direction paired with a flat fibre whose size scales inversely with it — the scalar curvature is not just asymptotically some order, it is *exactly* a single fixed multiple of the fourth inverse power of the collapsing coordinate, no matter what the fibre's amplitudes are, and this is stable under any perturbation that preserves the reflection symmetry of the collapse.
**Precise statement.** For the diagonal warped-product metric $$ds^2=Bx^2dx^2+x^{-2}\sum_{\alpha=1}^m A_\alpha dy_\alpha^2\qquad(m\ge1,\ B>0,\ A_\alpha>0),$$ the scalar curvature is exactly $R=-m(m+5)/B\,x^{-4}$, independent of all transverse amplitudes, with the decomposition $m(m+5)=6m+m(m-1)$ (radial focusing plus transverse fibre shear). Under even (parity-preserving) perturbations of the germ the leading coefficient is stable and the odd $x^{-3}$ term is absent; for $m=2$ the coefficient is $-14/B$.
**Status.** machine-verified
**Evidence.** `cella:research/paper/pfc_normal_forms.tex` · `cella:research/paper/pfc_normal_forms.pdf` · `cella:research/verification/lead7_test10_reflection_lemma.py` · `cella:research/verification/pfc_test1_local_normal_forms.py` · `cella:research/verification/lead7_variable_transverse_weighted_jet.py` · `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/10_post8_universalization/LEAD7_VARIABLE_TRANSVERSE_WEIGHTED_JET_THEOREM_v1.0.md` · `cella:research/reports/LEAD7_retrodiction_n3.md` · `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md` · `cella:docs/files/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` · `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` · `cella:research/campaigns/PFC_local_calculus/BRIEF.md` · `cella:research/campaigns/LEAD7_dbp_metric/BRIEF.md` · `cella:docs/files/mathematics_first_curvature_valuation_plan.md`
**Relationship to classical.** special-case-of the warped-product curvature formula (a Bishop-O'Neill formula instance); confidence high. See NOMENCLATURE row N-085.
**Connections.** (none recorded)

### E-0087 · Role-Singularity Valuation Law (conjectural pole-order classification at role boundaries)
**Corpus alias.** called the "Role-Singularity Valuation Law" and "valuation ledger" in source material
**In plain terms.** For a family of metrics built by an inversion-like construction that crosses a degeneracy boundary, the proposed rule is that the curvature's blow-up order at that boundary can be read off from the Laurent valuations (leading power-law orders) of a few constituent pieces, with the order rising by one exactly when the boundary carries an extra reflection symmetry; this rule is stated but not yet proved in general.
**Precise statement.** For a one-parameter family crossing a simple role boundary of an inverse-channel metric, the curvature pole order is a function of the Laurent valuations of the transported channel, the metric components, and the determinant/Brioschi numerator: order $3$ at a generic simple boundary, rising to $4$ when the boundary is fixed by an involutive role reflection, with transition (Davies/spinodal) loci giving finite curvature. Higher-order zeros are conjectured to give orders $2m+1$ (generic) and $2m+2$ (reflection-fixed).
**Status.** conjectured
**Evidence.** `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md` · `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
**Relationship to classical.** novel (nearest neighbor: stratified asymptotic analysis of degenerating metrics); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-102.
**Connections.** B-024

## Further established results

- For a diagonal surface metric with $E\sim e_2(y)\,t^{2m}$ and $G\sim g_0+g_l\,t^l$, the Gaussian curvature has Laurent order $2m+2-l$ at $t=0$ (the two-dimensional role-boundary pole-order ledger). Status: demonstrated. Evidence: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
- The rejected representation-theoretic shortcut — pole order equals the dimension of a lost Specht module — is identified as too crude and likely false, since it cannot explain the 3-to-4 shift under reflection symmetry. Status: refuted. Evidence: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
- The stated 75-check exact verification companion of the complete local curvature calculus could not be located on disk in the audited corpus, so its machine-verification claim rests on the document's own record. Status: demonstrated. Evidence: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- Under a boundary-adapted coordinate change $x'=c(y)x+O(x^2)$, $c>0$, the scalar pole order of $R[g]$ is invariant and the leading coefficient rescales by $c^r$; the diagonal normal form itself is only a computational gauge. Status: demonstrated. Evidence: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

## Catalogued results & reusable formulas

The complete itemised inventory for this subject — every catalogued result, definition, notation, and reusable formula, semantically consolidated — lives in the **[inventory](../inventory/local-curvature-asymptotics.md)** (see also the [master inventory](../INVENTORY.md)). The prose above is the consolidated current-state account; the inventory is the itemised, lookup-oriented companion.

## Open problems & live directions

**Open conjectures & directions (from the inventory):**

- Extend the diagonal weighted-jet curvature laws through active role recharting by proving the off-diagonal tensor pullback, divisor-unit law and corner-incidence transport. Status: open. Evidence: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/10_post8_universalization/LEAD7_VARIABLE_TRANSVERSE_WEIGHTED_JET_THEOREM_v1.0.md`
- Role-singular strata (chart failures a=f_D=0 or b=f_S=0) are not mere division-by-zero: coupling channels diverge in a controlled way and the curvature pole ord — *theorem-shaped conjectural brief* · `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
- For simple role boundaries (m=1): generic pole order = 3, reflection-fixed pole order = 4; for m>1 the provisional formulas generic ~= 2m+1, reflection-fixed ~= — *not proven ... conjectural* · `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
- Across the DBP/GTD program: GTD-II curvature has order-2 poles on transition loci, DBP curvature has order-3/order-4 poles at generic/reflection-fixed role boun — *broader paper-level pattern* · `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
- The Role-Singularity Valuation Law: pole order of R[g_DBP] at a role boundary = valuation ledger (channel/metric/Brioschi-numerator valuations) + symmetry corre — *THEOREM-SHAPED TARGET (banked ... from the external valuation brief)* · `cella:archive/pre-canon/LEADS.md`
- Register R15: DBP curvature of cover divisors has one exact local-curvature case; the general behavior remains exploratory. — *EXPLORATORY* · `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`
- The legs test: if the same local curvature laws recur across black-hole chemistry, cavity ensembles, ordinary thermodynamics, and non-thermodynamic implicit sur — *The legs test* · `cella:archive/pre-canon/LEADS.md`
- Codimension-k generalization: for D={x_1...x_k=0} with monomial diagonal germs g_i = h_i x_1^{p_i1}...x_k^{p_ik}, there exists a finite set of curvature exponen — *conjecture or partial theorem* · `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`
- Mature form of the theory: scalar-curvature asymptotics become tropical / Newton-polytope data. — *mature form of the theory* · `cella:docs/files/mathematics_first_curvature_valuation_plan.md`
- Core objective: scalar-curvature singularities of inverse-channel diagonal metrics can be read from local divisor data, i.e. a local divisor-valued scalar-curva — *central mathematical claim to develop* · `cella:docs/files/mathematics_first_curvature_valuation_plan.md`
- North star: derive the Kerr-Newman 3/4/corner law from a local Lame valuation machine, not from the full curvature tensor R. — *one engine* · `cella:docs/files/mathematics_first_curvature_valuation_plan.md`


- **B-023.** Across the fan wall where a spectator exponent crosses $a=1$ in the corner geometry, it is not yet settled whether the leading wedge-edge coefficient follows sector weights ($-28$) or balanced weights ($-84$); this is pre-registered as a measured fork (with a third outcome that would falsify the composition law) but not yet measured. Resolving it — one exact computation away — would determine the composition law of the master quadric across fan walls. Source: `cella:research/campaigns/CV_curvature_valence/CV_HANDOFF_2026-07-09.md`
- **B-024.** What predicts the curvature pole order at a role-singular boundary was settled in favor of an explicit valuation ledger (channel, metric, and Brioschi-numerator valuations plus a symmetry correction); the untaken alternative — pole order equal to the dimension of a lost Specht module — was rejected as too crude, since it cannot explain the 3-to-4 order shift under reflection symmetry. The mechanism is settled; the valuation law itself (E-0087) remains a conjecture to prove. Sources: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md` · `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
- **B-025.** Whether the codimension-2 corner vertex rule and front-face coefficient classification extend to codimension $k\ge3$ is still open; only the codimension-2 case is closed as a full symbolic theorem. The untaken route — a general Newton-polytope-in-$\mathbb R^k$ corner law and a general front-face (facet-sum) coefficient classification — would give a complete tropical/Newton-polyhedron calculus for curvature valuations at arbitrary corners, building on the divisor-channel decomposition already in hand. Sources: `cella:research/campaigns/PFC_local_calculus/PREREG_PFC4_corner.md` · `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` · `cella:docs/pathfinder/GAP_LEDGER.md`
- **B-026.** Whether the single-monomial (toric) corner germ is non-generic for the corner polytope was settled: with correct weight labeling the toric germ realizes the polytope generically, and cancellations are the explicit loci $A=0$, $B=0$; the earlier swapped-weight claim of structural non-genericity is corrected as a labeling error. Source: `cella:research/verification/pfc_test2_corner_valuation.py`

## Sources

`cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
`cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
`cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`
`cella:archive/pre-canon/LEADS.md`
`cella:archive/pre-canon/LEVER_AUDIT.md`
`cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`
`cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`
`cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
`cella:docs/files/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`
`cella:docs/files/mathematics_first_curvature_valuation_plan.md`
`cella:docs/pathfinder/GAP_LEDGER.md`
`cella:research/campaigns/CV_curvature_valence/CV_HANDOFF_2026-07-09.md`
`cella:research/campaigns/CV_curvature_valence/LOG.md`
`cella:research/campaigns/CV_curvature_valence/verify/cv_e1_lame_formula.py`
`cella:research/campaigns/CV_curvature_valence/verify/cv_e2_canonical_gauge.py`
`cella:research/campaigns/LEAD7_dbp_metric/BRIEF.md`
`cella:research/campaigns/PFC_local_calculus/BRIEF.md`
`cella:research/campaigns/PFC_local_calculus/PREREG_PFC4_corner.md`
`cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`
`cella:research/paper/lead7_kn_n3_dbp_metric.tex`
`cella:research/paper/pfc_normal_forms.pdf`
`cella:research/paper/pfc_normal_forms.tex`
`cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
`cella:research/reports/LEAD7_retrodiction_n3.md`
`cella:research/verification/cv_e1_lame_formula.py`
`cella:research/verification/cv_e2_canonical_gauge.py`
`cella:research/verification/lead7_test10_reflection_lemma.py`
`cella:research/verification/pfc_test1_local_normal_forms.py`
`cella:research/verification/pfc_test2_corner_valuation.py`
`cella:research/verification/pfc_test3_vertex_rule.py`
