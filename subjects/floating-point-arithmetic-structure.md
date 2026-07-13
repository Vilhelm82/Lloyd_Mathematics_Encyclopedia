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

## Catalogued results & reusable formulas

The complete itemised inventory for this subject — every catalogued result, definition, notation, and reusable formula, semantically consolidated — lives in the **[inventory](../inventory/floating-point-arithmetic-structure.md)** (see also the [master inventory](../INVENTORY.md)). The prose above is the consolidated current-state account; the inventory is the itemised, lookup-oriented companion.

## Open problems & live directions

**Open conjectures & directions (from the inventory):**

- The C-extractor E = log2|base_operand| has a local log-log slope at the branch that converges across fixtures toward alpha=1 (Gate-2 candidate cross-fixture-inv — *verified, eval-layer; open lead* · `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
- Precision-scaling slope separation: whether F1/F2/F4 slopes are statistically distinguishable (they currently are not, with only 3-6 distinct u_p values) and wh — *open/refuted (F1/F2/F4 distinguishability); partial (cbrt F1 intercept)* · `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
- The over-strong prediction that b_k vanishes inside the Sterbenz-exact half-space is not supported: the F2 Sterbenz-region b_k confidence-interval upper bound i — *refuted, reframed* · `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
- Operation-level derivation/characterization of the transfer-function exponent family remains an open forward task (item 3 of the six-item roadmap; source text t — *open* · `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`
- The Shattering Limit: for native higher-degree (n growing, non-composed) root implementations, cumulative intermediate truncation error is expected to eventuall — *expected / projected* · `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`
- Sterbenz Phase Transition Hypothesis: the optimal cancellation pre-alignment route may switch at the Sterbenz boundary -- 'late' reassociation favored inside th — *Hypothesis; working hypothesis pending a definitive cross-boundary F2 campaign* · `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`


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
