# Inventory — Local curvature asymptotics at metric degeneracies

_75 consolidated items (91 duplicate/restated units folded in as cross-references). Companion to the [subject article](../subjects/local-curvature-asymptotics.md)._

[← master inventory](../INVENTORY.md) · [subject article →](../subjects/local-curvature-asymptotics.md)


## Theorems

### U-1446 · Complete cancellation hierarchy (four exhaustive mechanisms)
The leading order changes in exactly four ways.
1. Structural channel cancellation: a master coefficient \(C_a(P)\) or tangential coefficient vanishes.
2. Exponent-collision cancellation: several channels share one exponent vector, so their coefficients cancel after summation.
3. Front-face cancellation: distinct vertices lie on one supporting face and their front polynomial vanishes at a special approach ratio.
4. Higher-jet cancellation: one or more inward Taylor layers vanish after an outer coefficient vanishes.
These cases are exhaustive because (3.2) is an exact finite sum of base monomials times smooth coefficient germs. — *Theorem 7.5 — Complete cancellation hierarchy*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *earlier-conjecture*: Theorem 6: cancellation classification (U-1251, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)

### U-1474 · Expected theorem deliverable (Role-Singularity Valuation Law, n=2 seed) · 🔧 shelf
Theorem (Role-Singularity Valuation Law, n=2 seed). Let F(D,S,P)=0 be a regular 3-role constraint surface away from the role boundary, with channel-inverse metric g_DBP=-h^{-1}. Let γ(t) cross a simple role boundary at t=0 where one output derivative vanishes to order 1. If the boundary is not fixed by a role-reflection symmetry and the transverse channel has nonzero first variation, then R[g_DBP] has pole order 3. If the boundary is fixed by an involutive role-reflection symmetry forcing the cross-coupling derivative to vanish, and the native channel collapse is simple, then R[g_DBP] has pole order 4. In both cases, the leading coefficient is determined by the valuation ledger of the native role channel and the first non-cancelling Brioschi numerator term. Transition loci such as Davies/spinodal are not role-boundary strata and are not detected by this pole law. — *expected theorem deliverable; a successful theorem should look something like*

Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
- *restatement*: Expected deliverable: Theorem (Role-Singularity Valuation Law, n=2 seed) (U-1473, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)

### U-1481 · General single-face curvature valuation · 🔧 shelf
There are smooth germs \(F_0,\ldots,F_m\) such that
\[
R
=
x^{-(p_0+2)}F_0(x,y)
+
\sum_{\alpha=1}^{m}x^{-p_\alpha}F_\alpha(x,y),
\tag{5.1}
\]
with
\[
F_0(0,y)=\frac{C(p)}{h_0(0,y)}.
\tag{5.2}
\]
The curvature order is the largest noncancelled member of
\[
p_0+2-\operatorname{ord}_xF_0,
\qquad
p_\alpha-\operatorname{ord}_xF_\alpha.
\tag{5.3}
\]
The bare exponent maximum is valid only after its coefficient is checked. — *Theorem 5.1 — General single-face valuation*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: Single-face specialization of the master quadric, C(p) (U-1552, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`)
- *restatement*: Master quadric — three jobs (corner vertex evaluation and cancellation condition) (U-1504, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)

### U-1485 · Generic quadratic collapse (order-three law) · 🔧 shelf
Assume
\[
g_x=Ax^2+O(x^3),
\qquad
g_{y_\alpha}=P_{\alpha0}+P_{\alpha1}x+O(x^2),
\qquad
A,P_{\alpha0}>0.
\]
Then
\[
\boxed{
R
=
\frac1A
\sum_{\alpha=1}^{m}
\frac{P_{\alpha1}}{P_{\alpha0}}
x^{-3}
+O(x^{-2}).
}
\tag{5.4}
\]
The coefficient is independent of the cubic coefficient of \(g_x\) and all quadratic transverse data.
Proof: Here \(p_0=2\), every \(p_\alpha=0\), and \(C(p)=0\), so the nominal order-four normal vertex cancels. Writing \(u_0=\log x+\frac12\log A+O(x)\) and \(u_\alpha=\frac12\log P_{\alpha0}+\frac12\frac{P_{\alpha1}}{P_{\alpha0}}x+O(x^2)\), the only \(x^{-1}\) term in \(\mathcal Q_0\) is \(-(\partial_xu_0)(\partial_xu_\alpha)=-\frac1{2x}\frac{P_{\alpha1}}{P_{\alpha0}}+O(1)\), giving \(\mathcal Q_0=-\frac1{2x}\sum_\alpha\frac{P_{\alpha1}}{P_{\alpha0}}+O(1)\). Since \(g_x^{-1}=A^{-1}x^{-2}+O(x^{-1})\), the normal channel gives (5.4); tangential channels are \(O(1)\) and remaining normal terms are \(O(x^{-2})\). — *Theorem 5.2 — Generic quadratic collapse*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: generic quadratic collapse (prop:generic) (U-1645, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)
- *special-case*: lem:generic (Quadratic coordinate collapse with finite transverse components) (U-1095, `cella:research/paper/lead7_kn_n3_dbp_metric.tex`)
- *restatement*: Proposition 1 (Generic quadratic collapse) [prop:generic] (U-0535, `cella:research/paper/pfc_normal_forms.tex`)
- *restatement*: Theorem A — Generic quadratic collapse (U-1252, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *restatement*: Corollary 2 — Generic extremal collapse is a cancellation case (U-0929, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)
- *restatement*: Conceptual message of Theorem A (U-0922, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)

### U-1511 · Normal-crossing robustness of the multivaluation and Newton support
Suppose a boundary-adapted diffeomorphism preserves the components of a simple normal crossing up to permutation:
\[
z_a=u_a(z',y')z'_{\sigma(a)},
\qquad
u_a|_D>0.
\]
Then the multivaluation and Newton support transform only by \(\sigma\); unit factors change front coefficients but not exponent vectors. A monomial blow-up transforms exponent vectors by its integer linear map.
The diagonal representation need not remain diagonal under this change. The valuation survives because \(R[g]\) is a scalar. Formula (2.3) may be used in any one adapted orthogonal chart without claiming that its individual directional summands are coordinate-invariant. — *Theorem 6.2 — Normal-crossing robustness*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: Pole-order invariance under boundary-adapted coordinate change (U-1518, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)
- *earlier-conjecture*: Stage 4 target theorem: boundary-coordinate robustness of pole order (U-1554, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)
- *restatement*: Diagonal normal form as computational gauge (invariance boxed statement) (U-1463, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)
- *special-case*: Boundary robustness under parity-preserving boundary changes (E2, computer-verified) (U-0892, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)

### U-1515 · Parity-fixed inverse-channel order-four law · 🔧 shelf
Assume every component is even in \(x\) and
\[
g_x=Bx^2+O(x^4),
\qquad
g_{y_\alpha}=A_\alpha x^{-2}+O(1),
\qquad
B,A_\alpha>0.
\]
Then
\[
\boxed{
R
=
-\frac{m(m+5)}B x^{-4}
+O(x^{-2}).
}
\tag{5.5}
\]
The transverse amplitudes \(A_\alpha\) do not enter the leading coefficient.
Proof: The exponent vector is \((p_0,p_1,\ldots,p_m)=(2,-2,\ldots,-2)\). Equation (4.3) gives \(C(2,-2,\ldots,-2)=-m(m+5)\). The normal vertex is \(x^{-4}\); every transverse base vertex is \(x^2\), hence nonpolar. Equation (4.2) gives the leading term. Evenness removes the inward shift by one, so the next possible normal term is \(x^{-2}\). — *Theorem 5.4 — Parity-fixed inverse-channel face*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: asymptotic fixed face (U-1587, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)
- *restatement*: lem:reflection (Asymptotic parity-fixed face) (U-1501, `cella:research/paper/lead7_kn_n3_dbp_metric.tex`)
- *restatement*: Corollary 1 (Asymptotic parity--fixed face) [cor:asymp] (U-1454, `cella:research/paper/pfc_normal_forms.tex`)
- *restatement*: Theorem B — Parity-fixed inverse-channel face (U-0650, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *restatement*: Corollary 1 — Parity-fixed inverse-channel face (U-0104, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)
- *restatement*: Reflection order-4 via −m(m+5)/B normal form at m=2 (n=3 DBP instance) (U-1531, `cella:archive/pre-canon/LEADS.md`)

### U-1523 · Proper-distance gauges (intrinsic singularity rates) · 🔧 shelf
Let \(d\) be proper normal distance to the face.
For the parity-fixed face,
\[
d=\frac{\sqrt B}{2}x^2+O(x^4),
\]
so
\[
\boxed{
\lim_{x\to0}R\,d^2=-\frac{m(m+5)}4.
}
\tag{6.2}
\]
For the generic face, set \(\Theta=\sum_\alpha P_{\alpha1}/P_{\alpha0}\). Then
\[
d=\frac{\sqrt A}{2}x^2+O(x^3),
\]
and
\[
\boxed{
\lim_{x\to0}R\,d^{3/2}
=
\frac{\Theta A^{-1/4}}{2^{3/2}}.
}
\tag{6.3}
\]
These are intrinsic singularity rates. — *Theorem 6.4 — Proper-distance gauges*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: Lemma E2 — Intrinsic gauge, parity-fixed faces (U-1099, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *restatement*: Lemma E2 — Intrinsic gauge, generic faces (U-1098, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)

### U-1527 · Pure parity model — exact closed-form curvature · 🔧 shelf
For
\[
d\ell^2=Bx^2(dx)^2+x^{-2}\sum_{\alpha=1}^{m}A_\alpha(dy_\alpha)^2,
\]
the formula is exact:
\[
\boxed{
R=-\frac{m(m+5)}B x^{-4}.
}
\tag{5.6}
\]
Independent proof: set \(r=\sqrt B\,x^2/2\); then \(d\ell^2=(dr)^2+w(r)^2h_{\mathrm{flat}}\) with \(w\propto r^{-1/2}\). For an \(m\)-dimensional flat fibre, \(R=-2m\,w''/w-m(m-1)(w'/w)^2\). Using \(w'/w=-1/(2r)\), \(w''/w=3/(4r^2)\), and \(4r^2=Bx^4\) gives (5.6). — *Theorem 5.5 — Pure parity model*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: pure parity-fixed inverse-channel normal form (thm:paritynormal) (U-1694, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)
- *restatement*: prop:mm5 (Parity-fixed inverse-channel normal form) (U-1522, `cella:research/paper/lead7_kn_n3_dbp_metric.tex`)
- *restatement*: Theorem 1 (Pure parity--fixed normal form) [thm:pure] (U-1559, `cella:research/paper/pfc_normal_forms.tex`)
- *restatement*: Exact model (pure parity-fixed) and Kerr–Newman special case m=2 (U-0994, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *restatement*: Exact parity-fixed model metric and curvature (U-1471, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)

### U-1540 · Role-Singularity Valuation Law — candidate statement v0 · 🔧 shelf
Let `γ(t)` be a one-parameter exact-ℚ or exact-symbolic family crossing a role stratum at `t = 0`. Let `y(t)` be the unsolvable output derivative for that role, e.g. `y(t) = a(t) = f_D(γ(t))` or `y(t) = b(t) = f_S(γ(t))`. Assume `v_t(y) = m > 0` where `v_t` is the Laurent valuation at `t = 0`. Let `Λ_i(t)` be the transported coupling channel native to the failing output role, with `Λ_i(t) ~ t^{-m} · unit(t)`, `κ_{c,i}(t) = -Λ_i(t)^2 / q_0(t)^2`, and let `h = Σ_i κ_{c,i} dE_i ⊗ dE_i`, `g_DBP = -h^{-1}`. Then the pole order of the scalar curvature of `g_DBP` is determined by a finite valuation ledger: `PoleOrder(R[g_DBP]) = Function(v_t(y), v_t(Λ_i), v_t(κ_{c,i}), v_t(g_DBP components), v_t(det g_DBP), v_t(Brioschi numerator), symmetry/fixed-locus correction)`. For simple `n=2` role boundaries observed so far: `generic simple role boundary: pole order 3`, `reflection-fixed simple role boundary: pole order 4`, `transition locus (Davies/spinodal): GTD order 2, DBP finite`. — *theorem-shaped conjectural brief; not yet a Cella-grade theorem*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
- *restatement*: Candidate theorem statement, v0 (U-1439, `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`)
- *restatement*: LEAD-2 Role-Singularity Valuation Law (theorem-shaped target) (U-1500, `cella:archive/pre-canon/LEADS.md`)

### U-1560 · Theorem 1 — Role derivative zero produces channel divergence
Claim. If `v_t(a)=m>0` and the numerator of `Λ_D=(Ab-aB)/a` is a unit at `t=0`, then `v_t(Λ_D) = -m`, `v_t(κ_{c,D}) = -2m`. Similarly for `b=0` and `Λ_S`. Proof method. Direct valuation on the exact role-channel formula. Kill condition. A certified family with `a=0` and unit numerator but no `Λ_D` divergence. — *proposed proof architecture (theorem-shaped, not yet proven)*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

### U-1561 · Theorem 2 (Corner vertex rule) [thm:vertex] · 🔧 shelf
The polar part of $R$ near the corner is supported on at most the three monomials
\[
V_1=(-(p_1+2),-q_1),\quad V_2=(-p_2,-(q_2+2)),\quad V_0=(-p_0,-q_0),
\]
with coefficients $A(p_0,p_1,p_2)/(2h_1)$, $B(q_0,q_1,q_2)/(2h_2)$, and an $s$--jet $C_0$, where
\[
A=-p_0^2+p_0p_1-p_0p_2+2p_0+p_1p_2-p_2^2+2p_2,
\]
$B$ the same in the $q$'s, and $C_0$ depends only on $(h_i,h_i',h_i'')$. The corner order is the support function of the polar, nonzero--coefficient vertices. Thus $p_x=p_1+2$, $p_y=q_2+2$, $r_x=-p_2$, $r_y=-q_1$, giving $V_1=(-p_x,r_y)$, $V_2=(r_x,-p_y)$ of Prop.~\ref{prop:corner}. A vertex disappears exactly when its coefficient vanishes ($A=0$, $B=0$, or a degenerate $s$--jet)---the precise cancellation condition---and the spectator vertex $V_0$ contributes only when it is polar ($p_0>0$ or $q_0>0$). — *"The theorem is proved by an exact scalar--curvature computation with symbolic weights (certificate pfc_test3); unit factors leave the vertices, hence the order, unchanged." Certificate section: "machine-checked ... in verification/pfc_test3_vertex_rule.py" (closed symbolic identity).*

Source: `cella:research/paper/pfc_normal_forms.tex`
- *earlier-conjecture*: conditional corner vertex rule (prop:corner) (U-1602, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)
- *corollary-of*: Proposition 2 (Codimension-2 corner valuation) [prop:corner] (U-1525, `cella:research/paper/pfc_normal_forms.tex`)
- *restatement*: Codimension-two corner vertex data (U-1445, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *restatement*: Newton-polygon vertices for codimension-two corner (U-1510, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)
- *earlier-conjecture*: Corner calculus candidate vertices V_x, V_y, V_s (U-1451, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)
- *restatement*: PFC-4 codim-2 corner valuation (Newton polytope support function) (U-1516, `cella:archive/pre-canon/LEADS.md`)
- *restatement*: PFC Vertex Rule (closed symbolic identity) (U-1158, `cella:archive/pre-canon/LEADS.md`)
- *restatement*: Approach-direction order function m(a,b) as Newton-polygon support function (U-0884, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)

### U-1562 · Theorem 2 — Channel divergence produces inverse-metric boundary degeneration
Claim. If `v_t(κ_{c,i})=-2m`, then the corresponding inverse-channel metric component has `v_t(g_DBP,ii) = 2m` unless cancelled by the surface restriction / coordinate projection. Proof method. Exact inversion of diagonal `h` in the `n=2` seed; later generalize cautiously. Kill condition. A verified `n=2` role boundary where the native metric component does not scale as predicted. — *proposed proof architecture (theorem-shaped, not yet proven)*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

### U-1563 · Theorem 3 — Generic role-boundary pole order · 🔧 shelf
Claim. For a simple generic role boundary (`m=1`) with a nonzero transverse first slope in the non-collapsing metric component, the curvature pole order is 3. Proof method. Formal Laurent computation with the diagonal curvature formula, then confirm by exact Brioschi rational form. General conjecture. `PoleOrder = 2m + 1` if the first nonzero transverse term has `ℓ=1`. More generally: `PoleOrder = 2m + 2 - ℓ` for `G(t)=g₀+g_ℓ t^ℓ+...`, subject to the second curvature term not dominating. — *proposed proof architecture (theorem-shaped, not yet proven); general conjecture*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
- *restatement*: Generic diagonal-metric pole-order derivation (U-1482, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *restatement*: Generic first-slope specialization: PoleOrder = 2m+1 and PoleOrder = 3 (U-1483, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)

### U-1250 · Theorem 3: smooth-unit perturbations preserve leading pole
\boxed{\text{Theorem 3: smooth-unit perturbations preserve leading pole}}

Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`

### U-1564 · Theorem 4 — Reflection-fixed correction
Claim. For a simple reflection-fixed role boundary, the generic order-3 boundary pole is promoted to order 4. Proof method. 1. Define the involution `ρ`, e.g. `J ↦ -J` or `Q ↦ -Q`. 2. Prove the fixed boundary forces an additional vanishing, e.g. `M_SJ → 0`. 3. Compute exact valuations of the metric components. 4. Compute exact valuations of the Brioschi numerator and denominator. 5. Show the transverse pole cancels from the leading coefficient. 6. Prove resulting order is 4. Known seed. Kerr Schwarzschild and RN `Q=0` are order 4; vdW lacks reflection symmetry and remains order 3. — *proposed proof architecture (theorem-shaped, not yet proven)*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
- *earlier-conjecture*: Reflection-fixed model warning and expected result (U-1533, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *restatement*: Reflection-fixed model mechanism (order 3 to 4 lift) (U-1532, `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`)

### U-1565 · Theorem 5 — Transition/role complementarity
Claim. Transition loci such as Davies/spinodal are not role-boundary strata: GTD curvature sees them with order 2, while DBP curvature is finite there. Role boundaries are seen by DBP and missed by conventional GTD-II. Proof method. Exact factorization of denominators and non-divisibility checks, first for Kerr, then RN/vdW. — *proposed proof architecture (theorem-shaped, not yet proven)*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

### U-1574 · Weighted initial-form calculus for competing leading monomials · 🔧 shelf
To allow several competing leading monomials in one metric component, let every \(g_i\) be polyhomogeneous and fix a positive weight \(w\). Set
\[
\gamma_i=\operatorname{ord}_w(g_i),
\qquad
G_i=\operatorname{in}_w(g_i),
\]
and assume the front form \(G_i\) is nonzero at the positive approach ratio under consideration. Extend \(w\) by zero on tangential coordinates and call the coordinate weights \(\widetilde w_j\).
The \(j\)-th curvature channel obeys
\[
\operatorname{ord}_w(R_j)
\ge
-\gamma_j-2\widetilde w_j.
\tag{7.6}
\]
At the smallest candidate weight, the curvature front form is obtained by applying (2.2)–(2.3) to the weighted initial metric and retaining terms of that weight. If the sum is nonzero, it is \(\operatorname{in}_w(R)\). If it vanishes, the next filtered layer must be evaluated.
Proof: In the \(w\)-filtration, multiplication adds orders, inversion negates order when the initial form is nonzero, and \(\partial_j\) lowers order by at most \(\widetilde w_j\). Every term of \(\mathcal Q_j\) contains either one second derivative or two first derivatives in direction \(j\), so \(\operatorname{ord}_w(\mathcal Q_j)\ge-2\widetilde w_j\). Multiplication by \(g_j^{-1}\) gives (7.6); passing the rational differential expression to the associated graded object gives the front-form rule, unless the leading sum cancels. — *Theorem 7.7 — Weighted initial-form calculus*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`


## Propositions

### U-1543 · Scalar-flat monomial locus · 🔧 shelf
For
\[
d\ell^2=(dr)^2+r^{2a}\sum_{\alpha=1}^{m}(dy_\alpha)^2,
\]
\[
R=-m\bigl((m+1)a^2-2a\bigr)r^{-2}.
\]
Thus \(a=2/(m+1)\), equivalently transverse metric exponent \(4/(m+1)\), is exactly scalar-flat. This is a structural zero of the master quadric, not merely a cancelled displayed approximation. — *Proposition 5.6 — Scalar-flat monomial locus*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

### U-1278 · Vanishing locus of the master quadric · 🔧 shelf
**Vanishing locus contains:**

- generic faces (\(p_a=0\)),
- flat cones,
- scalar-flat isotropic exponents \(p_a = 4/(m+1)\)
  (the metric \(dr^2 + \sum r^{4/(m+1)}\, dy^2\) is exactly scalar-flat, not merely leading-order).

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`


## Lemmas

### U-0897 · Cancellation / deletion (vertex survival) rule · 🔧 shelf
Write the leading expansion along a weighted approach as

$$
R
=
\sum_v
C_v(\rho,s)\varepsilon^{\langle w,v\rangle}
+
\text{higher weighted order}.
$$

A candidate vertex survives if

$$
C_v(\rho,s)\not\equiv 0
$$

on the relevant slope chamber.

Equivalently,

$$
v\in\mathcal V_R^{\mathrm{surv}}
\quad\Longleftrightarrow\quad
C_v(\rho,s)\not\equiv 0.
$$

This is where the real mathematics lives: structural cancellations, surviving mixed-channel terms, and corner transitions. — *Cancellation / deletion rule*

Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

### U-1465 · Directional curvature channels identity (the calculus engine) · 🔧 shelf
Define
\[
\mathcal Q_j(u)
:=
\sum_{i\neq j}
\left[
\partial_j^2u_i
+(\partial_ju_i)^2
-(\partial_ju_j)(\partial_ju_i)
\right]
+
\sum_{\substack{r<s\\r,s\neq j}}
(\partial_ju_r)(\partial_ju_s).
\tag{2.2}
\]
Then
\[
\boxed{
R[g]
=
-2\sum_{j=1}^{n}e^{-2u_j}\mathcal Q_j(u)
=
-2\sum_{j=1}^{n}\frac{\mathcal Q_j(u)}{g_j}.
}
\tag{2.3}
\]
Proof: Because \(\beta_{ij}=e^{u_j-u_i}\partial_i u_j\), one gets \(\frac1{H_iH_j}\partial_i\beta_{ij}=e^{-2u_i}[\partial_i^2u_j+(\partial_i u_j)^2-(\partial_i u_i)(\partial_i u_j)]\) and \(\frac{\beta_{\ell i}\beta_{\ell j}}{H_iH_j}=e^{-2u_\ell}(\partial_\ell u_i)(\partial_\ell u_j)\); grouping (2.1) by differentiation direction gives (2.3). Equation (2.3) is the engine of the calculus: scalar curvature is a sum of \(n\) directional channels, and the \(j\)-th channel is divided only by \(g_j\). — *Lemma 2.2 — Directional curvature channels*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

### U-1497 · Lamé formula for diagonal scalar curvature · 🔧 shelf
For a diagonal metric,
\[
R
=
-2\sum_{i<j}\frac1{H_iH_j}
\left[
\partial_i\beta_{ij}
+\partial_j\beta_{ji}
+\sum_{\ell\neq i,j}\beta_{\ell i}\beta_{\ell j}
\right].
\tag{2.1}
\]
Proof: The nonzero Christoffel symbols of an orthogonal metric are \(\Gamma^i_{ii}=\partial_i\log H_i\), \(\Gamma^i_{ij}=\partial_j\log H_i\), \(\Gamma^i_{jj}=-H_j\partial_iH_j/H_i^2\) (\(i\neq j\)), and symbols with three distinct indices vanish. Substitution into \(R^i{}_{jij}\) gives the coordinate-plane sectional curvature \(K_{ij}=-\frac1{H_iH_j}[\partial_i\beta_{ij}+\partial_j\beta_{ji}+\sum_{\ell\neq i,j}\beta_{\ell i}\beta_{\ell j}]\); since \(R=2\sum_{i<j}K_{ij}\), (2.1) follows. — *Lemma 2.1 — Lamé formula*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: Lamé formula for scalar curvature of a diagonal metric (engine E1) (U-1091, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *earlier-conjecture*: Lemma 1: diagonal scalar-curvature formula (U-1096, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)
- *earlier-conjecture*: Lemma 1 — Diagonal scalar-curvature formula (U-1502, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)

### U-1503 · Lemma 2: valuation behavior of log-derivatives
\boxed{\text{Lemma 2: valuation behavior of log-derivatives}}

Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`


## Corollarys

### U-1444 · Codimension-k base curvature polytope · 🔧 shelf
The base curvature polytope of a codimension-\(k\) diagonal monomial-unit germ has at most \(n\) directional vertices
\[
V_a=-P_a-2e_a,
\qquad
V_\mu=-P_\mu.
\]
The weighted order and coefficient follow from Theorem 7.2. No new global curvature calculation is needed as \(k\) increases. — *Corollary 7.6 — Codimension k*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: Finite base support of the divisor-channel decomposition (U-1477, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`)
- *earlier-conjecture*: Codimension-k generalization conjecture (U-0916, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)
- *earlier-conjecture*: Conjectural codimension-k curvature Newton support (U-0923, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)

### U-1447 · Condition for a deleted Newton vertex to be complete
If every outer coefficient \(F_i(0,y_0)\) is nonzero after exponent collisions are combined, the leading Newton polyhedron is generated by the finite base vertices (3.4).
If an outer coefficient vanishes, deleting that vertex is complete only when its coefficient germ is identically zero or the metric is pure monomial in the normal variables. Otherwise the next inward Taylor layer must be inserted. — *Corollary 7.3 — When deleting a vertex is complete*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

### U-1448 · Consequence (i): sub-additive corner order · 🔧 shelf
The order is piecewise linear---a Newton polygon---each edge carrying one face and the vertex the balanced direction, so $\min_a m(a)$ can drop \emph{below} both single--face orders: two order--$4$ faces can meet at an order--$2$ corner.

Source: `cella:research/paper/pfc_normal_forms.tex`

### U-1455 · Corollary: GTD-II/DBP complementarity across Kerr, RN, vdW
Corollary: For Kerr, RN, and vdW, the GTD-II and DBP curvature singular sets are complementary: GTD-II has order-2 poles on transition loci; DBP has order-3 generic role-boundary poles and order-4 reflection-fixed role-boundary poles. The corollary should remain surface-specific until more families are added. — *target deliverable, not yet proven; should remain surface-specific until more families are added*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
- *exact-duplicate*: GTD-II/DBP complementarity corollary (U-1486, `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`)
- *restatement*: GTD/DBP broader paper-level order pattern (U-1487, `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`)

### U-1478 · Finite-jet principle for the first nonzero curvature coefficient
If the first nonzero curvature coefficient occurs at inward order \(|\beta|=N\), then the valuation and leading coefficient are determined by \(P\) and a finite \((N+2)\)-jet of the units.
There is no uniform jet bound after arbitrary cancellations. A smooth flat coefficient can have every Taylor coefficient zero; such a term is smaller than every power and creates no finite-order pole. Analytic or polyhomogeneous units give an actual Newton expansion. Smooth units give the same conclusion through the first finite nonzero jet. — *Corollary 3.3 — Finite-jet principle*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: Theorem 2 — Finite-jet principle (U-0646, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)
- *restatement*: Boxed restatement of the finite-jet principle (U-0893, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)
- *corrected-earlier-form*: Overclaim warning: exponent data alone is insufficient (U-1148, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)
- *earlier-conjecture*: Stage 3 target theorem: pole determined by valuation vector and leading units (U-1553, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)

### U-1484 · Generic order-three cancellation condition
If
\[
\sum_\alpha P_{\alpha1}/P_{\alpha0}=0,
\]
the order-three coefficient vanishes. The \(x^{-2}\) layer must then be inspected; "order three with zero coefficient" is not a valid conclusion. — *Corollary 5.3 — Generic cancellation*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

### U-1492 · Kerr-Newman local-type classification table · 🔧 shelf
divisor & local type & order & leading coefficient\\
$T=0$ (extremal) & generic collapse (Prop.~\ref{prop:generic}) & $3$ & $A_2^{-1}\,\partial_S\log(G_JG_Q)|_{\mathrm{ext}}$\\
$\Omega=0$ (spin) & parity--fixed (Cor.~\ref{cor:asymp}) & $4$ & $-14/B_J$\\
$\Phi_e=0$ (charge) & parity--fixed (Cor.~\ref{cor:asymp}) & $4$ & $-14/B_Q$\\
$\Omega=\Phi_e=0$ (Schwarzschild) & double corner (\S\ref{sec:corner}) & wedge & mixed stratum — *"The extremal order-3 and its sign, the two reflection coefficients -14/B, and the corner's order-2 balanced approach with its mixed excess are all established in the Kerr-Newman study; here they are exhibited as instances of the local classification, not as surface-specific miracles." Certificate section: "The Kerr-Newman instances are in lead7_test6,7,8,9,10."*

Source: `cella:research/paper/pfc_normal_forms.tex`
- *restatement*: Kerr–Newman divisor table (U-1493, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *special-case*: Kerr–Newman single-face curvature classification table (U-1495, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`)
- *special-case*: Kerr-Newman m=2 curvature coefficient (U-1081, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)


## Consequences

### U-1475 · Exponents versus front metrics — when the exponent matrix alone determines coefficients
- If every \(G_i\) is one monomial times a nonzero unit, the master quadrics determine the normal front coefficients.
- If a \(G_i\) contains several monomials, the exponent polygon still bounds the order, but the full front metric determines the coefficient.
- Ratio-dependent mixed coefficients therefore require the leading face polynomials. They are front-form data, not information contained in the exponent matrix alone. — *Consequence 7.8 — Exponents versus front metrics*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`


## Definitions

### U-1456 · Curvature order (blow-up order, weighted order) · 🔧 shelf
For a scalar germ \(f\) along \(D_a\), write
\[
\operatorname{ord}_{D_a}(f)=\lambda
\]
when \(f=z_a^\lambda u\) with \(u|_{D_a}\neq0\). Define the signed blow-up order
\[
\kappa_{D_a}(f):=-\operatorname{ord}_{D_a}(f).
\]
Thus \(\kappa>0\) is a pole, \(\kappa=0\) is finite nonzero order, and \(\kappa<0\) is vanishing.
For a positive weight \(w=(w_1,\ldots,w_k)\),
\[
\operatorname{ord}_w(z^\alpha)=\langle w,\alpha\rangle,
\qquad
\kappa_w=-\operatorname{ord}_w.
\] — *Definition 1.2 — Curvature order*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: Curvature valuation (U-1458, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *restatement*: Curvature valuation val_D(R[g]) (U-1460, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)
- *restatement*: Curvature valuation object val_D(R[g]) (U-1459, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)

### U-1457 · Curvature support and its Newton polyhedron · 🔧 shelf
Expand the smooth coefficients in (3.2):
\[
F_i(z,y)=\sum_{\beta\in\mathbb N^k}f_{i,\beta}(y)z^\beta.
\]
First combine equal exponent vectors:
\[
c_\alpha(y)
=
\sum_{i,\beta:\,V_i+\beta=\alpha}f_{i,\beta}(y).
\]
At \(y=y_0\), define
\[
\mathcal S_R(y_0)=\{\alpha:c_\alpha(y_0)\neq0\}
\]
and
\[
\mathcal N_R
=
\operatorname{conv}\bigl(\mathcal S_R+\mathbb R_{\ge0}^k\bigr).
\] — *Definition 7.1 — Curvature support*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

### U-1462 · Diagonal divisor-monomial metric germ · 🔧 shelf
Use local coordinates
\[
(t^1,\ldots,t^n)
=(z_1,\ldots,z_k,y_{k+1},\ldots,y_n)
\]
on the positive orthant \(z_a>0\), with
\[
D=\bigcup_{a=1}^{k}D_a,
\qquad
D_a=\{z_a=0\}.
\]
A diagonal divisor-monomial metric germ is
\[
g=\sum_{i=1}^{n}g_i(dt^i)^2,
\qquad
g_i=h_i(z,y)z^{P_i},
\qquad
z^{P_i}:=\prod_{a=1}^{k}z_a^{p_{ia}},
\]
where \(P_i=(p_{i1},\ldots,p_{ik})\in\mathbb R^k\) and every \(h_i\) extends smoothly and positively to the corner. The matrix
\[
P=(p_{ia})\in M_{n\times k}(\mathbb R)
\]
is the metric valuation matrix. — *Definition 1.1 — Diagonal divisor-monomial metric germ*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: Metric valuation vector (U-1506, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *special-case*: Weight-form representation of the collapsing germ (U-1573, `cella:research/paper/pfc_normal_forms.tex`)

### U-1498 · Laurent valuation and pole order · 🔧 shelf
For a Laurent series `f(t) = t^k u(t), u(0) ≠ 0`, define `v_t(f) = k`. Pole order is `pole(f) = max(0, -v_t(f))`. For vectors/tensors, record valuations componentwise. — *definition*

Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
- *restatement*: Laurent valuation v_t (U-1499, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *restatement*: Pole order (U-1517, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)

### U-1514 · Parity-fixed inverse-channel face · 🔧 shelf
At a face \(x=0\), a germ is parity-fixed when it is invariant under \(x\mapsto-x\) in an adapted parity chart. The inverse-channel pattern in dimension \(m+1\) is
\[
g_x=Bx^2+O(x^4),
\qquad
g_{y_\alpha}=A_\alpha x^{-2}+O(1),
\qquad
\alpha=1,\ldots,m,
\]
with all component expansions even in \(x\). — *Definition 1.3 — Parity-fixed inverse-channel face*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: Inverse-channel subclass (parity-fixed face) (U-0348, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *restatement*: Inverse-channel subclass (parity-fixed collapse pattern) (U-0347, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)
- *restatement*: Inverse-channel subclass (U-0346, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)
- *restatement*: Convention (parity-fixed germ) (U-0925, `cella:research/paper/pfc_normal_forms.tex`)
- *restatement*: fixed-germ parity (U-1636, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)

### U-1187 · Rational Newton-admissible metric germs · 🔧 shelf
So the mature class should allow rational Newton-admissible germs:

$$
g_i
=
x^{p_i}y^{q_i}
\frac{F_i(x,y,s)}{G_i(x,y,s)},
$$

where \(F_i,G_i\) have finite Newton leading support and positive nonvanishing face polynomials on the relevant blown-up quadrant. — *the mature class should allow rational Newton-admissible germs*

Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

### U-1538 · Role-singular stratum / ROLE_CHART_UNAVAILABLE tokens · 🔧 shelf
At order 2 for a local graph `P = f(D,S)` with jet `(a,b,A,B,C) = (f_D, f_S, f_DD, f_DS, f_SS)`, the active role transpositions use denominators `a` or `b`. Define: `ROLE_CHART_UNAVAILABLE_D : a = 0`, `ROLE_CHART_UNAVAILABLE_S : b = 0`. The existing vocabulary token is `ROLE_CHART_UNAVAILABLE`. — *definition*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

### U-1259 · Three-level separation: pole order, leading coefficient, normal-form coefficient · 🔧 shelf
I should separate three levels: \text{pole order} \quad \text{leading coefficient} \quad \text{normal-form coefficient}. The pole order should be invariant. The coefficient may transform unless normalized by a canonical defining function.

Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`


## Notations

### U-1440 · Certified keystone channel labels and slot-label rule · 🔧 shelf
Never quote a channel tuple without slot labels. The certified keystone labels are: `(κ_c, κ_s, κ_int) = (-1/49, +1/49, -3/49)`, `K_G = -3/49`, `κ_c + κ_s = 0`, `κ_int survives`. But some internal functions may use slot order: `(κ_c, κ_int, κ_s)`. Therefore every output must say one of: `channels_c_s_int = (...)`, `channels_c_int_s = (...)`, `(kc,ks,kint) = (...)`, `(kc,kint,ks) = (...)`. Unlabelled `channels = (...)` is banned. — *correction / convention guard*

Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

### U-1464 · Diagonal-curvature scaffolding: H_i, u_i, beta_ij · 🔧 shelf
Set
\[
H_i=\sqrt{g_i},
\qquad
u_i=\log H_i=\frac12\log g_i.
\]
For \(i\neq j\), define
\[
\beta_{ij}=\frac{\partial_iH_j}{H_i}.
\] — *Section 2 opening notation (untitled)*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: Log-conformal-factor substitution for diagonal metrics (U-1105, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)

### U-1524 · Proposed theorem name
Role-Singularity Valuation Law — *proposed theorem name*

Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

### U-1530 · RC-1 channel-tuple slot-label hazard · 🔧 shelf
RC-1 convention hazard: never quote channel tuples without slot labels. Current case law: internal tuple order can differ from labelled `(κ_c, κ_s, κ_int)`. The stdout originally printed `(-1/49,-3/49,+1/49)` without slot labels, creating a false contradiction. — *case law*

Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`

### U-0577 · Role singular stratum types · 🔧 shelf
a = 0 / b = 0
Δ_n = 0
det S = 0
κ_i = κ_j
tangent contact
cone apex

Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

### U-1572 · Useful notions for divisor-monomial germs · 🔧 shelf
Useful notions:

- collapsing coordinate;
- transverse channel;
- metric valuation;
- parity-fixed germ;
- curvature valuation;
- boundary defining function;
- canonical channel coordinate. — *Useful notions*

Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`
- *restatement*: Core definitional vocabulary for the local calculus (U-1449, `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`)

### U-1575 · Weighted Newton valuation ν_{a,b}(F) · 🔧 shelf
For a weighted approach

$$
x=\rho\varepsilon^a,
\qquad
y=\varepsilon^b,
$$

define

$$
\nu_{a,b}(F)
=
\min_{(\mu,\nu)\in \operatorname{supp}(F)}
(a\mu+b\nu).
$$ — *define*

Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`


## Formulas

### U-1461 · DBP channel-inverse metric, n=2 · 🔧 shelf
Paper-level definition: `h = Σ_i κ_{c,i} dE_i ⊗ dE_i`, `g_DBP = -h^{-1}`. This must be re-certified before being used as load-bearing proof currency. — *paper-level definition; must be re-certified before being used as load-bearing proof currency*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

### U-1479 · Gaussian curvature formula for diagonal surface metric · 🔧 shelf
For a diagonal surface metric `ds² = E(t,y) dt² + G(t,y) dy²`, Gaussian curvature can be written as `K = -1/(2√(E G)) [ ∂_t( (∂_t G)/√(E G) ) + ∂_y( (∂_y E)/√(E G) ) ]`. This formula is quoted in the GTD/DBP paper for the diagonal GTD case and is useful as a local valuation model. — *quoted in the GTD/DBP paper; useful as a local valuation model*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
- *restatement*: Gaussian curvature of a diagonal surface metric (U-1480, `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`)

### U-1036 · General curvature Newton support generated by Lamé curvature terms · 🔧 shelf
More generally, the scalar curvature should have a finite curvature Newton support generated by the Lamé curvature terms:

$$
\frac{\partial_i\beta_{ij}}{H_iH_j},
\qquad
\frac{\partial_j\beta_{ji}}{H_iH_j},
\qquad
\frac{\beta_{ki}\beta_{kj}}{H_iH_j}.
$$ — *should have a finite curvature Newton support*

Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

### U-1496 · Key evaluation of the master quadric on the inverse-channel exponent vector · 🔧 shelf
**Key evaluation.**
\[
C(2,-2,\dots,-2) = -m(m+5).
\]

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

### U-1512 · Output-role channels, n=2 seed · 🔧 shelf
From the GTD/DBP paper: `Λ_P = B`, `Λ_D = (A b - a B) / a`, `Λ_S = (C a - b B) / b`, `κ_{c,i} = -Λ_i^2 / q_0^2`, `q_0 = 1 + a^2 + b^2`. At `a = 0`, the `D`-output channel may diverge. At `b = 0`, the `S`-output channel may diverge. — *paper-level definition (source anchor, GTD/DBP paper)*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

### U-1157 · PFC m(m+5) decomposition identity · 🔧 shelf
`m(m+5)=6m+m(m−1)` = radial focusing + transverse fibre shear; m=2 (3D state space) ⟹ 14. — *Certified for general m*

Source: `cella:archive/pre-canon/LEADS.md`
- *special-case*: Decomposition of the universal coefficient 14 (U-0937, `cella:research/paper/pfc_normal_forms.tex`)

### U-1529 · Rational-germ valuation additivity · 🔧 shelf
For rational germs,

$$
\nu_{a,b}\!\left(\frac{F}{G}\right)
=
\nu_{a,b}(F)-\nu_{a,b}(G),
$$

provided the leading face polynomial does not vanish at the slope. — *For rational germs*

Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`


## Constructions

### U-1027 · Front-face coefficient (facet-parallel balanced direction) · 🔧 shelf
At a facet--parallel (balanced) direction the whole facet is optimal, so the leading coefficient collects the entire facet---a projective \emph{front--face coefficient} that neither single face resolves.

Source: `cella:research/paper/pfc_normal_forms.tex`

### U-1509 · n=3 lift candidate-h_3 test criteria · 🔧 shelf
a valuation-ledger method independent of the exact `h_3` choice; a test for candidate `h_3` metrics: Does the candidate reproduce the n=2 pole valuation law under charge suppression? Does it distinguish generic role boundaries from reflection-fixed boundaries? Does it stay finite on n=3 Davies while diverging on extremality? obstruction language if no candidate survives. — *Lead C can support the n=3 lift by providing*

Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`


## Worked-Results

### U-1494 · Kerr–Newman double-reflection corner: vertices, coefficients, and balanced wedge
The sectorwise corner exponents are
\[
P_s=(-6,0),
\qquad
P_x=(2,-2),
\qquad
P_y=(-2,2).
\]
The normal vertices are \(V_x=(-4,2)\), \(V_y=(2,-4)\), and the raw master coefficients are \(A=-84\), \(B=-12\). Hence neither vertex cancels. Along \(x=\rho\epsilon^a\), \(y=\epsilon\),
\[
\boxed{
m(a)=\max(4a-2,\,4-2a).
}
\]
The minimum \(m(1)=2\) occurs on the balanced direction.
The balanced KN metric contains competing monomials whose leading face depends on the projective ratio \(\rho\). The vertices and wedge come from the exponent support. The nontrivial coefficient as a function of \(\rho\) comes from the full weighted initial metric through Theorem 7.7; it does not follow from the exponent matrix alone. This retains the supplied mixed-front result without pretending that two isolated face residues determine it. The global KN curvature expression is not used by the general proofs. — *Section 9.2 — Double-reflection corner*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
- *restatement*: Kerr-Newman instance of the corner vertex rule (U-1491, `cella:research/paper/pfc_normal_forms.tex`)
- *restatement*: Kerr–Newman spectator fan (U-1082, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *restatement*: Corner-order / front-face facet findings (KN and synthetic (4,4),(4,3)) (U-1453, `cella:archive/pre-canon/LEADS.md`)

### U-1199 · rem:transverse-poles (The transverse x^-2 poles are essential)
The collapsing--only form $\dd s^2=Bx^2\dd x^2+\dd y^2+\dd z^2$ is flat ($R\equiv0$, after $r=\sqrt B\,x^2/2$): the $m=0$ member has no fibre. The order--$4$ pole needs a genuinely collapsing fibre, i.e.\ the transverse $x^{-2}$ poles. The DBP reflection faces carry them (\S\ref{sec:law}), so Cor.~\ref{lem:reflection} applies with $m=2$; it promotes the generic order $3$ to the reflection order $4$, and makes the coefficient $-14/B$ inevitable rather than a symbolic coincidence.

Source: `cella:research/paper/lead7_kn_n3_dbp_metric.tex`

### U-1544 · Seed evidence table (Kerr/RN/vdW) · 🔧 shelf
Kerr extremal (`T=M_S=0`, `S=2πJ`): `R[g_DBP] ~ (S-2πJ)^(-3)`, generic simple role boundary. Kerr Schwarzschild (`Ω=M_J=0`, `J=0`): `R[g_DBP] ~ J^(-4)`, reflection-fixed role boundary. RN Extremal: order 3, generic simple role boundary. RN `Q=0`: order 4, reflection-fixed role boundary. vdW `P=0` boundary: order 3, generic simple role boundary. Kerr/RN Davies: GTD order 2, DBP finite, transition (not role-boundary). vdW spinodal: GTD order 2, DBP finite, transition (not role-boundary). — *Known/paper-level behavior*

Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
- *special-case*: Seed evidence: Kerr extremal boundary (U-1545, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *special-case*: Seed evidence: Kerr Schwarzschild boundary (U-1546, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *special-case*: Seed evidence: RN extremal boundary (U-1548, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *special-case*: Seed evidence: RN Q=0 boundary (U-1549, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *special-case*: Seed evidence: vdW P=0 boundary (U-1550, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *special-case*: Seed evidence: Kerr/RN Davies transition (U-1547, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *special-case*: Seed evidence: vdW spinodal transition (U-1551, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *restatement*: GTD/DBP paper-level n=2 seed (source anchor 3) (U-1488, `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`)

### U-1231 · Stratum typing of degeneracies
Stratum typing of degeneracies | leads flagged; typing OPEN | 1 | Cheap, exact, feeds the refusal vocabulary directly (A-004). Filler-grade work, permanent value. | L0 refusals, L2 — *leads flagged; typing OPEN*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`


## Examples

### U-1434 · Balanced-corner slope-dependent leading coefficient
The balanced corner has slope-dependent leading coefficients, for example terms depending on

$$
(s+8\pi\rho^2)^2.
$$

That is not captured by a single monomial unit in \(J,Q\). It is a Newton/blow-up leading form. — *probably too rich for the smallest monomial-unit class*

Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

### U-1470 · Equivalence of face data and metric weights (synthetic corner verification) · 🔧 shelf
The face data and the raw metric weights are \emph{equivalent} inputs, related by the explicit shift below; a single--monomial germ with the correct weights already realises the polytope. The rule is verified for synthetic $(4,4)$ and $(4,3)$ corners by direct curvature (certificate \texttt{pfc\_test2}). — *"verified for synthetic (4,4) and (4,3) corners by direct curvature (certificate pfc_test2)"*

Source: `cella:research/paper/pfc_normal_forms.tex`
- *corrected-earlier-form*: Correction of the toric non-generic claim (swapped-weight bug) (U-0932, `cella:archive/pre-canon/LEADS.md`)

### U-1472 · Exact structural cancellation example (R identically 0)
For
\[
d\ell^2=(dr)^2+r^{4/(m+1)}\sum_{\alpha=1}^{m}(dy_\alpha)^2,
\]
Proposition 5.6 gives \(R\equiv0\). The nominal \(r^{-2}\) vertex is deleted by the master-quadric equation itself. This is the clean control showing why a zero vertex coefficient must not be reported as a pole. — *Example 8.2 — Exact structural cancellation*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`

### U-1570 · Two-face corner example: R = -6x^-4 - 6y^-4
Consider
\[
\boxed{
d\ell^2
=
x^{-2}y^{-2}(ds)^2+x^2(dx)^2+y^2(dy)^2.
}
\tag{8.1}
\]
The exponent rows are \(P_s=(-2,-2)\), \(P_x=(2,0)\), \(P_y=(0,2)\). The normal master coefficients are \(C_x=C_y=-6\), and the tangential coefficient is zero because all units are constant. Thus
\[
\boxed{
R=-6x^{-4}-6y^{-4}.
}
\tag{8.2}
\]
Independent check: put \(r=x^2/2\), \(t=y^2/2\); then \(d\ell^2=(dr)^2+(dt)^2+w(r,t)^2(ds)^2\), \(w=(4rt)^{-1/2}\). For a one-dimensional warped fibre over a flat two-dimensional base, \(R=-2w^{-1}\Delta w=-\frac3{2r^2}-\frac3{2t^2}=-6x^{-4}-6y^{-4}\).
Along \(x=\rho\epsilon^a\), \(y=\epsilon^b\), \(\kappa_{(a,b)}(R)=\max(4a,4b)\). On the balanced face \(a=b\), the front coefficient is \(-6(\rho^{-4}+1)\), which never cancels for \(\rho>0\). — *Example 8.1 — A two-face corner*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`


## Predictions

### U-1450 · Core objective (central mathematical claim)
$$
\boxed{
\text{Scalar-curvature singularities of inverse-channel diagonal metrics can be read from local divisor data.}
}
$$ — *central mathematical claim to develop*

Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`
- *restatement*: Bottom-line research-direction statement (U-1436, `cella:docs/files/mathematics_first_curvature_valuation_plan.md`)

### U-1489 · Informal statement of role-singular stratum behavior
When an active output-role chart fails — e.g. `a = f_D = 0` or `b = f_S = 0` — the failure is not merely division by zero. It is a role-singular stratum. Transported coupling channels diverge in a controlled way, the channel-inverse metric degenerates or develops component poles, and the curvature pole order is determined by the valuations of these objects. — *theorem-shaped conjectural brief*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

### U-1505 · Mathematics-first north star (engine statement)
$$
\boxed{
\text{derive the Kerr--Newman }3/4/\text{corner law from a local Lam\'e valuation machine, not from the full }R.
}
$$ — *one engine*

Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

### U-1508 · n=2 seed pole-order cases (candidate v0 table) · 🔧 shelf
generic simple role boundary:          pole order 3
reflection-fixed simple role boundary: pole order 4
transition locus (Davies/spinodal):    GTD order 2, DBP finite — *candidate theorem statement, v0; observed so far*

Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
- *restatement*: Bottom-line highest-value first proof target (U-1435, `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`)

### U-0850 · Register R15 — DBP curvature of cover divisors
R15 | DBP curvature of cover divisors | EXPLORATORY | One exact local-curvature case | Cross-program — *EXPLORATORY*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1536 · Rejected candidate: dimension-of-lost-Specht-module law
Do **not** say: `pole order = dimension of lost Specht module`. That is too simple and likely false. Reasons: 1. The known `3 → 4` shift is caused by reflection-fixed symmetry, not by a mere change in carrier dimension. 2. ... the Schwarzschild pole coefficient is governed by native-channel collapse while a transverse component pole cancels out of the leading coefficient. That is valuation geometry, not dimension counting. 3. The representation-theoretic carrier identifies the collapsing/isotropic component; it does not by itself compute the Brioschi numerator valuation. Better: `Pole exponent = valuation ledger + symmetry correction. Representation theory labels which component enters the ledger.` — *too simple and likely false*

Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
- *earlier-conjecture*: Rejected candidate law: pole order = Specht-module dimension (U-1535, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *restatement*: LEAD-2 anti-target (to be killed, not proved) (U-1812, `cella:archive/pre-canon/LEADS.md`)

### U-1539 · Role-singularity target statement (Executive instruction)
Carrier-stratum labels identify which role-channel component collapses or becomes unreadable; valuation geometry determines the curvature pole exponent. — *theorem-shaped conjectural brief*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

### U-1555 · Stronger conjectural form (m=1 and m>1) · 🔧 shelf
For simple role boundaries (`m = 1`): generic role boundary: `PoleOrder(R[g_DBP]) = 3`; reflection-fixed role boundary: `PoleOrder(R[g_DBP]) = 4`. For higher-order role derivative zeros (`m > 1`), test the provisional formulas: generic: `PoleOrder ≈ 2m + 1`; reflection-fixed: `PoleOrder ≈ 2m + 2`. These higher-`m` formulas are **not proven** and should be treated as conjectural until exact families are generated. — *not proven ... conjectural*

Source: `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
- *restatement*: Stronger conjectural form — simple role boundaries (m=1) (U-1556, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *restatement*: Provisional higher-order (m>1) pole-order formulas (U-1526, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)
- *restatement*: LEAD-2 staked killable pole-order claims (U-0398, `cella:archive/pre-canon/LEADS.md`)

### U-0641 · The legs test (cross-domain recurrence prediction for PFC/DBP)
if the same local laws recur across black-hole chemistry, cavity ensembles, ordinary thermodynamics, and non-thermodynamic implicit surfaces, DBP is a normal-form calculus, not a metric that worked once. — *The legs test*

Source: `cella:archive/pre-canon/LEADS.md`

### U-1568 · Tropical/Newton-polytope asymptotics (mature-theory boxed statement)
This would be the mature form of the theory:

$$
\boxed{
\text{scalar-curvature asymptotics become tropical/Newton-polytope data.}
}
$$ — *mature form of the theory*

Source: `cella:docs/files/mathematics_first_curvature_valuation_plan.md`

### U-1569 · Tropical/Newton-polytope character of scalar-curvature asymptotics
\boxed{\text{scalar-curvature asymptotics become tropical / Newton-polytope data.}}

Source: `cella:research/paper/Local_Curvature_Calculus_for_Inverse-Channel_Metrics.txt`


## Open Problems

### U-1914 · Off-diagonal role-rechart covariance of the curvature Laurent laws
The arbitrary-transverse diagonal-germ result does not prove full role-rechart covariance; an off-diagonal tensor pullback, divisor-unit law, curvature replay, and corner-incidence transport remain required. — *ACTIVE_PROOF*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/10_post8_universalization/LEAD7_VARIABLE_TRANSVERSE_WEIGHTED_JET_THEOREM_v1.0.md`
