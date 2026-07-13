# Inventory — Total-curvature integrals of quadric families

_34 consolidated items (1 duplicate/restated units folded in as cross-references). Companion to the [subject article](../subjects/curvature-integrals-quadrics.md)._

[← master inventory](../INVENTORY.md) · [subject article →](../subjects/curvature-integrals-quadrics.md)


## Theorems

### U-1857 · Geometric identification of I_primary with total curvature integral (0A.1) · 🔧 shelf
\boxed{ I_{\rm primary} =\int_{S_1}K_G\,dA =-2L(\Gamma_1^+). } \tag{0A.1}
Here \(S_1=\{D^2+DS+P^2=3\}\), and \(\Gamma_1^+\) is one component of the spherical link of its asymptotic cone. The proof supplies a global algebraic primitive, evaluates both cone ends, and then applies the exact link-to-Legendre reduction. Consequently, the primary kernel \(g_+\) is an end-to-end scalar evaluator for the original DBP curvature constant, not only for an independently supplied elliptic-period value. — *The surface-to-link close-off now proves*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-1827 · Keystone s=1 exact evaluation to I_primary (7A.3) · 🔧 shelf
Combining (7A.1) with the exact Legendre reduction of that link gives, at the
keystone \(s=1\),
\[
\boxed{
\int_{S_1}K_G\,dA
=-2^{7/4}\left[(3+2\sqrt2)\Pi(n_+;m_+)
-(2+2\sqrt2)K(m_+)\right]
=I_{\rm primary}.
}
\tag{7A.3}
\]
Thus the primary scalar curvature constant is now an input proved from the
original surface, rather than a numerically retrodicted period value. This
does not identify \(I_{\rm dual,CPV}\) with a real region or cycle of the DBP
surface.

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1837 · primary surface-to-link close-off · 🔧 shelf
\established. For $S_s=\{D^2+sDS+P^2=3\}$, $s\ne0$, let $\Gamma_s^+$ be either component of the spherical link of the
asymptotic cone. Then
\[
\int_{S_s}K_G\,dA=-2L(\Gamma_s^+).
\]
At $s=1$, exact Legendre reduction of $L(\Gamma_1^+)$ gives
\[
\int_{S_1}K_G\,dA
=-2^{7/4}\left[
(3+2\sqrt2)\Pi\!\left(\frac{4-3\sqrt2}{8};
\frac{2-\sqrt2}{4}\right)
-(2+2\sqrt2)K\!\left(\frac{2-\sqrt2}{4}\right)
\right]
=I_{\rm primary}.
\] — *Established*

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-1825 · Surface-to-link close-off (7A.1) · 🔧 shelf
The surface-to-link close-off proves
\[
\boxed{
\int_{S_s}K_G\,dA=-2L(\Gamma_s^+).
}
\tag{7A.1}
\]
The proof is algebraic and family-wide.

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`


## Theorems

### U-1878 · Surface-to-link identity closing the primary geometric interface · 🔧 shelf
"the surface-to-link theorem proves \\int_{S_1}K_G\\,dA=-2L(\\Gamma_1^+)=I_{\\rm primary}. The proof constructs a global algebraic primitive for K_GdA, evaluates its two cone-end limits, and identifies the resulting density with the spherical-link speed by an exact substitution. The established link-to-Legendre reduction then yields the primary formula in §1." — *PRIMARY GEOMETRIC INTERFACE (closed subsequently)*

> ⬆ supersedes U-1467

Source: `cella:research/derivations/DUAL_CONSTANT_CLOSEOFF.md`


## Theorems

### U-1842 · Theorem (0.1) — exact surface-to-link curvature identity · 🔧 shelf
\[ \boxed{\displaystyle \int_{S_s}K_G\,dA=-2L(\Gamma_s^+). } \tag{0.1} \] The factor two is the contribution of the two antipodal cone ends. The proof below is direct: it diagonalizes the quadric, constructs a global algebraic primitive for \(K_GdA\), evaluates that primitive at both ends, and identifies the resulting one-dimensional integral with the spherical-link length by an explicit substitution. No Cohn--Vossen, Gauss--Bonnet, or Booth reduction is used as a black box. — *Result / boxed theorem, direct proof (no black-box reductions)*

> ⬆ supersedes U-1467

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`


## Lemmas

### U-0918 · Compact-ellipsoid criterion for the canonical n=4 surface · 🔧 shelf
The canonical n=4 surface `F=Σy_i²+Σy_iy_j−c` is a COMPACT ELLIPSOID (`M=(I+J)/2` pos. def.), so exact ⟺ ∫=0. — *STAGE B CLOSED, 6/6 ×2*

Source: `cella:archive/pre-canon/LEADS.md`

### U-1184 · r=3 requires n≥4 (rank obstruction at n=3) · 🔧 shelf
**PROVEN r=3 needs n≥4** (`e_3(P Hc P)≡0` at n=3 by rank); r=3 density confirmed a real object at n=4. — *PROVEN*

Source: `cella:archive/pre-canon/LEADS.md`


## Corollarys

### U-1843 · Family-wide closed form (0.2) · 🔧 shelf
Combined with the independently established Legendre reduction of the link, (0.1) gives the family-wide closed form \[ \int_{S_s}K_G\,dA =-4g(s)\bigl[\Pi(n(s);A(s))-(1-C(s))K(A(s))\bigr], \tag{0.2} \] where, with \(r=\sqrt{1+s^2}\), \[ A(s)=\frac12-\frac1{2r},\qquad C(s)=\frac{r-1}{r+1},\qquad n(s)=\frac{A-C}{1-C},\qquad g(s)=2\sqrt{\frac{1-A}{C(1-C)}}. \tag{0.3} \] — *Result, proves (rather than merely retrodicting numerically) per section 6*

> ⬆ supersedes U-0618

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`

### U-1046 · Grid normalization convergence result · 🔧 shelf
the grid normalization makes ∫∫ κ_{r;p,q} dA converge for EVERY slot on the quadric (the global grid constants exist). — *stated result*

Source: `cella:archive/pre-canon/LEADS.md`

### U-1075 · K-2 closed family-wide (Φ₂ identity) · 🔧 shelf
Curve modulus proven `k²=A(s)`; **K-2 CLOSED family-wide** `Φ₂(j_reg(s),j_λ(s))≡0`. — *K-2 CLOSED*

Source: `cella:archive/pre-canon/LEADS.md`

### U-1121 · Naive n=(4−3r)/8 refutation stands
The earlier naive `n=(4−3r)/8` refutation stands (true n merely coincides at s=1). — *Kills K-1/K-4 clean*

Source: `cella:archive/pre-canon/LEADS.md`

### U-1160 · Polar-dual candidate refuted
polar-dual candidate REFUTED by discriminating test — *REFUTED*

Source: `cella:archive/pre-canon/LEADS.md`

### U-1844 · Primary DBP curvature constant at s=1 (0.4) · 🔧 shelf
At \(s=1\), (0.2) is the primary DBP curvature constant \[ I_{\rm primary} =-2^{7/4}\left[(3+2\sqrt2)\Pi\!\left(\frac{4-3\sqrt2}{8}; \frac{2-\sqrt2}{4}\right) -(2+2\sqrt2)K\!\left(\frac{2-\sqrt2}{4}\right)\right]. \tag{0.4} — *Result*

> ⬆ supersedes U-0672

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`


## Definitions

### U-1841 · Surface \(S_s\) and asymptotic-cone link \(\Gamma_s\) · 🔧 shelf
\[ S_s=\{(D,S,P)\in\mathbb R^3:D^2+sDS+P^2=3\},\qquad s\ne0, \] and let \(\Gamma_s^+\) be either component of the spherical link of its asymptotic cone, \[ \Gamma_s=\{D^2+sDS+P^2=0\}\cap S^2. \] Write \(L(\Gamma_s^+)\) for the length of one component. — *Result*

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`

### U-1824 · Surface family S_s and asymptotic-cone link Gamma_s^+ · 🔧 shelf
Let
\[
S_s=\{D^2+sDS+P^2=3\},\qquad s\ne0,
\]
and let \(\Gamma_s^+\) be one component of the spherical link of the
asymptotic cone \(D^2+sDS+P^2=0\).

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`


## Formulas

### U-1034 · Gauss-map proof formulas for the r=3 verdict · 🔧 shelf
Proof: Gauss map ⟹ `∫κ=∫_{S³}φ`, `φ=−(3−σ²)/(5−σ²)` (no cancellation), `∫_{S³}dΩ/(5−σ²)=π²(1−1/√5)`. — *Proof*

Source: `cella:archive/pre-canon/LEADS.md`
- *corollary-of*: Transcendence-type characterization of the r=3 constant (U-0751, `cella:archive/pre-canon/LEADS.md`)

### U-0354 · K_G = −12/q² derived formula · 🔧 shelf
K_G = −12/q² derived in-session — *derived in-session*

Source: `cella:archive/pre-canon/LEADS.md`

### U-0849 · r=2 channel exactness resolved (Stage B session 2) · 🔧 shelf
r=2 channel exactness RESOLVED — `kc=(P²/3)K_G=−4P²/q²`; machinery validated (K_G control primitive recovered); **normalization load-bearing** — σ-channel not exact, **grid channel EXACT** with explicit primitive (reproduces A5's "r=2 = end data" premise); `H°=Hc` offdiag confirmed (r=3 is the genuine channel question). — *RESOLVED, 4/4 ×2*

Source: `cella:archive/pre-canon/LEADS.md`

### U-0548 · r=2 explicit primitive η (Stage B session 1) · 🔧 shelf
r=2 explicit primitive exhibited & verified exact (`η=−N₃(N₁dN₂−N₂dN₁)/(N₁²+N₂²)`, Gauss-map pullback, `dη=K_G dA`; the owed Gauss–Bonnet 1-form + r=3 ansatz template) — *5/5 ×2*

Source: `cella:archive/pre-canon/LEADS.md`

### U-0748 · Total DBP curvature non-CM elliptic period value · 🔧 shelf
∫∫ K_G dA = -5.010490702660418...

Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`


## Constructions

### U-1826 · Global primitive eta (7A.2) · 🔧 shelf
After orthogonal diagonalization to
\(ax^2-by^2+z^2=3\), it exhibits the global primitive
\[
\eta=-\frac{2ab\,y}{\sqrt q\,(a^2x^2+z^2)}(x\,dz-z\,dx),
\qquad d\eta=K_G\,dA,
\tag{7A.2}
\]
and evaluates its two oriented end limits exactly. An explicit reciprocal
tangent substitution identifies each end integral with the length of one
spherical-link component.

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`


## Worked-Results

### U-1084 · Keystone reproduced symbolically · 🔧 shelf
Keystone reproduced symbolically (`n(1)=(4−3√2)/8`, weights 2^(7/4)(3+2√2),(2+2√2) — the certified Booth values, DERIVED). — *DERIVED*

Source: `cella:archive/pre-canon/LEADS.md`


## Predictions

### U-1038 · General-n (r=n−1) prediction √(n+1)
general-n (r=n−1) redo (aux formulas VOID; expect `√(n+1)`); r=3-fixed-n>4; prior-art sweep. — *Open follow-ups (paper-track)*

Source: `cella:archive/pre-canon/LEADS.md`


## Named-Constructions

### U-1834 · gauge transport identities · 🔧 shelf
For $\widetilde F=\mu F$ with $\mu(x)=1$ and $a=\nabla\log\mu(x)$,
\[
\widetilde g=g,\qquad
\widetilde H=H+ga^{\mathsf T}+ag^{\mathsf T},\qquad
P\widetilde HP=PHP.
\] — *(definitional setup, no status tag)*

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`


## Unit-Headers

### U-1840 · Header / scope statement · 🔧 shelf
**Scope:** the primary Gaussian-curvature constant for the shear family \(F_s=D^2+sDS+P^2-3\), with \(s\ne0\)  **Closes:** the Stage-A reduction \(\int_{S_s}K_G\,dA=-2L(\Gamma_s)\), previously supported only by independent numerical quadratures  **Does not claim:** a surface cycle or forbidden surface region for the Galois-dual constant — *closes*

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`


## Remarks

### U-1838 · primary and dual channel status (weighted residue, principal-value jump) · 🔧 shelf
The primary and dual channels now have different geometric status.  The
primary period is the proved total curvature of $S_1$.  For the explicitly
defined dual third-kind differential, the weighted residue is four and the
two oriented indentations differ from the principal value by $\pm4\pi i$,
hence from one another by $8\pi i$; its interpretation in the original DBP
realization still requires a new differential-and-cycle theorem. — *(remark, no status tag; dual geometric cycle explicitly left open)*

> ⬆ supersedes U-1708

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`


## Unit-1s

### U-1845 · Section 1 — Orthogonal diagonalization · 🔧 shelf
Put \[ r=\sqrt{1+s^2},\qquad a=\frac{1+r}{2},\qquad b=\frac{r-1}{2}. \tag{1.1} \] Then \(a,b>0\), \(a-b=1\), and \(ab=s^2/4\). The \((D,S)\)-block has eigenvalues \(a\) and \(-b\). An orthogonal change of coordinates therefore puts the surface in the form \[ S_s:\qquad ax^2-by^2+z^2=3. \tag{1.2} \] Orthogonal changes preserve both \(K_GdA\) and the spherical length of the asymptotic link, so it is enough to prove the theorem for (1.2). For reference, one may take an angle \(\varphi\) satisfying \[ \cos(2\varphi)=\frac1r,\qquad \sin(2\varphi)=\frac{s}{r}, \] and set \[ x=\cos\varphi\,D+\sin\varphi\,S,\ y=-\sin\varphi\,D+\cos\varphi\,S,\ z=P. \tag{1.3} — *proof step (reduction of theorem to diagonal form)*

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`


## Unit-2s

### U-1846 · Section 2 — Global parametrization and curvature form · 🔧 shelf
A global parametrization of (1.2) is \[ X(u,t)=\left( \sqrt{\frac3a}\cosh u\cos t, \sqrt{\frac3b}\sinh u, \sqrt3\cosh u\sin t \right), \tag{2.1} \] with \(u\in\mathbb R\) and \(t\in\mathbb R/2\pi\mathbb Z\). Define \[ p(t)=a\cos^2t+\sin^2t,\qquad \Delta(u,t)=p(t)\cosh^2u+b\sinh^2u. \tag{2.2} \] For \[ F=ax^2-by^2+z^2-3,\qquad q=\lVert\nabla F\rVert^2, \] the implicit-surface formula gives \[ K_G=\frac{\nabla F^{T}\operatorname{adj}(\operatorname{Hess}F)\nabla F}{q^2} =-\frac{48ab}{q^2} =-\frac{12s^2}{q^2}. \tag{2.3} \] Moreover, \[ q\circ X=12\Delta, \] and direct evaluation of \(X_u\times X_t\) yields \[ \boxed{\displaystyle X^*(K_GdA) =-\frac{\sqrt{ab}\cosh u}{\Delta(u,t)^{3/2}}\,du\wedge dt. } \tag{2.4} \] The right-hand side is \(O(e^{-2|u|})\), uniformly in \(t\), proving absolute convergence of the total-curvature integral. — *proof step; boxed pulled-back curvature form (2.4); "proving absolute convergence"*

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`


## Unit-3s

### U-1847 · Section 3 — A global algebraic primitive · 🔧 shelf
Since \[ \Delta=p+(p+b)\sinh^2u, \] define \[ \eta=A(u,t)\,dt, \qquad A(u,t)=-\frac{\sqrt{ab}\sinh u} {p(t)\sqrt{p(t)+(p(t)+b)\sinh^2u}}. \tag{3.1} \] The elementary identity \[ \frac{d}{du} \left[ \frac{\sinh u}{\sqrt{p+(p+b)\sinh^2u}} \right] =\frac{p\cosh u}{[p+(p+b)\sinh^2u]^{3/2}} \tag{3.2} \] immediately gives \[ \boxed{d\eta=K_GdA.} \tag{3.3} \] This primitive is global on the cylinder. In the eigenframe coordinates it is the algebraic one-form \[ \boxed{\displaystyle \eta=-\frac{2ab\,y}{\sqrt q\,(a^2x^2+z^2)}(x\,dz-z\,dx). } \tag{3.4} \] Indeed, \[ dt=\frac{\sqrt a\,(x\,dz-z\,dx)}{ax^2+z^2}, \] and substituting (2.1) into (3.4) gives (3.1). The denominator \(a^2x^2+z^2\) cannot vanish on (1.2), since \(x=z=0\) would imply \(-by^2=3\). Thus (3.4) has none of the pole-chart singularities of the standard spherical Gauss-map potential. — *proof step; two boxed results: primitive identity d(eta)=K_G dA (3.3) and global algebraic one-form (3.4); "none of the pole-chart singularities"*

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`


## Unit-4s

### U-1848 · Section 4 — Boundary evaluation at the two ends · 🔧 shelf
Let \[ S_U=X([-U,U]\times S^1). \] From (3.1), \[ \lim_{U\to\infty}A(U,t)=-f(t),\qquad \lim_{U\to\infty}A(-U,t)=+f(t), \tag{4.1} \] where \[ f(t)=\frac{\sqrt{ab}}{p(t)\sqrt{p(t)+b}}. \tag{4.2} \] The boundary orientation is \(+dt\) at \(u=U\) and \(-dt\) at \(u=-U\). Stokes' theorem and dominated convergence therefore give \[ \int_{S_s}K_G\,dA =\lim_{U\to\infty}\int_{\partial S_U}\eta =-2\int_0^{2\pi}f(t)\,dt. \tag{4.3} \] The two terms in (4.3) are the equal contributions of the two cone ends. — *proof step (Stokes' theorem + dominated convergence)*

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`


## Unit-5s

### U-1849 · Section 5 — Exact identification with the spherical-link length · 🔧 shelf
The positive component of the spherical link of \[ ax^2-by^2+z^2=0 \] is parametrized by \[ w(\theta)=\left(\frac{\cos\theta}{\sqrt a}, \frac1{\sqrt b},\sin\theta\right), \qquad \gamma(\theta)=\frac{w(\theta)}{\lVert w(\theta)\rVert}. \tag{5.1} \] A direct differentiation gives \[ \lVert\gamma'(\theta)\rVert =\frac{\sqrt{ab}\sqrt{p(\theta)+b}} {a+b\cos^2\theta+ab\sin^2\theta}. \tag{5.2} \] Both (4.2) and (5.2) have fourfold symmetry. On one quadrant set \[ \tan t=\sqrt{\frac{a+b}{1+b}}\cot\theta. \tag{5.3} \] Writing \(x=\tan\theta\) and \(y=\tan t=\sqrt{(a+b)/(1+b)}/x\), direct substitution gives \[ f(t)\,|dt|=\lVert\gamma'(\theta)\rVert\,d\theta. \tag{5.4} \] Consequently, \[ \int_0^{2\pi}f(t)\,dt =\int_0^{2\pi}\lVert\gamma'(\theta)\rVert\,d\theta =L(\Gamma_s^+). \tag{5.5} \] Combining (4.3) and (5.5) proves (0.1). — *proof step; "Combining (4.3) and (5.5) proves (0.1)"*

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`


## Unit-6s

### U-1850 · Section 6 — Period corollary and theorem-interface status · 🔧 shelf
The previously established spherical-link parametrization gives \[ L(\Gamma_s^+) =2g(s)\bigl[\Pi(n(s);A(s))-(1-C(s))K(A(s))\bigr]. \tag{6.1} \] Equations (0.1) and (6.1) prove (0.2), rather than merely retrodicting it numerically. At \(s=1\), \[ n(1)=\frac{4-3\sqrt2}{8},\qquad 4g(1)=2^{7/4}(3+2\sqrt2),\qquad 4g(1)(1-C(1))=2^{7/4}(2+2\sqrt2), \] so (0.4) follows. The primary scalar chain is therefore closed: \[ \text{DBP surface curvature} \longrightarrow \text{spherical-link length} \longrightarrow \text{third-kind elliptic period} \longrightarrow \text{Landen--trace formula}. \] This close-off does not identify the Galois-conjugate principal-value period with curvature over another real region or cycle of the original DBP surface. That dual geometric interpretation remains a separate problem. — *"prove (0.2), rather than merely retrodicting it numerically"; "does not identify" (explicit non-claim); "remains a separate problem"*

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`


## Unit-7s

### U-1851 · Section 7 — Audit consequences · 🔧 shelf
1. The former Stage-A label "empirical arc-length identity" is superseded by Theorem (0.1). 2. The earlier numerical comparisons at \(s\in\{1/2,1,2\}\) remain useful regression checks but are no longer proof-bearing. 3. The later Gauss-map primitive correctly established local exactness; (3.4) supplies a global end-adapted primitive and (4.1)--(5.5) supply the missing boundary calculation. 4. The family-wide \(K/\Pi\) expression is now unconditional. 5. No claim about a dual surface cycle is promoted by this result. — *superseded / no longer proof-bearing / correctly established local exactness / now unconditional / no claim promoted (source's own audit-status language)*

Source: `cella:research/derivations/DBP_SURFACE_TO_LINK_CLOSEOFF_v1.0.md`
