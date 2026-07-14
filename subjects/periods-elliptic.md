# Elliptic integrals, periods and isogenies

**Teaching overview**

An elliptic integral is a period of an algebraic curve of genus 1: a
definite integral of a rational function against the square root of a
cubic or quartic, computed along a path on the curve $y^2=$ (cubic or
quartic in $x$). The classical Legendre normal form separates these into
the complete integrals of the first, second and third kind, $K(m)$,
$E(m)$, $\Pi(n;m)$, and the two real periods of the curve's holomorphic
differential generate its period lattice. This body of work is a native
(self-contained, oracle-free) re-derivation of that classical apparatus —
starting from the Picard–Fuchs system that the Legendre family's own
period integrals satisfy, through the elliptic curves that a specific
constrained surface's total-curvature integral picks out, to a certified
floating-point evaluator that brackets the resulting constants to
hundreds of bits without ever calling an external elliptic-function
library (the source material's internal name for its working example is
the "DBP" total-curvature constant).

The starting point is elementary integration by parts: eliminating a
two-parameter lattice of incomplete elliptic integrals over $\mathbb Q(m)$
collapses to a rank-2 first-order linear system in $K(m)$ and $E(m)$ — the
Picard–Fuchs connection — and a further search for the bilinear invariants
of that connection's transport (the source material's "period module")
finds a one-dimensional space over $\mathbb Q$, pinned at the degenerate
fiber $m=0$ to the value $\pi/2$: this is Legendre's relation, recovered
without assuming it. The same elementary methods handle a completeness
question one level up: whether a curvature diagnostic's constants
generate the curve's actual period lattice. They do not — the two
constants studied here are complete elliptic integrals of the *third*
kind (curvature periods with nonzero residues), not the holomorphic
period-lattice generators, and a high-precision integer-relation search
finds no relation placing them in that lattice's span.

The curve carrying these third-kind periods is not the Legendre curve
itself but a curve 2-isogenous to it: the working example's total-curvature
integral lives on a specific non-CM curve of $j$-invariant $128$, which
turns out to be 2-isogenous (by an explicit degree-two, Vélu-type map,
certified via vanishing of the classical modular polynomial $\Phi_2$) to
the Legendre curve on which $K$ and $\Pi$ are naturally written. Passing
between the two "primary" and "dual" (Galois-conjugate) presentations of
the constant is shown to be nothing more exotic than the classical fact
that $\lambda\mapsto1-\lambda$ is an isomorphism of the Legendre family:
the Galois automorphism $\sqrt2\mapsto-\sqrt2$ acts on the shared curve as
a swap of the two periods. A second theorem (the source material's
"Landen–Trace" theorem) goes further, proving that the invariant part of
the relevant differential under the curve's degree-two quotient map
descends to one shared differential on the isogenous curve, while the
anti-invariant part is exactly logarithmic; this pins down both channels'
"anti-periods" exactly (one is $-4\pi$, the other has Cauchy-principal
value $0$ with one-sided branch values $\pm4\pi i$, governed by a
third-kind residue proven to equal exactly $4$), and identifies the
pole of the shared differential as a provably non-torsion point (via
incompatible reduction orders at two auxiliary primes).

Orthogonal to this local period bookkeeping is a global arithmetic
landscape: the family of curves obtained by varying a single coupling
parameter has $j$-invariant a single monotone rational function of that
parameter, running from a CM point with Chowla–Selberg evaluation in
$\Gamma(1/3)$ at one degeneration limit, through the working example's
non-CM keystone value $j=128$, to a second CM point ($\Gamma(1/4)$) at the
other. The complete list of class-number-one CM points is located exactly
on this curve, and a companion analysis of a more general two-parameter
family (adding a previously assumed-inert scaling role) shows that this
extra parameter is the unique one able to push the $j$-invariant past the
$\Gamma(1/4)$ ceiling — refuting the hypothesis that such a parameter is
arithmetically inert. A separately derived monodromy-side $j$-invariant
(from an unrelated self-glue cubic construction) reaches the same two CM
walls at its own degeneration limits, exhibited as agreement between two
otherwise disjoint registers (the $S_4$-symmetric curvature register and
the $S_4/V_4$ monodromy register) rather than as one general theorem.

Finally, all of the numerical claims above are backed by a certified
native evaluator: a floating-point executor whose roundoff is tracked
exactly and whose truncation error carries an explicit proof, producing
dyadic enclosures at every requested integer precision of at least 16 bits
(with 192, 256 and 384 bits retained as the recertification matrix), and checked
against an external Arb/FLINT reference ball that the native brackets are
shown to fully contain — all without any elliptic-function or
arbitrary-precision oracle in the production dependency closure. What
remains open is a genuine scalar relation between the primary and dual
constants (the trace theorem collapses them to one shared differential
but does not equate them), a geometric cycle-level meaning for the dual
constant on the original surface, and the general theory of native period
evaluation (arbitrary parameters, general number fields, Hermite-style
reduction of arbitrary rational differentials) beyond this worked pair of
examples.

The marked-family picture is now sharper than the scalar formulas alone. Two
explicit conjugate corridors carry exact winding and clearance data; their
relative-cycle transports have compact corrections $+B$ and $-B$, so the CPV
half-sum is an absolute equality rather than a quotient-class ambiguity. The
same marked family carries an exact rank-three rational connection for
$(K,E,\Pi)$, including its four local singular germs.

## Entries

### E-0009 · 2-isogeny between $E_\lambda$ and $E_{128}$
**Corpus alias.** the curves are called $E_\lambda$ and $E_{128}$ in the source material; the map is a "Vélu-type" or "degree-two" isogeny
**In plain terms.** The Legendre curve on which the primary and dual constants are naturally written as $K$/$\Pi$ integrals is not the same curve the total-curvature integral itself lives on; the two curves are linked by an explicit, exactly verifiable degree-two map.
**Precise statement.** The Legendre curve $E_\lambda$ with $\lambda=(2-\sqrt2)/4$ (so $\lambda(1-\lambda)=1/8$, $j=10976$) is 2-isogenous to the minimal curve $E_{128}\colon Y^2=X^3-X^2+X-1$ ($j=128$, minimal discriminant $-256$), certified by exact vanishing of the classical modular polynomial $\Phi_2(128,10976)=0$; the isogeny persists across a whole one-parameter shear family, with $\Phi_2\bigl(j_{\mathrm{reg}}(s),j_\lambda(s)\bigr)$ identically zero in $s$, the modulus pinned as the cross-ratio of the branch points. The map itself is given by explicit rational closed formulas (translation by the 2-torsion point followed by an explicit substitution), verified exactly over $\mathbb Q(\sqrt2)$ with rational arithmetic only.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/arith_i_stageA_s2.py` · `cella:research/reports/arithmetic_track/stage3_certification_v2.py` · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem.py` · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem_v1_1.py`
**Relationship to classical.** identical-to the classical theory of rational 2-isogenies between elliptic curves (Vélu's formulas) and the classical modular polynomial $\Phi_2$ test for isogeny; the specific curves and isogeny are the source material's own construction.
**Connections.** (none recorded)

### E-0015 · Anti-periods and completed period formulas for the trace decomposition
**Corpus alias.** "anti-period", "completed period formulas" in source material
**In plain terms.** Once the invariant (trace) part of the shared differential is split off, what is left over on each channel is an exactly computable constant — a genuine period contribution in its own right, tracked by following the continuous winding of a logarithm along the integration path.
**Precise statement.** The primary anti-period equals exactly $-4\pi$, and the dual Cauchy-principal-value anti-period equals exactly $0$ with one-sided values $\pm4\pi i$, computed by tracking the continuous argument (winding) of the logarithmic function $f_\epsilon$ along the path; this yields the completed period formulas $I_{\mathrm{primary}}=\tfrac12\int_{\Gamma_+}\Theta-2\pi$ and $I_{\mathrm{dual,CPV}}=-\tfrac i2\,\mathrm{PV}\!\int_{\Gamma_-}\Theta$.
**Status.** machine-verified
**Evidence.** `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem_v1_1.py`
**Relationship to classical.** special-case-of the classical theory of periods and winding numbers of logarithmic (exact) differentials on a Riemann surface; the specific values are the source material's own.
**Connections.** (none recorded)

### E-0017 · Bilinear pinning invariant of the elliptic period module
**Corpus alias.** "the pinning form", "period module" in source material
**In plain terms.** Among all the ways of multiplying together $K$, $E$ and their complementary-modulus partners two at a time, exactly one combination is a genuine constant (independent of the modulus) — and that constant turns out to be the classical Legendre relation in disguise.
**Precise statement.** The space of $m$-independent bilinear invariants of the 4-dimensional module spanned by $K\tilde K,\,K\tilde E,\,E\tilde K,\,E\tilde E$ (with $\tilde K(m)=K(1-m)$, $\tilde E(m)=E(1-m)$ and the transported Picard–Fuchs connection) is exactly 1-dimensional over $\mathbb Q$, spanned by $B=E\tilde K+\tilde E K-K\tilde K$, and $dB/dm=0$ is an exact identity in $\mathbb Q(m)$.
**Status.** machine-verified
**Evidence.** `cella:research/derivations/legendre_native.py`
**Relationship to classical.** special-case-of the classical theory of the Legendre relation viewed as the unique constant bilinear invariant of the Picard–Fuchs connection on $K,E$ and their complementary partners.
**Connections.** (none recorded)

### E-0001 · Certified native evaluation of the DBP period constants
**Corpus alias.** "certified dyadic bracket", "certificate replay digest" in source material
**In plain terms.** The primary and dual period constants have been computed to hundreds of bits of precision using only exact native arithmetic (no calls to an external elliptic-function library), with the resulting numerical brackets guaranteed to contain the true value and cross-checked byte-for-byte against an independent, more heavyweight reference library.
**Precise statement.** For both the primary and dual-CPV period constants, every integer request `target_bits >= 16` produces a certified exact dyadic enclosure meeting the requested width; 192, 256 and 384 bits remain the independent recertification matrix. The evaluator uses only native exact arithmetic, the dual pole is removed by its exact zero-CPV polar subtraction rather than crossed numerically, and an external 384-bit Arb/FLINT referee ball is fully contained in the native brackets.
**Status.** machine-verified
**Evidence.** `cella:engine/src/cella/native_periods/api.py` · `cella:engine/src/cella/native_periods/terminal.py` · `cella:engine/src/cella/native_periods/quadrature.py` · `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/05_cce4_evaluator/CCE_4_STAGE_REPORT_v1.0.md` · `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/05_cce4_evaluator/verify_cce4_bounded_evaluation.py`
**Relationship to classical.** generalization-of standard certified/ball-arithmetic evaluation of elliptic integrals (e.g. Arb/FLINT), reimplemented natively without depending on such a library at runtime.
**Connections.** (none recorded)

### E-0010 · Complete elliptic integral of the third kind: regular-interchange CPV identity
**Corpus alias.** "regular-interchange CPV formula", "singular-path ellippi precision loss" in source material
**In plain terms.** Evaluating the third-kind elliptic integral directly at a characteristic parameter above 1 runs straight through a singularity and silently loses precision; the correct fix is a classical identity that trades the out-of-range parameter for one safely below 1.
**Precise statement.** The correct principal-value certification of the complete elliptic integral of the third kind for characteristic $n>1$ is the regular-interchange identity $\mathrm{PV}\,\Pi(n;m)=K(m)-\Pi(m/n;m)$ with $m/n<1$; direct out-of-domain evaluation on the singular path loses about 25 internal digits near the pole and produced a value wrong from the 40th digit onward before correction.
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/scripts/stage3_report_corrected.json` · `cella:archive/Reference_Material/scripts/stage_3_certification_script_corrected.py`
**Relationship to classical.** identical-to the classical principal-value interchange identity for the complete elliptic integral of the third kind at $n>1$.
**Connections.** (none recorded)

### E-0016 · Curvature and monodromy as two registers of one arithmetic skeleton
**Corpus alias.** "curvature vs monodromy registers" in source material
**In plain terms.** The $j$-invariant, computed from the curve's four branch points, cannot see a certain finer symmetry-breaking structure that a separate, unrelated monodromy computation does track; yet the two completely different computations land on the same two CM walls at their respective degeneration limits.
**Precise statement.** The scalar $j$-invariant is the $S_4$-symmetric modular invariant of the curve's four branch points and is therefore blind to the $V_4$ subgroup structure, while a self-glue cubic monodromy computation independently reaches the same $\Gamma(1/3)$ wall at its own degeneration locus: curvature and monodromy are two disjoint registers of one underlying arithmetic structure, with CM/$\Gamma$ walls coinciding with coupling-degeneration loci in both.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md`
**Relationship to classical.** novel (nearest neighbor: agreement of independent arithmetic invariants at CM/degeneration loci is not itself a standard classical theorem); confidence low.
**Connections.** (none recorded)

### E-0004 · Decoupled self-scale's role in the total-curvature period curve
**Corpus alias.** "spectator role" in source material
**In plain terms.** A parameter that at first looked like it should be irrelevant to the period curve — a self-scale term for a role that does not couple to the others in the quadratic form — turns out to be the one knob that can push the curve's $j$-invariant past a ceiling that the coupled parameters alone cannot cross.
**Precise statement.** For the asymmetric quadratic form $M=\begin{pmatrix}A&h&0\\h&b&0\\0&0&G\end{pmatrix}$, the total-curvature period curve is $y^2=(1-C^2)(\alpha C^2+\beta C+\gamma)$ with $\alpha,\beta,\gamma$ explicit rational functions of $(A,h,b,G)$; the decoupled role's self-scale $G$ enters the period curve nontrivially and is the unique parameter that can drive the $j$-invariant past the lemniscatic ceiling $j=1728$, refuting the hypothesis that a decoupled role is arithmetically inert.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md`
**Relationship to classical.** novel (nearest neighbor: classical dependence of the $j$-invariant on branch-point cross-ratios; the specific ceiling-breaking role of a decoupled scale parameter is the source material's own finding).
**Connections.** B-003

### E-0002 · Degree-two isogenies to $E_{128}$ (Vélu-type formulas)
**Corpus alias.** "degree-two isogeny $\phi_\epsilon$" in source material
**In plain terms.** Both the primary and dual genus-1 curves map onto the same minimal curve $E_{128}$ by an explicit, fully written-out degree-two formula — translation by a 2-torsion point followed by an explicit substitution — not merely by an abstract existence argument.
**Precise statement.** Explicit degree-two (Vélu-type) isogenies $\phi_\epsilon\colon C_\epsilon\to E_{128}$ are given by rational closed formulas (translation by the 2-torsion point followed by an explicit substitution), with $j(C_\epsilon)=10976$ and $j(E_{128})=128$, verified exactly over $\mathbb Q(\sqrt2)$ with rational arithmetic only.
**Status.** machine-verified
**Evidence.** `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem.py`
**Relationship to classical.** identical-to the classical Vélu construction of explicit rational degree-two isogenies via a 2-torsion point.
**Connections.** (none recorded)

### E-0005 · Dual channel's exact zero-CPV polar subtraction
**Corpus alias.** "exact zero-CPV polar subtraction", "$g_-$ kernel" in source material
**In plain terms.** The dual integral's simple pole can be removed analytically, before any numerical evaluation is attempted, by subtracting an explicit elementary term whose own principal value is exactly zero — leaving an ordinary smooth integrand with no pole left to fight numerically.
**Precise statement.** For the dual path, the simple pole at $z_0=2\sqrt2$ with residue $4$ is removed exactly by subtracting the polar kernel $p(z)=16\sqrt2/(z^2-8)$, whose elementary logarithmic primitive has Cauchy principal value exactly $0$ over $[0,\infty)$; after the rationalizing identity $A^2-2P_-=-t^2D$ the remaining integrand $g_-(t)$ is an ordinary smooth function on $[0,1]$ with no former-pole denominator.
**Status.** machine-verified
**Evidence.** `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_native_relative_period_route.py`
**Relationship to classical.** special-case-of the classical technique of analytic polar subtraction for Cauchy principal values.
**Connections.** B-002

### E-0008 · Galois conjugation as a period swap on the Legendre curve
**Corpus alias.** "period swap", "Galois companion constant" in source material
**In plain terms.** The primary and dual constants are Galois conjugates of one another under $\sqrt2\mapsto-\sqrt2$; this conjugation is not some exotic new operation but exactly the classical fact that swapping a Legendre modulus with its complement, $\lambda\mapsto1-\lambda$, is an isomorphism of the underlying curve.
**Precise statement.** The Galois automorphism $\sqrt2\mapsto-\sqrt2$ exactly swaps the primary and dual parameters ($m\mapsto1-m$, $n\mapsto1-n$); since $\lambda\mapsto1-\lambda$ is an isomorphism of the Legendre curve, the primary and dual constants live on one curve and Galois conjugation acts on it as a swap of the two periods.
**Status.** proved
**Evidence.** `cella:research/reports/arithmetic_track/stage3_certification_v2.py`
**Relationship to classical.** identical-to the classical fact that $\lambda\mapsto1-\lambda$ is an automorphism of the Legendre family of elliptic curves.
**Connections.** B-001

### E-0011 · $j$-invariant landscape of the coupling family $Q_s$
**Corpus alias.** "$j(s)$ landscape", "CM ladder" in source material
**In plain terms.** As a single coupling parameter is varied over a whole family of curves, the $j$-invariant traces out one smooth, always-increasing curve running from an equianharmonic CM point, through the non-CM keystone value used elsewhere in this material, up to the lemniscatic CM point — and every class-number-one CM point sits in the weakly-coupled part of that range.
**Precise statement.** The $j$-invariant of the coupling family $Q_s=x^2+sxy+z^2$ is the closed monotone rational function $j(s)=(1728s^6-1728s^4+576s^2-64)/(s^6+2s^4+s^2)$, increasing from $-\infty$ to $1728$ on $(0,\infty)$; the equianharmonic CM point ($\Gamma(1/3)$, $j=0$) occurs at $s=1/\sqrt3$, the non-CM keystone $j=128$ at $s=1$, the lemniscatic limit ($\Gamma(1/4)$, $j=1728$) as $s\to\infty$, and the entire class-number-one CM ladder occupies only the weak-coupling band $s<1/\sqrt3$, each rung pinned by an explicit rational-coefficient cubic in $s^2$.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md`
**Relationship to classical.** special-case-of the classical dependence of the $j$-invariant on branch-point cross-ratio, combined with the classical Chowla–Selberg CM points at $j=0$ and $j=1728$.
**Connections.** (none recorded)

### E-0006 · Landen–Trace decomposition of the third-kind differential
**Corpus alias.** "Landen-Trace theorem", "trace differential $\Theta$", "anti-translation differential" in source material
**In plain terms.** When a differential on a double cover is split into a part that is symmetric under the deck involution and a part that is antisymmetric, the symmetric part descends cleanly to the quotient curve while the antisymmetric part, although it does not descend as an ordinary differential, is nonetheless exactly a logarithmic derivative — so the whole differential splits into one shared, curve-level piece plus one purely elementary piece.
**Precise statement.** For a meromorphic differential $\omega$ on a genus-1 double cover with deck involution $T$ and degree-two isogeny $\phi$ to a quotient curve $E$, if the invariant part descends to a differential $\Theta$ on $E$ and the anti-invariant part is exact logarithmic, then $\omega=\tfrac12\phi^*(\Theta)+\tfrac12R\,d\log f$; on the DBP channels this holds exactly with $\Theta=8(X-3)/(X+7)\,dX/Y$ on $E_{128}$ and $f_\epsilon=(y-\ell_\epsilon u)/(y+\ell_\epsilon u)$, so the two channels share one descended third-kind differential and the anti-invariant differential has a principal pole-residue divisor.
**Status.** machine-verified
**Evidence.** `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem_v1_1.py` · `cella:research/paper/Theorems/verify_dbp_landen_trace_theorem_v1_1.py`
**Relationship to classical.** special-case-of the classical trace/pushforward decomposition of a differential under a finite quotient map, combined with the classical fact that a divisor of degree zero is principal iff it is trivial in the Jacobian.
**Connections.** (none recorded)

### E-0019 · Legendre's relation from the bilinear pinning invariant
**Corpus alias.** "W0", "the Legendre constant" in source material
**In plain terms.** The one genuine constant found among the bilinear combinations of $K$, $E$ and their complementary-modulus partners is pinned, by taking the degenerate limit $m\to0$ where everything can be checked term-by-term, to the value $\pi/2$ — recovering the classical Legendre relation from the period module's own internal structure rather than by assuming it.
**Precise statement.** The unique constant bilinear invariant is pinned to the period of the degenerate $m=0$ fiber: $B=\pi/2$, i.e. $E(m)K(1-m)+E(1-m)K(m)-K(m)K(1-m)=\pi/2$ (Legendre's relation), certified by exact series matching to order 11 together with a majorant-bound limit argument at $m\to0$.
**Status.** demonstrated
**Evidence.** `cella:research/derivations/legendre_native.py`
**Relationship to classical.** identical-to the classical Legendre relation for complete elliptic integrals of the first and second kind.
**Connections.** B-004

### E-0013 · Non-torsion pole point of the descended trace differential
**Corpus alias.** "non-torsion pole point", "good reduction argument" in source material
**In plain terms.** The point where the shared trace differential has its pole is shown never to have finite order on the curve, by reducing the curve modulo two different primes and finding orders that could not both come from a single finite-order point.
**Precise statement.** The pole point $P=(-7,20i)$ of the descended trace differential on $E_{128}(\mathbb Q(i))$ is non-torsion, proved by good reduction: the reduced point has order 4 mod 13 and order 6 mod 29, and no common finite order is compatible with both; hence the pole divisor $[P]-[-P]$ is a non-torsion class.
**Status.** machine-verified
**Evidence.** `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem.py`
**Relationship to classical.** identical-to the classical good-reduction argument for detecting non-torsion points on an elliptic curve via incompatible reduction orders at distinct primes.
**Connections.** (none recorded)

### E-0003 · Picard–Fuchs connection for the Legendre family
**Corpus alias.** "the $(K,E)$ connection", "E atom", "period module" in source material
**In plain terms.** Starting only from elementary integration by parts on a two-parameter lattice of incomplete elliptic integrals, the classical differential relations satisfied by $K(m)$ and $E(m)$ fall out automatically, without assuming any elliptic-function identity as input.
**Precise statement.** For the Legendre family $y^2=(1-x^2)(1-mx^2)$, integration-by-parts elimination over $\mathbb Q(m)$ on the lattice of incomplete integrals $J(a,e,d)=\int_0^1x^a(1-x^2)^{e/2}(1-mx^2)^{d/2}\,dx$ produces the closed rank-2 first-order linear system $dK/dm=(E-(1-m)K)/(2m(1-m))$, $dE/dm=(E-K)/(2m)$ (the Picard–Fuchs connection), with no classical identity assumed as input.
**Status.** machine-verified
**Evidence.** `cella:research/derivations/legendre_native.py`
**Relationship to classical.** identical-to the classical Picard–Fuchs (hypergeometric) differential system satisfied by the complete elliptic integrals $K(m)$ and $E(m)$.
**Connections.** (none recorded)

### E-0014 · Primary and dual third-kind curvature periods (closed forms)
**Corpus alias.** "$I_{\mathrm{primary}}$", "$I_{\mathrm{dual\_CPV}}$", "DBP curvature constant" in source material
**In plain terms.** Both the primary constant and its Galois-conjugate dual are complete elliptic integrals of the third kind, written explicitly in closed form as combinations of $K$ and $\Pi$; the dual constant's principal value is certified to 220 digits by two independent evaluation routes, using a regular closed form that avoids any principal-value convention altogether.
**Precise statement.** The primary and dual total-curvature constants are complete elliptic integrals of the third kind (third-kind curvature periods): $I=-2^{7/4}\bigl[(3\pm2\sqrt2)\,\Pi(n\text{ or }n';k^2\text{ or }k'^2)-(2\pm2\sqrt2)\,K(k^2\text{ or }k'^2)\bigr]$; the dual constant's Cauchy principal value is certified to 220 digits by two independent routes, with the regular closed form $I_{\mathrm{dual}}=-2^{7/4}\bigl[K(k'^2)-(3-2\sqrt2)\,\Pi(2\sqrt2-2;k'^2)\bigr]$ avoiding any principal-value convention.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/stage3_certification_v2.py` · `cella:research/reports/arithmetic_track/stage3_report_v2.json`
**Relationship to classical.** special-case-of the classical theory of complete elliptic integrals of the third kind, specialized to the two DBP channels' explicit parameters.
**Connections.** (none recorded)

### E-0007 · Primary channel's reduction to a pole-free integral
**Corpus alias.** "$g_+$ kernel", "primary compactification" in source material
**In plain terms.** After the right sequence of two substitutions, the primary trace integral — which starts out looking like it might have a pole — turns into an ordinary, manifestly pole-free integral over $[0,1]$, because the quantity under its square root is provably a sum of squares there.
**Precise statement.** On $E_{128}$ with $\Theta=8(X-3)/(X+7)\,dX/Y$, the primary trace integral reduces via $X=1+z^2$ then $z=t/(1-t)$ to the pole-free proper integral $\int_0^1g_+(t)\,dt$ with $g_+(t)=16(t^2-2w^2)/\bigl((t^2+8w^2)\sqrt{t^4+2t^2w^2+2w^4}\bigr)$, $w=1-t$, valid because the radicand is a strictly positive sum of squares on $[0,1]$.
**Status.** machine-verified
**Evidence.** `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_native_relative_period_route.py`
**Relationship to classical.** special-case-of the classical technique of substitution to a manifestly positive radicand for numerical elliptic-integral evaluation.
**Connections.** (none recorded)

### E-0012 · Refutation of the period-lattice-completion claim
**Corpus alias.** "period lattice completion claim" in source material
**In plain terms.** A prior claim that the primary and dual constants together generate the curve's holomorphic period lattice is checked directly and found false: a high-precision integer-relation search finds no such relation, consistent with the fact that these are third-kind (residue-carrying) periods, not first-kind lattice generators.
**Precise statement.** The pair $(I_{\mathrm{primary}},I_{\mathrm{dual}})$ does not generate the holomorphic period lattice of the underlying elliptic curve: a 100-digit PSLQ integer-relation search over $\mathbb Q(2^{1/4})$ finds no relation placing either constant in the span of the two real periods, and both constants carry nonzero residues (third-kind data) while lattice generators come from a holomorphic differential.
**Status.** refuted
**Evidence.** `cella:research/reports/arithmetic_track/stage3_certification_v2.py` · `cella:research/reports/arithmetic_track/stage3_report_v2.json`
**Relationship to classical.** identical-to the classical distinction between first-kind (holomorphic, lattice-generating) and third-kind (residue-carrying) elliptic periods; the negative PSLQ search is evidence for, not proof of, the distinction holding here.
**Connections.** (none recorded)

### E-0018 · Total-curvature constant as a genuine non-CM elliptic period ($j=128$)
**Corpus alias.** "non-CM elliptic period", "$j=128$", "total curvature period" in source material
**In plain terms.** The constant at the center of this material is not merely some numerical curiosity — it is a genuine elliptic period, on a curve whose $j$-invariant is rational but does not belong to the finite list of class-number-one CM values, so (unlike some other special-angle curvature constants) it has no evaluation in Gamma-function values.
**Precise statement.** The total-curvature constant of the keystone constraint surface is a genuine non-CM elliptic period: it lives on the curve $y^2=w(1-w)(1+w^2)$ with $j$-invariant exactly $128$ (rational but absent from the finite list of class-number-one CM $j$-values, minimal Weierstrass model $Y^2=X^3-X^2+X-1$ with $\Delta_{\min}=-2^8$), so it admits no Chowla–Selberg evaluation in Gamma-values; its closed form in $K$ and $\Pi$ is cross-validated to 60+ digits by three independent routes via a proven period relation $J_1+J_2=2J_3$ from an explicit curve involution.
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md` · `cella:research/reports/arithmetic_track/stage3_certification_v2.py`
**Relationship to classical.** identical-to the classical theory of Chowla–Selberg periods, applied here to show non-applicability: $j=128$ lies outside the class-number-one CM list, so no Gamma-value evaluation exists.
**Connections.** (none recorded)

### E-0020 · Weighted residue of the dual third-kind differential and its branch jump
**Corpus alias.** "DBP-weighted residue", "branch jump" in source material
**In plain terms.** The dual integral's pole has a residue, once correctly weighted by the constant out front, of exactly 4 — an algebraic identity, not an approximation — and this exact integer residue is exactly what controls the size of the jump between the integral's two possible one-sided (indented-contour) values.
**Precise statement.** The weighted residue of the dual third-kind differential at its pole equals exactly 4 (proved via the minimal-polynomial identity $\mathrm{minpoly}(P\cdot\mathrm{Res}_{\mathrm{bare}})=x-4$, with the algebraic cancellation $(3-2\sqrt2)(3+2\sqrt2)=1$), so the two one-sided analytic continuations differ from the Cauchy principal value by $\pm4\pi i$ and from each other by $8\pi i$; residues at the four curve points over the two pole abscissae cancel pairwise.
**Status.** machine-verified
**Evidence.** `cella:research/reports/arithmetic_track/stage3_certification_v2.py` · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem_v1_1.py`
**Relationship to classical.** special-case-of the classical residue theorem for a meromorphic differential, applied to a simple pole of a third-kind differential on an elliptic curve.
**Connections.** (none recorded)

### E-0161 · Exact $K/E/\Pi$ connection and absolute relative-cycle calibration
**Corpus alias.** "DBP rank-three connection", "absolute calibration" in source material
**In plain terms.** The primary and dual elliptic integrals now carry one exact differential system and one fully calibrated topological transport: the two routes do not merely arrive in the correct quotient class; their compact-cycle corrections are known exactly and cancel in the principal-value half-sum.
**Precise statement.** For $Y=(K(m),E(m),\Pi(m^2/(2m-1);m))^T$, $Y'=M(m)Y$ with
$$M=\begin{pmatrix}-\frac1{2m}&-\frac1{2m(m-1)}&0\\-\frac1{2m}&\frac1{2m}&0\\\frac1{m(m-1)}&\frac{4m-1}{2m(m-1)^2}&-\frac{2m^2+2m-1}{2m(m-1)(2m-1)}\end{pmatrix},$$
singular only at $0,\frac12,1,\infty$. The calibrated upper/lower transports act by $A\mapsto A\pm2B$, $B\mapsto B$ and satisfy $G_\uparrow(\delta_+)=\delta_-^\uparrow+B_-$, $G_\downarrow(\delta_+)=\delta_-^\downarrow-B_-$; hence their half-sum is exactly $\delta_-^{\rm CPV}$. On the fixed $E_{128}$ marking, $[\Gamma_-^\uparrow]=[\Gamma_+]+[A_E]$ and $[\Gamma_-^\downarrow]=[\Gamma_+]+[A_E]+[\mu_E]$.
**Status.** proved
**Evidence.** `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/DBP_CCE5_ABSOLUTE_CALIBRATION_THEOREM_v1.0.md` · `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/verify_cce5_full_puncture_germs.py`
**Relationship to classical.** special-case-of Picard-Fuchs/Gauss-Manin transport and Picard-Lefschetz theory for a marked Legendre family with a third-kind pole.
**Connections.** (none recorded)

## Further established results

- A formal Landen-type proposition ($I_{\mathrm{primary}}(\lambda)=\sigma(I_{\mathrm{dual}}(1-\lambda))$ as formal $K/\Pi$ expressions under $\sqrt2\to-\sqrt2$) was proposed as provable from the closed forms, isogeny and residue alone; the direct scalar identity between the real values does not follow and was superseded by the weaker proved trace decomposition. Status: conjectured. Evidence: `cella:docs/files/LANDEN_TYPE_THEOREM_SOURCE.md` · `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
- Comparing the two relative homology paths $\Gamma_+$ and $\Gamma_-$ of the non-torsion trace differential (which would give a scalar relation between $I_{\mathrm{primary}}$ and $I_{\mathrm{dual,CPV}}$) is posed as a separate, unresolved relative-homology problem. Status: open. Evidence: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md` · `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
- The trace-theorem gates run entirely in exact-field arithmetic, $\mathbb Q(\sqrt2)$ and $\mathbb Q(t,i)$ with $t^4=2$ (an 8-dimensional $\mathbb Q$-basis), with no floating point anywhere in a certified gate. Status: demonstrated. Evidence: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem_v1_1.py`
- For the third-kind differential $p\,dx/((1-nx^2)y)$ on a Legendre-even quartic, the residue at the pole $x_0=1/\sqrt n$ has squared magnitude $p^2n/(4(n-1)(n-m))$, an exact algebraic value with a documented sheet-antisymmetry convention. Status: demonstrated. Evidence: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/periods.py`
- The Legendre-even quartic has exact $j$-invariant $j=256(1-m+m^2)^3/(m^2(1-m)^2)$ and branch points $\pm1,\pm1/\sqrt m$, encoded as an exact structural record. Status: demonstrated. Evidence: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/periods.py`
- The bilinear pinning invariant of the elliptic period module and a separately claimed Kerr–Newman charge-polynomial norm-pinning result are asserted by analogy to be two instances of one universal pinning pattern; no unified statement or proof exists. Status: conjectured. Evidence: `cella:archive/pre-canon/E_ATOM_DERIVATION.md`
- The evaluator's open-mathematics inventory — a general analytic-atom composition theorem, native certified $K$/$E$/$\Pi$ evaluation at arbitrary parameters, general algebraic-number-field support beyond $\mathbb Q(\sqrt2,i)$, Hermite-style reduction of general rational differentials, and compilation of the raw bordered-Hessian surface integral into a curve/differential/cycle record — all remain open. Status: open. Evidence: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md` · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/periods.py`
- The frozen recurrence schedule refused targets whose certified Cauchy remainder was too wide; raising the recurrence order deterministically from the proof budget (panels and kernels fixed) restored certification, with every analytic disk and Cauchy tail re-proved at runtime. Status: demonstrated. Evidence: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_EVALUATOR_RELEASE_REPORT_v1.0.md`
- The $j(s)$ register values ($j(1)=128$, $j(1/\sqrt3)=0$, $j(2)=21296/25$, $j(\infty)=1728$) are self-consistent as a rational function but are recorded as retrodiction targets carrying no evidentiary weight until independently derived. Status: conjectured. Evidence: `cella:research/verification/arith_i_open_pins.py`
- The residues of the third-kind differential at its four curve points cancel pairwise and sum to zero, as required on a compact Riemann surface. Status: demonstrated. Evidence: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/16-DBP_Curvature_Constants_Corrected_Formulation.md`
- The true periods $\omega_1=2^{7/4}K(k_{\mathrm{primary}}^2)$ and $\mathrm{Im}(\omega_2)=-2^{3/4}K(k_{\mathrm{dual}}^2)$ of the rhombic period lattice agree with independent Carlson $R_F$ computations to over 230 digits, with $\mathrm{Re}(\omega_2)=\omega_1/2$ confirming the lattice geometry. Status: demonstrated. Evidence: `cella:research/reports/arithmetic_track/stage3_certification_v2.py`
- Whether the dual Galois-conjugate constant equals curvature over a physical or classically-forbidden integration cycle of the original surface is explicitly unsupported: no change of variables from the surface to a shadow-domain cycle has been produced. Status: open. Evidence: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/16-DBP_Curvature_Constants_Corrected_Formulation.md` · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md` · `cella:research/reports/arithmetic_track/DUAL_CONSTANT_CLOSEOFF.md`

## Catalogued results & reusable formulas

The complete itemised inventory for this subject — every catalogued result, definition, notation, and reusable formula, semantically consolidated — lives in the **[inventory](../inventory/periods-elliptic.md)** (see also the [master inventory](../INVENTORY.md)). The prose above is the consolidated current-state account; the inventory is the itemised, lookup-oriented companion.

## Open problems & live directions

**Open conjectures & directions (from the inventory):**

- At $m=1$ the present $(K,E,\Pi)$ basis has a nilpotent double pole. Construct a meromorphic gauge compatible with the integral marking, then calibrate the resulting local loop and the full regular-parameter-plane groupoid. Evidence: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/CCE_5_FULL_PUNCTURE_LOCAL_GERM_AUDIT_v1.0.md`
- No low-height PSLQ integer relation places the primary/dual curvature constants in the span of the first- and second-kind period controls (a negative search res — *SUPPORTED / NOT PROVEN BY PSLQ* · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`
- Whether the primary and dual period constants satisfy a direct scalar algebraic relation remains open; not implied by the Landen-Trace theorem. — *open, not implied by the trace theorem* · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`
- Whether the native period evaluator's fixed, already-reduced v1 differential can be generalized to arbitrary rational differentials is an open front. — *open, v1 differential is fixed and already reduced* · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`
- Whether the native evaluator can be extended beyond Q(sqrt2) plus i to general algebraic number fields is an open front. — *open, v1 needs only Q(sqrt2) plus i in source records* · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`
- Integrating the native period evaluator's output into Pathfinder planning is an open, deferred front. — *open, planning can consume this evaluator later* · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`
- Whether the native evaluator generalizes to a broader Arb-style successor beyond the two DBP targets is an open front requiring breadth. — *open, requires breadth, not just the two DBP targets* · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`
- Whether the j=128 non-CM elliptic period admits any reduction to classical clean forms (pi, Gamma(1/3), Gamma(1/4)); current evidence (three independent 60-digi — *`j = 128` is rational, non-CM, not a class-number-1 CM value, and not reducible to the usual clean `π`, `Γ(1/3)`, or `Γ(1/4)` forms* · `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`
- Whether the bad-reduction support of the s-family period curves stays inside the characteristic-2 invariant-theory walls for all s, linking the p=2 reduction be — *[OBSERVED — one data point, PROPOSED frontier]* · `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- Whether the geometric-curvature and Galois-monodromy registers, which independently agree on the Gamma(1/3)/Gamma(1/4) CM-degeneration limits and a generic non- — *cross-validated across two disjoint lenses (curvature s-family and monodromy S-family)* · `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`


- **B-001.** How the Galois conjugation on the dual total-curvature constant acts geometrically was settled: it acts inside the Legendre normalization as a period swap on the same elliptic curve, via the 2-isogeny to the minimal model, and the untaken alternative (a swap to the polar-dual conic's link arc length) was refuted numerically with no branch reconciliation. Source: `cella:research/reports/arithmetic_track/ADDENDUM_2026-07-06_reduction.md` · `cella:research/reports/arithmetic_track/DUAL_CONSTANT_CLOSEOFF.md`
- **B-002.** How to evaluate a Cauchy principal value through a simple pole of a third-kind differential with certification was settled in favor of removing the pole analytically before execution (exact zero-CPV polar subtraction, equivalently the regular-interchange identity), rejecting runtime numerical crossing of the pole for its uncontrolled precision loss. Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/CODEX_HANDOFF_BUILD_DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR.md` · `cella:archive/Reference_Material/scripts/stage3_report_corrected.json`
- **B-003.** Whether a decoupled role's self-energy term is arithmetically inert for the total-curvature period diagnostic was settled in the negative: the general asymmetric elliptic-section analysis proves the decoupled role's self-scale is a live, uniquely ceiling-breaking parameter, correcting the equal-scale-only mixing-angle diagnostic that had incorrectly implied inertness. Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md`
- **B-004.** Whether Legendre's relation can be closed purely natively from the period module's own structure, without a hybrid finite-series/majorant certification, is still live: the current pin uses exact rational-function algebra for the connection and bilinear invariant plus order-11 exact series matching and an analytic majorant argument for the $\pi/2$ value, leaving two analytic obligations (elementary boundary vanishing; a log-growth majorant for $K(1-m)$) stated but not yet written up natively; discharging them fully would upgrade the pinning from demonstrated to machine-verified. Source: `cella:archive/pre-canon/E_ATOM_DERIVATION.md` · `cella:research/derivations/legendre_native.py`
- **B-005.** Whether the dual (Galois-conjugate) constant has a geometric meaning as curvature over a genuine, possibly classically-forbidden, integration cycle of the original surface remains unsure: only the algebraic statement is certified (the dual constant as the complementary-Legendre principal-value third-kind period on the isogenous model), and the surface-to-curve reduction map that would supply the geometric cycle is missing. Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/16-DBP_Curvature_Constants_Corrected_Formulation.md` · `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`
- **B-006.** Whether the elliptic-module bilinear pinning theorem and a separately claimed Kerr–Newman charge-polynomial norm-pinning result are two instances of one general universal-product theorem remains unsure: the correspondence is currently asserted by analogy only, with no unified statement or proof. Source: `cella:archive/pre-canon/E_ATOM_DERIVATION.md`
- **B-007.** Whether the primary and dual period constants satisfy a direct scalar algebraic relation is still live: the trace theorem gives only a weaker, fully proved degree-two identity collapsing the kernel-paired periods to one shared third-kind period on the quotient curve, related only through different relative-homology paths of one non-torsion differential; proving or disproving a closed-form scalar relation between them (via a Riemann-bilinear/quasi-period treatment) would close the last structural question about the dual pair. Source: `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md` · `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md` · `cella:research/reports/arithmetic_track/DUAL_CONSTANT_CLOSEOFF.md`

## Sources

`cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v2 .md`
`cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v3.md`
`cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md`
`cella:archive/Reference_Material/archive/older_versions/DBP STANDING RESULTS.md`
`cella:archive/Reference_Material/archive/older_versions/stage3_report_v2.json`
`cella:archive/Reference_Material/archive/older_versions/stage_3_certification_script_v2.py`
`cella:archive/Reference_Material/papers/current/DBP_Curvature_Constant_Summary.pdf`
`cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`
`cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
`cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`
`cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
`cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
`cella:archive/Reference_Material/scripts/dual_constant_comp.py`
`cella:archive/Reference_Material/scripts/stage3_report_corrected.json`
`cella:archive/Reference_Material/scripts/stage_3_certification_script_corrected.py`
`cella:archive/pre-canon/E_ATOM_DERIVATION.md`
`cella:archive/pre-canon/LEADS.md`
`cella:archive/pre-canon/LEVER_AUDIT.md`
`cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
`cella:docs/files/LANDEN_TYPE_THEOREM_SOURCE.md`
`cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`
`cella:engine/src/cella/native_periods/api.py`
`cella:engine/src/cella/native_periods/quadrature.py`
`cella:engine/src/cella/native_periods/terminal.py`
`cella:research/campaigns/ARITH_I_higher_cohn_vossen/CLOSE.md`
`cella:research/campaigns/ARITH_I_higher_cohn_vossen/STAGE_A_COMPLETE.md`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/16-DBP_Curvature_Constants_Corrected_Formulation.md`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/CODEX_HANDOFF_BUILD_DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR.md`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_EVALUATOR_RELEASE_REPORT_v1.0.json`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_EVALUATOR_RELEASE_REPORT_v1.0.md`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_CONTRACTS_v1.0.json`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_ROUTE_THEOREM_v1.0.md`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_landen.txt`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/periods.py`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem.py`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_landen_trace_theorem_v1_1.py`
`cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/verify_dbp_native_relative_period_route.py`
`cella:research/derivations/README.md`
`cella:research/derivations/legendre_native.py`
`cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
`cella:research/paper/Theorems/verify_dbp_landen_trace_theorem_v1_1.py`
`cella:research/reports/arithmetic_track/ADDENDUM_2026-07-06_reduction.md`
`cella:research/reports/arithmetic_track/ARITH_I_STAGE_A_SESSION1.md`
`cella:research/reports/arithmetic_track/DUAL_CONSTANT_CLOSEOFF.md`
`cella:research/reports/arithmetic_track/arith_i_stageA_s2.py`
`cella:research/reports/arithmetic_track/stage3_certification_v2.py`
`cella:research/reports/arithmetic_track/stage3_report_v2.json`
`cella:research/verification/arith_i_open_pins.py`
