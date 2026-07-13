# Total-curvature integrals of quadric families

**Teaching overview**

The classical Cohn-Vossen theorem relates the total Gauss curvature of a
complete, noncompact surface to its Euler characteristic and the geometry of
its ends. This body of work carries out that reduction explicitly for a
one-parameter family of quadric surfaces in $\mathbb R^3$ (a "shear family"
$F_s=D^2+sDS+P^2-3$, internally the family-tier closed form), pushing the
total-curvature integral all the way down to a closed form in complete
elliptic integrals of the first and third kind, $K$ and $\Pi$, via an
explicit Möbius substitution. At the family's distinguished ("keystone")
parameter value the reduction reproduces a set of classically-known
constants — the Booth lemniscate weights — as *outputs* of the general
family formula rather than as separately-verified special cases.

A second, geometrically distinct thread asks what happens to total curvature
when it is refined from the ordinary Gauss curvature $K_G$ into a family of
finer "pure-coupling channel" densities built from the off-diagonal block of
a bordered Hessian (source material's channel densities $\kappa_{r;p,q}$).
The order-2 channel on the noncompact keystone quadric turns out to be an
exact multiple of $K_G$ itself, and its Gauss-Bonnet primitive is exhibited
explicitly as a Gauss-map pullback of the sphere's area form. The order-3
channel, by contrast, is shown to vanish identically at ambient dimension
$n=3$ by a rank bound on the projected Hessian — so the natural home for the
order-3 question is a compact ellipsoid in $n=4$, where the channel is
proved (via a compression-determinant/adjugate identity and the Gauss map
realized as a degree-1 diffeomorphism to $S^3$) to integrate to the exact,
nonzero constant $-2\pi^2/\sqrt5$.

That $n=4$ result forces a reassessment of what "total curvature" even means
once the ambient dimension rises: for $n\ge4$ the constraint surface is an
$(n-1)$-manifold, and the natural total-curvature invariant is no longer a
Riemann-surface period but a Gauss-Kronecker/Chern-Gauss-Bonnet-type volume
integral — which, on the canonical $n=4$ ellipsoid, evaluates to
$2\pi^2=\mathrm{vol}(S^3)$, matching the degree-1 Gauss map exactly. The
order-3 channel constant, unlike the elliptic-period constants of the
noncompact family, is an algebraic-irrational multiple of $\pi^2$ carrying an
odd-parity factor $\sqrt{n+1}$ rather than an elliptic period — so the
higher-dimensional exactness question is resolved in the negative for the
standard normalization, and neither branch of the original dichotomy (is it
an elliptic period, or does it vanish) survives compactness once $n\ge4$ is
recognized.

Alongside the closed-form and exactness results, a companion asymptotic
account handles a distinct end-behavior: on a complete, genus-zero,
two-cone-ended quadric with Euler characteristic zero, total Gauss curvature
equals $-2$ times the arc length of the spherical link of the asymptotic
cone — a Cohn-Vossen-type end reduction verified computationally to 16-19
significant digits before its closed-form derivation, with an exact modulus
identity linking the link's extremal squared eigen-coordinate to the
relevant elliptic modulus. A polar-dual candidate mechanism for a related
Galois-conjugate constant was tested and refuted; the geometric meaning of
that dual constant, if any, remains an open branch.

## Entries

### E-0023 · Bordered-Hessian determinant identity and the keystone Gauss curvature value
**Corpus alias.** called the "bordered Hessian" and "keystone" in source material
**In plain terms.** A determinant built from the constraint's bordered Hessian collapses to a simple multiple of the defining quadratic itself, which hands over the Gauss curvature of the keystone surface as an explicit rational function of position — and the resulting total-curvature constant at the keystone parameter matches an independent, brute-force arc-length computation to well over thirty digits.
**Precise statement.** For the quadric family $F_s$, the bordered-Hessian determinant satisfies $\det B = 4s^2(D^2+sDS+P^2)$, hence is identically $12s^2$ on the surface, giving Gauss curvature $K_G=-12s^2/q^2$ (keystone value $K_G=-3/49$ of the constraint-jet form at $(1,1,1)$); the keystone total-curvature constant matches a direct high-precision arc-length computation to 38+ digits.
**Status.** machine-verified
**Evidence.** `cella:research/verification/arith_i_open_pins.py` · `cella:research/reports/arithmetic_track/ADDENDUM_2026-07-06_reduction.md` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/PREREG.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0028 · Bordered-minor identity fixing the standard channel-density normalization
**Corpus alias.** called the "bordered-minor identity" in source material
**In plain terms.** There are two plausible ways to scale the pure-coupling channel densities so their surface integrals converge; a determinant identity singles out one of them as the natural ("standard") choice and shows the other differs from it by an exact, explicit factor.
**Precise statement.** The bordered-minor identity $\det\!\big([[H_c,g],[g^T,0]]\big)=-q\cdot e_3(PH_cP)$ fixes the standard normalization of the order-$r$ channel density as $q^{r/2}$ (the grid-normalized bordered density equals $e_3(PH_cP)/q^{3/2}$), and the auxiliary $q^{(r+2)/2}$-normalized compression density differs from it by exactly a factor $1/q$.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/arith_i_stageB_proof.py` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CORRECTION_2026-07-06_channel_normalization.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0025 · Cohn-Vossen-type total-curvature reduction to the asymptotic-cone link arc length
**Corpus alias.** called the "asymptotic-cone link" and "speed² collapse" in source material
**In plain terms.** For a complete quadric surface with two cone-shaped ends and zero Euler characteristic, the surface's total Gauss curvature is exactly $-2$ times the length of the curve you get by taking the spherical link at infinity of the asymptotic cone — a concrete instance of the classical Cohn-Vossen relation between total curvature and end geometry.
**Precise statement.** On the complete, genus-zero, two-cone-ended quadric surface with Euler characteristic zero, the total Gaussian curvature equals $-2$ times the arc length of the spherical link of the asymptotic cone, corroborated by two independent computational routes agreeing to 16-17 significant digits across shear values, with the link speed-squared collapsing exactly to the rational form $(C+\nu\sin^2t)/(1+\nu\sin^2t)$.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/arith_i_stageA.py` · `cella:research/reports/arithmetic_track/ADDENDUM_2026-07-06_reduction.md` · `cella:research/reports/arithmetic_track/ARITH_I_STAGE_A_SESSION1.md` · `cella:archive/pre-canon/LEADS.md`
**Relationship to classical.** special-case-of the classical Cohn-Vossen total-curvature computation for a complete surface with conical ends; confidence high. See NOMENCLATURE row N-113.
**Connections.** (none recorded)

### E-0024 · Exact order-3 pure-coupling channel constant on the canonical n=4 ellipsoid
**Corpus alias.** called the "standard channel constant" and "compression-determinant lemma" in source material
**In plain terms.** On a specific compact 4-dimensional ellipsoid, the surface integral of the refined "order-3" curvature density is not merely finite but equals an exact closed form, $-2\pi^2/\sqrt5$, for every value of the ellipsoid's scale — proved by an adjugate-determinant identity together with the fact that the Gauss map is a degree-1 map onto the 3-sphere.
**Precise statement.** On the canonical $n=4$ compact ellipsoid $F=\sum y_i^2+\sum_{i<j}y_iy_j-c$, the standard order-3 pure-coupling channel constant is $\int_S\kappa_{3;3,0}\,dA=-2\pi^2/\sqrt5$ exactly, for all $c$, proved via the compression lemma $e_3(PAP)=\nu^T\mathrm{adj}(A)\nu$, the Gauss map as a degree-1 diffeomorphism to $S^3$, the adjugate identities $\mathrm{adj}(H)=5I-J$ and $\mathrm{adj}(H_c)=3I-J$, and the spherical integral $\int d\theta/(1+4\cos^2\theta)=\pi/\sqrt5$; this supersedes the auxiliary-normalized value $-2\pi^2/5$.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/arith_i_stageB_proof.py` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/SYMBOLIC_PROOF_HANDOFF.md` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE.md` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CORRECTION_2026-07-06_channel_normalization.md` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_B_VERDICT.md` · `cella:research/reports/arithmetic_track/arith_i_stageB_verdict.py` · `cella:archive/pre-canon/LEADS.md`
**Relationship to classical.** identical-to the adjugate identity $e_{n-1}(PAP)=\nu^T\mathrm{adj}(A)\nu$ for a rank-one-complement projector; confidence high. See NOMENCLATURE row N-018.
**Connections.** (none recorded)

### E-0022 · Family-wide closed form for the total Gauss curvature of the shear family F_s
**Corpus alias.** called the "family-tier closed form L(s)" and "shear family $F_s$" in source material
**In plain terms.** Across an entire one-parameter family of quadric surfaces, not just at one special value, the total Gauss curvature integral reduces to an explicit formula in complete elliptic integrals of the first and third kind, with every constant appearing as a computed output of the shear parameter $s$ rather than an input; at the distinguished parameter value the formula reproduces classically-known Booth-curve constants.
**Precise statement.** For the quadric family $F_s=D^2+sDS+P^2-3$, the total Gauss curvature integral equals $-2L(s)$ where $L(s)=2g(s)[\Pi(n(s);k^2(s))-(1-C(s))K(k^2(s))]$, with $k^2(s)=A(s)=\tfrac12-\tfrac1{2\sqrt{1+s^2}}$, $n(s)=(A-C)/(1-C)$, $C(s)=(\sqrt{1+s^2}-1)/(\sqrt{1+s^2}+1)$ and $g(s)=2\sqrt{(1-A)/(C(1-C))}$, derived by an explicit Möbius/Legendre reduction; the keystone $s=1$ reproduces $n=(4-3\sqrt2)/8$ and the Booth weights $(3+2\sqrt2)$, $(2+2\sqrt2)$ as outputs.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/arith_i_stageA_family.py` · `cella:research/reports/arithmetic_track/arith_i_stageA.py` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_A_COMPLETE.md` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE.md` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE_STAGE_A.md` · `cella:research/reports/arithmetic_track/ARITH_I_STAGE_A_SESSION1.md` · `cella:research/verification/arith_i_open_pins.py` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/BRIEF.md` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/PREREG.md`
**Relationship to classical.** identical-to a Byrd-Friedman-type reduction of an elliptic arc-length family to the complete integrals $K$ and $\Pi(n;k)$ via a Möbius substitution; confidence high. See NOMENCLATURE row N-046.
**Connections.** B-008

### E-0026 · Gauss-Bonnet primitive (exact 1-form) for the keystone quadric's curvature
**Corpus alias.** called the "Gauss-Bonnet 1-form" and "grid channel primitive $\eta_c$" in source material
**In plain terms.** The classical fact that Gauss curvature is (away from isolated points) an exact derivative of a 1-form is exhibited concretely for the keystone quadric, as the pullback under the Gauss map of the round sphere's own area-form primitive; the analogous primitive for one of the refined channel densities is also constructed explicitly, but a matching primitive could not be found for a different normalization of that same channel within the ansatz class tried.
**Precise statement.** On the $n=3$ keystone quadric the Gauss-Bonnet primitive of the Gaussian curvature is exhibited explicitly as the Gauss-map pullback of the sphere's area-form primitive, with $d\eta=K_G\,dA$ exact away from the poles; and the grid-normalized order-2 channel density admits an explicit exact algebraic primitive $\eta_c$, while no low-degree primitive exists for the sigma-normalization within the tested ansatz class.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/arith_i_stageB_s1.py` · `cella:research/reports/arithmetic_track/arith_i_stageB_s2.py` · `cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION1.md` · `cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION2.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** B-011

### E-0029 · Non-exactness of the order-3 pure-coupling channel density on the compact ellipsoid
**Corpus alias.** called the "higher Cohn-Vossen question" and "channel density exactness" in source material
**In plain terms.** The refined order-3 curvature density does not integrate to zero on the compact 4-dimensional ellipsoid, and its nonzero value is not the kind of number (an elliptic period) that shows up in the noncompact-family story — it carries a different arithmetic signature (an odd-parity square root), which settles the higher-dimensional version of the exactness question in the negative once compactness is taken into account.
**Precise statement.** The order-3 pure-coupling channel density is not exact on the compact $n=4$ ellipsoid (its integral $-2\pi^2/\sqrt5$ is nonzero), and its value is an algebraic-irrational multiple of $\pi^2$ carrying the odd-parity factor $\sqrt{n+1}$ rather than an elliptic period, resolving the higher-exactness question in the negative for the standard normalization; neither branch of the original exactness dichotomy survives once $n\ge4$ compactness is recognized.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/arith_i_stageB_proof.py` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE.md` · `cella:research/reports/arithmetic_track/ADDENDUM_2026-07-06_reduction.md` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/OPEN_B1_RESOLVED.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** B-009

### E-0027 · Order-2 pure-coupling channel density in terms of Gauss curvature
**Corpus alias.** called the "channel density $k_c$" in source material
**In plain terms.** The refined order-2 curvature density on the keystone quadric turns out to be nothing more than the ordinary Gauss curvature multiplied by a squared coordinate — so, unlike the harder order-3 question, its exactness is not automatically inherited from the classical exactness of the Gauss-Bonnet integrand and has to be checked in its own right.
**Precise statement.** On the $n=3$ keystone quadric the order-2 pure-coupling channel density equals the Gaussian curvature weighted by a squared coordinate, $k_c=e_2(PH_cP)/q=-4P^2/q^2=(P^2/3)K_G$, so its exactness is not inherited automatically from Gauss-Bonnet exactness of $K_G$.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/arith_i_stageB_s2.py` · `cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION2.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0021 · Rank obstruction for the order-3 pure-coupling channel density
**Corpus alias.** called the "rank obstruction" in source material
**In plain terms.** A simple linear-algebra rank bound forces the refined order-3 curvature density to be identically zero for any ordinary (3-dimensional) quadric surface, so the interesting question about that density only becomes nontrivial one dimension up, at $n=4$, where a sample computation shows the density genuinely varies with position.
**Precise statement.** For the order-$r$ pure-coupling channel density built from the projected off-diagonal Hessian, the rank bound $\mathrm{rank}(PH_cP)\le n-1$ forces $e_3(PH_cP)$ to vanish identically on any $n=3$ quadric, so the $r=3$ exactness question is vacuous below ambient dimension 4; on a sample $n=4$ quadric the density is a nonzero rational function of position.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/arith_i_stageB_s1.py` · `cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION1.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0030 · Species change from Riemann-surface periods to Gauss-Kronecker volume integrals for n≥4
**Corpus alias.** called the "species change" and "Gauss-Kronecker control" in source material
**In plain terms.** The elliptic-period phenomenon found on ordinary quadric surfaces is tied specifically to the two-dimensional-surface picture; once the ambient dimension rises to 4 or more, the natural constraint surface is itself higher-dimensional, and the analogous total-curvature invariant is no longer a Riemann-surface period but a Gauss-Kronecker-type volume integral — which, on the canonical $n=4$ ellipsoid, works out to exactly the volume of the 3-sphere.
**Precise statement.** The total-curvature elliptic-period phenomenon is bonded to the three-role two-surface geometry: for $n\ge4$ roles the analogous constraint surface is an $(n-1)$-manifold and the relevant total-curvature invariant changes species to a Gauss-Kronecker/Chern-Gauss-Bonnet-type volume integral rather than a Riemann-surface period; the Gauss-Kronecker control integral on the canonical $n=4$ ellipsoid equals $2\pi^2=\mathrm{vol}(S^3)$, matching the degree-1 Gauss map.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/arith_i_stageB_verdict.py` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/OPEN_B1_RESOLVED.md` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_B_VERDICT.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

## Further established results

- A staked numeric conjecture: $\int\kappa_{r;r,0}\,dA\big/\int K_{GK}\,dA=-1/(n+1)$ for general $n$ (matches $-1/5$ at $n=4$ to 7 digits), together with the staked general-$n$ formula $\int\kappa\,dA=-\int_{S^{n-1}}\big((n-1)-\sigma^2\big)/\big((n+1)-\sigma^2\big)\,d\Omega$ carrying a $\sqrt{n+1}$ odd-parity factor; $n=5$ unconfirmed. Status: conjectured. Evidence: `cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_B_VERDICT.md` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/SYMBOLIC_PROOF_HANDOFF.md`
- An auxiliary $1/q$-weighted density integrates to $-2\pi^2/5$ at $c=1$ (scaling as $1/c$), a rational multiple of $\mathrm{vol}(S^3)$; it is a nonstandard object distinct from the standard channel density, though the qualitative non-exactness verdict holds for both. Status: machine-verified. Evidence: `cella:research/reports/arithmetic_track/arith_i_stageB_verdict.py`
- Exact-rational point sampling of the channel density (instant pointwise evaluation despite symbolic blow-up) supports a linear-algebra strategy for testing exactness of the associated top form. Status: demonstrated. Evidence: `cella:research/campaigns/ARITH_I_higher_cohn_vossen/OPEN_B1_RESOLVED.md`
- For the asymptotic-link period family, total curvature equals $-2$ times the asymptotic-link arc length as an empirical 19-digit identity prior to its closed-form proof, with the modulus identity $a_{\max}^2=k^2$ exact. Status: demonstrated. Evidence: `cella:archive/pre-canon/LEADS.md`
- The Hessian block entering the pure-coupling channel densities is specifically the off-diagonal block, so the channel exactness question is distinct from the automatically-topological Gauss-Kronecker question. Status: demonstrated. Evidence: `cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION2.md`
- The extremal squared eigen-coordinate of the asymptotic-cone link equals the Legendre modulus squared exactly: $a_{\max}^2=(2-\sqrt2)/4=k^2$. Status: proved. Evidence: `cella:research/reports/arithmetic_track/ADDENDUM_2026-07-06_reduction.md`
- The polar-dual conic of the asymptotic-cone link does not reproduce the total-curvature reduction (its arc-length constant disagrees numerically with the certified dual constant and no branch shift reconciles them), ruling out polar duality as the geometric mechanism of the Galois conjugation. Status: refuted. Evidence: `cella:research/reports/arithmetic_track/ADDENDUM_2026-07-06_reduction.md`
- Two naive family-wide generalizations of the keystone Booth closed form are refuted by direct computation: substituting $r=\sqrt{1+s^2}$ into the keystone weights fails off $s=1$ (becomes non-real), and a low-degree polynomial-weighted $K/E$ ansatz fails on a held-out shear value. Status: refuted. Evidence: `cella:research/reports/arithmetic_track/arith_i_stageA_s2.py` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE_STAGE_A.md`
- Under the auxiliary grid normalization $q^{(r+2)/2}$, the surface integral of every order-$r$ channel density converges for all bidegrees and all $r\ge1$ on the noncompact quadric. Status: demonstrated. Evidence: `cella:research/reports/arithmetic_track/ADDENDUM_2026-07-06_reduction.md`

## Newly catalogued results

### Theorems, propositions, corollaries, lemmas, consequences

**U-0918 · Compact-ellipsoid criterion for the canonical n=4 surface** — the canonical $n=4$ surface $F=\sum y_i^2+\sum y_iy_j-c$ is a compact ellipsoid ($M=(I+J)/2$ positive definite), so exactness of the channel form is equivalent to the integral vanishing.
Tag: "STAGE B CLOSED, 6/6 ×2"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1467 · Empirical arc-length identity for total curvature** — total curvature equals $-2\times$ asymptotic-link arc length, an empirical identity confirmed to 19 digits, with the modulus identity $a_{\max}^2=k^2$ exact.
Tag: "EMPIRICAL, 19 digits"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1046 · Grid normalization convergence result** — the grid normalization makes $\iint\kappa_{r;p,q}\,dA$ converge for every slot on the quadric (the global grid constants exist).
Tag: "stated result"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1075 · K-2 closed family-wide (Φ₂ identity)** — the curve modulus is proven $k^2=A(s)$, so K-2 is closed family-wide: $\Phi_2(j_{\mathrm{reg}}(s),j_\lambda(s))\equiv0$.
Tag: "K-2 CLOSED"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1084 · Keystone reproduced symbolically** — the keystone is reproduced symbolically ($n(1)=(4-3\sqrt2)/8$, weights $2^{7/4}(3+2\sqrt2)$, $(2+2\sqrt2)$ — the certified Booth values, derived).
Tag: "DERIVED"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1121 · Naive n=(4−3r)/8 refutation stands** — the earlier naive $n=(4-3r)/8$ refutation stands (the true $n$ merely coincides with it at $s=1$).
Tag: "Kills K-1/K-4 clean"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1160 · Polar-dual candidate refuted** — the polar-dual candidate is refuted by a discriminating test.
Tag: "REFUTED"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1184 · r=3 requires n≥4 (rank obstruction at n=3)** — proven that $r=3$ needs $n\ge4$ ($e_3(PH_cP)\equiv0$ at $n=3$ by rank); the $r=3$ density is confirmed a real (nonvanishing) object at $n=4$.
Tag: "PROVEN"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0618 · Stage A closed-form family for higher Cohn-Vossen** — $\iint_SK_G\,dA=-2L(s)$, $L=2g[\Pi(n;A)-(1-C)K(A)]$, $k^2=A(s)=\tfrac12-1/(2\sqrt{1+s^2})$, $n(s)=(A-C)/(1-C)$, $g=2\sqrt{(1-A)/(C(1-C))}$, Booth weights $W_\Pi=4g$, $W_K=4g(1-C)$.
Tag: "Stage A delivered — family-tier closed form, every constant an OUTPUT of s"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0751 · Transcendence-type characterization of the r=3 constant** — the value is $\pi^2\cdot(1/\sqrt5)$, an algebraic-irrational (odd-$r$ parity $\sqrt5=\sqrt{n+1}$), not an elliptic period.
Tag: "stated result"
Source: `cella:archive/pre-canon/LEADS.md`

### Definitions and notation

(none catalogued for this subject)

### Formulas, constructions, examples, worked results

**U-1034 · Gauss-map proof formulas for the r=3 verdict** — proof via the Gauss map: $\int\kappa=\int_{S^3}\varphi$, $\varphi=-(3-\sigma^2)/(5-\sigma^2)$ (no cancellation), $\int_{S^3}d\Omega/(5-\sigma^2)=\pi^2(1-1/\sqrt5)$.
Tag: "Proof"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1038 · General-n (r=n−1) prediction √(n+1)** — general-$n$ ($r=n-1$) redo predicted (the auxiliary-normalized formulas are void; $\sqrt{n+1}$ is expected); $r=3$ at fixed $n>4$ and a prior-art sweep are noted as follow-ups.
Tag: "Open follow-ups (paper-track)"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0354 · K_G = −12/q² derived formula** — $K_G=-12/q^2$ derived in-session.
Tag: "derived in-session"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0849 · r=2 channel exactness resolved (Stage B session 2)** — the $r=2$ channel exactness question is resolved: $k_c=(P^2/3)K_G=-4P^2/q^2$; the machinery is validated (the $K_G$ control primitive is recovered); normalization is load-bearing — the $\sigma$-channel is not exact, the grid channel is exact with an explicit primitive (reproducing the "$r=2$ = end data" premise); $H^\circ=H_c$ off-diagonal is confirmed ($r=3$ is the genuine channel question).
Tag: "RESOLVED, 4/4 ×2"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0548 · r=2 explicit primitive η (Stage B session 1)** — an explicit $r=2$ primitive is exhibited and verified exact ($\eta=-N_3(N_1dN_2-N_2dN_1)/(N_1^2+N_2^2)$, a Gauss-map pullback, $d\eta=K_G\,dA$; the owed Gauss-Bonnet 1-form plus the $r=3$ ansatz template).
Tag: "5/5 ×2"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0748 · Total DBP curvature non-CM elliptic period value** — $\iint K_G\,dA=-5.010490702660418\ldots$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

## The shelf — reusable formulas, definitions & notation

**U-0918 · Compact-ellipsoid criterion for the canonical n=4 surface** (lemma) — On the canonical surface $F=\sum_iy_i^2+\sum_{i<j}y_iy_j-c$ the associated quadratic form is $M=(I+J)/2$, which is positive definite, so $F=0$ is a compact ellipsoid for every $c>0$; consequently, for this surface, exactness of a channel density is equivalent to its surface integral vanishing.
Source: `cella:archive/pre-canon/LEADS.md`

**U-1034 · Gauss-map proof formulas for the r=3 verdict** (formula) — Via the Gauss map, $$\int\kappa=\int_{S^3}\varphi,\qquad \varphi=-\frac{3-\sigma^2}{5-\sigma^2}\ \ (\text{no cancellation}),\qquad \int_{S^3}\frac{d\Omega}{5-\sigma^2}=\pi^2\Big(1-\frac1{\sqrt5}\Big).$$
Source: `cella:archive/pre-canon/LEADS.md`

**U-1046 · Grid normalization convergence result** (corollary) — Under the grid normalization, $\iint\kappa_{r;p,q}\,dA$ converges for every bidegree slot $(p,q)$ on the quadric — the global grid constants exist.
Source: `cella:archive/pre-canon/LEADS.md`

**U-1075 · K-2 closed family-wide (Φ₂ identity)** (corollary) — The curve modulus is proven $k^2=A(s)$ for the whole family, so $$\Phi_2\big(j_{\mathrm{reg}}(s),\,j_\lambda(s)\big)\equiv0 \qquad\text{(K-2 closed family-wide).}$$
Source: `cella:archive/pre-canon/LEADS.md`

**U-0354 · K_G = −12/q² derived formula** (formula) — $$K_G=-\frac{12}{q^2}.$$
Source: `cella:archive/pre-canon/LEADS.md`

**U-1084 · Keystone reproduced symbolically** (worked-result) — At the keystone, $$n(1)=\frac{4-3\sqrt2}{8},\qquad \text{weights } 2^{7/4}(3+2\sqrt2),\ (2+2\sqrt2)$$ — the certified Booth values, reproduced symbolically (derived).
Source: `cella:archive/pre-canon/LEADS.md`

**U-0849 · r=2 channel exactness resolved (Stage B session 2)** (formula) — $$k_c=\frac{P^2}{3}K_G=-\frac{4P^2}{q^2}.$$ The grid-normalized $r=2$ channel is exact with an explicit primitive; the $\sigma$-normalized channel is not.
Source: `cella:archive/pre-canon/LEADS.md`

**U-0548 · r=2 explicit primitive η (Stage B session 1)** (formula) — $$\eta=-\frac{N_3(N_1\,dN_2-N_2\,dN_1)}{N_1^2+N_2^2},\qquad d\eta=K_G\,dA,$$ exhibited as a Gauss-map pullback and verified exact.
Source: `cella:archive/pre-canon/LEADS.md`

**U-1184 · r=3 requires n≥4 (rank obstruction at n=3)** (lemma) — $$e_3(PH_cP)\equiv0 \quad\text{at } n=3 \text{ (by the rank bound }\mathrm{rank}(PH_cP)\le n-1\text{)},$$ so $r=3$ requires $n\ge4$; the $r=3$ density is confirmed a nonvanishing object at $n=4$.
Source: `cella:archive/pre-canon/LEADS.md`

**U-0618 · Stage A closed-form family for higher Cohn-Vossen** (theorem) — $$\iint_SK_G\,dA=-2L(s),\qquad L=2g\big[\Pi(n;A)-(1-C)K(A)\big],$$ $$k^2=A(s)=\frac12-\frac1{2\sqrt{1+s^2}},\qquad n(s)=\frac{A-C}{1-C},\qquad g=2\sqrt{\frac{1-A}{C(1-C)}},$$ with Booth weights $W_\Pi=4g$, $W_K=4g(1-C)$.
Source: `cella:archive/pre-canon/LEADS.md`

**U-0748 · Total DBP curvature non-CM elliptic period value** (formula) — $$\iint K_G\,dA=-5.010490702660418\ldots$$
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

## Open problems & live directions

- **B-005.** Whether the dual (Galois-conjugate) constant arising alongside the elliptic-period reduction has a genuine geometric meaning as curvature over some classically-forbidden integration cycle of the original surface is unresolved — only the algebraic statement (that it is the complementary-Legendre principal-value third-kind period on the isogenous model) is certified. Sources: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/16-DBP_Curvature_Constants_Corrected_Formulation.md` · `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`
- **B-008.** How the keystone Booth closed form extends across the shear family is settled by the family-tier closed form $L(s)$; the untaken naive-substitution and polynomial-fit generalizations were both directly refuted. Sources: `cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE_STAGE_A.md` · `cella:research/reports/arithmetic_track/arith_i_stageA_s2.py`
- **B-009.** The closed form of the top-order pure-coupling channel constant for general ambient dimension $n$ remains open beyond $n=4$: the standard-normalized spherical-integral formula with predicted $\sqrt{n+1}$ odd-parity factor is staked but unconfirmed at $n=5$, and the general-$n$ theorem (with its algebraic-irrational-times-$\pi^2$ arithmetic character in all dimensions) is still to be proved. Sources: `cella:research/campaigns/ARITH_I_higher_cohn_vossen/SYMBOLIC_PROOF_HANDOFF.md` · `cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_B_VERDICT.md`
- **B-010.** Which $n\ge4$ quadric family should carry the higher-channel exactness test was settled by adopting the canonical $n=4$ ellipsoid, leaving open only the unattempted task of reconstructing a verified $n$-general form of the original construction. Source: `cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION1.md`
- **B-011.** Which normalization of the order-2 coupling channel density admits an algebraic Gauss-Bonnet-type primitive is settled for the grid normalization (an explicit primitive was constructed) but still unsure for the sigma normalization, where no low-degree primitive was found — a search result, not a nonexistence proof. Source: `cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION2.md`

## Sources

`cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`
`cella:archive/pre-canon/LEADS.md`
`cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`
`cella:research/campaigns/ARITH_I_higher_cohn_vossen/BRIEF.md`
`cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE.md`
`cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE_STAGE_A.md`
`cella:research/campaigns/ARITH_I_higher_cohn_vossen/CORRECTION_2026-07-06_channel_normalization.md`
`cella:research/campaigns/ARITH_I_higher_cohn_vossen/OPEN_B1_RESOLVED.md`
`cella:research/campaigns/ARITH_I_higher_cohn_vossen/PREREG.md`
`cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_A_COMPLETE.md`
`cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_B_VERDICT.md`
`cella:research/campaigns/ARITH_I_higher_cohn_vossen/SYMBOLIC_PROOF_HANDOFF.md`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/16-DBP_Curvature_Constants_Corrected_Formulation.md`
`cella:research/reports/arithmetic_track/ADDENDUM_2026-07-06_reduction.md`
`cella:research/reports/arithmetic_track/ARITH_I_STAGE_A_SESSION1.md`
`cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION1.md`
`cella:research/reports/arithmetic_track/ARITH_I_STAGE_B_SESSION2.md`
`cella:research/reports/arithmetic_track/arith_i_stageA.py`
`cella:research/reports/arithmetic_track/arith_i_stageA_family.py`
`cella:research/reports/arithmetic_track/arith_i_stageA_s2.py`
`cella:research/reports/arithmetic_track/arith_i_stageB_proof.py`
`cella:research/reports/arithmetic_track/arith_i_stageB_s1.py`
`cella:research/reports/arithmetic_track/arith_i_stageB_s2.py`
`cella:research/reports/arithmetic_track/arith_i_stageB_verdict.py`
`cella:research/verification/arith_i_open_pins.py`
