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
dyadic enclosures of at least 150 bits at requested precisions up to 384
bits, reproducible byte-for-byte across independent runs, and checked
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
**Precise statement.** Certified dyadic enclosures of at least 150 bits were produced for both the primary and dual-CPV period constants at requested precisions of 192, 256 and 384 bits, byte-identical across independent clean runs, using only native exact arithmetic (no external elliptic-function or arbitrary-precision oracle in the production dependency closure); an external 384-bit Arb/FLINT referee ball is fully contained in the native brackets.
**Status.** machine-verified
**Evidence.** `cella:engine/src/cella/native_periods/api.py` · `cella:engine/src/cella/native_periods/terminal.py` · `cella:engine/src/cella/native_periods/quadrature.py`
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

## Newly catalogued results

### Theorems, propositions, corollaries, lemmas

**U-0876 · Algebraic cancellation identity** — $(3 - 2 \cdot \sqrt{2}) \cdot (3 + 2 \cdot \sqrt{2}) = 1$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0877 · Algebraic identity uG'-2G for the curve** — $uG_\epsilon'(u)-2G_\epsilon(u) = u(u^2-b). \tag{5.10}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0713 · Anti differential is exact logarithmic** — Status: Closed (Landen--Trace v1.1).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0883 · Anti-invariance and vanishing trace of alpha_epsilon** — $T_\epsilon^*\alpha_\epsilon=-\alpha_\epsilon \tag{4.3} and (\phi_\epsilon)_*\alpha_\epsilon=0. \tag{4.4} Thus \alpha_\epsilon does not descend as an ordinary meromorphic differential on the quotient.$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0715 · a≠c elliptic-section pass: spectator P-self enters the period curve (CALC-24 Part E.4)** — $For M=[[A,h,0],[h,b,0],[0,0,G]], the asymptotic-cone Gauss-Bonnet integrand collapses analytically to period curve y^2 = (1-C^2)(\alpha \cdot C^2+\beta \cdot C+\gamma), branch points {+1,-1, roots of \alpha \cdot C^2+\beta \cdot C+\gamma}, \alpha = A + h^2/A - G, \beta = -2h \cdot \sqrt{h^2/A-b}/\sqrt{A}, \gamma = h^2/A - b + G. The G=A slice collapses to j_formula(2h/(A-b)) exactly -- the tan(2\theta) law is the G=A cross-section. Spectator P-self G enters \alpha and \gamma: sweeping G alone at fixed keystone coupled block hits G=1/2 \to  j=1728 (\Gamma(1/4)), G=1 \to  j=128 (keystone), G=3/2 \to  j=8000 (d=-8 CM), G=2 \to  j=61714.3. Spectator self-scale is the unique knob breaking the \Gamma(1/4) ceiling: the coupled-block-only family is capped at j\le 1728; only the spectator self-scale, by driving all four branch points real, breaks past it.$
Tag: "proven (curve derivation, ceiling-break at alpha=0) / computer-verified (gates, G-sweep, exact CM hits)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0717 · Common trace differential Θ** — Status: Closed (Landen--Trace v1.1).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0718 · Complementary DBP parameters and involution** — Status: Closed (Landen--Trace v1.1).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0720 · Complete-interval K/Pi reduction of the anti-period** — $I_\epsilon-I_\epsilon^T = -t^7A_\epsilon \Bigg[ \Pi(n_\epsilon;m_\epsilon) -\frac{c_\epsilon}{\bar m_\epsilon}K(m_\epsilon) + \frac{c_\epsilon m_\epsilon}{\bar m_\epsilon} \Pi(\bar m_\epsilon;m_\epsilon) \Bigg]. \tag{4.8} There is no incomplete amplitude. Equation (4.8) is already a complete-period reduction.$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0721 · Completed dual CPV channel period formula** — $-i\, \operatorname{CPV} \int_{\Gamma_-}\Theta = 2I_{\rm dual,CPV}. \tag{7.5} Equivalently, I_{\rm dual,CPV} = -\frac i2 \operatorname{CPV} \int_{\Gamma_-}\Theta. \tag{7.6} Equations (7.4) and (7.6) are the completed DBP Landen--Trace reductions.$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0722 · Completed primary channel period formula** — $\int_{\Gamma_+}\Theta = 2I_{\rm primary}+4\pi. \tag{7.3} Equivalently, I_{\rm primary} = \frac12\int_{\Gamma_+}\Theta-2\pi. \tag{7.4}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0723 · Correct Theorem Spine** — $$The primary DBP total-curvature constant is a third-kind curvature period \quad associated with the minimal non-CM DBP curve E_128. \quad Its complete elliptic-integral expression is naturally written on the \quad Legendre curve E_lambda with j = 10976. \quad The curves E_lambda and E_128 are 2-isogenous. \quad The Galois conjugation \sqrt{2}\to -\sqrt{2} sends \lambda \to  1-\lambda, \quad which swaps the complementary Legendre period presentation. \quad The dual Galois-conjugate DBP constant is a Cauchy-principal-value \quad third-kind period on E_lambda. \quad Its imaginary branch ambiguity is exactly controlled by a DBP-weighted \quad residue equal to 4. \quad Therefore each one-sided continuation differs from the CPV value by \quad ±4 \cdot \pi \cdot i, and the two one-sided continuations differ by 8 \cdot \pi \cdot i. \quad The primary and dual constants are not the ordinary first-kind period \quad lattice generators.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0812 · Degree-two isogenies to E_128** — Status: Closed (Landen--Trace v1.1).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0957 · Dual cancellation to smooth g_-** — Status: Closed (Native route theorem v1.0).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0725 · Dual CPV anti-period 0, one-sided ±4πi** — Status: Closed (Landen--Trace v1.1).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0958 · Dual exact zero-CPV polar subtraction** — Status: Closed (Native route theorem v1.0).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0727 · Dual trace path 1 to -infinity and sheet** — Status: Closed (Landen--Trace v1.1).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0817 · E_lambda is 2-isogenous to E_128** — E_lambda is 2-isogenous to E_128..
Tag: "CERTIFIED"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0755 · Exact rational trace identity** — $F_\epsilon(u)+F_\epsilon(b/u) = -4+\frac{40}{X+7} = -4\frac{X-3}{X+7}. \tag{3.7}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0996 · Exact value of Res_bare** — $$Res_bare = \quad -2^{1/4} \cdot (3 + 2 \cdot \sqrt{2})$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0194 · Exact value of Res_DBP** — $Res_DBP = 4$
Tag: "CERTIFIED"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1005 · Explicit specialized trace pushforwards** — $(\phi_+)_*\omega_+=\Theta, \qquad (\phi_-)_*\omega_-=-i\Theta. \tag{3.4}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1013 · Factorization of G_epsilon minus ell_epsilon^2 u^2** — $G_\epsilon(u)-\ell_\epsilon^2u^2 = u(u-u_{0,\epsilon})(u-u_{1,\epsilon}). \tag{5.11}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0826 · Galois conjugation sends lambda to 1-lambda** — $$[CERTIFIED] \quad Galois conjugation \sqrt{2}\to -\sqrt{2} sends \lambda \to  1-\lambda.$$
Tag: "CERTIFIED"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1071 · Jump between one-sided continuations** — $$upper - lower = \quad 8 \cdot \pi \cdot i$$
Tag: "CERTIFIED"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0835 · Lattice completion refuted as stated** — $"lattice completion" REFUTED as stated, third-kind module version OPEN (Stage 2: bilinears through the isogeny).$
Tag: "REFUTED as stated"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1107 · Lower analytic continuation** — $$lower continuation = \quad I_dual_CPV - 4 \cdot \pi \cdot i$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1149 · P * Res_bare = 4 (derivation)** — $$P \cdot Res_bare \quad = \quad [-2^{7/4} \cdot (3 - 2 \cdot \sqrt{2})] \cdot [-2^{1/4} \cdot (3 + 2 \cdot \sqrt{2})] \quad P \cdot Res_bare = 2^2 \quad P \cdot Res_bare = 4$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0741 · Pole point is non-torsion** — Status: Closed (Landen--Trace v1.1).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1163 · Positive radicands and safe denominators** — Status: Closed conservatively (Build spec §7).
Tag: "Closed conservatively"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0742 · Primary anti-period -4π** — Status: Closed (Landen--Trace v1.1).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1173 · Primary compactification to smooth g_+** — Status: Closed (Native route theorem v1.0).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0744 · Primary trace path 1 to +infinity** — Status: Closed (Landen--Trace v1.1).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1519 · Principal anti pole divisor** — $Corollary 5.2 -- Principal anti pole divisor. The pole-residue divisor of \alpha_\epsilon is the divisor of f_\epsilon. Hence it is principal. This is why non-torsion of the descended pole P=(-7,20i) does not obstruct reduction of the anti differential: the trace and anti sectors are different. Indeed, the trace of \alpha_\epsilon is zero.$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0745 · Refuted period-lattice-completion claim** — $$The primary and dual constants complete the period lattice. \quad That claim is refuted as stated, because it confuses third-kind curvature periods with first-kind period-lattice generators.$$
Tag: "REFUTED"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1202 · Residue list by sheet convention** — $$The residues cancel pairwise. Depending on sheet convention, the residue list is one of: \quad +4, -4, +4, -4 \quad or: \quad +4, -4, -4, +4$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0569 · Residue theorem explains the imaginary artifact** — $$The imaginary artifact is not numerical drift. \quad It is the residue theorem applied to a third-kind pole whose \quad DBP-weighted residue is exactly 4.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0746 · Source pole and residue for -iΘ** — Status: Closed (Landen--Trace v1.1).
Tag: "Closed"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1224 · Stage-1 residue theorem (P·Res=4)** — $Stage-1 residue theorem PROVEN (P·Res = 4; offsets ±4πi/8πi; minpoly machine proof)$
Tag: "PROVEN"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1235 · Sum of residues vanishes / pairwise opposite residues** — $$sum of all residues = 0 \quad and: \quad each pole pair over the same x-value has opposite residues.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0747 · Theorem 6.2 -- Dual anti-period** — $In the dual channel, f_- = \frac{y+2tu}{y-2tu}. The real path crosses the simple zero corresponding to the third-kind pole. The real principal value is the endpoint difference of \log|f_-|: \log|1|-\log|-1|=0. Hence \operatorname{CPV} \left( I_{\rm dual}-I_{\rm dual}^T \right) = 0. \tag{6.5} Equivalently, I_{\rm dual}^{T,\rm CPV} = I_{\rm dual,CPV}. \tag{6.6}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0856 · Third-kind vs first-kind periods (correct statement)** — $$The primary and dual DBP constants are third-kind curvature periods on the \quad Legendre 2-isogenous model E_lambda. \quad They are not the fundamental holomorphic period lattice generators.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0749 · Total Gaussian curvature is a genuine non-CM elliptic period, j=128 (CALC-23)** — $Total curvature of the DBP constraint surface D^2+DS+P^2=3: the bordered-Hessian determinant evaluates to 4(D^2+DS+P^2), hence identically 12 on the surface, giving K_G = -12/|grad F|^4 everywhere. Value: integral integral_S K_G dA = -5.010490702660418769050021160526777648057... = (-1.594888725...) \cdot \pi, confirmed to 60 digits by three mutually independent routes. Reduction chain: total curvature = signed area of the Gauss image = -2 \cdot total geodesic curvature of the asymptotic-cone Gauss curve, collapsing to -4 \cdot integral_0^1 w dw / \sqrt{w(1-w)(1+w^2)}. Elliptic structure: lives on y^2 = w(1-w)(1+w^2), branch points {0,1,i,-i}, cross-ratio -i, j-invariant = 128 (exact), NOT among the 13 class-number-1 CM j-values, definitively non-CM. Closed form: integral integral_S K_G dA = -2^{7/4} \cdot [ (3+2sqrt2) \cdot \Pi((4-3sqrt2)/8; (2-sqrt2)/4) - (2+2sqrt2) \cdot K((2-sqrt2)/4) ].$
Tag: "computer-verified to 61 digits; derivation proven link-by-link"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0671 · Unsupported claim: dual constant as physical forbidden-region curvature** — $$[UNSUPPORTED / DO NOT CLAIM] \quad The dual constant has not been shown to equal curvature over a physical \quad or classically forbidden DBP integration cycle. \quad Certified meaning currently available: \quad The dual constant is the Galois-conjugate / complementary-Legendre \quad principal-value third-kind period on the 2-isogenous Legendre model. \quad No physical change-of-variables from the DBP surface to a shadow-domain cycle has been proven.$$
Tag: "UNSUPPORTED / DO NOT CLAIM"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1274 · Upper analytic continuation** — $$upper continuation = \quad I_dual_CPV + 4 \cdot \pi \cdot i$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0673 · V.1 — j=128 is non-CM, hence no Chowla–Selberg evaluation** — $j=128 is rational and not among the 13 class-number-1 CM values ⟹ **provably non-CM** ⟹ no Chowla–Selberg Γ-evaluation; provably not π·algebraic, not Γ(1/3), not Γ(1/4). The `DS` shear is exactly what breaks the algebraic·π cleanliness. `[computer-verified to 60–61 digits; reduction proven link-by-link]`. CALC-23 · **[CONTAINER]** (constant also in **[EVAL]** `constant_hunt/dbp_total_curvature.py`).$
Tag: "[computer-verified to 60–61 digits; reduction proven link-by-link]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0676 · V.2 — j(s) monotonicity and CM/non-CM landmarks** — $`j(s)` monotone on (0,∞): `dj/ds = 128(3s²−1)²(9s²+1)/[s³(s²+1)³] ≥ 0` ⟹ unique s per j<1728. Γ(1/3)@`s=1/√3`, keystone non-CM `j=128`@`s=1`, Γ(1/4)@`s→∞`. `[proven]`$
Tag: "[proven]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0677 · V.2 — true carrier invariant σ = tan(2θ)** — $The true carrier invariant is `σ = 2h/(λ−b) = tan(2θ)` (mixing angle of the coupled block), NOT coupling magnitude. Full carrier is a conformal invariant of the whole asymptotic cone (2-parameter): the spectator P-self `G` enters and is the sole knob breaking the Γ(1/4) ceiling. `[proven / computer-verified]`. CALC-24 E.3–E.4.$
Tag: "[proven / computer-verified]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

### Definitions and notation

**U-1753 · Auxiliary roots u0, u1 and value z0** — $u_{0,\epsilon}=\frac{d_\epsilon}{n_\epsilon}, \qquad u_{1,\epsilon}=\frac b{u_{0,\epsilon}}. \tag{5.1} z_{0,\epsilon} = u_{0,\epsilon}+a_\epsilon+\frac b{u_{0,\epsilon}} = -4\epsilon s. \tag{5.2}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0090 · Complementary-interval quantities bar m_epsilon, c_epsilon and identity** — $\bar m_\epsilon=1-m_\epsilon, \qquad c_\epsilon=\frac{m_\epsilon}{m_\epsilon-n_\epsilon}. \tag{4.5} For the DBP parameters, \frac{d_\epsilon}{m_\epsilon-n_\epsilon} = \bar m_\epsilon. \tag{4.6}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0719 · Complete elliptic integrals K(m) and Pi(n;m)** — $K(m)= \int_0^1 \frac{dr}{\sqrt{(1-r^2)(1-mr^2)}}, \qquad \Pi(n;m)= \int_0^1 \frac{dr} {(1-nr^2)\sqrt{(1-r^2)(1-mr^2)}}. \tag{1.5}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0924 · Constant d_epsilon and F_epsilon in u-coordinate** — $d_\epsilon=m_\epsilon(1-n_\epsilon) = \frac{1+\epsilon s}{16}. In the u-coordinate, F_\epsilon(u) = A_\epsilon \frac{m_\epsilon}{d_\epsilon-n_\epsilon u} -B_\epsilon. \tag{3.6}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0097 · Constants ell_epsilon and R_epsilon with channel values** — $\ell_\epsilon = -\frac{2it}{\iota_\epsilon}, \qquad R_\epsilon = \frac{4i}{\iota_\epsilon}. \tag{5.3} Thus \ell_+=-2it, \qquad R_+=4i, \tag{5.4} \ell_-=-2t, \qquad R_-=4. \tag{5.5}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0724 · DBP complete-integral values I_epsilon** — $I_\epsilon = -t^7 \left[ A_\epsilon\Pi(n_\epsilon;m_\epsilon) -B_\epsilon K(m_\epsilon) \right], \tag{1.6} with I_- interpreted as a Cauchy principal value on the real path.$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0147 · DBP parameters m_epsilon, n_epsilon, A_epsilon, B_epsilon** — $m_\epsilon=\frac{2-\epsilon s}{4}, \qquad n_\epsilon=\frac{4-3\epsilon s}{8}, \tag{1.1} ... A_\epsilon=3+2\epsilon s, \qquad B_\epsilon=2+2\epsilon s. \tag{1.2}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0949 · Deprecated stale-tail value (do not use)** — $$Do **not** use the older stale tail: \quad I_dual_CPV_old = \quad -3.98800108597455809771976225753908737969413141367660$$
Tag: "NOT ADMISSIBLE FOR CERTIFICATION"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0165 · E_128 (minimal DBP curve)** — $$E_128: \quad y^2 = w \cdot (1 - w) \cdot (1 + w^2) \quad Equivalently, in minimal Weierstrass form: \quad Y^2 = X^3 - X^2 + X - 1$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0728 · E_lambda (Legendre curve)** — $$E_lambda: \quad y^2 = (1 - x^2) \cdot (1 - \lambda \cdot x^2) \quad or equivalently: \quad Y^2 = X \cdot (1 - X) \cdot (1 - \lambda \cdot X)$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1030 · Function F_epsilon(x)** — $F_\epsilon(x) = A_\epsilon \frac{m_\epsilon}{m_\epsilon-n_\epsilon x} -B_\epsilon, \tag{1.9}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1043 · Genus-1 curve C_epsilon** — $C_\epsilon: \qquad y^2=x(x-1)(x-m_\epsilon). \tag{1.7}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0315 · I_primary (total Gaussian-curvature integral)** — $I_primary = double_integral_S K_G dA$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0729 · Im(omega_2) (period control)** — $$Im(omega_2) = \quad -2^{3/4} \cdot K(k_dual^2)$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0831 · Isogenous coordinates z, v** — $z=u+a_\epsilon+\frac bu, \qquad v=y\left(1-\frac b{u^2}\right). \tag{2.4}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1077 · k^2 (primary parameter)** — $k^2 = (2 - \sqrt{2}) / 4$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1078 · k_dual^2** — $k_dual^2 = (2 + \sqrt{2}) / 4$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1087 · lambda** — $\lambda = (2 - \sqrt{2}) / 4$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1089 · lambda_dual** — $lambda_dual = (2 + \sqrt{2}) / 4$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0732 · Load-bearing correction: E_128 vs E_lambda** — $$All period-lattice claims must specify which curve they refer to: \quad - E_128: the minimal DBP j = 128 curve. \quad - E_lambda: the Legendre j = 10976 curve on which K/Pi are naturally written. \quad The two are 2-isogenous, not identical.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1113 · n (primary parameter)** — $n = (4 - 3 \cdot \sqrt{2}) / 8$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1117 · n_dual** — $n_dual = (4 + 3 \cdot \sqrt{2}) / 8$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0734 · omega_1 (period control)** — $$omega_1 = \quad 2^{7/4} \cdot K(k^2)$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1141 · omega_bare (bare third-kind differential)** — $$omega_bare = \quad dx / ((1 - n \cdot x^2) \cdot y)$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0459 · omega_DBP (DBP-weighted differential)** — $$omega_DBP = \quad P \cdot omega_bare$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1186 · Rational function f_epsilon** — $f_\epsilon = \frac{y-\ell_\epsilon u} {y+\ell_\epsilon u}. \tag{5.7}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1201 · Res_bare** — $$Res_bare = \quad Res_{x=x0}(omega_bare)$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0568 · Res_DBP (DBP-weighted residue)** — $$Res_DBP = \quad P \cdot Res_bare$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1203 · Residue-theorem setup: s, n, m, P, x0** — $$s = \sqrt{2} \quad n = n_dual = (4 + 3 \cdot s)/8 \quad m = k_dual^2 = (2 + s)/4 \quad P = -2^{7/4} \cdot (3 - 2 \cdot s) \quad x0 = 1 / \sqrt{n}$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1219 · Sign choice iota_epsilon** — $\iota_\epsilon^2=\epsilon, \qquad \iota_+=1, \qquad \iota_-=i. \tag{2.6}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1238 · Target of the native evaluator** — $Build a certified native integral executor whose floating readings carry exact roundoff accounts, whose mathematical truncation error has an explicit proof, and whose first value bracket is formed only at the terminal cut.$
Tag: (none recorded)
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1261 · Trace differential Theta on E_128** — $\Theta = 8\frac{X-3}{X+7}\frac{dX}{Y}. \tag{3.1}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1262 · Trace-image paths Gamma_epsilon and their directions** — $\Gamma_\epsilon=\phi_\epsilon(\gamma_\epsilon). Then \Gamma_+: \quad X=1\longrightarrow+\infty, \Gamma_-: \quad X=1\longrightarrow-\infty. \tag{7.1}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1284 · Weierstrass-model coordinates u, a_epsilon, b** — $u=x-m_\epsilon, \qquad a_\epsilon=2m_\epsilon-1=-\frac{\epsilon s}{2}, \qquad b=m_\epsilon(m_\epsilon-1)=-\frac18. \tag{2.1}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

### Formulas, constructions, examples, worked results

**U-0881 · Alternate closed form of the anti-invariant coefficient** — $F_\epsilon(u)-F_\epsilon(b/u) = -\frac{A_\epsilon m_\epsilon}{d_\epsilon} \frac{u^2-b} {(u-u_{0,\epsilon})(u-u_{1,\epsilon})}. \tag{5.9}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0885 · Arbitrary rational differential reduction (open front)** — Status: v1 differential is fixed and already reduced.
Tag: "open, v1 differential is fixed and already reduced"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0714 · Arithmetic track j=128 non-CM result summary** — $$j = 128 exactly \quad non-CM elliptic period \quad three independent numerical routes to 60 digits \quad closed form in elliptic integrals \quad j(s) monotone coupling landscape$$
Tag: "`j = 128` is rational, non-CM, not a class-number-1 CM value, and not reducible to the usual clean `π`, `Γ(1/3)`, or `Γ(1/4)` forms"
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0046 · Carrier invariant is tan(2*theta), not coupling magnitude (CALC-24 Part E.3)** — $\sigma = 2h/(\lambda-b) = tan(2 \cdot \theta), with j(M) = j_formula(\sigma) [proven, symbolic]. \sigma = off-diagonal over diagonal-difference of the coupled block = tangent of its principal-axis rotation angle. A pre-registered alternative \sigma^2=4(h^2-\lambda \cdot b)/\lambda^2 was tested and falsified. A fault perturbing only the S self-term b lands exactly on CM walls: b=1-sqrt3 \to  j=0 (\Gamma(1/3) floor); b=1-3 \cdot sqrt7 \to  j=-3375 (d=-7). Blind spot: (h=1/2,b=0), (h=1,b=-1), (h=1/4,b=1/2) are three distinct forms, all \sigma=1, all j=128.$
Tag: "proven (symbolic identity) / computer-verified (fault-injection wall-landings, aliasing triple)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0910 · Certification gate: two-route agreement** — $abs(CPV_route_A - CPV_route_B) < 1e-130$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0911 · Certified 220-digit CPV pin and origin-PDF error** — $certified 220-digit CPV pin (two-route to 1e−136; originating PDF's tail wrong from digit 40)$
Tag: "CLOSED OFF"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0912 · Certified CPV value I_dual_CPV** — $$I_dual_CPV = \quad -3.988001085974558097719762257539087379694121855552360291...$$
Tag: "CERTIFIED by regular evaluation routes"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0913 · Certified numerical value of I_primary** — $$I_primary = \quad -5.01049070266041876905002116052677764805699485672160...$$
Tag: "CERTIFIED / STANDING RESULT"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0716 · Closed form for I_primary** — $$I_primary = \quad -2^{7/4} \cdot [ \quad (3 + 2 \cdot \sqrt{2}) \cdot \Pi(n ; k^2) \quad - (2 + 2 \cdot \sqrt{2}) \cdot K(k^2) \quad ]$$
Tag: "CERTIFIED / STANDING RESULT"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0920 · Complete h=2 CM walls in the operational band (CALC-24 Part E.2)** — $Complete h=2 band list, nearest-keystone first: d=-32 (s=1.1479222), d=-403 (s=0.8423555), d=-91 (s=1.3228862), d=-15 (s=1.6613241), d=-187 (s=1.9899749), d=-35 (s=2.6311057), d=-99 (s=4.5032540). Count stable across |D|\le 2000,4000,8000 => complete. Bracket: d=-403 (s~0.842) < keystone (s=1) < d=-32 (s~1.148): the keystone sits in an open h=2-clean gap.$
Tag: "proven: rung cubic + monotone uniqueness, H_{-32} exact; computer-verified: kleinj at reduced CM forms to 50-60 digits, completeness scan |D|<=8000"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0947 · Delta(E_128)** — $\Delta(E_128) = -256 = -2^8$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0813 · Differential relation dX/Y under the isogeny** — $\frac{dX}{Y} = \frac{\iota_\epsilon}{t}\frac{du}{y}. \tag{3.5}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0815 · Dual (Galois conjugate, CPV) constant** — **Dual** (Galois conjugate, CPV): obtained by \(\sqrt{2}\mapsto-\sqrt{2}\); \(I_{\rm dual,CPV}\approx -3.98800108597455809772\ldots\) Residue of the DBP-weighted third-kind differential = exactly 4; one-sided jumps \(\pm 4\pi i\).  Status of dual as physical ambient light: **unsupported** until a cycle is exhibited.
Tag: "unsupported until a cycle is exhibited"
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-0726 · Dual formal expression I_dual** — $$I_dual = \quad -2^{7/4} \cdot [ \quad (3 - 2 \cdot \sqrt{2}) \cdot \Pi(n_dual ; k_dual^2) \quad - (2 - 2 \cdot \sqrt{2}) \cdot K(k_dual^2) \quad ]$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0971 · Endpoint values of f_epsilon on the upper path** — $f_\epsilon(-m_\epsilon,0)=-1, \qquad \lim_{u\to0^-}f_\epsilon(u,y)=1. \tag{6.1}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0991 · Exact anti-invariant rational coefficient** — $F_\epsilon(u)-F_\epsilon(b/u) = A_\epsilon m_\epsilon n_\epsilon \frac{u-b/u} {(d_\epsilon-n_\epsilon u) (d_\epsilon-n_\epsilon b/u)}. \tag{4.2}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0992 · Exact Certification Gates G1-G9** — $$G1. Bare residue exactness: \quad Res_bare == -2^{1/4} \cdot (3 + 2 \cdot \sqrt{2}) \quad G2. Weighted residue exactness: \quad P \cdot Res_bare == 4 \quad G3. Branch jump: \quad one-sided continuation - CPV == ±4 \cdot \pi \cdot i \quad upper - lower == 8 \cdot \pi \cdot i \quad G4. Two-route CPV certification: \quad CPV_contour == CPV_interchange \quad to at least 1e-130 \quad G5. Certified decimal pin: \quad I_dual_CPV matches the stored certified pin ending \quad ...9694121855552360291 \quad G6. Legendre invariant: \quad \lambda \cdot (1 - \lambda) == 1/8 \quad G7. Legendre j: \quad j(\lambda) == 10976 \quad G8. Isogeny: \quad Phi_2(128, 10976) == 0 \quad G9. Period controls: \quad omega_1 == 2^{7/4} \cdot K(k^2) \quad Im(omega_2) == -2^{3/4} \cdot K(k_dual^2)$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0185 · Exact CM ladder for class number 1 (CALC-24 Part E)** — $Each class-number-1 CM j-value J pins a coupling strength via the rung equation (1728-J)u^3 - (1728+2J)u^2 + (576-J)u - 64 = 0 in u=s^2, taking the unique real root in (0,1/3). Full h=1 ladder ordered by increasing s: d=-163 (s~1.56e-8) ... d=-7 (s=1/(3 \cdot sqrt7), the only exact closed-form rung, u=1/63) ... d=-3 (s=1/sqrt3, \Gamma(1/3) floor, triple contact). The operational band s in (1/sqrt3, \infty) (containing the keystone s=1) has no class-number-1 CM walls.$
Tag: "proven: rung equation + monotone uniqueness; computer-verified: roots to 50 digits"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0993 · Exact identities for ell_epsilon and R_epsilon** — $\ell_\epsilon^2=z_{0,\epsilon}, \qquad R_\epsilon\ell_\epsilon = \frac{t^7A_\epsilon m_\epsilon}{2d_\epsilon} \tag{5.6} are exact.$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0995 · Exact parameter relations** — $m_++m_-=1, \qquad m_+m_-=\frac18, \qquad n_++n_-=1, \tag{1.3}$
Tag: "exact"
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0818 · Explicit composite degree-two isogeny phi_epsilon** — $\phi_\epsilon(u,y) = \left( 1+\epsilon s \left(u+a_\epsilon+\frac bu\right), \ \iota_\epsilon t^3y \left(1-\frac b{u^2}\right) \right). \tag{2.9}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1003 · Explicit d log f_epsilon differential** — $d\log f_\epsilon = \ell_\epsilon \frac{u^2-b} {y(u-u_{0,\epsilon})(u-u_{1,\epsilon})} \,du. \tag{5.12}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1012 · F_epsilon(b/u) under the complementary substitution** — $Under u=m_\epsilon(r^2-1), F_\epsilon(b/u) = A_\epsilon c_\epsilon \frac{1-r^2}{1-\bar m_\epsilon r^2} -B_\epsilon. \tag{4.7}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1025 · Four simple poles on the curve** — $$Thus there are four simple poles on the curve: \quad (+x0, +y0) \quad (+x0, -y0) \quad (-x0, +y0) \quad (-x0, -y0)$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0825 · Galois automorphism sqrt(2) -> -sqrt(2)** — $$Apply the Galois automorphism: \quad \sqrt{2} \to  -\sqrt{2} \quad This sends: \quad k^2 \to  k_dual^2 \quad n \to  n_dual$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1035 · General algebraic number fields (open front)** — Status: v1 needs only (\mathbb Q(\sqrt2)) plus (i) in source records.
Tag: "open, v1 needs only Q(sqrt2) plus i in source records"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0274 · General Arb successor claim (open front)** — Status: requires breadth, not just the two DBP targets.
Tag: "open, requires breadth, not just the two DBP targets"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1066 · j(E_128) = 128** — $j(E_128) = 128$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1067 · j(E_lambda) = 10976** — $j(E_lambda) = 10976$
Tag: "CERTIFIED"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0351 · j-invariant as a function of coupling shear s (CALC-24 Part A)** — $j(s) = (1728 s^6 - 1728 s^4 + 576 s^2 - 64) / (s^6 + 2 s^4 + s^2). The landscape (j monotone increasing on (0,\infty), from -\infty to 1728: dj/ds = 128(3s^2-1)^2(9s^2+1)/[s^3(s^2+1)^3] \ge  0. s\to 0: degenerate, isotropic limit, rational \cdot \pi. s=1/sqrt3: j=0, equianharmonic, CM Z[\omega] \to  \Gamma(1/3). s=1: j=128, non-CM (keystone). s\to \infty: j=1728, lemniscatic, CM Z[i] \to  \Gamma(1/4).$
Tag: "proven from branch points; computer-verified"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1069 · j-invariants and modular polynomial vanishing** — $j(C_\epsilon)=10976, \qquad j(E_{128})=128, \qquad \Phi_2(128,10976)=0. \tag{2.10}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1070 · j=128 aliasing triple resolved by branch configuration** — $j = 128 aliasing triple resolved by branch configuration$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-1079 · k_dual^2 = 1 - k^2** — $k_dual^2 = 1 - k^2$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1088 · lambda*(1-lambda) = 1/8** — $\lambda \cdot (1 - \lambda) = 1/8$
Tag: "CERTIFIED"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1090 · lambda_dual = 1 - lambda** — $lambda_dual = 1 - \lambda$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0731 · legendre_native.py and E_ATOM_DERIVATION.md** — Reusable as a derivation/prototype for the (K,E) connection and bilinear pinning. They are not required by the direct (Θ) execution route and must not be imported by the production evaluator.
Tag: "Reusable"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1109 · Map to E_128 coordinates and target curve** — $X=1+\epsilon sz, \qquad Y=\iota_\epsilon t^3v \tag{2.7} maps the quotient to E_{128}: \qquad Y^2=X^3-X^2+X-1. \tag{2.8}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1111 · Master decomposition of omega_epsilon (0.1)** — $\omega_\epsilon = \frac12\phi_\epsilon^* \left(\iota_\epsilon^{-1}\Theta\right) + \frac12R_\epsilon\,d\log f_\epsilon.$
Tag: "corrected result"
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1118 · n_dual = 1 - n** — $n_dual = 1 - n$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1119 · n_dual > 1** — $n_dual > 1$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1120 · n_epsilon in terms of m_epsilon and sign statement** — $n_\epsilon = -\frac{m_\epsilon^2}{1-2m_\epsilon}. \tag{1.4} In particular, n_+<0, \qquad n_->1.$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0733 · No low-height PSLQ relation among period controls** — $$[SUPPORTED / NOT PROVEN BY PSLQ] \quad No low-height PSLQ relation places the primary or dual constants in the \quad span of the first-kind / second-kind period controls. \quad A negative PSLQ result is evidence, not proof.$$
Tag: "SUPPORTED / NOT PROVEN BY PSLQ"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1123 · Norm-law / swap-correspondence line** — $Norm-law / swap-correspondence line | STRUCTURAL, proof target open | Low for the engine; high as arithmetic | Pure-math track — do not let its momentum set engine priorities$
Tag: "STRUCTURAL, proof target open"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-0460 · One-sided offset from CPV** — $$one-sided offset from CPV = \quad ± i \cdot \pi \cdot Res_DBP \quad one-sided offset from CPV = \quad ± 4 \cdot \pi \cdot i$$
Tag: "CERTIFIED"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1145 · Order-two point T_epsilon and translation formula** — $The point T_\epsilon=(0,0) has order two, and translation by it is T_\epsilon(u,y) = \left( \frac bu, -\frac{b}{u^2}y \right). \tag{2.3}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1151 · Parametrization of C_epsilon by r** — $x=m_\epsilon r^2, \qquad y=m_\epsilon r \sqrt{(1-r^2)(1-m_\epsilon r^2)}, \tag{1.8}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0500 · Part VI — p=2 reduction↔representation bridge** — $keystone period curve has bad reduction only at 2; the invariant theory walls (V₄ collision, ℤ/2 phantom, Campaign-H char≠2) also live at 2. Non-numerological version: does bad-reduction support of the s-family period curves stay inside the characteristic walls for ALL s (CALC-24 landscape, j(s) exact)? **Kill:** support scatters with the primes of j(s) — the prior. **Survive:** first sighting of a reduction-type ↔ representation-collision correspondence. Test = s-family minimal-discriminant sweep; parked (transcendence arm; flip_cartography holds priority).$
Tag: "[OBSERVED — one data point, PROPOSED frontier]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-1154 · Path integral of omega_epsilon equals I_epsilon** — $If \gamma_\epsilon is the upper real path x:0\to m_\epsilon, then \int_{\gamma_\epsilon}\omega_\epsilon=I_\epsilon. \tag{1.11}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1155 · Pathfinder integration (open front)** — Status: planning can consume this evaluator later.
Tag: "open, planning can consume this evaluator later"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0843 · Period identities and isogeny (j=10976 / j=128)** — $period identities ω₁ = 2^{7/4}K(k²) / Im ω₂ = −2^{3/4}K(k′²), λ(1−λ) = 1/8 ⟹ j = 10976 Legendre curve, 2-isogenous to j = 128 (Φ₂ = 0), duality = period swap$
Tag: "period identities"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0735 · periods.py: branch-jump records** — branch-jump records
Tag: "reusable"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0736 · periods.py: exact K/Π normal forms** — exact (K/Π) normal forms
Tag: "reusable"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0737 · periods.py: exact rational third-kind residue ledgers** — exact rational third-kind residue ledgers
Tag: "reusable"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0738 · periods.py: exact route comparison** — exact route comparison
Tag: "reusable"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0739 · periods.py: explicit gap reporting** — explicit gap reporting
Tag: "reusable"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0740 · periods.py: formal Legendre quartic records** — formal Legendre quartic records
Tag: "reusable"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1159 · Phi_2(128, 10976) = 0** — $Phi_2(128, 10976) = 0$
Tag: "CERTIFIED"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1161 · Pole locations on affine x-line** — $$x = +1/\sqrt{n} \quad x = -1/\sqrt{n}$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0519 · Primary constant matches j=128 standing result** — $$[CERTIFIED] \quad Primary DBP total-curvature constant matches the j = 128 standing result.$$
Tag: "CERTIFIED"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0743 · Primary dual constant (physical total curvature)** — **Primary** (physical total curvature): \[ I_{\rm primary} = -2^{7/4} \Bigl[ (3+2\sqrt{2})\,\Pi(n;k^2) - (2+2\sqrt{2})\,K(k^2) \Bigr], \] with \(k^2=(2-\sqrt{2})/4\), \(n=(4-3\sqrt{2})/8\). Numerical pin \(\approx -5.01049070266041876905\ldots\)
Tag: (none recorded)
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-1189 · Reduction orders of the trace pole and non-torsion argument** — $Exact good reductions give: \operatorname{ord}_{\mathbb F_{13}}(\bar P)=4, \qquad \operatorname{ord}_{\mathbb F_{29}}(\bar P)=6. If P had finite order N, good reduction would force both N=4\cdot13^a \qquad\text{and}\qquad N=6\cdot29^b, which is impossible. Therefore the pole divisor of \Theta is non-torsion.$
Tag: "exact"
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1541 · Route A (regularized third-kind evaluation)** — $$Route A: \quad interchange / regularized third-kind form using \quad \Pi(2 \cdot \sqrt{2} - 2 ; k_dual^2)$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1542 · Route B (contour/indentation evaluation)** — $$Route B: \quad explicit contour or indentation computation$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1708 · safe algebraic statement on the third-kind differential residue** — $The safe algebraic statement is narrower: for the explicitly defined third-kind differential on the specified curve, the weighted residue is four and the two oriented indentations differ from the principal value by $\pm4\pi i$, hence from one another by $8\pi i$. Its interpretation in the original DBP realization requires the missing differential and cycle derivation.$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1211 · Scalar primary--dual relation (open front)** — Status: not implied by the trace theorem.
Tag: "open, not implied by the trace theorem"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0853 · Self-glue monodromy cubic j-invariant j(S) (CALC-24 Part C)** — $The self-glue cubic fixture F = D^3+DS+P^2-3 is itself an elliptic fibration: y^2 = x^3 + S x + 3 (x=D, y=P). Hence j(S) = 6912 S^3 / (4 S^3 + 243). S=0: j=0, equianharmonic, CM Z[\omega] \to  \Gamma(1/3), real period = \Gamma(1/3)^3 \cdot (3/2)^{1/3} / \pi. S=1: j=6912/247, non-CM. S\to \infty: j=1728, lemniscatic \to  \Gamma(1/4). S=0 is the framework's own \omega self-glue degeneration.$
Tag: "proven from the y^2=x^3+ax+b j-formula; computer-verified: (period*pi/Gamma(1/3)^3)^3 = 3/2 exact"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1227 · Standing numerical pin for I_primary^T** — $With the standing numerical pin, I_{\rm primary}^T \approx 7.55587991169875418480055237259123388873168274077882. \tag{6.4}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0662 · Trace theorem restated as a path-integral identity** — $I_\epsilon+I_\epsilon^T = \iota_\epsilon^{-1} \int_{\Gamma_\epsilon}\Theta, \tag{7.2} with CPV in the dual channel.$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0750 · Transcendence landscape (period integrals, CM ladder, aliasing triple)** — $Transcendence landscape (period integrals, CM ladder, aliasing triple) | PROVEN / computer-verified | Near zero | Paper track; credibility by publication, not by product$
Tag: "PROVEN / computer-verified"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-1263 · Transformed curve equation for v,z** — $v^2=z^3+\epsilon s z^2+z. \tag{2.5}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0752 · Two one-sided logarithmic continuations of the dual anti-period** — $I_{\rm dual}-I_{\rm dual}^T \in \{-4\pi i,+4\pi i\}. \tag{6.7} Their difference has magnitude 8\pi i.$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0667 · Two-sided jump** — $$two-sided jump = \quad 2 \cdot \pi \cdot i \cdot Res_DBP \quad two-sided jump = \quad 8 \cdot \pi \cdot i$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0861 · Unification: two registers (curvature, monodromy) share one arithmetic skeleton (CALC-24 Part D)** — $Two independent machineries -- geometric curvature (magnitude / S4-symmetric register) and Galois monodromy (shape / S4-div-V4 register) -- map to identical arithmetic: \Gamma(1/3) at one coupling-degeneration limit, \Gamma(1/4) at the other, non-CM generic between. The CM/\Gamma walls coincide with coupling-degeneration loci, and the two registers independently agree on those loci. The arithmetic class of a DBP surface is a closed-form function of coupling, in both registers.$
Tag: "cross-validated across two disjoint lenses (curvature s-family and monodromy S-family)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0672 · V.1 Total curvature is a genuine non-CM elliptic period (j=128)** — Total curvature is a genuine non-CM elliptic period (j=128) ``` ∫∫_S K_G dA = −5.010490702660418769050021160526777648057…  (three independent routes, 60 digits)    on  y² = w(1−w)(1+w²), branch pts {0,1,±i}, cross-ratio −i, j = 128 (exact) CLOSED FORM = −2^{7/4}[(3+2√2)·Π((4−3√2)/8; (2−√2)/4) − (2+2√2)·K((2−√2)/4)] global curvature field:  K_G = −12/|∇F|⁴  (bordered-Hess det ≡ 12 on the surface) ```
Tag: "(constant certified to 60 digits; see V.1 continuation for computer-verified tag)"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0674 · V.2 The arithmetic landscape as a closed-form function of coupling** — $$The arithmetic landscape is a closed-form function of coupling \quad ``` \quad curvature register:  j(s) = (1728s⁶−1728s⁴+576s²−64)/(s⁶+2s⁴+s²) ,  s = shear \quad monodromy register:  j(S) = 6912 S³/(4S³+243) ,  S = self-glue coupling parameter \quad both:  Γ(1/3) at one coupling-degeneration limit → non-CM generic → Γ(1/4) at the other \quad ```$$
Tag: "(registers stated; sub-bullets carry individual tags)"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0675 · V.2 — CM ladder (class-number-1) and h=2 band walls** — $CM ladder (class-number-1, all in the weak band s<1/√3): `d = −7,−11,−19,−27,−43,−67,−163`; **only d=−7 has a closed form** (`s = 1/(3√7)`), every other rung is irreducible degree-3 in `u=s²`. h=2 band walls enumerated (7, nearest d=−32). `[proven + computer-verified]`. CALC-24 E, E.2 · **[CONTAINER]** (`ladder.py`, `h2_walls.py`).$
Tag: "[proven + computer-verified]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0862 · verify_dbp_landen_trace_theorem.py** — Reusable exact field/rational-function kernel and the v1.0 trace/isogeny gates.
Tag: "Reusable"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0753 · verify_dbp_landen_trace_theorem_v1_1.py** — Reusable exact anti-channel extension and endpoint normalization gates.
Tag: "Reusable"
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1283 · Weierstrass form of C_epsilon** — $C_\epsilon: \qquad y^2=u^3+a_\epsilon u^2+bu. \tag{2.2}$
Tag: (none recorded)
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
## The shelf — reusable formulas, definitions & notation

**U-0876 · Algebraic cancellation identity** (lemma) — $(3 - 2 \cdot \sqrt{2}) \cdot (3 + 2 \cdot \sqrt{2}) = 1$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0877 · Algebraic identity uG'-2G for the curve** (lemma) — $uG_\epsilon'(u)-2G_\epsilon(u) = u(u^2-b). \tag{5.10}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0881 · Alternate closed form of the anti-invariant coefficient** (formula) — $F_\epsilon(u)-F_\epsilon(b/u) = -\frac{A_\epsilon m_\epsilon}{d_\epsilon} \frac{u^2-b} {(u-u_{0,\epsilon})(u-u_{1,\epsilon})}. \tag{5.9}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0713 · Anti differential is exact logarithmic** (proposition) — Status: Closed (Landen--Trace v1.1).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0883 · Anti-invariance and vanishing trace of alpha_epsilon** (corollary) — $T_\epsilon^*\alpha_\epsilon=-\alpha_\epsilon \tag{4.3} and (\phi_\epsilon)_*\alpha_\epsilon=0. \tag{4.4} Thus \alpha_\epsilon does not descend as an ordinary meromorphic differential on the quotient.$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1753 · Auxiliary roots u0, u1 and value z0** (definition) — $u_{0,\epsilon}=\frac{d_\epsilon}{n_\epsilon}, \qquad u_{1,\epsilon}=\frac b{u_{0,\epsilon}}. \tag{5.1} z_{0,\epsilon} = u_{0,\epsilon}+a_\epsilon+\frac b{u_{0,\epsilon}} = -4\epsilon s. \tag{5.2}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0715 · a≠c elliptic-section pass: spectator P-self enters the period curve (CALC-24 Part E.4)** (theorem) — $For M=[[A,h,0],[h,b,0],[0,0,G]], the asymptotic-cone Gauss-Bonnet integrand collapses analytically to period curve y^2 = (1-C^2)(\alpha \cdot C^2+\beta \cdot C+\gamma), branch points {+1,-1, roots of \alpha \cdot C^2+\beta \cdot C+\gamma}, \alpha = A + h^2/A - G, \beta = -2h \cdot \sqrt{h^2/A-b}/\sqrt{A}, \gamma = h^2/A - b + G. The G=A slice collapses to j_formula(2h/(A-b)) exactly -- the tan(2\theta) law is the G=A cross-section. Spectator P-self G enters \alpha and \gamma: sweeping G alone at fixed keystone coupled block hits G=1/2 \to  j=1728 (\Gamma(1/4)), G=1 \to  j=128 (keystone), G=3/2 \to  j=8000 (d=-8 CM), G=2 \to  j=61714.3. Spectator self-scale is the unique knob breaking the \Gamma(1/4) ceiling: the coupled-block-only family is capped at j\le 1728; only the spectator self-scale, by driving all four branch points real, breaks past it.$
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0046 · Carrier invariant is tan(2*theta), not coupling magnitude (CALC-24 Part E.3)** (formula) — $\sigma = 2h/(\lambda-b) = tan(2 \cdot \theta), with j(M) = j_formula(\sigma) [proven, symbolic]. \sigma = off-diagonal over diagonal-difference of the coupled block = tangent of its principal-axis rotation angle. A pre-registered alternative \sigma^2=4(h^2-\lambda \cdot b)/\lambda^2 was tested and falsified. A fault perturbing only the S self-term b lands exactly on CM walls: b=1-sqrt3 \to  j=0 (\Gamma(1/3) floor); b=1-3 \cdot sqrt7 \to  j=-3375 (d=-7). Blind spot: (h=1/2,b=0), (h=1,b=-1), (h=1/4,b=1/2) are three distinct forms, all \sigma=1, all j=128.$
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0910 · Certification gate: two-route agreement** (formula) — $abs(CPV_route_A - CPV_route_B) < 1e-130$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0912 · Certified CPV value I_dual_CPV** (worked-result) — $$I_dual_CPV = \quad -3.988001085974558097719762257539087379694121855552360291...$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0913 · Certified numerical value of I_primary** (worked-result) — $$I_primary = \quad -5.01049070266041876905002116052677764805699485672160...$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0716 · Closed form for I_primary** (formula) — $$I_primary = \quad -2^{7/4} \cdot [ \quad (3 + 2 \cdot \sqrt{2}) \cdot \Pi(n ; k^2) \quad - (2 + 2 \cdot \sqrt{2}) \cdot K(k^2) \quad ]$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0717 · Common trace differential Θ** (proposition) — Status: Closed (Landen--Trace v1.1).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0718 · Complementary DBP parameters and involution** (proposition) — Status: Closed (Landen--Trace v1.1).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0090 · Complementary-interval quantities bar m_epsilon, c_epsilon and identity** (definition) — $\bar m_\epsilon=1-m_\epsilon, \qquad c_\epsilon=\frac{m_\epsilon}{m_\epsilon-n_\epsilon}. \tag{4.5} For the DBP parameters, \frac{d_\epsilon}{m_\epsilon-n_\epsilon} = \bar m_\epsilon. \tag{4.6}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0719 · Complete elliptic integrals K(m) and Pi(n;m)** (definition) — $K(m)= \int_0^1 \frac{dr}{\sqrt{(1-r^2)(1-mr^2)}}, \qquad \Pi(n;m)= \int_0^1 \frac{dr} {(1-nr^2)\sqrt{(1-r^2)(1-mr^2)}}. \tag{1.5}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0920 · Complete h=2 CM walls in the operational band (CALC-24 Part E.2)** (construction) — $Complete h=2 band list, nearest-keystone first: d=-32 (s=1.1479222), d=-403 (s=0.8423555), d=-91 (s=1.3228862), d=-15 (s=1.6613241), d=-187 (s=1.9899749), d=-35 (s=2.6311057), d=-99 (s=4.5032540). Count stable across |D|\le 2000,4000,8000 => complete. Bracket: d=-403 (s~0.842) < keystone (s=1) < d=-32 (s~1.148): the keystone sits in an open h=2-clean gap.$
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0720 · Complete-interval K/Pi reduction of the anti-period** (proposition) — $I_\epsilon-I_\epsilon^T = -t^7A_\epsilon \Bigg[ \Pi(n_\epsilon;m_\epsilon) -\frac{c_\epsilon}{\bar m_\epsilon}K(m_\epsilon) + \frac{c_\epsilon m_\epsilon}{\bar m_\epsilon} \Pi(\bar m_\epsilon;m_\epsilon) \Bigg]. \tag{4.8} There is no incomplete amplitude. Equation (4.8) is already a complete-period reduction.$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0721 · Completed dual CPV channel period formula** (corollary) — $-i\, \operatorname{CPV} \int_{\Gamma_-}\Theta = 2I_{\rm dual,CPV}. \tag{7.5} Equivalently, I_{\rm dual,CPV} = -\frac i2 \operatorname{CPV} \int_{\Gamma_-}\Theta. \tag{7.6} Equations (7.4) and (7.6) are the completed DBP Landen--Trace reductions.$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0722 · Completed primary channel period formula** (corollary) — $\int_{\Gamma_+}\Theta = 2I_{\rm primary}+4\pi. \tag{7.3} Equivalently, I_{\rm primary} = \frac12\int_{\Gamma_+}\Theta-2\pi. \tag{7.4}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0924 · Constant d_epsilon and F_epsilon in u-coordinate** (definition) — $d_\epsilon=m_\epsilon(1-n_\epsilon) = \frac{1+\epsilon s}{16}. In the u-coordinate, F_\epsilon(u) = A_\epsilon \frac{m_\epsilon}{d_\epsilon-n_\epsilon u} -B_\epsilon. \tag{3.6}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0097 · Constants ell_epsilon and R_epsilon with channel values** (definition) — $\ell_\epsilon = -\frac{2it}{\iota_\epsilon}, \qquad R_\epsilon = \frac{4i}{\iota_\epsilon}. \tag{5.3} Thus \ell_+=-2it, \qquad R_+=4i, \tag{5.4} \ell_-=-2t, \qquad R_-=4. \tag{5.5}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0723 · Correct Theorem Spine** (theorem) — $$The primary DBP total-curvature constant is a third-kind curvature period \quad associated with the minimal non-CM DBP curve E_128. \quad Its complete elliptic-integral expression is naturally written on the \quad Legendre curve E_lambda with j = 10976. \quad The curves E_lambda and E_128 are 2-isogenous. \quad The Galois conjugation \sqrt{2}\to -\sqrt{2} sends \lambda \to  1-\lambda, \quad which swaps the complementary Legendre period presentation. \quad The dual Galois-conjugate DBP constant is a Cauchy-principal-value \quad third-kind period on E_lambda. \quad Its imaginary branch ambiguity is exactly controlled by a DBP-weighted \quad residue equal to 4. \quad Therefore each one-sided continuation differs from the CPV value by \quad ±4 \cdot \pi \cdot i, and the two one-sided continuations differ by 8 \cdot \pi \cdot i. \quad The primary and dual constants are not the ordinary first-kind period \quad lattice generators.$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0724 · DBP complete-integral values I_epsilon** (definition) — $I_\epsilon = -t^7 \left[ A_\epsilon\Pi(n_\epsilon;m_\epsilon) -B_\epsilon K(m_\epsilon) \right], \tag{1.6} with I_- interpreted as a Cauchy principal value on the real path.$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0147 · DBP parameters m_epsilon, n_epsilon, A_epsilon, B_epsilon** (definition) — $m_\epsilon=\frac{2-\epsilon s}{4}, \qquad n_\epsilon=\frac{4-3\epsilon s}{8}, \tag{1.1} ... A_\epsilon=3+2\epsilon s, \qquad B_\epsilon=2+2\epsilon s. \tag{1.2}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0812 · Degree-two isogenies to E_128** (proposition) — Status: Closed (Landen--Trace v1.1).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0947 · Delta(E_128)** (formula) — $\Delta(E_128) = -256 = -2^8$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0813 · Differential relation dX/Y under the isogeny** (formula) — $\frac{dX}{Y} = \frac{\iota_\epsilon}{t}\frac{du}{y}. \tag{3.5}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0815 · Dual (Galois conjugate, CPV) constant** (formula) — **Dual** (Galois conjugate, CPV): obtained by \(\sqrt{2}\mapsto-\sqrt{2}\); \(I_{\rm dual,CPV}\approx -3.98800108597455809772\ldots\) Residue of the DBP-weighted third-kind differential = exactly 4; one-sided jumps \(\pm 4\pi i\).  Status of dual as physical ambient light: **unsupported** until a cycle is exhibited.
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-0957 · Dual cancellation to smooth g_-** (proposition) — Status: Closed (Native route theorem v1.0).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0725 · Dual CPV anti-period 0, one-sided ±4πi** (proposition) — Status: Closed (Landen--Trace v1.1).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0958 · Dual exact zero-CPV polar subtraction** (proposition) — Status: Closed (Native route theorem v1.0).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0726 · Dual formal expression I_dual** (formula) — $$I_dual = \quad -2^{7/4} \cdot [ \quad (3 - 2 \cdot \sqrt{2}) \cdot \Pi(n_dual ; k_dual^2) \quad - (2 - 2 \cdot \sqrt{2}) \cdot K(k_dual^2) \quad ]$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0727 · Dual trace path 1 to -infinity and sheet** (proposition) — Status: Closed (Landen--Trace v1.1).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0165 · E_128 (minimal DBP curve)** (definition) — $$E_128: \quad y^2 = w \cdot (1 - w) \cdot (1 + w^2) \quad Equivalently, in minimal Weierstrass form: \quad Y^2 = X^3 - X^2 + X - 1$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0728 · E_lambda (Legendre curve)** (definition) — $$E_lambda: \quad y^2 = (1 - x^2) \cdot (1 - \lambda \cdot x^2) \quad or equivalently: \quad Y^2 = X \cdot (1 - X) \cdot (1 - \lambda \cdot X)$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0817 · E_lambda is 2-isogenous to E_128** (proposition) — E_lambda is 2-isogenous to E_128..
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0971 · Endpoint values of f_epsilon on the upper path** (formula) — $f_\epsilon(-m_\epsilon,0)=-1, \qquad \lim_{u\to0^-}f_\epsilon(u,y)=1. \tag{6.1}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0991 · Exact anti-invariant rational coefficient** (formula) — $F_\epsilon(u)-F_\epsilon(b/u) = A_\epsilon m_\epsilon n_\epsilon \frac{u-b/u} {(d_\epsilon-n_\epsilon u) (d_\epsilon-n_\epsilon b/u)}. \tag{4.2}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0992 · Exact Certification Gates G1-G9** (construction) — $$G1. Bare residue exactness: \quad Res_bare == -2^{1/4} \cdot (3 + 2 \cdot \sqrt{2}) \quad G2. Weighted residue exactness: \quad P \cdot Res_bare == 4 \quad G3. Branch jump: \quad one-sided continuation - CPV == ±4 \cdot \pi \cdot i \quad upper - lower == 8 \cdot \pi \cdot i \quad G4. Two-route CPV certification: \quad CPV_contour == CPV_interchange \quad to at least 1e-130 \quad G5. Certified decimal pin: \quad I_dual_CPV matches the stored certified pin ending \quad ...9694121855552360291 \quad G6. Legendre invariant: \quad \lambda \cdot (1 - \lambda) == 1/8 \quad G7. Legendre j: \quad j(\lambda) == 10976 \quad G8. Isogeny: \quad Phi_2(128, 10976) == 0 \quad G9. Period controls: \quad omega_1 == 2^{7/4} \cdot K(k^2) \quad Im(omega_2) == -2^{3/4} \cdot K(k_dual^2)$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0185 · Exact CM ladder for class number 1 (CALC-24 Part E)** (construction) — $Each class-number-1 CM j-value J pins a coupling strength via the rung equation (1728-J)u^3 - (1728+2J)u^2 + (576-J)u - 64 = 0 in u=s^2, taking the unique real root in (0,1/3). Full h=1 ladder ordered by increasing s: d=-163 (s~1.56e-8) ... d=-7 (s=1/(3 \cdot sqrt7), the only exact closed-form rung, u=1/63) ... d=-3 (s=1/sqrt3, \Gamma(1/3) floor, triple contact). The operational band s in (1/sqrt3, \infty) (containing the keystone s=1) has no class-number-1 CM walls.$
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0993 · Exact identities for ell_epsilon and R_epsilon** (formula) — $\ell_\epsilon^2=z_{0,\epsilon}, \qquad R_\epsilon\ell_\epsilon = \frac{t^7A_\epsilon m_\epsilon}{2d_\epsilon} \tag{5.6} are exact.$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0995 · Exact parameter relations** (formula) — $m_++m_-=1, \qquad m_+m_-=\frac18, \qquad n_++n_-=1, \tag{1.3}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0755 · Exact rational trace identity** (lemma) — $F_\epsilon(u)+F_\epsilon(b/u) = -4+\frac{40}{X+7} = -4\frac{X-3}{X+7}. \tag{3.7}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0996 · Exact value of Res_bare** (theorem) — $$Res_bare = \quad -2^{1/4} \cdot (3 + 2 \cdot \sqrt{2})$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0194 · Exact value of Res_DBP** (theorem) — $Res_DBP = 4$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0818 · Explicit composite degree-two isogeny phi_epsilon** (construction) — $\phi_\epsilon(u,y) = \left( 1+\epsilon s \left(u+a_\epsilon+\frac bu\right), \ \iota_\epsilon t^3y \left(1-\frac b{u^2}\right) \right). \tag{2.9}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1003 · Explicit d log f_epsilon differential** (formula) — $d\log f_\epsilon = \ell_\epsilon \frac{u^2-b} {y(u-u_{0,\epsilon})(u-u_{1,\epsilon})} \,du. \tag{5.12}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1005 · Explicit specialized trace pushforwards** (corollary) — $(\phi_+)_*\omega_+=\Theta, \qquad (\phi_-)_*\omega_-=-i\Theta. \tag{3.4}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1012 · F_epsilon(b/u) under the complementary substitution** (formula) — $Under u=m_\epsilon(r^2-1), F_\epsilon(b/u) = A_\epsilon c_\epsilon \frac{1-r^2}{1-\bar m_\epsilon r^2} -B_\epsilon. \tag{4.7}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1013 · Factorization of G_epsilon minus ell_epsilon^2 u^2** (lemma) — $G_\epsilon(u)-\ell_\epsilon^2u^2 = u(u-u_{0,\epsilon})(u-u_{1,\epsilon}). \tag{5.11}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1025 · Four simple poles on the curve** (construction) — $$Thus there are four simple poles on the curve: \quad (+x0, +y0) \quad (+x0, -y0) \quad (-x0, +y0) \quad (-x0, -y0)$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1030 · Function F_epsilon(x)** (definition) — $F_\epsilon(x) = A_\epsilon \frac{m_\epsilon}{m_\epsilon-n_\epsilon x} -B_\epsilon, \tag{1.9}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0825 · Galois automorphism sqrt(2) -> -sqrt(2)** (construction) — $$Apply the Galois automorphism: \quad \sqrt{2} \to  -\sqrt{2} \quad This sends: \quad k^2 \to  k_dual^2 \quad n \to  n_dual$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0826 · Galois conjugation sends lambda to 1-lambda** (proposition) — $$[CERTIFIED] \quad Galois conjugation \sqrt{2}\to -\sqrt{2} sends \lambda \to  1-\lambda.$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1043 · Genus-1 curve C_epsilon** (definition) — $C_\epsilon: \qquad y^2=x(x-1)(x-m_\epsilon). \tag{1.7}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0315 · I_primary (total Gaussian-curvature integral)** (definition) — $I_primary = double_integral_S K_G dA$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0729 · Im(omega_2) (period control)** (definition) — $$Im(omega_2) = \quad -2^{3/4} \cdot K(k_dual^2)$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0831 · Isogenous coordinates z, v** (definition) — $z=u+a_\epsilon+\frac bu, \qquad v=y\left(1-\frac b{u^2}\right). \tag{2.4}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1066 · j(E_128) = 128** (formula) — $j(E_128) = 128$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1067 · j(E_lambda) = 10976** (formula) — $j(E_lambda) = 10976$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0351 · j-invariant as a function of coupling shear s (CALC-24 Part A)** (formula) — $j(s) = (1728 s^6 - 1728 s^4 + 576 s^2 - 64) / (s^6 + 2 s^4 + s^2). The landscape (j monotone increasing on (0,\infty), from -\infty to 1728: dj/ds = 128(3s^2-1)^2(9s^2+1)/[s^3(s^2+1)^3] \ge  0. s\to 0: degenerate, isotropic limit, rational \cdot \pi. s=1/sqrt3: j=0, equianharmonic, CM Z[\omega] \to  \Gamma(1/3). s=1: j=128, non-CM (keystone). s\to \infty: j=1728, lemniscatic, CM Z[i] \to  \Gamma(1/4).$
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1069 · j-invariants and modular polynomial vanishing** (formula) — $j(C_\epsilon)=10976, \qquad j(E_{128})=128, \qquad \Phi_2(128,10976)=0. \tag{2.10}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1071 · Jump between one-sided continuations** (corollary) — $$upper - lower = \quad 8 \cdot \pi \cdot i$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1077 · k^2 (primary parameter)** (definition) — $k^2 = (2 - \sqrt{2}) / 4$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1078 · k_dual^2** (definition) — $k_dual^2 = (2 + \sqrt{2}) / 4$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1079 · k_dual^2 = 1 - k^2** (formula) — $k_dual^2 = 1 - k^2$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1087 · lambda** (definition) — $\lambda = (2 - \sqrt{2}) / 4$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1088 · lambda*(1-lambda) = 1/8** (formula) — $\lambda \cdot (1 - \lambda) = 1/8$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1089 · lambda_dual** (definition) — $lambda_dual = (2 + \sqrt{2}) / 4$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1090 · lambda_dual = 1 - lambda** (formula) — $lambda_dual = 1 - \lambda$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0731 · legendre_native.py and E_ATOM_DERIVATION.md** (construction) — Reusable as a derivation/prototype for the (K,E) connection and bilinear pinning. They are not required by the direct (Θ) execution route and must not be imported by the production evaluator.
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0732 · Load-bearing correction: E_128 vs E_lambda** (notation) — $$All period-lattice claims must specify which curve they refer to: \quad - E_128: the minimal DBP j = 128 curve. \quad - E_lambda: the Legendre j = 10976 curve on which K/Pi are naturally written. \quad The two are 2-isogenous, not identical.$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1107 · Lower analytic continuation** (proposition) — $$lower continuation = \quad I_dual_CPV - 4 \cdot \pi \cdot i$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1109 · Map to E_128 coordinates and target curve** (formula) — $X=1+\epsilon sz, \qquad Y=\iota_\epsilon t^3v \tag{2.7} maps the quotient to E_{128}: \qquad Y^2=X^3-X^2+X-1. \tag{2.8}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1111 · Master decomposition of omega_epsilon (0.1)** (formula) — $\omega_\epsilon = \frac12\phi_\epsilon^* \left(\iota_\epsilon^{-1}\Theta\right) + \frac12R_\epsilon\,d\log f_\epsilon.$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1113 · n (primary parameter)** (definition) — $n = (4 - 3 \cdot \sqrt{2}) / 8$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1117 · n_dual** (definition) — $n_dual = (4 + 3 \cdot \sqrt{2}) / 8$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1118 · n_dual = 1 - n** (formula) — $n_dual = 1 - n$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1120 · n_epsilon in terms of m_epsilon and sign statement** (formula) — $n_\epsilon = -\frac{m_\epsilon^2}{1-2m_\epsilon}. \tag{1.4} In particular, n_+<0, \qquad n_->1.$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0734 · omega_1 (period control)** (definition) — $$omega_1 = \quad 2^{7/4} \cdot K(k^2)$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1141 · omega_bare (bare third-kind differential)** (definition) — $$omega_bare = \quad dx / ((1 - n \cdot x^2) \cdot y)$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0459 · omega_DBP (DBP-weighted differential)** (definition) — $$omega_DBP = \quad P \cdot omega_bare$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0460 · One-sided offset from CPV** (formula) — $$one-sided offset from CPV = \quad ± i \cdot \pi \cdot Res_DBP \quad one-sided offset from CPV = \quad ± 4 \cdot \pi \cdot i$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1145 · Order-two point T_epsilon and translation formula** (construction) — $The point T_\epsilon=(0,0) has order two, and translation by it is T_\epsilon(u,y) = \left( \frac bu, -\frac{b}{u^2}y \right). \tag{2.3}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1149 · P * Res_bare = 4 (derivation)** (corollary) — $$P \cdot Res_bare \quad = \quad [-2^{7/4} \cdot (3 - 2 \cdot \sqrt{2})] \cdot [-2^{1/4} \cdot (3 + 2 \cdot \sqrt{2})] \quad P \cdot Res_bare = 2^2 \quad P \cdot Res_bare = 4$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1151 · Parametrization of C_epsilon by r** (formula) — $x=m_\epsilon r^2, \qquad y=m_\epsilon r \sqrt{(1-r^2)(1-m_\epsilon r^2)}, \tag{1.8}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1154 · Path integral of omega_epsilon equals I_epsilon** (formula) — $If \gamma_\epsilon is the upper real path x:0\to m_\epsilon, then \int_{\gamma_\epsilon}\omega_\epsilon=I_\epsilon. \tag{1.11}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0843 · Period identities and isogeny (j=10976 / j=128)** (formula) — $period identities ω₁ = 2^{7/4}K(k²) / Im ω₂ = −2^{3/4}K(k′²), λ(1−λ) = 1/8 ⟹ j = 10976 Legendre curve, 2-isogenous to j = 128 (Φ₂ = 0), duality = period swap$
Source: `cella:archive/pre-canon/LEADS.md`

**U-0735 · periods.py: branch-jump records** (construction) — branch-jump records
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0736 · periods.py: exact K/Π normal forms** (construction) — exact (K/Π) normal forms
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0737 · periods.py: exact rational third-kind residue ledgers** (construction) — exact rational third-kind residue ledgers
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0738 · periods.py: exact route comparison** (construction) — exact route comparison
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0739 · periods.py: explicit gap reporting** (construction) — explicit gap reporting
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0740 · periods.py: formal Legendre quartic records** (construction) — formal Legendre quartic records
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1159 · Phi_2(128, 10976) = 0** (formula) — $Phi_2(128, 10976) = 0$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1161 · Pole locations on affine x-line** (construction) — $$x = +1/\sqrt{n} \quad x = -1/\sqrt{n}$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0741 · Pole point is non-torsion** (proposition) — Status: Closed (Landen--Trace v1.1).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1163 · Positive radicands and safe denominators** (proposition) — Status: Closed conservatively (Build spec §7).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0742 · Primary anti-period -4π** (proposition) — Status: Closed (Landen--Trace v1.1).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1173 · Primary compactification to smooth g_+** (proposition) — Status: Closed (Native route theorem v1.0).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0743 · Primary dual constant (physical total curvature)** (formula) — **Primary** (physical total curvature): \[ I_{\rm primary} = -2^{7/4} \Bigl[ (3+2\sqrt{2})\,\Pi(n;k^2) - (2+2\sqrt{2})\,K(k^2) \Bigr], \] with \(k^2=(2-\sqrt{2})/4\), \(n=(4-3\sqrt{2})/8\). Numerical pin \(\approx -5.01049070266041876905\ldots\)
Source: `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPANION.md`

**U-0744 · Primary trace path 1 to +infinity** (proposition) — Status: Closed (Landen--Trace v1.1).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1519 · Principal anti pole divisor** (corollary) — $Corollary 5.2 -- Principal anti pole divisor. The pole-residue divisor of \alpha_\epsilon is the divisor of f_\epsilon. Hence it is principal. This is why non-torsion of the descended pole P=(-7,20i) does not obstruct reduction of the anti differential: the trace and anti sectors are different. Indeed, the trace of \alpha_\epsilon is zero.$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1186 · Rational function f_epsilon** (definition) — $f_\epsilon = \frac{y-\ell_\epsilon u} {y+\ell_\epsilon u}. \tag{5.7}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1189 · Reduction orders of the trace pole and non-torsion argument** (worked-result) — $Exact good reductions give: \operatorname{ord}_{\mathbb F_{13}}(\bar P)=4, \qquad \operatorname{ord}_{\mathbb F_{29}}(\bar P)=6. If P had finite order N, good reduction would force both N=4\cdot13^a \qquad\text{and}\qquad N=6\cdot29^b, which is impossible. Therefore the pole divisor of \Theta is non-torsion.$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1201 · Res_bare** (definition) — $$Res_bare = \quad Res_{x=x0}(omega_bare)$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0568 · Res_DBP (DBP-weighted residue)** (definition) — $$Res_DBP = \quad P \cdot Res_bare$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1203 · Residue-theorem setup: s, n, m, P, x0** (definition) — $$s = \sqrt{2} \quad n = n_dual = (4 + 3 \cdot s)/8 \quad m = k_dual^2 = (2 + s)/4 \quad P = -2^{7/4} \cdot (3 - 2 \cdot s) \quad x0 = 1 / \sqrt{n}$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1541 · Route A (regularized third-kind evaluation)** (construction) — $$Route A: \quad interchange / regularized third-kind form using \quad \Pi(2 \cdot \sqrt{2} - 2 ; k_dual^2)$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1542 · Route B (contour/indentation evaluation)** (construction) — $$Route B: \quad explicit contour or indentation computation$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0853 · Self-glue monodromy cubic j-invariant j(S) (CALC-24 Part C)** (formula) — $The self-glue cubic fixture F = D^3+DS+P^2-3 is itself an elliptic fibration: y^2 = x^3 + S x + 3 (x=D, y=P). Hence j(S) = 6912 S^3 / (4 S^3 + 243). S=0: j=0, equianharmonic, CM Z[\omega] \to  \Gamma(1/3), real period = \Gamma(1/3)^3 \cdot (3/2)^{1/3} / \pi. S=1: j=6912/247, non-CM. S\to \infty: j=1728, lemniscatic \to  \Gamma(1/4). S=0 is the framework's own \omega self-glue degeneration.$
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1219 · Sign choice iota_epsilon** (definition) — $\iota_\epsilon^2=\epsilon, \qquad \iota_+=1, \qquad \iota_-=i. \tag{2.6}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0746 · Source pole and residue for -iΘ** (proposition) — Status: Closed (Landen--Trace v1.1).
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1224 · Stage-1 residue theorem (P·Res=4)** (theorem) — $Stage-1 residue theorem PROVEN (P·Res = 4; offsets ±4πi/8πi; minpoly machine proof)$
Source: `cella:archive/pre-canon/LEADS.md`

**U-0747 · Theorem 6.2 -- Dual anti-period** (theorem) — $In the dual channel, f_- = \frac{y+2tu}{y-2tu}. The real path crosses the simple zero corresponding to the third-kind pole. The real principal value is the endpoint difference of \log|f_-|: \log|1|-\log|-1|=0. Hence \operatorname{CPV} \left( I_{\rm dual}-I_{\rm dual}^T \right) = 0. \tag{6.5} Equivalently, I_{\rm dual}^{T,\rm CPV} = I_{\rm dual,CPV}. \tag{6.6}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0749 · Total Gaussian curvature is a genuine non-CM elliptic period, j=128 (CALC-23)** (theorem) — $Total curvature of the DBP constraint surface D^2+DS+P^2=3: the bordered-Hessian determinant evaluates to 4(D^2+DS+P^2), hence identically 12 on the surface, giving K_G = -12/|grad F|^4 everywhere. Value: integral integral_S K_G dA = -5.010490702660418769050021160526777648057... = (-1.594888725...) \cdot \pi, confirmed to 60 digits by three mutually independent routes. Reduction chain: total curvature = signed area of the Gauss image = -2 \cdot total geodesic curvature of the asymptotic-cone Gauss curve, collapsing to -4 \cdot integral_0^1 w dw / \sqrt{w(1-w)(1+w^2)}. Elliptic structure: lives on y^2 = w(1-w)(1+w^2), branch points {0,1,i,-i}, cross-ratio -i, j-invariant = 128 (exact), NOT among the 13 class-number-1 CM j-values, definitively non-CM. Closed form: integral integral_S K_G dA = -2^{7/4} \cdot [ (3+2sqrt2) \cdot \Pi((4-3sqrt2)/8; (2-sqrt2)/4) - (2+2sqrt2) \cdot K((2-sqrt2)/4) ].$
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1261 · Trace differential Theta on E_128** (definition) — $\Theta = 8\frac{X-3}{X+7}\frac{dX}{Y}. \tag{3.1}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0662 · Trace theorem restated as a path-integral identity** (formula) — $I_\epsilon+I_\epsilon^T = \iota_\epsilon^{-1} \int_{\Gamma_\epsilon}\Theta, \tag{7.2} with CPV in the dual channel.$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1262 · Trace-image paths Gamma_epsilon and their directions** (definition) — $\Gamma_\epsilon=\phi_\epsilon(\gamma_\epsilon). Then \Gamma_+: \quad X=1\longrightarrow+\infty, \Gamma_-: \quad X=1\longrightarrow-\infty. \tag{7.1}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1263 · Transformed curve equation for v,z** (formula) — $v^2=z^3+\epsilon s z^2+z. \tag{2.5}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0752 · Two one-sided logarithmic continuations of the dual anti-period** (formula) — $I_{\rm dual}-I_{\rm dual}^T \in \{-4\pi i,+4\pi i\}. \tag{6.7} Their difference has magnitude 8\pi i.$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-0667 · Two-sided jump** (formula) — $$two-sided jump = \quad 2 \cdot \pi \cdot i \cdot Res_DBP \quad two-sided jump = \quad 8 \cdot \pi \cdot i$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-1274 · Upper analytic continuation** (proposition) — $$upper continuation = \quad I_dual_CPV + 4 \cdot \pi \cdot i$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Constants_Corrected_Formulation.md`

**U-0672 · V.1 Total curvature is a genuine non-CM elliptic period (j=128)** (worked-result) — Total curvature is a genuine non-CM elliptic period (j=128) ``` ∫∫_S K_G dA = −5.010490702660418769050021160526777648057…  (three independent routes, 60 digits)    on  y² = w(1−w)(1+w²), branch pts {0,1,±i}, cross-ratio −i, j = 128 (exact) CLOSED FORM = −2^{7/4}[(3+2√2)·Π((4−3√2)/8; (2−√2)/4) − (2+2√2)·K((2−√2)/4)] global curvature field:  K_G = −12/|∇F|⁴  (bordered-Hess det ≡ 12 on the surface) ```
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0674 · V.2 The arithmetic landscape as a closed-form function of coupling** (formula) — $$The arithmetic landscape is a closed-form function of coupling \quad ``` \quad curvature register:  j(s) = (1728s⁶−1728s⁴+576s²−64)/(s⁶+2s⁴+s²) ,  s = shear \quad monodromy register:  j(S) = 6912 S³/(4S³+243) ,  S = self-glue coupling parameter \quad both:  Γ(1/3) at one coupling-degeneration limit → non-CM generic → Γ(1/4) at the other \quad ```$$
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0676 · V.2 — j(s) monotonicity and CM/non-CM landmarks** (proposition) — $`j(s)` monotone on (0,∞): `dj/ds = 128(3s²−1)²(9s²+1)/[s³(s²+1)³] ≥ 0` ⟹ unique s per j<1728. Γ(1/3)@`s=1/√3`, keystone non-CM `j=128`@`s=1`, Γ(1/4)@`s→∞`. `[proven]`$
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0677 · V.2 — true carrier invariant σ = tan(2θ)** (proposition) — $The true carrier invariant is `σ = 2h/(λ−b) = tan(2θ)` (mixing angle of the coupled block), NOT coupling magnitude. Full carrier is a conformal invariant of the whole asymptotic cone (2-parameter): the spectator P-self `G` enters and is the sole knob breaking the Γ(1/4) ceiling. `[proven / computer-verified]`. CALC-24 E.3–E.4.$
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0862 · verify_dbp_landen_trace_theorem.py** (construction) — Reusable exact field/rational-function kernel and the v1.0 trace/isogeny gates.
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-0753 · verify_dbp_landen_trace_theorem_v1_1.py** (construction) — Reusable exact anti-channel extension and endpoint normalization gates.
Source: `cella:research/campaigns/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR/DBP_NATIVE_RELATIVE_PERIOD_EVALUATOR_GAP_LEDGER_v1.0.md`

**U-1283 · Weierstrass form of C_epsilon** (formula) — $C_\epsilon: \qquad y^2=u^3+a_\epsilon u^2+bu. \tag{2.2}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`

**U-1284 · Weierstrass-model coordinates u, a_epsilon, b** (definition) — $u=x-m_\epsilon, \qquad a_\epsilon=2m_\epsilon-1=-\frac{\epsilon s}{2}, \qquad b=m_\epsilon(m_\epsilon-1)=-\frac18. \tag{2.1}$
Source: `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`
## Open problems & live directions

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
