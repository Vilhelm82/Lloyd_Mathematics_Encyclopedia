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

### Theorems, propositions, corollaries, lemmas, consequences

**RI-0002 · Theorem 1 (Pure parity-fixed normal form)** — for the exact metric $ds^2=Bx^2dx^2+x^{-2}\sum_\alpha A_\alpha\,dy_\alpha^2$ ($m\ge1$, $B,A_\alpha>0$), $R=-m(m+5)x^{-4}/B$ exactly, independent of all transverse amplitudes; $m=2$ gives $-14/B$.
Tag: "Proved (formal proof given). Certificate section: 'machine-checked in verification/pfc_test1_local_normal_forms.py' (first-principles Ricci for m=1,...,4 and the symbolic-in-m warped reduction); 'All are run twice with identical output.'"
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0003 · Corollary 1 (Asymptotic parity-fixed face)** — under the same even-in-$x$ pattern but with $O(x^4)$/$O(1)$ remainders and $y$-dependent amplitudes, $R=-m(m+5)x^{-4}/B(y)+O(x^{-2})$, with the odd $x^{-3}$ term absent by parity.
Tag: "Certificate section: \"machine-checked in verification/pfc_test1_local_normal_forms.py\""
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0004 · Proposition 1 (Generic quadratic collapse)** — when the collapsing component breaks parity at first order ($g_x=Ax^2+O(x^3)$) while transverse channels stay finite with linear drift, $R=\frac1A\sum_\alpha(P_{\alpha1}/P_{\alpha0})x^{-3}+O(x^{-2})$, independent of the cubic and quadratic subleading data.
Tag: "Certificate section: \"machine-checked in verification/pfc_test1_local_normal_forms.py\""
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0005 · Proposition 2 (Codimension-2 corner valuation)** — at a corner where two faces meet, the polar part of $R$ has a two-vertex Newton polytope $v_x=(-p_x,r_y)$, $v_y=(r_x,-p_y)$, and the blow-up order along any approach direction is the support function $m(a)=\max(p_xa_x-r_ya_y,\,p_ya_y-r_xa_x)$.
Tag: "Certificate section: \"machine-checked in verification/pfc_test2_corner_valuation.py\""
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0006 · Consequence (i): sub-additive corner order** — because the order is a piecewise-linear (Newton-polygon) function of the approach direction, the corner order can drop strictly below both single-face orders — two order-4 faces can meet at an order-2 corner.
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0010 · Theorem 2 (Corner vertex rule)** — the polar part of $R$ near a codimension-2 corner is supported on at most three explicit monomials $V_1,V_2,V_0$ with closed-form coefficients $A,B$ (quadratic in the exponents) and an $s$-jet $C_0$; a vertex disappears exactly when its coefficient vanishes.
Tag: "The theorem is proved by an exact scalar-curvature computation with symbolic weights (certificate pfc_test3); unit factors leave the vertices, hence the order, unchanged. Certificate section: \"machine-checked ... in verification/pfc_test3_vertex_rule.py\" (closed symbolic identity)."
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0012 · Kerr-Newman local-type classification table** — tabulates the Kerr-Newman divisors ($T=0$, $\Omega=0$, $\Phi_e=0$, and their intersection) against local curvature type, order, and leading coefficient, exhibiting the general local classification's instances rather than surface-specific results; a subset of this table (the three single-face rows) also appears as RI-0039 in `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md` (Section 9.1).
Tag: "The extremal order-3 and its sign, the two reflection coefficients -14/B, and the corner's order-2 balanced approach with its mixed excess are all established in the Kerr-Newman study; here they are exhibited as instances of the local classification, not as surface-specific miracles. Certificate section: \"The Kerr-Newman instances are in lead7_test6,7,8,9,10.\""
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0018 · Lemma 2.1 (Lamé formula)** — the classical orthogonal-coordinate identity for the scalar curvature of a diagonal metric via rotation coefficients $\beta_{ij}$, proved by direct Christoffel/Ricci substitution — the same identity as E-0083.
Tag: "Lemma 2.1 — Lamé formula"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0019 · Lemma 2.2 (Directional curvature channels identity)** — rewrites the Lamé formula as $R=-2\sum_j e^{-2u_j}\mathcal Q_j(u)$, a sum of $n$ directional channels each divided only by its own metric component — described as the calculus engine behind the whole framework.
Tag: "Lemma 2.2 — Directional curvature channels"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0020 · Corollary 3.2 (Finite base support)** — the outer divisor exponents of $R$'s decomposition lie in the finite set $V_a=-P_a-2e_a$ ($a\le k$), $V_\mu=-P_\mu$ ($\mu>k$); unit dependence only shifts these inward.
Tag: "Corollary 3.2 — Finite base support"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0021 · Corollary 3.3 (Finite-jet principle)** — if the first nonzero curvature coefficient occurs at inward order $N$, the valuation and leading coefficient are fixed by $P$ and a finite $(N+2)$-jet of the units; a flat coefficient (every Taylor term zero) creates no finite-order pole, and no uniform jet bound exists after arbitrary cancellation.
Tag: "Corollary 3.3 — Finite-jet principle"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0023 · Theorem 5.1 (General single-face curvature valuation)** — near one face, $R$ decomposes exactly as $x^{-(p_0+2)}F_0+\sum_\alpha x^{-p_\alpha}F_\alpha$ with $F_0(0,y)=C(p)/h_0(0,y)$; the curvature order is the largest noncancelled exponent among these, valid only once coefficients are checked.
Tag: "Theorem 5.1 — General single-face valuation"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0024 · Theorem 5.2 (Generic quadratic collapse, order-three law)** — the same order-3 law as RI-0004, re-derived directly from the directional-channel identity; also appears in `cella:research/paper/pfc_normal_forms.tex` (Proposition 1).
Tag: "Theorem 5.2 — Generic quadratic collapse"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0025 · Corollary 5.3 (Generic order-three cancellation)** — if $\sum_\alpha P_{\alpha1}/P_{\alpha0}=0$ the order-three coefficient vanishes, and the $x^{-2}$ layer must be inspected before an order-three pole can be reported.
Tag: "Corollary 5.3 — Generic cancellation"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0026 · Theorem 5.4 (Parity-fixed inverse-channel order-four law)** — the same order-4 law as RI-0003/E-0086 stated with constant amplitudes; also appears (with $y$-dependent amplitudes) in `cella:research/paper/pfc_normal_forms.tex` (Corollary 1).
Tag: "Theorem 5.4 — Parity-fixed inverse-channel face"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0027 · Theorem 5.5 (Pure parity model, exact closed-form)** — the same exact identity as RI-0002/E-0086, restated with an independent proof via the substitution $r=\sqrt B\,x^2/2$ reducing to a warped-product curvature formula; also appears in `cella:research/paper/pfc_normal_forms.tex` (Theorem 1).
Tag: "Theorem 5.5 — Pure parity model"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0028 · Proposition 5.6 (Scalar-flat monomial locus)** — for $d\ell^2=(dr)^2+r^{2a}\sum_\alpha(dy_\alpha)^2$, $R=-m((m+1)a^2-2a)r^{-2}$, so $a=2/(m+1)$ is exactly scalar-flat — a structural zero of the master quadric, not an approximation artifact.
Tag: "Proposition 5.6 — Scalar-flat monomial locus"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0029 · Theorem 6.2 (Normal-crossing robustness)** — under a boundary-adapted diffeomorphism preserving the normal-crossing components up to permutation, the multivaluation and Newton support transform only by that permutation; the diagonal representation need not survive, but the curvature valuation does because $R[g]$ is a scalar.
Tag: "Theorem 6.2 — Normal-crossing robustness"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0030 · Theorem 6.4 (Proper-distance gauges)** — in proper normal distance $d$, $\lim R\,d^2=-m(m+5)/4$ on the parity-fixed face and $\lim R\,d^{3/2}=\Theta A^{-1/4}/2^{3/2}$ on the generic face — coordinate-free intrinsic singularity rates; overlaps with part of E-0080.
Tag: "Theorem 6.4 — Proper-distance gauges"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0032 · Corollary 7.3 (When deleting a Newton vertex is complete)** — deleting a vertex whose outer coefficient vanishes is valid only when that coefficient germ is identically zero or the metric is pure monomial in the normal variables; otherwise the next inward Taylor layer must be examined.
Tag: "Corollary 7.3 — When deleting a vertex is complete"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0033 · Theorem 7.5 (Complete cancellation hierarchy)** — the leading curvature order changes by exactly four exhaustive mechanisms: structural channel cancellation, exponent-collision cancellation, front-face cancellation, and higher-jet cancellation.
Tag: "Theorem 7.5 — Complete cancellation hierarchy"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0034 · Corollary 7.6 (Codimension-k base curvature polytope)** — the base curvature polytope of a codimension-$k$ diagonal monomial-unit germ has at most $n$ directional vertices $V_a=-P_a-2e_a$, $V_\mu=-P_\mu$; no new global curvature calculation is required as $k$ grows.
Tag: "Corollary 7.6 — Codimension k"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0035 · Theorem 7.7 (Weighted initial-form calculus)** — for polyhomogeneous components with competing leading monomials under a weight $w$, the curvature channel obeys $\operatorname{ord}_w(R_j)\ge-\gamma_j-2\widetilde w_j$, with the front form of $R$ obtained by applying the channel identity to the weighted initial metric, iterating to the next filtered layer if that sum cancels.
Tag: "Theorem 7.7 — Weighted initial-form calculus"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0036 · Consequence 7.8 (Exponents versus front metrics)** — the exponent matrix alone determines the normal front coefficients only when each leading form $G_i$ is a single monomial; a multi-monomial front form makes the coefficient depend on the full front metric, not the exponents alone.
Tag: "Consequence 7.8 — Exponents versus front metrics"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

### Definitions and notation

**RI-0001 · Convention (parity-fixed germ)** — defines a germ as parity-fixed when every component is even in $x$, which forces $R$ even in $x$ and kills all odd-order poles identically.
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0009 · Weight-form representation of the collapsing germ** — notation writing a corner germ component as $g_i=h_i(s)x^{p_i}y^{q_i}u_i$, with $u_i$ a corner unit and $i=0$ the spectator direction.
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0014 · Diagonal divisor-monomial metric germ (Def 1.1)** — defines a diagonal metric germ $g=\sum_ih_i(z,y)z^{P_i}(dt^i)^2$ near a normal-crossing divisor, with the exponent matrix $P=(p_{ia})$ named the metric valuation matrix.
Tag: "Definition 1.1 — Diagonal divisor-monomial metric germ"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0015 · Curvature order / blow-up order (Def 1.2)** — defines the signed blow-up order $\kappa_{D_a}(f)=-\operatorname{ord}_{D_a}(f)$ of a scalar germ along a divisor component, and its weighted generalization $\kappa_w=-\operatorname{ord}_w$.
Tag: "Definition 1.2 — Curvature order"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0016 · Parity-fixed inverse-channel face (Def 1.3)** — defines the parity-fixed face pattern $g_x=Bx^2+O(x^4)$, $g_{y_\alpha}=A_\alpha x^{-2}+O(1)$ with all expansions even in $x$ — the codified hypothesis behind E-0086.
Tag: "Definition 1.3 — Parity-fixed inverse-channel face"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0017 · Diagonal-curvature scaffolding $H_i,u_i,\beta_{ij}$** — sets up $H_i=\sqrt{g_i}$, $u_i=\log H_i$, and the rotation coefficients $\beta_{ij}=\partial_iH_j/H_i$ used throughout the calculus.
Tag: "Section 2 opening notation (untitled)"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0031 · Curvature support and its Newton polyhedron (Def 7.1)** — defines the combined-exponent coefficients $c_\alpha(y)$, the support set $\mathcal S_R(y_0)$, and the Newton polyhedron $\mathcal N_R=\operatorname{conv}(\mathcal S_R+\mathbb R_{\ge0}^k)$ of the curvature expansion.
Tag: "Definition 7.1 — Curvature support"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

### Formulas, constructions, examples, worked results

**RI-0007 · Front-face coefficient (facet-parallel balanced direction)** — at a facet-parallel (balanced) approach direction the entire facet is optimal, so the leading coefficient is a projective "front-face coefficient" that neither single face alone resolves.
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0008 · Equivalence of face data and metric weights** — states that face data and raw metric weights are equivalent inputs related by an explicit shift, verified for synthetic $(4,4)$ and $(4,3)$ corners by direct curvature computation.
Tag: "\"verified for synthetic (4,4) and (4,3) corners by direct curvature (certificate pfc_test2)\""
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0011 · Kerr-Newman instance of the corner vertex rule** — applies the corner vertex rule to Kerr-Newman ($g_S\sim x^{-6}$, $g_Q\sim x^2y^{-2}$, $g_J\sim x^{-2}y^2$): the spectator vertex is non-polar, $A=-84$, $B=-12$, giving order function $m(a)=\max(4a-2,4-2a)$; also appears in `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md` (Section 9.2), which additionally notes the mixed coefficient's dependence on the projective ratio $\rho$.
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0013 · Decomposition of the universal coefficient 14** — notes $14=6\cdot2+2\cdot1$: radial focusing plus transverse fibre shear for a two-dimensional fibre.
Tag: (none recorded)
Source: `cella:research/paper/pfc_normal_forms.tex`

**RI-0022 · Single-face specialization of the master quadric $C(p)$ (eq. 4.3)** — gives $C(p)$ restricted to one face's normal/transverse exponents; the same quadratic form yields single-face coefficients, corner-vertex coefficients, and the first cancellation equation $C=0$.
Tag: "Section 4, unlabeled specialization of (4.1)/(4.2) — eq. (4.3)"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0037 · Two-face corner example, $R=-6x^{-4}-6y^{-4}$** — worked example on $d\ell^2=x^{-2}y^{-2}(ds)^2+x^2(dx)^2+y^2(dy)^2$, cross-checked by an independent warped-product computation; the balanced-direction front coefficient $-6(\rho^{-4}+1)$ never cancels for $\rho>0$.
Tag: "Example 8.1 — A two-face corner"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0038 · Exact structural cancellation example ($R\equiv0$)** — for $d\ell^2=(dr)^2+r^{4/(m+1)}\sum_\alpha(dy_\alpha)^2$, Proposition 5.6 gives $R\equiv0$ identically — the control case showing a zero vertex coefficient must not be reported as a pole.
Tag: "Example 8.2 — Exact structural cancellation"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0039 · Kerr-Newman single-face curvature classification table** — tabulates the three single-face Kerr-Newman divisors ($T=0$, $\Omega=0$/$J=0$, $\Phi_e=0$/$Q=0$) against local type and curvature result; a superset of this table including the Schwarzschild double-corner row also appears as RI-0012 in `cella:research/paper/pfc_normal_forms.tex` (Section 5).
Tag: "Section 9.1 — Single faces"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**RI-0040 · Kerr-Newman double-reflection corner** — the same computation as RI-0011 (vertices $(-4,2)$, $(2,-4)$; $A=-84$, $B=-12$; balanced minimum order 2 at $a=1$), with the added observation that the ratio-dependent mixed coefficient requires the full weighted initial metric (RI-0035), not the exponent matrix alone; also appears in `cella:research/paper/pfc_normal_forms.tex` (Section 4, following Theorem 2).
Tag: "Section 9.2 — Double-reflection corner"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

## The shelf — reusable formulas, definitions & notation

**SH-0001 · Convention (parity-fixed germ)** (definition) — A germ is parity-fixed if every component is even in $x$ (invariant under $x\mapsto-x$); then $R$ is even in $x$ and all odd-order poles vanish identically.
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0002 · Theorem 1 (Pure parity-fixed normal form)** (theorem) — Let $m\ge1$, $B>0$, $A_\alpha>0$. For $$ds^2=Bx^2\,dx^2+x^{-2}\sum_{\alpha=1}^{m}A_\alpha\,dy_\alpha^2,$$ the scalar curvature is exactly $$R=-\frac{m(m+5)}{B}\,x^{-4},$$ independent of all transverse amplitudes $A_\alpha$. In particular $m=2$ gives $R=-14\,x^{-4}/B$.
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0003 · Corollary 1 (Asymptotic parity-fixed face)** (corollary) — If near $x=0$, with all components even in $x$, $$g_x=B(y)x^2+O(x^4),\qquad g_{y_\alpha}=A_\alpha(y)x^{-2}+O(1),\qquad B,A_\alpha>0,$$ then $R=-m(m+5)\,x^{-4}/B(y)+O(x^{-2})$. The odd pole $x^{-3}$ is absent by parity, and the leading coefficient is independent of the amplitudes $A_\alpha(y)$ and of all even subleading data.
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0004 · Proposition 1 (Generic quadratic collapse)** (proposition) — Let the transverse channels stay finite and the germ break parity at first order: $$g_x=Ax^2+O(x^3),\qquad g_{y_\alpha}=P_{\alpha0}+P_{\alpha1}x+O(x^2),\qquad A,P_{\alpha0}\neq0.$$ Then $$R=\frac1A\sum_{\alpha=1}^{m}\frac{P_{\alpha1}}{P_{\alpha0}}\,x^{-3}+O(x^{-2})=\frac1A\sum_{\alpha}\partial_x\log P_\alpha\Big|_{0}\,x^{-3}+O(x^{-2}),$$ independent of $A_3$ and of the quadratic transverse data $P_{\alpha2}$.
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0005 · Proposition 2 (Codimension-2 corner valuation)** (proposition) — Let two faces $\{x=0\}$ and $\{y=0\}$ meet at a corner, with single-face curvature orders $p_x,p_y$ and corner-residue weights $r_x,r_y$ (the power with which each face's leading coefficient vanishes or blows up on approach to the corner). Then near the corner $R$ has a polar Newton polytope with vertices $$v_x=(-p_x,\,r_y),\qquad v_y=(r_x,\,-p_y),$$ and along $x=\rho\,\epsilon^{a_x}$, $y=\epsilon^{a_y}$ the order is the support function $$m(a)=\max_{v}\bigl(-\langle a,v\rangle\bigr)=\max\bigl(p_x a_x-r_y a_y,\ p_y a_y-r_x a_x\bigr).$$
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0006 · Consequence (i): sub-additive corner order** (corollary) — The order is piecewise linear — a Newton polygon — each edge carrying one face and the vertex the balanced direction, so $\min_a m(a)$ can drop below both single-face orders: two order-$4$ faces can meet at an order-$2$ corner.
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0007 · Front-face coefficient (facet-parallel balanced direction)** (construction) — At a facet-parallel (balanced) direction the whole facet is optimal, so the leading coefficient collects the entire facet — a projective front-face coefficient that neither single face resolves.
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0008 · Equivalence of face data and metric weights (synthetic corner verification)** (example) — The face data and the raw metric weights are equivalent inputs, related by an explicit shift; a single-monomial germ with the correct weights already realises the polytope. The rule is verified for synthetic $(4,4)$ and $(4,3)$ corners by direct curvature (certificate pfc_test2).
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0009 · Weight-form representation of the collapsing germ** (notation) — Write the collapsing germ in weight form, $g_i=h_i(s)\,x^{p_i}y^{q_i}\,u_i$ with $u_i$ a corner unit ($i=0$ spectator, $1,2$ the two coordinates $x,y$).
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0010 · Theorem 2 (Corner vertex rule)** (theorem) — The polar part of $R$ near the corner is supported on at most the three monomials $$V_1=(-(p_1+2),-q_1),\quad V_2=(-p_2,-(q_2+2)),\quad V_0=(-p_0,-q_0),$$ with coefficients $A(p_0,p_1,p_2)/(2h_1)$, $B(q_0,q_1,q_2)/(2h_2)$, and an $s$-jet $C_0$, where $$A=-p_0^2+p_0p_1-p_0p_2+2p_0+p_1p_2-p_2^2+2p_2,$$ $B$ the same in the $q$'s, and $C_0$ depends only on $(h_i,h_i',h_i'')$. The corner order is the support function of the polar, nonzero-coefficient vertices. Thus $p_x=p_1+2$, $p_y=q_2+2$, $r_x=-p_2$, $r_y=-q_1$, giving $V_1=(-p_x,r_y)$, $V_2=(r_x,-p_y)$ of Proposition 2. A vertex disappears exactly when its coefficient vanishes ($A=0$, $B=0$, or a degenerate $s$-jet) — the precise cancellation condition — and the spectator vertex $V_0$ contributes only when it is polar ($p_0>0$ or $q_0>0$).
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0011 · Kerr-Newman instance of the corner vertex rule** (example) — For Kerr-Newman ($g_S\sim x^{-6}$, $g_Q\sim x^2y^{-2}$, $g_J\sim x^{-2}y^2$) the spectator $V_0=(6,0)$ is non-polar, $A=-84\ne0$, $B=-12\ne0$, so the polytope is $\{V_1,V_2\}=\{(-4,2), (2,-4)\}$ and $m(a)=\max(4a-2,4-2a)$.
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0012 · Kerr-Newman local-type classification table** (corollary) —

| divisor | local type | order | leading coefficient |
|---|---|---|---|
| $T=0$ (extremal) | generic collapse (Proposition 1) | $3$ | $A_2^{-1}\,\partial_S\log(G_JG_Q)\vert_{\mathrm{ext}}$ |
| $\Omega=0$ (spin) | parity-fixed (Corollary 1) | $4$ | $-14/B_J$ |
| $\Phi_e=0$ (charge) | parity-fixed (Corollary 1) | $4$ | $-14/B_Q$ |
| $\Omega=\Phi_e=0$ (Schwarzschild) | double corner | wedge | mixed stratum |

Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0013 · Decomposition of the universal coefficient 14** (formula) — The number $14$ is $6\cdot2+2\cdot1$: radial focusing plus transverse fibre shear for a two-dimensional fibre.
Source: `cella:research/paper/pfc_normal_forms.tex`

**SH-0014 · Diagonal divisor-monomial metric germ** (definition) — Use local coordinates $(t^1,\ldots,t^n)=(z_1,\ldots,z_k,y_{k+1},\ldots,y_n)$ on the positive orthant $z_a>0$, with $D=\bigcup_{a=1}^{k}D_a$, $D_a=\{z_a=0\}$. A diagonal divisor-monomial metric germ is $$g=\sum_{i=1}^{n}g_i(dt^i)^2,\qquad g_i=h_i(z,y)z^{P_i},\qquad z^{P_i}:=\prod_{a=1}^{k}z_a^{p_{ia}},$$ where $P_i=(p_{i1},\ldots,p_{ik})\in\mathbb R^k$ and every $h_i$ extends smoothly and positively to the corner. The matrix $P=(p_{ia})\in M_{n\times k}(\mathbb R)$ is the metric valuation matrix.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0015 · Curvature order (blow-up order, weighted order)** (definition) — For a scalar germ $f$ along $D_a$, write $\operatorname{ord}_{D_a}(f)=\lambda$ when $f=z_a^\lambda u$ with $u\vert_{D_a}\neq0$. Define the signed blow-up order $\kappa_{D_a}(f):=-\operatorname{ord}_{D_a}(f)$. Thus $\kappa>0$ is a pole, $\kappa=0$ is finite nonzero order, and $\kappa<0$ is vanishing. For a positive weight $w=(w_1,\ldots,w_k)$, $\operatorname{ord}_w(z^\alpha)=\langle w,\alpha\rangle$, $\kappa_w=-\operatorname{ord}_w$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0016 · Parity-fixed inverse-channel face** (definition) — At a face $x=0$, a germ is parity-fixed when it is invariant under $x\mapsto-x$ in an adapted parity chart. The inverse-channel pattern in dimension $m+1$ is $$g_x=Bx^2+O(x^4),\qquad g_{y_\alpha}=A_\alpha x^{-2}+O(1),\qquad \alpha=1,\ldots,m,$$ with all component expansions even in $x$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0017 · Diagonal-curvature scaffolding: $H_i$, $u_i$, $\beta_{ij}$** (notation) — Set $$H_i=\sqrt{g_i},\qquad u_i=\log H_i=\frac12\log g_i.$$ For $i\neq j$, define $$\beta_{ij}=\frac{\partial_iH_j}{H_i}.$$
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0018 · Lamé formula for diagonal scalar curvature** (lemma) — For a diagonal metric, $$R=-2\sum_{i<j}\frac1{H_iH_j}\left[\partial_i\beta_{ij}+\partial_j\beta_{ji}+\sum_{\ell\neq i,j}\beta_{\ell i}\beta_{\ell j}\right].\tag{2.1}$$ Proof: The nonzero Christoffel symbols of an orthogonal metric are $\Gamma^i_{ii}=\partial_i\log H_i$, $\Gamma^i_{ij}=\partial_j\log H_i$, $\Gamma^i_{jj}=-H_j\partial_iH_j/H_i^2$ ($i\neq j$), and symbols with three distinct indices vanish. Substitution into $R^i{}_{jij}$ gives the coordinate-plane sectional curvature $K_{ij}=-\frac1{H_iH_j}[\partial_i\beta_{ij}+\partial_j\beta_{ji}+\sum_{\ell\neq i,j}\beta_{\ell i}\beta_{\ell j}]$; since $R=2\sum_{i<j}K_{ij}$, (2.1) follows.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0019 · Directional curvature channels identity (the calculus engine)** (lemma) — Define $$\mathcal Q_j(u):=\sum_{i\neq j}\left[\partial_j^2u_i+(\partial_ju_i)^2-(\partial_ju_j)(\partial_ju_i)\right]+\sum_{\substack{r<s\\r,s\neq j}}(\partial_ju_r)(\partial_ju_s).\tag{2.2}$$ Then $$R[g]=-2\sum_{j=1}^{n}e^{-2u_j}\mathcal Q_j(u)=-2\sum_{j=1}^{n}\frac{\mathcal Q_j(u)}{g_j}.\tag{2.3}$$ Proof: Because $\beta_{ij}=e^{u_j-u_i}\partial_i u_j$, one gets $\frac1{H_iH_j}\partial_i\beta_{ij}=e^{-2u_i}[\partial_i^2u_j+(\partial_i u_j)^2-(\partial_i u_i)(\partial_i u_j)]$ and $\frac{\beta_{\ell i}\beta_{\ell j}}{H_iH_j}=e^{-2u_\ell}(\partial_\ell u_i)(\partial_\ell u_j)$; grouping (2.1) by differentiation direction gives (2.3). Equation (2.3) is the engine of the calculus: scalar curvature is a sum of $n$ directional channels, and the $j$-th channel is divided only by $g_j$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0020 · Finite base support of the divisor-channel decomposition** (corollary) — The outer divisor exponents of scalar curvature lie in the finite set $$V_a=-P_a-2e_a\quad(a\le k),\qquad V_\mu=-P_\mu\quad(\mu>k).\tag{3.4}$$ Normal dependence of the units produces only inward shifts $V_i+\beta$, $\beta\in\mathbb N^k$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0021 · Single-face specialization of the master quadric, C(p)** (formula) — For one face, with normal exponent $p_0$ and transverse exponents $p_1,\ldots,p_m$, this is $$C(p)=-\frac12\left[\sum_\alpha p_\alpha^2+\sum_{\alpha<\beta}p_\alpha p_\beta-(p_0+2)\sum_\alpha p_\alpha\right].\tag{4.3}$$ The same quadratic form supplies single-face monomial coefficients, normal corner-vertex coefficients, and the first structural cancellation equation $C=0$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0022 · General single-face curvature valuation** (theorem) — There are smooth germs $F_0,\ldots,F_m$ such that $$R=x^{-(p_0+2)}F_0(x,y)+\sum_{\alpha=1}^{m}x^{-p_\alpha}F_\alpha(x,y),\tag{5.1}$$ with $$F_0(0,y)=\frac{C(p)}{h_0(0,y)}.\tag{5.2}$$ The curvature order is the largest noncancelled member of $$p_0+2-\operatorname{ord}_xF_0,\qquad p_\alpha-\operatorname{ord}_xF_\alpha.\tag{5.3}$$ The bare exponent maximum is valid only after its coefficient is checked.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0023 · Generic quadratic collapse (order-three law)** (theorem) — Assume $$g_x=Ax^2+O(x^3),\qquad g_{y_\alpha}=P_{\alpha0}+P_{\alpha1}x+O(x^2),\qquad A,P_{\alpha0}>0.$$ Then $$R=\frac1A\sum_{\alpha=1}^{m}\frac{P_{\alpha1}}{P_{\alpha0}}x^{-3}+O(x^{-2}).\tag{5.4}$$ The coefficient is independent of the cubic coefficient of $g_x$ and all quadratic transverse data. Proof: Here $p_0=2$, every $p_\alpha=0$, and $C(p)=0$, so the nominal order-four normal vertex cancels. Writing $u_0=\log x+\frac12\log A+O(x)$ and $u_\alpha=\frac12\log P_{\alpha0}+\frac12\frac{P_{\alpha1}}{P_{\alpha0}}x+O(x^2)$, the only $x^{-1}$ term in $\mathcal Q_0$ is $-(\partial_xu_0)(\partial_xu_\alpha)=-\frac1{2x}\frac{P_{\alpha1}}{P_{\alpha0}}+O(1)$, giving $\mathcal Q_0=-\frac1{2x}\sum_\alpha\frac{P_{\alpha1}}{P_{\alpha0}}+O(1)$. Since $g_x^{-1}=A^{-1}x^{-2}+O(x^{-1})$, the normal channel gives (5.4); tangential channels are $O(1)$ and remaining normal terms are $O(x^{-2})$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0024 · Parity-fixed inverse-channel order-four law** (theorem) — Assume every component is even in $x$ and $$g_x=Bx^2+O(x^4),\qquad g_{y_\alpha}=A_\alpha x^{-2}+O(1),\qquad B,A_\alpha>0.$$ Then $$R=-\frac{m(m+5)}B x^{-4}+O(x^{-2}).\tag{5.5}$$ The transverse amplitudes $A_\alpha$ do not enter the leading coefficient. Proof: The exponent vector is $(p_0,p_1,\ldots,p_m)=(2,-2,\ldots,-2)$. Equation (4.3) gives $C(2,-2,\ldots,-2)=-m(m+5)$. The normal vertex is $x^{-4}$; every transverse base vertex is $x^2$, hence nonpolar. Equation (4.2) gives the leading term. Evenness removes the inward shift by one, so the next possible normal term is $x^{-2}$.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0025 · Pure parity model — exact closed-form curvature** (theorem) — For $$d\ell^2=Bx^2(dx)^2+x^{-2}\sum_{\alpha=1}^{m}A_\alpha(dy_\alpha)^2,$$ the formula is exact: $$R=-\frac{m(m+5)}B x^{-4}.\tag{5.6}$$ Independent proof: set $r=\sqrt B\,x^2/2$; then $d\ell^2=(dr)^2+w(r)^2h_{\mathrm{flat}}$ with $w\propto r^{-1/2}$. For an $m$-dimensional flat fibre, $R=-2m\,w''/w-m(m-1)(w'/w)^2$. Using $w'/w=-1/(2r)$, $w''/w=3/(4r^2)$, and $4r^2=Bx^4$ gives (5.6).
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0026 · Scalar-flat monomial locus** (proposition) — For $$d\ell^2=(dr)^2+r^{2a}\sum_{\alpha=1}^{m}(dy_\alpha)^2,$$ $$R=-m\bigl((m+1)a^2-2a\bigr)r^{-2}.$$ Thus $a=2/(m+1)$, equivalently transverse metric exponent $4/(m+1)$, is exactly scalar-flat. This is a structural zero of the master quadric, not merely a cancelled displayed approximation.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0027 · Proper-distance gauges (intrinsic singularity rates)** (theorem) — Let $d$ be proper normal distance to the face. For the parity-fixed face, $$d=\frac{\sqrt B}{2}x^2+O(x^4),$$ so $$\lim_{x\to0}R\,d^2=-\frac{m(m+5)}4.\tag{6.2}$$ For the generic face, set $\Theta=\sum_\alpha P_{\alpha1}/P_{\alpha0}$. Then $$d=\frac{\sqrt A}{2}x^2+O(x^3),$$ and $$\lim_{x\to0}R\,d^{3/2}=\frac{\Theta A^{-1/4}}{2^{3/2}}.\tag{6.3}$$ These are intrinsic singularity rates.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0028 · Curvature support and its Newton polyhedron** (definition) — Expand the smooth coefficients in (3.2): $$F_i(z,y)=\sum_{\beta\in\mathbb N^k}f_{i,\beta}(y)z^\beta.$$ First combine equal exponent vectors: $$c_\alpha(y)=\sum_{i,\beta:\,V_i+\beta=\alpha}f_{i,\beta}(y).$$ At $y=y_0$, define $$\mathcal S_R(y_0)=\{\alpha:c_\alpha(y_0)\neq0\}$$ and $$\mathcal N_R=\operatorname{conv}\bigl(\mathcal S_R+\mathbb R_{\ge0}^k\bigr).$$
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0029 · Codimension-k base curvature polytope** (corollary) — The base curvature polytope of a codimension-$k$ diagonal monomial-unit germ has at most $n$ directional vertices $$V_a=-P_a-2e_a,\qquad V_\mu=-P_\mu.$$ The weighted order and coefficient follow from Theorem 7.2. No new global curvature calculation is needed as $k$ increases.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

**SH-0030 · Weighted initial-form calculus for competing leading monomials** (theorem) — To allow several competing leading monomials in one metric component, let every $g_i$ be polyhomogeneous and fix a positive weight $w$. Set $$\gamma_i=\operatorname{ord}_w(g_i),\qquad G_i=\operatorname{in}_w(g_i),$$ and assume the front form $G_i$ is nonzero at the positive approach ratio under consideration. Extend $w$ by zero on tangential coordinates and call the coordinate weights $\widetilde w_j$. The $j$-th curvature channel obeys $$\operatorname{ord}_w(R_j)\ge-\gamma_j-2\widetilde w_j.\tag{7.6}$$ At the smallest candidate weight, the curvature front form is obtained by applying (2.2)–(2.3) to the weighted initial metric and retaining terms of that weight. If the sum is nonzero, it is $\operatorname{in}_w(R)$. If it vanishes, the next filtered layer must be evaluated. Proof: In the $w$-filtration, multiplication adds orders, inversion negates order when the initial form is nonzero, and $\partial_j$ lowers order by at most $\widetilde w_j$. Every term of $\mathcal Q_j$ contains either one second derivative or two first derivatives in direction $j$, so $\operatorname{ord}_w(\mathcal Q_j)\ge-2\widetilde w_j$. Multiplication by $g_j^{-1}$ gives (7.6); passing the rational differential expression to the associated graded object gives the front-form rule, unless the leading sum cancels.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

## Open problems & live directions

- **B-023.** Across the fan wall where a spectator exponent crosses $a=1$ in the corner geometry, it is not yet settled whether the leading wedge-edge coefficient follows sector weights ($-28$) or balanced weights ($-84$); this is pre-registered as a measured fork (with a third outcome that would falsify the composition law) but not yet measured. Resolving it — one exact computation away — would determine the composition law of the master quadric across fan walls. Source: `cella:research/campaigns/CV_curvature_valence/CV_HANDOFF_2026-07-09.md`
- **B-024.** What predicts the curvature pole order at a role-singular boundary was settled in favor of an explicit valuation ledger (channel, metric, and Brioschi-numerator valuations plus a symmetry correction); the untaken alternative — pole order equal to the dimension of a lost Specht module — was rejected as too crude, since it cannot explain the 3-to-4 order shift under reflection symmetry. The mechanism is settled; the valuation law itself (E-0087) remains a conjecture to prove. Sources: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md` · `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
- **B-025.** Whether the codimension-2 corner vertex rule and front-face coefficient classification extend to codimension $k\ge3$ is still open; only the codimension-2 case is closed as a full symbolic theorem. The untaken route — a general Newton-polytope-in-$\mathbb R^k$ corner law and a general front-face (facet-sum) coefficient classification — would give a complete tropical/Newton-polyhedron calculus for curvature valuations at arbitrary corners, building on the divisor-channel decomposition already in hand. Sources: `cella:research/campaigns/PFC_local_calculus/PREREG_PFC4_corner.md` · `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt` · `cella:docs/pathfinder/GAP_LEDGER.md`
- **B-026.** Whether the single-monomial (toric) corner germ is non-generic for the corner polytope was settled: with correct weight labeling the toric germ realizes the polytope generically, and cancellations are the explicit loci $A=0$, $B=0$; the earlier swapped-weight claim of structural non-genericity is corrected as a labeling error. Source: `cella:research/verification/pfc_test2_corner_valuation.py`

## Sources

`cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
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
