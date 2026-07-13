# Inventory — Three-channel curvature decomposition

_339 consolidated items (164 duplicate/restated units folded in as cross-references). Itemised, lookup-oriented companion to the [subject article](../subjects/three-channel-curvature-decomposition.md)._

[← master inventory](../INVENTORY.md) · [subject article →](../subjects/three-channel-curvature-decomposition.md)


## Theorems

### U-0001 · "If" direction: Essential dim < n → K = 0
Essential dimension < n means F can be expressed in fewer variables via affine substitution. The constraint surface is a generalised cylinder with translation symmetry along (n − d) directions. At least (n − d) principal curvatures vanish identically. The Gauss-Kronecker curvature (product of all principal curvatures) is therefore zero.

This is a theorem, not a conjecture. It follows from standard differential geometry of cylinders. — *EFFECTIVELY PROVEN*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

### U-1593 · bordered-minor channel reduction (thm:reduction) · 🔧 shelf
Fix the oriented shape operator \[ P=I-\frac{gg^{\mathsf T}}q,\qquad S=-\frac{PHP}{\sqrt q}. \] Then \[ \sigma_r(S) =\frac{\widehat{\mathcal C}_r(1,1)}{q^{(r+2)/2}} =\sum_{p+s=r}\kappa_{r;p,s}. \] If $V_r=\R^{r+1}$ is the ambient coefficient space and \[ \Sigma_r:V_r\to\R,\qquad (c_0,\ldots,c_r)\longmapsto\sum_jc_j, \] then \[ 0\longrightarrow\ker\Sigma_r \longrightarrow V_r \mathop{\longrightarrow}^{\Sigma_r}\R \longrightarrow0 \] is exact. A geometrically realizable channel vector lies in the affine hyperplane over the reduced elementary extrinsic curvature $\sigma_r$.

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
- *restatement*: Normalized channel curvatures \(\kappa_{r;p,q}\) (U-0450, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Canonical elementary curvature invariant \(\sigma_r\) (U-0040, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Normalized channel curvatures and canonical elementary curvature invariant (U-0451, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`)
- *restatement*: σ_r(S) from E_r(1,1) (U-0709, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Channel pieces σ_{r;p,q} (U-0058, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: σ_r(S) as sum of channels (U-0708, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Channel vector \(C_r\) (U-0060, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Canonical reduction map \(\Sigma\) (U-0043, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Invariant quotient \(C_r/\ker\Sigma\cong\sigma_r\) (U-0345, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Canonical invariant reduction exact sequence (U-0042, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Channel account = canonical invariant + zero-sum gauge residue (U-0051, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Reduction map Σ and ker Σ (U-0557, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`)
- *restatement*: Canonical invariant reduction (short exact sequence) (U-0041, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`)
- *restatement*: Abstract reduction law (channel exact sequence) (U-0007, `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`)

### U-0142 · D-6 — Interaction Curvature Vanishes on Explicit Surfaces (main statement) · 🔧 shelf
For any explicit constraint surface F = x_n − f(x₁, ..., x_{n-1}), the interaction curvature κ_int = 0 identically. — *PROVEN — Tier 1*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`
- *restatement*: Part 1 — κ_int vanishing (D-6) (U-0477, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`)
- *restatement*: Explicit-surface interaction curvature vanishing (U-1007, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`)
- *corollary-of*: All time-series data is Monge (U-0013, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`)
- *restatement*: Hessian structure argument (proof) (U-0302, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`)
- *restatement*: Hessian structure for explicit surfaces F = z − f(x,y) (U-1049, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`)
- *restatement*: Clean two-way decomposition (U-0086, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`)

### U-0198 · Exactness is a rational-metric property, not a flat one · 🔧 shelf
`K_G = det(II)/det(I)` in a **rational tangent frame** stays in ℚ for **any rational metric** — `ḡ ≠ I` gives `K_G = −9/169` (exact, ≠ Euclidean −3/49). The **ambient** curvature of a genuinely curved rational metric is exact-ℚ too: `ds² = dx² + (1+x²/2)² dy²` → `K = −2/3`, **no √ anywhere**. Reason: curvature is a *rational* function of `(g, ∂g, ∂²g)` — Christoffels and Riemann never introduce a root. The √ enters **only** via orthonormalisation (the vielbein, a √ of ḡ) and the odd-order normalisation. — *[PROVEN + MEASURED]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0237 · Floor 1 — Mean Curvature Decomposition · 🔧 shelf
The mean curvature H of an implicit constraint surface decomposes exactly as:

    H = H_c + H_s     (no interaction term)

where:

    H_c = −g^T H_c g / (2|g|³)
    H_s = (|g|² tr(H_s) − g^T H_s g) / (2|g|³) — *PROVEN — Tier 1 (independently audited)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`
- *restatement*: H_c (coupling mean-curvature term) (U-0294, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`)
- *restatement*: H_s (self mean-curvature term) (U-0295, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`)
- *restatement*: Load-Bearing Claim (no interaction term / linear vs. quadratic contrast with Floor 2) (U-0403, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`)
- *restatement*: Numerical Verification (Canonical Surface) (U-0455, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`)
- *restatement*: Floor 1 — mean curvature decomposition (U-0238, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`)
- *restatement*: Channelized coupling trace τ_c (U-0064, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Channelized self trace τ_s (U-0065, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: trS = τ_c+τ_s (U-0664, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Averaged mean curvature H_mean (U-0018, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Exact rational densities for r=1 (U-0192, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)

### U-0269 · Gauss equation and the tensor-level channel split · 🔧 shelf
For `Σᵐ ⊂ (Mᵐ⁺¹, ḡ)`, unit normal ν, shape operator S, ambient curvature R̄:
R^Σ = R̄ᵀ + S∧S,    (S∧S)(X,Y,Z,W) = ⟨SX,Z⟩⟨SY,W⟩ − ⟨SX,W⟩⟨SY,Z⟩.
`S∧S` (Kulkarni–Nomizu) is **bilinear in S**, so `S = S_c + S_s` lifts to a three-channel split of the entire extrinsic curvature **tensor**:
S∧S = R_cc + R_int + R_ss,    R_cc = S_c∧S_c,  R_ss = S_s∧S_s,  R_int = S_c∧S_s + S_s∧S_c.
The reduction is therefore **not scalar-confined** — it is a (0,4)-tensor statement whose contractions give the scalar channels. Holds on all 81 tangent 4-tuples of a dim-3 hypersurface; a sample sectional curvature equals `κ_c+κ_int+κ_s` exactly. — *[PROVEN + MEASURED]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0507 · Part VIII — Parity law · 🔧 shelf
```
σ_even ∈ ℚ ,   σ_odd ∈ ℚ(√q)      (= Lovelock parity)
```
The even scalar curvature is rational; the mean-curvature / odd orders carry one factor `√q` (the unit normal). It is the `q^((r+2)/2)` normalization, not a deep arithmetic fact; invisible to the squared anisotropy invariant `A_c^(r)` (rational at every order). Two *distinct* by-r parities exist: this **field parity** (CALC-15) and Campaign H's **O-parity** (degree-r in the carrier O — the injectivity-load-bearing one, CALC-17). `[proven]` (`DBP_Curvature_Role_Reduction.md` §4). Discharges anisotropy §8. — *[proven]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- *restatement*: Parity law (U-0473, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`)
- *restatement*: Exactness parity law (U-0199, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *corollary-of*: Parity law consequences (n=3, n=4, Cella bridge, Lovelock connection) (U-0474, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`)
- *restatement*: Parity law / exact number tower (U-0760, `cella:archive/pre-canon/LEVER_AUDIT.md`)

### U-0605 · Shape-operator grounding of σ_r; completeness of {σ_r} · 🔧 shelf
The σ_r are not an ad-hoc construction: **σ_r is the r-th elementary symmetric function of the shape operator S's eigenvalues** (the principal curvatures). Equivalently `Ĉ_r(1,1) = (−1)^{r+1} Σ_{|I|=r+1} det(bordered H_I)` is the standard bordered-minor expression for the r-th Gauss–Kronecker curvature numerator.
This is *why* `{σ_1, …, σ_{n−1}}` is the **complete set of scalar curvature invariants**: any role-invariant scalar of the curvature 2-jet is a function of S's spectrum, and the elementary symmetric functions generate all symmetric functions of the principal curvatures. A statement like "σ_r is *the* intrinsic invariant" is true per-rung; **completeness is the whole tower.**

> Scope caveat: `{σ_r}` exhausts the *scalar* invariants. The shape operator also carries the orientation of its principal directions, which is **not** a scalar and not captured by `{σ_r}`. Whether the channel vector secretly encodes that orientation is upgrade lead **L1**. — *[ANALYTIC]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0629 · Symmetric Polynomial Hierarchy (k-th elementary symmetric polynomial decomposition) · 🔧 shelf
The k-th elementary symmetric polynomial of the shape operator eigenvalues decomposes into k+1 terms of definite coupling-self order via the mixed discriminant expansion:

    e_k = e_k(Ŝ_c) + Σ_{p+q=k, p≥1, q≥1} D_{(p,q)}(Ŝ_c, Ŝ_s) + e_k(Ŝ_s) — *DERIVED, AWAITING n-VARIABLE VALIDATION — Tier 2; Theorem (in waiting)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

### U-0638 · The ambient does not channelise — proven boundary (KC8) · 🔧 shelf
A **bilinear** channelisation of the ambient curvature R̄ does **not** exist, for an exact reason: R̄ is **nonlinear** in the metric (`Γ ~ ḡ⁻¹∂ḡ`, `R̄ ~ ∂Γ + ΓΓ`), whereas the channel scheme works *because* `S∧S` is bilinear in S. A nonlinear object has no linear self/coupling/interaction partition. This is a derived wall, not a hedge.

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- *restatement*: F6: the ambient curvature obstruction is a proven bounded wall (U-0220, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)
- *restatement*: Frontier item F6 — ambient-curvature wall, proven bounded but never walked along (U-0243, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)

### U-0647 · Theorem 4 — Gradient Irreducibility
The gradient components g_i enter κ_c as free variables. A perturbation that changes g while holding H_c fixed generically changes κ_c. — *PROVEN — Tier 1*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T4_Gradient_Irreducibility/Gradient_Irreducibility.md`
- *restatement*: Gradient irreducibility theorem (U-0286, `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`)

### U-0648 · Theorem 5 — Bilinear Coupling Graph Correspondence (n = 3) · 🔧 shelf
For constraint surfaces where H_s = 0 everywhere (purely bilinear coupling): (a) K_G = κ_c everywhere on the surface. (b) κ_c = 0 at generic points iff the coupling polynomial factors. (c) Factorability is equivalent to the coupling graph having open topology. Therefore: K_G = 0 iff the coupling graph is open. Graph closure is necessary and sufficient for nonzero Gaussian curvature in bilinear systems. — *PROVEN*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`
- *restatement*: Coupling graph correspondence (bilinear, n=3) (U-0116, `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`)
- *restatement*: Empirical Demonstration (graph-closure progression) (U-0173, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`)


## Propositions

### U-0089 · Compact exact classifier for rational quadratic implicit surfaces · 🔧 shelf
All channels follow from \Delta_c=2\|\nu\|^2-(\mathbf1\cdot\nu)^2, \qquad \Delta_s=\frac12\|w\|^2-\frac12(\mathbf1\cdot w)^2, \qquad \Delta_m=2\nu\cdot w. This is a compact exact classifier for every rational quadratic implicit surface in three variables.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0126 · Coupling-structural / value-symmetric complementarity · 🔧 shelf
The coupling-structural and value-symmetric classes are complementary: a function is coupling-structural if and only if it is not value-symmetric.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

### U-0135 · Curved-ambient extension (Gauss equation channel split) · 🔧 shelf
The channel reduction extends to a curved ambient space through the Gauss equation, which reads schematically
\[
R^\Sigma=\overline R^{\,T}+S\wedge S,
\]
where $R^\Sigma$ is the intrinsic curvature of the role surface, $\overline R^{\,T}$ is the tangential part of the ambient background curvature, and the extrinsic term is quadratic in the shape operator $S$. Applying the DBP split to the shape operator, $S=S_c+S_s$, the wedge is bilinear, so
\[
S\wedge S=S_c\wedge S_c+\bigl(S_c\wedge S_s+S_s\wedge S_c\bigr)+S_s\wedge S_s
=R_{cc}+R_{\mathrm{int}}+R_{ss}:
\]
the extrinsic contribution channelises into pure-coupling, interaction, and pure-self parts exactly as in the flat case. Hence
\[
\text{intrinsic invariant}=\text{ambient input}+\text{extrinsic DBP-channel account}. 
\]
The ambient term $\overline R^{\,T}$ is \emph{not} forced into the same self/coupling split, and this is a boundary of the construction with a named cause rather than a gap in it: the extrinsic term is a bilinear function of the shape operator and therefore splits along the role frame, whereas the ambient curvature is not a bilinear function of the same role data, so no channel split is available for it unless the application supplies a separate role frame for the ambient geometry itself. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

### U-0140 · D-13 (Coordinate Dependence — OE-5 CONFIRMED) · 🔧 shelf
**D-13 (Coordinate Dependence — OE-5 CONFIRMED):** 30° rotation on the mixed surface x² + xy + z² − 3 changed the coupling ratio from 0.333 to 0.622 (+87% κ_c magnitude, +465% κ_s magnitude). The sum K_G preserved to 0.001%. — *OE-5 CONFIRMED*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`
- *restatement*: MR-2d (Rotation) (U-0421, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`)

### U-0141 · D-14 (Scale Invariance) · 🔧 shelf
**D-14 (Scale Invariance):** Under uniform scaling by λ, every component scales by exactly 1/λ². All ratios preserved exactly. Tested on saddle (λ=2), mixed surface (λ=2), and paraboloid (λ=2). — *Tier 1, PROVEN (empirically characterised)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`
- *restatement*: MR-3d (Scaling) (U-0422, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`)

### U-0182 · Equivalence-class membership, not privileged projection
Theorem~\ref{thm:main} characterises \emph{which} scalar functions are $\T$-invariant --- those factoring through $K$, with the value-symmetric functions as the complementary residual. It does \emph{not} single out a privileged representative or projection within a class. Every candidate scalar projection of a typed geometric object --- maximum over the unit sphere, contraction along $\nabla K_{G,\mathrm{tangent}}$, principal-direction contraction, gradient-axis contraction --- factors through $K$ and is equally $\T$-invariant. The theorem is silent on which to designate ``primary''; any reading that it resolves that choice overreaches its scope.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

### U-0183 · Equivalent external formulation of coupling-structural
Definition~\ref{def:coupling-structural} is equivalent to: $\varphi$ is coupling-structural if and only if there exist two couplings $\oplus_1$, $\oplus_2$ and values $a$, $b$ with $a \oplus_1 b = a \oplus_2 b$ such that $\varphi(a, b, a \oplus_1 b;\; \oplus_1) \neq \varphi(a, b, a \oplus_2 b;\; \oplus_2)$. The equivalence is immediate: a function of the multiset $\{D,S,P\}$ does not reference $\oplus$ and therefore assigns the same value regardless of which coupling produced the triple. Conversely, a function that is not expressible from the multiset alone must depend on coupling structure, which different couplings can realise differently at the same values.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

### U-0186 · Exact invariance of K_G under output perturbation (Class 1 structure) · 🔧 shelf
In the MZI constraint F(r, θ, T) = T − 4r(1−r)sin²(θ/2), the measured output T enters linearly. It is the Class 1 passenger in the coupling class taxonomy of the second parent application. The following second partial derivatives vanish identically: ∂²F/∂T² = 0, ∂²F/∂T∂r = 0, ∂²F/∂T∂θ = 0. Because K_G is computed entirely from second partial derivatives of F (via the bordered Hessian), and all second derivatives involving T vanish, K_G is exactly invariant under perturbations of T.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`
- *restatement*: Informal Claim 4: exact invariance under output perturbation (U-0328, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)

### U-0195 · Exact-Q density object for n=4 K_GK · 🔧 shelf
Because n=4 has q^{5/2} in the denominator, the exact-\mathbb Q object is the density \widehat K_{p,q}=[t^pu^q]\mathcal K(t,u).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0211 · Exhaustive disjoint grouping of expansion into Δ_c, Δ_s, Δ_m · 🔧 shelf
Pure coupling terms (only off-diagonal Hessian entries H₁₂,H₁₃,H₂₃):
H₂₃²g₁² + H₁₃²g₂² + H₁₂²g₃²
− 2H₁₃H₂₃g₁g₂ − 2H₁₂H₂₃g₁g₃ − 2H₁₂H₁₃g₂g₃
This is `Δ_c`.

Pure self terms (only diagonal Hessian entries H₁₁,H₂₂,H₃₃):
−H₂₂H₃₃g₁² − H₁₁H₃₃g₂² − H₁₁H₂₂g₃²
This is `Δ_s`.

Mixed interaction terms (one coupling entry and one self entry):
2H₁₂H₃₃g₁g₂ + 2H₁₃H₂₂g₁g₃ + 2H₁₁H₂₃g₂g₃
This is `Δ_m`.

The partition is exhaustive and disjoint. No term is omitted and no term is counted twice.

Because `K_G = −det(H_b)/q²`, the sign of each channel is the negative of the sign of its determinant component. — *exhaustive and disjoint*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-1051 · Homogeneous-degree Euler identities for E1,E2,E3 · 🔧 shelf
If `f` is homogeneous of degree `r`, then on the graph `z=f(x,y)`: \[ \mathcal E_1=(1-r)z, \] \[ \mathcal E_2=-r(r-1)z, \] \[ \mathcal E_3=-r(r-1)(r-2)z. \]

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0475 · Parity law extended to the ambient · 🔧 shelf
> **Parity law, extended to the ambient:** even-order curvature — intrinsic *and* ambient — lies in ℚ for a rational metric; the √q sector is exactly the odd-order, extrinsic-only part. And the Gauss–Lovelock tower uses **only even** σ_{2j} — because Riemann ~ S∧S carries *two* shape factors, every intrinsic scalar carries an even number of S-factors. **The §4 parity law IS the Lovelock parity.** — *[ANALYTIC + MEASURED]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0476 · Parity of channel-word trace
This avoids choosing a tangent basis. For even k, the trace is rational for rational g,H. For odd k, it lives in \mathbb Q/\sqrt q unless density-scaled.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0484 · Part III — pure-self channels are shape-blind, coupling channels carry the shape
Pure-self channels `κ_{r;0,r}` are genuinely shape-blind (built from diagonal only); coupling channels `p≥1` carry the shape. CALC-26. — *(unlabeled in bullet; carried under CALC-26)*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

### U-0486 · Part III — single scalar aliases the shape at every n
A *single* scalar (`j`, `K_G`, one channel) aliases the shape at every n; the full `σ_r` spectrum resolves it iff n≤4. The `j=128` aliasing triple aliased because one scalar can't resolve even the 2-dim n=4 shape. — *(carried from CALC-26/27, [proven] context)*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- *restatement*: Single-scalar aliasing at every n (U-0611, `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`)

### U-1180 · Proposition (Universal Singularity Structure) · 🔧 shelf
Let p be a regular compatibility point and q = (p, 0) ∈ Rⁿ⁺¹.

**(i)** q is a singular point of M: ∇F_joint(q) = 0.

**(ii)** The Hessian H = ∇²F_joint(q) has block structure:
```
H = [ 2 JᵀJ    0  ]
    [   0      -2  ]
```

**(iii)** H has rank k+1, nullity n−k, and signature: k positive eigenvalues (from singular values of J), 1 negative eigenvalue (= −2, the X-direction), (n−k) zero eigenvalues (kernel of JᵀJ).

**(iv)** Local geometry near q is a cone: −u₀² + σ₁²v₁² + σ₂²v₂² + ... + σₖ²vₖ² = 0, with ellipsoidal cross-section axes ∝ 1/σᵢ, extruded along (n−k) null directions.

**(v)** The negative eigenvalue is exactly −2, independent of Fᵢ, n, k, or p.

Proof sketch: (i) ∂F_joint/∂xⱼ = 2 Σᵢ Fᵢ · ∂Fᵢ/∂xⱼ and ∂F_joint/∂X = −2X. At q, all Fᵢ = 0 and X = 0, so gradient vanishes. (ii) ∂²F_joint/∂xⱼ∂xₗ = 2 Σᵢ [(∂Fᵢ/∂xⱼ)(∂Fᵢ/∂xₗ) + Fᵢ · ∂²Fᵢ/∂xⱼ∂xₗ]. At q, Fᵢ = 0, so H_spatial = 2JᵀJ. Cross terms ∂²/∂xⱼ∂X = 0. ∂²/∂X² = −2. (iii) JᵀJ has rank k (since J has rank k). Full H has k positive + 1 negative + (n−k) zero eigenvalues. Rank = k+1. (iv) Direct from quadratic form of H in principal coordinates. (v) ∂²(ΣFᵢ² − X²)/∂X² = −2 universally. — *provisional result awaiting independent verification*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0630 · Symmetry-derived K_G = 0 signature of the 50:50 beam splitter · 🔧 shelf
At r = 0.5 exactly, the following conditions hold: (i) The gradient component ∂F/∂r = −4(1−2r) · sin²(θ/2) vanishes because 1−2r = 0. The constraint surface becomes locally cylindrical in the r-direction. (ii) The bordered Hessian determinant vanishes in the r-dependent sector, yielding K_G = 0. (iii) For any r ≠ 0.5, the derivative 4(1−2r) ≠ 0, the gradient acquires an r-component, and K_G ≠ 0. Therefore K_G = 0 is the unique geometric signature of a perfect 50:50 beam splitter. The magnitude of the curvature is proportional to |r − 0.5|², forming a parabolic calibration curve that encodes both the presence and severity of splitting ratio error.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`
- *restatement*: Healthy baseline and detection threshold definition (U-0298, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)
- *restatement*: Informal Claim 3: symmetry-derived healthy baseline (U-0326, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)


## Lemmas

### U-0157 · det₂ additivity/interaction expansion · 🔧 shelf
det₂(A+B) = det₂(A) + det₂(B) + tr(A)tr(B) − tr(AB) — *shape-operator equivalence*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0549 · rank(H_c) ≥ 2 Lemma · 🔧 shelf
For any nonzero symmetric matrix M ∈ Sym(n, ℝ) with zero diagonal entries (M_ii = 0 for all i), the rank of M is at least 2. — *PROVEN*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`

### U-0599 · Session gauge lemma (Ê_r translation invariance) · 🔧 shelf
Session gauge lemma banked: `Ê_r(H+gbᵀ+bgᵀ)=Ê_r(H)` all r `[PROVEN, row/col reduction]`. — *[PROVEN, row/col reduction]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`


## Corollarys

### U-0926 · Corollary 1 — Cone Aspect Ratio = Condition Number · 🔧 shelf
**Corollary 1 — Cone Aspect Ratio = Condition Number:**
AR = σ_max(J) / σ_min(J). Well-conditioned compatibility → round cone. Ill-conditioned → needle-like cone.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0930 · Corollary 2 — Null Axis = Family Symmetry · 🔧 shelf
**Corollary 2 — Null Axis = Family Symmetry:**
If the compatibility conditions admit a one-parameter family γ(t), then γ'(0) lies in ker(J) and therefore in the null space of H. The null axis is the geometric shadow of the solution family's continuous symmetry.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0105 · Corollary 3 — Coupling Graph at Vertex · 🔧 shelf
**Corollary 3 — Coupling Graph at Vertex:**
(2JᵀJ)_{jl} = 2 Σᵢ (∂Fᵢ/∂xⱼ)(∂Fᵢ/∂xₗ). Edge (j,l) present iff some constraint Fᵢ has gradient with nonzero components in both xⱼ and xₗ directions. The coupling graph is the union of gradient support graphs.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0123 · Coupling-confinement first engages at n = 4 (Structural Consequence 2) · 🔧 shelf
Coupling-confinement first engages at n = 4. At n = 4, Floor 3 exists (k = 3). If rank(H_c) = 2, then e₃(Ŝ_c) = 0 — coupling curvature vanishes on the top floor. — *PROVEN (stated as Structural Consequence of the proven lemma)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`

### U-0124 · Coupling-confinement untestable at n = 3 (Structural Consequence 1) · 🔧 shelf
Coupling-confinement is untestable at n = 3. The confinement theorem says e_k(Ŝ_c) = 0 for k > rank(H_c). At n = 3, the only floor is Floor 2 (k = 2). Since rank(H_c) ≥ 2, the confinement bound never engages — coupling curvature is always allowed on Floor 2. — *PROVEN (stated as Structural Consequence of the proven lemma)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`

### U-0175 · Enables Two Lights
Enables Two Lights: The projection-based computation method relies on D-6 to guarantee the decomposition remains clean after variable elimination via the implicit function theorem. — *PROVEN — Tier 1*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`

### U-0210 · Exhaustive decomposition · 🔧 shelf
Every $\T$-invariant function $\varphi$ decomposes uniquely as $\varphi = \varphi_K + \varphi_{\mathrm{sym}}$, where $\varphi_K$ factors through $K$ (coupling-structural component) and $\varphi_{\mathrm{sym}}$ factors through the elementary symmetric polynomials $e_1, e_2, e_3$ (value-symmetric component). There is no third category.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

### U-1641 · gauge-channel transport (cor:gauge) · 🔧 shelf
The oriented shape operator and every $\sigma_r$ are fixed, while \[ C_r(\widetilde F)-C_r(F)\in\ker\Sigma_r. \] For $n=3,r=2$ this is \[ \delta\kc+\delta\kint+\delta\ks=0. \]

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
- *restatement*: Tangent projector kills gauge shift (U-0634, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Invariance of \(\sigma_r\) under gauge; channel shift lies in \(\ker\Sigma\) (U-0341, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Gauge invariance of shape operator and σ_r; channel account shift in ker Σ (U-0253, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`)
- *restatement*: Gauge invariance of total curvature (PGP=0) (U-0254, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Gauge transport of channel triple (U-0260, `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`)
- *special-case*: Invariance of total K_G under gauge (U-0342, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: Consequences of the gauge law (U-0096, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: K_G invariance vs channel allocation (general principle) (U-0358, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: Zero-sum channel redistribution, n=3,r=2 (U-0690, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Channel triple moves in an affine plane (U-0059, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)

### U-0306 · HVP Tests 2.4/2.5 invalidity (Structural Consequence 3)
HVP Tests 2.4 and 2.5 are mathematically invalid as originally written (they assumed rank(H_c) = 1 was possible). Flagged for revision. — *PROVEN (stated as Structural Consequence of the proven lemma); flagged for revision*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`

### U-0836 · Local degree recovery r=E2/E1 · 🔧 shelf
If `r\neq 1`, then the degree is locally recoverable by \[ r={\mathcal E_2\over \mathcal E_1}. \]

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0478 · Part 2 — sign constraint on κ_c and κ_s · 🔧 shelf
**Part 2 (Corollary of Monge formula):** κ_c and κ_s cannot both be positive. Specifically: ... Since κ_c ≤ 0 always on a Monge patch, κ_c and κ_s cannot both be positive. — *Corollary of Monge formula*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

### U-0556 · Recovery of Theorem 5 (bilinear n=3 special case)
For bilinear forms in three variables, essential dimension < 3 is equivalent to factorability. Theorem 5 is the special case of the (corrected) conjecture where ruled surfaces don't arise (bilinear forms with closed graph are irreducible and non-ruled). — *Recovery of Theorem 5*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`
- *restatement*: Relationship to Essential Dimension (Theorem 5 as special case) (U-0565, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`)

### U-0610 · Single-edge coupling corollary (n=3) · 🔧 shelf
Weighted coupling-edge vector `ν = (g₁H₂₃, g₂H₁₃, g₃H₁₂)`. Then
Δ_c = νᵀ(2I − 𝟙𝟙ᵀ)ν      — a Lorentzian quadratic form, signature (2,1).
For a single-axis gauge `a = t·e_i`, with `{i,j,k} = {1,2,3}`:
δκ_c(t·e_i) = 4t · g₁g₂g₃ · H_jk / q²        (H_jk = the coupling edge opposite vertex i)
⟹  t·e_i pins κ_c  ⟺  H_jk = 0.      [PROVEN + MEASURED, 200 surfaces × 3 axes]
When the opposite edge vanishes, the displacement lies on the κ_c-null ray `(0,1,−1)` of `ker Σ`; geometrically, the endpoint gauges of the active edge move ν along **null directions** of the Lorentzian form. `∏g = e₃` of the projective normal, so κ_c also goes rigid on the normal-coordinate boundary. — *[PROVEN + MEASURED, 200 surfaces × 3 axes]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- *restatement*: Weighted coupling-edge vector \(\nu\), n=3 (U-0686, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Lorentzian quadratic form for pure coupling channel \(\Delta_c\) (U-0409, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Coupling edge vector nu (U-0114, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: Coupling-channel edge-vector lemma (U-0121, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: Coupling vector ν (U-0119, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Δ_c in phase-space coordinates (U-0693, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Lorentzian classification of pure coupling metric (U-0408, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Single-axis gauge shift of \(\kappa_c\) (U-0608, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Single-axis pinning criterion for \(\kappa_c\) (U-0609, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Endpoint vs opposite-vertex gauge principle for the keystone (U-0176, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: General single-edge lemma: endpoint gauges preserve kappa_c (U-0278, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: General single-edge lemma: setup (U-0279, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: Opposite-vertex gauge shift of Delta_c (U-0462, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: Opposite-vertex gauge shift of kappa_c (U-0463, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)

### U-0661 · Total pure-gauge determinant vanishes · 🔧 shelf
Thus \Delta_c+ \Delta_s+ \Delta_m=0,

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-1279 · Vanishing mixed holonomy terms for separable charts
For separable charts, all mixed terms vanish.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`


## Definitions

### U-0874 · AF gap metric Δ_AF · 🔧 shelf
The AF gap metric Δ_AF = κ_int² − 4κ_cκ_s measures distance from AF saturation. — *OBSERVED PATTERN — Tier 3 / Hypothesis with partial evidence*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md`

### U-0023 · Bordered Hessian · 🔧 shelf
H_b = [ 0   g₁   g₂   g₃
        g₁  H₁₁ H₁₂ H₁₃
        g₂  H₁₂ H₂₂ H₂₃
        g₃  H₁₃ H₂₃ H₃₃ ] — *signed scalar reference*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0039 · Canonical channel definition: determinant partition · 🔧 shelf
Expand `det(H_b)` and partition the monomials by whether they contain only coupling Hessian entries, only self Hessian entries, or both.

The expansion decomposes exactly as:

det(H_b) = Δ_c + Δ_s + Δ_m — *canonical implementation form*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0052 · Channel barycentric coordinates R_c,R_s,R_int · 🔧 shelf
When K_G\ne0, define the normalized channel barycentric coordinates R_c=\frac{\kappa_c}{K_G}, \qquad R_s=\frac{\kappa_s}{K_G}, \qquad R_{int}=\frac{\kappa_{int}}{K_G}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0088 · Closure Tuple · 🔧 shelf
The recursive self-audit produces a closure tuple: (K_G^0, K_G^1, n*, K_Ginfinity) where: - K_G^0 is the primary (Level 0) Gaussian curvature; - K_G^1 is the meta-level (Level 1) Gaussian curvature; - n* is the closure depth (number of iterations to convergence); - K_Ginfinity is the fixed-point curvature value at convergence. This closure tuple provides a complete characterisation of the coupling at all levels of diagnostic self-examination. Two couplings with identical closure tuples are diagnostically equivalent at every level.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0919 · Compatibility point · 🔧 shelf
A **compatibility point** is a point p where all k conditions vanish simultaneously: F₁(p) = F₂(p) = ... = Fₖ(p) = 0.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0098 · Constraint Surface · 🔧 shelf
Given the coupling equation F(D, S, P) = 0, the set of all (D, S, P) triples satisfying this equation defines a two-dimensional surface (the constraint surface) embedded in three-dimensional variable space. This surface encodes the complete coupling relationship between the three components.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0133 · Curvature density σ̂_{r;p,q} · 🔧 shelf
the universally exact object is the curvature density \widehat\sigma_{r;p,q}:=[t^pu^q]\mathcal E_r(t,u)\in\mathbb Q. For Cella, this matters: in odd curvature order, exact-\mathbb Q closure belongs to the density unless the account is extended to \mathbb Q(\sqrt q) or the point has square gradient norm.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0160 · Diagnostic Interpretation of K_G, coupling complexity class, and isotropy ratio · 🔧 shelf
(a) Gaussian curvature K_G: - K_G near zero: nearly flat constraint surface, indicating quasi-linear coupling consistent with normal operation in many systems; - K_G large and positive: bowl-shaped geometry, indicating strongly convergent coupling; - K_G large and negative: saddle geometry, indicating the coupling curves in opposite directions along different axes -- a structurally significant operating point such as a critical point, phase transition, or regime boundary; - Progressive changes in K_G over time: indicate changes in coupling geometry that may precede acute faults. (b) Coupling complexity classification: - Class 1: the determinant of the Hessian matrix H_F equals zero, indicating at least one component enters the coupling linearly (a "linear passenger"); - Class 2: the determinant of H_F is nonzero, indicating all three components enter the coupling nonlinearly. (c) Isotropy ratio R: - R near zero with high K_G: all components equally involved in a strongly nonlinear coupling; - R near one: identifies which component is the linear passenger, guiding diagnostic interpretation.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`
- *restatement*: Claim 8 (U-0083, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`)

### U-0170 · Electrical invariant set I · 🔧 shelf
In electrical systems, the invariant set I includes: real power (P = V I cos θ), energy (∫P dt), phase relationship (θ = arg(Z)), and the well-posedness condition itself (0 < |Z| < ∞).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0172 · Elementary symmetric curvatures σ_r(S) · 🔧 shelf
Let \sigma_r(S) denote the r-th elementary symmetric curvature of the shape operator S, for 1\le r\le m: \det(I+zS)=\sum_{r=0}^{m} z^r\sigma_r(S), \qquad \sigma_0=1. Here \sigma_1=\operatorname{tr}S, \sigma_2 is the second elementary curvature, and \sigma_m is Gaussian-Kronecker curvature.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0986 · Essential dimension · 🔧 shelf
The essential dimension of the constraint polynomial — the minimum number of independent linear combinations of variables needed to express it. — *the true invariant*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

### U-0989 · Euler tensor contractions E1,E2,E3 · 🔧 shelf
\mathcal E_1=z-xf_x-yf_y, \mathcal E_2=-\left(x^2f_{xx}+2xyf_{xy}+y^2f_{yy}\right), \mathcal E_3=-\left(x^3f_{xxx}+3x^2yf_{xxy}+3xy^2f_{xyy}+y^3f_{yyy}\right).

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0213 · Explicit surface (Monge patch) · 🔧 shelf
For any explicit surface F = x_n − f(x₁, ..., x_{n-1}):

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

### U-1020 · Finite rectangle holonomy Δ_{h,k}f · 🔧 shelf
\Delta_{h,k}f
=f(x+h,y+k)-f(x+h,y)-f(x,y+k)+f(x,y).

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0259 · Gauge transport law (defining-function gauge) · 🔧 shelf
A defining-function gauge `F̃ = μF` with `μ(x) = 1`, `a = ∇log μ(x)`, fixes the gradient and shifts the Hessian:
g̃ = g,    H̃ = H + gaᵀ + agᵀ.
Because `Pg = 0`, `P(gaᵀ + agᵀ)P = 0`.

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- *restatement*: Defining-function gauge \(\widetilde F=\mu F\) (U-0150, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Gauge transport of gradient and Hessian (U-0261, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Gauge transform of defining function (U-0258, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Gauge-renormalized defining function and gauge vector a (U-0266, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: Gradient invariance on the point (U-0285, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: Hessian gauge transport law (U-0301, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)

### U-0273 · Gaussian-Kronecker curvature K_GK · 🔧 shelf
Set r=m=n-1. The Gaussian-Kronecker curvature is K_{GK}=\sigma_{n-1}(S).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0316 · Identification of pure-channel terms D_{n-1}, D_0 · 🔧 shelf
Thus:

D_{n−1} = κ_c       pure coupling
D_0     = κ_s       pure self
0<k<n−1 = interaction channels — *generalization to n > 3*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0386 · KGThreeChannelPayload result carrier · 🔧 shelf
@dataclass(frozen=True)
class KGThreeChannelPayload:
    surface_id: str
    point: tuple
    gradient: tuple
    hessian: tuple
    q: Fraction
    bordered_det: Fraction
    delta_c: Fraction
    delta_s: Fraction
    delta_m: Fraction
    kappa_c: Fraction
    kappa_s: Fraction
    kappa_int: Fraction
    K_G: Fraction
    checks: dict
    scope: str
    provenance: object — *typed result payload*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0402 · lloyd_diagnose decomposition output fields · 🔧 shelf
kappa_coupling: κ_c — curvature from inter-variable coupling; kappa_self: κ_s — curvature from individual nonlinearity; kappa_interaction: κ_int — coupling-self interaction on tangent plane; sum: κ_c + κ_s + κ_int (should equal K_G); cross_derivatives: All H_ij (i≠j) with variable-name labels; coupling_graph: Edge list, edge count, possible edges, closure status; dominant_source: "coupling", "self", "interaction", or "none"; coupling_fraction: |κ_c| / (|κ_c| + |κ_s| + |κ_int|); coupling_ratio: κ_c / K_G (gradient-scaling invariant, Section 10.2); self_ratio: κ_s / K_G; interaction_ratio: κ_int / K_G — *n/a (implementation description)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-0516 · Power traces P_k(t,u) · 🔧 shelf
The power traces P_k(t,u)=\operatorname{tr}(tA+uB)^k carry the noncommutative channel information. Because trace is cyclic, words collapse into cyclic classes.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0529 · Property 1 — Bilinearity · 🔧 shelf
Property 1 — Bilinearity: For fixed Directive, the map from Substrate to Product is linear, and vice versa.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0530 · Property 2 — Well-posedness · 🔧 shelf
Property 2 — Well-posedness: There exists a domain-specific condition C under which the coupling is injective in each argument (i.e., different inputs produce different outputs). In electrical systems, the well-posedness condition is that impedance is neither zero (short circuit) nor infinite (open circuit).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0531 · Property 3 — Completeness · 🔧 shelf
Property 3 — Completeness: Under the well-posedness condition, knowledge of any two components of the triple uniquely determines the third (up to equivalence class).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0532 · Property 4 — Invariant preservation · 🔧 shelf
Property 4 — Invariant preservation: There exist quantities computable from the triple that depend only on the coupling relationship as a whole, not on which component is being solved for.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0533 · Property 5 — Coupling dependence · 🔧 shelf
Property 5 — Coupling dependence: The Product cannot be constructed from the Directive or Substrate alone; it requires the active coupling of both.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0534 · Proposed Five-Fault Taxonomy · 🔧 shelf
1. **Coupling fault** — κ_c changes via cross-derivative shift
2. **Self fault** — κ_s changes via diagonal Hessian shift
3. **Interaction fault** — κ_int changes via joint coupling-self shift
4. **Gradient modulation** — gradient drifts but Hessian structure fixed
5. **Gradient focusing** — |g| minimises at fixed numerator (NEW) — *HYPOTHESIS — Tier 3*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`

### U-1195 · Regular compatibility point · 🔧 shelf
The point is **regular** if the k × n Jacobian J = [∂Fᵢ/∂xⱼ] has full row rank k at p (transverse intersection).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0564 · Regularity (well-posedness) · 🔧 shelf
Everything below lives on the regular locus `∏ gᵢ ≠ 0` for the role/edge results; on `gᵢ = 0` (a normal coordinate vanishes) the corresponding active output chart does not exist and the object must **refuse**, not divide by zero (see §13.3, lead L7). — *[ANALYTIC]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0567 · Reparameterisation Equivalence and Equivalence Classification · 🔧 shelf
Reparameterisation equivalence: if the post-harmonisation residual is below a threshold (for example, RMS < 10^-3), the two systems' profiles are reparameterisation-equivalent -- they are the same geometric shape at different rates. In differential geometry, two curves related by monotonic reparameterisation are the same curve. Equivalence Classification: The cross-domain comparison classifies system pairs as: - Geometrically identical: post-harmonisation RMS approximately equal to 0 and residual curvature approximately equal to 0. The systems share the same constraint surface geometry. - Parametrically different: significant pre-harmonisation mismatch but negligible post-harmonisation mismatch. Same shape, different rate. - Structurally different: significant mismatch persists after harmonisation. Different coupling geometry.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0597 · Self vector w · 🔧 shelf
and the self vector w=\left(\frac{g_2g_3}{g_1}H_{11}, \frac{g_1g_3}{g_2}H_{22}, \frac{g_1g_2}{g_3}H_{33}\right).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0604 · Shape operator S · 🔧 shelf
S = −PHP/√q          (shape operator; eigenvalues = principal curvatures, one zero along n).   [+ADDED] — *[+ADDED]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0626 · Structured Coupling (generalised coupling property) · 🔧 shelf
The coupling is a smooth (continuously differentiable) function F(D, S, P) = 0 relating the three components. In the linear regime, the coupling is bilinear: for fixed Directive, the map from Substrate to Product is linear, and vice versa. In the nonlinear regime, the coupling is a smooth nonlinear function of all three components. The departure from bilinearity is quantified by the nonlinearity parameter kappa, defined as the norm of the difference between the coupling and its best linear approximation at the operating point. The diagnostic method automatically determines the appropriate analysis regime based on the computed value of kappa: when kappa is below a predetermined threshold, the system is diagnosed using linear methods; when kappa exceeds the threshold, nonlinear methods are engaged.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0627 · Substrate-facing status codes · 🔧 shelf
REGULAR_EXACT_Q        g ≠ 0, all values exact fractions
SINGULAR_STRATUM       g = 0, curvature undefined at this point
OUT_OF_SCOPE           non-rational input outside exact-ℚ gate
REFUSED                required typed primitive unavailable or non-provenanced

The important behavior is **refuse, do not lie**. At a singular point such as the cone apex, there is no curvature value to return; the correct result is a stratum/refusal, not `0`, `NaN`, or a placeholder. — *refuse, do not lie*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0639 · The Directive (D) · 🔧 shelf
The Directive (D): The driving force, governing rule, or input signal of the system. In an electrical system, this is typically the applied voltage. In a mechanical system, this may be the applied force or torque. In a chemical process, this may be the reactant concentration or temperature gradient. The Directive is characterised as "pure directionality" — it specifies what the system is being asked to do, but does not itself produce the observable output.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0643 · The Product (P) · 🔧 shelf
The Product (P): The observable output phenomenon that exists only while the coupling between Directive and Substrate is active. In an electrical system, this is the current flow. In a mechanical system, this is the displacement or velocity. In a chemical process, this is the reaction product. The Product ceases to exist when the coupling is deactivated (e.g., current ceases when voltage is removed from a circuit).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0644 · The Substrate (S) · 🔧 shelf
The Substrate (S): The physical medium through which the Directive acts. In an electrical system, this is the circuit impedance (resistance, inductance, capacitance). In a mechanical system, this is the physical structure (mass, stiffness, damping). In a chemical process, this is the reaction vessel and catalyst. The Substrate exists independently of whether the coupling is active.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0665 · Two-channel characteristic polynomial χ(z;t,u) · 🔧 shelf
\chi(z;t,u)=\det(I+z(tS_c+uS_s)).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`


## Notations

### U-0004 · a1,b1,a2,b2,c invariants for tangent dim 3 · 🔧 shelf
in tangent dimension 3, i.e. ambient n=4, write a_1=\operatorname{tr}A, \quad b_1=\operatorname{tr}B, \quad a_2=\operatorname{tr}A^2, \quad b_2=\operatorname{tr}B^2, \quad c=\operatorname{tr}(AB),

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0005 · a3,b3,d,e invariants · 🔧 shelf
a_3=\operatorname{tr}A^3, \quad b_3=\operatorname{tr}B^3, \quad d=\operatorname{tr}(A^2B), \quad e=\operatorname{tr}(AB^2).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0006 · A=S_c, B=S_s · 🔧 shelf
A=S_c, \qquad B=S_s.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0054 · Channel coupling-graph topology classes · 🔧 shelf
no edge
single edge
chain
triangle
star
bipartite
complete

Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

### U-1442 · Channel tuple slot-labeling convention guard · 🔧 shelf
RC-1 convention hazard: never quote channel tuples without slot labels. Current case law: internal tuple order can differ from labelled `(κ_c, κ_s, κ_int)`. The stdout originally printed `(-1/49,-3/49,+1/49)` without slot labels, creating a false contradiction. ... Never quote a channel tuple without slot labels. ... Therefore every output must say one of: `channels_c_s_int = (...)`, `channels_c_int_s = (...)`, `(kc,ks,kint) = (...)`, `(kc,kint,ks) = (...)`. Unlabelled `channels = (...)` is banned. — *case law / correction guard*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

### U-0144 · DBP coordinate frame · 🔧 shelf
The self/coupling split is taken in this **DBP coordinate frame** — *not* an orthonormal vielbein. The σ_r are frame-independent invariants, but the channels carry their D/S/P meaning only in the coordinate frame, and orthonormalising (a √ of the metric) is the *sole* source of irrationality — see §14.3. Orthonormalising also rotates the channels off the role axes, mixing them. — *[ANALYTIC]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0942 · Definition of q_0 · 🔧 shelf
q_0=1+a^2+b^2.

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-1218 · Self-curvature κ_s (referenced formula) · 🔧 shelf
κ_s | Self-curvature | (see Eq. 8) | Curvature from individual-variable nonlinearity (H_ii) — *exact*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-1724 · Status discipline labels (Established / Realization / Bridge / Conditional) · 🔧 shelf
Established & A self-contained proof is included or reduces to a precise classical theorem whose hypotheses are checked.\\ Realization & Proved for a named family, not promoted to a universal statement for framed constraint hypersurfaces.\\ Bridge & An exact comparison or common architecture; no equivalence is asserted.\\ Conditional & Depends on a banked computation, certificate, or companion proof that must be re-verified before publication.

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-0636 · Tangential projector P · 🔧 shelf
For any channel word X_1\cdots X_k, where each X_i\in\{c,s\}, set H_{X_i}=H_c or H_s. Let P=I-\frac{gg^T}{q}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-1253 · Third derivative labels E,F,G,H · 🔧 shelf
E=f_{DDD},
\qquad
F=f_{DDS},
\qquad
G=f_{DSS},
\qquad
H=f_{SSS}.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0655 · Three-channel spectrum and general elementary curvature channel spectrum · 🔧 shelf
For `n=3`, the channel spectrum is \[ (K_G,\kappa_c,\kappa_s,\kappa_{int}). \] For higher dimension, replace it by the full elementary curvature channel spectrum \[ \{\sigma_{r;p,q}\}. \]

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-1264 · Transverse quadratic R · 🔧 shelf
R=a^2C-2abB+b^2A=(b,-a)
\begin{pmatrix}A&B\\B&C\end{pmatrix}
\begin{pmatrix}b\\-a\end{pmatrix}.

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0681 · V4/Cella terminology mapping for scope discipline
V4 as-built          = existing typed/stratified substrate
Cella ratified       = exact account law in the eval tier
cella-as-trunk       = proposed/fenced substrate re-founding
three-channel K_G    = missing geometry-side native object — *target object, not a named-equation import*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0687 · Well-posed triple, coupling operation, recovery operations · 🔧 shelf
The objects of study are \emph{well-posed triples} $\tau = (D, S, P)$ satisfying a coupling relation $D \oplus S = P$, where $\oplus$ is a binary operation satisfying five standing properties (existence of forward map, existence of both inverses, measurability of invariants, and continuity). ... what matters is that $\oplus$ determines $P$ from $(D,S)$ and admits recovery operations $\ominus_D$ and $\ominus_S$ such that $S = P \ominus_D D$ and $D = P \ominus_S S$.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`


## Formulas

### U-0015 · Ambient (basis-free) channel-word trace formula · 🔧 shelf
\operatorname{tr}(S_{X_1}\cdots S_{X_k}) =(-1)^k q^{-k/2} \operatorname{tr}(PH_{X_1}PH_{X_2}\cdots PH_{X_k}P).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-1441 · Certified keystone channel values · 🔧 shelf
The certified keystone labels are: `(κ_c, κ_s, κ_int) = (-1/49, +1/49, -3/49)`, `K_G = -3/49`, `κ_c + κ_s = 0`, `κ_int survives`. — *certified keystone labels*

Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
- *restatement*: Keystone example: \(F=x_1^2+x_1x_2+x_3^2-3\) at (1,1,1) (U-0379, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Keystone surface channel decomposition (U-0385, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`)
- *restatement*: The keystone: interaction-only curvature (U-0640, `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`)
- *restatement*: Base channel triple at zero gauge (U-0019, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: CALC-01 keystone channel reduction retrodiction (U-0028, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)
- *restatement*: K_G closed form / three-term curvature decomposition (CALC-01) (U-0356, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *restatement*: Keystone calculation, fully worked (U-0376, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`)
- *restatement*: Keystone discriminator preview (U-0378, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`)
- *restatement*: Keystone in phase-space form (U-0382, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *corollary-of*: Keystone channel ratios (U-0377, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)

### U-0053 · Channel barycentric coordinates sum to 1 · 🔧 shelf
They satisfy R_c+R_s+R_{int}=1.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0055 · Channel definitions via det₂ of shape-operator pieces · 🔧 shelf
Applying this to `Ŝ = Ŝ_c + Ŝ_s` gives:

κ_c   = det₂(Ŝ_c)
κ_s   = det₂(Ŝ_s)
κ_int = tr(Ŝ_c)tr(Ŝ_s) − tr(Ŝ_cŜ_s) — *shape-operator equivalence*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0056 · Channel formulas κ_c, κ_s, κ_int from Δ terms · 🔧 shelf
κ_c   = −Δ_c / q²
κ_s   = −Δ_s / q²
κ_int = −Δ_m / q²

and therefore:

K_G = κ_c + κ_s + κ_int

This monomial partition is the **canonical implementation form** for `n = 3`. It is exact, signed, rational in `(g,H)`, and it contains no square root. That last point matters: exact-ℚ computation should use `q = g·g`, never `|g|`, unless a later typed layer explicitly needs a normalized normal vector. — *exact, signed, rational; canonical implementation form*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0063 · Channel-generating polynomial K(t,u) · 🔧 shelf
\mathcal K(t,u)=(-1)^n\det\begin{pmatrix}0 & g^T\\ g & tH_c+uH_s\end{pmatrix}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0087 · Closed-form channel expressions in g, H · 🔧 shelf
A direct trace reduction gives the closed forms:

κ_c = (2gᵀH_c²g − q tr(H_c²)) / (2q²)

κ_s = (q(tr(H_s)² − tr(H_s²))
       + 2gᵀH_s²g
       − 2tr(H_s)(gᵀH_sg)) / (2q²)

κ_int = (2gᵀH_cH_sg − tr(H_s)(gᵀH_cg)) / q²

These are algebraically equivalent to the determinant partition above. — *algebraically equivalent to the determinant partition*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0091 · Complete Symmetry Table · 🔧 shelf
| Property | K_G | κ_c | κ_s | κ_int | Ratios (κ_c/K_G etc.) |
|:---:|:---:|:---:|:---:|:---:|:---:|
| Translation | ✅ Preserved | ✅ Preserved | ✅ Preserved | ✅ Preserved | ✅ Preserved |
| Rotation | ✅ Preserved | ❌ Redistributed | ❌ Redistributed | ❌ Redistributed | ❌ Changed |
| Scaling (λ) | ✅ 1/λ² | ✅ 1/λ² | ✅ 1/λ² | ✅ 1/λ² | ✅ Preserved |
| Gradient scaling | ✅ Preserved | — | — | — | ✅ Preserved (CWRU) | — *PROVEN (empirically characterised)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

### U-0111 · Coupled-mode theory constraint equation for a directional coupler · 🔧 shelf
F(κ, Δβ, R) = R − [κ²/(κ²+Δβ²)] · sin²(√(κ²+Δβ²) · L) = 0, where κ is the coupling coefficient (μm⁻¹), Δβ is the propagation constant mismatch (μm⁻¹), R is the power transfer ratio, and L is the interaction length (fixed per device). This equation defines a two-dimensional constraint surface in the three-dimensional variable space (κ, Δβ, R), encoding the complete coupling geometry of the device.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-0113 · Coupling curvature κ_c · 🔧 shelf
κ_c | Coupling curvature | (2g^T H_c² g − |g|² tr(H_c²)) / 2|g|⁴ | Curvature from cross-variable coupling (H_ij, i≠j) — *exact*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-0120 · Coupling-channel Delta_c gauge shift · 🔧 shelf
The coupling-channel shift is \[\boxed{\delta\Delta_c=2\nu^T(2I-J)\delta\nu+\delta\nu^T(2I-J)\delta\nu.}\]

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0948 · Denominator range bound · 🔧 shelf
Denominator (1 + f_x² + f_y²)² is always in [1, 9] — *PROPOSED, NOT YET VALIDATED — Tier 2*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

### U-0166 · Edge vector gauge shifts (delta nu components) · 🔧 shelf
\[\boxed{\delta\nu_1=g_1(g_2a_3+g_3a_2),}\] \[\boxed{\delta\nu_2=g_2(g_1a_3+g_3a_1),}\] \[\boxed{\delta\nu_3=g_3(g_1a_2+g_2a_1).}\]

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0169 · Electrical (Ohm's law) instantiation of the coupling · 🔧 shelf
In an electrical AC circuit, the coupling is defined by Ohm's law: V = IZ, where V is voltage (Directive), Z is impedance (Substrate), and I is current (Product).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`
- *restatement*: Informal claim 5 — electrical-system application (U-0329, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`)

### U-0968 · Elementary symmetric coordinates e1,e2,e3 · 🔧 shelf
e_1=u+v+w=1-a-b, \qquad e_2=uv+uw+vw=ab-a-b, \qquad e_3=uvw=ab.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0187 · Exact kappa_c(u,v,w) transport law · 🔧 shelf
\[\boxed{\kappa_c(u,v,w)={12uv+6uw+18vw+6w-1\over 49}.}\] — *exact channel transport law*

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0188 · Exact kappa_int(u,v,w) transport law · 🔧 shelf
\[\boxed{\kappa_{int}(u,v,w)=-{24uv+12uw+3u+36vw+13v+8w+3\over 49}.}\] — *exact channel transport law*

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0189 · Exact kappa_s(u,v,w) transport law · 🔧 shelf
\[\boxed{\kappa_s(u,v,w)={12uv+6uw+3u+18vw+13v+2w+1\over 49}.}\] — *exact channel transport law*

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-1024 · First-derivative ratio bound · 🔧 shelf
First derivatives f_x = −g_i/g_k are ratios with |f_x| ≤ 1 by construction — *PROPOSED, NOT YET VALIDATED — Tier 2*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

### U-0236 · Fixed denominator |g|^4
\[|g|^4=(3^2+1^2+2^2)^2=14^2=196.\]

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0246 · Full det(H_b) expansion (Derivation I) · 🔧 shelf
det(H_b)
= −H₁₁H₂₂g₃² + 2H₁₁H₂₃g₂g₃ − H₁₁H₃₃g₂²
  + H₁₂²g₃² − 2H₁₂H₁₃g₂g₃ − 2H₁₂H₂₃g₁g₃
  + 2H₁₂H₃₃g₁g₂
  + H₁₃²g₂² + 2H₁₃H₂₂g₁g₃ − 2H₁₃H₂₃g₁g₂
  − H₂₂H₃₃g₁² + H₂₃²g₁² — *bordered-Hessian expansion*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0248 · Full even Lovelock tower channel decomposition (any ambient) · 🔧 shelf
The full even tower is the Lovelock scalars `L_k` of `R^Σ = R̄ᵀ + S∧S`:
L_k^Σ = L_k(R̄ᵀ) + Σ_{j=1}^k Σ_{p+q=2j} Λ_{k,j;p,q}        (exact channel decomposition, ANY ambient).
Each `Λ_{k,j;p,q}` is a genuine channel term: p coupling-factors and q self-factors of S contracted against k−j ambient-curvature factors (the p-vs-q split keeps the role semantics; the ambient *weights* it).

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0249 · Gap-sensitivity of coupling coefficient · 🔧 shelf
κ ∝ exp(−γd), where a ±10 nm gap variation causes a 15–30% change in the coupling coefficient.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-1033 · Gauge relation between graph-normalized defining functions · 🔧 shelf
F_D=-{1\over a}F_P+O(F_P^2),
\qquad
F_S=-{1\over b}F_P+O(F_P^2).

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0255 · Gauge shift Delta kappa_c · 🔧 shelf
\[\boxed{\Delta\kappa_c={6(2uv+uw+3vw+w)\over49},}\]

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0256 · Gauge shift Delta kappa_int · 🔧 shelf
\[\boxed{\Delta\kappa_{int}=-{24uv+12uw+3u+36vw+13v+8w\over49}.}\]

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0257 · Gauge shift Delta kappa_s · 🔧 shelf
\[\boxed{\Delta\kappa_s={12uv+6uw+3u+18vw+13v+2w\over49},}\]

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0265 · Gauge-null channel direction · 🔧 shelf
but the channel vector moves along (\kappa_c,\kappa_s,\kappa_{int})=\lambda(1,1,-2). This is the gauge-null channel direction.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-1037 · General Euler contraction E_k formula · 🔧 shelf
More generally, \[ \mathcal E_k=-r^{\underline k}z
\quad (k\ge 2). \]

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0276 · General mixed-discriminant form D_(p,q) · 🔧 shelf
The general mixed-discriminant form is:

D_(p,q) = C(n−1,p) · Δ(Ŝ_c repeated p times, Ŝ_s repeated q times)
p + q = n−1

where `Δ` is the symmetric mixed discriminant normalized by `Δ(M,…,M)=det(M)`. — *generalization to n > 3*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0280 · Generalization discipline: unaggregated interaction sum · 🔧 shelf
For `n=3`, there is one interaction channel, so `κ_int` is unambiguous.

For `n>3`, there are multiple interaction orders. Do not collapse them prematurely. The honest generalization is:

K = κ_c + κ_s + Σ interaction_(p,q)

Only after the separated interaction orders pass exact gates may a convenience aggregate be exposed. — *honest generalization*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0281 · Generalization to n>3: mixed-discriminant sum · 🔧 shelf
For a hypersurface in `ℝⁿ`, the tangent shape operator has dimension `(n−1)×(n−1)`:

Ŝ = Ŝ_c + Ŝ_s

By multilinearity of determinant in the columns:

K = det(Ŝ_c + Ŝ_s)
  = Σ_{k=0}^{n−1} D_k

where `D_k` is the sum of determinants obtained by choosing `k` columns from `Ŝ_c` and the remaining `n−1−k` columns from `Ŝ_s`. — *generalization to n > 3*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0284 · Gradient Focusing metric K_G · 🔧 shelf
K_G = numerator / |g|⁴. — *HYPOTHESIS — Tier 3*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`

### U-0288 · Gradients of Δ_c and Δ_s in phase coordinates · 🔧 shelf
\nabla_\nu\Delta_c=4\nu-2(\mathbf1\cdot\nu)\mathbf1, \qquad \nabla_w\Delta_s=w-(\mathbf1\cdot w)\mathbf1.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0289 · Gradients of Δ_m in phase coordinates · 🔧 shelf
\nabla_\nu\Delta_m=2w, \qquad \nabla_w\Delta_m=2\nu.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0291 · Graph-channel formula · 🔧 shelf
For any local graph $z=h(x,y)$ with $\alpha=h_x,\ \beta=h_y$, $L=h_{xx},\ M=h_{xy},\ N=h_{yy}$ and $Q=1+\alpha^2+\beta^2$,
\[
\kc=-\frac{M^2}{Q^2},\qquad \ks=\frac{LN}{Q^2},\qquad \kint=0,\qquad
\KG=\frac{LN-M^2}{Q^2}.
\]
Every graph-normalised output chart therefore has zero graph-channel interaction; interaction reappears in non-graph implicit gauges or under gauge transport between graph sections (§7). — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

### U-0296 · Hamerly et al. self-configuration error scaling law · 🔧 shelf
the residual matrix error after self-configuration scales as ε_c = (2/3)Nσ², where N is the mesh dimension and σ is the splitting ratio standard deviation. The fraction of achievable unitary transformations collapses exponentially as exp(−N³σ²/3). At σ = 5% (typical for broadband couplers), practical computation degrades beyond approximately N = 64. — *proved (Hamerly, Bandyopadhyay, and Englund, Nature Communications, 2022)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-1050 · Holonomy Taylor tower · 🔧 shelf
\Delta_{h,k}f
=
\sum_{i,j\ge 1}{h^ik^j\over i!j!}\partial_x^i\partial_y^jf.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0305 · Honest general statement: intrinsic = ambient + extrinsic · 🔧 shelf
Honest general statement:
intrinsic curvature  =  ambient (input; exact-ℚ; irreducible by nonlinearity)
                      +  extrinsic (fully channelised — tensor §14.1, Lovelock scalars §14.2; exact-ℚ on even rungs §14.3).

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0339 · Interaction curvature κ_int · 🔧 shelf
κ_int | Interaction curvature | (2g^T H_c H_s g − tr(H_s)(g^T H_c g)) / |g|⁴ | Cross-talk between coupling and self on the tangent plane — *exact*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-0350 · Isotropy Ratio R · 🔧 shelf
The isotropy ratio R is computed from the unit normal vector n = gradF / |gradF| as: R = 1 - min(n_i^2) / max(n_i^2), where n_i are the components of the unit normal vector. The isotropy ratio measures how symmetrically the three system components participate in the coupling at the operating point: - R near zero indicates all three components participate equally (symmetric coupling); - R near one indicates one component is effectively decoupled from the other two (asymmetric coupling, indicating a "linear passenger" that enters the coupling equation linearly while the other two enter nonlinearly).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`
- *restatement*: Claim 3 (U-0078, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`)

### U-0355 · K_G at (1,1,1) for monomial hypersurface · 🔧 shelf
At (1,1,1), this reduces to q=a^2+b^2+c^2, K_G=\frac{abc(a+b+c)}{(a^2+b^2+c^2)^2}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0357 · K_G for additive Fermat-type surface · 🔧 shelf
With g_x=Aa x^{a-1},\quad H_{xx}=Aa(a-1)x^{a-2}, and analogously for y,z, K_G= \frac{ g_x^2H_{yy}H_{zz} +g_y^2H_{xx}H_{zz} +g_z^2H_{xx}H_{yy} }{(g_x^2+g_y^2+g_z^2)^2}. This includes spheres, ellipsoids in implicit diagonal form, paraboloids, and rational superquadrics whenever the evaluated powers stay in the exact account class.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0359 · K_G total for monomial hypersurface · 🔧 shelf
K_G= \frac{abc(a+b+c)}{x^2y^2z^2q^2}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0360 · K_{0,3} via Newton identities · 🔧 shelf
K_{0,3}=\frac{b_1^3-3b_1b_2+2b_3}{6}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0361 · K_{1,2} via Newton identities · 🔧 shelf
K_{1,2}=\frac{a_1b_1^2-a_1b_2-2b_1c+2e}{2}

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0362 · K_{2,1} via Newton identities · 🔧 shelf
K_{2,1}=\frac{a_1^2b_1-2a_1c-b_1a_2+2d}{2}

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0363 · K_{3,0} via Newton identities · 🔧 shelf
K_{3,0}=\frac{a_1^3-3a_1a_2+2a_3}{6}

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0364 · K_{GK;p,q} channel pieces · 🔧 shelf
K_{GK;p,q}=\frac{[t^pu^q]\mathcal K(t,u)}{q^{(n+1)/2}}, \qquad p+q=n-1.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0365 · kappa_c in terms of Delta_c · 🔧 shelf
Since \[\kappa_c=-{\Delta_c\over |g|^4},\] this gives the exact gauge law for \(\kappa_c\). — *exact gauge law*

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0410 · Mean curvature H of the constraint surface · 🔧 shelf
H = (|gradF|^2 · trace(H_F) - gradF^T · H_F · gradF) / (2 · |gradF|^3), where H_F is the 3x3 Hessian matrix of second partial derivatives of F.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0427 · n-variable floor and diagnostic channel count · 🔧 shelf
For an n-variable system: n−1 floors total, n(n+1)/2 − 1 total diagnostic channels. — *Derived*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

### U-0429 · n=3 explicit-surface curvature decomposition (F = z − f(x,y)) · 🔧 shelf
κ_c = −f_xy² / (1 + f_x² + f_y²)²
κ_s = f_xx · f_yy / (1 + f_x² + f_y²)²
κ_int = 0     (exact, by structure)
K_G = κ_c + κ_s — *PROVEN — Tier 1*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`
- *restatement*: κ_c formula (Monge patch) (U-0700, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`)
- *restatement*: κ_s formula (Monge patch) (U-0704, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`)
- *restatement*: Explicit-surface coupling curvature (two-way split) (U-0214, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`)
- *restatement*: Explicit-surface self-curvature (two-way split) (U-1008, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`)
- *restatement*: Graph-channel curvature formula (kappa_c, kappa_s, kappa_int) (U-0290, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *restatement*: Total Gaussian curvature K_G of a graph chart (U-0660, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *restatement*: Explicit-surface Gaussian curvature formula (U-1006, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`)

### U-0447 · Nonlinear (diode) instantiation of the coupling · 🔧 shelf
In nonlinear systems (e.g., semiconductor junctions), the coupling takes the form of the device characteristic equation (e.g., I = I_0(e^{V/V_T} - 1) for a diode).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0449 · Nonlinearity parameter κ · 🔧 shelf
The nonlinearity parameter (κ): Computed as the deviation of the measured coupling from its linearised approximation: κ = ‖⊕ − ⊕_lin‖, where ⊕_lin is the best linear approximation to the coupling at the measured operating point.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0458 · Off-diagonal Hessian gauge shift · 🔧 shelf
Under gauge \(a=(a_1,a_2,a_3)\), the off-diagonal Hessian entries shift by \[H'_{ij}=H_{ij}+g_i a_j+a_i g_j.\]

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0469 · P_1 power trace · 🔧 shelf
P_1=t\operatorname{tr}A+u\operatorname{tr}B.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0470 · P_2 power trace · 🔧 shelf
P_2=t^2\operatorname{tr}A^2+2tu\operatorname{tr}(AB)+u^2\operatorname{tr}B^2.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0471 · P_3 power trace · 🔧 shelf
P_3=t^3\operatorname{tr}A^3 +3t^2u\operatorname{tr}(A^2B) +3tu^2\operatorname{tr}(AB^2) +u^3\operatorname{tr}B^3.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0472 · P_4 power trace · 🔧 shelf
P_4={}t^4\operatorname{tr}A^4 +4t^3u\operatorname{tr}(A^3B) +4tu^3\operatorname{tr}(AB^3) +u^4\operatorname{tr}B^4 +4t^2u^2\operatorname{tr}(A^2B^2) +2t^2u^2\operatorname{tr}(ABAB).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0514 · Pinning surface equation (factored) · 🔧 shelf
\[\boxed{w(u+3v+1)+2uv=0.}\]

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`
- *restatement*: Pinning surface equation (expanded) (U-0513, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *corollary-of*: Rational sheet for w on the pinning surface (U-0550, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *restatement*: Kappa_c-pinning condition (U-0366, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)

### U-1162 · Polynomial factorization of F at a=2 · 🔧 shelf
Polynomial factors: F = (x₁ + x₂ + x₃)² − 3 — *OBSERVATION (single surface)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

### U-0598 · Self-channel curvature kappa_s,D/S/P via R · 🔧 shelf
\boxed{
\kappa_{s,D}={AR\over a^2q_0^2},
\qquad
\kappa_{s,S}={CR\over b^2q_0^2},
\qquad
\kappa_{s,P}={AC\over q_0^2}.
}

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0606 · Signed Gaussian curvature via bordered Hessian · 🔧 shelf
For a regular implicit surface in `ℝ³`, the signed Gaussian curvature is:

K_G = − det(H_b) / q² — *signed scalar reference*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`
- *restatement*: Bordered determinant / adjugate identity (U-0022, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`)
- *restatement*: Bordered Hessian Gaussian curvature formula (problem formula) (U-0024, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`)
- *restatement*: Gaussian curvature K_G of the constraint surface (bordered Hessian formula) (U-0270, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`)
- *restatement*: Gaussian curvature via bordered Hessian (U-0272, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)
- *restatement*: Claim 2 (U-0077, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`)
- *restatement*: Informal Claim 2: bordered Hessian computation (U-0324, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)

### U-0615 · Space-form collapse of the Lovelock tower · 🔧 shelf
**In a space form** `R̄ᵀ = c·(g∧g)` the weighting degenerates to a scalar and the channels collapse to pure σ-channels:
L_k^Σ = C(m,2k)(2k)! Σ_{j=0}^k C(k,j) c^{k−j} σ_{2j}(S)/C(m,2j),    σ_{2j} = Σ_{p+q=2j} κ_{2j;p,q}.
k=1: `Scal_Σ = m(m−1)c + 2σ₂`.  k=2: `L₂ = m(m−1)(m−2)(m−3)c² + 4(m−2)(m−3)c·σ₂ + 24σ₄`.  Flat (c=0): `L_k^Σ = (2k)!·σ_{2k}`. — *[k=1,2 coefficients checked by hand against the contracted Gauss equation; σ₄ channelisation MEASURED on Σ⁴⊂ℝ⁵, exact-ℚ — check A3]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0628 · Symmetric MZI constraint equation and K_G formula · 🔧 shelf
F(r, θ, T) = T − 4r(1−r) · sin²(θ/2) = 0, where θ is the differential phase and T is the cross-port power transfer. The Gaussian curvature K_G is computed from the bordered Hessian of F as described in the second parent application (AU 2026902926, Method 1, Section 4.2.2): K_G = det(H*) / |∇F|⁴

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`
- *restatement*: MZI constraint equation (U-1112, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

### U-0635 · Tangent-plane two-eigenvalue product formula (det₂) · 🔧 shelf
On a two-dimensional tangent plane, use:

det₂(M) = 1/2( tr(M)² − tr(M²) )

where `det₂` means the product of the two nonzero tangent-plane eigenvalues. — *shape-operator equivalence*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-1728 · The Gaussian three-channel theorem · 🔧 shelf
For a regular implicit surface in $\R^3$, \[ \KG=\kc+\kint+\ks. \] For a graph $z=h(x,y)$, with $Q_0=1+h_x^2+h_y^2$, \[ \kc=-\frac{h_{xy}^2}{Q_0^2},\qquad \ks=\frac{h_{xx}h_{yy}}{Q_0^2},\qquad \kint=0. \] Thus the three active output-chart graph records lie on the one-dimensional slice \[ \kint=0,\qquad \kc+\ks=\KG \] inside the two-dimensional affine account plane over $\KG$.

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
- *restatement*: Three-variable Gaussian case: channel triple \(C_2\) and \(K_G\) (U-0657, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Gauge/chart invariance constraint on channel triple (U-0268, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: n=3 specialisation (flat case) (U-0430, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`)
- *restatement*: Three-channel decomposition of K_G (U-0654, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`)
- *restatement*: Canonical 3-channel K_G recap (U-0038, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Three-variable Gaussian decomposition $\KG=\kc+\kint+\ks$ (U-0658, `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`)
- *restatement*: Curvature decomposition identity (U-0132, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`)
- *restatement*: Curvature decomposition (U-0131, `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`)
- *restatement*: Keystone surface and evaluation point (U-0384, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *special-case*: Zero-sum transport plane \(\ker\Sigma\), n=3 (U-0691, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Floor 2 — Gaussian curvature (K_G) decomposition (U-0239, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`)

### U-0659 · Total determinant numerator Δ · 🔧 shelf
\Delta=\Delta_c+ \Delta_s+ \Delta_m =2\|\nu\|^2-(\mathbf 1\cdot\nu)^2 +\frac12\|w\|^2-\frac12(\mathbf 1\cdot w)^2 +2\nu\cdot w.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0670 · Universal scalar-curvature law (contracted Gauss equation) and m=2 shadow · 🔧 shelf
Contracting the Gauss equation gives the universal scalar-curvature law, valid in **every** dimension m:
Scal_Σ = Scal̄ − 2 Ric̄(ν,ν) + 2 σ₂(S),     2σ₂(S) = (tr S)² − tr(S²) = 2(κ_c + κ_int + κ_s).
For m=2 (`Scal_Σ = 2K_Σ`, `Scal̄ − 2Ric̄(ν,ν) = 2K̄(TΣ)`, `σ₂ = det S`) this collapses to the §2 surface law:
K_Σ = K̄(TΣ) + κ_c + κ_s + κ_int.      ← the Euclidean statement, now one shadow of the tower.

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0685 · Verified anchors (n=3): σ_2=K_G, σ_1=tr(S) · 🔧 shelf
Verified anchors (n=3): `σ_2·q = e₂(PHP)` and `σ_1·q⁻¹·(−1) = tr(PHP)`, i.e. `σ_2 = K_G` and `σ_1 = tr(S)`.      [MEASURED] — *[MEASURED]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0692 · Δ equivalent quadratic form · 🔧 shelf
\Delta =\frac12\|2\nu+w\|^2 -(\mathbf 1\cdot\nu)^2 -\frac12(\mathbf 1\cdot w)^2. The curvature channels are then -\Delta_*/q^2.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0694 · Δ_c, Δ_s, Δ_m monomial expressions · 🔧 shelf
Δ_c =  g₁²H₂₃² + g₂²H₁₃² + g₃²H₁₂²
       − 2g₁g₂H₁₃H₂₃ − 2g₁g₃H₁₂H₂₃ − 2g₂g₃H₁₂H₁₃

Δ_s = −(g₁²H₂₂H₃₃ + g₂²H₁₁H₃₃ + g₃²H₁₁H₂₂)

Δ_m =  2(g₁g₂H₁₂H₃₃ + g₁g₃H₁₃H₂₂ + g₂g₃H₁₁H₂₃) — *canonical implementation form*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0695 · Δ_c=Δ_s for pure gauge Hessian · 🔧 shelf
For a pure gauge Hessian H=G in \mathbb R^3, the determinant pieces are \Delta_c= \Delta_s =-4g_1g_2g_3(a_1a_2g_3+a_1a_3g_2+a_2a_3g_1),

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0696 · Δ_m for pure gauge Hessian · 🔧 shelf
\Delta_m= +8g_1g_2g_3(a_1a_2g_3+a_1a_3g_2+a_2a_3g_1),

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0697 · Δ_m in phase-space coordinates · 🔧 shelf
\Delta_m=2\nu\cdot w.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0698 · Δ_s in phase-space coordinates · 🔧 shelf
\Delta_s=\frac12\|w\|^2-\frac12(\mathbf 1\cdot w)^2 =-(w_1w_2+w_1w_3+w_2w_3).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0699 · κ_c for monomial hypersurface · 🔧 shelf
\kappa_c= \frac{3a^2b^2c^2}{x^2y^2z^2q^2}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0701 · κ_c in terms of Q and g · 🔧 shelf
Writing Q = H_c² − ½tr(H_c²)I, we have κ_c = g^T Q g / |g|⁴. — *PROVEN — Tier 1*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T4_Gradient_Irreducibility/Gradient_Irreducibility.md`

### U-0702 · κ_int for monomial hypersurface · 🔧 shelf
\kappa_{int}= -\frac{2abc(3abc-ab-ac-bc)}{x^2y^2z^2q^2}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0703 · κ_s for monomial hypersurface · 🔧 shelf
\kappa_s= \frac{abc(3abc-2ab-2ac-2bc+a+b+c)}{x^2y^2z^2q^2}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0706 · ν, w phase-space vectors for quadratic surfaces · 🔧 shelf
Then, wherever g_1g_2g_3\ne0, the phase-space vectors are \nu=(2dg_1,2eg_2,2fg_3), w=\left( \frac{2ag_2g_3}{g_1}, \frac{2bg_1g_3}{g_2}, \frac{2cg_1g_2}{g_3} \right).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0707 · σ_2 channel decomposition (all n) · 🔧 shelf
For every coordinate triple I=\{i,j,k\}, use the canonical 3D determinant partition on the restricted gradient and Hessian: \Delta_c^{ijk},\qquad \Delta_s^{ijk},\qquad \Delta_m^{ijk}. Then for arbitrary ambient dimension n, the second elementary curvature decomposes as \sigma_{2,c}=-\frac{\sum_{i<j<k}\Delta_c^{ijk}}{q^2}, \qquad \sigma_{2,s}=-\frac{\sum_{i<j<k}\Delta_s^{ijk}}{q^2}, \qquad \sigma_{2,int}=-\frac{\sum_{i<j<k}\Delta_m^{ijk}}{q^2}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0710 · χ expansion in channel spectrum · 🔧 shelf
\chi(z;t,u)=\sum_{r=0}^{n-1}z^r\sum_{p+q=r}t^pu^q\sigma_{r;p,q}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0711 · χ for hypersurfaces in R^4 · 🔧 shelf
\chi(z;t,u)=1 +z(t\sigma_{1;c}+u\sigma_{1;s}) +z^2(t^2\sigma_{2;2,0}+tu\sigma_{2;1,1}+u^2\sigma_{2;0,2}) +z^3(t^3K_{3,0}+t^2uK_{2,1}+tu^2K_{1,2}+u^3K_{0,3}).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0712 · χ for surfaces in R^3 · 🔧 shelf
\chi(z;t,u)=1+z(t\tau_c+u\tau_s)+z^2(t^2\kappa_c+tu\kappa_{int}+u^2\kappa_s).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`


## Constructions

### U-0008 · Active role recharting → three DBP output (graph) charts · 🔧 shelf
Solving `F = 0` for each output variable gives three **graph charts**, each with `κ_int = 0` (a graph chart has no interaction channel). For a graph `z = h(x,y)` with first jet `(α,β)` and second jet `(L,M,N)`:
κ_c = −M²/Q²,   κ_s = LN/Q²,   κ_int = 0,   K_G = (LN−M²)/Q²,   Q = 1+α²+β².
The implicit (non-graph) representation is a fourth point on the same orbit with `κ_int ≠ 0`. The continuous gauge orbit (§6) is the ambient; the three DBP roles are its three graph-normalization sections.

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0011 · Additive Fermat-type surface · 🔧 shelf
For F=A x^a+B y^b+C z^c-D, there is no coupling Hessian, so \kappa_c=0, \qquad \kappa_{int}=0, \qquad K_G=\kappa_s.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-1592 · bordered-minor channel polynomial $\widehat{\mathcal C}_r(t,v)$ and channel coefficients $\kappa_{r;p,s}$ · 🔧 shelf
Let $F:\R^n\to\R$ define a regular hypersurface point and put \[ g=\nabla F,\qquad H=\nabla^2F,\qquad q=g^{\mathsf T}g\neq0. \] In the distinguished coordinate frame, split \[ H=H_c+H_s,\qquad H_s=\operatorname{diag}(H),\qquad H_c=H-H_s. \] For $1\leq r\leq n-1$ define \[ \widehat{\mathcal C}_r(t,v) =(-1)^{r+1}\sum_{|I|=r+1} \det\begin{pmatrix} 0&g_I^{\mathsf T}\\ g_I&(tH_c+vH_s)_I \end{pmatrix} =\sum_{p+s=r}t^pv^s\widehat\kappa_{r;p,s}. \] Set \[ \kappa_{r;p,s} =\frac{\widehat\kappa_{r;p,s}}{q^{(r+2)/2}}. \]

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
- *restatement*: Setup: F, g, H, q and self/coupling Hessian split (U-0600, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Basis-relative signed split of H (U-0020, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)
- *restatement*: Setup: implicit surface, gradient, Hessian (U-0601, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`)
- *restatement*: Hessian diagonal/self and off-diagonal/coupling split (U-0300, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`)
- *restatement*: Three-channel curvature decomposition H = H_c + H_s (U-0653, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *restatement*: Curvature-channel projection (channel-density polynomial, normalised channel curvatures, reduced elementary curvature invariant) (U-0134, `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`)
- *restatement*: Channel-density polynomial \(\widehat{\mathcal C}_r(t,u)\) (U-0061, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: Channel-density polynomial Ĉ_r(t,u) (U-0062, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`)
- *restatement*: Bordered-minor polynomial E_r(t,u) (U-0025, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`)

### U-0057 · Channel geometry algebra · 🔧 shelf
The canonical 3-channel K_G is now only the first surface-level member of a larger algebra: \text{Channel geometry} = \left\{\sigma_{r;p,q}:1\le r\le n-1,\;p+q=r\right\}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0066 · ChannelSpectrum carrier object · 🔧 shelf
The implementation target should therefore not be a hard-coded three-number return alone. The stronger target is a channel spectrum carrier: \mathsf{ChannelSpectrum}(r,p,q,\widehat\sigma_{r;p,q},q,parity,normalization,provenance).

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0073 · Claim 1 · 🔧 shelf
A method for diagnosing a system modelled as a three-component coupling F(x_1, x_2, x_3) = 0, comprising computing the Gaussian curvature of the constraint surface defined by said coupling equation at one or more operating points, and classifying the system state based on the computed curvature values.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0075 · Claim 11
A system implementing the method of any preceding claim, comprising a computational processor, input means for receiving system data, and output means for presenting diagnostic results.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0076 · Claim 12
A computer-readable medium containing instructions that, when executed by a processor, cause the processor to perform the method of any of claims 1 to 10.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0101 · Continuous-monitoring / predictive-maintenance embodiment · 🔧 shelf
In a further embodiment, the system operates in continuous monitoring mode, repeatedly executing the diagnostic method at a defined sampling interval and logging the coupling kernel values (particularly K_hol and κ) over time. Trend analysis of these values enables predictive maintenance: gradual increases in holonomy residue or nonlinearity parameter indicate progressive system degradation before an acute fault occurs.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`
- *restatement*: Informal claim 7 — continuous monitoring system (U-0333, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`)

### U-0103 · Core function signatures · 🔧 shelf
def split_hessian(H):
    """Return (H_c, H_s) with H_s diagonal and H_c off-diagonal."""


def bordered_hessian_det(g, H):
    """Exact determinant of the 4x4 bordered Hessian."""


def kg_three_channel_from_gH(g, H):
    """Exact n=3 channel computation from already-derived rational g,H."""


def derive_gH_from_surface(surface, point):
    """Use V4 typed differentiation primitives to produce exact g,H with provenance."""


def kg_three_channel(surface, point):
    """Full native eval path: derive g,H, compute channels, attach provenance.""" — *Core functions*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0159 · Diagnostic Field Extension (curvature profile) · 🔧 shelf
The Gaussian curvature K_G may be computed not only at the current operating point but across a range of operating conditions, producing a curvature profile (diagnostic field) that maps the geometric structure of the coupling across its operating domain. This profile is characterised by: - The critical value lambda_1: the K_G value at any critical point of the coupling; - The approach exponent alpha: the rate at which K_G approaches its critical value near a critical point; - The concentration ratio rho: the ratio of K_G at the critical point to K_G far from criticality; - The baseline curvature lambdainfinity: the K_G value far from any critical point; - The profile shape: classified as Plateau (broadly elevated near critical point), Spike (sharply peaked), Flat (uniformly low), or Regime-dependent (varying across the operating range).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`
- *restatement*: Claim 4 (U-0079, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`)

### U-0161 · Diagnostic output specification · 🔧 shelf
The method outputs: (a) A fault/no-fault determination (binary). (b) If fault: the fault category as determined by the pattern analysis of Step 9. (c) The severity level as determined by the invariant gap magnitude. (d) The analysis regime (linear or nonlinear) as determined by κ. (e) The specific invariant(s) that failed to close, providing a starting point for physical investigation. (f) Optionally: the holonomy residue K_hol as a quantitative characterisation of the coupling nonlinearity, which may be logged for trend analysis and predictive maintenance.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0162 · Direct Comparison (Destructive Interference) · 🔧 shelf
Subtract one normalised profile from the other to produce a residual signal. Compute: (a) The root-mean-square (RMS) residual: a scalar measure of overall profile mismatch. (b) The spectral decomposition (via Fourier transform) of the residual: identifies whether differences are in overall shape (low-frequency components) or fine structure (high-frequency components). (c) The geometric content of the residual: compute the curvature of the residual trajectory to determine whether the differences have geometric structure or are parametric only.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`
- *restatement*: Claim 10 (U-0074, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`)

### U-0163 · Directive-Based Product (DBP) triple · 🔧 shelf
Modelling the system as a Directive-Based Product (DBP) triple comprising three components: a Directive (the driving force or governing rule of the system), a Substrate (the physical medium through which the force acts), and a Product (the observable output phenomenon that exists only while the coupling between Directive and Substrate is active).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0972 · Engine Details — HyperDualN automatic differentiation
Hessian computed via HyperDualN automatic differentiation (exact chain rule, not finite differences). Engine v2: 349/350 stress tests pass, scale-aware tolerances, auto-precision escalation. The engine derives all results from first principles — no analytical Hessian is provided to it, it discovers the structure from the constraint function alone. — *349/350 stress tests pass*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0184 · Eval-tier module and test file layout · 🔧 shelf
src/lloyd_v4/evals/three_channel_kg/
  __init__.py
  channels.py
  bordered.py
  primitives.py
  retrodiction_gate.py
  README.md

tests/
  test_three_channel_kg_exact.py
  test_three_channel_kg_retrodiction.py
  test_three_channel_kg_mutants.py
  test_three_channel_kg_provenance.py — *Eval-tier first*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0197 · Exact-ℚ retrodiction gate table · 🔧 shelf
A native build is not promotable until every row below passes with exact rational equality. No tolerances. No float comparisons. No sign erasure.

| Surface | Point | Expected K_G | κ_c | κ_s | κ_int | Why it is in the gate |
| x₁+x₂+x₃−3 | (1,1,1) | 0 | 0 | 0 | 0 | Flat zero-Hessian sanity check. |
| x₁x₂+x₂x₃−2 | (1,1,1) | 0 | 0 | 0 | 0 | Open-chain coupling can still be developable/flat. |
| x₁x₂+x₂x₃+x₃x₁−3 | (1,1,1) | 1/12 | 1/12 | 0 | 0 | Pure coupling positive curvature. |
| x₁x₂x₃−1 | (1,1,1) | 1/3 | 1/3 | 0 | 0 | Multilinear pure-coupling case. |
| x₃−x₁²−x₂² | (1,1,2) | 4/81 | 0 | 4/81 | 0 | Pure self positive curvature. |
| x₁²+x₂²+x₃²−1 | (3/5,4/5,0) | 1 | 0 | 1 | 0 | Sphere at rational point; avoids irrational coordinates. |
| x₃−x₁x₂ | (1,1,1) | −1/9 | −1/9 | 0 | 0 | Pure coupling negative curvature. |
| x₁²+x₁x₂+x₃²−3 | (1,1,1) | −3/49 | −1/49 | 1/49 | −3/49 | Keystone cancellation; interaction carries the result. |
| x₁²+x₂²−x₃² | (3,4,5) | 0 | 0 | 0 | 0 | Full-rank indefinite Hessian but developable cone; kills rank heuristics. | — *not promotable until every row below passes with exact rational equality*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`
- *restatement*: Exact retrodiction probe (KEYSTONES data + retrodiction_gate function) (U-0193, `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`)

### U-0218 · Extension to general directional coupler diagnostics · 🔧 shelf
The method extends beyond the symmetric MZI to the full coupled-mode theory constraint surface F(κ, Δβ, R) = 0, enabling diagnosis of: (a) Gap errors: detected via K_G deviation from baseline, with geometric sensitivity proportional to exp(−2γd) (exponentially higher at small gaps). (b) Cladding voids: detected via simultaneous perturbation of κ (reduced) and Δβ (increased), producing a distinctive K_G signature. (c) Thermal drift: detected via Δβ perturbation from transverse thermal gradients, producing a K_G shift proportional to the temperature gradient magnitude. (d) Combined faults: multiple simultaneous fault mechanisms produce composite K_G deviations that are additive in the curvature domain.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`
- *restatement*: Informal Claim 8: general directional coupler fault types (U-0336, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)

### U-0223 · Fault classification logic (fault signature) · 🔧 shelf
(a) Which invariant failed? Different invariants correspond to different physical conservation laws. A power invariant failure indicates energy is being dissipated, stored, or generated in an unaccounted manner. A phase invariant failure indicates reactive component degradation. A well-posedness condition failure indicates a fundamental structural change (approaching short or open circuit). (b) At which transposition did the failure occur? ... Failure at the forward transposition (Solve for Product) indicates the output is not consistent with the input and medium ... Failure at the first inverse transposition (Solve for Substrate) indicates the medium is not consistent with the input and output ... Failure at the second inverse transposition (Solve for Directive) indicates the driving force is not consistent with the medium and output ... (c) What is the magnitude of the discrepancy? The size of the invariant gap quantifies the severity of the fault. Small gaps may indicate degradation or drift. Large gaps indicate acute failure. (d) What does the coupling kernel reveal? When κ is small, the fault is occurring in a linear regime and K_spec identifies which spectral component (frequency, mode) is affected. When κ is large, the system is operating nonlinearly and K_hol characterises the coupling "curvature" ... The combination of (a), (b), (c), and (d) produces a fault signature that is specific to the fault category without requiring prior knowledge of that fault type.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0226 · Fault localization isolation protocol · 🔧 shelf
For a mesh of N_MZI Mach-Zehnder interferometers, the fault localization proceeds as follows: (a) For each MZI in the mesh: set all other MZIs to pass-through (θ = 0). Set the test MZI to an operating phase (e.g., θ = π/2). (b) Measure the cross-port power transfer T at the test MZI's output. (c) Compute K_G from the constraint equation F(r, θ, T) = 0 at the measured operating point, using the bordered Hessian formula. (d) Compare the computed K_G against the healthy baseline. A deviation exceeding a threshold flags the component as faulty.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`
- *restatement*: Informal Claim 5: isolation protocol (U-0330, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)
- *restatement*: Fault localization / isolation protocol (U-1018, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)
- *restatement*: Informal Claim 1: fault localization method (U-0322, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)

### U-0251 · Gate semantics: seven required equalities · 🔧 shelf
A passing implementation must prove all of these:

1. got.K_G == expected.K_G
2. got.κ_c == expected.κ_c
3. got.κ_s == expected.κ_s
4. got.κ_int == expected.κ_int
5. got.K_G == got.κ_c + got.κ_s + got.κ_int
6. got.K_G == −det(H_b)/q²
7. det(H_b) == Δ_c + Δ_s + Δ_m

Any mismatch is a hard failure. A warning is too soft. If this gate fails, the geometry-side spine remains fenced. — *hard failure*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0277 · General quadratic mixed surface setup · 🔧 shelf
For the general quadratic surface F=ax^2+by^2+cz^2+2fxy+2exz+2dyz-C, write H_{11}=2a, \quad H_{22}=2b, \quad H_{33}=2c, \quad H_{12}=2f, \quad H_{13}=2e, \quad H_{23}=2d.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0297 · Harmonisation via Reparameterisation (power-law fit, quantile matching) · 🔧 shelf
If the direct comparison reveals significant mismatch: (a) Power-law reparameterisation: fit a power-law mapping delta_1 = a · delta_2^b between the two systems' parameterisation variables. The parameters (a, b) characterise the rate difference between the systems. (b) Optimal monotonic reparameterisation (quantile matching): for each normalised profile value v in [0, 1], find the parameterisation values delta_1 and delta_2 at which the respective profiles equal v. The resulting mapping delta_1(delta_2) is the optimal monotonic reparameterisation. Apply this mapping and recompute the residual.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0317 · Informal claim 1 — method for diagnosing faults
A method for diagnosing faults in an engineered system, comprising: (a) acquiring sensor data from the system; (b) identifying a system triple comprising a Directive, a Substrate, and a Product from the sensor data; (c) computing a forward transposition and at least one inverse transposition of a coupling equation relating the three components; (d) evaluating closure of at least one physical invariant across the transposition frames; (e) determining the presence and category of a fault from the pattern and magnitude of any invariant discrepancy.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0319 · Informal Claim 11: fault localization system · 🔧 shelf
A system for localizing splitting ratio faults in a photonic computing mesh, comprising: a photonic test interface configured to sequentially isolate individual MZIs; a computational processor configured to compute the Gaussian curvature of the coupled-mode constraint surface for each MZI; and a diagnostic output module configured to report faulty components and their inferred splitting ratio errors. — *informal claims*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-0320 · Informal Claim 12: continuous monitoring configuration · 🔧 shelf
The system of claim 11, configured for continuous monitoring during mesh operation, wherein the K_G diagnostic is periodically computed during maintenance windows to detect progressive splitting ratio drift. — *informal claims*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-0321 · Informal Claim 13: mesh reconfiguration integration · 🔧 shelf
The system of claim 11, integrated with mesh reconfiguration protocols, wherein detection of a component fault triggers re-routing of computational paths around the degraded component. — *informal claims*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-0334 · Informal Claim 7: known-good-die screening application · 🔧 shelf
The method of claim 1, applied to screening photonic computing mesh components during manufacturing, wherein the K_G diagnostic is used to implement known-good-die selection by accepting components with K_G within the healthy baseline tolerance and rejecting components with K_G exceeding the fault threshold. — *informal claims*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-0335 · Informal claim 8 — computer-readable medium
A computer-readable medium containing instructions that, when executed by a processor, cause the processor to perform the method of claim 1.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-1100 · Lifted Compatibility Hypersurface · 🔧 shelf
**Lifted Compatibility Hypersurface:** Define F_joint(x₁, ..., xₙ, X) = Σᵢ Fᵢ(x)² − X². The zero set M = {(x, X) : F_joint = 0} is a codimension-1 object in Rⁿ⁺¹. X measures total residual mismatch: X² = Σ Fᵢ². Compatibility points are where X = 0.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-1102 · Local graph jets and induced (g,H) · 🔧 shelf
z=h(x,y),
with first jet
\alpha=h_x,
\qquad\beta=h_y,
and second jet
L=h_{xx},
\qquad M=h_{xy},
\qquad N=h_{yy},
the graph defining function is
F=z-h(x,y).
Then
g=(-\alpha,-\beta,1),
\qquad
H=\begin{pmatrix}-L&-M&0\\-M&-N&0\\0&0&0\end{pmatrix}.

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0411 · Method 2: Recursive Self-Audit (Closure Diagnostic) procedure · 🔧 shelf
The recursive self-audit comprises: Level 0: Compute the primary diagnostic (K_G, H, R, and profile characteristics) on the original constraint surface. Level n (n greater than or equal to 1): Identify three quantities from the Level n-1 outputs as a new triple. Construct the constraint relating these three quantities. Compute K_G on this meta-constraint surface. This produces the Level n diagnostic value. Termination: The recursion terminates when |K_G^n - K_G^(n-1)| falls below a specified tolerance, indicating no new non-trivial geometric content is being extracted.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`
- *restatement*: Claim 5 (U-0080, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`)

### U-0413 · Method 4: Cross-Domain Equivalence Detection — Profile Extraction · 🔧 shelf
Two systems with different physical implementations may share the same underlying coupling geometry. The cross-domain equivalence method detects such shared structure by comparing the geometric profiles of the two systems' constraint surfaces. For each system, compute the K_G profile as a function of a common parameterisation variable (for example, distance from a critical point, operating condition, or normalised input level). Normalise each profile to the range [0, 1] by dividing by the maximum value.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`
- *restatement*: Claim 9 (U-0084, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`)

### U-0415 · Minimal exact-ℚ reference implementation (kg_three_channel_from_gH) · 🔧 shelf
from fractions import Fraction as Q


def kg_three_channel_from_gH(g, H):
    """Exact three-channel signed Gaussian curvature for n=3...."""
    g1, g2, g3 = map(Q, g)
    H11 = Q(H[0][0]); H22 = Q(H[1][1]); H33 = Q(H[2][2])
    H12 = Q(H[0][1]); H13 = Q(H[0][2]); H23 = Q(H[1][2])
    q = g1*g1 + g2*g2 + g3*g3
    if q == 0:
        raise ValueError("singular stratum: gradient is zero, K_G undefined")
    den = q*q
    delta_c = (g1*g1*H23*H23 + g2*g2*H13*H13 + g3*g3*H12*H12 - 2*g1*g2*H13*H23 - 2*g1*g3*H12*H23 - 2*g2*g3*H12*H13)
    delta_s = -(g1*g1*H22*H33 + g2*g2*H11*H33 + g3*g3*H11*H22)
    delta_m = 2*(g1*g2*H12*H33 + g1*g3*H13*H22 + g2*g3*H11*H23)
    kappa_c = -delta_c / den
    kappa_s = -delta_s / den
    kappa_int = -delta_m / den
    K_G = kappa_c + kappa_s + kappa_int
    bordered_det = delta_c + delta_s + delta_m
    assert K_G == -bordered_det / den
    return {"K_G": K_G, "kappa_c": kappa_c, "kappa_s": kappa_s, "kappa_int": kappa_int, "delta_c": delta_c, "delta_s": delta_s, "delta_m": delta_m, "bordered_det": bordered_det, "q": q} — *minimal exact-ℚ reference implementation*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0419 · Monomial hypersurface F=x^a y^b z^c-1 · 🔧 shelf
Consider F=x^a y^b z^c-1 at a regular point on the surface, with positive integer exponents and nonzero coordinates. On F=0, define q=\left(\frac{a}{x}\right)^2+ \left(\frac{b}{y}\right)^2+ \left(\frac{c}{z}\right)^2.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0423 · Multi-domain (domain-independent module) embodiment · 🔧 shelf
In a further embodiment, the system is configured for multiple engineering domains (electrical, mechanical, chemical, industrial) by providing domain-specific implementations of the coupling operation ⊕ and its inverses, while the transposition engine, invariant evaluation, coupling kernel computation, and fault classification modules remain domain-independent.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0445 · Negative tests M1-M10 · 🔧 shelf
The test suite should include mutations proving that these fail:

M1. Replace signed K_G with a non-negative square/proxy.
M2. Return K_G without returning κ_c, κ_s, κ_int.
M3. Use the naive mirrored κ_s formula.
M4. Drop Δ_m.
M5. Flip the bordered-Hessian sign.
M6. Treat rank(H_s) > 0 as implying κ_s ≠ 0.
M7. Treat H_c = 0 / H_s = 0 cases as generic rather than pure-case reductions.
M8. Allow float tolerance to mask a rational mismatch.
M9. Compute g,H by hand in the real path rather than through typed differentiation primitives.
M10. Promote eval-tier success directly to substrate without provenance review.

The keystone row should kill M1, M2, M4, and M5. The cone row should kill M6. A deliberately chosen self-curved surface should kill M3. — *must fail*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0461 · Operating Envelope Constraint OE-5 · 🔧 shelf
Filed as Operating Envelope Constraint OE-5 (note: this OE-5 is distinct from the decomposition coordinate-dependence OE-5). Every regression-fitted constraint surface in the existing TEP/CMAPSS pipelines is a Monge patch and cannot access the regime where both κ_c > 0 and κ_s > 0. Physics-derived implicit constraint equations are required for full hierarchy diagnostics including any AF-related monitoring.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

### U-0524 · Promotion checklist · 🔧 shelf
The geometry-side fence can only be reconsidered after all are true:

[ ] Exact monomial n=3 implementation exists in eval tier.
[ ] Gradient/Hessian are produced by typed primitives, not hand-supplied in the native path.
[ ] Retrodiction gate passes exactly in ℚ.
[ ] Independent bordered-Hessian determinant cross-check passes.
[ ] Shape-operator closed forms match monomial forms on randomized exact rational cases.
[ ] Negative tests fail the known bad substitutes.
[ ] Singular strata refuse loudly.
[ ] Basis-dependence caveat is present in docs.
[ ] HR138 is relabelled as κ_c-special-case evidence.
[ ] Theorem 8.1 is not frozen until the full three-channel gate passes.
[ ] Substrate promotion is separately signed off.

The shorter strategic sentence:

The native geometry object is not a scalar upgrade; it is a provenance-bearing, signed, exact-ℚ, three-channel observable whose keystone proof is the −3/49 interaction regime. — *reconsidered after all are true*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0536 · Provenance obligations checklist · 🔧 shelf
A native V4/Cella computation must record:

surface expression/source
point
V4 primitive used for gradient
V4 primitive used for Hessian
Hessian split operation
bordered determinant operation
channel determinant components
final additivity check
exact-ℚ equality checks
trace/provenance id

The result is `substrate_derived` only if the observable can be traced through these primitives. A mathematically correct formula pasted into the repo is still merely a named-equation fallback if the provenance chain is absent. — *substrate_derived only if traceable*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0546 · QSqrt exact carrier for the radical (odd) sector · 🔧 shelf
`QSqrt` is implemented and gate-certified (14/14 ×2), so odd-order invariants are now exactly computable in the engine for the first time. — *gate-certified*

Source: `cella:archive/pre-canon/LEADS.md`
- *restatement*: QSqrt odd-sector engine implementation (U-1182, `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`)

### U-0558 · Reference implementation (channel_density / sigma_numerator / channel_vector / gauge_H) · 🔧 shelf
def channel_density(g, H, r, t, u): ... def q_of(g): return sum(x*x for x in g)
def sigma_numerator(g,H,r): return channel_density(g, H, r, Q(1), Q(1))   # σ_r = this / q^((r+2)/2)
def channel_vector(g,H,r): ... a = solve(V, y); return {(p, r-p): a[p] for p in range(r+1)}
def gauge_H(g,H,a): return [[H[i][j]+g[i]*a[j]+a[i]*g[j] for j in range(len(g))] for i in range(len(g))]
(`det`, `solve`, `PHP`, `e2` are in the harness.) The channel vector is recovered exactly by solving a Vandermonde system on the homogeneous-degree-r polynomial — works for any `n, r`.

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-1190 · Reference-gradient normalisation · 🔧 shelf
Reference-gradient normalisation (Section 10.2 of the paper) is also implemented: store the median gradient from baseline data and use it as a fixed denominator for all subsequent windows. This isolates structural coupling changes from operating-point drift. — *implemented*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-0602 · Shape operator and its channel split · 🔧 shelf
n = g/|g|
P = I − nnᵀ = I − ggᵀ/q

`P` projects onto the tangent plane. The implicit-surface shape operator, restricted to the tangent plane, is:

Ŝ = −(1/|g|) P H P

Split it by the same Hessian split:

Ŝ_c = −(1/|g|) P H_c P
Ŝ_s = −(1/|g|) P H_s P
Ŝ   = Ŝ_c + Ŝ_s — *shape-operator equivalence*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`
- *restatement*: Shape operator decomposition (U-0603, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`)

### U-0631 · System embodiment (diagnostic system architecture) · 🔧 shelf
(a) Sensor input module: One or more sensors measuring the physical quantities corresponding to the Directive, Substrate, and Product of the system under diagnosis ... (b) Computational processor: A digital processor (microcontroller, DSP, FPGA, or general-purpose computer) programmed to execute Steps 2 through 9 of the method described above ... (c) Diagnostic output module: A display, data logging system, alarm system, or communication interface that presents the diagnostic results ... (d) Software module: Software executing the diagnostic algorithm, comprising: a triple definition module ...; a coupling computation module that implements ⊕ and its inverse operations ⊖_D and ⊖_S ...; a transposition engine that computes all three transpositions from sensor data; an invariant evaluation module ...; a coupling kernel computation module that computes K_spec, K_hol, and κ ...; a fault classification module ...

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`
- *restatement*: Informal claim 6 — diagnostic system (U-0331, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`)

### U-0632 · System Embodiment (four modules) · 🔧 shelf
The methods of the invention may be implemented as extensions to the diagnostic system described in the parent application, comprising: (a) An intrinsic geometry module that computes K_G, H, and R from the coupling equation and sensor data, using the bordered Hessian computation described in Method 1. (b) A recursive audit module that applies the diagnostic to its own outputs, iterating until convergence and producing the closure tuple, as described in Method 2. (c) A centrifuge module that systematically tests all role assignments and outputs the natural coupling, degeneracy pattern, and complexity class, as described in Method 3. (d) A cross-domain comparison module that compares K_G profiles of two or more systems, performs harmonisation via quantile matching, and classifies system pairs as geometrically identical, parametrically different, or structurally different, as described in Method 4. These modules may operate independently or in combination with the diagnostic method of the parent application. The intrinsic geometry module (a) may be used as a standalone diagnostic without requiring the transposition engine or invariant closure evaluation of the parent application.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0633 · System embodiment: photonic fault-localization diagnostic system · 🔧 shelf
(a) A photonic constraint module that encodes the coupled-mode theory constraint equation F(κ, Δβ, R) = 0 and the MZI constraint equation F(r, θ, T) = 0, computes their partial derivatives analytically, and evaluates the bordered Hessian at measured operating points. (b) A mesh localization module that implements the isolation protocol, sequentially testing each MZI in a cascaded mesh and computing K_G for each component. (c) A fault classification module that compares each component's K_G against the healthy baseline, flags deviations exceeding a noise-floor-derived threshold, and reports the inferred splitting ratio error via the parabolic calibration curve. (d) A screening integration module that interfaces with wafer-level test equipment to provide known-good-die screening based on per-component K_G signatures, outputting accept/reject decisions and per-component quality scores for each mesh on a wafer. (e) A cross-domain validation module that confirms the diagnostic is measuring genuine constraint geometry by comparing photonic K_G profiles against profiles from unrelated physical systems, using the cross-domain equivalence method of the second parent application.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-0642 · The Lloyd Framework (constraint-surface diagnostic) · 🔧 shelf
The Lloyd Framework models any system governed by a constraint equation F(x₁, ..., xₙ) = 0 as an implicit hypersurface in variable space. The Gaussian curvature K_G (for n = 3) or Gauss-Kronecker curvature K (for general n) of this surface provides a coordinate-independent measure of the coupling geometry. Monitoring K over time detects coupling changes — including changes invisible to conventional single-channel or linear multivariate diagnostics. — *validated, verified by independent computational systems*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

### U-1247 · The Solution — variable elimination via implicit function theorem · 🔧 shelf
Eliminate the variable with the largest gradient component using the implicit function theorem to obtain an explicit surface z = f(x, y). Compute curvature from the explicit formula. — *PROPOSED, NOT YET VALIDATED — Tier 2*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

### U-1280 · Variant A (Single best projection) · 🔧 shelf
Eliminate argmax|g_i|. Simplest. Falls back to bordered Hessian if g_k ≈ 0. — *PROPOSED, NOT YET VALIDATED — Tier 2*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

### U-0683 · Variant B (Stability-weighted ensemble — "two lights") · 🔧 shelf
Compute from all three eliminations, weight by w_k = |g_k|²/|∇F|². Best-conditioned projection dominates. Weighted average is exact (K_G is intrinsic). — *PROPOSED, NOT YET VALIDATED — Tier 2*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`


## Worked-Results

### U-0868 · 2A. Schwarzschild Photon Sphere (4D lift, k=2)
### 2A. Schwarzschild Photon Sphere (4D lift, k=2)
- Variables: [r, B, M, X] where B = b² = (L/E)²
- Conditions: circular null orbit (B(r−2M) − r³ = 0) + extremum (Br − 3r³ = 0)
- Critical point: r = 3M, B = 27M²
- Eigenvalues: [−2.000, ~0, 216.0, 1836.0]
- Rank: 3, Signature: (++−0), H_XX: −2.000000
- Aspect ratio: 2.91 (condition number of pair J)
- Coupling graph: 2/3 edges (r-M coupling absent at symmetric point)
- Null eigenvector: mass-scaling direction confirmed — *confirmed*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0869 · 2B. Schwarzschild ISCO (5D lift, k=3)
### 2B. Schwarzschild ISCO (5D lift, k=3)
- Variables: [r, E, x, a, X] where x = Lz − aE, evaluated at a = 0
- Conditions: circular orbit (F₀) + radial extremum (F₁) + marginal stability (F₂)
- Critical point: r = 6M, E = 2√2/3, x = 2√3
- Eigenvalues: [−2.000, ~0, 58.697, 18271.4, 18749659.2]
- Rank: 4, Signature: (+++−0), H_XX: −2.000000
- Aspect ratio: 565.3 (√(18749659/58.7))
- Coupling graph: 3/3 edges in spatial block
- Null eigenvector: [0.837, 0.008, 0.483, −0.256, 0.000] — mass-scaling direction, r/x ≈ √3 confirmed — *confirmed*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0003 · 2C. Morris-Thorne Wormhole Throat (4D lift, k=2)
### 2C. Morris-Thorne Wormhole Throat (4D lift, k=2)
- Variables: [r, b₀, Φ₀, X] (throat radius, shape parameter, redshift)
- Rank: 3, Signature: (++−0), H_XX: −2
- Aspect ratio: 3.8
- Coupling graph: 3/3 edges

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0870 · 2D. Kerr Photon Orbits (4D lift, k=2)
### 2D. Kerr Photon Orbits (4D lift, k=2)
- Variables: [r, u, a, X] where u is related to impact parameter via spin curve
- Conditions: null orbit (u² − r³ = 0) + spin constraint (2au − r²(3−r) = 0)
- At a = 0: both branches merge to Schwarzschild r = 3M (Investigation 1 confirmed)
- Coupling graph transition: at a = 0, H_{u-a} = 0.000 (edge absent). At a = 0.01, H_{u-a} = 0.413 (edge activates). The u-a edge is the one that turns on when spin breaks spherical symmetry.
- H_XX = −2.0000 at every spin tested — *confirmed*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0871 · 2E. Kerr ISCO (5D lift, k=3)
### 2E. Kerr ISCO (5D lift, k=3)
- Variables: [r, E, x, a, X]
- Conditions: F₀ (circular orbit), F₁ (radial extremum), F₂ (marginal stability)
- At a = 0: merges to Schwarzschild ISCO (Investigation 1 confirmed)
- H_XX = −2.0000 at every spin tested — *confirmed*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0872 · 2F. Rayleigh-Bénard Convection Onset (4D lift, k=2) — NON-GR
### 2F. Rayleigh-Bénard Convection Onset (4D lift, k=2) — NON-GR
- Variables: [Ra, k, Ta, X] (Rayleigh number, wavenumber, Taylor number, mismatch)
- Conditions: marginal stability (Ra·k² − (π²+k²)³ − π²Ta = 0) + critical wavenumber ((π²+k²)²(2k²−π²) − π²Ta = 0)
- Critical point at Ta = 0: Ra_c = 27π⁴/4 ≈ 657.51, k_c = π/√2 ≈ 2.221
- Eigenvalues: [−2.0, ~0, 243.52, 7585687]
- Rank: 3, Signature: (++−0), H_XX: −2.000000
- Aspect ratio: 176.5
- Coupling graph: 2/3 edges (same structure as Schwarzschild photon sphere)
- **Null axis alignment: |cos θ| = 1.000000** (perfect alignment with rotation-parameter family tangent)
- Family tangent predicted analytically: (dRa/dTa, dk/dTa, 1) = (2, √2/(9π³), 1)
- Pair Jacobian: det(J) = 9610.5, condition number = 394.6
- Engine vs analytical Hessian max diff: 4.66 × 10⁻⁹ (cross-check confirms engine accuracy)
- All 7 theorem checks: PASS
- Rotation sweep Ta = 0 to 10000: H_XX = −2 and signature preserved everywhere (Ta ≥ 1000 shows tolerance artefact where null eigenvalue ~10⁻⁸ crosses relative threshold, but ratio to next eigenvalue is 10⁹:1) — *PASS*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0017 · Appendix B mixed-surface cross-check
The mixed surface x₁² + x₁x₂ + x₃² − 3 at (1,1,1) produces: κ_c = −1/49 = −0.02041 (coupling and self cancel); κ_s = +1/49 = +0.02041; κ_int = −3/49 = −0.06122 (interaction is the sole contributor to K_G). All values match the paper's analytical derivation to machine precision. This surface represents a regime where individual-component nonlinearity and inter-variable coupling mask each other geometrically — a condition uniquely identifiable through κ_int that would be invisible to any method examining coupling or self-curvature in isolation. — *match the paper's analytical derivation to machine precision*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-0048 · Case split: Q not proportional to identity
For any nonzero H_c, Q is not proportional to the identity:

- **Unequal cross-derivatives:** H_c² has unequal diagonal entries, preventing Q from being scalar.
- **Equal cross-derivatives:** H_c² has identical diagonal entries BUT nonzero off-diagonal entries (products of distinct cross-derivatives), which again prevents Q from being a scalar multiple of I.

Both cases covered in v3 (the original paper only addressed the unequal case). — *PROVEN — Tier 1*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T4_Gradient_Irreducibility/Gradient_Irreducibility.md`

### U-0807 · Codim ≥ 2 constraint systems
Codim ≥ 2 constraint systems | OPEN (gaps mapped by the weld survey) | 2 | Real sensor networks are systems, not one hypersurface. The single biggest applied unlock; nothing currently covers it. **Portfolio priority #1.** | L1/L2 core — *OPEN (gaps mapped by the weld survey)*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

### U-0921 · Computation time performance figures
Demonstrated performance: 6 MZIs diagnosed in 0.04 seconds; 2,352 couplers diagnosed in 1.3 seconds (1,860 couplers/second); estimated 1.1 seconds for a 64×64 mesh (∼2,048 MZIs). — *Demonstrated performance (estimated figure noted separately for the 64x64 case)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`
- *restatement*: Computation time benchmarks for the bordered Hessian diagnostic (U-0093, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)

### U-0100 · Constraint surface characterisation across five photonic presets
(a) Synchronous coupler: K_G = 2.5×10⁻⁴ (flat baseline, Class 1). The near-zero K_G confirms the locally cylindrical geometry at the design point. (b) Asynchronous coupler: K_G = −336.5 (saddle geometry, Class 1). The K_G ∝ 1/Δβ² relationship directly quantifies fabrication sensitivity as a geometric invariant. (c) Kerr nonlinear coupler: K_G = 0.030 (bowl geometry, Class 1). The closure concentration ratio of 263 indicates that single-point K_G captures only 0.4% of total geometric content; the recursive closure pipeline of the second parent application is essential. (d) Lossy coupler: K_G = 1.958 (bowl geometry, Class 1). Loss-stable diagnostic. (e) Ring resonator at critical coupling: K_G = 1.388 (bowl geometry, Class 2). The K_G spike to −418.7 at the critical coupling condition (a = t) geometrically identifies the singularity and the principal escape direction.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`
- *restatement*: Constraint surface characterisation across coupler physics (U-0099, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

### U-0110 · Counterexample: the cone x² + y² − z² = 0 (D-12) · 🔧 shelf
The cone x² + y² − z² = 0 has:
- K_G = 0 everywhere (it is a ruled/developable surface)
- Essential dimension 3 = n (the polynomial is algebraically irreducible — no affine substitution reduces it)

The cone is swept by straight lines through the origin. All ruled surfaces have K_G = 0 (they are developable). But ruled surfaces are NOT characterised by low essential dimension. — *FALSIFIED BY CONE (D-12)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

### U-0129 · Cross-domain validation of K_G against unrelated physical systems
The photonic directional coupler constraint surface is geometrically equivalent to quantum Rabi oscillations (RMS = 0.016), confirming that both are SU(2) rotations. It is structurally different from Van der Waals criticality (RMS > 1.0) and ideal gas coupling (RMS = 0.274), confirming discriminative power.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`
- *restatement*: Informal Claim 10: cross-domain validation (U-0318, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)

### U-0137 · CWRU decomposed fault detection
Normal: κ_c mean −0.446, κ_s mean −0.0002, κ_c/K_G ratio 1.000. IR fault 21mil: κ_c mean −0.378, κ_s mean −0.048, κ_c/K_G ratio 0.882. Normal bearing operation is 100% coupling-dominated. Self-curvature is negligible (κ_s = −0.0002). All constraint surface geometry arises from inter-channel coupling. The inner race fault introduces self-curvature that didn't exist before (κ_s: −0.0002 → −0.048, a 250× increase). The fault creates individual-channel nonlinearity. The coupling ratio drops from 1.000 to 0.882. The framework classifies this as a coupling fault — the inter-variable coupling structure has changed. — *diagnostic findings*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`
- *restatement*: D-9: Normal Bearing Operation is 100% Coupling-Dominated (U-0143, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/CWRU_Empirical_Validation/README.md`)
- *restatement*: Fault Introduction Creates Self-Curvature (U-0225, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/CWRU_Empirical_Validation/README.md`)

### U-0138 · CWRU scalar K_G fault detection
All fault types detected at STRONG significance level (KS p-value < 0.001). Normal baseline K_G mean −0.454. Inner race 7mil (smallest): KS 0.441, Cohen's d 1.117, K_G → −0.219, Flattens (toward 0). Inner race 21mil (severe): KS 0.225, Cohen's d 0.150, K_G → −0.422, Flattens (mild). Ball 7mil (smallest): KS 0.289, Cohen's d 0.324, K_G → −0.525, Deepens (more negative). Outer race 7mil (smallest): KS 0.212, Cohen's d 0.173, K_G → −0.416, Flattens (mild). Different fault types shift K_G in different directions. Inner race faults flatten the constraint surface; ball faults deepen it. This geometric signature discriminates fault type without training data. — *STRONG significance level (KS p-value < 0.001)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-0149 · Decomposition identity verification across test surfaces
Verified on 17 physicist test surfaces locally, then 12 surfaces via live MCP tools. Every identity holds to machine precision. Table: V = IR (Ohm) K_G=−5.95e-4, κ_c=−5.95e-4, κ_s=0, κ_int=0, Δ=4.3e-19, dominant coupling (100%); x·y·z = 1 K_G=+0.333, κ_c=+0.333, κ_s=0, κ_int=0, Δ=2.2e-16, dominant coupling (100%); P = ½ρv² K_G=−1.58e-8, κ_c=−1.58e-8, κ_s=~0, κ_int=0, dominant coupling (100%); C = BW·log(1+SNR) K_G=−5.77e-6, κ_c=−5.77e-6, κ_s=~0, κ_int=0, dominant coupling (100%); P = I²R K_G=−4.55e-5, κ_c=−4.55e-5, κ_s=0, κ_int=0, dominant coupling (100%); ω² = k² + m² (KG massive) K_G=−3.85e-8, κ_c=0, κ_s=−3.85e-8, κ_int=0, Δ=1.2e-18, dominant self (100%); Diode e^(V/Vt) K_G=−3.11e-2, κ_c=−17.97, κ_s=+17.94, κ_int=~0, Δ=2.5e-11, dominant coupling (50%); GR Schwarzschild K_G=−2.89e-14, κ_c=−6.94e-14, κ_s=+4.05e-14, κ_int=~0, Δ=1.2e-25, dominant coupling (63%); van der Waals K_G=−0.125, κ_c=−0.125, κ_s=0, κ_int=~0, Δ=2.8e-17, dominant coupling (100%); z = x²y + xy² K_G=−0.033, κ_c=−0.044, κ_s=+0.011, κ_int=~0, dominant coupling (80%); x₁²+x₁x₂+x₃²−3 (mixed) K_G=−3/49, κ_c=−1/49, κ_s=+1/49, κ_int=−3/49, dominant interaction (60%); Y = X + H (flat) K_G=0, κ_c=0, κ_s=0, κ_int=0, dominant none. — *verified to machine precision*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-0174 · Empirical support tally
21/21 polynomial test surfaces consistent with the original conjecture (before cone was identified). The cone was already in the test suite as Test 1.3.1 but wasn't in the essential dimension table. Adding it: 21/22 consistent, 1 counterexample (the cone). — *Empirical Support*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

### U-0987 · Essential dimension collapse 3→1
Essential dimension drops 3 → 1 — *OBSERVATION (single surface)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

### U-0200 · Example 1: Intrinsic Geometric Diagnostics (Nonlinear Regime, semiconductor diode)
System: A semiconductor diode operating at V = 0.65 V, I = 72 mA, with thermal voltage S = 0.026 V. The coupling equation is F(V, I, S) = I - I_0(e^(V/S) - 1) = 0. Step 1: Compute the partial derivatives of F at the operating point. Step 2: Compute the bordered Hessian BH and gradient magnitude |gradF|. Step 3: K_G = det(BH) / |gradF|^4 = 0.105 (positive, indicating bowl geometry). Step 4: Isotropy ratio R = 1.000 (one component -- current I -- enters linearly, confirming it is the linear passenger). Step 5: det(H_F) = 0 → Class 1 coupling. Diagnosis: The positive K_G indicates the coupling is in a stable nonlinear regime. The isotropy ratio identifies current as the linear passenger. The Class 1 classification is consistent with the diode equation structure (I enters linearly; V and S enter nonlinearly via the exponential).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0201 · Example 1: Power Factor Fault in an AC Motor Circuit (Linear Regime)
System: 240V single-phase AC supply feeding an induction motor rated at 1800W. Sensor data: V = 240 V RMS, I = 10 A RMS. Step 2 — Triple identification: D = V = 240 V, S = Z (unknown), P = I = 10 A. Step 3 — Coupling: V = IZ (Ohm's law for AC circuits). Step 5 — Solve for Substrate: Z = V/I = 240/10 = 24 Ω (magnitude only). Step 7 — Invariant check: Apparent power S = VI = 2400 VA. Expected real power from rated load: 1800 W. The power invariant does not close: 2400 ≠ 1800. Gap = 600 VA. Step 8 — Coupling kernel: System is linear (κ ≈ 0). K_spec reveals complex impedance with phase angle θ = arccos(1800/2400) = 41.4°. Full impedance: Z = 18 + j15.87 Ω. Step 9 — Fault classification: Power invariant failure at the Solve-for-Substrate transposition. Phase relationship is nonzero. Diagnosis: reactive power component present (power factor = 0.75). Reactive power Q = 1590 VAR. Fault category: excessive reactive loading. Step 10 — Output: Fault detected. Category: power factor degradation. Severity: moderate (power factor 0.75). Regime: linear. Recommended action: power factor correction (capacitor sizing calculable from the reactive power value).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0202 · Example 1: Single Fault Localization in a 4×4 Clements Mesh
System: A 4×4 Clements mesh comprising 6 MZIs arranged in 4 layers. MZI_4 has a splitting ratio fault of r = 0.55 (design value 0.50). All other MZIs have r = 0.50. Step 1: Set all MZIs except MZI_0 to pass-through (θ = 0). Set MZI_0 to θ = π/2. Measure T. Compute K_G = −0.00103 (healthy baseline). Result: MZI_0 cleared. Step 2: Repeat for MZI_1 through MZI_3. All return K_G ≈ −0.00103. Result: MZI_1, MZI_2, MZI_3 cleared. Step 3: Test MZI_4. Compute K_G = 0.02328 (deviation of 0.02431 from baseline, exceeding threshold of 0.002). Result: MZI_4 flagged as faulty. Step 4: Test MZI_5. Compute K_G ≈ −0.00103. Result: MZI_5 cleared. Localization accuracy: 6/6 correct. The faulty MZI is identified and all healthy MZIs are cleared. Total computation time: 0.04 seconds.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-0203 · Example 2: Multiple Simultaneous Faults
System: Same 4×4 Clements mesh. MZI_1 has r = 0.54, MZI_4 has r = 0.47. All other MZIs have r = 0.50. The isolation protocol tests each MZI individually. MZI_1 returns K_G deviating from baseline; MZI_4 returns K_G deviating from baseline; all other MZIs return K_G consistent with baseline. Both faults are correctly localized, all healthy MZIs are correctly cleared. Score: 6/6 correct. The K_G signatures do not interfere because the diagnostic is computed independently for each component.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-0205 · Example 2: Recursive Self-Audit (Landau theory of phase transitions)
System: Landau theory of phase transitions, F(phi, T, h) = (T - T^c)phi + phi^3 - h = 0. Level 0: At the critical point (phi → 0, T = T^c), K_G^0 = 1.000. Class 1 (h is linear passenger). Level 1: Construct the meta-constraint from the Level 0 outputs (K_G, distance from critical point tau, profile parameter b). The meta-surface F^1(K, tau, b) = K·(4tau^2 + b*tau + 1)^2 - 1 = 0 has K_G^1 = 0.155. Class 2 (no linear passenger at the meta-level). Class transition detected: The coupling is Class 1 at Level 0 but Class 2 at Level 1. The recursive self-audit reveals hidden complexity not visible to single-pass analysis. Closure tuple: (1.000, 0.155, 3, approximately equal to 0).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0207 · Example 3: Exact Invariance Under Imperfect Isolation
System: Same 4×4 Clements mesh. MZI_0 is under test. A neighbouring MZI has a residual phase offset of 0.1 rad (imperfect pass-through), contributing 0.25% residual coupling to the measured output T. The perturbation in T shifts the measured cross-port power by approximately 0.0025. However, because ∂²F/∂T² = ∂²F/∂T∂r = ∂²F/∂T∂θ = 0 (T enters linearly), the computed K_G changes by 1.3 × 10⁻¹³. The diagnostic result is unaffected. The exact invariance under T perturbation is confirmed. — *confirmed*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`
- *restatement*: Numerical verification of exact invariance under residual coupling (U-0456, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)

### U-0208 · Example 4: Cross-Domain Equivalence (Van der Waals gas vs Curie-Weiss magnet)
System A: Van der Waals gas near its critical point. K_G profile computed as a function of reduced temperature. System B: Curie-Weiss magnet near the Curie point. K_G profile computed as a function of reduced temperature. Direct comparison: RMS mismatch = 0.35 (significant). After harmonisation: K_G profiles match to RMS < 10^-4. The two systems are parametrically different but geometrically equivalent -- they share the same constraint surface shape despite being different physical systems. Both exhibit K_G → 1 at the critical point (a universal geometric invariant of critical phenomena).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0209 · Example 4: Scaling Law Impact
A photonic foundry produces MZIs with splitting ratio standard deviation σ = 0.05. Using the Hamerly scaling law ε_c = (2/3)Nσ²: Without screening: At N = 64, ε_c = 0.107. The maximum practical mesh dimension for this error budget is N ≈ 64. With K_G screening: All components with |Δr| > 0.02 are identified and removed. The effective σ of the screened population drops to approximately 0.019. At this σ, the same error budget (ε_c = 0.107) supports N ≈ 450 — a 7× improvement in the scaling ceiling.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-0233 · First non-multilinear power case a=2,b=1,c=1
The first non-multilinear power case a=2,b=1,c=1 gives, at (1,1,1), K_G=2/9, \qquad \kappa_c=1/3, \qquad \kappa_s=0, \qquad \kappa_{int}=-1/9. So increasing a single power creates interaction curvature even when the total remains positive.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0262 · Gauge transport on the keystone · 🔧 shelf
A defining-function gauge $\widetilde F=\mu F$ with $\mu(p)=1$ and $a=\nabla\log\mu(p)$ fixes the gradient and shifts the Hessian by
\[
\widetilde g=g,\qquad \widetilde H=H+ga^{\mathsf T}+ag^{\mathsf T}.
\]
Writing the gauge vector as $a=(u,v,w)$ on the keystone surface above, the channels transport by the exact rational laws
\begin{align*}
\kc(u,v,w)&=\tfrac1{49}\bigl(12uv+6uw+18vw+6w-1\bigr),\\
\ks(u,v,w)&=\tfrac1{49}\bigl(12uv+6uw+3u+18vw+13v+2w+1\bigr),\\
\kint(u,v,w)&=-\tfrac1{49}\bigl(24uv+12uw+3u+36vw+13v+8w+3\bigr),
\end{align*}
and for every rational gauge vector
\[
\kc(u,v,w)+\ks(u,v,w)+\kint(u,v,w)=-\tfrac3{49}.
\]
The channel triple therefore moves inside the affine zero-sum plane $\Delta\kc+\Delta\ks+\Delta\kint=0$ while the Gaussian curvature is held fixed, concretely realising the kernel of the reduction $\Sigma$ (§6) and the gauge transport of §7. The pure coupling channel is pinned, $\kc=-\tfrac1{49}$, exactly on the locus
\[
w(u+3v+1)+2uv=0,
\]
so channel pinning is a structural condition on the gauge, not an accident: a generic gauge moves every channel, a special gauge fixes a chosen one. — *[symbolic]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

### U-0267 · Gauge-shifted Hessian for the keystone
\[\widetilde H=\begin{pmatrix}2+6u&1+u+3v&2u+3w\\1+u+3v&2v&2v+w\\2u+3w&2v+w&2+4w\end{pmatrix}.\]

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0310 · I.4 A_c keystone anchor (THE GATE) · 🔧 shelf
On `F = D²+DS+P²−3` at `(1,1,1)`: `κ_c^(P,D,S) = (−25/196, −1/441, −1/49)`, `A_c = 42793/1555848`. Every downstream instrument is gated against this exact value. `[computer-verified]`. CALC-02/15a. — *[computer-verified]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- *restatement*: CALC-02 A_c retrodiction (THE GATE) (U-0896, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

### U-1058 · Investigation 1: Schwarzschild Limit (a → 0)
### Investigation 1: Schwarzschild Limit (a → 0)
**Result:** Both prograde and retrograde Kerr branches coalesce smoothly to Schwarzschild values.

Photon convergence (max |λ_pro − λ_Schw|):
- a = 0.001: 3.0
- a = 0.01: 30.0
- a = 0.1: 288

ISCO convergence (max |λ_pro − λ_Schw|):
- a = 0.001: 7.7 × 10⁴
- a = 0.01: 7.6 × 10⁵
- a = 0.1: 6.5 × 10⁶

All H_XX = −2.0000 at every spin value for both photon and ISCO, prograde and retrograde.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-1059 · Investigation 2: Extremal Limit (a → 1)
### Investigation 2: Extremal Limit (a → 1)
**Result:** Cones survive with finite geometry. Position degenerates but eigenstructure doesn't.

Photon orbit at a = 0.9999999 (ε = 10⁻⁷):
- λ_min → 3.70, λ_max → 56.4 (finite limits, cone doesn't collapse)
- r − r_h → 6.92 × 10⁻⁵ (position approaching horizon)
- Aspect ratio → 3.90

ISCO at a = 0.9999999:
- λ₁ → 1.35, λ₂ → 42.0, λ₃ → 465.3 (all finite)
- r − r_h → 6.97 × 10⁻³

Power-law exponents (λ ~ (1−a)^α): λ_min: Photon α 0.155, ISCO α 0.177, same class YES. λ_max: Photon α 0.090, ISCO α 0.358, same class NO. |det J|: Photon α 0.596, ISCO α 0.983, same class NO. r − r_h: Photon α 0.547 ≈ 1/2, ISCO α 0.354 ≈ 1/3, same class NO.

The r − r_h exponents recover known GR asymptotics: Photon: r_pro − r_h ~ (1−a)^(1/2) from the horizon formula (both go as √ε). ISCO: r_ISCO − r_h ~ (1−a)^(1/3) from the Bardeen formula (cube root in Z₁). The 1/2 vs 1/3 difference means photon orbits and ISCOs approach extremality in different universality classes. ISCO |det J| ~ (1−a)^0.983 ≈ (1−a)¹ — the triple-constraint Jacobian loses regularity at a rate almost exactly proportional to distance from extremality. — *numerical fits with R² ~ 0.99, not analytical derivations*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-1060 · Investigation 3: Null Eigenvector (Mass-Scaling)
### Investigation 3: Null Eigenvector (Mass-Scaling)
**Result:** The null eigenvector at Schwarzschild has zero X-component and aligns with the mass-scaling direction.

Photon null eigenvector at a = 0: [0.343, 0.891, −0.297, 0.000] in [r, u, a, X]
- X-component = 0 (exactly, to machine precision)
- The direction is tangent to the r = 3M, u = 3√3·M family parameterised by M

ISCO null eigenvector at a = 0: [0.837, 0.008, 0.483, −0.256, 0.000] in [r, E, x, a, X]
- X-component = 0 (exactly)
- r/x ratio ≈ 0.837/0.483 ≈ 1.733 ≈ √3 (the ISCO radius ratio r = 6M, x ~ 2√3·M) — *exactly, to machine precision*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0349 · Investigation 4: Coupling Graph Transition
### Investigation 4: Coupling Graph Transition
**Result:** The u-a edge activates when spin turns on.

At a = 0 (Schwarzschild): H_{u-a} = 0.000000 → edge ABSENT (2/3 edges)
At a = 0.01 (Kerr): H_{u-a} = 0.413290 → edge PRESENT (3/3 edges)

This is explained by Corollary 3: the edge requires some Fᵢ to have gradient components in both u and a. At a = 0, the spin constraint F_spin = 2au − r²(3−r) has ∂F_spin/∂a = 2u but ∂F_null/∂a = 0, and the cross term in JᵀJ requires both constraints to contribute — which they only do when a ≠ 0.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-1061 · Investigation 5: Non-GR Confirmation (Rayleigh-Bénard)
### Investigation 5: Non-GR Confirmation (Rayleigh-Bénard)
**Result:** Theorem holds outside general relativity.

All 7 checks pass at Ta = 0: H_XX = −2: PASS. Rank = k+1 = 3: PASS. Nullity = 1: PASS. Signature (++−0): PASS. Gradient = 0: PASS. Pair J regular: PASS. Null axis alignment > 0.99: PASS (actual: 1.000000).

Rotation sweep (Ta = 0 to 10000) table of Ra_c, k_c, Aspect, Rank, H_XX, Sig OK across Ta = 0, 10, 50, 100, 500, 1000, 5000, 10000, with H_XX = −2.0 and signature OK at every row. *Ta ≥ 1000: rank reports as 2 due to null eigenvalue (~10⁻⁸) crossing relative tolerance, but ratio to next eigenvalue is 10⁹:1. This is a finite-difference noise artefact, not a theorem violation. H_XX = −2 holds exactly everywhere. — *PASS*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-1064 · Isotropic surface exact AF saturation
Verified (exact saturation) on isotropic surface:

F = x₁² + x₂² + x₃² + a(x₁x₂ + x₂x₃ + x₃x₁) − 3 at (1,1,1):

    κ_c = a²/(3c²)        where c = 2 + 2a
    κ_s = 4/(3c²)
    κ_int = −4a/(3c²)
    κ_int² = 16a²/(9c⁴) = 4 κ_c κ_s    EXACTLY
    Δ_AF = 0 for all a

The S₃ symmetry forces Ŝ_c and Ŝ_s into perfect eigenvector alignment — the AF equality condition. — *Verified (exact saturation)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md`
- *restatement*: Isotropic test surface F at (1,1,1) (U-1065, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`)
- *special-case*: Gaussian curvature vanishes at a=2 (U-0271, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`)
- *special-case*: Perfect coupling-self balance at a=2 (U-0512, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`)
- *special-case*: AF saturation maintained through transition (U-0875, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`)

### U-0381 · Keystone gradient and Hessian at the point
\[g=(3,1,2),\] \[H=\begin{pmatrix}2&1&0\\1&0&0\\0&0&2\end{pmatrix},\]

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-0383 · Keystone instance matches the single-edge lemma
For the keystone, \((i,j,k)=(1,2,3)\), \(g=(3,1,2)\), \(h=1\), and \(|g|^4=196\), so \[\delta\kappa_c={4t\cdot3\cdot1\cdot2\over196}={6t\over49},\] matching the exact keystone law. — *exact keystone law*

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`
- *special-case*: Keystone example: coupling-edge pinning by gauge choice (U-0380, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *special-case*: Full e1/e2 axis kappa_c-preservation (U-0247, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *special-case*: e3-axis fails to preserve kappa_c (U-0164, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *special-case*: Structural explanation of kappa_c pinning via edge incidence (U-0625, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *special-case*: Null tangency proves exact preservation of kappa_c under e1, e2 (U-0453, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *special-case*: Keystone base coupling vector (U-0375, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *special-case*: Edge-vector shifts under pure e1 and e2 gauges (U-0168, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)
- *special-case*: Edge-vector shift under pure e3 gauge (non-null) (U-0167, `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`)

### U-1110 · Master Classification Table · 🔧 shelf
| System | k | Dim | Signature | H_XX | Rank | Aspect | Edges | Domain |
|--------|---|-----|-----------|------|------|--------|-------|--------|
| Schwarzschild ISCO | 2→3 | 5D | +++−0 | −2 | 4 | 565 | 3/3 | GR |
| Schwarzschild photon | 2 | 4D | ++−0 | −2 | 3 | 2.9 | 2/3 | GR |
| Morris-Thorne throat | 2 | 4D | ++−0 | −2 | 3 | 3.8 | 3/3 | GR |
| Kerr photon pro (a=0.9) | 2 | 4D | ++−0 | −2 | 3 | 2.4 | 3/3 | GR |
| Kerr photon ret (a=0.9) | 2 | 4D | ++−0 | −2 | 3 | 3.6 | 3/3 | GR |
| Kerr ISCO pro (a=0.9) | 3 | 5D | +++−0 | −2 | 4 | 51.7 | 6/6 | GR |
| Kerr ISCO ret (a=0.9) | 3 | 5D | +++−0 | −2 | 4 | 2139 | 6/6 | GR |
| **Rayleigh-Bénard (Ta=0)** | **2** | **4D** | **++−0** | **−2** | **3** | **176.5** | **2/3** | **Fluid** |

Total verification: 327 points across 4 physics domains (3 spacetimes + 1 Navier-Stokes), zero exceptions to the theorem.

Breakdown: 7 single-spin classifications + 312 spin-sweep points (78 per branch × 2 branches × 2 orbit types) + 8 rotation-sweep points = 327. — *zero exceptions to the theorem*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

### U-0420 · MR-1d (Translation)
MR-1d (Translation): 2 surfaces, all components individually preserved. PASS. — *PASS*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

### U-0424 · Multilinear monomial case a=b=c=1
The multilinear case a=b=c=1 gives K_G=1/3, \qquad \kappa_c=1/3, \qquad \kappa_s=0, \qquad \kappa_{int}=0.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-1150 · P = I²R has zero self-curvature
The P = I²R result is notable: despite the I² quadratic term, self-curvature is exactly zero. A single diagonal Hessian entry cancels in the shape operator projection. The curvature is entirely from the I·R coupling cross-derivative. — *notable / footnote result*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-0842 · P = I²R zero self-curvature (theoretical discovery restatement)
Despite containing the quadratic term I², the constraint P − I²R = 0 has κ_s = 0 exactly. The self-curvature formula involves differences that cancel when there is only one non-zero diagonal Hessian entry. The I² nonlinearity produces no constraint surface curvature on its own — it requires the coupling to R to generate curvature. This validates Theorem 2's claim that the decomposition captures geometric, not algebraic, structure. — *validates Theorem 2's claim*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-0559 · Reference-gradient normalisation improvement
K_G KS statistic without ref-gradient 0.231, with ref-gradient 0.410, improvement +78%. κ_c KS statistic 0.250 → 0.451, +80%. κ_s KS statistic 0.588 → 0.553 (already strong). Ratio KS statistic 0.574 → 0.574 (unchanged — invariant). The reference-gradient approach removes operating-point drift from the curvature measurement, making structural changes more visible. The ratio is already gradient-scaling invariant by construction, confirming the theoretical prediction. — *confirming the theoretical prediction*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`
- *restatement*: D-10: Reference-Gradient Normalisation (U-0139, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/CWRU_Empirical_Validation/README.md`)

### U-0572 · Retrodiction cases from Lorentzian coupling classification
This explains several retrodiction cases immediately: open chain: nonzero coupling but lightlike \nu, hence \kappa_c=0; closed triangle: timelike \nu, hence positive \kappa_c; saddle: spacelike \nu, hence negative \kappa_c.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0573 · Retrodiction table for four observed gauges
| gauge \(a=(u,v,w)\) | \(K_G\) | \((\kappa_c,\kappa_s,\kappa_{int})\) |
|---|---:|---:|
| \((1,0,0)\) | \(-3/49\) | \((-1/49,4/49,-6/49)\) |
| \((0,1,0)\) | \(-3/49\) | \((-1/49,2/7,-16/49)\) |
| \((1,-2,3)\) | \(-3/49\) | \((-97/49,-130/49,32/7)\) |
| \((-1/2,5,1)\) | \(-3/49\) | \((62/49,247/98,-377/98)\) |

All four are direct evaluations of the transport law above. — *exact retrodiction*

Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

### U-1277 · Van der Waals AF disengagement
Correctly predicted disengagement on Van der Waals:

rank(H_s) = 1 (only V is nonlinear), so κ_s = 0 on Floor 2 by self-confinement. AF bound permanently disengaged. The critical point is a gradient focusing event, not an AF transition. This was the right result and validated the confinement theorem in the process. — *Correctly predicted*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md`

### U-0864 · Whole Fish principle example · 🔧 shelf
The Whole Fish principle says the curvature of the whole cannot be recovered from the curvatures of the parts. Each pairwise coupling surface (xy = 1, yz = 1, zx = 1) is intrinsically flat (K_G = 0). Their union (xy + yz + zx = 3) has K_G = 1/12. The curvature is an emergent property of the closed coupling — it exists only in the whole and cannot be attributed to any component. — *established finding referenced as the Whole Fish principle*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`


## Examples

### U-0021 · Before/after diagnostic output example
Before (scalar K_G only): System diagnosis: K_G = -0.031; Shape: Hyperbolic (saddle); Coupling class: Class 1; → "Curvature detected. Something changed." After (decomposed K_G): System diagnosis: K_G = -0.031; κ_c = -17.97 (coupling); κ_s = +17.94 (self); κ_int = ~0 (interaction); Coupling ratio: 0.50; Coupling graph: V-Vt (1/3 edges, OPEN); Dominant source: coupling (50%); → "Near-cancellation: coupling and self curvatures are 600× larger than total K_G but nearly cancel. A conventional monitor sees K_G ≈ 0 and reports 'flat — no problem.' The decomposition reveals violent internal structure hidden by cancellation." — *n/a (illustrative diagnostic example)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-0945 · DegSpec for cubic mixed power P=D^2S
For `P=D^2S`, `(m,n)=(2,1)`, \operatorname{DegSpec}(2,1)=\{3,3,0,0,-1,-1\}. This distinguishes it sharply from ordinary multiplication despite both being purely monomial.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0426 · n > 3 counterexample to naive edge-count/curvature correspondence
At n > 3, graph topology inverts: the 4-ring has 4 edges but K = 0; the disconnected pair x₁x₂ + x₃x₄ has 2 edges but K ≠ 0 — *PROVEN*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`

### U-0431 · n=3 specialization of K_GK channels · 🔧 shelf
For n=3, this gives K_{GK;2,0}=\kappa_c, \qquad K_{GK;1,1}=\kappa_{int}, \qquad K_{GK;0,2}=\kappa_s.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0438 · n=4 four-piece K_GK decomposition · 🔧 shelf
For n=4, this gives four pieces: K_{GK}=K_{3,0}+K_{2,1}+K_{1,2}+K_{0,3}.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0439 · n=4 four-term case
For `n=4`, there are four terms:

(3,0) κ_c
(2,1) interaction
(1,2) interaction
(0,3) κ_s — *generalization to n > 3*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`


## Predictions

### U-0012 · Alexandrov-Fenchel Engagement hypothesis
When both Ŝ_c and Ŝ_s are positive semidefinite, the Alexandrov-Fenchel inequality holds:

    κ_int² ≥ 4 κ_c κ_s

The interaction is bounded from below — coupling and self curvature with the same sign cannot coexist without forced crosstalk. — *OBSERVED PATTERN — Tier 3 / Hypothesis with partial evidence*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md`

### U-0068 · ChannelSpectrum specialization for n=3
For n=3, this specializes to: trace/mean channels: \tau_c,\tau_s; Gaussian channels: \kappa_c,\kappa_s,\kappa_{int}; power traces: P_k(t,u), reducible by Cayley-Hamilton after k=2.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0069 · ChannelSpectrum specialization for n>3
For n>3, it gives: all elementary curvature orders; separated interaction orders (p,q); exact rational densities even when normalized curvature leaves \mathbb Q.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0085 · Class Transition Detection · 🔧 shelf
The recursive self-audit may reveal that the coupling complexity class changes between levels. For example, a Class 1 coupling at Level 0 (linear passenger present) may produce a Class 2 meta-coupling at Level 1 (no linear passenger). This class transition indicates hidden structural complexity not visible to single-pass analysis.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0094 · Conjecture 1 (original, companion paper v3)
For a polynomial constraint F(x₁, ..., xₙ) = 0 defining a smooth hypersurface, the Gauss-Kronecker curvature K = 0 at all generic points if and only if the essential dimension of F is strictly less than n. — *PARTIALLY PROVEN, PARTIALLY FALSIFIED*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`
- *restatement*: Essential dimension conjecture (U-0988, `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`)

### U-0102 · Convergence Guarantee (dimensional cascade) · 🔧 shelf
The recursive procedure converges within a finite number of iterations (typically 3 to 4 for three-variable systems) due to a dimensional cascade: each recursive level reduces the dimensionality of the diagnostic output by one degree, progressing from a two-dimensional surface field (infinitely many values) to a one-dimensional profile (a function of one parameter) to a single number to a constant. Once the output is a constant, further recursion produces no new information.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`
- *restatement*: Claim 6 (U-0081, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`)

### U-0107 · Corrected conjecture, Option 1 (exclusion)
K = 0 at generic points on a non-developable smooth hypersurface iff essential dimension < n. — *proposed restatement*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

### U-0108 · Corrected conjecture, Option 2 (disjunction)
K = 0 at generic points → essential dim < n OR the surface is ruled/developable. — *proposed restatement*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

### U-0122 · Coupling-confinement
**Coupling-confinement:** If rank(H_c) = r_c, then e_k(Ŝ_c) = 0 identically for all k > r_c. — *HYPOTHESIS — Hypothesis with partial empirical support*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md`

### U-0153 · Deployment Implications
1. **Fixed installations:** Decomposition interpretation valid (sensor frame doesn't change)
2. **Fleet comparisons (same sensor frame):** Valid via coupling ratio (scale-invariant)
3. **Fleet comparisons (different sensor orientations):** Require coordinate frame alignment
4. **Cross-site K_G comparison:** Always valid (intrinsic, Theorema Egregium)

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

### U-0156 · Detection sensitivity and scaling-law impact
At typical photonics test equipment precision (≤1% measurement noise), the detection threshold is approximately 4% (Δr = 0.02). ... If K_G screening removes all components with |Δr| > 0.02, the effective σ of the remaining truncated distribution drops from the population value (e.g., 0.05) to approximately 0.019, reducing the residual matrix error ε_c by 7×. Equivalently, the same error budget that previously constrained the mesh to N ≈ 64 now supports N ≈ 450. — *n/a (predicted/estimated figures, not labeled verified)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`
- *restatement*: Detection sensitivity and scaling law connection (U-0155, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)
- *restatement*: Informal Claim 6: detection threshold tied to scaling law (U-0332, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)

### U-0217 · Extension path for σ_2 across dimension
for n=3, \sigma_2=K_G; for n=4, \sigma_2 is the pairwise principal-curvature sum k_1k_2+k_1k_3+k_2k_3; for general n, \sigma_2 is the scalar-curvature-like elementary invariant of the hypersurface.

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

### U-0227 · Final concise claim
The missing geometry-side native is now specified: signed Gaussian curvature decomposes exactly as `K_G = κ_c + κ_s + κ_int`, where the three channels are the exhaustive monomial partition of the bordered-Hessian determinant relative to the privileged variable basis. The keystone surface proves the interaction channel is essential: pure coupling and pure self cancel, leaving `κ_int = K_G = −3/49`. Therefore the former non-negative scalar is not merely incomplete; it is structurally incapable of representing the object. The path forward is an eval-tier exact-ℚ build with typed-gradient/Hessian provenance, hard retrodiction gates, and only then fenced substrate-promotion review. — *strongest defensible claim*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0240 · Floor 3 — e₃ decomposition (n=4 required)
Floor 3 | k=3 | e₃ (n=4 required) | Components: 4 | Interaction terms: 2 distinct orders | Independently verified? ❌ NO (needs n-var engine) — *❌ NO (needs n-var engine); Not yet validated*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

### U-1029 · Frontier item F7 — genericity witnessed only on single points, not Zariski-dense
Nearly every n=3 claim (nowhere-isotropic, the gauge-transport laws, A_c>0) is witnessed on the single keystone surface; the n=4 (2,2) population on one surface, one point. 'Generic' is asserted, never shown Zariski-dense. — *pins have; moduli chart blank*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0275 · General floor k decomposition · 🔧 shelf
Floor k | k | e_k | Components: k+1 | Interaction terms: k−1 | Independently verified? ❌ NO (k ≥ 3) — *❌ NO (k ≥ 3); Derived*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

### U-0282 · Gradient focusing / phase-transition correspondence hypothesis
Plausible physical interpretation: thermodynamic phase transitions correspond to gradient focusing rather than coupling singularities — *Consistent with Finding 3 (cone tip progression — near-zero gradient amplification); "Not a theorem. The mathematical content is correct: when |g| → 0, the 1/|g|⁴ factor amplifies noise catastrophically. The physical interpretation — that thermodynamic phase transitions correspond to gradient focusing rather than coupling singularities — is plausible but untested across enough systems to be called a theorem. Reframe as a hypothesis."*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`

### U-0283 · Gradient Focusing mechanism (fifth fault class)
At a phase transition, |g| reaches a local minimum (one gradient component → 0 because the isotherm inflects). The |g|⁴ denominator shrinks, K_G spikes — but the numerator stays approximately constant. This is geometrically distinct from coupling/self/interaction faults. — *HYPOTHESIS — Tier 3*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`

### U-1062 · ISCO as Perfect Cancellation
The Innermost Stable Circular Orbit is a perfect cancellation event: κ_c + κ_s + κ_int = 0. It is not a true curvature zero but a cancellation of the three components. The decomposition reveals structure that scalar K_G hides. — *Computed, not independently verified.*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`

### U-0367 · KC1 — gauge invariance (kill condition)
**KC1 — gauge invariance.** ∃ (g,H), gauge a, r with `sigma_numerator(g, gauge_H(g,H,a), r) ≠ sigma_numerator(g,H,r)`. — *armed*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0368 · KC2 — zero-sum residue (kill condition)
**KC2 — zero-sum residue.** ∃ gauge where the channel-vector shift `Σ(C_r(g̃,H̃) − C_r(g,H)) ≠ 0`. — *armed*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0370 · KC4 — shape-operator identity, n=3 (kill condition)
**KC4 — shape-operator identity (n=3).** `σ_2 ≠ channel sum`, or `σ_2·q ≠ e₂(PHP)`, or `σ_1·q⁻¹ ≠ −tr(PHP)`. — *armed*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0371 · KC5 — parity / rational numerator (kill condition)
**KC5 — parity / rational numerator.** ∃ r with `sigma_numerator(g,H,r) ∉ ℚ` (it must always be rational; the √q lives only in the denominator). — *armed*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0372 · KC6 — single-edge law, n=3 (kill condition)
**KC6 — single-edge law (n=3).** ∃ single-axis gauge with `δκ_c(t·e_k) ≠ 4t·∏g·H_opp/q²`. — *armed*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0374 · KC8 — ambient nonlinearity wall (kill condition, guards §14.4)
**KC8 — ambient nonlinearity wall (guards §14.4).** The ambient curvature `R̄` must be **non-additive** in the metric: `R̄[ḡ_a + ḡ_b] ≠ R̄[ḡ_a] + R̄[ḡ_b]` for generic rational metrics — this is precisely what forbids a *bilinear* channelisation of the ambient (unlike the extrinsic `S∧S`, which is bilinear and therefore *does* channelise, §14.1). KC8 **fires** iff some generic family shows `R̄` additive/bilinear in ḡ; that would breach the §14.4 wall and mean a bilinear ambient channelisation exists — **a real discovery, not a bug.** Implemented in `dbp_riemannian_checks.py` (currently holds: `R[A+B] ≠ R[A]+R[B]`). — *armed; currently holds (PASS)*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0387 · L1 — orientation dof (open lead)
**L1 — orientation dof.** `{σ_r}` are the scalar invariants; S also carries principal-direction orientation. Does the channel vector encode it? Is there a finer *role-covariant frame* whose invariant part is exactly `{σ_r}` and whose covariant part is a clean orientation observable? — *[OPEN]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0388 · L2 — odd-order diagnostic (open lead)
**L2 — odd-order diagnostic.** σ_odd ∈ ℚ(√q). Is the √q-tier a useful coupling diagnostic distinct from the rational tier? Two-tier reduction (rational = Cella-exact even curvatures; √q = odd). Ties to the transfer-function exponent-family paper (radical chains). — *[OPEN]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0390 · L4 — the κ_{r;p,q} grid, n≥4 (open lead)
**L4 — the κ_{r;p,q} grid (n≥4).** For n≥4 the channel vector has many components. Hidden structure in the (p,q) grid — generating function, recursion, Pascal-like identities, channels that are always zero or always equal? — *[OPEN]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0392 · L6 — Lorentzian signature, general (n,r) (open lead)
**L6 — Lorentzian signature.** n=3 gives `Δ_c = νᵀ(2I−𝟙𝟙ᵀ)ν`, signature (2,1). Does the channel quadratic form have a fixed signature for general (n,r)? A light-cone reading where null directions = gauge-rigid directions? — *[OPEN]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- *restatement*: LEAD-1 C2 — signature law (U-0396, `cella:archive/pre-canon/LEADS.md`)

### U-0393 · L7 — singular-strata typing (open lead)
**L7 — singular-strata typing.** Classify the curvature object on the boundary where the reduction degenerates (`gᵢ=0`, umbilic, `Δ_n=0`), as typed strata with explicit refusal — consistent with the substrate axiom "degeneracy is a stratum, not a failure." — *[OPEN]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-1101 · Lloyd Exponent and Zeta
Lloyd Exponent a = +2 universally for real-coefficient ODE functions; a = 0 for Riemann zeta. γ = 0 for all real functions, γ ≈ 7/6 for zeta — geometric invariant distinguishing real from complex analytic zero structure. — *Computed, exploratory. Not in current publication track.*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`

### U-0425 · Multiple simultaneous faults localized without ambiguity
Because K_G is computed independently for each MZI, the diagnostic signatures of different faulty components do not interfere. Multiple simultaneous faults are localized without ambiguity. This is a direct consequence of the per-component geometric computation — no inverse problem is being solved, so there is no ill-posedness.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-0501 · Part VI — Place-(i) limit traps (Phase 2)
Place-(i) limit traps (Phase 2): generating function `Σ_r Ĉ_r s^r` at special points; n→∞ asymptotics — the untried transcendence vein. `[open]` — *[open]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

### U-1168 · Pre-registered test case
Run the pre-registered test case: F = wx + yz + w² − 3 at (1,1,1,1) — requires n-variable engine — *pre-registered test case (requires n-variable engine)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md`

### U-0538 · Q4.1 — geometric flow for curvature evolution
**The question.** Given K_G(t) on a degrading system's constraint surface, can K_G(t + dt) be predicted from K_G(t) and its spatial derivatives alone? ... What success looks like. A single ordinary or partial differential equation in K_G that predicts remaining useful life within ±20% on held-out units, without any physical model of the degradation mechanism. — *open question, testable hypothesis with falsification criteria; unresolved/speculative*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

### U-0539 · Q4.2 — coupling action principle
**The question.** Physical field equations typically arise from an action principle: the system evolves to extremise (usually minimise) a functional of the field. Is there a functional of the coupling curvature whose extremisation yields the observed curvature evolution? ... What success looks like. A functional S[K_G] whose Euler-Lagrange equation reproduces the observed curvature flow from Question 4.1. — *open question, testable hypothesis; unresolved/speculative*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

### U-1181 · Q4.3 — failure as geometric singularity
**The question.** When a physical system fails, does the constraint surface develop a geometric singularity (a point where curvature diverges, the gradient vanishes, or the topology changes)? ... What success looks like. A consistent geometric signature of failure across multiple datasets and domains. If failure always corresponds to the same type of geometric event (e.g., essential dimension drop), that would be a universal geometric characterisation of system failure. — *open question, testable hypothesis; unresolved/speculative*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

### U-0540 · Q4.4 — conserved quantities of coupling geometry
**The question.** In every field theory, conservation laws arise from symmetries (Noether's theorem). ... Do these symmetries produce conserved quantities — geometric properties that remain constant even as the system degrades? ... What success looks like. A geometric quantity that is conserved during degradation. Such a quantity would be the coupling analogue of energy in mechanics — a property of the coupling that is redistributed but not destroyed as the system evolves. — *open question, testable hypothesis; unresolved/speculative*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

### U-0541 · Q4.5 — decomposition predicts fault mechanism
**The question.** The decomposition separates K_G into coupling, self, and interaction components. Does a coupling-dominated K_G shift (κ_c changing, κ_s stable) reliably correspond to a physically distinct fault mechanism from a self-dominated shift? ... What success looks like. A mapping: coupling faults → κ_c shifts, sensor/component faults → κ_s shifts, operating-point changes → κ_int shifts. If this mapping holds across datasets, the decomposition provides fault mechanism classification from geometry alone. — *open question, testable hypothesis; unresolved/speculative*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

### U-0593 · Schwarzschild κ_c/κ_s = 12/5
The coupling-to-self curvature ratio on the Schwarzschild metric constraint surface is 12/5 at every radius. This is a constant — it doesn't depend on where you are on the surface. — *Computed, not independently verified in the current validation framework.*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`

### U-1216 · Selection rule
**Selection rule:** Interaction term (p, q) on Floor k = p+q survives iff rank(H_c) ≥ p AND rank(H_s) ≥ q. — *HYPOTHESIS — Hypothesis with partial empirical support*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md`

### U-1217 · Self-confinement
**Self-confinement:** If rank(H_s) = r_s, then e_k(Ŝ_s) = 0 identically for all k > r_s. — *HYPOTHESIS — Hypothesis with partial empirical support*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md`

### U-0645 · The κ_s trap: naive mirrored formula is wrong
Do not mirror the `κ_c` formula naively. This tempting expression is wrong in general:

(2gᵀH_s²g − q tr(H_s²)) / (2q²)

It omits the `tr(H_s)²` and `tr(H_s)(gᵀH_sg)` structure. The asymmetry is real: `H_c` is traceless, while `H_s` is not. A test suite must include a mutation that swaps in this false mirror and proves the gate catches it. — *wrong in general*

Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

### U-0656 · Three-concept confluence at one geometric event
Three framework concepts meet at one geometric event:
1. **Decomposition:** coupling-self balance (κ_c = κ_s)
2. **Essential dimension:** polynomial factors, dimension collapses
3. **AF saturation:** Δ_AF = 0 maintained through the transition — *OBSERVATION (single surface); "could be a deep structural connection or it could be an artefact of the symmetry"*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

### U-0669 · Universal Class 1 to Class 2 transition property under recursive closure
All Class 1 systems transition to Class 2 under recursive closure (Method 2 of the second parent application), confirming the universal class transition property. — *confirming the universal class transition property*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

### U-1273 · Upgrade criterion — pattern on ≥3 independent surfaces
If the pattern holds on ≥3 independent surfaces with different symmetry groups, upgrade to Tier 2 — *Tier 3 (proposed upgrade condition, not yet met)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

### U-0866 · κ_int = 0 property as candidate remark/corollary
Today's implementation confirms all closed-form expressions from the paper (Equations 7–9), validates all nine Table 1 surfaces plus the Appendix B mixed surface, and discovers the κ_int = 0 property for explicit surfaces (not previously noted in the paper — a candidate for inclusion as a remark or corollary). — *candidate for inclusion as a remark or corollary*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

### U-0705 · Λ as Class 1 Geometric Passenger
The cosmological constant Λ is classified as a Class 1 geometric passenger — it enters the constraint surface without changing the coupling class or the decomposition ratios. — *Computed, not independently verified.*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`
