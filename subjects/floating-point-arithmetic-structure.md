# Arithmetic structure of floating-point rounding

**Teaching overview**

IEEE-754 floating-point arithmetic looks, at first glance, like a bag of
independent rounding accidents — a subtraction here loses a bit, a square
root there drifts by half a unit in the last place. This body of work argues
instead that a fixed lattice sits underneath the apparent noise. The anchor
fact is a strengthening of the classical Sterbenz lemma (exact cancellation
when the two operands are within a factor of two of each other): for *any*
two positive floats $a,b$ with $\mathrm{ulp}(a)\ge\mathrm{ulp}(b)$ — not just
Sterbenz-close ones — the exact real difference $a-b$ is an integer multiple
of $\mathrm{ulp}(b)$ (the source material calls this the BACL invariant, for
binade-aligned cancellation lattice). Cancellation, in other words, never
drops off the integer grid set by the smaller operand's unit in the last
place; it only ever lands on it. A second, matching fact governs the reverse
direction, round-trip through a root: correctly rounding $\sqrt f$ and then
squaring never drops the result below the binade floor of $f$ (called
"no-binade-drop", or Conjecture C in the source material, proved exhaustively
at every normal-range binade boundary), and for subnormal inputs the round
trip is exact, $f$ returned bit-for-bit. Chaining these two facts explains,
rather than merely tabulates, why a specific reassociated cancellation
routing lands on an exact integer multiple of $\mathrm{ulp}(f)$ with bounded
rank, and why the empirically observed half-integer and integer residual
lattices recur across unrelated fixtures (Schwarzschild, special-relativistic,
pure-algebraic, cube-root) — they are consequences of the same underlying
grid, not four independent coincidences.

A second strand asks a calculus question about floating-point measurement
rather than a lattice question about floating-point values: given a function
with a controlled power-law (algebraic) branch behavior near a limit point,
what does a finite-difference measurement of its slope actually converge to,
and how fast? The robust branch transfer law answers this in general: for an
observable with a "controlled branch expansion" $g(f)=g_0+cf^\alpha
L(f)(1+r(f))$ (a slowly-varying prefactor times a pure power, plus a
controlled remainder), the finite-difference ratio converges to
$cf^{\alpha-1}L(f)$, so the measured log–log slope tends to $\alpha-1$; a
companion non-identifiability lemma shows that the exponent and total
amplitude alone can never separate a path-invariant "geometric" amplitude
from a path-dependent "conditioning" amplitude — a precision-scaling
separation theorem is needed, fitting the two apart linearly in the unit
roundoff across two or more precisions. A nested-window model-comparison
diagnostic operationalizes exponent recovery in floating-point practice,
correctly rejecting iterated-logarithm drift as non-algebraic once at least
three nested windows are used, but this diagnostic has a proved, bounded
blind spot: for $\log^2(1/f)$ and $\sqrt f\log(1/f)$ the instantaneous local
exponent decays as $O(1/\log(1/f))$, slowly enough that within binary64's
finite dynamic range it is indistinguishable from a genuine algebraic branch.

A third strand reframes round-to-nearest itself as a group-theoretic
statement about a degree-2 cover. Rounding a real input to its two
neighboring representable floats is locally a $\mathbb Z/2$ branched cover;
away from a tie, the deck action's two sheets are distinguished by which
neighbor is closer, but exactly at a tie (a "free-orbit wall" in the source
material) the deck action fixes the input and the base point yet acts freely
on the two neighboring representable values, so no selection rule can be
built from the cover and its deck action alone — any total round-to-nearest
convention must import one further datum, standardly the parity of the last
kept bit (round-half-to-even). A conjectural extension of this picture (the
"wall dichotomy") proposes that every deck-fixed divisor of such a cover
splits into fixed-point walls, needing no convention, and free-orbit walls,
where the obstruction to a selection rule lives, and that the classical
double-rounding anomaly is exactly the statement that refining the cover does
not commute with round-to-nearest on wall-adjacent sets.

Much of this material is split cleanly between what is proved and what is
measured. The lattice invariants (BACL, no-binade-drop, the reassociated
integer-lattice property for square roots, the subnormal round-trip
identities) and the transfer-law asymptotics carry formal or half-ULP-bound
proofs; the cross-fixture classification patterns, the Pareto dominance of
one cancellation routing over another, the Sterbenz-boundary density bias,
and the nested-window diagnostic's behavior are reported as reproduced
numerical measurements ("eval-layer" in the source vocabulary), with several
earlier overreaching claims explicitly walked back — a claimed vanishing of
the conditioning amplitude inside the Sterbenz-exact region is refuted by
exact-rational measurement, and a claimed uniform half/quarter-integer
signature of one routing is narrowed to a weaker, still-true dominance
statement. The rank bound for radical degrees $n\ge3$ and the categorical
status of the degree-2 rounding cover relative to other branched-cover
theories remain open lines of the same program.

## Entries

### E-0154 · Binade-aligned cancellation lattice (BACL)
**Corpus alias.** called the "BACL invariant" in source material
**In plain terms.** When you subtract two positive floating-point numbers, the exact (infinite-precision) answer is not an arbitrary real number — it always lands exactly on the integer grid set by the smaller number's own rounding unit, in both the normal and subnormal ranges and across float16/32/64.
**Precise statement.** For positive floats $a,b$ with $\mathrm{ulp}(a)\ge\mathrm{ulp}(b)$, the exact real difference $a-b$ is an integer multiple of $\mathrm{ulp}(b)$, in normal and subnormal range across float16/32/64 — a generalization of the Sterbenz exact-subtraction regime (which covers only $a/2\le b\le 2a$) to an integer-lattice structure on all cancellations.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
**Relationship to classical.** stated in the source as a direct generalization of Sterbenz's exact-subtraction lemma; nomenclature row N-006 is cited in the audit but not yet populated in `NOMENCLATURE.md`.
**Connections.** (none recorded)

### E-0157 · No-binade-drop
**Corpus alias.** called "Conjecture C", the "c2 integer-lattice theorem", and the "subnormal square-root identity" in source material
**In plain terms.** Take a float, correctly round its square root, then round the square of that root: you never end up below the binade (power-of-two range) you started in — and for the reassociated computation this feeds into, the rounding error you pick up is always an exact integer number of units in the last place, with a proved bound for square roots; for subnormal inputs the whole round trip returns the original number exactly.
**Precise statement.** For $f\in[2^k,2^{k+1})$ in float64 normal range with $R=\mathrm{round}(\sqrt f)$, $\mathrm{round}(R\cdot R)\ge2^k$ — correctly rounded square root followed by rounded squaring never drops below the binade floor; conditional on it, the reassociated cancellation routing $c_2=\mathrm{round}(V_2+(x_{\mathrm{term}}-1))$ lands on an integer multiple of $\mathrm{ulp}(f)$ with $|j|\le1$, and for subnormal $f$ the round trip $\mathrm{round}(\mathrm{round}(\sqrt f)^2)$ returns $f$ exactly (proved by a half-ULP bound argument).
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
**Relationship to classical.** nomenclature row N-078 is cited in the audit but not yet populated in `NOMENCLATURE.md`; no classical anchor is named in the source claim itself.
**Connections.** B-046 · B-047

### E-0156 · No equivariant selection on a free-orbit wall (P4)
**Corpus alias.** called "P4 non-derivability" and "free-orbit wall" in source material
**In plain terms.** At an exact rounding tie, the symmetry that swaps the two candidate rounded values fixes the tied input but has no fixed point among the two candidates themselves, so no rule built purely from that symmetry can ever pick one of them — you always have to bring in an extra piece of information from outside the symmetry, and the classical fix is exactly that: round to the candidate whose last bit is even.
**Precise statement.** At a rounding tie the local reflection deck action fixes the input and base point but acts freely on the two neighboring representable values, so no equivariant selection rule is definable from the degree-2 rounding cover and its $\mathbb Z/2$ deck action alone; any total round-to-nearest rule must import exactly one extra datum (the parity of the last kept bit, i.e. round-half-to-even).
**Status.** proved
**Evidence.** `cella:docs/files/LOG_ENTRY_DRAFT_PRED006_precision_flow_tuple.md`
**Relationship to classical.** the claim's own conclusion is stated as the derivation of the classical round-half-to-even convention as the needed extra datum; nomenclature row N-049 is cited but not yet populated in `NOMENCLATURE.md`.
**Connections.** (none recorded)

### E-0155 · Nested-window model discrimination
**Corpus alias.** called the "nested-window diagnostic" and "finite-window blind spot" in source material
**In plain terms.** A statistical test that compares constant-slope, algebraic, logarithmic, and "essential" (super-power) drift models over several nested measurement windows correctly picks out the true power-law exponent and correctly flags iterated logarithms as non-algebraic — provided at least three windows are used — but it has a proven limitation: two specific slowly-decaying functions look, within the finite dynamic range floating-point arithmetic actually offers, indistinguishable from a genuine power law.
**Precise statement.** A model-comparison diagnostic (constant slope vs. algebraic vs. logarithmic vs. essential subleading structure, by information criteria over nested windows) recovers known algebraic exponents exactly and classifies iterated logarithms as non-algebraic, but requires at least 3 nested windows to avoid false-stable readings; for $\log^2(1/f)$ and $\sqrt f\log(1/f)$ the instantaneous local scaling exponent provably decays as $O(1/\log(1/f))$, making them model-selection-indistinguishable from an algebraic branch within binary64's dynamic range — a proved, bounded blind spot of the diagnostic.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
**Relationship to classical.** not populated: no nomenclature row is cited for this claim in the audit.
**Connections.** (none recorded)

### E-0158 · Precision-scaling separation
**Corpus alias.** called "precision-scaling separation" and "$b_k$ conditioning amplitude" in source material
**In plain terms.** A single asymptotic measurement (exponent plus amplitude) cannot tell you how much of the observed error is a genuine geometric feature of the underlying function versus how much is an artifact of the particular arithmetic path taken to compute it; but measuring the same quantity at two or more different floating-point precisions and fitting linearly in the unit roundoff separates the two cleanly — and doing so refutes, rather than confirms, the natural guess that the path-dependent part should vanish inside the region where cancellation is exact.
**Precise statement.** If measurements at precision $p$ and path $k$ satisfy $R_{p,k}(f)=(a+u_pb_k)f^{\alpha-1}L(f)(1+o(1))$, the geometric amplitude $a$ (path-invariant) and conditioning amplitude $b_k$ (path-dependent) are identifiable by a linear fit in the unit roundoff $u_p$ across two or more precisions — exponent and total amplitude alone cannot separate them (non-identifiability lemma); the model fits at $R^2=1.0$ across four fixtures, and the prediction that $b_k$ vanishes inside the Sterbenz-exact region is refuted (measured ratio $1.80$), the Sterbenz residual sitting at each tier's own rounding floor.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
**Relationship to classical.** not populated: nomenclature row N-088 is cited in the audit but not yet populated in `NOMENCLATURE.md`.
**Connections.** (none recorded)

### E-0159 · Robust branch transfer law
**Corpus alias.** called the "robust branch transfer law", "controlled branch expansion", and "finite-window bias" in source material
**In plain terms.** If a quantity has a well-behaved power-law approach to a limit (possibly dressed by a slowly-varying prefactor), then measuring its slope by a finite difference — exactly the kind of measurement floating-point computation forces you to make — converges to the true exponent minus one, and any leftover subleading power-law terms shift a finite-window measurement by a computable, vanishing bias rather than by an uncontrolled error.
**Precise statement.** If a principal observable has controlled branch expansion $g(f)=g_0+cf^\alpha L(f)(1+r(f))$ with $L$ slowly varying and $r$ a controlled remainder, and $\delta f/f\to0$, then the finite-difference transfer ratio $\Delta g/\delta f$ is asymptotic to $cf^{\alpha-1}L(f)(\alpha+o(1))$, so its limiting log–log slope is $\alpha-1$; subleading algebraic terms shift finite-window measured slopes by an explicit computable bias without changing the limit.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
**Relationship to classical.** not populated: nomenclature row N-100 is cited in the audit but not yet populated in `NOMENCLATURE.md`.
**Connections.** (none recorded)

### E-0160 · Wall dichotomy (candidate theorem)
**Corpus alias.** called the "wall dichotomy" and "selection-transport obstruction" in source material
**In plain terms.** Every boundary a degree-2 rounding cover can have is proposed to be one of exactly two kinds: a boundary where the two rounding outcomes already agree (no convention needed), or a boundary where they genuinely differ and stay in free orbit (a rounding tie), and it is exactly at the second kind that a convention like round-half-to-even has to be supplied; refining precision preserves the whole structure except that it does not commute with round-to-nearest right next to such a boundary — read structurally, that non-commutation is the classical double-rounding anomaly.
**Precise statement.** Deck-fixed base divisors of a degree-2 cover split into fixed-point walls (the two branch values coincide, e.g. extremality $S_+=S_-$, needing no selection convention) and free-orbit walls (the fiber stays a free orbit, e.g. a rounding tie), with the obstruction to extending a selection rule supported exactly on free-orbit walls; the refinement (precision-doubling) morphism preserves cover, deck action, chamber and walls but does not commute with round-to-nearest on wall-adjacent sets (the classical double-rounding anomaly, read structurally).
**Status.** conjectured
**Evidence.** `cella:docs/files/LOG_ENTRY_DRAFT_PRED006_precision_flow_tuple.md`
**Relationship to classical.** the claim's own text identifies its non-commutation clause with the classical double-rounding anomaly; nomenclature row N-120 is cited but not yet populated in `NOMENCLATURE.md`.
**Connections.** B-033

## Further established results

- Across four fixtures, four algebraically equivalent zero routings exhibit stable cross-fixture classification structure (exact silence; half-integer lattice; integer lattice; 100% sign agreement; a Sterbenz-boundary density bias) — an empirical classification, not a theorem. Status: demonstrated. Evidence: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
- For radical degrees $n\ge3$ the zero-residual integer-lattice property holds grid-independently but the residual spread is route- and grid-dependent (a non-correctly-rounded cube root widens it), so only the qualitative route ordering is asserted. Status: demonstrated. Evidence: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
- For subnormal inputs the cube-root round-trip residual is an exact integer concentrated on $\{-4,\ldots,+1\}$ with route-dependent excursions, tightening to $\{-1,0,1\}$ under a correctly rounded cube root. Status: demonstrated. Evidence: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
- Inverting an exact-subtraction node is backward-only with preimage relative uncertainty scaling by $2^{W(k)}$, $W(k)=\min(53,-\lfloor\alpha k+\log_2|c|\rfloor)$; two competing proposed forms are shown incorrect for $k<0$. Status: proved. Evidence: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
- On a six-candidate Pareto audit the lattice-aligned reassociation $c_2$ is the sole frontier member, dominating the exact-subtraction-preferred $c_1$ on lattice class; the stronger prediction that $c_1$ is uniformly half/quarter-integer across fixtures is refuted. Status: demonstrated. Evidence: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
- One-sided parity clustering: on the $V_n<1$ side late-reassociation residuals take only values $\{-1/2,0,+1/2\}$ ulp with heavy half-ulp mass while the other side takes $\{-1,0,+1\}$ with none, and the Late/Early route optimum crosses over exactly at the Sterbenz boundary in all four fixtures — a lattice-burden phenomenon distinct from the precision-scaling boundary. Status: demonstrated. Evidence: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
- Sterbenz's lemma (exact subtraction for $a/2\le b\le2a$) is restated and used as the anchor of the exact-subtraction regime, and the Sterbenz boundary is identified as one derivable component of the path-conditioning amplitude, predicting a fixture-shifted directional density bias. Status: proved. Evidence: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
- The coincidence of the second logarithmic derivative $G_2$ of an operand height function with the discrete second jet $S_2$ of $\log_2|{\rm base\ operand}|$ is a chain-rule identity, not an independently discovered cross-fixture invariant; and Euclidean curvature is not recoverable from the $S_2$ channel alone, only from the full jet $(S_0,S_1,S_2)$. Status: proved. Evidence: `cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md`
- The measured local log–log blow-up exponent near simple zeros of zeta, $J_0$, and Ai converges to $1.000$, consistent with order-1 vanishing at a simple zero. Status: demonstrated. Evidence: `cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md`

## Newly catalogued results

### Theorems, propositions, corollaries, lemmas, consequences

**U-0766 · BACL invariant (thm:bacl)** — for positive floats $a,b$ with $\mathrm{ulp}(a)\ge\mathrm{ulp}(b)$, the exact real difference satisfies $a-b=j\cdot\mathrm{ulp}(b)$ for some integer $j$.
Tag: "proven"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0767 · c2 integer-lattice, n=2 (thm:c2)** — in the float64 normal range, the reassociated routing $c_2=\mathrm{round}(V_2+(x_{\mathrm{term}}-1))$ lands on an integer multiple of $\mathrm{ulp}(f)$, with $|j|\le1$ for $n{=}2$.
Tag: "proven (conditional on Conjecture C)"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0768 · Conjecture C, no-binade-drop (thm:conjecture-c)** — for $f\in[2^k,2^{k+1})$ in the float64 normal range and $R=\mathrm{round}(\sqrt f)$, $\mathrm{round}(R\cdot R)\ge2^k$.
Tag: "proven"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0927 · Corollary 1: Top-Down Lattice Pre-Alignment** — delaying catastrophic cancellation to the highest active binade preserves the BACL invariant; performing an exact Sterbenz subtraction early misaligns the preserved absolute error and fractures the residual lattice, while reassociating to absorb rounding late structurally pre-aligns operands into a strict integer-lattice footprint.
Tag: "Corollary"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-1004 · Explicit Diagnostic Limitations (The Degeneracy Proof)** — for $f(x)=\log^2(x)$ and $f(x)=\sqrt x\log(x)$ the instantaneous local scaling exponent decays as $O(1/t)$, $t=\log(1/f)$, making them information-theoretically indistinguishable, within binary64's finite dynamic range, from an algebraic branch plus a slow power-law correction.
Tag: "proves; proven topological degeneracy"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0776 · Exponent-only non-identifiability (lem:nonident)** — if $R(f)=Cf^{\alpha-1}L(f)(1+o(1))$, the exponent and total amplitude $C$ alone cannot uniquely split $R$ into geometric and arithmetic-conditioning components of the same exponent: any $C=A+B$ fits.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-1134 · Observation 3 (Formerly Theorem 3): Cross-Fixture Lattice Alignments** — the lattice grain patterns across algebraic fixtures (0.5 grain in transformed-operand fixtures, 0.25 grain in identity-operand fixtures) are not independent universal laws but empirical artifacts of the $c_2$ integer-lattice property; cross-fixture consistency is a symptom of the underlying lattice invariants, not a distinct theorem.
Tag: "Formerly Theorem 3, now Observation (downgraded from 'universal' theorem status)"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0457 · Observation 4: Topological Decoupling at the Subnormal Boundary** — the scaling invariance behind the precision-scaling manifold is strictly bound to the normal range; crossing into the subnormal regime collapses proportional binade scaling (invalidating the log–log separation diagnostic), while residual structure maps directly onto the uniform subnormal grid $2^{-1074}$.
Tag: "Observation; confirmed"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0784 · Precision-scaling separation test (thm:precision-separation, Theorem 2)** — if $R_{p,k}(f)=(a+u_pb_k)f^{\alpha-1}L(f)(1+o(1))+o(u_pf^{\alpha-1}L(f))$, the measured branch amplitude $C_{p,k}=a+u_pb_k$, and with $\ge2$ distinct precisions $a,b_k$ are identifiable per path by a linear fit in $u_p$.
Tag: "verified, eval-layer (R^2=1.0)"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0785 · Pure algebraic branch (cor:pure-algebraic)** — if $g(f)=g_0+cf^\alpha+O_2(f^{\alpha+\rho})$ with $c\ne0,\alpha\ne0,\rho>0$ and $\delta f/f\to0$, then $D\log T_{\delta f}(f)=\alpha-1+O(f^\rho)+O(\delta f/f)+o(1)$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0786 · Robust branch transfer law (thm:robust-transfer, Theorem 1)** — for $g$ with a controlled branch expansion, $\Delta_{\delta f}g(f)/\delta f=cf^{\alpha-1}L(f)(\alpha+DL/L+o(1)+O(\eta(f)))$ as $\delta f/f\to0$, so $T_{\delta f}(f)\sim|\alpha c|f^{\alpha-1}L(f)$ with limiting log–log slope $\alpha-1$.
Tag: "proven (chain rule); verified eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0790 · Sterbenz, restated (lem:sterbenz)** — for IEEE 754 floats $a,b$ of the same precision with $a/2\le b\le2a$, the difference $a-b$ is computed exactly.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-1246 · The c2 Integer-Lattice Property** — the reassociated form $c_2=\mathrm{round}(V_n+(x_{\mathrm{term}}-1))$ lands exactly on an integer multiple of $\mathrm{ulp}(f)$ in the normal range; for $n=2$ the bound is tight ($|j|\le1$); for $n=3$ the rank expands, so universality is structural while rank is route-dependent.
Tag: "theorem (scope explicit; n=2 bound tight)"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-1773 · The No-Binade-Drop Property (Conjecture C)** — a correctly-rounded square root applied to a normal float preserves the binade floor under canonical squaring, proven exhaustively for all 1,022 normal-range odd binade boundaries.
Tag: "verified substrate fact; Proven exhaustively for all 1,022 normal-range odd binade boundaries"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-1249 · Theorem 2: The F1 Instrument Artifact and Open Precision-Scaling Boundaries** — the previously asserted collapse of the precision-scaling diagnostic on the F1 path is an instrument artifact (the verification oracle reaching its own noise floor), not a substrate boundary; the F2 path's Sterbenz-region boundary remains strictly open.
Tag: "Theorem 2; confirmed (instrument artifact); remains strictly open (Sterbenz-region boundary)"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-1776 · Theorem 4.1.1: The Subnormal Square-Root Identity** — for all subnormal $f<2^{-1022}$, the canonical square-root round-trip yields $V_2\equiv f$ exactly, because the intermediate root's rounding error and the continuous squaring error both fall below the subnormal round-to-nearest-even threshold.
Tag: "mathematically guaranteed"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0799 · Two-term finite-window bias (prop:bias)** — if $g(f)=g_0+cf^\alpha(1+af^\rho+O_2(f^{\rho+\epsilon}))$ with $\alpha\ne0,\rho>0,\epsilon>0$, then for $\delta f/f=o(f^\rho)$, $D\log|g'(f)|=\alpha-1+\frac{a\rho(\alpha+\rho)}\alpha f^\rho+O(f^{2\rho})+O(f^{\rho+\epsilon})$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### Definitions and notation

**U-0890 · Binade-Aligned Cancellation Lattice (BACL) Invariant** — for normal floats $a,b\in\mathbb F^+$ with $\mathrm{ulp}(a)\ge\mathrm{ulp}(b)$, the exact real difference satisfies $a-b=j\cdot\mathrm{ulp}(b)$, $j\in\mathbb Z$; subtraction within a structured binade hierarchy collapses into an integer-lattice grain.
Tag: "verified substrate fact"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0770 · Controlled branch expansion (def:controlled-branch)** — a branch observable has controlled exponent $\alpha$ if $g(f)=g_0+cf^\alpha L(f)(1+r(f))$, $c\ne0,\alpha\ne0$, with $L>0$ slowly varying ($DL/L\to0$, $D(DL/L)\to0$) and a controlled remainder $r\to0,Dr\to0,D^2r\to0$; the pure algebraic case is $L\equiv1$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0778 · Four-form classification (F1, F2, F3, F4)** — each fixture is evaluated through four algebraically-equivalent routings of $R^n-f=0$: $F_1=R^2-f_{\mathrm{direct}}$, $F_2=R^2-1+x_{\mathrm{term}}$, $F_3=R-\sqrt{f_{\mathrm{direct}}}$, $F_4=R-\sqrt{f_{\mathrm{alt}}}$; all four are algebraically zero, so nonzero values are arithmetic-path residuals.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0788 · Status vocabulary** — a recurring status vocabulary appears after each empirical claim: "proven" (zero counterexamples on stated scope), "verified, eval-layer" (reproduced by running code, a measurement rather than a derivation), "partial" (core holds, sub-claim open), "open", and "refuted".
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-1558 · The Information Loss Function (Backward Navigation)** — the backward navigation graph across the exact-subtraction node carries an irreducible width: inverting the Sterbenz node at input binade index $k$ forces a preimage whose relative uncertainty $\Delta f/f$ scales by $2^{W(k)}$, $W(k)=\min(53,-\lfloor\alpha k+\log_2|c|\rfloor)$ — a formal information-theoretic boundary on trace invertibility.
Tag: "establishes a formal information-theoretic boundary"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

### Formulas, constructions, examples, worked results

**U-0765 · A bounded blind spot of the AIC/BIC harness** — for $f(x)=\log^2(1/f)$ and $f(x)=\sqrt f\log(1/f)$ the instantaneous local exponent decays as $O(1/t)$ ($t=\log(1/f)$); within binary64's dynamic range these are model-selection-indistinguishable from an algebraic branch, and the AIC/BIC harness false-accepts both — an eval-layer limitation of this harness, not a proven topological degeneracy.
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0873 · Addendum: The Sterbenz Phase Transition (Hypothesis)** — the optimal pre-alignment route may undergo a phase transition at the Sterbenz boundary, with "late" reassociation required inside it and "early" subtraction favored outside; this remains a working hypothesis pending a definitive cross-boundary F2 campaign.
Tag: "Hypothesis; working hypothesis pending a definitive cross-boundary F2 campaign"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0769 · Consequence: the lattice grain is derived, not merely observed** — the BACL and c2 integer-lattice theorems together with the Sterbenz exact-subtraction condition derive why the four-form residuals populate the reported lattices; the half-integer grain of $F_2$ and integer grain of $F_4$ follow from binade-aligned cancellation plus the $c_2$ routing, closed for $n=2$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0771 · Cross-fixture classification invariants (obs:cross-fixture)** — across four fixtures: $F_3$ is silent everywhere; $F_2$ nonzero residuals lie on a half-integer lattice; $F_4$ has integer-lattice character at float64; $F_1$ and $F_2$ agree in sign 100% of the time where both fire; and $F_2$ firings show a Sterbenz-boundary directional density bias.
Tag: "verified, eval-layer (mixed per item)"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0772 · Cross-fixture extension of sub-lattice dominance, with corrected prediction** — $c_2$ dominates $c_1$ on lattice class in all four fixtures, but the stronger pre-registered prediction that $c_1$ be uniformly half/quarter-integer is false ($c_1$ is quarter-integer only in Schwarzschild, irregular elsewhere); only the weaker dominance statement is carried.
Tag: "verified, eval-layer; one sub-prediction refuted"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0773 · Cross-fixture slope-space lead: E converges toward alpha=1** — the C-extractor $E:=\log_2|{\rm base\ operand}|$ has a local log–log slope at the branch converging across fixtures toward $\alpha=1$; carried as an open lead across two fixtures, not yet an assertion of a substrate invariant.
Tag: "verified, eval-layer; open lead"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-1755 · Derived Combinatorial Property of the Subnormal Cube Root** — the subnormal cube-root round-trip ($n=3$) produces an asymmetric residual lattice mapping predominantly (~98.7%) to $\{-4,\ldots,+1\}\cdot2^{-1074}$ with localized excursions to $\{-7,\ldots,+3\}$, a bounded consequence of the convex error amplification of $3R^2$ against the uniform subnormal grid.
Tag: "mathematically bounded consequence"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0774 · directional_alpha_probe primitive** — this primitive composes the slope fit with a typed-stratum classifier, recovering $\alpha$ to $\sim10^{-10}$ on clean cases and refusing cleanly when transfer evidence is cancellation-dominated.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0970 · Empirical Reality Check (n=4)** — quartic fixtures show a perfectly clean 0.25-residual integer lattice with no rank expansion at $n=4$, a structural artifact of composing two exactly-rounded square roots ($\sqrt{\sqrt f}$) rather than a native quartic root.
Tag: "Empirical Reality Check"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0775 · Exact-rational re-measurement of Sterbenz-region b_k** — carrying residuals as exact rationals escapes the rounding floor: $97\%$ of Sterbenz cells then yield $\ge2$ distinct nonzero residuals, giving $b_k^{\rm Sterbenz}=0.720$ vs. $b_k^{\rm regular}=0.400$ ($R^2=1.0$ each, ratio $1.80$), refuting the vanishing prediction, though every tier's residual sits at that tier's own rounding floor.
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0777 · F1/F2 common-mode structure** — $F_1$ and $F_2$ share the bit-identical $R^2$ operand, so $F_1-F_2=(1-x_{\mathrm{term}})-f_{\mathrm{direct}}$ is $R$-independent exactly in real arithmetic and sub-ULP in float64; $F_4$ uses a distinct operand $f_{\mathrm{alt}}$, so its round-off is form-specific.
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-1762 · First-order scaling law for c2 lattice rank vs. root degree** — the first-order scaling law predicts $|j|_{\max}\approx O(n\cdot\epsilon_{\rm root})$.
Tag: "predicts"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0779 · Higher radical degrees are grid-conditioned, not bounded** — the integer-lattice property itself is grid-independent for $n\ge3$, but the rank (spread of $|j|$) is route- and grid-dependent: `numpy.cbrt` gives a markedly wider spread than `pow(·,1/3)` on a fixed grid, so only the route ordering, not any specific maximum, is asserted.
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0780 · Information-loss function W(k)** — $W(k)=\min(53,-\lfloor\alpha k+\log_2|c|\rfloor)$, the graded floor form; two competing candidate forms in working notes are shown incorrect (wrong sign on $k$; flat-pinned at 53).
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-1122 · Nested-Window Bias Model** — a nested-window diagnostic models the finite-window bias $s(f)=s_\infty+Bf^\rho$, isolating the true algebraic invariant $s_\infty$ and rejecting iterated-logarithm drift, but the stability gate is window-count fragile, requiring $n_{\rm windows}\ge3$ to reject certain essential structures.
Tag: "successfully isolates; window-count fragile (adversarial probing)"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0781 · Nested-window diagnostic** — replaces a fixed stability threshold with model comparison (constant, algebraic $M_A$, logarithmic $M_L$, essential $M_E$) by AIC/BIC over nested windows of local slopes, classifying as pure algebraic only when $M_A$/constant wins and $s_\infty$ is stable under window deletion.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0782 · Open challenges (six forward tasks)** — six forward tasks are recorded: precision-scaling slope separation (partly open), the cross-fixture $\alpha\to1$ lead, operation-level derivation of the cross-fixture classification, multi-fixture refinery generalization, promoting the nested-window harness to a typed primitive, and subnormal/higher-root rank bounds.
Tag: "open"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0783 · Parity trap** — on the $V_n<1$ side, late-reassociation residuals take only $\{-\tfrac12,0,+\tfrac12\}\,\mathrm{ulp}(1)$ with a large fraction exactly at half-ulp, while the $V_n>1$ side takes $\{-1,0,+1\}\,\mathrm{ulp}(1)$ with none at half-ulp — a one-sided parity clustering reproduced across all four fixtures.
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0848 · PRED-006** — the precision-flow rounding structure is proposed as a faithful CAND-001 tuple: $\pi$ = degree-2 dyadic/rounding cover, $C$ = binade/representable chamber, $s_{\rm phys}$ = round-to-nearest as branch selection, walls = ULP/binade walls and the dyadic-death locus, $\Omega$ = the refinement-law flow, with covariant = signed residual.
Tag: "OPEN — [v0.3] ACTIVE HEAD of the queue"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-0787 · Route-optimality inversion** — the Late-vs-Early reassociation optimum crosses over exactly at the Sterbenz boundary (Late wins on lattice burden inside it, Early outside) in all four fixtures, stable across grid density — a binary64-only lattice-burden phenomenon, distinct from and not to be conflated with the precision-scaling boundary.
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0789 · Sterbenz boundary as a b_k component (obs:sterbenz)** — the Sterbenz exact-subtraction condition is a derivable, operand-dependent mechanism contributing to the conditioning amplitude $b_k$, predicting a fixture-shifted directional density bias confirmed in every fixture, though only one identifiable component of $b_k$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0791 · Sterbenz-exact boundary and directional density bias data** — the $F_2$ chain is Sterbenz-exact when $R^n\ge1/2$ (varying per fixture); reproduced per-side firing counts show a directional density bias toward or away from the Sterbenz-exact half-space in every fixture (e.g. Schwarzschild $r=4.0$: below $6/0.054$, above $22/0.880$).
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0792 · Sub-claim: cbrt F1 intercept** — the 95% CI for the cbrt $F_1$ intercept, $[5.1\times10^{-21},5.8\times10^{-17}]$, excludes zero but lies entirely below the oracle precision floor ($u_p\approx1.1\times10^{-16}$), so the geometric component is identifiable only as bounded-above.
Tag: "partial"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0793 · Sub-claim: F1/F2/F4 slope distinguishability** — with only 3–6 distinct $u_p$ values the $b_k$ confidence intervals overlap (running down to $\sim0$) in all four fixtures, so the slopes do not statistically separate despite differing point estimates.
Tag: "open/refuted"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0794 · Sub-claim: Sterbenz-region b_k vanishing** — the over-strong prediction that $b_k$ vanishes inside the Sterbenz-exact half-space is unsupported in any fixture; the verified observation is the opposite, the $F_2$ Sterbenz-region $b_k$ CI upper bound exceeding the regular-region bound in every fixture.
Tag: "refuted, reframed"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0795 · Sub-lattice alignment (obs:sublattice)** — $c_2$ is the sole Pareto-frontier member; $c_1$ is strictly dominated on lattice class ($0$ vs. $0.25$ max integer residual) while tying on $b_k$ and operation-chain depth; the cancellation control $c_3$ stays off-frontier.
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0796 · Subnormal cube-root combinatorics** — the cube-root round-trip residual $(V_3-f)/2^{-1074}$ is an exact integer, mapping predominantly to $\{-4,\ldots,+1\}$ ($\approx99\%$) with excursions over $\{-7,\ldots,+3\}$; `numpy.cbrt` is not correctly rounded, yet the residual still lands on the integer lattice, tightening to $\{-1,0,1\}$ under a correctly-rounded cube root.
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0797 · Subnormal square-root identity** — for $f<2^{-1022}$, the round-trip $V_2=\mathrm{round}(\mathrm{round}(\sqrt f)^2)$ equals $f$ exactly, verified on 95.4 million subnormals with 0 counterexamples; the universal statement rests on a sound half-ULP analytic argument, not on full enumeration of all $\sim4.5\times10^{15}$ subnormals.
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0798 · Synthetic validation of transfer law on V4 primitives** — on the synthetic family $g(f)=cf^\alpha$, the primitives reproduce the predicted slope $\alpha-1$ to $\sim10^{-11}$ across $\alpha\in\{0.5,1.5,2.0,3.0\}$ with $R^2=1.0$, bit-for-bit reproduced on the canonical grid.
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-1775 · The Shattering Limit** — for native (non-composed) higher-order root implementations, or as $n$ grows, cumulative intermediate truncation is projected to eventually violate the no-binade-drop constraint, causing the lattice rank to undergo a discrete shattering into unstructured noise.
Tag: "expected / projected"
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0800 · V4 eval-layer retest of nested-window diagnostic** — the diagnostic correctly rejects iterated-logarithm Fixture E as non-algebraic ($\Delta{\rm AIC}=1749$) and recovers Fixture C's $s_\infty=1.25$ exactly, but the drift gate is window-count fragile (stable at $n_{\rm windows}=2$, unstable for $\ge3$); an adversarial probe finds $2/9$ false-accepts against a headline $0/9$.
Tag: "partial (mixed per item: verified eval-layer / partial / refuted)"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0801 · Validated core of precision-scaling separation** — the multi-precision battery (float32/float64/float128/Decimal oracle) fits the linear-in-$u_p$ model at $R^2=1.0$ across all four fixtures and load-bearing paths on twelve $F_1/F_2/F_4$ rows; the $F_3$ $R^2=1.0$ is a degenerate calibration-zero sentinel carrying no evidence.
Tag: "verified, eval-layer"
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

## The shelf — reusable formulas, definitions & notation

**U-0766 · BACL invariant (thm:bacl)** (theorem) — For positive floats $a,b$ with $\mathrm{ulp}(a)\ge\mathrm{ulp}(b)$, the exact real difference satisfies $a-b=j\cdot\mathrm{ulp}(b)$ for some integer $j$.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0890 · Binade-Aligned Cancellation Lattice (BACL) Invariant** (definition) — For normal floating-point numbers $a, b \in \mathbb{F}^+$ where $\text{ulp}(a) \ge \text{ulp}(b)$, the exact real difference satisfies $a - b = j \cdot \text{ulp}(b)$ for some integer $j \in \mathbb{Z}$. Subtraction within a structured binade hierarchy naturally collapses into an integer-lattice grain.
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0767 · c2 integer-lattice, n=2 (thm:c2)** (theorem) — In the float64 normal range, the reassociated routing $c_2=\mathrm{round}(V_2+(x_{\mathrm{term}}-1))$ lands on an integer multiple of $\mathrm{ulp}(f)$, with $|j|\le1$ for $n{=}2$.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0768 · Conjecture C, no-binade-drop (thm:conjecture-c)** (theorem) — For $f\in[2^k,2^{k+1})$ in the float64 normal range and $R=\mathrm{round}(\sqrt f)$, $\mathrm{round}(R\cdot R)\ge 2^k$.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0770 · Controlled branch expansion (def:controlled-branch)** (definition) — A branch observable has controlled exponent $\alpha$ if $$g(f)=g_0+c f^{\alpha}L(f)(1+r(f)),\qquad c\ne0,\quad \alpha\ne0,$$ where $L(f)>0$ is $C^2$ on $(0,\varepsilon)$ and slowly varying in logarithmic scale, $DL/L\to0$ and $D(DL/L)\to0$ as $f\to0^+$, and the remainder is controlled by $r\to0,\ Dr\to0,\ D^2r\to0$. The pure algebraic case is $L\equiv1$.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0927 · Corollary 1: Top-Down Lattice Pre-Alignment** (corollary) — In finite-precision algebraic chains, delaying catastrophic cancellation preserves the BACL invariant. If a chain contains an exact Sterbenz subtraction that drops the operand into a lower binade, performing it early (e.g., $V_n - 1$) misaligns the preserved absolute error from subsequent operations, fracturing the residual lattice. Conversely, reassociating the chain to absorb local rounding in the highest active binade (e.g., $x - 1$) structurally pre-aligns the operands. The final cancellation is therefore governed by BACL, resulting in a strict integer-lattice footprint.
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0774 · directional_alpha_probe primitive** (construction) — The `directional_alpha_probe` primitive (Task 018) composes the slope fit with a typed-stratum classifier, recovering $\alpha$ to $\sim10^{-10}$ on clean cases and refusing cleanly when transfer evidence is cancellation-dominated.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0775 · Exact-rational re-measurement of Sterbenz-region b_k** (formula) — Re-running the $F_2$ Sterbenz-region probe with residuals carried as exact rationals escapes the rounding floor: $97\%$ of Sterbenz cells then yield $\ge2$ distinct nonzero residuals, and the fit gives $$b_k^{\text{Sterbenz}}=0.720\ (R^2{=}1.0),\qquad b_k^{\text{regular}}=0.400\ (R^2{=}1.0),\qquad \text{ratio }1.80.$$ This refutes the vanishing prediction by exact measurement; however, at every tier the F2 Sterbenz residual sits at that tier's own rounding floor (residual$/u_p\in\{0,\pm1\}$, $\sim59\%$ exactly zero, parity-random sign), so RMS $\propto u_p$ by construction and $b_k$ here measures the unit-roundoff floor coefficient, not an emergent boundary of the underlying theory.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0776 · Exponent-only non-identifiability (lem:nonident)** (lemma) — If $R(f)=C f^{\alpha-1}L(f)(1+o(1))$, then from the exponent and total amplitude $C$ alone one cannot uniquely split $R$ into geometric and arithmetic-conditioning components of the same exponent: any $C=A+B$ fits.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-1762 · First-order scaling law for c2 lattice rank vs. root degree** (formula) — The first-order scaling law predicts that $|j|_{\text{max}} \approx O(n \cdot \epsilon_{\text{root}})$.
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0778 · Four-form classification (F1, F2, F3, F4)** (definition) — Each fixture is evaluated through four algebraically-equivalent routings of the identity $R^n-f=0$ ($R=\sqrt[n]{f}$); all four are algebraically zero, so non-zero values are arithmetic-path residuals: $$F_1:=R^2-f_{\mathrm{direct}},\quad F_2:=R^2-1+x_{\mathrm{term}},\quad F_3:=R-\sqrt{f_{\mathrm{direct}}},\quad F_4:=R-\sqrt{f_{\mathrm{alt}}}.$$
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0780 · Information-loss function W(k)** (formula) — $$W(k)=\min\!\left(53,\ -\left\lfloor \alpha k+\log_2|c|\right\rfloor\right),$$ the graded floor form. (Two competing forms that appeared in working notes — $\min(53,53+\alpha k+C)$ and $\min(53,53-k)$ — are incorrect: the first has the wrong sign on $k$, the second is flat-pinned at $53$.) Derivation: $V_n-1\approx c f^\alpha\approx2^{\alpha k+\log_2|c|}$, whose binary exponent is $\lfloor\alpha k+\log_2|c|\rfloor$; the number of cancelled leading bits relative to the $\sim1$ scale is its negation, capped at $53$.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-1122 · Nested-Window Bias Model** (construction) — To separate pure fractional exponents from slow non-algebraic divergence, a nested-window diagnostic models the finite-window bias $s(f) = s_\infty + B f^\rho$. This multi-model harness successfully isolates the true algebraic invariant ($s_\infty$) and explicitly rejects iterated-logarithm drift via a strict stability gate. However, this gate is window-count fragile: adversarial probing reveals it requires a minimum depth of $n_{\text{windows}} \ge 3$ to successfully reject certain essential structures (e.g., Fixture E), below which it produces false STABLE readings.
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0781 · Nested-window diagnostic** (construction) — Replace a fixed stability threshold with model comparison on local slopes $s_j$ over nested windows: compare a constant-slope model against $M_A$ (algebraic subleading powers), $M_L$ (logarithmic/slow variation), and $M_E$ (essential/super-power drift) by AIC/BIC. Classify as a pure algebraic branch only when $M_A$ or the constant model wins and $s_\infty$ is stable under window deletion.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0784 · Precision-scaling separation test (thm:precision-separation, Theorem 2)** (theorem) — Suppose measurements at precision $p$ and path $k$ have $R_{p,k}(f)=(a+u_p b_k)f^{\alpha-1}L(f)(1+o(1))+o(u_p f^{\alpha-1}L(f))$, with $a$ the path-invariant geometric amplitude and $b_k$ the path-dependent conditioning amplitude. Then the measured branch amplitude $C_{p,k}:=\lim_{f\to0^+}R_{p,k}(f)/(f^{\alpha-1}L(f))$ satisfies $C_{p,k}=a+u_p b_k$, and with $\ge2$ distinct precisions $a,b_k$ are identifiable per path by a linear fit in $u_p$.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0785 · Pure algebraic branch (cor:pure-algebraic)** (corollary) — If $g(f)=g_0+c f^\alpha+O_2(f^{\alpha+\rho})$ with $c\ne0,\alpha\ne0,\rho>0$ (where $h=O_2(f^\mu)$ means $h^{(k)}=O(f^{\mu-k})$, $k=0,1,2$) and $\delta f/f\to0$, then $D\log T_{\delta f}(f)=\alpha-1+O(f^\rho)+O(\delta f/f)+o(1)$.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0786 · Robust branch transfer law (thm:robust-transfer, Theorem 1)** (theorem) — Assume $g$ has the controlled branch expansion above. Let $\eta(f):=\delta f/f$ and assume $\eta(f)\to0$ as $f\to0^+$. Then $$\frac{\Delta_{\delta f}g(f)}{\delta f}=c f^{\alpha-1}L(f)\left(\alpha+\frac{DL}{L}+o(1)+O(\eta(f))\right),$$ and, since $\alpha\ne0$, $T_{\delta f}(f)\sim|\alpha c| f^{\alpha-1}L(f)$ as $f\to0^+$, with limiting log–log transfer slope $\lim_{f\to0^+}D\log T_{\delta f}(f)=\alpha-1$.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0788 · Status vocabulary** (notation) — A recurring status vocabulary is used throughout, displayed in grey brackets after each empirical claim: $\text{proven}$ (derived and reproduced with zero counterexamples on the stated scope), $\text{verified, eval-layer}$ (reproduced by running code, but a measurement/observation rather than a substrate derivation), $\text{partial}$ (core holds, a sub-claim open), $\text{open}$, and $\text{refuted}$.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-0790 · Sterbenz, restated (lem:sterbenz)** (lemma) — For IEEE 754 floats $a,b$ of the same precision with $a/2\le b\le 2a$, the difference $a-b$ is computed exactly.
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

**U-1246 · The c2 Integer-Lattice Property** (theorem) — The $c_2$ integer-lattice theorem states that the reassociated form $c_2 = \text{round}(V_n + (x_{\text{term}} - 1))$ lands exactly on an integer multiple of $\text{ulp}(f)$. The scope is mathematically explicit: it holds for the normal range ($f \ge 2^{-1021}$). For $n=2$, the bound is tight ($|j| \le 1$). For $n=3$, the observed rank expands, demonstrating that universality is structural while rank is route-dependent.
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-1558 · The Information Loss Function (Backward Navigation)** (definition) — Independent of the forward evaluation boundaries, the backward navigation graph across the exact subtraction node carries an irreducible width. At input binade index $k$, any attempt to invert the Sterbenz node forces an interval-bounded preimage whose relative uncertainty ($\Delta f / f$) scales exactly by $2^{W(k)}$, where $W(k) = \min(53, -\lfloor \alpha k + \log_2|c| \rfloor)$. This establishes a formal information-theoretic boundary on trace invertibility without asserting uninterrupted continuous geometry for the forward precision-scaling evaluation.
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-1773 · The No-Binade-Drop Property (Conjecture C)** (conjecture) — A correctly-rounded square root operation applied to a normal float $f$ preserves the binade floor under canonical squaring (proven exhaustively for all 1,022 normal-range odd binade boundaries).
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-1776 · Theorem 4.1.1: The Subnormal Square-Root Identity** (theorem) — While proportional scaling collapses, the structural preservation of the input operand for $n=2$ becomes absolute. It is mathematically guaranteed that for all subnormal inputs $f < 2^{-1022}$, the canonical square-root round-trip yields $V_2 \equiv f$ exactly. Because the intermediate root $R < 2^{-511}$ evaluates in the normal range, its maximum absolute rounding error is bounded by $2^{-565}$. The continuous error upon squaring ($2r\delta < 2^{-1075}$) is strictly smaller than the subnormal round-to-nearest-even threshold ($0.5 \cdot 2^{-1074}$). Consequently, the subnormal truncation perfectly annihilates the continuous error, resulting in a strict zero-residual identity ($j=0$) everywhere below the normal boundary.
Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

**U-0799 · Two-term finite-window bias (prop:bias)** (proposition) — If $g(f)=g_0+c f^\alpha(1+a f^\rho+O_2(f^{\rho+\epsilon}))$ with $\alpha\ne0,\rho>0,\epsilon>0$, then for $\delta f/f=o(f^\rho)$, $$D\log|g'(f)|=\alpha-1+\frac{a\rho(\alpha+\rho)}{\alpha}f^\rho+O(f^{2\rho})+O(f^{\rho+\epsilon}).$$
Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

## Open problems & live directions

- **B-033.** Whether the local chart-orbit/metric-selection theory and the global rounding-cover/monodromy theory are readouts of one categorical object is open; the rounding/precision-flow realization succeeds only in a corrected two-cover form (state cover plus selection map), not the founding one-cover tuple, so resolving it would give either a genuine unification theorem or a definitive obstruction, with the wall dichotomy and selection-transport obstruction already candidate axioms.
- **B-046.** How to state the integer-lattice residual bound for radical degrees $n\ge3$ is still open: only the qualitative route ordering (route- and grid-dependent spread) is asserted, with a fixed numeric rank bound abandoned as a grid artifact; a substrate-independent residual bound for correctly rounded higher-degree roots would resolve it.
- **B-047.** Which algebraically equivalent cancellation routing is canonical — the exact-subtraction-preferred $c_1$ or the lattice-aligned $c_2$ — remains open: $c_2$ is adopted as Pareto-dominant under a burden policy minimizing non-integer lattice grain, but $c_1$ is retained under an alternative policy that reads the lattice grain as boundary information worth preserving, both honest readings; a principled selection criterion (or a proof the choice is policy-relative) would resolve it.

## Sources

`cella:archive/Reference_Material/Theorems and Papers Library/files/self_glue_monodromy.pdf`
`cella:archive/Reference_Material/framework_design/HISTORICAL_RECORD.md`
`cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`
`cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
`cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
`cella:docs/files/LOG_ENTRY_DRAFT_PRED006_precision_flow_tuple.md`
`cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`
