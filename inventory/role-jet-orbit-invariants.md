# Inventory — Role-jet orbit invariants and equivariant theory

_111 consolidated items (73 duplicate/restated units folded in as cross-references). Itemised, lookup-oriented companion to the [subject article](../subjects/role-jet-orbit-invariants.md)._

[← master inventory](../INVENTORY.md) · [subject article →](../subjects/role-jet-orbit-invariants.md)


## Theorems

### U-0009 · Active Role-Jet Orbit Theorem (thm:orbit) · 🔧 shelf
On the regular active-role locus, let $G=S_3$ act on $X_r$ by the active finite-jet recharting maps of §3, and let $\pi:X_r\to X_r/G$ be the orbit quotient. Then $\phi:X_r\to Y$ is a local order-$r$ DBP invariant if and only if there is a unique $\psi:X_r/G\to Y$ with $\phi=\psi\circ\pi$. Equivalently, the value of any order-$r$ DBP invariant at $x_0$ is a function of the active orbit $\mathfrak R_r(x_0)=G\cdot J_r(x_0)$. The same holds for value-plus-jet functionals with $X_r^{+}$ and $\mathfrak R_r^{+}(x_0)$. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *restatement*: Active Recharting Orbit Theorem (thm:orbit) (U-1583, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)
- *restatement*: Universal property of the orbit quotient map (U-1270, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)
- *restatement*: Placement in Theorem 8.1′ (order-2 projection) (U-0515, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`)
- *restatement*: Proof of Active Role-Jet Orbit Theorem (U-0525, `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`)

### U-0045 · Carrier = gauge-invariant Hessian quotient; dimension threshold n<=4 for scalar resolution (CALC-27) · 🔧 shelf
CL-H1: for regular g, every H has a unique gauge-normal representative with diagonal killed and off-diagonals the obstruction O_ij = H_ij - g_i H_jj/(2g_j) - g_j H_ii/(2g_i); Sym_n/Im(G_g) ~= Q^{n(n-1)/2} via [H] -> O. dim O = n(n-1)/2 = dim M^(n-2,2) at every n -- the session's carrier M^(n-2,2) IS the framework's gauge-invariant Hessian quotient. THE THRESHOLD: carrier dim = n(n-1)/2, but only n-1 scalar invariants sigma_r; shape dim S^(n-2,2) = n(n-3)/2. Scalars resolve the shape iff n-1 >= n(n-3)/2 <=> n^2-5n+2<=0 <=> n<=4. n=3: absent; n=4: YES (V4 accident, = CALC-26 rank 2); n=5: NO (kernel>=1); n=6: NO (kernel>=4); n=7: NO (kernel>=8). This coincides with the carrier-faithfulness threshold (faithful n>=5, CALC-11/12/14). — *proven (carrier dim = pair-module dim; threshold algebra; n>=5 rank-deficiency by dimension) / computer-verified (sigma_r gauge-invariance, rank 2 at n=4)*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *special-case*: Gauge-normal carrier O and Lambda (U-0264, `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`)
- *restatement*: I.3 Gauge-normal form — the carrier IS the gauge-invariant Hessian quotient (U-0309, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *restatement*: Gauge carrier O + transport law (U-0252, `cella:archive/pre-canon/LEVER_AUDIT.md`)
- *restatement*: Part III dimension-threshold formula (scalars resolve the shape iff n≤4) (U-0483, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *corrected-earlier-form*: Retired scalar-blindness thesis, corrected form (U-0571, `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`)
- *corrected-earlier-form*: Part VII — "Scalars blind to shape, need monodromy" corrected (U-0505, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *special-case*: Full bidegree channel spectrum resolves the S^(n-2,2)/V4 shape at n=4, rank 2 (CALC-26) (U-0245, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)

### U-0344 · Invariant Preservation · 🔧 shelf
Let $\varphi$ be a function on well-posed DBP triples. (i) $K$ is $\T$-invariant: $K(\T_\sigma(\tau)) = K(\tau)$ for all $\sigma \in S_3$. (ii) If $\varphi$ factors through $K$, then $\varphi$ is a DBP invariant. (iii) If $\varphi$ is coupling-structural and a DBP invariant, then $\varphi$ factors through~$K$. (iv) The DBP invariants that do not factor through $K$ are precisely the value-symmetric functions.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`
- *restatement*: Theorem 8.1 (coupling kernel factorisation under S₃) (U-0649, `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`)


## Propositions

### U-1437 · Campaign H spine (H1-H5) audited and confirmed; the two distinct parities (CALC-17) · 🔧 shelf
H1 (unique gauge-normal form H_perp: zero diagonal, off-diag = obstruction O; Sym3/Im(G_g) ~= Q^3), H2 (RoleChSpec gauge-invariant), H3 (closed (g,O) formulas + O-parity), H4 (injectivity via r=1 linear recovery, 6x3 rank 3), H5 (exceptional locus -> char != 2, the 32=2^5 obstruction). Audit: kappa_int=0 every chart; O-parity r=1 ODD/r=2 EVEN in O; r=1 coefficient matrix rank 3 (injective); coupling-rows minor numerator carries constant 32=2^5. A second parity, distinct from CALC-15's: Campaign H's O-parity (degree-r in the carrier O, EVEN in O for even r / ODD for odd r) is the load-bearing fact for injectivity, distinct from CALC-15's field-parity. — *Campaign H spine computer-verified (independent re-derivation); the two parities computer-verified; compilation status assessment*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0092 · Completeness criterion · 🔧 shelf
A finite tuple $K_r$ is a complete order-$r$ DBP kernel only if it separates the same active role orbits as the quotient map:
\[
K_r(\xi_1)=K_r(\xi_2)\quad\Longleftrightarrow\quad \pi(\xi_1)=\pi(\xi_2)
\]
on the intended domain. A preferred kernel cannot be assumed complete merely because its entries are invariant; completeness requires orbit separation. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

### U-0154 · Descent classes · 🔧 shelf
Invariants separate by the orbit data they require. \emph{Value-only} invariants descend to the quotient of coordinate values alone; \emph{jet-only} coupling invariants descend to the quotient of the jet without values; \emph{mixed} value-jet invariants require the value-plus-jet orbit $\mathfrak R_r^{+}$. The curvature channels of §6 are jet-only; the power-law degree spectra of Appendix B are value-only in log-role form. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

### U-0191 · Exact rational closure · 🔧 shelf
If the original finite jet has entries in a field $\mathbb K$ and all active role denominators are nonzero, every active role-transposed jet has entries in the localisation obtained by inverting those denominators. In particular
\[
J_r(x_0)\in\mathbb Q\quad\Longrightarrow\quad G\cdot J_r(x_0)\subset\mathbb Q[\Delta^{-1}],
\]
where $\Delta$ is the product of the role denominators used by the active charts. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *special-case*: Rationality closure of role transposition (U-0551, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)
- *restatement*: RoleJet_r exact rational endomorphism (U-0591, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)

### U-0235 · First-order active $S_3$ action · 🔧 shelf
For a graph chart $P=f(D,S)$ with $a=f_D,\ b=f_S$, the input swap $s=(D\;S)$ and the active transposition $t=(D\;P)$ act by
\[
s(a,b)=(b,a),
\qquad
t(a,b)=\Bigl(\tfrac1a,\,-\tfrac ba\Bigr),
\]
obtained by re-solving $F=0$ for $D$ as output. These satisfy
\[
s^2=t^2=e,\qquad (st)^3=e,
\]
so active role transposition is an exact birational representation of $S_3$ on the regular jet locus, localised at the role denominators. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *earlier-conjecture*: Gate A — first-order group law test (U-0757, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)

### U-0391 · L5 resolved — channels are genuine invariants of the DBP structure · 🔧 shelf
The earlier worry (channels move under the O(n) frame gauge, ∴ "irreducibly gauge-relative") was the wrong posture. The full O(n) is **not a symmetry of a DBP system** — it scrambles directive, substrate, and product, which are physically distinct *by construction*. The channels are invariant under the actual symmetry group (S₃ role permutations + signs; §7), and look like gauge only if you discard the very distinction that defines a DBP. Verified: a generic rational rotation `R ∈ O(3)` keeps `σ₂ = −3/49` and `σ₁`'s numerator while the channels move to `(−961, −3627, 2713)/30625` (still summing to −3/49); a permutation leaves them fixed. **So the DBP coordinate frame is the physical section, not a canonicalising one, and the channels are genuine invariants of the DBP-structured surface.** — *[MEASURED + ANALYTIC]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0432 · n=4 aliasing-locus conjecture (rank-drop = discriminant Delta_n) REFUTED (CALC-28) · 🔧 shelf
Rank-drop of a 3x2 Jacobian (rank<=1) is codimension 2, while Delta_n / role-degeneracy {g_i=g_j} is codimension 1 -- different dimensions, can't coincide; generic GCD=1 confirms no clean hypersurface factor. Category error: Delta_n is an n=3 object, where the shape is absent. Conditional bridge survives on the std-free slice: once the std channel is quotiented out, the S^(2,2) shape's aliasing locus IS role degeneracy (base A -> g1-g3). — *computer-verified (GCDs across 5 bases) / proven (codim mismatch) / interpretation (conditional std-free bridge). Refutes the CALC-27-turn 'rank-drop = Delta_n' conjecture.*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Part VII — "Rank-drop locus = Δ_n" refuted (U-0504, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *restatement*: Part III — rank-drop locus is codim 2 (U-0485, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)

### U-0436 · n=4 faithfulness clinch: carrier (A) vs (C)
dim(second jet) = 6.
carrier (A): R⁶ → R¹², rank 6 → FAITHFUL.
carrier (C): R⁶ → R⁴, rank 4 → NOT FAITHFUL. Codomain dim 4 < 6 ⇒ rank ≤ 4 everywhere ⇒ (C) is faithful nowhere (not merely on a degeneracy locus).
ker(J_C) is 2-dimensional; both kernel directions are visible to (A) (J_A · dir nonzero in 11/12 components each). The information (C) discards is exactly what (A) retains. — *[computer-verified] (ranks, exact) / [proven] (dimensional argument for (C)). Carrier (A) is forced by the completeness criterion.*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`
- *restatement*: Standing conclusion 1: n=4 carrier forced to the 12-component pair-resolved object (U-0619, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

### U-0444 · Necessity of value-plus-jet orbit for coupling-structural invariants (M_{1,1} counter-pressure)
If the original `K` excludes values, then `M_{1,1}` is a coupling-structural DBP invariant that does **not** factor through `K`. Therefore the theorem is safest only when either: 1. `K` includes the value-plus-jet orbit, or 2. the allowed invariant class excludes all value-jet contractions.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0508 · Passive role permutations are trivial · 🔧 shelf
For a permutation matrix `P_σ`, `(g,H) ↦ (P_σ g, P_σ H P_σᵀ)` is a passive relabelling. Since `diag(P_σ H P_σᵀ) = P_σ diag(H) P_σᵀ`, the self/coupling split is equivariant and
C_r(P_σ g, P_σ H P_σᵀ) = C_r(g, H).      [MEASURED]
The passive Sₙ orbit collapses to a singleton — a covariance check, not an invariant. The nontrivial role action is **active recharting** (§9): solving the relation in a different output role changes the defining function, hence induces a gauge transport. — *[MEASURED]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- *restatement*: Passive role permutations are trivial (equivariance of self/coupling split) (U-0509, `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`)
- *restatement*: ChannelSpectrum invariance under S_3 (U-0067, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *restatement*: PassiveCurvCov(F) (U-0510, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *restatement*: CurvRoleSpec(F) role-orbit curvature spectrum (U-0136, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)

### U-0852 · Role S3 vs monodromy S3 non-identification
role S3 != monodromy S3
verdict: no_canonical_comparison_map — *closed*

Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`


## Corollarys

### U-0109 · Corrected hierarchy of curvature-side objects for Theorem 8.1
1. **Implicit three-channel spectrum:** intrinsic total \(K_G\), basis-relative channels; passive role permutation is covariance only.
2. **Active graph role spectra:** three nontrivial output-role curvature decompositions; total \(K_G\) fixed, channel split moves by gauge.
3. **Role-jet orbit:** full sixfold exact rational object; needed if ordered role data matters.

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0222 · faithful coupling carrier (cor:faithful) · 🔧 shelf
On the regular role locus, the coupling-carrier map of the second jet,
\[
(A,B,C)\longmapsto O=(\kcrole{P},\kcrole{D},\kcrole{S}),
\]
has Jacobian determinant
\[
\det\frac{\partial O}{\partial(A,B,C)}=\frac{8\,\Lambda_P\Lambda_D\Lambda_S}{q_0^{6}} .
\]
Hence the carrier map has rank $3$ wherever $\Lambda_P\Lambda_D\Lambda_S\ne0$; it is then a local diffeomorphism and therefore separates active role orbits locally, so by the completeness criterion $O$ is a complete order-$2$ coupling kernel off the channel-isotropy loci. The carrier degenerates exactly where a coupling numerator vanishes, i.e.\ on the loci where the corresponding channel is isotropic. — *[symbolic]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *restatement*: Proof of faithful coupling carrier (U-0526, `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`)
- *restatement*: Fingerprint Jacobian closed form (RoleChSpec) (U-0230, `cella:archive/pre-canon/LEVER_AUDIT.md`)
- *restatement*: n=3 faithfulness Jacobian determinant (CALC-05) (U-1114, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *exact-duplicate*: n=3 faithfulness Jacobian determinant identity (U-1115, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

### U-0401 · Linear domains · 🔧 shelf
For couplings with $\kappa = 0$ (linear), $K$ is constant across parameter space. There are then no non-trivial coupling-structural invariants, and the $\T$-invariants are exactly the value-symmetric functions: linear couplings carry no coupling-structural diagnostic content. This is the case the abandoned ``$K$ separates orbits'' argument could not cover, and the reason the coupling-structural qualifier in part~(iii) is load-bearing.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

### U-0417 · Minimal faithful carrier construction
augmented Jacobian rank 6 → FAITHFUL. So the minimal faithful carrier = 4 magnitudes + 2 shape (the (2,2) doublet) = 6 = dim(second jet); the full 12 components of (A) are redundant. — *[computer-verified].*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`
- *restatement*: Standing conclusion 4: minimal faithful carrier = 6 components (U-0622, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

### U-0448 · Nonlinear domains · 🔧 shelf
For couplings with $\kappa > 0$ at generic operating points, the Jacobian $J_\oplus$ varies across parameter space. Therefore $K$ separates $S_3$-orbits outside a measure-zero set (by the identity theorem for analytic functions), and the coupling-structural qualification in part~(iii) is unnecessary there: the theorem reduces to the clean biconditional --- $\varphi$ is $\T$-invariant if and only if $\varphi$ factors through $K$.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

### U-0580 · Role Transposition Invariance of K_G (application of Theorem 8.1) · 🔧 shelf
By Theorem 8.1 of the Directive-Based Products Framework (referenced in the second parent application), K_G is invariant under all six permutations of the variable role assignment. Whether the test station measures the MZI by sweeping phase and inferring splitting ratio, or by fixing phase and varying input power, or by measuring cross-port transmission and back-calculating coupling, the K_G value is identical. This eliminates test-setup dependence from the manufacturing screen: different factory configurations produce the same geometric fingerprint for the same component. — *By Theorem 8.1 of the Directive-Based Products Framework (referenced, not restated/proved in this document)*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`
- *exact-duplicate*: Role transposition invariance of K_G (U-0579, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)
- *restatement*: Informal Claim 9: role transposition invariance in testing (U-0337, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`)

### U-0620 · Standing conclusion 2: A_c is the n=3 shadow · 🔧 shelf
A_c is the n=3 shadow: S3 is the unique role count whose carrier collapses to a single nontrivial irrep. — *proven*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *exact-duplicate*: Standing conclusion 2: A_c is the n=3 shadow / S3 unique collapse (U-0621, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

### U-0624 · Standing conclusion 7: solvability wall measured on own commutators · 🔧 shelf
Derived series of S3 [6,3,1], S4 [24,12,4,1] solvable; S5 [120,60] stalls at A5. S4'' = V4 = the carrier's shape-quotient kernel. Carrier-shape is the finer reading of the normal-subgroup lattice -- it transitions at n=3->4 (solvability blind) as well as n=4->5. — *computer-verified*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: I.7a Solvability wall, all n (U-0313, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *restatement*: Frontier item F2 — role axis n and the solvability cliff, discharged in CALC-11 (U-0821, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)

### U-1254 · Third-order Euler consistency gate identity · 🔧 shelf
The third-order consistency gate is \[ \mathcal E_3\mathcal E_1=\mathcal E_2^2-2\mathcal E_1\mathcal E_2. \]

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`


## Definitions

### U-0010 · ActiveCurvRoleSpec_2(f) · 🔧 shelf
\boxed{
\operatorname{ActiveCurvRoleSpec}_2(f)=
\left\{
C_\rho:
\rho\in\{P|D,S,\ P|S,D,\ D|P,S,\ D|S,P,\ S|D,P,\ S|P,D\}
\right\}.
}

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0050 · Centrifuge Outputs (natural coupling, degeneracy pattern, complexity class, resolution limits) · 🔧 shelf
(a) The natural coupling: the role assignment producing the lowest holonomy residue, the most stable recursive closure, and/or the most geometrically informative K_G values. This is the assignment most consistent with the system's inherent structure. (b) The degeneracy pattern: which role assignments are degenerate and which are well-defined. The number and pattern of degenerate configurations characterise the coupling complexity: - 0 degenerate: fully invertible coupling (rare); - 2–4 degenerate: typical for nonlinear couplings; - 5–6 degenerate: highly constrained or over-determined coupling. (c) The coupling complexity class: determined from the Hessian determinant as described in Method 1. (d) Resolution limits: if the coupling kernel values (particularly kappa) collapse to zero for specific variable assignments, this indicates a decomposition at which the geometric content vanishes -- a structural limit of the diagnostic at that configuration.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0117 · Coupling kernel · 🔧 shelf
The \emph{coupling kernel} $K(\tau)$ of a well-posed triple $\tau = (D, S, P)$ is the tuple $K = (K_{\mathrm{spec}},\; K_{\mathrm{hol}},\; \kappa)$, where: $K_{\mathrm{spec}}$ is the spectral data of $\oplus$ at the operating point (including the Jacobian $J_\oplus = (\partial P/\partial D,\; \partial P/\partial S)$ and higher-order derivative data), $K_{\mathrm{hol}}$ is the holonomy residue from the full role cycle $D \to S \to P \to D$, $\kappa \in [0,1]$ is the intrinsic nonlinearity parameter. $K$ captures the local coupling-relational content of the triple: how $D$, $S$, and $P$ are related through $\oplus$ and its derivatives at the operating point.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`
- *restatement*: Two-channel coupling kernel K (U-0666, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`)
- *restatement*: Informal claim 2 — coupling kernel and regime determination (U-0323, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`)

### U-0125 · Coupling-structural · 🔧 shelf
A function $\varphi$ on well-posed triples is \emph{coupling-structural} if it cannot be expressed as a function of the unordered multiset $\{D, S, P\}$ alone. That is, there is no function $g$ such that $\varphi(D, S, P) = g(\{D, S, P\})$ for all well-posed triples $(D, S, P)$.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

### U-0221 · Factors through K · 🔧 shelf
A function $\varphi$ \emph{factors through $K$} if there exists a function $\psi$ such that $\varphi(\tau) = \psi(K(\tau))$ for all well-posed $\tau$.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

### U-0224 · Fault detection criterion · 🔧 shelf
Fault detection occurs when any invariant fails to close: |φ_i − φ_j| > ε for some threshold ε and some i ≠ j.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0250 · Gate F — exact invariance criterion · 🔧 shelf
For a candidate scalar `φ`, compute \[ \{\phi(\mathcal T_\sigma\tau):\sigma\in S_3\}. \] Then: DBP invariant iff the six exact values are equal. No tolerance. No numerics. Exact fractions only.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0263 · Gauge transport vectors G_{P->D}, G_{P->S} · 🔧 shelf
\boxed{
G_{P\to D}=C_D-C_P,
\qquad
G_{P\to S}=C_S-C_P.
}
This records how graph normalization moves curvature between pure coupling and pure self while preserving total \(K\).

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0304 · Holonomy channel K_hol · 🔧 shelf
The holonomy channel (K_hol): The residue accumulated by cycling through all three transpositions in sequence (Directive → Substrate → Product → Directive). Specifically: take the measured Directive, compute the Substrate via Step 5, use that computed Substrate to compute the Product via Step 4, then use that computed Product to recompute the Directive via Step 6. Compare the recomputed Directive with the original measured Directive. The magnitude of the discrepancy is K_hol. In a linear, healthy system, the cycle returns exactly to the starting value (K_hol = 0). In a nonlinear system or a system with a fault, the cycle accumulates a measurable residue (K_hol > 0).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`
- *restatement*: Informal claim 3 — holonomy channel computation (U-0325, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`)

### U-0352 · jet carrier (active role-jet orbit) · 🔧 shelf
Let $J_r(x_0)$ be the order-$r$ jet of the chosen local graph representative at $x_0$. The active order-$r$ role-jet orbit is $\mathfrak R_r(x_0)=G\cdot J_r(x_0)$, where the action is active role recharting. Retaining the coordinate values gives the value-plus-jet orbit $\mathfrak R_r^{+}(x_0)=G\cdot(x_0,J_r(x_0))$.

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *restatement*: active chart-jet carrier (U-1582, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)
- *restatement*: Coupling-structural invariant kernel 𝔎_r(τ) (U-0127, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)
- *restatement*: Value-inclusive invariant kernel 𝔎_r^+(τ) (U-1816, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)

### U-0406 · local DBP invariant · 🔧 shelf
Let $X_r$ be the order-$r$ jet space on the regular role locus and $Y$ any target set. A functional $\phi:X_r\to Y$ is an order-$r$ DBP invariant if $\phi(\mathcal T_\sigma\xi)=\phi(\xi)$ for all $\sigma\in S_3$ wherever both sides are defined. For value-plus-jet invariants, replace $X_r$ by $X_r^{+}$.

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *restatement*: active-recharting invariant (U-1584, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)
- *restatement*: DBP invariant (U-0146, `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`)

### U-0443 · Named coupling channels $\Lambda_P,\Lambda_D,\Lambda_S$, coupling carrier $O$, anisotropy scalar $\Ac$ · 🔧 shelf
Define the output-role mixed numerators
\[
\Lambda_P=B,\qquad
\Lambda_D=\frac{Ab-aB}{a},\qquad
\Lambda_S=\frac{Ca-bB}{b},
\]
so that the chart-indexed coupling channels are $\kcrole{\rho}=-\Lambda_\rho^2/q_0^2$ for $\rho\in\{P,D,S\}$. The coupling carrier is $O=(\kcrole{P},\kcrole{D},\kcrole{S})$. The role anisotropy scalar is
\[
\Ac=(\kcrole{P}-\kcrole{D})^2+(\kcrole{D}-\kcrole{S})^2+(\kcrole{S}-\kcrole{P})^2,
\]
which vanishes exactly when all three output-role coupling channels agree. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *restatement*: Role-coupling mixed numerators Lambda_P, Lambda_D, Lambda_S (U-0581, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *restatement*: Role-holonomy curvature numerators kappa_c,P/D/S (U-0583, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *restatement*: New exact role-coupling spectrum for Theorem 8.1 (U-0446, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *restatement*: Output-role anisotropy diagnostic A_c (U-0465, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)

### U-1177 · Projective normal coordinates (u,v,w) · 🔧 shelf
g=(F_D,F_S,F_P)=(-a,-b,1). Let (u,v,w)=(-a,-b,1).

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0560 · Referenced CurvRoleSpec (prior construction, judged tautological)
That makes the written `CurvRoleSpec` tautological, not a new role diagnostic. — *tautological*

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0563 · Regular active-role locus (\Reg_1, \Reg_r) · 🔧 shelf
Define the first-order regular role locus
\[
\Reg_1=\{x\in U: F(x)=0,\ F_D(x)F_S(x)F_P(x)\ne0\},
\]
and more generally let $\Reg_r$ denote the locus on which all output charts needed for the order-$r$ active role object exist. In graph form $P=f(D,S)$ with $a=f_D,\ b=f_S$, full first-order active recharting is defined where
\[
a\ne0,\qquad b\ne0 .
\]

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *restatement*: Local chart P=f(D,S) with a=f_D, b=f_S; well-posedness ab≠0 (U-0404, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)

### U-0578 · Role transposition · 🔧 shelf
The \emph{transposition operator} $\T$ is the action of the symmetric group $S_3$ on well-posed triples. Each $\sigma \in S_3$ reassigns which value occupies the Directive, Substrate, and Product roles while preserving the coupling relation $\oplus$. The six elements of $S_3$ correspond to the six ways of reading the coupling equation: $e : (D, S, P)$, $\sigma_{12} : (S, D, P)$, $\sigma_{13} : (P \ominus_S S,\; S,\; D \oplus S)$, $\sigma_{23} : (D,\; P \ominus_D D,\; D \oplus S)$, etc. The precise form of each transposition depends on the coupling; what matters is that $\T_\sigma$ permutes the roles while maintaining the constraint $D \oplus S = P$.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

### U-0588 · RoleChartCurvJet(f) · 🔧 shelf
\boxed{
\operatorname{RoleChartCurvJet}(f)
=
\left\{
(\rho,\alpha_\rho,\beta_\rho,L_\rho,M_\rho,N_\rho,C_\rho)
:\rho\in S_3
\right\}.
} — *honest sixfold object*

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`
- *exact-duplicate*: RoleChartCurvJet_2(f) (U-0589, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)

### U-0612 · Singular strata typology · 🔧 shelf
The active maps are defined only where their denominators are nonzero. Where a required denominator vanishes the corresponding output chart does not exist, and the correct object is a typed singular stratum, not a coerced scalar. Typical cases:
\begin{enumerate}
\item a coordinate cannot be solved locally as output;
\item a projective normal coordinate vanishes;
\item a curvature denominator degenerates;
\item a requested channel representative is not defined in the chosen frame.
\end{enumerate}
A singular stratum may encode a symmetry, a boundary, a chart failure, or a refusal condition; in all cases it is part of the role-jet structure rather than an exception to be removed. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *restatement*: Degeneration strata typing for RoleChSpec fingerprint (U-0151, `cella:archive/pre-canon/LEVER_AUDIT.md`)
- *exact-duplicate*: Refusal tokens for role-chart failure (U-0561, `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`)
- *special-case*: Channel-isotropic stratum / CHANNEL_ISOTROPIC token (U-1443, `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`)

### U-0616 · Spectral channel K_spec · 🔧 shelf
The spectral channel (K_spec): The eigenvalues, singular values, or transfer function of the coupling viewed as a linear map. In electrical systems, this is the impedance spectrum Z(ω). This channel is computed by linearising the coupling at the measured operating point and extracting spectral data using standard linear algebra methods (eigendecomposition, singular value decomposition, or Fourier analysis).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0682 · Value-symmetric · 🔧 shelf
A function $\varphi$ on triples is \emph{value-symmetric} if $\varphi(D,S,P) = \varphi(\pi(D,S,P))$ for every permutation $\pi$ of the three values, regardless of coupling. Equivalently, $\varphi$ depends only on the unordered multiset $\{D, S, P\}$, or equivalently, $\varphi$ factors through the elementary symmetric polynomials $e_1 = D + S + P$, $e_2 = DS + DP + SP$, $e_3 = DSP$.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`


## Notations

### U-0353 · Jet notation and q0 · 🔧 shelf
For a graph $P=f(D,S)$ we write the first and second jet as $(a,b,A,B,C)=(f_D,f_S,f_{DD},f_{DS},f_{SS})$ and set $q_0=1+a^2+b^2$; for the implicit relation $F=P-f$ one has $g=\nabla F$ and $q_0=g^{\mathsf T}g$, so the graph normaliser and the implicit gradient norm coincide in the graph gauge. We distinguish two ``three-channel'' structures and never conflate them: the channel \emph{types} $\kc,\kint,\ks$ (coupling, interaction, self) decompose $\KG$ \emph{within one chart}; the chart-indexed coupling channels $\kcrole{\rho}$, $\rho\in\{P,D,S\}$, are the coupling type evaluated in the three output-role \emph{charts}, and the anisotropy $\Ac$ is their spread.

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *restatement*: Local DBP graph and jet notation a,b,A,B,C (U-0405, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)

### U-0586 · role_orbit_fingerprint named operation · 🔧 shelf
`role_orbit_fingerprint` — canonical exact hash of a coupling point.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0614 · Six ordered role charts · 🔧 shelf
P|D,S,
\quad
P|S,D,
\quad
D|P,S,
\quad
D|S,P,
\quad
S|D,P,
\quad
S|P,D.

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`


## Formulas

### U-0016 · Anisotropy as squared norm of standard-irrep part, $\Ac=3\lVert P_{\mathbf 2}O\rVert^2$ · 🔧 shelf
Under the permutation action of the role $S_3$ on $O\in\mathbb R^3$ (permuting the three components), $\mathbb R^3$ splits as trivial $\oplus$ standard, and a direct computation gives $\Ac=3\,\lVert P_{\mathbf 2}O\rVert^2$, the squared norm of the standard-irrep part: $\Ac$ is the intrinsic isotropy defect of the coupling carrier. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

### U-0027 · Boxed compact-form summary statement · 🔧 shelf
\boxed{\;
\begin{gathered}
\text{DBP invariant data is carried by the active role-jet orbit;}\\
\text{DBP channel data is the fibre over its invariant reduction.}
\end{gathered}\;}

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

### U-0130 · Cross-role identities equating total curvature K · 🔧 shelf
A(Ab^2-2abB+a^2C)-(Ab-aB)^2=a^2(AC-B^2),
and
C(Ca^2-2abB+b^2A)-(Ca-bB)^2=b^2(AC-B^2),
prove that all three output-role charts have the same total Gaussian curvature \(K\), as they must. — *prove*

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0952 · Diagonal-permutation identity · 🔧 shelf
\operatorname{diag}(P_\sigma H P_\sigma^T)=P_\sigma\operatorname{diag}(H)P_\sigma^T,
so
H_s\mapsto P_\sigma H_sP_\sigma^T,
\qquad
H_c\mapsto P_\sigma H_cP_\sigma^T.

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0954 · Directive-output chart derivatives (q_P,q_S,q_PP,q_PS,q_SS) · 🔧 shelf
q_P={1\over a},
\qquad
q_S=-{b\over a},
q_{PP}=-{A\over a^3},
\qquad
q_{PS}={Ab-aB\over a^3},
\qquad
q_{SS}={-Ab^2+2abB-a^2C\over a^3}.

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0232 · First inverse transposition (Solve for Substrate) · 🔧 shelf
S_{computed} = P_{measured} ⊖_D D_{measured}. The inverse operation ⊖_D (stripping the Directive) is the partial inverse of ⊕ along the Directive axis. Its existence is guaranteed by the completeness property (Property 3) under the well-posedness condition.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-1021 · First scale-free jet invariant I_1 · 🔧 shelf
I_1={e_1e_2\over e_3}
={ (1-a-b)(ab-a-b)\over ab},

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0234 · First-jet normal discriminant Δ_n · 🔧 shelf
\Delta_n=(u-v)^2(u-w)^2(v-w)^2
=(a-b)^2(a+1)^2(b+1)^2. `Δ_n=0` detects a nontrivial role stabilizer: equal input elasticities/sensitivities, or a derivative equal to the inverse-role boundary `−1`.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0241 · Forward transposition (Solve for Product) · 🔧 shelf
P_{computed} = D_{measured} ⊕ S_{measured}.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0303 · Higher-order transposition (rationality at every order) · 🔧 shelf
The active transposition $t=(D\;P)$ on the order-$r$ jet is obtained from $D=q(P,S)$ by the finite inverse-function theorem: each $q$-derivative is a rational function of the original $f$-jet with denominators a power of $a=f_D$. The first two orders are given in §3; the third-order reach proceeds identically, differentiating the relations $q_P=1/a$, $q_S=-b/a$ once more and substituting, so that every order-$r$ component lies in $\mathbb Q[\,\text{jet},a^{-1}]$ in agreement with §5. The input swap acts at every order by the index transposition $D\leftrightarrow S$, e.g.\ $s(a,b,A,B,C)=(b,a,C,B,A)$ at order $2$. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *restatement*: Denominator power pattern across jet orders (U-0152, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)
- *restatement*: rational finite-jet action (prop:rationalaction) (U-1696, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)

### U-0511 · Per-chart magnitude identity (C)_k · 🔧 shelf
(C)_k = −(1/q²) Σ_pairs Λ² = per-chart sum of squares of the coupling numerators → (C) keeps each chart's coupling magnitude, discards within-chart shape. Verified. — *Verified.*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

### U-0521 · Product-role defining function F_P · 🔧 shelf
F_P(D,S,P)=P-f(D,S).

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0522 · Product-role excess diagnostic $E_P$ · 🔧 shelf
A product-role excess diagnostic is $E_P=\kcrole{P}-\tfrac12(\kcrole{D}+\kcrole{S})$, with analogues for $D$ and $S$.

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *restatement*: Product-role excess diagnostic E_P (U-0523, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)

### U-0542 · q_PPP third-order role-jet formula · 🔧 shelf
q_{PPP}={3A^2-aE\over a^5},

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0543 · q_PPS third-order role-jet formula · 🔧 shelf
q_{PPS}={-3A^2b+3aAB+abE-a^2F\over a^5},

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0544 · q_PSS third-order role-jet formula · 🔧 shelf
q_{PSS}={
3A^2b^2-6aABb+a^2AC+2a^2B^2-ab^2E+2a^2bF-a^3G
\over a^5},

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0545 · q_SSS third-order role-jet formula · 🔧 shelf
q_{SSS}={
-3A^2b^3+9aABb^2-3a^2ACb-6a^2B^2b+3a^3BC+ab^3E-3a^2b^2F+3a^3bG-a^4H
\over a^5}.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0574 · Reynolds symmetrization operator for value-symmetric component · 🔧 shelf
$\varphi_{\mathrm{sym}}(D,S,P) = \frac{1}{6}\sum_{\pi \in S_3} \varphi(\pi(D), \pi(S), \pi(P)).$

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`
- *restatement*: Role Reynolds operator R[m] (U-0575, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)

### U-0592 · Scale-free exponent invariants $I_1^\ell, I_2^\ell$ and exponent discriminant · 🔧 shelf
Scale-free exponent invariants are
\[
I_1^\ell=\frac{(1-m-n)(mn-m-n)}{mn},\qquad
I_2^\ell=\frac{(1-m-n)^3}{mn},
\]
with exponent discriminant $\Delta_\ell=(m-n)^2(m+1)^2(n+1)^2$. At multiplication the coupling channel is flat, so $\Ac=0$; the keystone below is nowhere flat. — *[symbolic]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *exact-duplicate*: Projective exponent invariants I_1^ℓ, I_2^ℓ (U-1176, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)
- *exact-duplicate*: Exponent discriminant Δ_ℓ (U-0215, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)

### U-0594 · Second inverse transposition (Solve for Directive) · 🔧 shelf
D_{computed} = P_{measured} ⊖_S S_{measured}. The inverse operation ⊖_S (stripping the Substrate) is the partial inverse of ⊕ along the Substrate axis.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-1213 · Second scale-free jet invariant I_2 · 🔧 shelf
I_2={e_1^3\over e_3}
={ (1-a-b)^3\over ab}.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0595 · Second-order generator (active transposition on second jet) · 🔧 shelf
With $A=f_{DD},\ B=f_{DS},\ C=f_{SS}$, the input swap acts by
\[
s(a,b,A,B,C)=(b,a,C,B,A).
\]
Under $t=(D\;P)$ the chart $D=q(P,S)$ has
\[
q_P=\frac1a,\qquad q_S=-\frac ba,\qquad
q_{PP}=-\frac{A}{a^3},\qquad
q_{PS}=\frac{Ab-aB}{a^3},\qquad
q_{SS}=\frac{-Ab^2+2abB-a^2C}{a^3},
\]
so that
\[
t(a,b,A,B,C)=
\left(\frac1a,\,-\frac ba,\,-\frac{A}{a^3},\,\frac{Ab-aB}{a^3},\,
\frac{-Ab^2+2abB-a^2C}{a^3}\right).
\]
The maps again satisfy the $S_3$ relations on the regular locus. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *special-case*: Second-order input-swap action s(a,b,A,B,C) (U-1214, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)
- *restatement*: Second-order S_3 group relations (U-0596, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)
- *earlier-conjecture*: Gate B — second-order group law test (U-0758, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)

### U-1233 · Substrate-output chart derivatives (r_D,r_P,r_DD,r_DP,r_PP) · 🔧 shelf
r_D=-{a\over b},
\qquad
r_P={1\over b},
r_{DD}={-Ca^2+2abB-b^2A\over b^3},
\qquad
r_{DP}={Ca-bB\over b^3},
\qquad
r_{PP}=-{C\over b^3}.

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-1276 · Value Vandermonde discriminant Δ_x · 🔧 shelf
\Delta_x=(D-S)^2(D-P)^2(S-P)^2.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`


## Constructions

### U-0014 · Alternating (anti-Reynolds) projection A[m] · 🔧 shelf
\mathcal A[m]={1\over 6}\sum_{\sigma\in S_3}\operatorname{sgn}(\sigma)m(\mathcal T_\sigma\tau). `A[m]` is a signed role detector. Squaring it gives an invariant.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0118 · Coupling operation ⊕ · 🔧 shelf
Defining a coupling operation that mathematically relates the three components through the equation D ⊕ S = P, where ⊕ is a domain-specific coupling satisfying defined formal properties including bilinearity, well-posedness, completeness, invariant preservation, and coupling dependence.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0935 · D-output (directive) chart · 🔧 shelf
the \(D\)-output chart solves
D=q(P,S),
and uses
F_D(P,S,D)=D-q(P,S).

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-0148 · DBP-structure correspondence table
Role-labelled channels <-> Focus-labelled charge distances (STRUCTURAL LINK); Passive S_k relabelling <-> Permutation of foci/charges (EXACT SYMMETRY); Active role recharting <-> Solving/eliminating through a chosen charge/focus branch (EXPLORATORY); Sign/gauge transport <-> Signed-distance sheet changes (EXPLORATORY); Collapsing divisors <-> BPS, discriminant, and entropy branch divisors (DIRECT TEST TARGET); Inverse-channel local curvature <-> Local geometry near wall/discriminant strata (EXPLORATORY); Canonical invariant reduction <-> Passage to symmetric functions and reflection quotient (STRONG STRUCTURAL LINK). — *STRUCTURAL LINK / EXACT SYMMETRY / EXPLORATORY / DIRECT TEST TARGET / STRONG STRUCTURAL LINK*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-0196 · Exact-ℚ probe implementation for first/second-order role maps and projective invariants · 🔧 shelf
Python module defining s1 (first-order input swap), t1 (role swap D<->P for chart D=q(P,S), raising ZeroDivisionError when a=0), s2 and t2 (second-order analogues), compose, assert_s3_jet2 (checks s2∘s2=id, t2∘t2=id, (s2∘t2)^3=id), and first_projective_invariants(a,b) returning I1, I2, Delta computed via e1=1-a-b, e2=ab-a-b, e3=ab with a ZeroDivisionError guard when e3=0.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-1056 · Import-audit principle (Axiom 11 in practice) + worked example · 🔧 shelf
A named theorem / named formula / off-the-shelf decomposition carries the conclusion of a different investigative path... Standing protocol when an import names one of our phenomena: demote it to a navigation target (where to aim), never a closing argument; reproduce the phenomenon on our own machinery; keep any transition the import is blind to as positive evidence that it mislabels the event. Worked example (load-bearing): Abel-Ruffini explains the n=4->5 boundary as the solvable/non-solvable line but it is structurally blind to the n=3->4 transition (none -> quotient shape), which is the carrier's most important move and sits entirely inside the solvable region (S3, S4 both solvable). So solvability is the wrong reading of our transition; the honest object underneath is the normal-subgroup lattice, of which solvability is just one lossy projection. — *noted*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0327 · Informal claim 4 — fault category determination
The method of claim 1, wherein the fault category is determined from a combination of: which invariant failed to close, at which transposition the failure occurred, and the magnitude of the invariant discrepancy.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0343 · Invariant closure evaluation across the three transposition frames · 🔧 shelf
For each physical invariant φ in the invariant set I, compute φ from each of the three transposition frames: φ_1 = φ(D_{measured}, S_{measured}, P_{computed}) (1); φ_2 = φ(D_{measured}, S_{computed}, P_{measured}) (2); φ_3 = φ(D_{computed}, S_{measured}, P_{measured}) (3).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0412 · Method 3: Systematic Configuration Validation (Centrifuge) procedure · 🔧 shelf
For a system with three measured quantities (x_1, x_2, x_3), there exist six possible assignments of these quantities to the Directive, Substrate, and Product roles. The centrifuge diagnostic tests all six assignments to identify the optimal configuration and detect structural properties of the coupling. For each of the six role assignments: (a) Compute the forward and inverse transpositions as described in the parent application. (b) Compute the coupling kernel (including K_G, K_spec, K_hol, and kappa). (c) If the recursive self-audit (Method 2) is employed, compute the closure tuple. (d) Record whether the transpositions are computable (the inverse exists and is unique) or degenerate (the inverse does not exist or is not unique).

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`
- *restatement*: Claim 7 (U-0082, `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`)
- *restatement*: Centrifuge operation / S₃ group structure (U-0049, `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`)

### U-0466 · Output-role coupling channel quadruples $C_P, C_D, C_S$ and OutputRoleCurvSpec · 🔧 shelf
For $P=f(D,S)$ with $q_0=1+a^2+b^2$, the three output-role charts carry the channel quadruples $(\KG,\kc,\ks,\kint)$
\begin{align*}
C_P&=\Bigl(K,\ -\tfrac{B^2}{q_0^2},\ \tfrac{AC}{q_0^2},\ 0\Bigr),\\
C_D&=\Bigl(K,\ -\tfrac{(Ab-aB)^2}{a^2q_0^2},\ \tfrac{A(Ab^2-2abB+a^2C)}{a^2q_0^2},\ 0\Bigr),\\
C_S&=\Bigl(K,\ -\tfrac{(Ca-bB)^2}{b^2q_0^2},\ \tfrac{C(Ca^2-2abB+b^2A)}{b^2q_0^2},\ 0\Bigr),
\end{align*}
with the common Gaussian curvature $K=(AC-B^2)/q_0^2$. The scalar output-role curvature spectrum is $\operatorname{OutputRoleCurvSpec}(f)=\{C_P,C_D,C_S\}$; retaining ordered input labels gives the honest sixfold labelled role-jet curvature object. — *[symbolic]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *special-case*: Product-output curvature tuple C_P (U-1175, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *special-case*: Directive-output curvature tuple C_D (U-0955, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *special-case*: Substrate-output curvature tuple C_S (U-1234, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *restatement*: OutputRoleCurvSpec(f) (U-0467, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`)
- *restatement*: OutputRoleCurvSpec_2(f) (U-0468, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)
- *corollary-of*: Input-swap collapse identities within fixed output role (U-0338, `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`)

### U-1153 · Passive coordinate permutation action · 🔧 shelf
(g,H)\mapsto (P_\sigma g,\;P_\sigma H P_\sigma^T)
is a passive coordinate permutation. — *passive coordinate permutation*

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`
- *exact-duplicate*: Gradient/Hessian transformation under role permutation (U-0287, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)

### U-0518 · PowJet_r role-transposed power derivative tower · 🔧 shelf
\mathsf{PowJet}_{r}(m,n;D,S,P)
=
\left\{
\alpha_\sigma^{\underline i}\beta_\sigma^{\underline j}
{z_\sigma\over x_\sigma^iy_\sigma^j}
:
1\le i+j\le r,
\sigma\in S_3
\right\}.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0555 · Reconciliation: session results are the general-n lift of the n=3 spine papers (CALC-29)
Correspondence table: coupling module M^(n-2,2)=triv+std+S^(n-2,2) <-> coupling carrier O=(kappa_c^P,kappa_c^D,kappa_c^S) in triv+std (papers, n=3, shape absent). CALC-26/27 carrier resolution+threshold <-> faithfulness corollary det dO/d(A,B,C)=8*Lambda_P*Lambda_D*Lambda_S/q0^6 (orbit section 7.3). Dimension threshold n<=4 <-> dimension law dim Z_Sigma = 2-r (anis section 3), the n=3 shadow. Why CALC-28's clean conjecture failed: at n=3 the channel map (A,B,C)->(Lambda_P,Lambda_D,Lambda_S) is LINEAR with det=-1 (anisotropy paper Prop 1), so kappa_c is an invertible quadratic image and Z_Sigma is a clean codim-2 locus -- special to n=3's linear channel map; at n=4 the map into the shape isn't linear, so the locus doesn't factor. — *interpretation (correspondences, Prop-1 explanation, grounded in the papers) / proven (parity-law discharge) / conjecture-open (same S3 question)*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0562 · Regime-determination rule (linear vs. nonlinear channel selection) · 🔧 shelf
When κ is below a predetermined threshold (indicating the system is operating in a substantially linear regime), the diagnostic analysis relies primarily on K_spec. When κ exceeds the threshold (indicating significant nonlinearity), the analysis engages K_hol. This regime determination is automatic and requires no manual configuration.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0584 · Role-holonomy tower HolSpec_r(τ) · 🔧 shelf
\operatorname{HolSpec}_r(\tau)=
\left\{
\partial_x^i\partial_y^jf_\sigma:
 i,j\ge 1,
 i+j\le r,
 \sigma\in S_3
\right\}.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0587 · role_transpose_jet2 primitive · 🔧 shelf
role_transpose_jet2(a,b,A,B,C, sigma) -> exact Fraction tuple

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0590 · RoleEulerTower_r · 🔧 shelf
RoleEulerTower_r = multiset over all role charts of (E1,E2,...,Er)

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-1208 · S-output (substrate) chart · 🔧 shelf
the \(S\)-output chart solves
S=r(D,P),
and uses
F_S(D,P,S)=S-r(D,P).

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-1730 · The spine (common logical order and local/global instantiation) · 🔧 shelf
\boxed{\begin{gathered} \text{carrier}\longrightarrow\text{orbit quotient} \longrightarrow\text{account fibre}\\ \longrightarrow\text{admissible selection} \longrightarrow\text{typed strata} \longrightarrow\text{local normal form} \end{gathered}} ... \begin{array}{c@{\qquad}c} \textbf{framed constraint geometry}&\textbf{global cover geometry}\\[1mm] \text{active output-chart atlas}&\text{signed radical carrier}\\ \downarrow&\downarrow\\ \text{chart-orbit quotient}&\text{norm eliminant and }U=m^2\\ \downarrow&\downarrow\\ \text{curvature-channel account}&\text{physical/shadow root fibre}\\ \downarrow&\downarrow\\ \text{admissible metric}&\text{first definite-pencil exit}\\ \downarrow&\downarrow\\ \text{chart/isotropy strata}&\text{collision/wall strata}. \end{array}

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-0684 · Variant C (Centrifuge-projection hybrid) · 🔧 shelf
Use the centrifuge's identified natural coupling to select the elimination variable. Combines diagnostic richness with numerical stability. — *PROPOSED, NOT YET VALIDATED — Tier 2*

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`


## Worked-Results

### U-0112 · Coupling carrier / A_c retrodiction — THE GATE (CALC-02) · 🔧 shelf
kappa_c^(P) = -25/196; kappa_c^(D) = -1/441; kappa_c^(S) = -1/49; A_c = (kappa_P-kappa_D)^2 + (kappa_D-kappa_S)^2 + (kappa_S-kappa_P)^2 = 42793/1555848 <- target hit exactly. — *computer-verified*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0204 · Example 2: Nonlinear Junction Fault (Nonlinear Regime)
System: DC circuit containing a semiconductor junction. Sensor data: V = 0.65 V, I = 72 mA. Step 2 — Triple identification: D = V = 0.65 V, S = device characteristic, P = I = 72 mA. Step 8 — Coupling kernel (cyclic test): Execute the full role cycle D → S → P → D. Station 1: Given V and device, compute I = 72 mA. Consistent with measurement. Station 2: Given I and V, recover device parameters. Single operating point insufficient for unique recovery — equivalence class returned. Station 3: With recovered parameters (finite precision), recompute V. Result: V ≈ 0.47 V. Holonomy residue: K_hol = |0.65 − 0.47| = 0.18 V. κ is computed as large (exponential nonlinearity). Power invariant drift: from 46.8 mW to 33.9 mW (27.6% degradation per cycle). Step 9 — Fault classification: Large holonomy residue indicates strongly nonlinear coupling. If this system were expected to be operating linearly (e.g., in a forward-biased regime well above the knee), the holonomy magnitude diagnoses the degree of nonlinear deviation. If the holonomy exceeds expected bounds for the component, this indicates junction degradation or operating point drift.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-0206 · Example 3: Centrifuge Validation (Landau system)
System: The same Landau system as Example 2, with variables (phi, T, h). Centrifuge result: 6 role assignments tested. The natural coupling is D = T, S = phi, P = h (temperature drives the order parameter through the field). 4 of 6 configurations are degenerate. The non-degenerate configurations correspond to the physically meaningful role assignments.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

### U-0997 · Example: generic exact jet a=5,b=7,A=2,B=3,C=4
a=5,
\qquad b=7,
\qquad A=2,
\qquad B=3,
\qquad C=4.
Then
q_0=75,
\qquad K=-{1\over 5625}.
The product-output chart gives
C_P=
\left(
-{1\over5625},
-{1\over625},
{8\over5625},
0
\right).
The directive-output chart gives
C_D=
\left(
-{1\over5625},
-{1\over140625},
-{8\over46875},
0
\right).
The substrate-output chart gives
C_S=
\left(
-{1\over5625},
-{1\over275625},
-{16\over91875},
0
\right).
So the active chart orbit is nontrivial, but only across output roles. The passive coordinate orbit would have returned the same tuple six times.

Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

### U-1761 · Finite two-jet witness attempt (negative)
along the single kernel line tried, the only common return root of (C)(s) − C₀ is s = 0. The §7.3 criterion is the local-diffeomorphism / Jacobian test, so the infinitesimal kernel (CALC-06) already establishes the failure rigorously. A genuine finite pair requires solving the 2-dim fiber (C)(H) = (C)(H₀) (4 eqns, 6 unknowns) rather than a straight kernel line — deferred. — *[noted].*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

### U-1045 · Global completeness of the low-degree invariant set
Global completeness of the low-degree invariant set | local tier CERTIFIED; global OPEN | 2 | Converts the sensor set from locally-certified to a completeness theorem — the spine of the credibility document. **Priority #2.** | L1, positioning — *local tier CERTIFIED; global OPEN*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

### U-0312 · I.6 Finite two-state witness for the (2,2) shape
Exact n=4 pair `H₀ ≠ H`, gauge-fixed (role-0 row = 0):
```
H₀ = (H11,H22,H33)=(2,−1,3), (H12,H13,H23)=(1,−2,1)
H  = (H11,H22,H33)=(−2,−2,−6), (H12,H13,H23)=(2,−1,−1)
(C)(H₀) = (C)(H) = (6,33,33,54)  identical magnitude ;  (A) differs in all 12 comps
ΔA isotypic norms: triv 147, std 153, (2,2)=24, sgn=0 ;  Parseval Σ=324
```
Magnitude cannot separate them; the role-pair carrier can. `[computer-verified]` / `[proven]` (pos-def Q₀ on shape plane ⇒ no on-tangent witness, closes CALC-07). CALC-30 · **[CONTAINER]**. — *[computer-verified] / [proven]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

### U-0517 · Power-law charts: exponent orbit and role-degree spectrum · 🔧 shelf
For a power-law coupling $P=D^mS^n$ pass to log coordinates, $\log P=m\log D+n\log S$, with exponent normal $\ell=(-m,-n,1)$. Role transposition permutes the entries of this projective normal, giving the exponent-pair orbit
\[
\mathcal E(m,n)=\Bigl\{(m,n),(n,m),\bigl(\tfrac1m,-\tfrac nm\bigr),\bigl(-\tfrac nm,\tfrac1m\bigr),
\bigl(-\tfrac mn,\tfrac1n\bigr),\bigl(\tfrac1n,-\tfrac mn\bigr)\Bigr\}
\]
and the role-degree spectrum
\[
\operatorname{DegSpec}(m,n)=\Bigl\{m+n,\ m+n,\ \tfrac{1-n}{m},\ \tfrac{1-n}{m},\ \tfrac{1-m}{n},\
\tfrac{1-m}{n}\Bigr\}.
\]
For ordinary multiplication $P=DS$, $(m,n)=(1,1)$ gives $\operatorname{DegSpec}(1,1)=\{2,2,0,0,0,0\}$: the forward chart has degree $2$ while inverse charts $D=P/S$ have degree $0$ in log-role form. For the cubic mixed power $P=D^2S$, $(m,n)=(2,1)$ gives $\operatorname{DegSpec}(2,1)=\{3,3,0,0,-1,-1\}$, distinguishing it from ordinary multiplication though both are monomial. — *[symbolic]*

Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
- *special-case*: Exponent normal ℓ for power-law coupling P=D^mS^n (U-0216, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)
- *exact-duplicate*: Exponent-pair orbit ℰ(m,n) (U-1009, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)
- *exact-duplicate*: Role-degree spectrum DegSpec(m,n) (U-0582, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)
- *special-case*: DegSpec for multiplication P=DS (U-0946, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)
- *earlier-conjecture*: Gate D — power orbit pins (U-1031, `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`)

### U-0689 · Worked example: D(∂P/∂D) is coupling-structural but not T-invariant
The quantity $\varphi = D\,(\partial P/\partial D)$ is coupling-structural --- it is assembled from the Jacobian entry $\partial P/\partial D \in K_{\mathrm{spec}}$ --- yet it multiplies by the value occupying the $D$-slot. Under $\sigma_{12}$ (swap $D \leftrightarrow S$) it becomes $S\,(\partial P/\partial S)$, generically different: for the asymmetric coupling $P = D S^2$ at $(D,S) = (3,4)$ one has $D\,\partial_D P = 48$ while $S\,\partial_S P = 96$. Hence $\varphi$ is not $\T$-invariant, and does not factor through $K$ despite being built from $K$'s ingredients --- precisely because it references a role-labelled value.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`


## Predictions

### U-0242 · Frontier item F1 — order axis r: parity mapped, deeper order-r carrier open
F1 -- Order axis r (largest blank by area)... PARTIALLY MAPPED in CALC-15: the channel bipolynomial generalised to all r (gated on keystone + A_c); parity law confirmed and explained ... The live order-axis target is now the order-r per-(chart, (r+1)-subset) coupling carrier (r x r coupling minor, degree-r/nonlinear), whose S_n-content could carry the deeper Specht modules S^(n-r,r). — *r=1..4 mapped; parity discharged; the deeper order-r carrier is an open design problem*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-1028 · Frontier item F3 — degeneracy loci: ranks reported, boundary varieties never factored
Faithfulness reported rank at a generic point throughout. At n=3 we had the exact locus Lambda_P Lambda_D Lambda_S = 0 (four lines); at n=4 we never factored the degeneracy variety (the analog of 8 Lambda_P Lambda_D Lambda_S / q0^6 -- a 6x6 minor of J_A). The isotropy-locus dimension law dim Z_Sigma = 2-r is an n=3 statement, never lifted. — *generic ranks have; boundary varieties unmapped*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-1810 · Gate C — third-order group law test
For random exact rational third jets, verify the third-order formulas also satisfy the `S_3` relations.

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-1032 · Gate E — Euler tower pins
For `P=D^mS^n`, verify in the forward chart: \[ \mathcal E_2/\mathcal E_1=m+n \] when `m+n≠1`, and verify the third-order identity \[ \mathcal E_3\mathcal E_1=\mathcal E_2^2-2\mathcal E_1\mathcal E_2. \]

> ⚠ scope-corrected: §13 (per the correction note's own scoping)

Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### U-0299 · Healthy-system invariant closure identity · 🔧 shelf
In a healthy system satisfying the well-posedness condition: φ_1 = φ_2 = φ_3 for all φ ∈ I.

Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

### U-1650 · intrinsic orbit--quotient--selection principle
There is a class of systems equipped with \[ (\text{carrier},\text{ symmetry},\text{ quotient}, \text{ real chamber},\text{ selected section},\text{ wall data}) \] and morphisms preserving these data, such that: (i) the local active-recharting systems and global horizon-cover systems are objects of the class; (ii) invariant observables factor through the quotient; (iii) physical observables require the selected section; (iv) selected sections avoid the interior branch locus; (v) boundary degenerations are typed functorially by stabiliser and wall data. — *conjecture*

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-0369 · KC3 — passive triviality (kill condition)
**KC3 — passive triviality.** ∃ permutation that changes `channel_vector(g,H,r)`. — *armed*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0373 · KC7 — completeness sanity (kill condition, soft)
**KC7 — completeness sanity.** ∃ two surfaces, same `{σ_1,…,σ_{n−1}}` and same orientation data, that are *not* related by gauge+permutation. (Soft; flags a missing invariant.) — *armed; soft*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0389 · L3 — higher jets (open lead)
**L3 — higher jets.** This is order-2. Theorem 8.1′ has the full r-jet orbit. Is there an order-3 curvature analog (cubic / third fundamental form), and does the channel split extend to the holonomy tower `HolSpec_r`? — *[OPEN]*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

### U-0394 · Lattice frame — normal-subgroup lattice as common source of the two role-axis transitions
Both transitions we can actually see are readings of the role group's normal-subgroup lattice: S3 has only {1, A3, S3}; S4 gains the normal V4 (and A4) -- exactly the V4 whose quotient S4/V4 ~= S3 carries the (2,2) shape doublet (CALC-10); S5 collapses it (nothing proper but the simple A5). So n=3->4 = lattice gains V4 -> carrier gains the shape doublet, solvability unchanged; n=4->5 = lattice collapses -> resolvent mechanism lost and solvability fails, simultaneously. — *both transitions verified; lattice-as-common-source is a working frame on 2 data points*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-1143 · Order axis parity law confirmed as normalization artifact (CALC-15 + CALC-15a) · 🔧 shelf
Parity law -- CONFIRMED, and it is the normalization (not a deep arithmetic fact). Mechanism (structural, proven): the bordered-minor total is a polynomial in the rational jet, so the field is fixed entirely by norm = q^((r+2)/2) -- an integer power of q for even r (-> Q), and q^k*sqrt(q) for odd r (-> Q(sqrt q)). Order-r role anisotropy A_c^(r) is rational for all r including r=3 because A_c^(r) is degree-2 in the densities and a pure-sqrt(q) term clears under squaring. CALC-15a: cross-checked against compiled PDF: Def-1 channel triple (Lambda_P,Lambda_D,Lambda_S) = (-5/4, 1/6, 1/2); Remark 1 (section 5): the plain bordered Hessian is a different (Gauss-Kronecker-type) invariant, not the coupling channel -- verified (returns +/-1/2 on chart P, != Lambda_P=-5/4). — *gates computer-verified; parity law computer-verified on n=5, normalization mechanism proven; A_c^(r) rational computer-verified; deeper-rep order-r carrier open design problem*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0496 · Part VI — Frontier map F3/F4/F6/F7
Frontier map F3/F4/F6/F7: degeneracy varieties (not just generic ranks); the local↔global residue↔cycle-type isthmus (named in 3 papers, computed in none); ambient-curvature wall gates; moduli chart vs single-surface pins. `[open]` — *[open]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
