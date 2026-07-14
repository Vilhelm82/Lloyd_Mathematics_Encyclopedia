# Inventory — Elliptic integrals, periods and isogenies

_162 consolidated items (44 duplicate/restated units folded in as cross-references). Companion to the [subject article](../subjects/periods-elliptic.md)._

[← master inventory](../INVENTORY.md) · [subject article →](../subjects/periods-elliptic.md)


## Theorems

### U-0715 · a≠c elliptic-section pass: spectator P-self enters the period curve (CALC-24 Part E.4) · 🔧 shelf
For M=[[A,h,0],[h,b,0],[0,0,G]], the asymptotic-cone Gauss-Bonnet integrand collapses analytically to period curve y^2 = (1-C^2)(alpha*C^2+beta*C+gamma), branch points {+1,-1, roots of alpha*C^2+beta*C+gamma}, alpha = A + h^2/A - G, beta = -2h*sqrt(h^2/A-b)/sqrt(A), gamma = h^2/A - b + G. The G=A slice collapses to j_formula(2h/(A-b)) exactly -- the tan(2theta) law is the G=A cross-section. Spectator P-self G enters alpha and gamma: sweeping G alone at fixed keystone coupled block hits G=1/2 -> j=1728 (Gamma(1/4)), G=1 -> j=128 (keystone), G=3/2 -> j=8000 (d=-8 CM), G=2 -> j=61714.3. Spectator self-scale is the unique knob breaking the Gamma(1/4) ceiling: the coupled-block-only family is capped at j<=1728; only the spectator self-scale, by driving all four branch points real, breaks past it. — *proven (curve derivation, ceiling-break at alpha=0) / computer-verified (gates, G-sweep, exact CM hits)*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0723 · Correct Theorem Spine · 🔧 shelf
The primary DBP total-curvature constant is a third-kind curvature period
associated with the minimal non-CM DBP curve E_128.

Its complete elliptic-integral expression is naturally written on the
Legendre curve E_lambda with j = 10976.

The curves E_lambda and E_128 are 2-isogenous.

The Galois conjugation sqrt(2)->-sqrt(2) sends lambda -> 1-lambda,
which swaps the complementary Legendre period presentation.

The dual Galois-conjugate DBP constant is a Cauchy-principal-value
third-kind period on E_lambda.

Its imaginary branch ambiguity is exactly controlled by a DBP-weighted
residue equal to 4.

Therefore each one-sided continuation differs from the CPV value by
±4*pi*i, and the two one-sided continuations differ by 8*pi*i.

The primary and dual constants are not the ordinary first-kind period
lattice generators.

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0996 · Exact value of Res_bare · 🔧 shelf
Res_bare =
-2^(1/4) * (3 + 2*sqrt(2))

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0194 · Exact value of Res_DBP · 🔧 shelf
Res_DBP = 4 — *CERTIFIED*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`
- *corollary-of*: P * Res_bare = 4 (derivation) (U-1149, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *restatement*: Source pole and residue for -iΘ (U-0746, `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`)
- *restatement*: Stage-1 residue theorem (P·Res=4) (U-1224, `cella:archive/pre-canon/LEADS.md`)
- *restatement*: Residue theorem explains the imaginary artifact (U-0569, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)

### U-1898 · Fixed-curve trace-path comparison on E_128 · 🔧 shelf
With A_E the primitive real-projective-circle lift and mu_E the positive pole meridian, [Gamma_-^up]=[Gamma_+]+[A_E] and [Gamma_-^down]=[Gamma_+]+[A_E]+[mu_E]. Thus the upper comparison coordinates are (a,b,c)=(1,0,0), while the lower meridian coordinate is c+1=1. — *exact relative comparison integers*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/DBP_CCE5_ABSOLUTE_CALIBRATION_THEOREM_v1.0.md`

### U-1853 · Pole-free compilation of H_- (0.2) · 🔧 shelf
\boxed{ H_-=\int_0^1 g_-(t)\,dt. } \tag{0.2} — *Result / boxed*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-1852 · Pole-free compilation of J_+ (0.1) · 🔧 shelf
\boxed{ J_+=\int_0^1 g_+(t)\,dt } \tag{0.1} — *Result / boxed*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`


## Theorems

### U-1872 · Stage 1 residue theorem · 🔧 shelf
"For `ω = P·dx/((1−n′x²)·y)` on `y² = (1−x²)(1−k′²x²)`, `P = −2^(7/4)(3−2√2)`, pole `x₀ = 1/√n′`:\nx₀² = 12√2−16 ;  1−x₀² = (3−2√2)² ;  1−k′²x₀² = 3−2√2 ;  n′·(3−2√2) = √2/8\nRes_bare(+x₀) = −2^(1/4)(3+2√2) ;   P·Res_bare = 4   (exactly)\nHand derivation plus machine proof: `minimal_polynomial(P·Res_bare) = x − 4` (sign carried; no branch ambiguity)." — *PROVEN (Stage 1 — the residue theorem)*

> ⬆ supersedes U-0992

Source: `cella:research/derivations/DUAL_CONSTANT_CLOSEOFF.md`


## Theorems

### U-1820 · Theorem 3.1 — Common trace differential (3.2)-(3.4) · 🔧 shelf
### Theorem 3.1 — Common trace differential
\[
\boxed{
\omega_\epsilon+T_\epsilon^*\omega_\epsilon
=
\phi_\epsilon^*
\left(\iota_\epsilon^{-1}\Theta\right).
}
\tag{3.2}
\]
Equivalently,
\[
(\phi_\epsilon)_*\omega_\epsilon
=
\iota_\epsilon^{-1}\Theta.
\tag{3.3}
\]
Thus
\[
(\phi_+)_*\omega_+=\Theta,
\qquad
(\phi_-)_*\omega_-=-i\Theta.
\tag{3.4}
\] — *Theorem 3.1*

> ⬆ supersedes U-1005

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1822 · Theorem 5.1 — Exact logarithmic anti differential (5.8) · 🔧 shelf
### Theorem 5.1 — Exact logarithmic anti differential
\[
\boxed{
\alpha_\epsilon
=
R_\epsilon\,d\log f_\epsilon.
}
\tag{5.8}
\] — *Theorem 5.1*

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1823 · Theorem 6.1 — Primary anti-period (6.2)-(6.4) · 🔧 shelf
### Theorem 6.1 — Primary anti-period
In the primary channel,
\[
f_+
=
\frac{y+2itu}{y-2itu}.
\]
For \(-m_+<u<0\) on the upper oval, \(f_+\) lies on the unit circle and its continuous argument increases from \(-\pi\) to \(0\). Therefore
\[
\Delta_{\gamma_+}\log f_+=i\pi.
\]
Using \(R_+=4i\),
\[
\boxed{
I_{\rm primary}-I_{\rm primary}^T
=
-4\pi.
}
\tag{6.2}
\]
Equivalently,
\[
\boxed{
I_{\rm primary}^T
=
I_{\rm primary}+4\pi.
}
\tag{6.3}
\]
With the standing numerical pin,
\[
I_{\rm primary}^T
\approx
7.55587991169875418480055237259123388873168274077882.
\tag{6.4}
\] — *Theorem 6.1*

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0747 · Theorem 6.2 -- Dual anti-period · 🔧 shelf
In the dual channel, f_- = \frac{y+2tu}{y-2tu}. The real path crosses the simple zero corresponding to the third-kind pole. The real principal value is the endpoint difference of \log|f_-|: \log|1|-\log|-1|=0. Hence \operatorname{CPV} \left( I_{\rm dual}-I_{\rm dual}^T \right) = 0. \tag{6.5} Equivalently, I_{\rm dual}^{T,\rm CPV} = I_{\rm dual,CPV}. \tag{6.6}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
- *restatement*: Dual exact zero-CPV polar subtraction (U-0958, `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`)


## Propositions

### U-1828 · Common pole image X=-7 and points P, -P (8.1)-(8.2) · 🔧 shelf
Both complementary pole pairs map to
\[
X=-7.
\tag{8.1}
\]
On \(E_{128}\),
\[
P=(-7,20i),
\qquad
-P=(-7,-20i).
\tag{8.2}
\]

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0720 · Complete-interval K/Pi reduction of the anti-period · 🔧 shelf
I_\epsilon-I_\epsilon^T = -t^7A_\epsilon \Bigg[ \Pi(n_\epsilon;m_\epsilon) -\frac{c_\epsilon}{\bar m_\epsilon}K(m_\epsilon) + \frac{c_\epsilon m_\epsilon}{\bar m_\epsilon} \Pi(\bar m_\epsilon;m_\epsilon) \Bigg]. \tag{4.8} There is no incomplete amplitude. Equation (4.8) is already a complete-period reduction.

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1882 · DBP corridor lateral pole-side calibration · 🔧 shelf
On the upper return stem sigma(h)=1+h(-1/2+i), 0<h<=1, the continued terminal sheet has Im(rho)<0 and therefore Im(m)<0 for m=1/2-1/(2rho); the conjugate lower stem has Im(m)>0. Thus upper selects delta_-^up and lower selects delta_-^down on the exact interval h_0=1. — *exact algebraic sign argument*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/03_cce2_corridors/DBP_CORRIDOR_LATERAL_CALIBRATION_v1.0.md`

### U-0957 · Dual cancellation to smooth g_- · 🔧 shelf
Dual cancellation to smooth (g_-) | Closed | Native route theorem v1.0 — *Closed*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-0817 · E_lambda is 2-isogenous to E_128 · 🔧 shelf
E_lambda is 2-isogenous to E_128. — *CERTIFIED*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`
- *restatement*: Degree-two isogenies to E_128 (U-0812, `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`)

### U-1107 · Lower analytic continuation · 🔧 shelf
lower continuation =
I_dual_CPV - 4*pi*i

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1888 · Minimal coefficient-ring diamond for DBP relative classes · 🔧 shelf
The legal coefficient rings form the diamond Z -> Z[1/2], Z -> Z[i], Z[1/2] -> Z[1/2,i], Z[i] -> Z[1/2,i]. The minimal rings are Z for delta_up and delta_down, Z[1/2] for delta_CPV, Z[i] for i delta_up and i delta_down, and Z[1/2,i] for i delta_CPV. — *coefficient ring diamond*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/04_cce3_relative_classes/DBP_COEFFICIENT_RING_DIAMOND_v1.0.json`


## Propositions

### U-1876 · Period controls (ω1, ω2, rhombic relation) · 🔧 shelf
"Period controls, gated against independent Carlson-RF computation (exact to working precision): `ω₁ = 2^(7/4)·K(k²)`, `Im ω₂ = −2^(3/4)·K(k′²)`, `Re ω₂ = ω₁/2` (rhombic). The 2^(7/4) scale in both constants is the period normalization." — *CERTIFIED (numerics, with scope)*

> ⬆ supersedes U-0992

Source: `cella:research/derivations/DUAL_CONSTANT_CLOSEOFF.md`


## Propositions

### U-1163 · Positive radicands and safe denominators · 🔧 shelf
Positive radicands and safe denominators | Closed conservatively | Build spec §7 — *Closed conservatively*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-1856 · Positivity and continuity of radicands (§0 closing remark) · 🔧 shelf
The radicands are strictly positive on ([0,1]), and both integrands extend continuously to the endpoints. No principal-value operation remains in (0.4). — *Result*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-0742 · Primary anti-period -4π · 🔧 shelf
Primary anti-period (-4\pi) | Closed | Landen--Trace v1.1 — *Closed*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-1173 · Primary compactification to smooth g_+ · 🔧 shelf
Primary compactification to smooth (g_+) | Closed | Native route theorem v1.0 — *Closed*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-1202 · Residue list by sheet convention
The residues cancel pairwise. Depending on sheet convention, the residue list is one of:

+4, -4, +4, -4

or:

+4, -4, -4, +4

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1829 · Residues of Theta and -i Theta at P (8.3) · 🔧 shelf
The residues are
\[
\operatorname{Res}_{P}(\Theta)=4i,
\qquad
\operatorname{Res}_{P}(-i\Theta)=4.
\tag{8.3}
\]

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`


## Propositions

### U-1877 · Structural duality: shared j-invariant and Galois period swap · 🔧 shelf
"λ(1−λ) = 1/8 for both moduli  ⟹  j(Legendre curve) = 10976 for primary AND dual\nΦ₂(128, 10976) = 0            ⟹  2-isogenous to the minimal j = 128 model\nλ ↦ 1−λ is an isomorphism      ⟹  primary/dual Legendre curves are THE SAME curve;\n                                   Galois conjugation acts as the period swap" — *STRUCTURAL (the honest duality)*

> ⬆ supersedes U-0843

Source: `cella:research/derivations/DUAL_CONSTANT_CLOSEOFF.md`


## Propositions

### U-1235 · Sum of residues vanishes / pairwise opposite residues
sum of all residues = 0

and:

each pole pair over the same x-value has opposite residues.

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0856 · Third-kind vs first-kind periods (correct statement)
The primary and dual DBP constants are third-kind curvature periods on the
Legendre 2-isogenous model E_lambda.

They are not the fundamental holomorphic period lattice generators.

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`
- *earlier-conjecture*: Refuted period-lattice-completion claim (U-0745, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *restatement*: Lattice completion refuted as stated (U-0835, `cella:archive/pre-canon/LEADS.md`)


## Propositions

### U-1874 · Two-route CPV agreement certification · 🔧 shelf
"Two independent CPV routes — complex-contour and the regular interchange identity `PV Π(n′;m) = K(m) − Π(m/n′; m)` with `m/n′ = 2√2−2 < 1` — agree to `3.2e−136` at dps 270. The 220-digit pin above is two-route certified to that floor and single-route (regular path, dps-stable) beyond." — *CERTIFIED (numerics, with scope)*

> ⬆ supersedes U-0992

Source: `cella:research/derivations/DUAL_CONSTANT_CLOSEOFF.md`


## Propositions

### U-0671 · Unsupported claim: dual constant as physical forbidden-region curvature
[UNSUPPORTED / DO NOT CLAIM]
The dual constant has not been shown to equal curvature over a physical
or classically forbidden DBP integration cycle.

Certified meaning currently available:

The dual constant is the Galois-conjugate / complementary-Legendre
principal-value third-kind period on the 2-isogenous Legendre model.

No physical change-of-variables from the DBP surface to a shadow-domain cycle has been proven. — *UNSUPPORTED / DO NOT CLAIM*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1274 · Upper analytic continuation · 🔧 shelf
upper continuation =
I_dual_CPV + 4*pi*i

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0673 · V.1 — j=128 is non-CM, hence no Chowla–Selberg evaluation
j=128 is rational and not among the 13 class-number-1 CM values ⟹ **provably non-CM** ⟹ no Chowla–Selberg Γ-evaluation; provably not π·algebraic, not Γ(1/3), not Γ(1/4). The `DS` shear is exactly what breaks the algebraic·π cleanliness. `[computer-verified to 60–61 digits; reduction proven link-by-link]`. CALC-23 · **[CONTAINER]** (constant also in **[EVAL]** `constant_hunt/dbp_total_curvature.py`). — *[computer-verified to 60–61 digits; reduction proven link-by-link]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`


## Lemmas

### U-0876 · Algebraic cancellation identity · 🔧 shelf
(3 - 2*sqrt(2))*(3 + 2*sqrt(2)) = 1

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0877 · Algebraic identity uG'-2G for the curve · 🔧 shelf
uG_\epsilon'(u)-2G_\epsilon(u) = u(u^2-b). \tag{5.10}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0755 · Exact rational trace identity · 🔧 shelf
F_\epsilon(u)+F_\epsilon(b/u) = -4+\frac{40}{X+7} = -4\frac{X-3}{X+7}. \tag{3.7}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1013 · Factorization of G_epsilon minus ell_epsilon^2 u^2 · 🔧 shelf
G_\epsilon(u)-\ell_\epsilon^2u^2 = u(u-u_{0,\epsilon})(u-u_{1,\epsilon}). \tag{5.11}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1865 · Rationalizing identity A^2 - 2P_- = -t^2 D (3.2) · 🔧 shelf
Use (z=t/w), and write A=t^2+2w^2, \qquad D=t^2-8w^2. The compactified form of (2.4) is initially 16\frac{A/\sqrt{P_-}-\sqrt2}{D}. \tag{3.1} The exact identity A^2-2P_-=-t^2D \tag{3.2} rationalizes the numerator and cancels (D) identically. This gives (0.4) without a branch or pole test at runtime. — *The exact identity ... rationalizes*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-1862 · Vanishing of CPV integral of polar kernel (2.3) · 🔧 shelf
\operatorname{CPV}\int_0^\infty p(z)\,dz=0. \tag{2.3} — *Consequently*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`


## Corollarys

### U-0883 · Anti-invariance and vanishing trace of alpha_epsilon · 🔧 shelf
T_\epsilon^*\alpha_\epsilon=-\alpha_\epsilon \tag{4.3} and (\phi_\epsilon)_*\alpha_\epsilon=0. \tag{4.4} Thus \alpha_\epsilon does not descend as an ordinary meromorphic differential on the quotient.

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0721 · Completed dual CPV channel period formula · 🔧 shelf
-i\, \operatorname{CPV} \int_{\Gamma_-}\Theta = 2I_{\rm dual,CPV}. \tag{7.5} Equivalently, I_{\rm dual,CPV} = -\frac i2 \operatorname{CPV} \int_{\Gamma_-}\Theta. \tag{7.6} Equations (7.4) and (7.6) are the completed DBP Landen--Trace reductions.

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0722 · Completed primary channel period formula · 🔧 shelf
\int_{\Gamma_+}\Theta = 2I_{\rm primary}+4\pi. \tag{7.3} Equivalently, I_{\rm primary} = \frac12\int_{\Gamma_+}\Theta-2\pi. \tag{7.4}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`


## Corollarys

### U-1873 · Continuation-offset and pairwise-cancellation corollaries · 🔧 shelf
"Corollaries: one-sided continuation differs from CPV by ±4πi; the two continuations differ by 8πi; residues at the four curve points over ±x₀ cancel pairwise (gate G3b)." — *PROVEN (Stage 1 — the residue theorem)*

> ⬆ supersedes U-0992

Source: `cella:research/derivations/DUAL_CONSTANT_CLOSEOFF.md`


## Corollarys

### U-1859 · Endpoint values of g_+ (1.2) · 🔧 shelf
g_+(0)=-2\sqrt2, \qquad g_+(1)=16. \tag{1.2} Since (P_+) is a sum of nonnegative terms and (t,w) cannot vanish simultaneously, (P_+>0) on the closed interval. — *Result*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-1866 · Endpoint values of g_- (3.3) · 🔧 shelf
The endpoint values are g_-(0)=0, \qquad g_-(1)=16(1-\sqrt2). \tag{3.3} — *Result*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-1519 · Principal anti pole divisor · 🔧 shelf
Corollary 5.2 -- Principal anti pole divisor. The pole-residue divisor of \alpha_\epsilon is the divisor of f_\epsilon. Hence it is principal. This is why non-torsion of the descended pole P=(-7,20i) does not obstruct reduction of the anti differential: the trace and anti sectors are different. Indeed, the trace of \alpha_\epsilon is zero.

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1864 · Removable-singularity value of r_- at z_0 (2.5) · 🔧 shelf
The apparent singularity in (2.4) is removable. Its value at (z_0) is r_-(z_0)=-\frac{16\sqrt2}{25}. \tag{2.5} — *Result*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-1867 · Value of g_- at former pole location t_0 (3.4) · 🔧 shelf
At the former pole, where t_0=\frac{2\sqrt2}{1+2\sqrt2}, the smooth formula has value g_-(t_0) = -\frac{128+144\sqrt2}{25}. \tag{3.4} Finally, P_-=(t^2-w^2)^2+w^4>0 on ([0,1]), so (0.4) is real and finite everywhere. — *Result*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`


## Definitions

### U-1821 · Anti-translation differential alpha_epsilon (4.1) · 🔧 shelf
\[
\boxed{
\alpha_\epsilon
=
\omega_\epsilon-T_\epsilon^*\omega_\epsilon.
}
\tag{4.1}
\]

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1753 · Auxiliary roots u0, u1 and value z0 · 🔧 shelf
u_{0,\epsilon}=\frac{d_\epsilon}{n_\epsilon}, \qquad u_{1,\epsilon}=\frac b{u_{0,\epsilon}}. \tag{5.1} z_{0,\epsilon} = u_{0,\epsilon}+a_\epsilon+\frac b{u_{0,\epsilon}} = -4\epsilon s. \tag{5.2}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0090 · Complementary-interval quantities bar m_epsilon, c_epsilon and identity · 🔧 shelf
\bar m_\epsilon=1-m_\epsilon, \qquad c_\epsilon=\frac{m_\epsilon}{m_\epsilon-n_\epsilon}. \tag{4.5} For the DBP parameters, \frac{d_\epsilon}{m_\epsilon-n_\epsilon} = \bar m_\epsilon. \tag{4.6}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0719 · Complete elliptic integrals K(m) and Pi(n;m) · 🔧 shelf
K(m)= \int_0^1 \frac{dr}{\sqrt{(1-r^2)(1-mr^2)}}, \qquad \Pi(n;m)= \int_0^1 \frac{dr} {(1-nr^2)\sqrt{(1-r^2)(1-mr^2)}}. \tag{1.5}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0924 · Constant d_epsilon and F_epsilon in u-coordinate · 🔧 shelf
d_\epsilon=m_\epsilon(1-n_\epsilon) = \frac{1+\epsilon s}{16}. In the u-coordinate, F_\epsilon(u) = A_\epsilon \frac{m_\epsilon}{d_\epsilon-n_\epsilon u} -B_\epsilon. \tag{3.6}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0097 · Constants ell_epsilon and R_epsilon with channel values · 🔧 shelf
\ell_\epsilon = -\frac{2it}{\iota_\epsilon}, \qquad R_\epsilon = \frac{4i}{\iota_\epsilon}. \tag{5.3} Thus \ell_+=-2it, \qquad R_+=4i, \tag{5.4} \ell_-=-2t, \qquad R_-=4. \tag{5.5}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0724 · DBP complete-integral values I_epsilon · 🔧 shelf
I_\epsilon = -t^7 \left[ A_\epsilon\Pi(n_\epsilon;m_\epsilon) -B_\epsilon K(m_\epsilon) \right], \tag{1.6} with I_- interpreted as a Cauchy principal value on the real path.

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0147 · DBP parameters m_epsilon, n_epsilon, A_epsilon, B_epsilon · 🔧 shelf
m_\epsilon=\frac{2-\epsilon s}{4}, \qquad n_\epsilon=\frac{4-3\epsilon s}{8}, \tag{1.1} ... A_\epsilon=3+2\epsilon s, \qquad B_\epsilon=2+2\epsilon s. \tag{1.2}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
- *restatement*: lambda (U-1087, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *special-case*: k^2 (primary parameter) (U-1077, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *restatement*: lambda_dual (U-1089, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *special-case*: k_dual^2 (U-1078, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *special-case*: n (primary parameter) (U-1113, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *special-case*: n_dual (U-1117, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *restatement*: Complementary DBP parameters and involution (U-0718, `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`)

### U-1819 · Differential omega_epsilon (1.10) · 🔧 shelf
\[
\boxed{
\omega_\epsilon
=
-\frac{t^7}{2}
F_\epsilon(x)\frac{dx}{y}.
}
\tag{1.10}
\]
If \(\gamma_\epsilon\) is the upper real path \(x:0\to m_\epsilon\), then
\[
\int_{\gamma_\epsilon}\omega_\epsilon=I_\epsilon.
\tag{1.11}
\]

> ⬆ supersedes U-1154

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1855 · Dual kernel g_-(t) and P_-(t) (0.4) · 🔧 shelf
P_-(t)=t^4-2t^2w^2+2w^4=(t^2-w^2)^2+w^4, \boxed{ g_-(t)= -\frac{16t^2} {\sqrt{P_-(t)}\left(t^2+2w^2+s\sqrt{P_-(t)}\right)}. } \tag{0.4} — *boxed*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-0165 · E_128 (minimal DBP curve) · 🔧 shelf
E_128:
y^2 = w*(1 - w)*(1 + w^2)

Equivalently, in minimal Weierstrass form:

Y^2 = X^3 - X^2 + X - 1

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0728 · E_lambda (Legendre curve) · 🔧 shelf
E_lambda:
y^2 = (1 - x^2)*(1 - lambda*x^2)

or equivalently:

Y^2 = X*(1 - X)*(1 - lambda*X)

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1886 · Endpoint relative-class basis for the DBP Legendre third-kind family · 🔧 shelf
At u_-=(sigma=1,rho=-sqrt(2)), use the ordered basis (A_-,B_-,mu_-,delta_-^up), compact intersection matrix [[0,1],[-1,0]], boundary vector (0,0,0,1), compact submodule Z[A_-]+Z[B_-], and quotient basis (mu_-,delta_-^up). — *basis manifest*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/04_cce3_relative_classes/DBP_RELATIVE_CLASS_BASIS_MANIFEST_v1.0.json`

### U-1030 · Function F_epsilon(x) · 🔧 shelf
F_\epsilon(x) = A_\epsilon \frac{m_\epsilon}{m_\epsilon-n_\epsilon x} -B_\epsilon, \tag{1.9}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1043 · Genus-1 curve C_epsilon · 🔧 shelf
C_\epsilon: \qquad y^2=x(x-1)(x-m_\epsilon). \tag{1.7}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0315 · I_primary (total Gaussian-curvature integral) · 🔧 shelf
I_primary = double_integral_S K_G dA

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0729 · Im(omega_2) (period control) · 🔧 shelf
Im(omega_2) =
-2^(3/4) * K(k_dual^2)

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0831 · Isogenous coordinates z, v · 🔧 shelf
z=u+a_\epsilon+\frac bu, \qquad v=y\left(1-\frac b{u^2}\right). \tag{2.4}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1892 · Marked relative Legendre fibre for the DBP K/E/Pi connection · 🔧 shelf
In u=x/m coordinates the ordered branch sections are 0,1,q=1/m,infinity and the selected third-kind pole is p=1/n. The marking has A equal to the doubled selected lift [0,1], B the doubled arc [1,q] with holomorphic period +2iK(1-m), mu the positive pole meridian, delta the selected lateral lift, A.B=+1, and partial(A,B,mu,delta)=(0,0,0,beta). — *Marking*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/DBP_CCE5_ABSOLUTE_CALIBRATION_THEOREM_v1.0.md`

### U-0734 · omega_1 (period control) · 🔧 shelf
omega_1 =
2^(7/4) * K(k^2)

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1141 · omega_bare (bare third-kind differential) · 🔧 shelf
omega_bare =
dx / ((1 - n*x^2)*y)

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0459 · omega_DBP (DBP-weighted differential) · 🔧 shelf
omega_DBP =
P * omega_bare

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1818 · Parameters t, s, epsilon · 🔧 shelf
\[
t=2^{1/4}>0,
\qquad
s=t^2=\sqrt2,
\qquad
\epsilon\in\{+1,-1\}.
\]
The primary channel is \(\epsilon=+1\); the dual channel is \(\epsilon=-1\).

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1863 · Polar-subtracted regular integrand r_-(z) (2.4) · 🔧 shelf
H_-=\int_0^\infty r_-(z)\,dz, r_-(z)= \frac{16}{z^2-8} \left( \frac{z^2+2}{\sqrt{z^4-2z^2+2}}-\sqrt2 \right). \tag{2.4} — *Thus*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-1861 · Pole location, residue, and exact polar kernel p(z) (2.2) · 🔧 shelf
The pole is at z_0=\sqrt8=2\sqrt2 and has residue (4). Introduce the exact polar kernel p(z)=\frac{16\sqrt2}{z^2-8}. \tag{2.2} It has the same residue, and p(z)= \frac{d}{dz} \left[ 4\log\left|\frac{z-2\sqrt2}{z+2\sqrt2}\right| \right]. — *Result*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-1854 · Primary kernel g_+(t) and P_+(t) (0.3) · 🔧 shelf
Put (w=1-t) and (s=\sqrt2). P_+(t)=t^4+2t^2w^2+2w^4, \boxed{ g_+(t)= 16\frac{t^2-2w^2}{t^2+8w^2}\frac1{\sqrt{P_+(t)}} } \tag{0.3} — *boxed*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-1186 · Rational function f_epsilon · 🔧 shelf
f_\epsilon = \frac{y-\ell_\epsilon u} {y+\ell_\epsilon u}. \tag{5.7}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1201 · Res_bare · 🔧 shelf
Res_bare =
Res_{x=x0}(omega_bare)

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0568 · Res_DBP (DBP-weighted residue) · 🔧 shelf
Res_DBP =
P * Res_bare

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1203 · Residue-theorem setup: s, n, m, P, x0 · 🔧 shelf
s = sqrt(2)

n = n_dual = (4 + 3*s)/8

m = k_dual^2 = (2 + s)/4

P = -2^(7/4) * (3 - 2*s)

x0 = 1 / sqrt(n)

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1219 · Sign choice iota_epsilon · 🔧 shelf
\iota_\epsilon^2=\epsilon, \qquad \iota_+=1, \qquad \iota_-=i. \tag{2.6}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1238 · Target of the native evaluator
Build a certified native integral executor whose floating readings carry exact roundoff accounts, whose mathematical truncation error has an explicit proof, and whose first value bracket is formed only at the terminal cut.

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-1261 · Trace differential Theta on E_128 · 🔧 shelf
\Theta = 8\frac{X-3}{X+7}\frac{dX}{Y}. \tag{3.1}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
- *restatement*: Common trace differential Θ (U-0717, `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`)

### U-1262 · Trace-image paths Gamma_epsilon and their directions · 🔧 shelf
\Gamma_\epsilon=\phi_\epsilon(\gamma_\epsilon). Then \Gamma_+: \quad X=1\longrightarrow+\infty, \Gamma_-: \quad X=1\longrightarrow-\infty. \tag{7.1}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
- *restatement*: Primary trace path 1 to +infinity (U-0744, `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`)
- *restatement*: Dual trace path 1 to -infinity and sheet (U-0727, `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`)

### U-1284 · Weierstrass-model coordinates u, a_epsilon, b · 🔧 shelf
u=x-m_\epsilon, \qquad a_\epsilon=2m_\epsilon-1=-\frac{\epsilon s}{2}, \qquad b=m_\epsilon(m_\epsilon-1)=-\frac18. \tag{2.1}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`


## Notations

### U-0732 · Load-bearing correction: E_128 vs E_lambda · 🔧 shelf
All period-lattice claims must specify which curve they refer to:

- E_128: the minimal DBP j = 128 curve.
- E_lambda: the Legendre j = 10976 curve on which K/Pi are naturally written.

The two are 2-isogenous, not identical.

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`


## Formulas

### U-0881 · Alternate closed form of the anti-invariant coefficient · 🔧 shelf
F_\epsilon(u)-F_\epsilon(b/u) = -\frac{A_\epsilon m_\epsilon}{d_\epsilon} \frac{u^2-b} {(u-u_{0,\epsilon})(u-u_{1,\epsilon})}. \tag{5.9}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0046 · Carrier invariant is tan(2*theta), not coupling magnitude (CALC-24 Part E.3) · 🔧 shelf
sigma = 2h/(lambda-b) = tan(2*theta), with j(M) = j_formula(sigma) [proven, symbolic]. sigma = off-diagonal over diagonal-difference of the coupled block = tangent of its principal-axis rotation angle. A pre-registered alternative sigma^2=4(h^2-lambda*b)/lambda^2 was tested and falsified. A fault perturbing only the S self-term b lands exactly on CM walls: b=1-sqrt3 -> j=0 (Gamma(1/3) floor); b=1-3*sqrt7 -> j=-3375 (d=-7). Blind spot: (h=1/2,b=0), (h=1,b=-1), (h=1/4,b=1/2) are three distinct forms, all sigma=1, all j=128. — *proven (symbolic identity) / computer-verified (fault-injection wall-landings, aliasing triple)*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: V.2 — true carrier invariant σ = tan(2θ) (U-0677, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)

### U-0910 · Certification gate: two-route agreement · 🔧 shelf
abs(CPV_route_A - CPV_route_B) < 1e-130

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0716 · Closed form for I_primary · 🔧 shelf
I_primary =
-2^(7/4) * [
    (3 + 2*sqrt(2))*Pi(n ; k^2)
    - (2 + 2*sqrt(2))*K(k^2)
] — *CERTIFIED / STANDING RESULT*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`
- *special-case*: Certified numerical value of I_primary (U-0913, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *restatement*: Primary constant matches j=128 standing result (U-0519, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *restatement*: Primary dual constant (physical total curvature) (U-0743, `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`)
- *restatement*: V.1 Total curvature is a genuine non-CM elliptic period (j=128) (U-0672, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *restatement*: Total Gaussian curvature is a genuine non-CM elliptic period, j=128 (CALC-23) (U-0749, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *restatement*: Arithmetic track j=128 non-CM result summary (U-0714, `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`)

### U-0947 · Delta(E_128) · 🔧 shelf
Delta(E_128) = -256 = -2^8

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0813 · Differential relation dX/Y under the isogeny · 🔧 shelf
\frac{dX}{Y} = \frac{\iota_\epsilon}{t}\frac{du}{y}. \tag{3.5}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0815 · Dual (Galois conjugate, CPV) constant · 🔧 shelf
**Dual** (Galois conjugate, CPV):
obtained by \(\sqrt{2}\mapsto-\sqrt{2}\);
\(I_{\rm dual,CPV}\approx -3.98800108597455809772\ldots\)
Residue of the DBP-weighted third-kind differential = exactly 4;
one-sided jumps \(\pm 4\pi i\).

Status of dual as physical ambient light: **unsupported** until a cycle is exhibited. — *unsupported until a cycle is exhibited*

Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

### U-0971 · Endpoint values of f_epsilon on the upper path · 🔧 shelf
f_\epsilon(-m_\epsilon,0)=-1, \qquad \lim_{u\to0^-}f_\epsilon(u,y)=1. \tag{6.1}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0991 · Exact anti-invariant rational coefficient · 🔧 shelf
F_\epsilon(u)-F_\epsilon(b/u) = A_\epsilon m_\epsilon n_\epsilon \frac{u-b/u} {(d_\epsilon-n_\epsilon u) (d_\epsilon-n_\epsilon b/u)}. \tag{4.2}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0993 · Exact identities for ell_epsilon and R_epsilon · 🔧 shelf
\ell_\epsilon^2=z_{0,\epsilon}, \qquad R_\epsilon\ell_\epsilon = \frac{t^7A_\epsilon m_\epsilon}{2d_\epsilon} \tag{5.6} are exact.

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0995 · Exact parameter relations · 🔧 shelf
m_++m_-=1, \qquad m_+m_-=\frac18, \qquad n_++n_-=1, \tag{1.3} — *exact*

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
- *special-case*: k_dual^2 = 1 - k^2 (U-1079, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *special-case*: n_dual = 1 - n (U-1118, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *special-case*: lambda*(1-lambda) = 1/8 (U-1088, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *special-case*: lambda_dual = 1 - lambda (U-1090, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *restatement*: Galois conjugation sends lambda to 1-lambda (U-0826, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)

### U-1003 · Explicit d log f_epsilon differential · 🔧 shelf
d\log f_\epsilon = \ell_\epsilon \frac{u^2-b} {y(u-u_{0,\epsilon})(u-u_{1,\epsilon})} \,du. \tag{5.12}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
- *restatement*: Anti differential is exact logarithmic (U-0713, `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`)

### U-1012 · F_epsilon(b/u) under the complementary substitution · 🔧 shelf
Under u=m_\epsilon(r^2-1), F_\epsilon(b/u) = A_\epsilon c_\epsilon \frac{1-r^2}{1-\bar m_\epsilon r^2} -B_\epsilon. \tag{4.7}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1066 · j(E_128) = 128 · 🔧 shelf
j(E_128) = 128

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1067 · j(E_lambda) = 10976 · 🔧 shelf
j(E_lambda) = 10976 — *CERTIFIED*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1069 · j-invariants and modular polynomial vanishing · 🔧 shelf
j(C_\epsilon)=10976, \qquad j(E_{128})=128, \qquad \Phi_2(128,10976)=0. \tag{2.10}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1109 · Map to E_128 coordinates and target curve · 🔧 shelf
X=1+\epsilon sz, \qquad Y=\iota_\epsilon t^3v \tag{2.7} maps the quotient to E_{128}: \qquad Y^2=X^3-X^2+X-1. \tag{2.8}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1111 · Master decomposition of omega_epsilon (0.1) · 🔧 shelf
\omega_\epsilon = \frac12\phi_\epsilon^* \left(\iota_\epsilon^{-1}\Theta\right) + \frac12R_\epsilon\,d\log f_\epsilon. — *corrected result*

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1119 · n_dual > 1
n_dual > 1

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1120 · n_epsilon in terms of m_epsilon and sign statement · 🔧 shelf
n_\epsilon = -\frac{m_\epsilon^2}{1-2m_\epsilon}. \tag{1.4} In particular, n_+<0, \qquad n_->1.

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0460 · One-sided offset from CPV · 🔧 shelf
one-sided offset from CPV =
± i*pi*Res_DBP

one-sided offset from CPV =
± 4*pi*i — *CERTIFIED*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1151 · Parametrization of C_epsilon by r · 🔧 shelf
x=m_\epsilon r^2, \qquad y=m_\epsilon r \sqrt{(1-r^2)(1-m_\epsilon r^2)}, \tag{1.8}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1159 · Phi_2(128, 10976) = 0 · 🔧 shelf
Phi_2(128, 10976) = 0 — *CERTIFIED*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0662 · Trace theorem restated as a path-integral identity · 🔧 shelf
I_\epsilon+I_\epsilon^T = \iota_\epsilon^{-1} \int_{\Gamma_\epsilon}\Theta, \tag{7.2} with CPV in the dual channel.

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1263 · Transformed curve equation for v,z · 🔧 shelf
v^2=z^3+\epsilon s z^2+z. \tag{2.5}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0667 · Two-sided jump · 🔧 shelf
two-sided jump =
2*pi*i*Res_DBP

two-sided jump =
8*pi*i

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`
- *exact-duplicate*: Jump between one-sided continuations (U-1071, `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`)
- *restatement*: Two one-sided logarithmic continuations of the dual anti-period (U-0752, `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`)
- *restatement*: Dual CPV anti-period 0, one-sided ±4πi (U-0725, `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`)

### U-0674 · V.2 The arithmetic landscape as a closed-form function of coupling · 🔧 shelf
The arithmetic landscape is a closed-form function of coupling
```
curvature register:  j(s) = (1728s⁶−1728s⁴+576s²−64)/(s⁶+2s⁴+s²) ,  s = shear
monodromy register:  j(S) = 6912 S³/(4S³+243) ,  S = substrate
both:  Γ(1/3) at one coupling-degeneration limit → non-CM generic → Γ(1/4) at the other
``` — *(registers stated; sub-bullets carry individual tags)*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- *restatement*: j-invariant as a function of coupling shear s (CALC-24 Part A) (U-0351, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *restatement*: V.2 — j(s) monotonicity and CM/non-CM landmarks (U-0676, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *restatement*: Self-glue monodromy cubic j-invariant j(S) (CALC-24 Part C) (U-0853, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *restatement*: Unification: two registers (curvature, monodromy) share one arithmetic skeleton (CALC-24 Part D) (U-0861, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)

### U-1283 · Weierstrass form of C_epsilon · 🔧 shelf
C_\epsilon: \qquad y^2=u^3+a_\epsilon u^2+bu. \tag{2.2}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`


## Constructions

### U-0920 · Complete h=2 CM walls in the operational band (CALC-24 Part E.2) · 🔧 shelf
Complete h=2 band list, nearest-keystone first: d=-32 (s=1.1479222), d=-403 (s=0.8423555), d=-91 (s=1.3228862), d=-15 (s=1.6613241), d=-187 (s=1.9899749), d=-35 (s=2.6311057), d=-99 (s=4.5032540). Count stable across |D|<=2000,4000,8000 => complete. Bracket: d=-403 (s~0.842) < keystone (s=1) < d=-32 (s~1.148): the keystone sits in an open h=2-clean gap. — *proven: rung cubic + monotone uniqueness, H_{-32} exact; computer-verified: kleinj at reduced CM forms to 50-60 digits, completeness scan |D|<=8000*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0185 · Exact CM ladder for class number 1 (CALC-24 Part E) · 🔧 shelf
Each class-number-1 CM j-value J pins a coupling strength via the rung equation (1728-J)u^3 - (1728+2J)u^2 + (576-J)u - 64 = 0 in u=s^2, taking the unique real root in (0,1/3). Full h=1 ladder ordered by increasing s: d=-163 (s~1.56e-8) ... d=-7 (s=1/(3*sqrt7), the only exact closed-form rung, u=1/63) ... d=-3 (s=1/sqrt3, Gamma(1/3) floor, triple contact). The operational band s in (1/sqrt3, infinity) (containing the keystone s=1) has no class-number-1 CM walls. — *proven: rung equation + monotone uniqueness; computer-verified: roots to 50 digits*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: V.2 — CM ladder (class-number-1) and h=2 band walls (U-0675, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)

### U-0818 · Explicit composite degree-two isogeny phi_epsilon · 🔧 shelf
\phi_\epsilon(u,y) = \left( 1+\epsilon s \left(u+a_\epsilon+\frac bu\right), \ \iota_\epsilon t^3y \left(1-\frac b{u^2}\right) \right). \tag{2.9}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1025 · Four simple poles on the curve · 🔧 shelf
Thus there are four simple poles on the curve:

(+x0, +y0)
(+x0, -y0)
(-x0, +y0)
(-x0, -y0)

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0825 · Galois automorphism sqrt(2) -> -sqrt(2) · 🔧 shelf
Apply the Galois automorphism:

sqrt(2) -> -sqrt(2)

This sends:

k^2 -> k_dual^2

n -> n_dual

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0731 · legendre_native.py and E_ATOM_DERIVATION.md · 🔧 shelf
Reusable as a derivation/prototype for the (K,E) connection and bilinear pinning. They are not required by the direct (Θ) execution route and must not be imported by the production evaluator. — *Reusable*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-1145 · Order-two point T_epsilon and translation formula · 🔧 shelf
The point T_\epsilon=(0,0) has order two, and translation by it is T_\epsilon(u,y) = \left( \frac bu, -\frac{b}{u^2}y \right). \tag{2.3}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0735 · periods.py: branch-jump records · 🔧 shelf
branch-jump records — *reusable*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-0736 · periods.py: exact K/Π normal forms · 🔧 shelf
exact (K/Π) normal forms — *reusable*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-0737 · periods.py: exact rational third-kind residue ledgers · 🔧 shelf
exact rational third-kind residue ledgers — *reusable*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-0738 · periods.py: exact route comparison · 🔧 shelf
exact route comparison — *reusable*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-0739 · periods.py: explicit gap reporting · 🔧 shelf
explicit gap reporting — *reusable*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-0740 · periods.py: formal Legendre quartic records · 🔧 shelf
formal Legendre quartic records — *reusable*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-1161 · Pole locations on affine x-line · 🔧 shelf
x = +1/sqrt(n)

x = -1/sqrt(n)

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1541 · Route A (regularized third-kind evaluation) · 🔧 shelf
Route A:
interchange / regularized third-kind form using
Pi(2*sqrt(2) - 2 ; k_dual^2)

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1542 · Route B (contour/indentation evaluation) · 🔧 shelf
Route B:
explicit contour or indentation computation

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-0862 · verify_dbp_landen_trace_theorem.py · 🔧 shelf
Reusable exact field/rational-function kernel and the v1.0 trace/isogeny gates. — *Reusable*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-0753 · verify_dbp_landen_trace_theorem_v1_1.py · 🔧 shelf
Reusable exact anti-channel extension and endpoint normalization gates. — *Reusable*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`


## Worked-Results

### U-0911 · Certified 220-digit CPV pin and origin-PDF error
certified 220-digit CPV pin (two-route to 1e−136; originating PDF's tail wrong from digit 40) — *CLOSED OFF*

Source: `cella:archive/pre-canon/LEADS.md`

### U-1070 · j=128 aliasing triple resolved by branch configuration
j = 128 aliasing triple resolved by branch configuration

Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

### U-1123 · Norm-law / swap-correspondence line
Norm-law / swap-correspondence line | STRUCTURAL, proof target open | Low for the engine; high as arithmetic | Pure-math track — do not let its momentum set engine priorities — *STRUCTURAL, proof target open*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

### U-1189 · Reduction orders of the trace pole and non-torsion argument · 🔧 shelf
Exact good reductions give: \operatorname{ord}_{\mathbb F_{13}}(\bar P)=4, \qquad \operatorname{ord}_{\mathbb F_{29}}(\bar P)=6. If P had finite order N, good reduction would force both N=4\cdot13^a \qquad\text{and}\qquad N=6\cdot29^b, which is impossible. Therefore the pole divisor of \Theta is non-torsion. — *exact*

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
- *restatement*: Pole point is non-torsion (U-0741, `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`)

### U-1227 · Standing numerical pin for I_primary^T
With the standing numerical pin, I_{\rm primary}^T \approx 7.55587991169875418480055237259123388873168274077882. \tag{6.4}

Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-0750 · Transcendence landscape (period integrals, CM ladder, aliasing triple)
Transcendence landscape (period integrals, CM ladder, aliasing triple) | PROVEN / computer-verified | Near zero | Paper track; credibility by publication, not by product — *PROVEN / computer-verified*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`


## Predictions

### U-0885 · Arbitrary rational differential reduction (open front)
Arbitrary rational differential reduction | v1 differential is fixed and already reduced — *open, v1 differential is fixed and already reduced*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-1035 · General algebraic number fields (open front)
General algebraic number fields | v1 needs only (\mathbb Q(\sqrt2)) plus (i) in source records — *open, v1 needs only Q(sqrt2) plus i in source records*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-0274 · General Arb successor claim (open front)
General Arb successor claim | requires breadth, not just the two DBP targets — *open, requires breadth, not just the two DBP targets*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-0733 · No low-height PSLQ relation among period controls
[SUPPORTED / NOT PROVEN BY PSLQ]
No low-height PSLQ relation places the primary or dual constants in the
span of the first-kind / second-kind period controls.

A negative PSLQ result is evidence, not proof. — *SUPPORTED / NOT PROVEN BY PSLQ*

Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

### U-1869 · Numerical regression pins for I_primary, I_dual,CPV, J_+, H_- (§5) · 🔧 shelf
Using the standing independent values from the corrected DBP corpus, I_{\rm primary} \approx -5.01049070266041876905002116052677764805699485672160, I_{\rm dual,CPV} \approx -3.988001085974558097719762257539087379694121855552360291. Therefore the transformed targets have the regression prefixes J_+ \approx 2.54538920903833541575053121206445624067468788405722, H_- \approx -7.976002171949116195439524515078174759388243711104720582. These decimals are not part of the proof. A successful native run must emit a dyadic bracket that contains the target and independently rounds to these prefixes. — *regression pins / not part of the proof*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`

### U-0500 · Part VI — p=2 reduction↔representation bridge
keystone period curve has bad reduction only at 2; the invariant theory walls (V₄ collision, ℤ/2 phantom, Campaign-H char≠2) also live at 2. Non-numerological version: does bad-reduction support of the s-family period curves stay inside the characteristic walls for ALL s (CALC-24 landscape, j(s) exact)? **Kill:** support scatters with the primes of j(s) — the prior. **Survive:** first sighting of a reduction-type ↔ representation-collision correspondence. Test = s-family minimal-discriminant sweep; parked (transcendence arm; flip_cartography holds priority). — *[OBSERVED — one data point, PROPOSED frontier]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

### U-1155 · Pathfinder integration (open front)
Pathfinder integration | planning can consume this evaluator later — *open, planning can consume this evaluator later*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

### U-1211 · Scalar primary--dual relation (open front)
Scalar primary--dual relation | not implied by the trace theorem — *open, not implied by the trace theorem*

Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`


## Obstructions

### U-1889 · Boundary obstruction to an integral replacement for Gaussian phase · 🔧 shelf
For a relative class with primitive boundary beta, partial(i delta)=i beta lies outside Z beta, and adding closed cycles changes the boundary by zero. Hence multiplication by i cannot be replaced by an integral relative class operation. — *proves impossibility*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/04_cce3_relative_classes/CCE_3_STAGE_REPORT_v1.0.md`


## Named-Constructions

### U-1871 · Correction record / certification case law · 🔧 shelf
"the originating PDF's printed value is wrong from digit 40 (`…9694131413…` → certified `…9694121855…`). Root cause: mpmath's singular-path `ellippi(n>1, m)` loses ~25 internal digits. A session error of ours is owned in the same breath: an initial \"reproduces\" check compared two runs of the same singular path and missed that they disagreed at digit 40 — reproduction of an artifact is not certification of a value. Case law: **never certify from a singular-path special-function evaluation; always two independent routes.**" — *Case law*

> ⬆ supersedes U-0949

Source: `cella:research/derivations/DUAL_CONSTANT_CLOSEOFF.md`


## Identitys

### U-1895 · DBP absolute relative transport matrices and CPV cancellation · 🔧 shelf
In route-specific bases (A_-,B_-,mu_-,delta_-^up/down), the column matrices are M_up=[[1,0,0,0],[2,1,0,1],[0,0,1,0],[0,0,0,1]] and M_down=[[1,0,0,0],[-2,1,0,-1],[0,0,1,0],[0,0,0,1]]. They give G_up(delta_+)-G_down(delta_+)=2B_--mu_- and (G_up(delta_+)+G_down(delta_+))/2=delta_-^CPV. — *boxed*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/DBP_CCE5_ABSOLUTE_CALIBRATION_THEOREM_v1.0.md`

### U-1883 · DBP corridor divisor reduction in Q(rho) · 🔧 shelf
With rho^2=1+sigma^2: (rho-1)(rho+1)=sigma^2, m=(rho-1)/(2rho), 1-m=(rho+1)/(2rho), 1-2m=1/rho, n=-(rho-1)^2/(4rho), 1-n=(rho+1)^2/(4rho), c=(rho-1)/(rho+1), x_p=-2/(rho-1), x_p-1=-(rho+1)/(rho-1), x_p-m=-(rho+1)^2/(2rho(rho-1)), and y_p^2=-(rho+1)^3/(rho(rho-1)^3). — *exact reductions*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/03_cce2_corridors/DBP_EXACT_CORRIDOR_DIVISOR_REDUCTION_v1.0.md`

### U-1887 · DBP lateral and CPV class coordinates · 🔧 shelf
In the basis (A_-,B_-,mu_-,delta_-^up), delta_up=(0,0,0,1), delta_down=(0,0,1,1), delta_up-delta_down=-mu, and delta_CPV=(delta_up+delta_down)/2=(0,0,1/2,1). In the compact quotient their coordinates are (0,1), (1,1), and (1/2,1). — *Result*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/04_cce3_relative_classes/CCE_3_STAGE_REPORT_v1.0.md`


## Worked-Examples

### U-1860 · Dual path setup: physical sheet and X=1-z^2 substitution (§2) · 🔧 shelf
The dual trace path is \Gamma_-: X=1\longrightarrow-\infty, with the physical sheet Y=+i\sqrt{-(X-1)(X^2+1)} \qquad (X<1). Set X=1-z^2,\qquad z\in[0,\infty). For the real differential (\beta=-i\Theta), H_- = \operatorname{CPV}\int_0^\infty h_-(z)\,dz, h_-(z)= 16\frac{z^2+2}{z^2-8} \frac1{\sqrt{z^4-2z^2+2}}. \tag{2.1} — *Result*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`


## Non-Results

### U-1868 · Evaluator consequences list (§4, items 1-7) · 🔧 shelf
For these two DBP claims, the native evaluator may compile directly to the two fixed algebraic kernels (0.3) and (0.4). In particular: 1. the primary route needs one ordinary integral plus a certified value of (\pi); 2. the dual route needs one ordinary integral and no runtime CPV operation; 3. the dual pole and its residue remain in the certificate ledger even though they disappear from the execution kernel; 4. complete (K), (E), and (\Pi) atoms are not execution dependencies; 5. AGM, Carlson forms, Arb, mpmath, SymPy, and generic elliptic libraries are not production dependencies; 6. decimal pins are regression oracles only and must never be used to form a certificate; 7. the primary output is now certified as the scalar curvature integral \(\int_{S_1}K_GdA\), while the dual output retains only its relative-period interpretation. This route retires generic elliptic evaluation only for the two stated DBP path claims. It does not retire general period normal forms or general elliptic evaluation methods. — *retires generic elliptic evaluation only for the two stated DBP path claims*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`


## Identitys

### U-1896 · Exact DBP rank-three K/E/Pi connection · 🔧 shelf
For Y=(K(m),E(m),Pi(m^2/(2m-1);m))^T, Y'=M(m)Y with rows (-1/(2m),-1/(2m(m-1)),0), (-1/(2m),1/(2m),0), and (1/(m(m-1)),(4m-1)/(2m(m-1)^2),-(2m^2+2m-1)/(2m(m-1)(2m-1))). Its singular locus is m=0,1/2,1,infinity. — *exact rational connection*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/verify_cce5_full_puncture_germs.py`

### U-1897 · Holomorphic period continuation under the calibrated DBP braid · 🔧 shelf
Under the chosen orientation, K(m_+) continues to K(m_-) +/- 2iK(1-m_-), the period realization of A -> A +/- 2B. — *scalar check*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/DBP_CCE5_ABSOLUTE_CALIBRATION_THEOREM_v1.0.md`


## Worked-Examples

### U-1870 · I_dual_CPV 220-digit certified value · 🔧 shelf
"I_dual_CPV = -3.98800108597455809771976225753908737969412185555236029134797282037438\n2044301620084374998184536780571825905599613640469999524934769838194516\n297015969913667980232572633733216813738631005097537291913139724257892149600355947" — *the certified Cauchy-principal-value*

> ⬆ supersedes U-0912

Source: `cella:research/derivations/DUAL_CONSTANT_CLOSEOFF.md`


## Identitys

### U-1899 · Local residues of the DBP K/E/Pi connection · 🔧 shelf
The finite logarithmic residues are R_0=[[-1/2,1/2,0],[-1/2,1/2,0],[-1,-1/2,1/2]] and R_{1/2}=[[0,0,0],[0,0,0],[0,0,1/2]]. In z=1/m, R_infinity=[[1/2,0,0],[1/2,-1/2,0],[0,0,1/2]]. — *PROMOTED*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/CCE_5_FULL_PUNCTURE_LOCAL_GERM_AUDIT_v1.0.md`


## Obstructions

### U-1900 · Non-logarithmic m=1 germ of the DBP connection · 🔧 shelf
At m=1+x, M(1+x)=N_{-2}/x^2+N_{-1}/x+O(1), with N_{-2} having sole nonzero entry (3,2)=3/2 and N_{-1}=[[0,-1/2,0],[0,0,0],[1,1/2,-3/2]]. Therefore naive exponentiation of a residue at m=1 is invalid in the current basis. — *explicitly confirms*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/CCE_5_FULL_PUNCTURE_LOCAL_GERM_AUDIT_v1.0.md`


## Non-Results

### U-1831 · Not claimed — scope exclusion on I_primary vs I_dual,CPV algebraic relation
### Not claimed
The theorem does not claim
\[
I_{\rm primary}
=
\alpha(\sqrt2)I_{\rm dual,CPV}
+\text{elementary correction}.
\]
Equations (7.4) and (7.6) involve different relative paths of the non-torsion differential \(\Theta\). Comparing those paths is a separate relative-homology problem. Non-torsion alone neither proves nor disproves every possible scalar relation between their special values.
The primary scalar identity
\(\int_{S_1}K_GdA=I_{\rm primary}\) is now proved by the surface-to-link
close-off and the exact link-to-Legendre reduction. What remains separate is a
chain-level pushforward of the original curvature two-form to
\(\omega_+\), the interface with the local curvature valuation calculus, and
any surface-cycle interpretation of \(I_{\rm dual,CPV}\). — *Not claimed*

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`


## Boxed-Formulas

### U-1875 · Paper-ready regular closed form for I_dual · 🔧 shelf
"I_dual = -2^(7/4) [ K(k′²) − (3−2√2)·Π(2√2−2; k′²) ]" — *CERTIFIED (numerics, with scope) — the paper-ready regular closed form (no CPV, every parameter in (0,1))*

> ⬆ supersedes U-0726

Source: `cella:research/derivations/DUAL_CONSTANT_CLOSEOFF.md`


## Worked-Examples

### U-1858 · Primary path derivation: substitution X=1+z^2 and J_+ integral (§1, eq 1.1) · 🔧 shelf
The primary trace path is \Gamma_+: X=1\longrightarrow+\infty, \qquad Y>0. Set X=1+z^2,\qquad z\in[0,\infty). Then Y=z\sqrt{z^4+2z^2+2} and therefore J_+ = \int_0^\infty 16\frac{z^2-2}{z^2+8} \frac{dz}{\sqrt{z^4+2z^2+2}}. \tag{1.1} Now set z=\frac{t}{1-t}=\frac{t}{w}. After clearing the common power (w^{-4}) under the square root, (1.1) becomes (0.1)--(0.3). — *Result*

Source: `cella:research/derivations/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`


## Non-Results

### U-1880 · Safer theorem statement summary table · 🔧 shelf
"PROVEN:   I_primary is the original DBP total-curvature integral; the branch structure of I_dual — residue 4, offsets ±4πi / 8πi.\nCERTIFIED: I_primary period evaluation, I_dual_CPV (two-route), the regular form, the period identities, j/isogeny structure.\nCANDIDATE: I_dual as a principal-value third-kind companion on the conjugate reduction (Stage 2 to make precise).\nNOT CLAIMED: lattice completion." — *Safer theorem statement (agreed frame)*

Source: `cella:research/derivations/DUAL_CONSTANT_CLOSEOFF.md`

### U-1817 · Scope disclaimer on I_primary vs I_dual,CPV relation
This theorem does **not** assert a scalar algebraic relation directly between the two different path values \(I_{\rm primary}\) and \(I_{\rm dual,CPV}\). Such a relation would additionally require a theorem comparing the two relative trace paths \(\Gamma_+\) and \(\Gamma_-\). — *does not assert*

Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### U-1879 · Stage 2 open proof plan
"Stage 2 of the proof plan: normalize ω as a third-kind differential on the λ-curve, Riemann bilinear relations with the Abel–Jacobi position of the pole divisor, transfer through the 2-isogeny to the j = 128 model. Only a module-level \"companion\" statement (third-kind periods + quasi-periods + residues) can survive §5's refutation." — *OPEN (if the paper wants more)*

Source: `cella:research/derivations/DUAL_CONSTANT_CLOSEOFF.md`
