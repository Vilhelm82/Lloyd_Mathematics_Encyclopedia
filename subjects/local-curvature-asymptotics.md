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
"generic" face that breaks that symmetry at first order gives an odd-order
pole one order lower (order 3) instead. The calculus also identifies the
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

### E-0084 · Generic quadratic collapse: order-3 curvature pole law
**Corpus alias.** called "generic quadratic collapse" in source material
**In plain terms.** When a metric collapses quadratically in one direction but the transverse directions drift at first order (breaking the reflection symmetry of the collapse), the curvature blows up one order more slowly than the fully symmetric case, and the coefficient depends only on that first-order transverse drift.
**Precise statement.** If the collapsing component is $g_x=Ax^2+O(x^3)$ and the transverse components stay finite with first-order drift, $g_{y_\alpha}=P_{\alpha0}+P_{\alpha1}x+O(x^2)$, the scalar curvature has an order-3 pole $$R=\frac1A\sum_\alpha\frac{P_{\alpha1}}{P_{\alpha0}}x^{-3}+O(x^{-2}),$$ independent of the cubic coefficient and quadratic transverse data; the odd order arises exactly from parity breaking.
**Status.** machine-verified
**Evidence.** `cella:research/paper/pfc_normal_forms.tex` · `cella:research/verification/pfc_test1_local_normal_forms.py` · `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md` · `cella:docs/files/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` · `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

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
**Evidence.** `cella:research/paper/pfc_normal_forms.tex` · `cella:research/paper/pfc_normal_forms.pdf` · `cella:research/verification/lead7_test10_reflection_lemma.py` · `cella:research/verification/pfc_test1_local_normal_forms.py` · `cella:research/reports/LEAD7_retrodiction_n3.md` · `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md` · `cella:docs/files/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` · `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` · `cella:research/campaigns/PFC_local_calculus/BRIEF.md` · `cella:research/campaigns/LEAD7_dbp_metric/BRIEF.md` · `cella:docs/files/mathematics_first_curvature_valuation_plan.md`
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

## Newly catalogued results

### Theorems, propositions, corollaries, lemmas, consequences, predictions

**U-1587 · asymptotic fixed face** *(corollary)* — Assume a diagonal, even, $C^2$ polyhomogeneous germ for which $$ g_{xx}=B(y)x^2+O(x^4),\qquad g_{\alpha\alpha}=A_\alpha(y)x^{-2}+O(1), $$ with positive $B,A_\alpha$ and uniform control of the stated remainders and transverse derivatives. Then $$ R=-\frac{m(m+5)}{B(y)}x^{-4}+O(x^{-2}). $$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1435 · Bottom-line highest-value first proof target** *(prediction)* — generic simple role boundary = order 3 reflection-fixed simple role boundary = order 4 transition locus = not a role-boundary pole
Tag: "the highest-value first proof"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1436 · Bottom-line research-direction statement** *(prediction)* — The research direction is: $$ \boxed{ \text{develop a local divisor-valued scalar-curvature calculus for diagonal inverse-channel metrics.} } $$
Tag: "The research direction is"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-0892 · Boundary robustness under parity-preserving boundary changes (E2, computer-verified)** *(proposition)* — Under a boundary-adapted change $$ x = c(y)\, x' + k\, (x')^2,\qquad c>0, $$ - the transformed collapsing amplitude becomes $B' = B\, c^4$; - the order-4 pole law remains form-invariant when read with $B'$: $$ \text{leading coefficient} = -\frac{m(m+5)}{B'}; $$ - the odd (order-3) coefficient vanishes if and only if the change preserves parity ($k=0$). Thus pole order is invariant, and the normalised leading coefficient is form-invariant under parity-preserving boundary changes.
Tag: "computer-verified claims"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-0897 · Cancellation / deletion (vertex survival) rule** *(lemma)* — Write the leading expansion along a weighted approach as $$ R = \sum_v C_v(\rho,s)\varepsilon^{\langle w,v\rangle} + \text{higher weighted order}. $$ A candidate vertex survives if $$ C_v(\rho,s)\not\equiv 0 $$ on the relevant slope chamber. Equivalently, $$ v\in\mathcal V_R^{\mathrm{surv}} \quad\Longleftrightarrow\quad C_v(\rho,s)\not\equiv 0. $$ This is where the real mathematics lives: structural cancellations, surviving mixed-channel terms, and corner transitions.
Tag: "Cancellation / deletion rule"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1444 · Codimension-k base curvature polytope** *(corollary)* — The base curvature polytope of a codimension-$k$ diagonal monomial-unit germ has at most $n$ directional vertices $$ V_a=-P_a-2e_a, \qquad V_\mu=-P_\mu. $$ The weighted order and coefficient follow from Theorem 7.2. No new global curvature calculation is needed as $k$ increases.
Tag: "Corollary 7.6 — Codimension k"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-0916 · Codimension-k generalization conjecture** *(prediction)* — For $D=\{x_1\cdots x_k=0\}$ and $g_i=h_i\,x_1^{p_{i1}}\cdots x_k^{p_{ik}}$, seek a finite set of curvature exponent vectors $\mathcal V(g)\subset\mathbb Z^k$ such that along $x_j=\epsilon^{a_j}$, the curvature pole order is $m(a)=\max_{v\in\mathcal V(g)}-\langle a,v\rangle$.
Tag: "conjecture or partial theorem"
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1446 · Complete cancellation hierarchy (four exhaustive mechanisms)** *(theorem)* — The leading order changes in exactly four ways. 1. Structural channel cancellation: a master coefficient $C_a(P)$ or tangential coefficient vanishes. 2. Exponent-collision cancellation: several channels share one exponent vector, so their coefficients cancel after summation. 3. Front-face cancellation: distinct vertices lie on one supporting face and their front polynomial vanishes at a special approach ratio. 4. Higher-jet cancellation: one or more inward Taylor layers vanish after an outer coefficient vanishes. These cases are exhaustive because (3.2) is an exact finite sum of base monomials times smooth coefficient germs.
Tag: "Theorem 7.5 — Complete cancellation hierarchy"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-0922 · Conceptual message of Theorem A** *(prediction)* — $$\boxed{\text{Generic collapse detects transverse first drift.}}$$
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1447 · Condition for a deleted Newton vertex to be complete** *(corollary)* — If every outer coefficient $F_i(0,y_0)$ is nonzero after exponent collisions are combined, the leading Newton polyhedron is generated by the finite base vertices (3.4). If an outer coefficient vanishes, deleting that vertex is complete only when its coefficient germ is identically zero or the metric is pure monomial in the normal variables. Otherwise the next inward Taylor layer must be inserted.
Tag: "Corollary 7.3 — When deleting a vertex is complete"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1602 · conditional corner vertex rule (prop:corner)** *(proposition)* — Suppose (conditionally) a diagonal metric has specified monomial weights $$g_i=h_i(s)x^{p_i}y^{q_i}u_i(x,y,s),$$ where each $u_i$ is a nonvanishing polyhomogeneous unit and the polar coefficients are nonzero. Then the polar part of scalar curvature is supported on the candidate vertices $$V_1=(-(p_1+2),-q_1),\quad V_2=(-p_2,-(q_2+2)),\quad V_0=(-p_0,-q_0).$$ Along $x=\rho\epsilon^{a_x}$, $y=\epsilon^{a_y}$, the pole order is the support function of the surviving vertices.
Tag: "Conditional"
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0923 · Conjectural codimension-k curvature Newton support** *(prediction)* — For $$ D=\{x_1\cdots x_k=0\}, $$ and $$ g_i=h_i x_1^{p_{i1}}\cdots x_k^{p_{ik}}, $$ seek a finite set of curvature exponent vectors $$ \mathcal V(g)\subset \mathbb Z^k $$ such that along $$ x_j=\varepsilon^{a_j}, $$ the curvature pole order is $$ m(a) = \max_{v\in\mathcal V(g)} -\langle a,v\rangle. $$
Tag: "State it as a conjecture or partial theorem after codimension two is solid"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1448 · Consequence (i): sub-additive corner order** *(corollary)* — The order is piecewise linear — a Newton polygon — each edge carrying one face and the vertex the balanced direction, so $\min_a m(a)$ can drop below both single-face orders: two order-$4$ faces can meet at an order-$2$ corner.
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1450 · Core objective (central mathematical claim)** *(prediction)* — $$ \boxed{ \text{Scalar-curvature singularities of inverse-channel diagonal metrics can be read from local divisor data.} } $$
Tag: "central mathematical claim to develop"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1454 · Corollary 1 (Asymptotic parity–fixed face) [cor:asymp]** *(corollary)* — If near $x=0$, with all components even in $x$, $$ g_x=B(y)x^2+O(x^4),\qquad g_{y_\alpha}=A_\alpha(y)x^{-2}+O(1),\qquad B,A_\alpha>0, $$ then $R=-m(m+5)\,x^{-4}/B(y)+O(x^{-2})$. The odd pole $x^{-3}$ is absent by parity, and the leading coefficient is independent of the amplitudes $A_\alpha(y)$ and of all even subleading data.
Tag: "Certificate section: "machine-checked in verification/pfc_test1_local_normal_forms.py""
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-0104 · Corollary 1 — Parity-fixed inverse-channel face** *(corollary)* — For the parity-fixed inverse-channel face, $$ a=2, \qquad b_\alpha=-2 \quad \text{for all }\alpha. $$ Then $$ \sum_\alpha b_\alpha=-2m, \qquad \sum_\alpha b_\alpha^2=4m, $$ so Theorem 1 gives $$ R = -\frac{m(m+5)}{B}x^{-4} + \cdots. $$ Thus $$ \boxed{ R = -\frac{m(m+5)}{B}x^{-4} + O(x^{-2}). } $$ For $m=2$, $$ R=-\frac{14}{B}x^{-4}+O(x^{-2}), $$ which is the structural source of the Kerr–Newman reflection-face coefficient.
Tag: "structural source of the Kerr–Newman reflection-face coefficient"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-0929 · Corollary 2 — Generic extremal collapse is a cancellation case** *(corollary)* — For generic extremal collapse, $$ a=2, \qquad b_\alpha=0. $$ Then the $x^{-4}$ coefficient in Theorem 1 vanishes. The generic face therefore drops to the next term. Assume $$ g_x=A x^2+O(x^3), $$ and $$ g_{y_\alpha}=P_{\alpha0}+P_{\alpha1}x+O(x^2). $$ Then $$ \boxed{ R = \frac{1}{A} \sum_{\alpha=1}^{m} \frac{P_{\alpha1}}{P_{\alpha0}} x^{-3} + O(x^{-2}). } $$ Conceptual message: $$ \boxed{ \text{Generic quadratic collapse detects transverse first drift.} } $$ This explains why the Kerr–Newman extremal face has an order-3 pole and why its coefficient is governed by transverse monotonicity.
Tag: "explains why the Kerr–Newman extremal face has an order-3 pole"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1455 · Corollary: GTD-II/DBP complementarity across Kerr, RN, vdW** *(corollary)* — Corollary: For Kerr, RN, and vdW, the GTD-II and DBP curvature singular sets are complementary: GTD-II has order-2 poles on transition loci; DBP has order-3 generic role-boundary poles and order-4 reflection-fixed role-boundary poles. The corollary should remain surface-specific until more families are added.
Tag: "target deliverable, not yet proven; should remain surface-specific until more families are added"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-0932 · Correction of the toric non-generic claim (swapped-weight bug)** *(corollary)* — CORRECTION: earlier "toric non-generic" claim was a swapped-weight bug — the single-monomial germ (correct weights) realises the polytope.
Tag: "CORRECTION"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1465 · Directional curvature channels identity (the calculus engine)** *(lemma)* — Define $$ \mathcal Q_j(u):= \sum_{i\neq j} \left[ \partial_j^2u_i +(\partial_ju_i)^2 -(\partial_ju_j)(\partial_ju_i) \right] + \sum_{\substack{r<s\\r,s\neq j}} (\partial_ju_r)(\partial_ju_s). \tag{2.2} $$ Then $$ \boxed{ R[g] = -2\sum_{j=1}^{n}e^{-2u_j}\mathcal Q_j(u) = -2\sum_{j=1}^{n}\frac{\mathcal Q_j(u)}{g_j}. } \tag{2.3} $$ Proof: Because $\beta_{ij}=e^{u_j-u_i}\partial_i u_j$, one gets $\frac1{H_iH_j}\partial_i\beta_{ij}=e^{-2u_i}[\partial_i^2u_j+(\partial_i u_j)^2-(\partial_i u_i)(\partial_i u_j)]$ and $\frac{\beta_{\ell i}\beta_{\ell j}}{H_iH_j}=e^{-2u_\ell}(\partial_\ell u_i)(\partial_\ell u_j)$; grouping (2.1) by differentiation direction gives (2.3). Equation (2.3) is the engine of the calculus: scalar curvature is a sum of $n$ directional channels, and the $j$-th channel is divided only by $g_j$.
Tag: "Lemma 2.2 — Directional curvature channels"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1473 · Expected deliverable: Theorem (Role-Singularity Valuation Law, n=2 seed)** *(theorem)* — Let F(D,S,P)=0 be a regular 3-role constraint surface away from the role boundary, with channel-inverse metric g_DBP=-h^{-1}. Let γ(t) cross a simple role boundary at t=0 where one output derivative vanishes to order 1. If the boundary is not fixed by a role-reflection symmetry and the transverse channel has nonzero first variation, then R[g_DBP] has pole order 3. If the boundary is fixed by an involutive role-reflection symmetry forcing the cross-coupling derivative to vanish, and the native channel collapse is simple, then R[g_DBP] has pole order 4. In both cases, the leading coefficient is determined by the valuation ledger of the native role channel and the first non-cancelling Brioschi numerator term. Transition loci such as Davies/spinodal are not role-boundary strata and are not detected by this pole law.
Tag: "A successful theorem should look something like (target deliverable, not yet proven)"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1474 · Expected theorem deliverable (Role-Singularity Valuation Law, n=2 seed)** *(theorem)* — Theorem (Role-Singularity Valuation Law, n=2 seed). Let F(D,S,P)=0 be a regular 3-role constraint surface away from the role boundary, with channel-inverse metric g_DBP=-h^{-1}. Let γ(t) cross a simple role boundary at t=0 where one output derivative vanishes to order 1. If the boundary is not fixed by a role-reflection symmetry and the transverse channel has nonzero first variation, then R[g_DBP] has pole order 3. If the boundary is fixed by an involutive role-reflection symmetry forcing the cross-coupling derivative to vanish, and the native channel collapse is simple, then R[g_DBP] has pole order 4. In both cases, the leading coefficient is determined by the valuation ledger of the native role channel and the first non-cancelling Brioschi numerator term. Transition loci such as Davies/spinodal are not role-boundary strata and are not detected by this pole law.
Tag: "expected theorem deliverable; a successful theorem should look something like"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1475 · Exponents versus front metrics — when the exponent matrix alone determines coefficients** *(consequence)* — - If every $G_i$ is one monomial times a nonzero unit, the master quadrics determine the normal front coefficients. - If a $G_i$ contains several monomials, the exponent polygon still bounds the order, but the full front metric determines the coefficient. - Ratio-dependent mixed coefficients therefore require the leading face polynomials. They are front-form data, not information contained in the exponent matrix alone.
Tag: "Consequence 7.8 — Exponents versus front metrics"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1477 · Finite base support of the divisor-channel decomposition** *(corollary)* — The outer divisor exponents of scalar curvature lie in the finite set $$ \boxed{ V_a=-P_a-2e_a\quad(a\le k), \qquad V_\mu=-P_\mu\quad(\mu>k). } \tag{3.4} $$ Normal dependence of the units produces only inward shifts $V_i+\beta$, $\beta\in\mathbb N^k$.
Tag: "Corollary 3.2 — Finite base support"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1478 · Finite-jet principle for the first nonzero curvature coefficient** *(corollary)* — If the first nonzero curvature coefficient occurs at inward order $|\beta|=N$, then the valuation and leading coefficient are determined by $P$ and a finite $(N+2)$-jet of the units. There is no uniform jet bound after arbitrary cancellations. A smooth flat coefficient can have every Taylor coefficient zero; such a term is smaller than every power and creates no finite-order pole. Analytic or polyhomogeneous units give an actual Newton expansion. Smooth units give the same conclusion through the first finite nonzero jet.
Tag: "Corollary 3.3 — Finite-jet principle"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1636 · fixed-germ parity** *(lemma)* — If a scalar invariant $R(x,y)$ is constructed naturally from a metric germ whose components are even in $x$, then $R(-x,y)=R(x,y)$. Its Laurent expansion contains no odd powers of $x$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1481 · General single-face curvature valuation** *(theorem)* — There are smooth germs $F_0,\ldots,F_m$ such that $$ R = x^{-(p_0+2)}F_0(x,y) + \sum_{\alpha=1}^{m}x^{-p_\alpha}F_\alpha(x,y), \tag{5.1} $$ with $$ F_0(0,y)=\frac{C(p)}{h_0(0,y)}. \tag{5.2} $$ The curvature order is the largest noncancelled member of $$ p_0+2-\operatorname{ord}_xF_0, \qquad p_\alpha-\operatorname{ord}_xF_\alpha. \tag{5.3} $$ The bare exponent maximum is valid only after its coefficient is checked.
Tag: "Theorem 5.1 — General single-face valuation"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1484 · Generic order-three cancellation condition** *(corollary)* — If $$ \sum_\alpha P_{\alpha1}/P_{\alpha0}=0, $$ the order-three coefficient vanishes. The $x^{-2}$ layer must then be inspected; "order three with zero coefficient" is not a valid conclusion.
Tag: "Corollary 5.3 — Generic cancellation"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1485 · Generic quadratic collapse (order-three law)** *(theorem)* — Assume $$ g_x=Ax^2+O(x^3), \qquad g_{y_\alpha}=P_{\alpha0}+P_{\alpha1}x+O(x^2), \qquad A,P_{\alpha0}>0. $$ Then $$ \boxed{ R = \frac1A \sum_{\alpha=1}^{m} \frac{P_{\alpha1}}{P_{\alpha0}} x^{-3} +O(x^{-2}). } \tag{5.4} $$ The coefficient is independent of the cubic coefficient of $g_x$ and all quadratic transverse data. Proof: Here $p_0=2$, every $p_\alpha=0$, and $C(p)=0$, so the nominal order-four normal vertex cancels. Writing $u_0=\log x+\frac12\log A+O(x)$ and $u_\alpha=\frac12\log P_{\alpha0}+\frac12\frac{P_{\alpha1}}{P_{\alpha0}}x+O(x^2)$, the only $x^{-1}$ term in $\mathcal Q_0$ is $-(\partial_xu_0)(\partial_xu_\alpha)=-\frac1{2x}\frac{P_{\alpha1}}{P_{\alpha0}}+O(1)$, giving $\mathcal Q_0=-\frac1{2x}\sum_\alpha\frac{P_{\alpha1}}{P_{\alpha0}}+O(1)$. Since $g_x^{-1}=A^{-1}x^{-2}+O(x^{-1})$, the normal channel gives (5.4); tangential channels are $O(1)$ and remaining normal terms are $O(x^{-2})$.
Tag: "Theorem 5.2 — Generic quadratic collapse"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1645 · generic quadratic collapse (prop:generic)** *(proposition)* — Let a diagonal metric satisfy $$ g_{xx}=Ax^2+O(x^3),\qquad g_{\alpha\alpha} =P_{\alpha0}+P_{\alpha1}x+O(x^2), \quad AP_{\alpha0}\neq0. $$ Then $$ R= \frac1A\sum_{\alpha=1}^{m} \frac{P_{\alpha1}}{P_{\alpha0}}x^{-3} +O(x^{-2}). $$ The pole has exact order three only if the displayed coefficient is nonzero.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1486 · GTD-II/DBP complementarity corollary** *(corollary)* — Corollary: For Kerr, RN, and vdW, the GTD-II and DBP curvature singular sets are complementary: GTD-II has order-2 poles on transition loci; DBP has order-3 generic role-boundary poles and order-4 reflection-fixed role-boundary poles.
Tag: "the corollary should remain surface-specific until more families are added"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1487 · GTD/DBP broader paper-level order pattern** *(prediction)* — GTD-II curvature has order-2 poles on transition loci; DBP curvature has order-3 poles on generic role boundaries and order-4 poles at reflection-fixed role boundaries; Kerr/RN/vdW singular sets are disjoint/complementary.
Tag: "broader paper-level pattern"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1489 · Informal statement of role-singular stratum behavior** *(prediction)* — When an active output-role chart fails — e.g. `a = f_D = 0` or `b = f_S = 0` — the failure is not merely division by zero. It is a role-singular stratum. Transported coupling channels diverge in a controlled way, the channel-inverse metric degenerates or develops component poles, and the curvature pole order is determined by the valuations of these objects.
Tag: "theorem-shaped conjectural brief"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
Also appears in: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1492 · Kerr-Newman local-type classification table** *(corollary)* — Table: $T=0$ (extremal) is generic collapse (Proposition 1), order $3$, coefficient $A_2^{-1}\,\partial_S\log(G_JG_Q)|_{\mathrm{ext}}$; $\Omega=0$ (spin) is parity-fixed (Corollary 1), order $4$, coefficient $-14/B_J$; $\Phi_e=0$ (charge) is parity-fixed (Corollary 1), order $4$, coefficient $-14/B_Q$; $\Omega=\Phi_e=0$ (Schwarzschild) is a double corner, order wedge, mixed stratum.
Tag: ""The extremal order-3 and its sign, the two reflection coefficients -14/B, and the corner's order-2 balanced approach with its mixed excess are all established in the Kerr-Newman study; here they are exhibited as instances of the local classification, not as surface-specific miracles." Certificate section: "The Kerr-Newman instances are in lead7_test6,7,8,9,10.""
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1081 · Kerr-Newman m=2 curvature coefficient** *(corollary)* — For $m=2$ this gives the Kerr–Newman coefficient $-\frac{14}{B}$ — one of the strongest clean results of the corpus.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1497 · Lamé formula for diagonal scalar curvature** *(lemma)* — For a diagonal metric, $$ R = -2\sum_{i<j}\frac1{H_iH_j} \left[ \partial_i\beta_{ij} +\partial_j\beta_{ji} +\sum_{\ell\neq i,j}\beta_{\ell i}\beta_{\ell j} \right]. \tag{2.1} $$ Proof: The nonzero Christoffel symbols of an orthogonal metric are $\Gamma^i_{ii}=\partial_i\log H_i$, $\Gamma^i_{ij}=\partial_j\log H_i$, $\Gamma^i_{jj}=-H_j\partial_iH_j/H_i^2$ ($i\neq j$), and symbols with three distinct indices vanish. Substitution into $R^i{}_{jij}$ gives the coordinate-plane sectional curvature $K_{ij}=-\frac1{H_iH_j}[\partial_i\beta_{ij}+\partial_j\beta_{ji}+\sum_{\ell\neq i,j}\beta_{\ell i}\beta_{\ell j}]$; since $R=2\sum_{i<j}K_{ij}$, (2.1) follows.
Tag: "Lemma 2.1 — Lamé formula"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1812 · LEAD-2 anti-target (to be killed, not proved)** *(prediction)* — "pole order = dimension of the lost Specht module."
Tag: "Anti-target to kill, never to prove"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1500 · LEAD-2 Role-Singularity Valuation Law (theorem-shaped target)** *(prediction)* — the Role-Singularity Valuation Law — pole order of R[g_DBP] at a role boundary = valuation ledger + symmetry correction; representation theory only LABELS which component enters the ledger.
Tag: "THEOREM-SHAPED TARGET (banked... from the external valuation brief)"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0398 · LEAD-2 staked killable pole-order claims** *(prediction)* — generic simple role boundary (v(a) = 1) → pole order 3; reflection-fixed simple boundary → 4; higher-m candidates 2m+1 / 2m+2 [UNPROVEN — the diagonal toy model derives only the generic ladder; the reflection case needs the exact Brioschi ledger with transverse-pole cancellation]
Tag: "staked killable claims / UNPROVEN"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1095 · lem:generic (Quadratic coordinate collapse with finite transverse components)** *(lemma)* — Let a diagonal metric near $x=0$ have the native component collapsing quadratically and the two transverse components finite: $$ds^2=(A_2x^2+A_3x^3+O(x^4))dx^2+(P_0+P_1x+O(x^2))dy^2+(R_0+R_1x+O(x^2))dz^2,$$ with $A_2,P_0,R_0\neq0$. Then $$R=\frac1{A_2}\Big(\frac{P_1}{P_0}+\frac{R_1}{R_0}\Big)x^{-3}+O(x^{-2}),$$ independent of $A_3$ and all higher data; the odd order arises from the linear drift $P_1,R_1$ of the transverse components.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1501 · lem:reflection (Asymptotic parity-fixed face)** *(corollary)* — Suppose near $x=0$, with all components even in $x$, $$g_{xx}=B(y)x^2+O(x^4),\qquad g_{\alpha\alpha}=A_\alpha(y)x^{-2}+O(1),\qquad B(y)>0,\ A_\alpha(y)>0.$$ Then $R=-\frac{m(m+5)}{B(y)}x^{-4}+O(x^{-2})$; for $m=2$, $R=-14x^{-4}/B(y)+O(x^{-2})$.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1502 · Lemma 1 — Diagonal scalar-curvature formula** *(lemma)* — Prove the Lamé scalar-curvature formula for diagonal metrics. This is the computational source for all valuation statements.
Tag: "Prove"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1096 · Lemma 1: diagonal scalar-curvature formula** *(lemma)* — $$\boxed{\text{Lemma 1: diagonal scalar-curvature formula}}$$ — a title placeholder in the source with no further content beyond restating Lemma 1's name.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1503 · Lemma 2: valuation behavior of log-derivatives** *(lemma)* — $$\boxed{\text{Lemma 2: valuation behavior of log-derivatives}}$$ — a title placeholder in the source with no further content beyond restating Lemma 2's name.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1098 · Lemma E2 — Intrinsic gauge, generic faces** *(lemma)* — **Generic faces.** Intrinsic rate $d^{-3/2}$; more precisely $$ \lim R\cdot d^{3/2} = \Bigl(\sum\frac{P_{\alpha1}}{P_{\alpha0}}\Bigr) A^{-1/4}/2^{3/2}. $$ This is the coordinate-free form that kills the objection “pole order is a chart artifact.”
Tag: (none recorded)
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1099 · Lemma E2 — Intrinsic gauge, parity-fixed faces** *(lemma)* — **Parity-fixed faces.** $$ R\cdot d^2 \equiv -\frac{m(m+5)}{4} $$ (pure number; the collapsing amplitude $B$ is completely absorbed).
Tag: (none recorded)
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1505 · Mathematics-first north star (engine statement)** *(prediction)* — $$ \boxed{ \text{derive the Kerr–Newman }3/4/\text{corner law from a local Lam\'e valuation machine, not from the full }R. } $$
Tag: "one engine"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1508 · n=2 seed pole-order cases (candidate v0 table)** *(prediction)* — generic simple role boundary: pole order 3 reflection-fixed simple role boundary: pole order 4 transition locus (Davies/spinodal): GTD order 2, DBP finite
Tag: "candidate theorem statement, v0; observed so far"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1511 · Normal-crossing robustness of the multivaluation and Newton support** *(theorem)* — Suppose a boundary-adapted diffeomorphism preserves the components of a simple normal crossing up to permutation: $$ z_a=u_a(z',y')z'_{\sigma(a)}, \qquad u_a|_D>0. $$ Then the multivaluation and Newton support transform only by $\sigma$; unit factors change front coefficients but not exponent vectors. A monomial blow-up transforms exponent vectors by its integer linear map. The diagonal representation need not remain diagonal under this change. The valuation survives because $R[g]$ is a scalar. Formula (2.3) may be used in any one adapted orthogonal chart without claiming that its individual directional summands are coordinate-invariant.
Tag: "Theorem 6.2 — Normal-crossing robustness"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1148 · Overclaim warning: exponent data alone is insufficient** *(prediction)* — Do not claim: $$ \text{exponent data alone determines the curvature pole.} $$ It does not. The generic collapse coefficient depends on $$ \sum_\alpha \frac{P_{\alpha1}}{P_{\alpha0}}. $$ So two metrics can have the same valuation vector and different leading curvature behaviour if this sum cancels.
Tag: "Do not claim"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1515 · Parity-fixed inverse-channel order-four law** *(theorem)* — Assume every component is even in $x$ and $$ g_x=Bx^2+O(x^4), \qquad g_{y_\alpha}=A_\alpha x^{-2}+O(1), \qquad B,A_\alpha>0. $$ Then $$ \boxed{ R = -\frac{m(m+5)}B x^{-4} +O(x^{-2}). } \tag{5.5} $$ The transverse amplitudes $A_\alpha$ do not enter the leading coefficient. Proof: The exponent vector is $(p_0,p_1,\ldots,p_m)=(2,-2,\ldots,-2)$. Equation (4.3) gives $C(2,-2,\ldots,-2)=-m(m+5)$. The normal vertex is $x^{-4}$; every transverse base vertex is $x^2$, hence nonpolar. Equation (4.2) gives the leading term. Evenness removes the inward shift by one, so the next possible normal term is $x^{-2}$.
Tag: "Theorem 5.4 — Parity-fixed inverse-channel face"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1158 · PFC Vertex Rule (closed symbolic identity)** *(theorem)* — **VERTEX RULE PROVEN** (`pfc_test3_vertex_rule.py` ×2, closed symbolic identity): polar support = `V_1=(−(p_1+2),−q_1), V_2=(−p_2,−(q_2+2)), V_0=(−p_0,−q_0)` with explicit coeffs `A/(2h_1), B/(2h_2)`, s-jet `C_0`; cancellation = `A=0/B=0`; face data ≡ raw weights (`p_x=p_1+2` …).
Tag: "PROVEN"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1516 · PFC-4 codim-2 corner valuation (Newton polytope support function)** *(theorem)* — codim-2 corner valuation — order along a corner path = support function of a Newton polytope with vertices `(−p_x,r_y)`, `(r_x,−p_y)` from the two single-face orders/residue weights; `m(a)=max(p_x a_x−r_y a_y, p_y a_y−r_x a_x)`.
Tag: "PFC-4 opening (DONE, ×2)"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1522 · prop:mm5 (Parity-fixed inverse-channel normal form)** *(proposition)* — Let $m\ge1$, $B>0$, $A_\alpha>0$. For the pure diagonal normal form on an $(m+1)$-dimensional state space, $$ds^2=Bx^2dx^2+x^{-2}\sum_{\alpha=1}^m A_\alpha dy_\alpha^2,$$ the scalar curvature is exactly $R=-\frac{m(m+5)}{B}x^{-4}$, independent of all transverse amplitudes $A_\alpha$. In particular $m=2$ (a three-dimensional state space) gives $R=-14x^{-4}/B$.
Tag: "Verified independently from a first-principles Ricci computation for m=1,2,3"
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1523 · Proper-distance gauges (intrinsic singularity rates)** *(theorem)* — Let $d$ be proper normal distance to the face. For the parity-fixed face, $$ d=\frac{\sqrt B}{2}x^2+O(x^4), $$ so $$ \boxed{ \lim_{x\to0}R\,d^2=-\frac{m(m+5)}4. } \tag{6.2} $$ For the generic face, set $\Theta=\sum_\alpha P_{\alpha1}/P_{\alpha0}$. Then $$ d=\frac{\sqrt A}{2}x^2+O(x^3), $$ and $$ \boxed{ \lim_{x\to0}R\,d^{3/2} = \frac{\Theta A^{-1/4}}{2^{3/2}}. } \tag{6.3} $$ These are intrinsic singularity rates.
Tag: "Theorem 6.4 — Proper-distance gauges"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-0535 · Proposition 1 (Generic quadratic collapse) [prop:generic]** *(proposition)* — Let the transverse channels stay finite and the germ break parity at first order: $$ g_x=Ax^2+O(x^3),\qquad g_{y_\alpha}=P_{\alpha0}+P_{\alpha1}x+O(x^2),\qquad A,P_{\alpha0}\neq0. $$ Then $$ R=\frac1A\sum_{\alpha=1}^{m}\frac{P_{\alpha1}}{P_{\alpha0}}\,x^{-3}+O(x^{-2}) =\frac1A\sum_{\alpha}\partial_x\log P_\alpha\Big|_{0}\,x^{-3}+O(x^{-2}), $$ independent of $A_3$ and of the quadratic transverse data $P_{\alpha2}$.
Tag: "Certificate section: "machine-checked in verification/pfc_test1_local_normal_forms.py""
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1525 · Proposition 2 (Codimension-2 corner valuation) [prop:corner]** *(proposition)* — Let two faces $\{x=0\}$ and $\{y=0\}$ meet at a corner, with single–face curvature orders $p_x,p_y$ and corner–residue weights $r_x,r_y$ (the power with which each face's leading coefficient vanishes or blows up on approach to the corner). Then near the corner $R$ has a polar Newton polytope with vertices $$ v_x=(-p_x,\,r_y),\qquad v_y=(r_x,\,-p_y), $$ and along $x=\rho\,\epsilon^{a_x}$, $y=\epsilon^{a_y}$ the order is the support function $$ m(a)=\max_{v}\bigl(-\langle a,v\rangle\bigr)=\max\bigl(p_x a_x-r_y a_y,\ p_y a_y-r_x a_x\bigr). $$
Tag: "Certificate section: "machine-checked in verification/pfc_test2_corner_valuation.py""
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1526 · Provisional higher-order (m>1) pole-order formulas** *(prediction)* — For higher-order role derivative zeros (`m > 1`), test the provisional formulas: `generic: PoleOrder ≈ 2m + 1`, `reflection-fixed: PoleOrder ≈ 2m + 2`. These higher-`m` formulas are **not proven** and should be treated as conjectural until exact families are generated.
Tag: "not proven... conjectural"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1527 · Pure parity model — exact closed-form curvature** *(theorem)* — For $$ d\ell^2=Bx^2(dx)^2+x^{-2}\sum_{\alpha=1}^{m}A_\alpha(dy_\alpha)^2, $$ the formula is exact: $$ \boxed{ R=-\frac{m(m+5)}B x^{-4}. } \tag{5.6} $$ Independent proof: set $r=\sqrt B\,x^2/2$; then $d\ell^2=(dr)^2+w(r)^2h_{\mathrm{flat}}$ with $w\propto r^{-1/2}$. For an $m$-dimensional flat fibre, $R=-2m\,w''/w-m(m-1)(w'/w)^2$. Using $w'/w=-1/(2r)$, $w''/w=3/(4r^2)$, and $4r^2=Bx^4$ gives (5.6).
Tag: "Theorem 5.5 — Pure parity model"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1694 · pure parity-fixed inverse-channel normal form (thm:paritynormal)** *(theorem)* — For $m\geq1$, $B>0$, and $A_\alpha>0$, $$ ds^2=Bx^2dx^2+x^{-2}\sum_{\alpha=1}^{m} A_\alpha dy_\alpha^2 $$ has scalar curvature $$ R=-\frac{m(m+5)}B x^{-4}. $$ The coefficient is independent of all transverse amplitudes.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1532 · Reflection-fixed model mechanism (order 3 to 4 lift)** *(prediction)* — at Schwarzschild `J=0`, reflection symmetry forces `M_SJ → 0`; the native component collapses; a transverse metric component carries a pole; that transverse pole cancels out of the leading curvature coefficient; the order is lifted from 3 to 4.... Expected simple-reflection result: `PoleOrder = 4` but the proof should compute the actual valuations of: `g_DBP components`, `det(g_DBP)`, `Brioschi numerator`, `R[g_DBP]` near the fixed locus.
Tag: "must be proven by the exact Brioschi/Laurent valuation ledger, not guessed from a toy model"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1533 · Reflection-fixed model warning and expected result** *(prediction)* — Do **not** trust a one-line diagonal metric model to prove the reflection-fixed case. The paper says the reflection-fixed edge does something more subtle: at Schwarzschild `J=0`, reflection symmetry forces `M_SJ → 0`; the native component collapses; a transverse metric component carries a pole; that transverse pole cancels out of the leading curvature coefficient; the order is lifted from 3 to 4. This must be proven by the exact Brioschi/Laurent valuation ledger, not guessed from a toy model. Expected simple-reflection result: `PoleOrder = 4`
Tag: "not proven by toy model; must be proven by the exact Brioschi/Laurent valuation ledger"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-0850 · Register R15 — DBP curvature of cover divisors** *(prediction)* — R15 | DBP curvature of cover divisors | EXPLORATORY | One exact local-curvature case | Cross-program
Tag: "EXPLORATORY"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1535 · Rejected candidate law: pole order = Specht-module dimension** *(prediction)* — Do **not** say: `pole order = dimension of lost Specht module`. That is too simple and likely false.
Tag: "too simple and likely false"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1536 · Rejected candidate: dimension-of-lost-Specht-module law** *(prediction)* — Do **not** say: `pole order = dimension of lost Specht module`. That is too simple and likely false. Reasons: 1. The known `3 → 4` shift is caused by reflection-fixed symmetry, not by a mere change in carrier dimension. 2.... the Schwarzschild pole coefficient is governed by native-channel collapse while a transverse component pole cancels out of the leading coefficient. That is valuation geometry, not dimension counting. 3. The representation-theoretic carrier identifies the collapsing/isotropic component; it does not by itself compute the Brioschi numerator valuation. Better: `Pole exponent = valuation ledger + symmetry correction. Representation theory labels which component enters the ledger.`
Tag: "too simple and likely false"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1539 · Role-singularity target statement (Executive instruction)** *(prediction)* — Carrier-stratum labels identify which role-channel component collapses or becomes unreadable; valuation geometry determines the curvature pole exponent.
Tag: "theorem-shaped conjectural brief"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
Also appears in: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1540 · Role-Singularity Valuation Law — candidate statement v0** *(theorem)* — Let `γ(t)` be a one-parameter exact-ℚ or exact-symbolic family crossing a role stratum at `t = 0`. Let `y(t)` be the unsolvable output derivative for that role, e.g. `y(t) = a(t) = f_D(γ(t))` or `y(t) = b(t) = f_S(γ(t))`. Assume `v_t(y) = m > 0` where `v_t` is the Laurent valuation at `t = 0`. Let `Λ_i(t)` be the transported coupling channel native to the failing output role, with `Λ_i(t) ~ t^{-m} · unit(t)`, `κ_{c,i}(t) = -Λ_i(t)^2 / q_0(t)^2`, and let `h = Σ_i κ_{c,i} dE_i ⊗ dE_i`, `g_DBP = -h^{-1}`. Then the pole order of the scalar curvature of `g_DBP` is determined by a finite valuation ledger: `PoleOrder(R[g_DBP]) = Function(v_t(y), v_t(Λ_i), v_t(κ_{c,i}), v_t(g_DBP components), v_t(det g_DBP), v_t(Brioschi numerator), symmetry/fixed-locus correction)`. For simple `n=2` role boundaries observed so far: `generic simple role boundary: pole order 3`, `reflection-fixed simple role boundary: pole order 4`, `transition locus (Davies/spinodal): GTD order 2, DBP finite`.
Tag: "theorem-shaped conjectural brief; not yet a Cella-grade theorem"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1543 · Scalar-flat monomial locus** *(proposition)* — For $$ d\ell^2=(dr)^2+r^{2a}\sum_{\alpha=1}^{m}(dy_\alpha)^2, $$ $$ R=-m\bigl((m+1)a^2-2a\bigr)r^{-2}. $$ Thus $a=2/(m+1)$, equivalently transverse metric exponent $4/(m+1)$, is exactly scalar-flat. This is a structural zero of the master quadric, not merely a cancelled displayed approximation.
Tag: "Proposition 5.6 — Scalar-flat monomial locus"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1553 · Stage 3 target theorem: pole determined by valuation vector and leading units** *(theorem)* — For a diagonal monomial-unit metric germ, the leading scalar-curvature pole is determined by the metric valuation vector ((p_i)), the leading units (h_i|_D), and finitely many derivatives of those units. Full expansion of (R) is unnecessary.
Tag: "target theorem"
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1554 · Stage 4 target theorem: boundary-coordinate robustness of pole order** *(theorem)* — The curvature pole order $\operatorname{ord}_D(R)$ is invariant under boundary-adapted coordinate changes preserving the divisor filtration. In the parity-fixed case, the order-4 law is invariant under parity-preserving boundary changes.
Tag: "target theorem"
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1555 · Stronger conjectural form (m=1 and m>1)** *(prediction)* — For simple role boundaries (`m = 1`): generic role boundary: `PoleOrder(R[g_DBP]) = 3`; reflection-fixed role boundary: `PoleOrder(R[g_DBP]) = 4`. For higher-order role derivative zeros (`m > 1`), test the provisional formulas: generic: `PoleOrder ≈ 2m + 1`; reflection-fixed: `PoleOrder ≈ 2m + 2`. These higher-`m` formulas are **not proven** and should be treated as conjectural until exact families are generated.
Tag: "not proven... conjectural"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1556 · Stronger conjectural form — simple role boundaries (m=1)** *(prediction)* — For simple role boundaries (`m = 1`): `generic role boundary: PoleOrder(R[g_DBP]) = 3`, `reflection-fixed role boundary: PoleOrder(R[g_DBP]) = 4`
Tag: "theorem-shaped conjectural brief"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-0641 · The legs test (cross-domain recurrence prediction for PFC/DBP)** *(prediction)* — if the same local laws recur across black-hole chemistry, cavity ensembles, ordinary thermodynamics, and non-thermodynamic implicit surfaces, DBP is a normal-form calculus, not a metric that worked once.
Tag: "The legs test"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1559 · Theorem 1 (Pure parity–fixed normal form) [thm:pure]** *(theorem)* — Let $m\ge1$, $B>0$, $A_\alpha>0$. For $$ ds^2=Bx^2\,dx^2+x^{-2}\sum_{\alpha=1}^{m}A_\alpha\,dy_\alpha^2, $$ the scalar curvature is exactly $$ R=-\frac{m(m+5)}{B}\,x^{-4}, $$ independent of all transverse amplitudes $A_\alpha$. In particular $m=2$ gives $R=-14\,x^{-4}/B$.
Tag: "Proved (formal \begin{proof}...\end{proof} given). Certificate section: "machine-checked in verification/pfc_test1_local_normal_forms.py" (first-principles Ricci for m=1,...,4 and the symbolic-in-m warped reduction); "All are run twice with identical output.""
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1560 · Theorem 1 — Role derivative zero produces channel divergence** *(theorem)* — Claim. If `v_t(a)=m>0` and the numerator of `Λ_D=(Ab-aB)/a` is a unit at `t=0`, then `v_t(Λ_D) = -m`, `v_t(κ_{c,D}) = -2m`. Similarly for `b=0` and `Λ_S`. Proof method. Direct valuation on the exact role-channel formula. Kill condition. A certified family with `a=0` and unit numerator but no `Λ_D` divergence.
Tag: "proposed proof architecture (theorem-shaped, not yet proven)"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
Also appears in: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1561 · Theorem 2 (Corner vertex rule) [thm:vertex]** *(theorem)* — The polar part of $R$ near the corner is supported on at most three monomials $$V_1=(-(p_1+2),-q_1),\quad V_2=(-p_2,-(q_2+2)),\quad V_0=(-p_0,-q_0),$$ with coefficients $A(p_0,p_1,p_2)/(2h_1)$, $B(q_0,q_1,q_2)/(2h_2)$, and an $s$-jet $C_0$, where $$A=-p_0^2+p_0p_1-p_0p_2+2p_0+p_1p_2-p_2^2+2p_2,$$ $B$ the same in the $q$'s, and $C_0$ depends only on $(h_i,h_i',h_i'')$. The corner order is the support function of the polar, nonzero-coefficient vertices; a vertex disappears exactly when its coefficient vanishes, and the spectator vertex $V_0$ contributes only when it is polar.
Tag: ""The theorem is proved by an exact scalar–curvature computation with symbolic weights (certificate pfc_test3); unit factors leave the vertices, hence the order, unchanged." Certificate section: "machine-checked... in verification/pfc_test3_vertex_rule.py" (closed symbolic identity)."
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1562 · Theorem 2 — Channel divergence produces inverse-metric boundary degeneration** *(theorem)* — Claim. If `v_t(κ_{c,i})=-2m`, then the corresponding inverse-channel metric component has `v_t(g_DBP,ii) = 2m` unless cancelled by the surface restriction / coordinate projection. Proof method. Exact inversion of diagonal `h` in the `n=2` seed; later generalize cautiously. Kill condition. A verified `n=2` role boundary where the native metric component does not scale as predicted.
Tag: "proposed proof architecture (theorem-shaped, not yet proven)"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
Also appears in: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-0646 · Theorem 2 — Finite-jet principle** *(theorem)* — The correct statement is: $$ \boxed{ \text{The curvature pole is determined by exponent data plus a finite leading-unit jet.} } $$ More precisely: - For parity-fixed inverse-channel faces, the zeroth leading units determine the $x^{-4}$ coefficient. - For generic quadratic collapse, the $x^{-4}$ term cancels and the $x^{-3}$ coefficient depends on the first transverse unit drift. - For corners, the surviving Newton face coefficients are required. This distinction is not a nuisance. It is the calculus.
Tag: "Do **not** claim that exponent data alone determines the pole in all cases"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1563 · Theorem 3 — Generic role-boundary pole order** *(theorem)* — Claim. For a simple generic role boundary (`m=1`) with a nonzero transverse first slope in the non-collapsing metric component, the curvature pole order is 3. Proof method. Formal Laurent computation with the diagonal curvature formula, then confirm by exact Brioschi rational form. General conjecture. `PoleOrder = 2m + 1` if the first nonzero transverse term has `ℓ=1`. More generally: `PoleOrder = 2m + 2 - ℓ` for `G(t)=g₀+g_ℓ t^ℓ+...`, subject to the second curvature term not dominating.
Tag: "proposed proof architecture (theorem-shaped, not yet proven); general conjecture"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
Also appears in: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1250 · Theorem 3: smooth-unit perturbations preserve leading pole** *(theorem)* — $$\boxed{\text{Theorem 3: smooth-unit perturbations preserve leading pole}}$$ — a title placeholder in the source with no further content beyond restating the theorem's name.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1564 · Theorem 4 — Reflection-fixed correction** *(theorem)* — Claim. For a simple reflection-fixed role boundary, the generic order-3 boundary pole is promoted to order 4. Proof method. 1. Define the involution `ρ`, e.g. `J ↦ -J` or `Q ↦ -Q`. 2. Prove the fixed boundary forces an additional vanishing, e.g. `M_SJ → 0`. 3. Compute exact valuations of the metric components. 4. Compute exact valuations of the Brioschi numerator and denominator. 5. Show the transverse pole cancels from the leading coefficient. 6. Prove resulting order is 4. Known seed. Kerr Schwarzschild and RN `Q=0` are order 4; vdW lacks reflection symmetry and remains order 3.
Tag: "proposed proof architecture (theorem-shaped, not yet proven)"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
Also appears in: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1565 · Theorem 5 — Transition/role complementarity** *(theorem)* — Claim. Transition loci such as Davies/spinodal are not role-boundary strata: GTD curvature sees them with order 2, while DBP curvature is finite there. Role boundaries are seen by DBP and missed by conventional GTD-II. Proof method. Exact factorization of denominators and non-divisibility checks, first for Kerr, then RN/vdW.
Tag: "proposed proof architecture (theorem-shaped, not yet proven)"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
Also appears in: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1251 · Theorem 6: cancellation classification** *(theorem)* — $$\boxed{\text{Theorem 6: cancellation classification}}$$ — a title placeholder in the source with no further content beyond restating the theorem's name.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1252 · Theorem A — Generic quadratic collapse** *(theorem)* — **Hypothesis.** $$ g_x = A x^2 + O(x^3),\qquad g_{y_\alpha} = P_{\alpha 0} + P_{\alpha 1} x + O(x^2). $$ **Conclusion.** $$ R = \frac{1}{A} \sum_{\alpha=1}^{m} \frac{P_{\alpha 1}}{P_{\alpha 0}} \, x^{-3} + O(x^{-2}). $$ **Message.** Generic collapse detects transverse first drift. Pole order = 3; leading coefficient = transverse first drift scaled by $1/A$.
Tag: "already established"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-0650 · Theorem B — Parity-fixed inverse-channel face** *(theorem)* — **Hypothesis.** $$ g_x = B x^2 + O(x^4),\qquad g_{y_\alpha} = A_\alpha x^{-2} + O(1), $$ all components even in $x$. **Conclusion.** $$ R = -\frac{m(m+5)}{B}\, x^{-4} + O(x^{-2}). $$
Tag: "already established"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1568 · Tropical/Newton-polytope asymptotics (mature-theory boxed statement)** *(prediction)* — This would be the mature form of the theory: $$ \boxed{ \text{scalar-curvature asymptotics become tropical/Newton-polytope data.} } $$
Tag: "mature form of the theory"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1569 · Tropical/Newton-polytope character of scalar-curvature asymptotics** *(prediction)* — $$\boxed{\text{scalar-curvature asymptotics become tropical / Newton-polytope data.}}$$
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1278 · Vanishing locus of the master quadric** *(proposition)* — **Vanishing locus contains:** - generic faces ($p_a=0$), - flat cones, - scalar-flat isotropic exponents $p_a = 4/(m+1)$ (the metric $dr^2 + \sum r^{4/(m+1)}\, dy^2$ is exactly scalar-flat, not merely leading-order).
Tag: (none recorded)
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1574 · Weighted initial-form calculus for competing leading monomials** *(theorem)* — To allow several competing leading monomials in one metric component, let every $g_i$ be polyhomogeneous and fix a positive weight $w$. Set $$ \gamma_i=\operatorname{ord}_w(g_i), \qquad G_i=\operatorname{in}_w(g_i), $$ and assume the front form $G_i$ is nonzero at the positive approach ratio under consideration. Extend $w$ by zero on tangential coordinates and call the coordinate weights $\widetilde w_j$. The $j$-th curvature channel obeys $$ \operatorname{ord}_w(R_j) \ge -\gamma_j-2\widetilde w_j. \tag{7.6} $$ At the smallest candidate weight, the curvature front form is obtained by applying (2.2)–(2.3) to the weighted initial metric and retaining terms of that weight. If the sum is nonzero, it is $\operatorname{in}_w(R)$. If it vanishes, the next filtered layer must be evaluated. Proof: In the $w$-filtration, multiplication adds orders, inversion negates order when the initial form is nonzero, and $\partial_j$ lowers order by at most $\widetilde w_j$. Every term of $\mathcal Q_j$ contains either one second derivative or two first derivatives in direction $j$, so $\operatorname{ord}_w(\mathcal Q_j)\ge-2\widetilde w_j$. Multiplication by $g_j^{-1}$ gives (7.6); passing the rational differential expression to the associated graded object gives the front-form rule, unless the leading sum cancels.
Tag: "Theorem 7.7 — Weighted initial-form calculus"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

### Definitions and notation

**U-1440 · Certified keystone channel labels and slot-label rule** *(notation)* — Never quote a channel tuple without slot labels. The certified keystone labels are: `(κ_c, κ_s, κ_int) = (-1/49, +1/49, -3/49)`, `K_G = -3/49`, `κ_c + κ_s = 0`, `κ_int survives`. But some internal functions may use slot order: `(κ_c, κ_int, κ_s)`. Therefore every output must say one of: `channels_c_s_int = (...)`, `channels_c_int_s = (...)`, `(kc,ks,kint) = (...)`, `(kc,kint,ks) = (...)`. Unlabelled `channels = (...)` is banned.
Tag: "correction / convention guard"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-0925 · Convention (parity-fixed germ)** *(definition)* — A germ is *parity-fixed* if every component is even in $x$ (invariant under $x\mapsto-x$); then $R$ is even in $x$ and all odd-order poles vanish identically.
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1449 · Core definitional vocabulary for the local calculus** *(notation)* — The first deliverable should be a definition section with these notions: collapsing coordinate, transverse channel, metric valuation, parity-fixed germ, curvature valuation.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1456 · Curvature order (blow-up order, weighted order)** *(definition)* — For a scalar germ $f$ along $D_a$, write $$ \operatorname{ord}_{D_a}(f)=\lambda $$ when $f=z_a^\lambda u$ with $u|_{D_a}\neq0$. Define the signed blow-up order $$ \kappa_{D_a}(f):=-\operatorname{ord}_{D_a}(f). $$ Thus $\kappa>0$ is a pole, $\kappa=0$ is finite nonzero order, and $\kappa<0$ is vanishing. For a positive weight $w=(w_1,\ldots,w_k)$, $$ \operatorname{ord}_w(z^\alpha)=\langle w,\alpha\rangle, \qquad \kappa_w=-\operatorname{ord}_w. $$
Tag: "Definition 1.2 — Curvature order"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1457 · Curvature support and its Newton polyhedron** *(definition)* — Expand the smooth coefficients in (3.2): $$ F_i(z,y)=\sum_{\beta\in\mathbb N^k}f_{i,\beta}(y)z^\beta. $$ First combine equal exponent vectors: $$ c_\alpha(y) = \sum_{i,\beta:\,V_i+\beta=\alpha}f_{i,\beta}(y). $$ At $y=y_0$, define $$ \mathcal S_R(y_0)=\{\alpha:c_\alpha(y_0)\neq0\} $$ and $$ \mathcal N_R = \operatorname{conv}\bigl(\mathcal S_R+\mathbb R_{\ge0}^k\bigr). $$
Tag: "Definition 7.1 — Curvature support"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1458 · Curvature valuation** *(definition)* — $$ \operatorname{val}_D\bigl(R[g]\bigr):= \text{pole order of the scalar curvature $R$ along $D$}. $$
Tag: (none recorded)
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1459 · Curvature valuation object val_D(R[g])** *(notation)* — The key scalar object is $$ \operatorname{val}_D(R[g]), $$ the pole order of scalar curvature along the divisor $D$.
Tag: "the key scalar object"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1460 · Curvature valuation val_D(R[g])** *(notation)* — The key mathematical object is $\operatorname{val}_D(R[g])$, the pole order of scalar curvature along $D$.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1462 · Diagonal divisor-monomial metric germ** *(definition)* — Use local coordinates $$ (t^1,\ldots,t^n) =(z_1,\ldots,z_k,y_{k+1},\ldots,y_n) $$ on the positive orthant $z_a>0$, with $$ D=\bigcup_{a=1}^{k}D_a, \qquad D_a=\{z_a=0\}. $$ A diagonal divisor-monomial metric germ is $$ g=\sum_{i=1}^{n}g_i(dt^i)^2, \qquad g_i=h_i(z,y)z^{P_i}, \qquad z^{P_i}:=\prod_{a=1}^{k}z_a^{p_{ia}}, $$ where $P_i=(p_{i1},\ldots,p_{ik})\in\mathbb R^k$ and every $h_i$ extends smoothly and positively to the corner. The matrix $$ P=(p_{ia})\in M_{n\times k}(\mathbb R) $$ is the metric valuation matrix.
Tag: "Definition 1.1 — Diagonal divisor-monomial metric germ"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
Also appears in: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` · `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1464 · Diagonal-curvature scaffolding: H_i, u_i, beta_ij** *(notation)* — Set $$ H_i=\sqrt{g_i}, \qquad u_i=\log H_i=\frac12\log g_i. $$ For $i\neq j$, define $$ \beta_{ij}=\frac{\partial_iH_j}{H_i}. $$
Tag: "Section 2 opening notation (untitled)"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-0347 · Inverse-channel subclass (parity-fixed collapse pattern)** *(definition)* — Define the inverse-channel subclass by imposing the collapse pattern of interest, for example $g_x\sim Bx^2$, $g_{y_\alpha}\sim A_\alpha x^{-2}$ at a parity-fixed face.
Tag: "possible definition"
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-0348 · Inverse-channel subclass (parity-fixed face)** *(definition)* — The special collapse pattern $$ g_x \sim B\, x^2,\qquad g_{y_\alpha} \sim A_\alpha\, x^{-2} $$ (with all components even in the collapsing coordinate $x$).
Tag: (none recorded)
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1498 · Laurent valuation and pole order** *(definition)* — For a Laurent series `f(t) = t^k u(t), u(0) ≠ 0`, define `v_t(f) = k`. Pole order is `pole(f) = max(0, -v_t(f))`. For vectors/tensors, record valuations componentwise.
Tag: "definition"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1499 · Laurent valuation v_t** *(definition)* — For a Laurent series `f(t) = t^k u(t), u(0) ≠ 0`, define `v_t(f) = k`.
Tag: "definition"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1504 · Master quadric — three jobs (corner vertex evaluation and cancellation condition)** *(notation)* — **Jobs performed by one formula:** 1. Single-face monomial coefficient. 2. Both corner vertex coefficients (evaluate per face). 3. Cancellation condition (vanishing locus of $C$).
Tag: (none recorded)
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1506 · Metric valuation vector** *(definition)* — The exponent matrix $(p_i)$ (or $(p_i,q_i)$ in codimension two) appearing in the monomial expansions of the metric coefficients.
Tag: (none recorded)
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1514 · Parity-fixed inverse-channel face** *(definition)* — At a face $x=0$, a germ is parity-fixed when it is invariant under $x\mapsto-x$ in an adapted parity chart. The inverse-channel pattern in dimension $m+1$ is $$ g_x=Bx^2+O(x^4), \qquad g_{y_\alpha}=A_\alpha x^{-2}+O(1), \qquad \alpha=1,\ldots,m, $$ with all component expansions even in $x$.
Tag: "Definition 1.3 — Parity-fixed inverse-channel face"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1517 · Pole order** *(definition)* — Pole order is `pole(f) = max(0, -v_t(f))`. For vectors/tensors, record valuations componentwise.
Tag: "definition"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1524 · Proposed theorem name** *(notation)* — Role-Singularity Valuation Law
Tag: "proposed theorem name"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1187 · Rational Newton-admissible metric germs** *(definition)* — So the mature class should allow rational Newton-admissible germs: $$ g_i = x^{p_i}y^{q_i} \frac{F_i(x,y,s)}{G_i(x,y,s)}, $$ where $F_i,G_i$ have finite Newton leading support and positive nonvanishing face polynomials on the relevant blown-up quadrant.
Tag: "the mature class should allow rational Newton-admissible germs"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1530 · RC-1 channel-tuple slot-label hazard** *(notation)* — RC-1 convention hazard: never quote channel tuples without slot labels. Current case law: internal tuple order can differ from labelled `(κ_c, κ_s, κ_int)`. The stdout originally printed `(-1/49,-3/49,+1/49)` without slot labels, creating a false contradiction.
Tag: "case law"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-0577 · Role singular stratum types** *(notation)* — a = 0 / b = 0 Δ_n = 0 det S = 0 κ_i = κ_j tangent contact cone apex
Tag: (none recorded)
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-1538 · Role-singular stratum / ROLE_CHART_UNAVAILABLE tokens** *(definition)* — At order 2 for a local graph `P = f(D,S)` with jet `(a,b,A,B,C) = (f_D, f_S, f_DD, f_DS, f_SS)`, the active role transpositions use denominators `a` or `b`. Define: `ROLE_CHART_UNAVAILABLE_D: a = 0`, `ROLE_CHART_UNAVAILABLE_S: b = 0`. The existing vocabulary token is `ROLE_CHART_UNAVAILABLE`.
Tag: "definition"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
Also appears in: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1259 · Three-level separation: pole order, leading coefficient, normal-form coefficient** *(definition)* — Separate three levels: pole order, leading coefficient, normal-form coefficient. The pole order should be invariant. The coefficient may transform unless normalized by a canonical defining function.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1572 · Useful notions for divisor-monomial germs** *(notation)* — Useful notions: - collapsing coordinate; - transverse channel; - metric valuation; - parity-fixed germ; - curvature valuation; - boundary defining function; - canonical channel coordinate.
Tag: "Useful notions"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1573 · Weight-form representation of the collapsing germ** *(notation)* — Write the collapsing germ in weight form, $g_i=h_i(s)\,x^{p_i}y^{q_i}\,u_i$ with $u_i$ a corner unit ($i=0$ spectator, $1,2$ the two coordinates $x,y$).
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1575 · Weighted Newton valuation ν_{a,b}(F)** *(notation)* — For a weighted approach $$ x=\rho\varepsilon^a, \qquad y=\varepsilon^b, $$ define $$ \nu_{a,b}(F) = \min_{(\mu,\nu)\in \operatorname{supp}(F)} (a\mu+b\nu). $$
Tag: "define"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

### Formulas, constructions, examples, worked results

**U-0884 · Approach-direction order function m(a,b) as Newton-polygon support function** *(formula)* — Define approach directions $x=\rho\epsilon^a$, $y=\epsilon^b$; the order becomes $m(a,b)=\max_v-\langle(a,b),v\rangle$.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1434 · Balanced-corner slope-dependent leading coefficient** *(example)* — The balanced corner has slope-dependent leading coefficients, for example terms depending on $$ (s+8\pi\rho^2)^2. $$ That is not captured by a single monomial unit in $J,Q$. It is a Newton/blow-up leading form.
Tag: "probably too rich for the smallest monomial-unit class"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-0893 · Boxed restatement of the finite-jet principle** *(formula)* — The correct claim is: $$ \boxed{ \text{the pole is determined by exponent data plus a finite leading-unit jet.} } $$
Tag: "The correct claim is"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1439 · Candidate theorem statement, v0** *(construction)* — Let `γ(t)` be a one-parameter exact-ℚ or exact-symbolic family crossing a role stratum at `t = 0`. Let `y(t)` be the unsolvable output derivative for that role... Assume `v_t(y) = m > 0`... Let `Λ_i(t)` be the transported coupling channel native to the failing output role, with `Λ_i(t) ~ t^{-m} · unit(t)`, `κ_{c,i}(t) = -Λ_i(t)^2 / q_0(t)^2`, and let `h = Σ_i κ_{c,i} dE_i ⊗ dE_i`, `g_DBP = -h^{-1}`. Then the pole order of the scalar curvature of `g_DBP` is determined by a finite valuation ledger: `PoleOrder(R[g_DBP]) = Function( v_t(y), v_t(Λ_i), v_t(κ_{c,i}), v_t(g_DBP components), v_t(det g_DBP), v_t(Brioschi numerator), symmetry/fixed-locus correction )`.
Tag: "candidate theorem statement, v0"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1445 · Codimension-two corner vertex data** *(construction)* — For a normal-crossing corner $D=\{xy=0\}$ the polar support of $R$ is controlled by the vertices $$ V_1 = \bigl(-(p_1+2),-q_1\bigr),\quad V_2 = \bigl(-p_2,-(q_2+2)\bigr),\quad V_0 = (-p_0,-q_0) $$ after deletion of vertices whose coefficients vanish (master-quadric cancellation).
Tag: "already computed for KN"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1451 · Corner calculus candidate vertices V_x, V_y, V_s** *(construction)* — Let $$ D=\{xy=0\}. $$ Start with monomial data $$ g_i=h_i(s)x^{p_i}y^{q_i}. $$ For pure monomial diagonal data, the curvature support should be controlled by candidate vertices of the form $$ V_x=(-(p_x+2),-q_x), $$ $$ V_y=(-p_y,-(q_y+2)), $$ and, for a spectator coordinate $s$, $$ V_s=(-p_s,-q_s). $$
Tag: "the curvature support should be controlled by candidate vertices"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1453 · Corner-order / front-face facet findings (KN and synthetic (4,4),(4,3))** *(worked-result)* — KN from certified face data → the `lead7_test9` wedge; synthetic (4,4),(4,3) validated by direct curvature; corner order drops below both faces; balanced facet ⟹ front-face (mixed) coefficient.
Tag: "validated by direct curvature"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1461 · DBP channel-inverse metric, n=2** *(formula)* — Paper-level definition: `h = Σ_i κ_{c,i} dE_i ⊗ dE_i`, `g_DBP = -h^{-1}`. This must be re-certified before being used as load-bearing proof currency.
Tag: "paper-level definition; must be re-certified before being used as load-bearing proof currency"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
Also appears in: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-0937 · Decomposition of the universal coefficient 14** *(formula)* — The number $14$ is $6\cdot2+2\cdot1$: radial focusing plus transverse fibre shear for a two–dimensional fibre.
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1463 · Diagonal normal form as computational gauge (invariance boxed statement)** *(formula)* — Boundary-adapted coordinate changes can introduce off-diagonal metric terms. The theorem should not claim diagonality is preserved. The correct statement is: $$ \boxed{ \text{the diagonal normal form is a computational gauge; the scalar valuation is coordinate-invariant.} } $$
Tag: "Important warning"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1470 · Equivalence of face data and metric weights (synthetic corner verification)** *(example)* — The face data and the raw metric weights are equivalent inputs, related by an explicit shift; a single-monomial germ with the correct weights already realises the polytope. The rule is verified for synthetic $(4,4)$ and $(4,3)$ corners by direct curvature (certificate pfc_test2).
Tag: ""verified for synthetic (4,4) and (4,3) corners by direct curvature (certificate pfc_test2)""
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-0994 · Exact model (pure parity-fixed) and Kerr–Newman special case m=2** *(worked-result)* — **Exact model (pure parity-fixed).** $$ ds^2 = B x^2\, dx^2 + x^{-2}\sum_{\alpha=1}^{m} A_\alpha\, dy_\alpha^2 \quad\Longrightarrow\quad R = -\frac{m(m+5)}{B}\, x^{-4}. $$ **Special case $m=2$ (Kerr–Newman faces).** $$ R = -\frac{14}{B}\, x^{-4}. $$
Tag: (none recorded)
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1471 · Exact parity-fixed model metric and curvature** *(worked-result)* — This is the pure parity-fixed normal form, with the exact model $ds^2=Bx^2dx^2+x^{-2}\sum_{\alpha=1}^m A_\alpha dy_\alpha^2$ giving $R=-\frac{m(m+5)}{B}x^{-4}$.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1472 · Exact structural cancellation example (R identically 0)** *(example)* — For $$ d\ell^2=(dr)^2+r^{4/(m+1)}\sum_{\alpha=1}^{m}(dy_\alpha)^2, $$ Proposition 5.6 gives $R\equiv0$. The nominal $r^{-2}$ vertex is deleted by the master-quadric equation itself. This is the clean control showing why a zero vertex coefficient must not be reported as a pole.
Tag: "Example 8.2 — Exact structural cancellation"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1027 · Front-face coefficient (facet-parallel balanced direction)** *(construction)* — At a facet-parallel (balanced) direction the whole facet is optimal, so the leading coefficient collects the entire facet — a projective front-face coefficient that neither single face resolves.
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1479 · Gaussian curvature formula for diagonal surface metric** *(formula)* — For a diagonal surface metric `ds² = E(t,y) dt² + G(t,y) dy²`, Gaussian curvature can be written as `K = -1/(2√(E G)) [ ∂_t( (∂_t G)/√(E G) ) + ∂_y( (∂_y E)/√(E G) ) ]`. This formula is quoted in the GTD/DBP paper for the diagonal GTD case and is useful as a local valuation model.
Tag: "quoted in the GTD/DBP paper; useful as a local valuation model"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1480 · Gaussian curvature of a diagonal surface metric** *(formula)* — For a diagonal surface metric `ds² = E(t,y) dt² + G(t,y) dy²` Gaussian curvature can be written as `K = -1/(2√(E G)) [ ∂_t( (∂_t G)/√(E G) ) + ∂_y( (∂_y E)/√(E G) ) ]`
Tag: "quoted in the GTD/DBP paper for the diagonal GTD case"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1036 · General curvature Newton support generated by Lamé curvature terms** *(formula)* — More generally, the scalar curvature should have a finite curvature Newton support generated by the Lamé curvature terms: $$ \frac{\partial_i\beta_{ij}}{H_iH_j}, \qquad \frac{\partial_j\beta_{ji}}{H_iH_j}, \qquad \frac{\beta_{ki}\beta_{kj}}{H_iH_j}. $$
Tag: "should have a finite curvature Newton support"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1482 · Generic diagonal-metric pole-order derivation** *(formula)* — Suppose a generic role boundary has `E(t,y) ~ e₂(y) t^(2m)`, `G(t,y) ~ g₀(y) + g_ℓ(y) t^ℓ +...` with `g_ℓ ≠ 0`. Then `√(E G) ~ t^m`, `∂_t G ~ t^(ℓ-1)`, `(∂_t G)/√(E G) ~ t^(ℓ-1-m)`, `∂_t(...) ~ t^(ℓ-2-m)`, `1/√(E G) ~ t^(-m)`, so the first term predicts `K ~ t^(ℓ - 2 - 2m)`, `PoleOrder = 2m + 2 - ℓ`.
Tag: "derivation from the diagonal curvature formula"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1483 · Generic first-slope specialization: PoleOrder = 2m+1 and PoleOrder = 3** *(formula)* — For the generic first-slope case `ℓ = 1`: `PoleOrder = 2m + 1`. For simple zeros `m = 1`: `PoleOrder = 3`. This matches the generic role-boundary seed cases.
Tag: "matches the generic role-boundary seed cases"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1488 · GTD/DBP paper-level n=2 seed (source anchor 3)** *(worked-result)* — the `n=2` DBP metric exists as `g_DBP = -h^{-1}`, with `h = Σ κ_{c,i} dE_i ⊗ dE_i`; role boundaries occur where output charts become unsolvable and `Λ_D ∝ 1/a`, `Λ_S ∝ 1/b`; on Kerr, extremal has pole order 3, Schwarzschild has pole order 4, and Davies is finite for DBP.
Tag: "paper-level seed (source anchor, not a proof substitute)"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-0346 · Inverse-channel subclass** *(construction)* — At a parity-fixed face, the characteristic pattern is $$ g_x\sim Bx^2, \qquad g_{y_\alpha}\sim A_\alpha x^{-2}. $$ More generally, inverse-channel assemblies should arise from channel functions $\Lambda_\rho$ through entries of the form $$ g_{ii} \sim \sum_\rho \Lambda_\rho^{-2} \times \text{unit}. $$ This distinguishes the project from arbitrary diagonal metric asymptotics.
Tag: "should not be merely motivational. It should impose extra structure"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1491 · Kerr-Newman instance of the corner vertex rule** *(example)* — For Kerr–Newman ($g_S\sim x^{-6}$, $g_Q\sim x^2y^{-2}$, $g_J\sim x^{-2}y^2$) the spectator $V_0=(6,0)$ is non–polar, $A=-84\ne0$, $B=-12\ne0$, so the polytope is $\{V_1,V_2\}=\{(-4,2), (2,-4)\}$ and $m(a)=\max(4a-2,4-2a)$.
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1493 · Kerr–Newman divisor table** *(worked-result)* — | Divisor | Local type | Pole order | |———————-|——————|————| | $T=0$ | generic collapse | 3 | | $\Omega=0$ or $J=0$ | parity-fixed | 4 | | $\Phi_e=0$ or $Q=0$ | parity-fixed | 4 | | $J=Q=0$ | corner | Newton polygon | This table is the concrete payoff of Theorems A and B plus the corner rule.
Tag: "flagship application"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`
Also appears in: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1494 · Kerr–Newman double-reflection corner: vertices, coefficients, and balanced wedge** *(worked-result)* — The sectorwise corner exponents are $$ P_s=(-6,0), \qquad P_x=(2,-2), \qquad P_y=(-2,2). $$ The normal vertices are $V_x=(-4,2)$, $V_y=(2,-4)$, and the raw master coefficients are $A=-84$, $B=-12$. Hence neither vertex cancels. Along $x=\rho\epsilon^a$, $y=\epsilon$, $$ \boxed{ m(a)=\max(4a-2,\,4-2a). } $$ The minimum $m(1)=2$ occurs on the balanced direction. The balanced KN metric contains competing monomials whose leading face depends on the projective ratio $\rho$. The vertices and wedge come from the exponent support. The nontrivial coefficient as a function of $\rho$ comes from the full weighted initial metric through Theorem 7.7; it does not follow from the exponent matrix alone. This retains the supplied mixed-front result without pretending that two isolated face residues determine it. The global KN curvature expression is not used by the general proofs.
Tag: "Section 9.2 — Double-reflection corner"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1495 · Kerr–Newman single-face curvature classification table** *(worked-result)* — | Divisor | Local type | Curvature result | |—|—|—| | $T=0$ | generic quadratic collapse with finite transverse channels | order $3$, coefficient from Theorem 5.2 | | $\Omega=0$ or $J=0$ | parity-fixed inverse-channel face, $m=2$ | order $4$, coefficient $-14/B_J$ | | $\Phi_e=0$ or $Q=0$ | parity-fixed inverse-channel face, $m=2$ | order $4$, coefficient $-14/B_Q$ | These are the supplied inverse-channel Kerr–Newman work's already-derived local germs, specialized via Theorems 5.2 and 5.4.
Tag: "Section 9.1 — Single faces"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1082 · Kerr–Newman spectator fan** *(worked-result)* — **Kerr–Newman spectator fan (validated cross-check).** - Wedge support: $\max(4a-2,\,4-2a)$. - Vertex coefficients (balanced assignment): $A=-84$, $B=-12$. - Sector-weight alternative (one side): $-28 = 2\cdot(-14)$. (The B1 crown experiment decides which weighting is realised.)
Tag: "validated cross-check"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1496 · Key evaluation of the master quadric on the inverse-channel exponent vector** *(formula)* — **Key evaluation.** $$ C(2,-2,\dots,-2) = -m(m+5). $$
Tag: (none recorded)
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1091 · Lamé formula for scalar curvature of a diagonal metric (engine E1)** *(formula)* — For a diagonal metric $g=\sum_i H_i^2 (dx^i)^2$ with Lamé coefficients $H_i$ and $$ \beta_{ij} = \frac{\partial_i H_j}{H_i}\quad(i\neq j), $$ the scalar curvature is $$ R = -2\sum_{i<j} \frac{1}{H_i H_j} \Biggl[ \partial_i\beta_{ij} + \partial_j\beta_{ji} + \sum_{k\neq i,j} \beta_{ki}\beta_{kj} \Biggr]. $$ This is the computational engine that turns a metric germ into $R$ without expanding the full Christoffel–Ricci expression by hand.
Tag: "Verified for fully general n=3; n=4 polynomial fixtures exist but need lightening before re-run"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1105 · Log-conformal-factor substitution for diagonal metrics** *(construction)* — For $g_i=e^{2u_i}$, write scalar curvature in terms of $u_i$, $\partial u_i$, and $\partial^2u_i$; then substitute $u_i=\frac12(p_i\log x+\log h_i)$.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1509 · n=3 lift candidate-h_3 test criteria** *(construction)* — a valuation-ledger method independent of the exact `h_3` choice; a test for candidate `h_3` metrics: Does the candidate reproduce the n=2 pole valuation law under charge suppression? Does it distinguish generic role boundaries from reflection-fixed boundaries? Does it stay finite on n=3 Davies while diverging on extremality? obstruction language if no candidate survives.
Tag: "Lead C can support the n=3 lift by providing"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1510 · Newton-polygon vertices for codimension-two corner** *(formula)* — The current note states that the polar support of (R) is controlled by vertices V_1=(-(p_1+2),-q_1), V_2=(-p_2,-(q_2+2)), V_0=(-p_0,-q_0), with explicit cancellation conditions.
Tag: (none recorded)
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1512 · Output-role channels, n=2 seed** *(formula)* — From the GTD/DBP paper: `Λ_P = B`, `Λ_D = (A b - a B) / a`, `Λ_S = (C a - b B) / b`, `κ_{c,i} = -Λ_i^2 / q_0^2`, `q_0 = 1 + a^2 + b^2`. At `a = 0`, the `D`-output channel may diverge. At `b = 0`, the `S`-output channel may diverge.
Tag: "paper-level definition (source anchor, GTD/DBP paper)"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1157 · PFC m(m+5) decomposition identity** *(formula)* — `m(m+5)=6m+m(m−1)` = radial focusing + transverse fibre shear; m=2 (3D state space) ⟹ 14.
Tag: "Certified for general m"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1518 · Pole-order invariance under boundary-adapted coordinate change** *(formula)* — Under a boundary-adapted coordinate change $$ x'=c(y)x+O(x^2), \qquad c(y)>0, $$ the functions $x$ and $x'$ generate the same divisor filtration. Therefore the scalar pole order of $R[g]$ is invariant. If $$ R\sim C(y)x^{-r}, $$ then in the new defining function, $$ R\sim C(y)c(y)^r(x')^{-r}. $$ So: $$ \boxed{ \text{pole order is invariant, while the coefficient depends on the defining function.} } $$ The coefficient becomes meaningful only after choosing a canonical defining function, such as a channel coordinate $x=\Lambda$ or a role divisor coordinate $J,Q,U_S$.
Tag: "should be proved as a valuation statement"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1529 · Rational-germ valuation additivity** *(formula)* — For rational germs, $$ \nu_{a,b}\!\left(\frac{F}{G}\right) = \nu_{a,b}(F)-\nu_{a,b}(G), $$ provided the leading face polynomial does not vanish at the slope.
Tag: "For rational germs"
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1531 · Reflection order-4 via −m(m+5)/B normal form at m=2 (n=3 DBP instance)** *(formula)* — reflection order-4 via the `−m(m+5)/B` normal form at m=2 (Tests 7,8,10).
Tag: "fully symbolic"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1199 · rem:transverse-poles (The transverse x^-2 poles are essential)** *(worked-result)* — The collapsing-only form $ds^2=Bx^2dx^2+dy^2+dz^2$ is flat ($R\equiv0$, after $r=\sqrt B\,x^2/2$): the $m=0$ member has no fibre. The order-$4$ pole needs a genuinely collapsing fibre, i.e. the transverse $x^{-2}$ poles. The DBP reflection faces carry them, so the reflection corollary applies with $m=2$; it promotes the generic order $3$ to the reflection order $4$, and makes the coefficient $-14/B$ inevitable rather than a symbolic coincidence.
Tag: (none recorded)
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1544 · Seed evidence table (Kerr/RN/vdW)** *(worked-result)* — Kerr extremal (`T=M_S=0`, `S=2πJ`): `R[g_DBP] ~ (S-2πJ)^(-3)`, generic simple role boundary. Kerr Schwarzschild (`Ω=M_J=0`, `J=0`): `R[g_DBP] ~ J^(-4)`, reflection-fixed role boundary. RN Extremal: order 3, generic simple role boundary. RN `Q=0`: order 4, reflection-fixed role boundary. vdW `P=0` boundary: order 3, generic simple role boundary. Kerr/RN Davies: GTD order 2, DBP finite, transition (not role-boundary). vdW spinodal: GTD order 2, DBP finite, transition (not role-boundary).
Tag: "Known/paper-level behavior"
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1545 · Seed evidence: Kerr extremal boundary** *(worked-result)* — Kerr | Extremal `T=M_S=0`, `S=2πJ` | `R[g_DBP] ~ (S-2πJ)^(-3)` | generic simple role boundary
Tag: "Known/paper-level behavior"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1546 · Seed evidence: Kerr Schwarzschild boundary** *(worked-result)* — Kerr | Schwarzschild `Ω=M_J=0`, `J=0` | `R[g_DBP] ~ J^(-4)` | reflection-fixed role boundary
Tag: "Known/paper-level behavior"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1547 · Seed evidence: Kerr/RN Davies transition** *(worked-result)* — Kerr/RN | Davies | GTD order 2, DBP finite | transition, not role-boundary
Tag: "Known/paper-level behavior"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1548 · Seed evidence: RN extremal boundary** *(worked-result)* — RN | Extremal | order 3 | generic simple role boundary
Tag: "Known/paper-level behavior"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1549 · Seed evidence: RN Q=0 boundary** *(worked-result)* — RN | `Q=0` | order 4 | reflection-fixed role boundary
Tag: "Known/paper-level behavior"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1550 · Seed evidence: vdW P=0 boundary** *(worked-result)* — vdW | `P=0` boundary | order 3 | generic simple role boundary
Tag: "Known/paper-level behavior"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1551 · Seed evidence: vdW spinodal transition** *(worked-result)* — vdW | spinodal | GTD order 2, DBP finite | transition, not role-boundary
Tag: "Known/paper-level behavior"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1552 · Single-face specialization of the master quadric, C(p)** *(formula)* — For one face, with normal exponent $p_0$ and transverse exponents $p_1,\ldots,p_m$, this is $$ C(p) = -\frac12 \left[ \sum_\alpha p_\alpha^2 + \sum_{\alpha<\beta}p_\alpha p_\beta -(p_0+2)\sum_\alpha p_\alpha \right]. \tag{4.3} $$ The same quadratic form supplies single-face monomial coefficients, normal corner-vertex coefficients, and the first structural cancellation equation $C=0$.
Tag: "Section 4, unlabeled specialization of (4.1)/(4.2) — eq. (4.3)"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1231 · Stratum typing of degeneracies** *(worked-result)* — Stratum typing of degeneracies | leads flagged; typing OPEN | 1 | Cheap, exact, feeds the refusal vocabulary directly (A-004). Filler-grade work, permanent value. | L0 refusals, L2
Tag: "leads flagged; typing OPEN"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-1570 · Two-face corner example: R = -6x^-4 - 6y^-4** *(example)* — Consider $$ \boxed{ d\ell^2 = x^{-2}y^{-2}(ds)^2+x^2(dx)^2+y^2(dy)^2. } \tag{8.1} $$ The exponent rows are $P_s=(-2,-2)$, $P_x=(2,0)$, $P_y=(0,2)$. The normal master coefficients are $C_x=C_y=-6$, and the tangential coefficient is zero because all units are constant. Thus $$ \boxed{ R=-6x^{-4}-6y^{-4}. } \tag{8.2} $$ Independent check: put $r=x^2/2$, $t=y^2/2$; then $d\ell^2=(dr)^2+(dt)^2+w(r,t)^2(ds)^2$, $w=(4rt)^{-1/2}$. For a one-dimensional warped fibre over a flat two-dimensional base, $R=-2w^{-1}\Delta w=-\frac3{2r^2}-\frac3{2t^2}=-6x^{-4}-6y^{-4}$. Along $x=\rho\epsilon^a$, $y=\epsilon^b$, $\kappa_{(a,b)}(R)=\max(4a,4b)$. On the balanced face $a=b$, the front coefficient is $-6(\rho^{-4}+1)$, which never cancels for $\rho>0$.
Tag: "Example 8.1 — A two-face corner"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

## The shelf — reusable formulas, definitions & notation

**U-0884 · Approach-direction order function m(a,b) as Newton-polygon support function** (formula) — Define approach directions $x=\rho\epsilon^a$, $y=\epsilon^b$; the order becomes $m(a,b)=\max_v-\langle(a,b),v\rangle$.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1587 · asymptotic fixed face** (corollary) — Assume a diagonal, even, $C^2$ polyhomogeneous germ for which $$ g_{xx}=B(y)x^2+O(x^4),\qquad g_{\alpha\alpha}=A_\alpha(y)x^{-2}+O(1), $$ with positive $B,A_\alpha$ and uniform control of the stated remainders and transverse derivatives. Then $$ R=-\frac{m(m+5)}{B(y)}x^{-4}+O(x^{-2}). $$
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1435 · Bottom-line highest-value first proof target** (prediction) — generic simple role boundary = order 3 reflection-fixed simple role boundary = order 4 transition locus = not a role-boundary pole
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-0892 · Boundary robustness under parity-preserving boundary changes (E2, computer-verified)** (proposition) — Under a boundary-adapted change $$ x = c(y)\, x' + k\, (x')^2,\qquad c>0, $$ - the transformed collapsing amplitude becomes $B' = B\, c^4$; - the order-4 pole law remains form-invariant when read with $B'$: $$ \text{leading coefficient} = -\frac{m(m+5)}{B'}; $$ - the odd (order-3) coefficient vanishes if and only if the change preserves parity ($k=0$). Thus pole order is invariant, and the normalised leading coefficient is form-invariant under parity-preserving boundary changes.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-0893 · Boxed restatement of the finite-jet principle** (formula) — The correct claim is: $$ \boxed{ \text{the pole is determined by exponent data plus a finite leading-unit jet.} } $$
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-0897 · Cancellation / deletion (vertex survival) rule** (lemma) — Write the leading expansion along a weighted approach as $$ R = \sum_v C_v(\rho,s)\varepsilon^{\langle w,v\rangle} + \text{higher weighted order}. $$ A candidate vertex survives if $$ C_v(\rho,s)\not\equiv 0 $$ on the relevant slope chamber. Equivalently, $$ v\in\mathcal V_R^{\mathrm{surv}} \quad\Longleftrightarrow\quad C_v(\rho,s)\not\equiv 0. $$ This is where the real mathematics lives: structural cancellations, surviving mixed-channel terms, and corner transitions.
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1439 · Candidate theorem statement, v0** (construction) — Let `γ(t)` be a one-parameter exact-ℚ or exact-symbolic family crossing a role stratum at `t = 0`. Let `y(t)` be the unsolvable output derivative for that role... Assume `v_t(y) = m > 0`... Let `Λ_i(t)` be the transported coupling channel native to the failing output role, with `Λ_i(t) ~ t^{-m} · unit(t)`, `κ_{c,i}(t) = -Λ_i(t)^2 / q_0(t)^2`, and let `h = Σ_i κ_{c,i} dE_i ⊗ dE_i`, `g_DBP = -h^{-1}`. Then the pole order of the scalar curvature of `g_DBP` is determined by a finite valuation ledger: `PoleOrder(R[g_DBP]) = Function( v_t(y), v_t(Λ_i), v_t(κ_{c,i}), v_t(g_DBP components), v_t(det g_DBP), v_t(Brioschi numerator), symmetry/fixed-locus correction )`.
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1440 · Certified keystone channel labels and slot-label rule** (notation) — Never quote a channel tuple without slot labels. The certified keystone labels are: `(κ_c, κ_s, κ_int) = (-1/49, +1/49, -3/49)`, `K_G = -3/49`, `κ_c + κ_s = 0`, `κ_int survives`. But some internal functions may use slot order: `(κ_c, κ_int, κ_s)`. Therefore every output must say one of: `channels_c_s_int = (...)`, `channels_c_int_s = (...)`, `(kc,ks,kint) = (...)`, `(kc,kint,ks) = (...)`. Unlabelled `channels = (...)` is banned.
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1444 · Codimension-k base curvature polytope** (corollary) — The base curvature polytope of a codimension-$k$ diagonal monomial-unit germ has at most $n$ directional vertices $$ V_a=-P_a-2e_a, \qquad V_\mu=-P_\mu. $$ The weighted order and coefficient follow from Theorem 7.2. No new global curvature calculation is needed as $k$ increases.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-0916 · Codimension-k generalization conjecture** (prediction) — For $D=\{x_1\cdots x_k=0\}$ and $g_i=h_i\,x_1^{p_{i1}}\cdots x_k^{p_{ik}}$, seek a finite set of curvature exponent vectors $\mathcal V(g)\subset\mathbb Z^k$ such that along $x_j=\epsilon^{a_j}$, the curvature pole order is $m(a)=\max_{v\in\mathcal V(g)}-\langle a,v\rangle$.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1445 · Codimension-two corner vertex data** (construction) — For a normal-crossing corner $D=\{xy=0\}$ the polar support of $R$ is controlled by the vertices $$ V_1 = \bigl(-(p_1+2),-q_1\bigr),\quad V_2 = \bigl(-p_2,-(q_2+2)\bigr),\quad V_0 = (-p_0,-q_0) $$ after deletion of vertices whose coefficients vanish (master-quadric cancellation).
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1448 · Consequence (i): sub-additive corner order** (corollary) — The order is piecewise linear — a Newton polygon — each edge carrying one face and the vertex the balanced direction, so $\min_a m(a)$ can drop below both single-face orders: two order-$4$ faces can meet at an order-$2$ corner.
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-0925 · Convention (parity-fixed germ)** (definition) — A germ is *parity-fixed* if every component is even in $x$ (invariant under $x\mapsto-x$); then $R$ is even in $x$ and all odd-order poles vanish identically.
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1449 · Core definitional vocabulary for the local calculus** (notation) — The first deliverable should be a definition section with these notions: collapsing coordinate, transverse channel, metric valuation, parity-fixed germ, curvature valuation.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1451 · Corner calculus candidate vertices V_x, V_y, V_s** (construction) — Let $$ D=\{xy=0\}. $$ Start with monomial data $$ g_i=h_i(s)x^{p_i}y^{q_i}. $$ For pure monomial diagonal data, the curvature support should be controlled by candidate vertices of the form $$ V_x=(-(p_x+2),-q_x), $$ $$ V_y=(-p_y,-(q_y+2)), $$ and, for a spectator coordinate $s$, $$ V_s=(-p_s,-q_s). $$
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1454 · Corollary 1 (Asymptotic parity–fixed face) [cor:asymp]** (corollary) — If near $x=0$, with all components even in $x$, $$ g_x=B(y)x^2+O(x^4),\qquad g_{y_\alpha}=A_\alpha(y)x^{-2}+O(1),\qquad B,A_\alpha>0, $$ then $R=-m(m+5)\,x^{-4}/B(y)+O(x^{-2})$. The odd pole $x^{-3}$ is absent by parity, and the leading coefficient is independent of the amplitudes $A_\alpha(y)$ and of all even subleading data.
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-0104 · Corollary 1 — Parity-fixed inverse-channel face** (corollary) — For the parity-fixed inverse-channel face, $$ a=2, \qquad b_\alpha=-2 \quad \text{for all }\alpha. $$ Then $$ \sum_\alpha b_\alpha=-2m, \qquad \sum_\alpha b_\alpha^2=4m, $$ so Theorem 1 gives $$ R = -\frac{m(m+5)}{B}x^{-4} + \cdots. $$ Thus $$ \boxed{ R = -\frac{m(m+5)}{B}x^{-4} + O(x^{-2}). } $$ For $m=2$, $$ R=-\frac{14}{B}x^{-4}+O(x^{-2}), $$ which is the structural source of the Kerr–Newman reflection-face coefficient.
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-0929 · Corollary 2 — Generic extremal collapse is a cancellation case** (corollary) — For generic extremal collapse, $$ a=2, \qquad b_\alpha=0. $$ Then the $x^{-4}$ coefficient in Theorem 1 vanishes. The generic face therefore drops to the next term. Assume $$ g_x=A x^2+O(x^3), $$ and $$ g_{y_\alpha}=P_{\alpha0}+P_{\alpha1}x+O(x^2). $$ Then $$ \boxed{ R = \frac{1}{A} \sum_{\alpha=1}^{m} \frac{P_{\alpha1}}{P_{\alpha0}} x^{-3} + O(x^{-2}). } $$ Conceptual message: $$ \boxed{ \text{Generic quadratic collapse detects transverse first drift.} } $$ This explains why the Kerr–Newman extremal face has an order-3 pole and why its coefficient is governed by transverse monotonicity.
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1456 · Curvature order (blow-up order, weighted order)** (definition) — For a scalar germ $f$ along $D_a$, write $$ \operatorname{ord}_{D_a}(f)=\lambda $$ when $f=z_a^\lambda u$ with $u|_{D_a}\neq0$. Define the signed blow-up order $$ \kappa_{D_a}(f):=-\operatorname{ord}_{D_a}(f). $$ Thus $\kappa>0$ is a pole, $\kappa=0$ is finite nonzero order, and $\kappa<0$ is vanishing. For a positive weight $w=(w_1,\ldots,w_k)$, $$ \operatorname{ord}_w(z^\alpha)=\langle w,\alpha\rangle, \qquad \kappa_w=-\operatorname{ord}_w. $$
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1457 · Curvature support and its Newton polyhedron** (definition) — Expand the smooth coefficients in (3.2): $$ F_i(z,y)=\sum_{\beta\in\mathbb N^k}f_{i,\beta}(y)z^\beta. $$ First combine equal exponent vectors: $$ c_\alpha(y) = \sum_{i,\beta:\,V_i+\beta=\alpha}f_{i,\beta}(y). $$ At $y=y_0$, define $$ \mathcal S_R(y_0)=\{\alpha:c_\alpha(y_0)\neq0\} $$ and $$ \mathcal N_R = \operatorname{conv}\bigl(\mathcal S_R+\mathbb R_{\ge0}^k\bigr). $$
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1458 · Curvature valuation** (definition) — $$ \operatorname{val}_D\bigl(R[g]\bigr):= \text{pole order of the scalar curvature $R$ along $D$}. $$
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1459 · Curvature valuation object val_D(R[g])** (notation) — The key scalar object is $$ \operatorname{val}_D(R[g]), $$ the pole order of scalar curvature along the divisor $D$.
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1460 · Curvature valuation val_D(R[g])** (notation) — The key mathematical object is $\operatorname{val}_D(R[g])$, the pole order of scalar curvature along $D$.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1461 · DBP channel-inverse metric, n=2** (formula) — Paper-level definition: `h = Σ_i κ_{c,i} dE_i ⊗ dE_i`, `g_DBP = -h^{-1}`. This must be re-certified before being used as load-bearing proof currency.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-0937 · Decomposition of the universal coefficient 14** (formula) — The number $14$ is $6\cdot2+2\cdot1$: radial focusing plus transverse fibre shear for a two–dimensional fibre.
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1462 · Diagonal divisor-monomial metric germ** (definition) — Use local coordinates $$ (t^1,\ldots,t^n) =(z_1,\ldots,z_k,y_{k+1},\ldots,y_n) $$ on the positive orthant $z_a>0$, with $$ D=\bigcup_{a=1}^{k}D_a, \qquad D_a=\{z_a=0\}. $$ A diagonal divisor-monomial metric germ is $$ g=\sum_{i=1}^{n}g_i(dt^i)^2, \qquad g_i=h_i(z,y)z^{P_i}, \qquad z^{P_i}:=\prod_{a=1}^{k}z_a^{p_{ia}}, $$ where $P_i=(p_{i1},\ldots,p_{ik})\in\mathbb R^k$ and every $h_i$ extends smoothly and positively to the corner. The matrix $$ P=(p_{ia})\in M_{n\times k}(\mathbb R) $$ is the metric valuation matrix.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1463 · Diagonal normal form as computational gauge (invariance boxed statement)** (formula) — Boundary-adapted coordinate changes can introduce off-diagonal metric terms. The theorem should not claim diagonality is preserved. The correct statement is: $$ \boxed{ \text{the diagonal normal form is a computational gauge; the scalar valuation is coordinate-invariant.} } $$
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1464 · Diagonal-curvature scaffolding: H_i, u_i, beta_ij** (notation) — Set $$ H_i=\sqrt{g_i}, \qquad u_i=\log H_i=\frac12\log g_i. $$ For $i\neq j$, define $$ \beta_{ij}=\frac{\partial_iH_j}{H_i}. $$
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1465 · Directional curvature channels identity (the calculus engine)** (lemma) — Define $$ \mathcal Q_j(u):= \sum_{i\neq j} \left[ \partial_j^2u_i +(\partial_ju_i)^2 -(\partial_ju_j)(\partial_ju_i) \right] + \sum_{\substack{r<s\\r,s\neq j}} (\partial_ju_r)(\partial_ju_s). \tag{2.2} $$ Then $$ \boxed{ R[g] = -2\sum_{j=1}^{n}e^{-2u_j}\mathcal Q_j(u) = -2\sum_{j=1}^{n}\frac{\mathcal Q_j(u)}{g_j}. } \tag{2.3} $$ Proof: Because $\beta_{ij}=e^{u_j-u_i}\partial_i u_j$, one gets $\frac1{H_iH_j}\partial_i\beta_{ij}=e^{-2u_i}[\partial_i^2u_j+(\partial_i u_j)^2-(\partial_i u_i)(\partial_i u_j)]$ and $\frac{\beta_{\ell i}\beta_{\ell j}}{H_iH_j}=e^{-2u_\ell}(\partial_\ell u_i)(\partial_\ell u_j)$; grouping (2.1) by differentiation direction gives (2.3). Equation (2.3) is the engine of the calculus: scalar curvature is a sum of $n$ directional channels, and the $j$-th channel is divided only by $g_j$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1470 · Equivalence of face data and metric weights (synthetic corner verification)** (example) — The face data and the raw metric weights are equivalent inputs, related by an explicit shift; a single-monomial germ with the correct weights already realises the polytope. The rule is verified for synthetic $(4,4)$ and $(4,3)$ corners by direct curvature (certificate pfc_test2).
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-0994 · Exact model (pure parity-fixed) and Kerr–Newman special case m=2** (worked-result) — **Exact model (pure parity-fixed).** $$ ds^2 = B x^2\, dx^2 + x^{-2}\sum_{\alpha=1}^{m} A_\alpha\, dy_\alpha^2 \quad\Longrightarrow\quad R = -\frac{m(m+5)}{B}\, x^{-4}. $$ **Special case $m=2$ (Kerr–Newman faces).** $$ R = -\frac{14}{B}\, x^{-4}. $$
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1471 · Exact parity-fixed model metric and curvature** (worked-result) — This is the pure parity-fixed normal form, with the exact model $ds^2=Bx^2dx^2+x^{-2}\sum_{\alpha=1}^m A_\alpha dy_\alpha^2$ giving $R=-\frac{m(m+5)}{B}x^{-4}$.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1473 · Expected deliverable: Theorem (Role-Singularity Valuation Law, n=2 seed)** (theorem) — Let F(D,S,P)=0 be a regular 3-role constraint surface away from the role boundary, with channel-inverse metric g_DBP=-h^{-1}. Let γ(t) cross a simple role boundary at t=0 where one output derivative vanishes to order 1. If the boundary is not fixed by a role-reflection symmetry and the transverse channel has nonzero first variation, then R[g_DBP] has pole order 3. If the boundary is fixed by an involutive role-reflection symmetry forcing the cross-coupling derivative to vanish, and the native channel collapse is simple, then R[g_DBP] has pole order 4. In both cases, the leading coefficient is determined by the valuation ledger of the native role channel and the first non-cancelling Brioschi numerator term. Transition loci such as Davies/spinodal are not role-boundary strata and are not detected by this pole law.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1474 · Expected theorem deliverable (Role-Singularity Valuation Law, n=2 seed)** (theorem) — Theorem (Role-Singularity Valuation Law, n=2 seed). Let F(D,S,P)=0 be a regular 3-role constraint surface away from the role boundary, with channel-inverse metric g_DBP=-h^{-1}. Let γ(t) cross a simple role boundary at t=0 where one output derivative vanishes to order 1. If the boundary is not fixed by a role-reflection symmetry and the transverse channel has nonzero first variation, then R[g_DBP] has pole order 3. If the boundary is fixed by an involutive role-reflection symmetry forcing the cross-coupling derivative to vanish, and the native channel collapse is simple, then R[g_DBP] has pole order 4. In both cases, the leading coefficient is determined by the valuation ledger of the native role channel and the first non-cancelling Brioschi numerator term. Transition loci such as Davies/spinodal are not role-boundary strata and are not detected by this pole law.
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1477 · Finite base support of the divisor-channel decomposition** (corollary) — The outer divisor exponents of scalar curvature lie in the finite set $$ \boxed{ V_a=-P_a-2e_a\quad(a\le k), \qquad V_\mu=-P_\mu\quad(\mu>k). } \tag{3.4} $$ Normal dependence of the units produces only inward shifts $V_i+\beta$, $\beta\in\mathbb N^k$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1636 · fixed-germ parity** (lemma) — If a scalar invariant $R(x,y)$ is constructed naturally from a metric germ whose components are even in $x$, then $R(-x,y)=R(x,y)$. Its Laurent expansion contains no odd powers of $x$.
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1027 · Front-face coefficient (facet-parallel balanced direction)** (construction) — At a facet-parallel (balanced) direction the whole facet is optimal, so the leading coefficient collects the entire facet — a projective front-face coefficient that neither single face resolves.
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1479 · Gaussian curvature formula for diagonal surface metric** (formula) — For a diagonal surface metric `ds² = E(t,y) dt² + G(t,y) dy²`, Gaussian curvature can be written as `K = -1/(2√(E G)) [ ∂_t( (∂_t G)/√(E G) ) + ∂_y( (∂_y E)/√(E G) ) ]`. This formula is quoted in the GTD/DBP paper for the diagonal GTD case and is useful as a local valuation model.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1480 · Gaussian curvature of a diagonal surface metric** (formula) — For a diagonal surface metric `ds² = E(t,y) dt² + G(t,y) dy²` Gaussian curvature can be written as `K = -1/(2√(E G)) [ ∂_t( (∂_t G)/√(E G) ) + ∂_y( (∂_y E)/√(E G) ) ]`
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1036 · General curvature Newton support generated by Lamé curvature terms** (formula) — More generally, the scalar curvature should have a finite curvature Newton support generated by the Lamé curvature terms: $$ \frac{\partial_i\beta_{ij}}{H_iH_j}, \qquad \frac{\partial_j\beta_{ji}}{H_iH_j}, \qquad \frac{\beta_{ki}\beta_{kj}}{H_iH_j}. $$
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1481 · General single-face curvature valuation** (theorem) — There are smooth germs $F_0,\ldots,F_m$ such that $$ R = x^{-(p_0+2)}F_0(x,y) + \sum_{\alpha=1}^{m}x^{-p_\alpha}F_\alpha(x,y), \tag{5.1} $$ with $$ F_0(0,y)=\frac{C(p)}{h_0(0,y)}. \tag{5.2} $$ The curvature order is the largest noncancelled member of $$ p_0+2-\operatorname{ord}_xF_0, \qquad p_\alpha-\operatorname{ord}_xF_\alpha. \tag{5.3} $$ The bare exponent maximum is valid only after its coefficient is checked.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1482 · Generic diagonal-metric pole-order derivation** (formula) — Suppose a generic role boundary has `E(t,y) ~ e₂(y) t^(2m)`, `G(t,y) ~ g₀(y) + g_ℓ(y) t^ℓ +...` with `g_ℓ ≠ 0`. Then `√(E G) ~ t^m`, `∂_t G ~ t^(ℓ-1)`, `(∂_t G)/√(E G) ~ t^(ℓ-1-m)`, `∂_t(...) ~ t^(ℓ-2-m)`, `1/√(E G) ~ t^(-m)`, so the first term predicts `K ~ t^(ℓ - 2 - 2m)`, `PoleOrder = 2m + 2 - ℓ`.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1483 · Generic first-slope specialization: PoleOrder = 2m+1 and PoleOrder = 3** (formula) — For the generic first-slope case `ℓ = 1`: `PoleOrder = 2m + 1`. For simple zeros `m = 1`: `PoleOrder = 3`. This matches the generic role-boundary seed cases.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1485 · Generic quadratic collapse (order-three law)** (theorem) — Assume $$ g_x=Ax^2+O(x^3), \qquad g_{y_\alpha}=P_{\alpha0}+P_{\alpha1}x+O(x^2), \qquad A,P_{\alpha0}>0. $$ Then $$ \boxed{ R = \frac1A \sum_{\alpha=1}^{m} \frac{P_{\alpha1}}{P_{\alpha0}} x^{-3} +O(x^{-2}). } \tag{5.4} $$ The coefficient is independent of the cubic coefficient of $g_x$ and all quadratic transverse data. Proof: Here $p_0=2$, every $p_\alpha=0$, and $C(p)=0$, so the nominal order-four normal vertex cancels. Writing $u_0=\log x+\frac12\log A+O(x)$ and $u_\alpha=\frac12\log P_{\alpha0}+\frac12\frac{P_{\alpha1}}{P_{\alpha0}}x+O(x^2)$, the only $x^{-1}$ term in $\mathcal Q_0$ is $-(\partial_xu_0)(\partial_xu_\alpha)=-\frac1{2x}\frac{P_{\alpha1}}{P_{\alpha0}}+O(1)$, giving $\mathcal Q_0=-\frac1{2x}\sum_\alpha\frac{P_{\alpha1}}{P_{\alpha0}}+O(1)$. Since $g_x^{-1}=A^{-1}x^{-2}+O(x^{-1})$, the normal channel gives (5.4); tangential channels are $O(1)$ and remaining normal terms are $O(x^{-2})$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1645 · generic quadratic collapse (prop:generic)** (proposition) — Let a diagonal metric satisfy $$ g_{xx}=Ax^2+O(x^3),\qquad g_{\alpha\alpha} =P_{\alpha0}+P_{\alpha1}x+O(x^2), \quad AP_{\alpha0}\neq0. $$ Then $$ R= \frac1A\sum_{\alpha=1}^{m} \frac{P_{\alpha1}}{P_{\alpha0}}x^{-3} +O(x^{-2}). $$ The pole has exact order three only if the displayed coefficient is nonzero.
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1486 · GTD-II/DBP complementarity corollary** (corollary) — Corollary: For Kerr, RN, and vdW, the GTD-II and DBP curvature singular sets are complementary: GTD-II has order-2 poles on transition loci; DBP has order-3 generic role-boundary poles and order-4 reflection-fixed role-boundary poles.
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1488 · GTD/DBP paper-level n=2 seed (source anchor 3)** (worked-result) — the `n=2` DBP metric exists as `g_DBP = -h^{-1}`, with `h = Σ κ_{c,i} dE_i ⊗ dE_i`; role boundaries occur where output charts become unsolvable and `Λ_D ∝ 1/a`, `Λ_S ∝ 1/b`; on Kerr, extremal has pole order 3, Schwarzschild has pole order 4, and Davies is finite for DBP.
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-0346 · Inverse-channel subclass** (construction) — At a parity-fixed face, the characteristic pattern is $$ g_x\sim Bx^2, \qquad g_{y_\alpha}\sim A_\alpha x^{-2}. $$ More generally, inverse-channel assemblies should arise from channel functions $\Lambda_\rho$ through entries of the form $$ g_{ii} \sim \sum_\rho \Lambda_\rho^{-2} \times \text{unit}. $$ This distinguishes the project from arbitrary diagonal metric asymptotics.
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-0347 · Inverse-channel subclass (parity-fixed collapse pattern)** (definition) — Define the inverse-channel subclass by imposing the collapse pattern of interest, for example $g_x\sim Bx^2$, $g_{y_\alpha}\sim A_\alpha x^{-2}$ at a parity-fixed face.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-0348 · Inverse-channel subclass (parity-fixed face)** (definition) — The special collapse pattern $$ g_x \sim B\, x^2,\qquad g_{y_\alpha} \sim A_\alpha\, x^{-2} $$ (with all components even in the collapsing coordinate $x$).
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1491 · Kerr-Newman instance of the corner vertex rule** (example) — For Kerr–Newman ($g_S\sim x^{-6}$, $g_Q\sim x^2y^{-2}$, $g_J\sim x^{-2}y^2$) the spectator $V_0=(6,0)$ is non–polar, $A=-84\ne0$, $B=-12\ne0$, so the polytope is $\{V_1,V_2\}=\{(-4,2), (2,-4)\}$ and $m(a)=\max(4a-2,4-2a)$.
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1492 · Kerr-Newman local-type classification table** (corollary) — Table: $T=0$ (extremal) is generic collapse (Proposition 1), order $3$, coefficient $A_2^{-1}\,\partial_S\log(G_JG_Q)|_{\mathrm{ext}}$; $\Omega=0$ (spin) is parity-fixed (Corollary 1), order $4$, coefficient $-14/B_J$; $\Phi_e=0$ (charge) is parity-fixed (Corollary 1), order $4$, coefficient $-14/B_Q$; $\Omega=\Phi_e=0$ (Schwarzschild) is a double corner, order wedge, mixed stratum.
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1081 · Kerr-Newman m=2 curvature coefficient** (corollary) — For $m=2$ this gives the Kerr–Newman coefficient $-\frac{14}{B}$ — one of the strongest clean results of the corpus.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1493 · Kerr–Newman divisor table** (worked-result) — | Divisor | Local type | Pole order | |———————-|——————|————| | $T=0$ | generic collapse | 3 | | $\Omega=0$ or $J=0$ | parity-fixed | 4 | | $\Phi_e=0$ or $Q=0$ | parity-fixed | 4 | | $J=Q=0$ | corner | Newton polygon | This table is the concrete payoff of Theorems A and B plus the corner rule.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1496 · Key evaluation of the master quadric on the inverse-channel exponent vector** (formula) — **Key evaluation.** $$ C(2,-2,\dots,-2) = -m(m+5). $$
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1497 · Lamé formula for diagonal scalar curvature** (lemma) — For a diagonal metric, $$ R = -2\sum_{i<j}\frac1{H_iH_j} \left[ \partial_i\beta_{ij} +\partial_j\beta_{ji} +\sum_{\ell\neq i,j}\beta_{\ell i}\beta_{\ell j} \right]. \tag{2.1} $$ Proof: The nonzero Christoffel symbols of an orthogonal metric are $\Gamma^i_{ii}=\partial_i\log H_i$, $\Gamma^i_{ij}=\partial_j\log H_i$, $\Gamma^i_{jj}=-H_j\partial_iH_j/H_i^2$ ($i\neq j$), and symbols with three distinct indices vanish. Substitution into $R^i{}_{jij}$ gives the coordinate-plane sectional curvature $K_{ij}=-\frac1{H_iH_j}[\partial_i\beta_{ij}+\partial_j\beta_{ji}+\sum_{\ell\neq i,j}\beta_{\ell i}\beta_{\ell j}]$; since $R=2\sum_{i<j}K_{ij}$, (2.1) follows.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1091 · Lamé formula for scalar curvature of a diagonal metric (engine E1)** (formula) — For a diagonal metric $g=\sum_i H_i^2 (dx^i)^2$ with Lamé coefficients $H_i$ and $$ \beta_{ij} = \frac{\partial_i H_j}{H_i}\quad(i\neq j), $$ the scalar curvature is $$ R = -2\sum_{i<j} \frac{1}{H_i H_j} \Biggl[ \partial_i\beta_{ij} + \partial_j\beta_{ji} + \sum_{k\neq i,j} \beta_{ki}\beta_{kj} \Biggr]. $$ This is the computational engine that turns a metric germ into $R$ without expanding the full Christoffel–Ricci expression by hand.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1498 · Laurent valuation and pole order** (definition) — For a Laurent series `f(t) = t^k u(t), u(0) ≠ 0`, define `v_t(f) = k`. Pole order is `pole(f) = max(0, -v_t(f))`. For vectors/tensors, record valuations componentwise.
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1499 · Laurent valuation v_t** (definition) — For a Laurent series `f(t) = t^k u(t), u(0) ≠ 0`, define `v_t(f) = k`.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1095 · lem:generic (Quadratic coordinate collapse with finite transverse components)** (lemma) — Let a diagonal metric near $x=0$ have the native component collapsing quadratically and the two transverse components finite: $$ds^2=(A_2x^2+A_3x^3+O(x^4))dx^2+(P_0+P_1x+O(x^2))dy^2+(R_0+R_1x+O(x^2))dz^2,$$ with $A_2,P_0,R_0\neq0$. Then $$R=\frac1{A_2}\Big(\frac{P_1}{P_0}+\frac{R_1}{R_0}\Big)x^{-3}+O(x^{-2}),$$ independent of $A_3$ and all higher data; the odd order arises from the linear drift $P_1,R_1$ of the transverse components.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1501 · lem:reflection (Asymptotic parity-fixed face)** (corollary) — Suppose near $x=0$, with all components even in $x$, $$g_{xx}=B(y)x^2+O(x^4),\qquad g_{\alpha\alpha}=A_\alpha(y)x^{-2}+O(1),\qquad B(y)>0,\ A_\alpha(y)>0.$$ Then $R=-\frac{m(m+5)}{B(y)}x^{-4}+O(x^{-2})$; for $m=2$, $R=-14x^{-4}/B(y)+O(x^{-2})$.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1502 · Lemma 1 — Diagonal scalar-curvature formula** (lemma) — Prove the Lamé scalar-curvature formula for diagonal metrics. This is the computational source for all valuation statements.
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1098 · Lemma E2 — Intrinsic gauge, generic faces** (lemma) — **Generic faces.** Intrinsic rate $d^{-3/2}$; more precisely $$ \lim R\cdot d^{3/2} = \Bigl(\sum\frac{P_{\alpha1}}{P_{\alpha0}}\Bigr) A^{-1/4}/2^{3/2}. $$ This is the coordinate-free form that kills the objection “pole order is a chart artifact.”
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1099 · Lemma E2 — Intrinsic gauge, parity-fixed faces** (lemma) — **Parity-fixed faces.** $$ R\cdot d^2 \equiv -\frac{m(m+5)}{4} $$ (pure number; the collapsing amplitude $B$ is completely absorbed).
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1105 · Log-conformal-factor substitution for diagonal metrics** (construction) — For $g_i=e^{2u_i}$, write scalar curvature in terms of $u_i$, $\partial u_i$, and $\partial^2u_i$; then substitute $u_i=\frac12(p_i\log x+\log h_i)$.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1504 · Master quadric — three jobs (corner vertex evaluation and cancellation condition)** (notation) — **Jobs performed by one formula:** 1. Single-face monomial coefficient. 2. Both corner vertex coefficients (evaluate per face). 3. Cancellation condition (vanishing locus of $C$).
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1506 · Metric valuation vector** (definition) — The exponent matrix $(p_i)$ (or $(p_i,q_i)$ in codimension two) appearing in the monomial expansions of the metric coefficients.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1508 · n=2 seed pole-order cases (candidate v0 table)** (prediction) — generic simple role boundary: pole order 3 reflection-fixed simple role boundary: pole order 4 transition locus (Davies/spinodal): GTD order 2, DBP finite
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1509 · n=3 lift candidate-h_3 test criteria** (construction) — a valuation-ledger method independent of the exact `h_3` choice; a test for candidate `h_3` metrics: Does the candidate reproduce the n=2 pole valuation law under charge suppression? Does it distinguish generic role boundaries from reflection-fixed boundaries? Does it stay finite on n=3 Davies while diverging on extremality? obstruction language if no candidate survives.
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1510 · Newton-polygon vertices for codimension-two corner** (formula) — The current note states that the polar support of (R) is controlled by vertices V_1=(-(p_1+2),-q_1), V_2=(-p_2,-(q_2+2)), V_0=(-p_0,-q_0), with explicit cancellation conditions.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1512 · Output-role channels, n=2 seed** (formula) — From the GTD/DBP paper: `Λ_P = B`, `Λ_D = (A b - a B) / a`, `Λ_S = (C a - b B) / b`, `κ_{c,i} = -Λ_i^2 / q_0^2`, `q_0 = 1 + a^2 + b^2`. At `a = 0`, the `D`-output channel may diverge. At `b = 0`, the `S`-output channel may diverge.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1514 · Parity-fixed inverse-channel face** (definition) — At a face $x=0$, a germ is parity-fixed when it is invariant under $x\mapsto-x$ in an adapted parity chart. The inverse-channel pattern in dimension $m+1$ is $$ g_x=Bx^2+O(x^4), \qquad g_{y_\alpha}=A_\alpha x^{-2}+O(1), \qquad \alpha=1,\ldots,m, $$ with all component expansions even in $x$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1515 · Parity-fixed inverse-channel order-four law** (theorem) — Assume every component is even in $x$ and $$ g_x=Bx^2+O(x^4), \qquad g_{y_\alpha}=A_\alpha x^{-2}+O(1), \qquad B,A_\alpha>0. $$ Then $$ \boxed{ R = -\frac{m(m+5)}B x^{-4} +O(x^{-2}). } \tag{5.5} $$ The transverse amplitudes $A_\alpha$ do not enter the leading coefficient. Proof: The exponent vector is $(p_0,p_1,\ldots,p_m)=(2,-2,\ldots,-2)$. Equation (4.3) gives $C(2,-2,\ldots,-2)=-m(m+5)$. The normal vertex is $x^{-4}$; every transverse base vertex is $x^2$, hence nonpolar. Equation (4.2) gives the leading term. Evenness removes the inward shift by one, so the next possible normal term is $x^{-2}$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1157 · PFC m(m+5) decomposition identity** (formula) — `m(m+5)=6m+m(m−1)` = radial focusing + transverse fibre shear; m=2 (3D state space) ⟹ 14.
Source: `cella:archive/pre-canon/LEADS.md`

**U-1158 · PFC Vertex Rule (closed symbolic identity)** (theorem) — **VERTEX RULE PROVEN** (`pfc_test3_vertex_rule.py` ×2, closed symbolic identity): polar support = `V_1=(−(p_1+2),−q_1), V_2=(−p_2,−(q_2+2)), V_0=(−p_0,−q_0)` with explicit coeffs `A/(2h_1), B/(2h_2)`, s-jet `C_0`; cancellation = `A=0/B=0`; face data ≡ raw weights (`p_x=p_1+2` …).
Source: `cella:archive/pre-canon/LEADS.md`

**U-1516 · PFC-4 codim-2 corner valuation (Newton polytope support function)** (theorem) — codim-2 corner valuation — order along a corner path = support function of a Newton polytope with vertices `(−p_x,r_y)`, `(r_x,−p_y)` from the two single-face orders/residue weights; `m(a)=max(p_x a_x−r_y a_y, p_y a_y−r_x a_x)`.
Source: `cella:archive/pre-canon/LEADS.md`

**U-1517 · Pole order** (definition) — Pole order is `pole(f) = max(0, -v_t(f))`. For vectors/tensors, record valuations componentwise.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1518 · Pole-order invariance under boundary-adapted coordinate change** (formula) — Under a boundary-adapted coordinate change $$ x'=c(y)x+O(x^2), \qquad c(y)>0, $$ the functions $x$ and $x'$ generate the same divisor filtration. Therefore the scalar pole order of $R[g]$ is invariant. If $$ R\sim C(y)x^{-r}, $$ then in the new defining function, $$ R\sim C(y)c(y)^r(x')^{-r}. $$ So: $$ \boxed{ \text{pole order is invariant, while the coefficient depends on the defining function.} } $$ The coefficient becomes meaningful only after choosing a canonical defining function, such as a channel coordinate $x=\Lambda$ or a role divisor coordinate $J,Q,U_S$.
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1522 · prop:mm5 (Parity-fixed inverse-channel normal form)** (proposition) — Let $m\ge1$, $B>0$, $A_\alpha>0$. For the pure diagonal normal form on an $(m+1)$-dimensional state space, $$ds^2=Bx^2dx^2+x^{-2}\sum_{\alpha=1}^m A_\alpha dy_\alpha^2,$$ the scalar curvature is exactly $R=-\frac{m(m+5)}{B}x^{-4}$, independent of all transverse amplitudes $A_\alpha$. In particular $m=2$ (a three-dimensional state space) gives $R=-14x^{-4}/B$.
Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

**U-1523 · Proper-distance gauges (intrinsic singularity rates)** (theorem) — Let $d$ be proper normal distance to the face. For the parity-fixed face, $$ d=\frac{\sqrt B}{2}x^2+O(x^4), $$ so $$ \boxed{ \lim_{x\to0}R\,d^2=-\frac{m(m+5)}4. } \tag{6.2} $$ For the generic face, set $\Theta=\sum_\alpha P_{\alpha1}/P_{\alpha0}$. Then $$ d=\frac{\sqrt A}{2}x^2+O(x^3), $$ and $$ \boxed{ \lim_{x\to0}R\,d^{3/2} = \frac{\Theta A^{-1/4}}{2^{3/2}}. } \tag{6.3} $$ These are intrinsic singularity rates.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-0535 · Proposition 1 (Generic quadratic collapse) [prop:generic]** (proposition) — Let the transverse channels stay finite and the germ break parity at first order: $$ g_x=Ax^2+O(x^3),\qquad g_{y_\alpha}=P_{\alpha0}+P_{\alpha1}x+O(x^2),\qquad A,P_{\alpha0}\neq0. $$ Then $$ R=\frac1A\sum_{\alpha=1}^{m}\frac{P_{\alpha1}}{P_{\alpha0}}\,x^{-3}+O(x^{-2}) =\frac1A\sum_{\alpha}\partial_x\log P_\alpha\Big|_{0}\,x^{-3}+O(x^{-2}), $$ independent of $A_3$ and of the quadratic transverse data $P_{\alpha2}$.
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1525 · Proposition 2 (Codimension-2 corner valuation) [prop:corner]** (proposition) — Let two faces $\{x=0\}$ and $\{y=0\}$ meet at a corner, with single–face curvature orders $p_x,p_y$ and corner–residue weights $r_x,r_y$ (the power with which each face's leading coefficient vanishes or blows up on approach to the corner). Then near the corner $R$ has a polar Newton polytope with vertices $$ v_x=(-p_x,\,r_y),\qquad v_y=(r_x,\,-p_y), $$ and along $x=\rho\,\epsilon^{a_x}$, $y=\epsilon^{a_y}$ the order is the support function $$ m(a)=\max_{v}\bigl(-\langle a,v\rangle\bigr)=\max\bigl(p_x a_x-r_y a_y,\ p_y a_y-r_x a_x\bigr). $$
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1526 · Provisional higher-order (m>1) pole-order formulas** (prediction) — For higher-order role derivative zeros (`m > 1`), test the provisional formulas: `generic: PoleOrder ≈ 2m + 1`, `reflection-fixed: PoleOrder ≈ 2m + 2`. These higher-`m` formulas are **not proven** and should be treated as conjectural until exact families are generated.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1527 · Pure parity model — exact closed-form curvature** (theorem) — For $$ d\ell^2=Bx^2(dx)^2+x^{-2}\sum_{\alpha=1}^{m}A_\alpha(dy_\alpha)^2, $$ the formula is exact: $$ \boxed{ R=-\frac{m(m+5)}B x^{-4}. } \tag{5.6} $$ Independent proof: set $r=\sqrt B\,x^2/2$; then $d\ell^2=(dr)^2+w(r)^2h_{\mathrm{flat}}$ with $w\propto r^{-1/2}$. For an $m$-dimensional flat fibre, $R=-2m\,w''/w-m(m-1)(w'/w)^2$. Using $w'/w=-1/(2r)$, $w''/w=3/(4r^2)$, and $4r^2=Bx^4$ gives (5.6).
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1694 · pure parity-fixed inverse-channel normal form (thm:paritynormal)** (theorem) — For $m\geq1$, $B>0$, and $A_\alpha>0$, $$ ds^2=Bx^2dx^2+x^{-2}\sum_{\alpha=1}^{m} A_\alpha dy_\alpha^2 $$ has scalar curvature $$ R=-\frac{m(m+5)}B x^{-4}. $$ The coefficient is independent of all transverse amplitudes.
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1187 · Rational Newton-admissible metric germs** (definition) — So the mature class should allow rational Newton-admissible germs: $$ g_i = x^{p_i}y^{q_i} \frac{F_i(x,y,s)}{G_i(x,y,s)}, $$ where $F_i,G_i$ have finite Newton leading support and positive nonvanishing face polynomials on the relevant blown-up quadrant.
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1529 · Rational-germ valuation additivity** (formula) — For rational germs, $$ \nu_{a,b}\!\left(\frac{F}{G}\right) = \nu_{a,b}(F)-\nu_{a,b}(G), $$ provided the leading face polynomial does not vanish at the slope.
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1530 · RC-1 channel-tuple slot-label hazard** (notation) — RC-1 convention hazard: never quote channel tuples without slot labels. Current case law: internal tuple order can differ from labelled `(κ_c, κ_s, κ_int)`. The stdout originally printed `(-1/49,-3/49,+1/49)` without slot labels, creating a false contradiction.
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1531 · Reflection order-4 via −m(m+5)/B normal form at m=2 (n=3 DBP instance)** (formula) — reflection order-4 via the `−m(m+5)/B` normal form at m=2 (Tests 7,8,10).
Source: `cella:archive/pre-canon/LEADS.md`

**U-0577 · Role singular stratum types** (notation) — a = 0 / b = 0 Δ_n = 0 det S = 0 κ_i = κ_j tangent contact cone apex
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-1538 · Role-singular stratum / ROLE_CHART_UNAVAILABLE tokens** (definition) — At order 2 for a local graph `P = f(D,S)` with jet `(a,b,A,B,C) = (f_D, f_S, f_DD, f_DS, f_SS)`, the active role transpositions use denominators `a` or `b`. Define: `ROLE_CHART_UNAVAILABLE_D: a = 0`, `ROLE_CHART_UNAVAILABLE_S: b = 0`. The existing vocabulary token is `ROLE_CHART_UNAVAILABLE`.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1540 · Role-Singularity Valuation Law — candidate statement v0** (theorem) — Let `γ(t)` be a one-parameter exact-ℚ or exact-symbolic family crossing a role stratum at `t = 0`. Let `y(t)` be the unsolvable output derivative for that role, e.g. `y(t) = a(t) = f_D(γ(t))` or `y(t) = b(t) = f_S(γ(t))`. Assume `v_t(y) = m > 0` where `v_t` is the Laurent valuation at `t = 0`. Let `Λ_i(t)` be the transported coupling channel native to the failing output role, with `Λ_i(t) ~ t^{-m} · unit(t)`, `κ_{c,i}(t) = -Λ_i(t)^2 / q_0(t)^2`, and let `h = Σ_i κ_{c,i} dE_i ⊗ dE_i`, `g_DBP = -h^{-1}`. Then the pole order of the scalar curvature of `g_DBP` is determined by a finite valuation ledger: `PoleOrder(R[g_DBP]) = Function(v_t(y), v_t(Λ_i), v_t(κ_{c,i}), v_t(g_DBP components), v_t(det g_DBP), v_t(Brioschi numerator), symmetry/fixed-locus correction)`. For simple `n=2` role boundaries observed so far: `generic simple role boundary: pole order 3`, `reflection-fixed simple role boundary: pole order 4`, `transition locus (Davies/spinodal): GTD order 2, DBP finite`.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1543 · Scalar-flat monomial locus** (proposition) — For $$ d\ell^2=(dr)^2+r^{2a}\sum_{\alpha=1}^{m}(dy_\alpha)^2, $$ $$ R=-m\bigl((m+1)a^2-2a\bigr)r^{-2}. $$ Thus $a=2/(m+1)$, equivalently transverse metric exponent $4/(m+1)$, is exactly scalar-flat. This is a structural zero of the master quadric, not merely a cancelled displayed approximation.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1544 · Seed evidence table (Kerr/RN/vdW)** (worked-result) — Kerr extremal (`T=M_S=0`, `S=2πJ`): `R[g_DBP] ~ (S-2πJ)^(-3)`, generic simple role boundary. Kerr Schwarzschild (`Ω=M_J=0`, `J=0`): `R[g_DBP] ~ J^(-4)`, reflection-fixed role boundary. RN Extremal: order 3, generic simple role boundary. RN `Q=0`: order 4, reflection-fixed role boundary. vdW `P=0` boundary: order 3, generic simple role boundary. Kerr/RN Davies: GTD order 2, DBP finite, transition (not role-boundary). vdW spinodal: GTD order 2, DBP finite, transition (not role-boundary).
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1552 · Single-face specialization of the master quadric, C(p)** (formula) — For one face, with normal exponent $p_0$ and transverse exponents $p_1,\ldots,p_m$, this is $$ C(p) = -\frac12 \left[ \sum_\alpha p_\alpha^2 + \sum_{\alpha<\beta}p_\alpha p_\beta -(p_0+2)\sum_\alpha p_\alpha \right]. \tag{4.3} $$ The same quadratic form supplies single-face monomial coefficients, normal corner-vertex coefficients, and the first structural cancellation equation $C=0$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1553 · Stage 3 target theorem: pole determined by valuation vector and leading units** (theorem) — For a diagonal monomial-unit metric germ, the leading scalar-curvature pole is determined by the metric valuation vector ((p_i)), the leading units (h_i|_D), and finitely many derivatives of those units. Full expansion of (R) is unnecessary.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1554 · Stage 4 target theorem: boundary-coordinate robustness of pole order** (theorem) — The curvature pole order $\operatorname{ord}_D(R)$ is invariant under boundary-adapted coordinate changes preserving the divisor filtration. In the parity-fixed case, the order-4 law is invariant under parity-preserving boundary changes.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1555 · Stronger conjectural form (m=1 and m>1)** (prediction) — For simple role boundaries (`m = 1`): generic role boundary: `PoleOrder(R[g_DBP]) = 3`; reflection-fixed role boundary: `PoleOrder(R[g_DBP]) = 4`. For higher-order role derivative zeros (`m > 1`), test the provisional formulas: generic: `PoleOrder ≈ 2m + 1`; reflection-fixed: `PoleOrder ≈ 2m + 2`. These higher-`m` formulas are **not proven** and should be treated as conjectural until exact families are generated.
Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

**U-1556 · Stronger conjectural form — simple role boundaries (m=1)** (prediction) — For simple role boundaries (`m = 1`): `generic role boundary: PoleOrder(R[g_DBP]) = 3`, `reflection-fixed role boundary: PoleOrder(R[g_DBP]) = 4`
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1559 · Theorem 1 (Pure parity–fixed normal form) [thm:pure]** (theorem) — Let $m\ge1$, $B>0$, $A_\alpha>0$. For $$ ds^2=Bx^2\,dx^2+x^{-2}\sum_{\alpha=1}^{m}A_\alpha\,dy_\alpha^2, $$ the scalar curvature is exactly $$ R=-\frac{m(m+5)}{B}\,x^{-4}, $$ independent of all transverse amplitudes $A_\alpha$. In particular $m=2$ gives $R=-14\,x^{-4}/B$.
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1561 · Theorem 2 (Corner vertex rule) [thm:vertex]** (theorem) — The polar part of $R$ near the corner is supported on at most three monomials $$V_1=(-(p_1+2),-q_1),\quad V_2=(-p_2,-(q_2+2)),\quad V_0=(-p_0,-q_0),$$ with coefficients $A(p_0,p_1,p_2)/(2h_1)$, $B(q_0,q_1,q_2)/(2h_2)$, and an $s$-jet $C_0$, where $$A=-p_0^2+p_0p_1-p_0p_2+2p_0+p_1p_2-p_2^2+2p_2,$$ $B$ the same in the $q$'s, and $C_0$ depends only on $(h_i,h_i',h_i'')$. The corner order is the support function of the polar, nonzero-coefficient vertices; a vertex disappears exactly when its coefficient vanishes, and the spectator vertex $V_0$ contributes only when it is polar.
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1563 · Theorem 3 — Generic role-boundary pole order** (theorem) — Claim. For a simple generic role boundary (`m=1`) with a nonzero transverse first slope in the non-collapsing metric component, the curvature pole order is 3. Proof method. Formal Laurent computation with the diagonal curvature formula, then confirm by exact Brioschi rational form. General conjecture. `PoleOrder = 2m + 1` if the first nonzero transverse term has `ℓ=1`. More generally: `PoleOrder = 2m + 2 - ℓ` for `G(t)=g₀+g_ℓ t^ℓ+...`, subject to the second curvature term not dominating.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-1252 · Theorem A — Generic quadratic collapse** (theorem) — **Hypothesis.** $$ g_x = A x^2 + O(x^3),\qquad g_{y_\alpha} = P_{\alpha 0} + P_{\alpha 1} x + O(x^2). $$ **Conclusion.** $$ R = \frac{1}{A} \sum_{\alpha=1}^{m} \frac{P_{\alpha 1}}{P_{\alpha 0}} \, x^{-3} + O(x^{-2}). $$ **Message.** Generic collapse detects transverse first drift. Pole order = 3; leading coefficient = transverse first drift scaled by $1/A$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-0650 · Theorem B — Parity-fixed inverse-channel face** (theorem) — **Hypothesis.** $$ g_x = B x^2 + O(x^4),\qquad g_{y_\alpha} = A_\alpha x^{-2} + O(1), $$ all components even in $x$. **Conclusion.** $$ R = -\frac{m(m+5)}{B}\, x^{-4} + O(x^{-2}). $$
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1259 · Three-level separation: pole order, leading coefficient, normal-form coefficient** (definition) — Separate three levels: pole order, leading coefficient, normal-form coefficient. The pole order should be invariant. The coefficient may transform unless normalized by a canonical defining function.
Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

**U-1572 · Useful notions for divisor-monomial germs** (notation) — Useful notions: - collapsing coordinate; - transverse channel; - metric valuation; - parity-fixed germ; - curvature valuation; - boundary defining function; - canonical channel coordinate.
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

**U-1278 · Vanishing locus of the master quadric** (proposition) — **Vanishing locus contains:** - generic faces ($p_a=0$), - flat cones, - scalar-flat isotropic exponents $p_a = 4/(m+1)$ (the metric $dr^2 + \sum r^{4/(m+1)}\, dy^2$ is exactly scalar-flat, not merely leading-order).
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1573 · Weight-form representation of the collapsing germ** (notation) — Write the collapsing germ in weight form, $g_i=h_i(s)\,x^{p_i}y^{q_i}\,u_i$ with $u_i$ a corner unit ($i=0$ spectator, $1,2$ the two coordinates $x,y$).
Source: `cella:research/paper/pfc_normal_forms.tex`

**U-1574 · Weighted initial-form calculus for competing leading monomials** (theorem) — To allow several competing leading monomials in one metric component, let every $g_i$ be polyhomogeneous and fix a positive weight $w$. Set $$ \gamma_i=\operatorname{ord}_w(g_i), \qquad G_i=\operatorname{in}_w(g_i), $$ and assume the front form $G_i$ is nonzero at the positive approach ratio under consideration. Extend $w$ by zero on tangential coordinates and call the coordinate weights $\widetilde w_j$. The $j$-th curvature channel obeys $$ \operatorname{ord}_w(R_j) \ge -\gamma_j-2\widetilde w_j. \tag{7.6} $$ At the smallest candidate weight, the curvature front form is obtained by applying (2.2)–(2.3) to the weighted initial metric and retaining terms of that weight. If the sum is nonzero, it is $\operatorname{in}_w(R)$. If it vanishes, the next filtered layer must be evaluated. Proof: In the $w$-filtration, multiplication adds orders, inversion negates order when the initial form is nonzero, and $\partial_j$ lowers order by at most $\widetilde w_j$. Every term of $\mathcal Q_j$ contains either one second derivative or two first derivatives in direction $j$, so $\operatorname{ord}_w(\mathcal Q_j)\ge-2\widetilde w_j$. Multiplication by $g_j^{-1}$ gives (7.6); passing the rational differential expression to the associated graded object gives the front-form rule, unless the leading sum cancels.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**U-1575 · Weighted Newton valuation ν_{a,b}(F)** (notation) — For a weighted approach $$ x=\rho\varepsilon^a, \qquad y=\varepsilon^b, $$ define $$ \nu_{a,b}(F) = \min_{(\mu,\nu)\in \operatorname{supp}(F)} (a\mu+b\nu). $$
Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

## Open problems & live directions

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
