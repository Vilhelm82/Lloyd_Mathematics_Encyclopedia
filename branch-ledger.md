# Branch Ledger

_Mathematical forks where one route was taken and another abandoned-but-valuable. Ratifiable into open-problem entries._

## B-001 · How the Galois conjugation on the dual total-curvature constant acts geometrical
- **Taken:** The conjugation acts inside the Legendre normalization as a period swap on the same elliptic curve, via the 2-isogeny to the minimal model.
- **Untaken:** The conjugation swaps to the polar-dual conic's link arc length -- refuted numerically with no branch reconciliation.
- **Still live:** no — Settled: period swap is the mechanism.

## B-002 · How to evaluate a Cauchy principal value through a simple pole of a third-kind d
- **Taken:** Remove the pole analytically before execution (exact zero-CPV polar subtraction), leaving a smooth kernel; equivalently use the regular-interchange identity.
- **Untaken:** Runtime numerical CPV crossing of the pole (rejected: uncontrolled precision loss near the pole).
- **Still live:** no — Settled; the analytic-subtraction route is certified.

## B-003 · Whether a decoupled role's self-energy term is arithmetically inert for the tota
- **Taken:** The general asymmetric elliptic-section analysis, proving the decoupled role's self-scale is a live, uniquely ceiling-breaking parameter.
- **Untaken:** The equal-scale-only mixing-angle diagnostic, which incorrectly implied inertness.
- **Still live:** no — Settled in the negative (not inert).

## B-004 · Whether the Legendre relation can be closed purely natively from the period modu
- **Taken:** Exact rational-function algebra for the connection and bilinear invariant, then order-11 exact series matching plus an analytic majorant argument for the pi/2 pin; two analytic obligations (elementary boundary vanishing; a log-growth majorant for K(1-m)) stated but not written up natively.
- **Untaken:** A fully symbolic native write-up discharging both analytic obligations without series truncation or any oracle cross-check.
- **Still live:** yes — A machine-verified (not merely demonstrated) native proof of Legendre's relation, upgrading the pinning entry's status.

## B-005 · Whether the dual (Galois-conjugate) constant has a geometric meaning as curvatur
- **Taken:** Certify only the algebraic statement: the dual constant is the complementary-Legendre principal-value third-kind period on the isogenous model.
- **Untaken:** Deriving the meromorphic differential and cycle directly from the original curvature integral and exhibiting a change of variables to a shadow-domain cycle.
- **Still live:** unsure — A geometric (surface-level) interpretation of the dual constant; requires the surface-to-curve reduction map that is currently missing.

## B-006 · Whether the elliptic-module bilinear pinning theorem and the Kerr-Newman charge-
- **Taken:** The correspondence is asserted by analogy only; no unified statement or proof exists.
- **Untaken:** Formulating and proving a single general pinning theorem covering both instances.
- **Still live:** unsure — A genuinely general invariant-theoretic pinning law spanning period modules and charge polynomials, if the analogy is real.

## B-007 · Whether the primary and dual period constants satisfy a direct scalar algebraic 
- **Taken:** A weaker fully proved degree-two trace identity collapsing kernel-paired periods to one third-kind period on the quotient curve, with completed formulas per channel; the constants are related only through different relative homology paths of one non-torsion differential.
- **Untaken:** Proving a closed-form scalar relation between I_primary and I_dual,CPV by comparing the relative homology classes of Gamma_+ and Gamma_-, or a full Riemann-bilinear/quasi-period treatment of the third-kind pair.
- **Still live:** yes — Either an exact scalar identity linking the two constants (a genuinely new period relation) or a proof that none exists; would close the last structural question about the dual pair.

## B-008 · How the keystone Booth closed form extends across the shear family.
- **Taken:** A first-principles Moebius/Legendre reduction giving the family closed form L(s).
- **Untaken:** Naive substitution of r = sqrt(1+s^2) into the keystone weights, and a polynomial-weighted K/E fit -- both refuted.
- **Still live:** no — Settled by the family-tier closed form.

## B-009 · The closed form of the top-order pure-coupling channel constant for general ambi
- **Taken:** The standard-normalized spherical-integral formula with predicted sqrt(n+1) odd-parity factor, staked after correcting the auxiliary normalization; n=4 proved.
- **Untaken:** Confirming n=5 and proving the general-n formula (the earlier auxiliary-normalized rational-value formulas are void).
- **Still live:** yes — A general-n theorem for the channel constants -- the natural completion of the r=3 result, and the arithmetic character (algebraic-irrational times pi^2) in all dimensions.

## B-010 · Which n >= 4 quadric family carries the higher-channel exactness test, the origi
- **Taken:** The canonical n=4 ellipsoid sum(y_i^2) + sum_{i<j} y_i y_j - c, on which the question was settled.
- **Untaken:** Reconstructing an n-general form of the original family with verified Specht realization.
- **Still live:** no — Settled by the canonical choice.

## B-011 · Which normalization of the order-2 coupling channel density admits an algebraic 
- **Taken:** The grid normalization, for which an explicit exact primitive was constructed.
- **Untaken:** The sigma normalization, for which no low-degree primitive was found (a search result, not a nonexistence proof).
- **Still live:** unsure — Either an exactness proof or a genuine obstruction for the sigma-normalized density; would sharpen which channel densities are end-data.

## B-012 · How the coupling numerator tower must be normalized to be invariant under the ph
- **Taken:** kappa_r = e_r(P Hc P)/q^{r/2}, weight-matched to the degree-r scaling, verified for all n, r.
- **Untaken:** The uniform /q normalization, invariant only at r=2 (explicit control counterexample at r=3, n=4).
- **Still live:** no — Settled.

## B-013 · How to justify the Monge-patch sign constraint (coupling and self channels never
- **Taken:** An elementary derivation from the sign structure of the explicit-surface formulas.
- **Untaken:** Attribution to the Alexandrov-Fenchel inequality, dropped because no connecting derivation was ever produced.
- **Still live:** no — Settled elementarily.

## B-014 · How to prove injectivity of the fingerprint in carrier coordinates.
- **Taken:** Explicit linear recovery via an invertible 3x3 minor of the r=1 channel forms (exact, characteristic-robust).
- **Untaken:** The planned Groebner-basis elimination-ideal route (heavier, not needed).
- **Still live:** no — Settled by the linear route.

## B-015 · How to prove the reverse direction of the invariant-completeness theorem (every 
- **Taken:** An exhaustive coupling-data/role-label dichotomy that never requires K to separate orbits, with the linear (kappa=0) case isolated as a corollary.
- **Untaken:** The earlier maximality-of-K route arguing K separates S3-orbits, which could not cover the linear case and rested on an unresolved caveat.
- **Still live:** no — Settled by the dichotomy proof.

## B-016 · How to restate the essential-dimension biconditional after the cone counterexamp
- **Taken:** No restatement adopted; both candidate corrections stand open.
- **Untaken:** Option 1: restrict the biconditional to non-developable hypersurfaces; Option 2: weaken to a disjunction (K=0 implies essential dimension < n OR ruled/developable).
- **Still live:** yes — A correct global characterization of generic Gauss-Kronecker flatness in terms of essential variables -- the corrected conjecture is well-posed and testable.

## B-017 · Whether a denominator-free coupling invariant can be had by substituting a borde
- **Taken:** Rejected: the bordered quantity is a different (Gauss-Kronecker-type) invariant with different zeros; the projective normal and homogeneous gap vector are the correct denominator-free handles.
- **Untaken:** Using the bordered-Hessian determinant as a stand-in for the coupling channel.
- **Still live:** no — Settled.

## B-018 · Whether the role-curvature orbit object should be built from passive coordinate 
- **Taken:** Active recharting (re-solving the constraint for each output), yielding three genuine output-role spectra sharing one total.
- **Untaken:** The passive-permutation construction, shown tautological (a covariance check).
- **Still live:** no — Settled.

## B-019 · Whether to keep the classical self-fault ratio-invariance clause or replace it.
- **Taken:** Numerator exactness of the coupling tower under self-faults, proved and machine-checked.
- **Untaken:** The literal ratio-invariance clause, retained only as a superseded historical statement.
- **Still live:** no — Settled by the corrected sharper law.

## B-020 · Which frame carries the self/coupling Hessian split: the role-semantic coordinat
- **Taken:** The role coordinate frame -- channels keep role meaning and exact-Q values, at the cost of full orthogonal-group invariance (O(n) is not a symmetry of the structure).
- **Untaken:** Vielbein orthonormalization -- canonically frame-independent but irrational and role-destroying.
- **Still live:** no — Settled by the symmetry argument.

## B-021 · Whether the fixed-g coupling form lies exactly in the 3-dimensional isotypic spa
- **Taken:** The shadow (orbit-averaged) reading, proved exactly via the triangle decomposition and Johnson-scheme shadow law.
- **Untaken:** The fixed-g exact span-membership claim, refuted at every n >= 4 fixture for both weight normalizations.
- **Still live:** no — Settled by the shadow law; the residual is fully characterized as weight fluctuation.

## B-022 · Whether the local role-permutation S3 and the global directive-cubic/monodromy S
- **Taken:** Proved distinct: no canonical bijection of index sets, commuting joint action, functionally independent invariants.
- **Untaken:** The working hypothesis that abstract isomorphism implied canonical identification.
- **Still live:** no — Settled in the negative.

## B-023 · Across the fan wall where a spectator exponent crosses a=1 in the corner geometr
- **Taken:** Pre-registered as a measured fork (P-A/P-B), with a third outcome falsifying the composition law; not yet measured.
- **Untaken:** Either candidate value, pending the measurement.
- **Still live:** yes — Determines the composition law of the master quadric across fan walls -- one exact computation away.

## B-024 · What predicts the curvature pole order at a role-singular boundary.
- **Taken:** The explicit valuation ledger (channel, metric, Brioschi-numerator valuations plus a symmetry correction).
- **Untaken:** Pole order = dimension of the lost Specht module -- rejected as too crude (cannot explain the 3-to-4 reflection shift).
- **Still live:** no — Mechanism settled; the valuation law itself remains a conjecture to prove.

## B-025 · Whether the codimension-2 corner vertex rule and front-face coefficient classifi
- **Taken:** The codimension-2 case closed as a full symbolic theorem; higher codimension left open.
- **Untaken:** The general Newton-polytope-in-R^k corner law and a general front-face (facet-sum) coefficient classification.
- **Still live:** yes — A complete tropical/Newton-polyhedron calculus for curvature valuations at arbitrary corners; the divisor-channel decomposition supplies the starting machinery.

## B-026 · Whether the single-monomial (toric) corner germ is non-generic for the corner po
- **Taken:** With correct weight labeling the toric germ realizes the polytope generically; cancellations are the explicit loci A=0, B=0.
- **Untaken:** The earlier swapped-weight claim of structural non-genericity, corrected.
- **Still live:** no — Settled as a labeling error.

## B-027 · On what domain the mass-charge coupling zero-locus theorem holds.
- **Taken:** Restricted to the outer positive-temperature wedge {U_S > 0}, with an explicit inner-branch counterexample bounding the theorem.
- **Untaken:** The naive domain {disc > 0} including the inner branch -- rejected.
- **Still live:** no — Settled.

## B-028 · Which canonical n=3 generalization of the two-role inverse-channel metric reprod
- **Taken:** The invert-then-sum mass-role-only metric g_F(0), uniquely selected by interior-cleanliness plus positive-definiteness, with exact 3/4/4 pole law.
- **Untaken:** The carrier-pullback information metric (dO)^T(dO) -- canonical, S3-equivariant, generalizing to all n with zero ambiguity -- whose n=3 complementarity test was never completed; a power-mean interpolation family remains on the bench; sum-then-invert and weighted variants are refuted.
- **Still live:** yes — If the carrier-pullback metric passes the n=3 complementarity test it would replace an ad hoc selection with a forced construction valid for every n; if it fails, uniqueness of g_F(0) is strengthened.

## B-029 · Which chart normalization (with or without the graph '1+' term) defines the corr
- **Taken:** The graph/ambient norm q_i = 1 + |grad f_i|^2, adopted because it reproduces the pinned direct-curvature extremal coefficient to 10 digits.
- **Untaken:** The no-'1+' variant -- its sign gate also closes, but it is the wrong metric.
- **Still live:** no — Settled.

## B-030 · Extending the self-glue wreath law beyond coprime directive coupling and separab
- **Taken:** The coprime separable case proved with block completeness off a codimension-1 locus.
- **Untaken:** The non-coprime case (an intermediate C_d wr S_{m/d} layer per stage assembling into an unworked richer iterated wreath) and non-separable cross terms.
- **Still live:** yes — The full iterated-wreath classification of composed constraint covers -- the gcd ledger row; new imprimitive tower structures.

## B-031 · Whether an equal-charge point can witness generic five-root simplicity.
- **Taken:** No: the point is a genuine multiplicity degeneracy, and generic-to-specialized transfer is only almost-all (Hilbert irreducibility); a distinct-charge Sturm-certified point is the correct witness.
- **Untaken:** The original use of the equal-charge point as a simplicity witness.
- **Still live:** no — Settled.

## B-032 · Whether the all-k monodromy theorem is proved uniformly or certified case-by-cas
- **Taken:** Theorems A and B proved for all k, condition (GS) then proved generically for every k via the universal critical-incidence variety -- closing the fork.
- **Untaken:** Case-by-case Dedekind certification only (the k <= 6 range), now subsumed.
- **Still live:** no — Closed by the generic Morse proof.

## B-033 · Whether the local chart-orbit/metric-selection theory and the global cover/monod
- **Taken:** A strict non-identification proved at every would-be junction; the rounding/precision-flow realization succeeds only in a corrected two-cover form (state cover plus selection map), not the founding one-cover tuple.
- **Untaken:** A full categorical equivalence, requiring native morphisms, closure, and a faithful third realization not yet supplied.
- **Still live:** yes — A genuine unification theorem (or a definitive obstruction): the wall dichotomy and selection-transport obstruction are already candidate axioms for the general theory.

## B-034 · Whether the odd-k mass-norm roots retain an affine (C_2)^{k-1}-torsor label stru
- **Taken:** Certified full symmetric group S_16 at k=5 (11 and 13 do not divide |AGL(4,2)|), destroying the torsor hypothesis.
- **Untaken:** The structured-subgroup hypothesis.
- **Still live:** no — Settled.

## B-035 · How to establish independence of the square classes [u], [gamma] for the degree-
- **Taken:** The generic contact-wall parity (valuation) proof, requiring no specialization; the point-B numeric certificate is retained only as an audit witness.
- **Untaken:** Resting the theorem on the single rational specialization with an unproven good-specialization transfer.
- **Still live:** no — Settled generically.

## B-036 · How to extend the static tower to rotation: algebraic structure first, or the ph
- **Taken:** The algebraic Kummer-rank-jump and three-channel closure theorems, both now proved.
- **Untaken:** The rotating physical/spectral selection problem -- indefinite pencil geometry, where the definite-pencil machinery of the static case fails -- explicitly deferred as high-risk.
- **Still live:** yes — A rotating analogue of the total-reality/selection package: which root of the rotating norm is physical, by what variational principle -- the last missing physical layer of the rotating tower.

## B-037 · The exact Galois group of the normal closure of the static ordered-horizon field
- **Taken:** Settled: rank 10 (no relations), full wreath product C_2^2 wr S_5, via the two-witness valuation matrix.
- **Untaken:** A proper signed-permutation subgroup (nonzero relation module), the falsifier scenario.
- **Still live:** no — Closed by the rank-10 computation.

## B-038 · Whether the local inertia classification extends beyond the tame (residue charac
- **Taken:** The complete tame classification, with wild ramification excluded by hypothesis.
- **Untaken:** A wild (residue characteristic 2) classification via higher ramification filtrations.
- **Still live:** yes — Completes the local theory of the horizon wreath covers at the even primes -- the natural Hasse-Arf-flavored sequel.

## B-039 · Whether the discriminant of the projected eliminant can proxy for the true ramif
- **Taken:** Direct elimination of the ramification ideal as the source of truth; the discriminant shown to over-count at a collision slice.
- **Untaken:** Using the cheaper eliminant discriminant alone -- incorrect.
- **Still live:** no — Settled.

## B-040 · Whether the total-reality/selection theorem is native mathematics or is absorbed
- **Taken:** Audited verdict: reality, positivity, multiplicity and least-root selection are translated (absorbed) by equivariant definite-pencil theory; only the physical chamber/ray selection and its thermodynamic coupling survive as candidate-native residue.
- **Untaken:** Claiming the package as wholly native without the absorption test.
- **Still live:** yes — A sharpened statement of exactly which selection content is new -- the candidate-native residue is an identified open theorem target.

## B-041 · The correct general real-emptiness certificate.
- **Taken:** The Krivine-Stengle preordering form (arbitrary multipliers on equalities), quadratic-module form admitted only under certified Archimedeanity.
- **Untaken:** The all-multipliers-SOS formula -- withdrawn as wrong, not merely loose.
- **Still live:** no — Settled.

## B-042 · The correct well-founded measure for the stratification descent.
- **Taken:** V(sqrt(I)) under strict closed inclusion (Noetherian), strict on both DESCEND and SPLIT, with dimension demoted to a heuristic.
- **Untaken:** Dimension as primary measure (refuted by the two-lines counterexample) and before that a holonomy-readout assertion without a SPLIT decrease proof.
- **Still live:** no — Settled.

## B-043 · Whether membership in a computational factoring class is decidable in advance fr
- **Taken:** The predicate was proposed as decidable and rated the most novel computational item; its evidence base was invalidated and the line set aside in favour of object-level invariants.
- **Untaken:** A biconditional proof (or refutation) of decidability with an independent referee check.
- **Still live:** yes — A decidability theorem for structural factorability of expression DAGs -- an open re-derivation target with a clean statement.

## B-044 · Whether the Kummer/cover, defining-function gauge, and chart/role arms are three
- **Taken:** The identification withdrawn: each arm scoped to its own domain, the correspondence demoted to a non-certifying comparison interface (no intertwiner exhibited).
- **Untaken:** The cross-domain identification asserted in the earlier revision.
- **Still live:** no — Settled by the identification-law discipline; would only reopen with an explicit intertwiner.

## B-045 · Whether to prove a general analytic-atom composition theorem for arbitrary compu
- **Taken:** The restricted composition lemma for the two straight-line programs, with refusal on failure.
- **Untaken:** The general composition theorem over arbitrary expression graphs, deferred.
- **Still live:** yes — A general certified-arithmetic composition calculus -- would turn the per-kernel account into a reusable theorem for any straight-line program.

## B-046 · How to state the integer-lattice residual bound for radical degrees n >= 3.
- **Taken:** Only the qualitative route ordering asserted (route- and grid-dependent spread).
- **Untaken:** A fixed numeric rank bound, abandoned as a grid artifact.
- **Still live:** yes — A substrate-derived (implementation-independent) residual bound for correctly rounded higher-degree roots.

## B-047 · Which algebraically equivalent cancellation routing is canonical: exact-subtract
- **Taken:** c2 adopted as Pareto-dominant under a burden policy minimizing non-integer lattice grain.
- **Untaken:** c1 retained under an alternative policy that reads the lattice grain as boundary information worth preserving; both are honest substrate readings.
- **Still live:** yes — A principled selection criterion for reassociation policies -- or a proof that the choice is genuinely policy-relative.
