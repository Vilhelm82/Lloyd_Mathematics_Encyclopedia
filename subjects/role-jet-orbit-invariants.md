# Role-jet orbit invariants and equivariant theory

**Teaching overview**

Start with a three-variable relation $F(D,S,P)=0$ that can locally be solved for any one of its three variables in terms of the other two — write it, say, as a graph $P=f(D,S)$. There are six ways to read such a relation: choose which variable plays the role of "output," and choose the order of the remaining two "inputs." These six readings are not merely six coordinate relabellings of the same data; re-solving the relation for a different output actually changes the defining function, through the finite inverse-function theorem, and this produces a genuine action of the symmetric group $S_3$ on the finite jet (the tuple of partial derivatives up to some order) of the relation at a point. This body of work builds the calculus of that action: how it acts explicitly at first, second, and third order; what it means for a functional of the jet to be invariant under it; and what data completely captures the invariant content of a relation up to that action (the source material's internal name for this whole three-role structure is a "DBP triple," an aside that recurs throughout but plays no role in the mathematics beyond fixing notation for the three positions $D,S,P$ in the relation).

The central theorem of the calculus (called Theorem 8.1 in the source material, later reframed as the Active Recharting Orbit Theorem) is a orbit-quotient statement in the usual sense of invariant theory: a functional of the jet is invariant under the role action exactly when it factors through the quotient of jet space by the $S_3$-orbit. Because the transposition maps at each order are honest rational functions of the original jet — never merely permutations of coordinate labels — the quotient can be computed exactly, in $\mathbb Q[\Delta^{-1}]$ for a denominator $\Delta$ built from the role Jacobians, with no approximation or numerical tolerance anywhere in the calculus. A second, sharper theorem (also part of the Theorem 8.1 family) then classifies *what kind* of invariant a role-invariant functional must be: it is uniquely a sum of a piece built from the coupling's own local structure (captured by a two-channel kernel — a spectral channel from the linearized relation, and a holonomy channel measuring the residue of one full cycle through all three inverse maps) and a piece depending only on the unordered multiset of the three values, with no third possibility. For linear relations the first piece vanishes identically: a linear coupling carries no invariant "coupling-structural" content beyond the values themselves.

A second strand of the calculus specializes the order-2 jet action to curvature. Writing a role-tagged relation as a graph and computing its three output-role curvature decompositions (self, coupling, interaction channels) gives an honest sixfold object — the six ordered role-charts — which collapses to exactly three distinct spectra once the harmless input-order symmetry is quotiented out. The spread of these three curvature numbers (the coupling anisotropy) is shown, by an elementary but load-bearing representation-theoretic computation, to be exactly three times the squared norm of the standard-irrep part of the channel triple under the natural permutation action — so the "how much do the three role-readings disagree" question has a clean invariant-theoretic answer, and the apparent poles of that disagreement field turn out to be removable chart artifacts once a projective normal coordinate is used.

The calculus then asks a fingerprint/faithfulness question that recurs at several orders and role-counts: does a chosen finite tuple of invariants (a "carrier") completely determine the jet up to the role action, or does it merely give partial information? At three roles the answer is sharp and largely settled: the order-2 coupling carrier is a local diffeomorphism, hence a complete invariant kernel, away from an explicit vanishing locus, and one direction of a stronger fingerprint-faithfulness conjecture (vanishing gauge obstruction implies equal fingerprint) is proved outright, with the converse surviving extensive adversarial search but not yet proved. At four or more roles the same question turns into a dimension-counting problem: the number of available scalar invariants runs out before it can resolve the finer "shape" representation once there are five or more roles, a shortfall demonstrated not just abstractly but by an explicit pair of configurations that are scalar-indistinguishable yet shape-distinct.

Much of the calculus is machine-checked in exact rational arithmetic: the first- and second-order group-law identities, the coupling-carrier Jacobian factorization, the anisotropy-as-squared-norm identity, the gauge-normal-form/carrier decomposition, and the isotypic shape-moment decomposition all carry symbolic verification certificates, with several results (the finite-jet action, the completeness criterion, the exact rational closure of role transposition) proved as theorems rather than merely checked numerically. One direction of the calculus is deliberately left open as a conjecture — the converse of the fingerprint-faithfulness statement — and a proposed comparison between the role-permutation group and an unrelated monodromy group acting on a different construction was examined and explicitly closed as having no canonical comparison map, rather than left dangling.

## Entries

### E-0033 · Birational $S_3$ action on relation jets via active role transposition (role-jet orbit calculus)
**Corpus alias.** called "active role transposition", "role-jet orbit calculus", "RoleJet tower" in source material
**In plain terms.** A three-variable relation like $D\oplus S=P$ can be read three ways — solved for $P$, for $D$, or for $S$ — and each reading, together with the input order, gives one of six "charts." Passing from one chart to another by literally re-solving the relation (not just relabelling coordinates) is a rational, invertible operation on the finite jet (the tuple of derivatives) at a point, and doing this for all six charts realizes the full symmetric group $S_3$ acting on jet space.
**Precise statement.** For a local relation $F(D,S,P)=0$, active role transposition — re-solving for each output and transporting finite jets through the inverse-function maps — is an exact birational representation of $S_3$ on jet space at every finite order, generated by $s(a,b)=(b,a)$ and $t(a,b)=(1/a,-b/a)$ with $s^2=t^2=(st)^3=e$; rational jets stay rational in the localization at the role denominators, and explicit second- and third-order transposition formulas realize the same relations.
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/theorem_8_1_role_jet_probe.py` · `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
**Relationship to classical.** generalization-of the classical anharmonic/cross-ratio group action $z\mapsto 1/z,\,1-z$ on first-order data; confidence medium. See NOMENCLATURE row N-002.
**Connections.** (none recorded)

### E-0059 · Characteristic-2 phantom gauge direction and corrected faithful quotient
**Corpus alias.** called "phantom gauge $gg^T$", "char $\ne 2$ sharpening" in source material
**In plain terms.** The fingerprint map built from the second jet is injective on the regular locus in every characteristic except 2. In characteristic 2 a rank-one direction becomes invisible to the raw chart-level fingerprint even though it lies outside the ordinary gauge image, so the naive 4-dimensional quotient stops being faithful there; correcting for this extra direction restores a 3-dimensional faithful quotient valid in every characteristic.
**Precise statement.** The fingerprint's rank-3 injectivity holds over any field of characteristic $\ne 2$ (an alternative coupling-row minor has constant numerator $2^5$); in characteristic 2 the rank-one matrix $gg^T$ is a phantom gauge direction (invisible to the raw chart-level fingerprint yet outside the diagonal-blind gauge image), the naive 4-dimensional quotient is not faithful, and the corrected quotient $\mathrm{Sym}_3/(\mathrm{Im}\,G_g\oplus\langle gg^T\rangle)$ is 3-dimensional and faithful in every characteristic.
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/RAW_CHART_ROLECHSPEC_REPORT.md` · `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/EXCEPTIONAL_LOCUS_REPORT.md`
**Relationship to classical.** novel (nearest neighbor: characteristic-$p$ degeneration of group actions); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-086.
**Connections.** (none recorded)

### E-0056 · Coupling anisotropy as squared norm of the standard-irrep projection
**Corpus alias.** called "coupling anisotropy $A_c$" in source material
**In plain terms.** Take the three curvature numbers produced by the three ways of designating an output role, and measure how much they disagree with each other by summing the squared pairwise differences. That single disagreement number turns out to equal (up to a constant) the squared length of the "non-symmetric part" of the triple under the natural permutation action — the part left over after removing the totally symmetric average — and also nine times the ordinary statistical variance of the three numbers.
**Precise statement.** The coupling anisotropy $A_c=\sum_{i<j}(\kappa_{c,i}-\kappa_{c,j})^2$ over the three output-role coupling curvatures equals $3\lVert P_2\kappa_c\rVert^2$ (the squared norm of the standard-irrep projection) and $9\,\mathrm{Var}(\kappa_c)$, proven equal in three independent forms with the telescoping identity $D_{PD}+D_{DS}+D_{SP}=0$; its exact keystone value is $42793/1555848$, and the invariant ring of the $S_3$ action on the channel triple is $\mathbb Q[e_1,e_2,e_3]$.
**Status.** machine-verified
**Evidence.** `cella:research/verification/recert_role_channels.py` · `cella:archive/Reference_Material/papers/current/role_channel_anisotropy.pdf`
**Relationship to classical.** special-case-of the permutation-representation decomposition $\mathbb R^3=\mathrm{triv}\oplus\mathrm{std}$ and Gini-type dispersion measures; confidence high. See NOMENCLATURE row N-021.
**Connections.** (none recorded)

### E-0062 · Dimension law for the role-isotropy locus
**In plain terms.** The set of points where all three output-role curvatures agree (zero anisotropy) can be a whole open region, a curve, or nowhere at all, depending on how "spread out" the coupling's linearization is in the direction that carries the disagreement; a simple rank count of that linearization predicts which of the three cases occurs.
**Precise statement.** The role-isotropy locus $Z=\{A_c=0\}$ has dimension law $\dim_p Z=2-r$, where $r\in\{0,1,2\}$ is the rank of the standard-irrep content of the differential: everywhere-isotropic ($r=0$, bilinear $P=DS$), an isotropy curve ($r=1$, ruled surfaces), and nowhere-isotropic ($r=2$, generic keystone-type surfaces) are all realized.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/papers/current/role_channel_anisotropy.pdf`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0052 · Dimension threshold for scalar invariants to resolve the shape representation ($n\le4$)
**Corpus alias.** called the "dimension threshold theorem", "scalar-blindness threshold" in source material
**In plain terms.** When there are more than four roles/quantities in play, the handful of scalar invariants available (one fewer than the number of roles) is simply too few numbers to pin down the finer "shape" part of the data — the count of available invariants falls short of the shape's dimension purely by a counting argument, regardless of how cleverly the invariants are chosen. Below that size (four or fewer roles) the scalars happen to suffice.
**Precise statement.** The $(n-1)$ scalar invariants $\sigma_r$ can resolve the shape module $S^{(n-2,2)}$ (dimension $n(n-3)/2$) if and only if $n-1\ge n(n-3)/2$, i.e. $n\le4$; for $n\ge5$ the $\sigma$-Jacobian on the shape component is rank-deficient by dimension count alone, and this threshold coincides exactly with the carrier-faithfulness threshold.
**Status.** proved
**Evidence.** `cella:research/campaigns/G12_sensor_set/stage_0/RC7_SHAPE_MOMENT_NOTE.md` · `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md`
**Relationship to classical.** special-case-of classical invariant-theory counting arguments; confidence high. See NOMENCLATURE row N-034.
**Connections.** (none recorded)

### E-0058 · Faithfulness determinant of the order-2 coupling fingerprint (RoleChSpec)
**Corpus alias.** called the "faithfulness determinant", "RoleChSpec" in source material
**In plain terms.** The map from a relation's second-order jet data to its three output-role curvature numbers is, away from a small exceptional set, a genuinely invertible change of coordinates — so those three numbers carry the complete second-order coupling information, not merely a partial summary of it, everywhere except on a specific vanishing locus that can be written down explicitly.
**Precise statement.** The fingerprint (RoleChSpec) map on order-2 role jets has Jacobian determinant $8\,\Lambda_P\Lambda_D\Lambda_S/q_0^6$, of rank 3 exactly off the channel-isotropy loci $\Lambda_\rho=0$, so the coupling carrier is a complete order-2 invariant kernel (a local diffeomorphism) there; injectivity is proved constructively by linear recovery of the carrier coordinates from the six $r=1$ channel forms via an invertible $3\times3$ minor, on the whole regular locus.
**Status.** machine-verified
**Evidence.** `cella:research/verification/recert_role_channels.py` · `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/INJECTIVITY_IDEAL_REPORT.md`
**Relationship to classical.** novel (nearest neighbor: critical loci of moment/invariant maps); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-044.
**Connections.** B-014

### E-0051 · Fingerprint-faithfulness conjecture: RoleChSpec equality vs vanishing gauge obstruction
**Corpus alias.** called "RoleChSpec faithfulness", "gauge-obstruction theorem T-G" in source material
**In plain terms.** Two configurations that have exactly the same fingerprint (the same three-role curvature triple) are conjectured to be exactly the ones that have no gauge obstruction between them — an "if and only if," of which only the easier direction (obstruction zero implies same fingerprint) has actually been proved; the reverse direction has never been broken despite exhaustive automated searching for a counterexample.
**Precise statement.** RoleChSpec equality is conjectured to coincide exactly with vanishing of the gauge obstruction $O$ on the regular active-role locus at $n=3$ (fingerprint faithfulness); the easy direction is machine-verified, and exhaustive exact-$\mathbb Q$ sweeps, targeted mutations, and structured self-glue adversarial families found zero counterexamples to the converse, which remains unproven.
**Status.** conjectured
**Evidence.** `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/FAITHFULNESS_SEARCH_REPORT.md` · `cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/GAUGE_INVARIANCE_REPORT.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0039 · Gauge-normal form and the carrier (obstruction coordinates) for a Hessian relative to a regular gradient
**Corpus alias.** called "gauge-normal form", "carrier $O$", "obstruction coordinates" in source material
**In plain terms.** Given a nonvanishing gradient vector, every symmetric matrix (Hessian) has one and only one representative, under a natural linear gauge action tied to that gradient, whose diagonal has been driven to zero; what remains of the off-diagonal part after this normalization is a gauge-invariant quantity — a clean coordinate system for "the part of the Hessian the gauge cannot move."
**Precise statement.** For a regular gradient $g$ (all $g_i$ nonzero), every symmetric $H$ has a unique gauge-normal representative with vanishing diagonal, $H_\perp=H-G_g(a^*)$ with $a^*_i=H_{ii}/(2g_i)$, whose off-diagonal entries are the carrier $O_{ij}=H_{ij}-g_iH_{jj}/(2g_j)-g_jH_{ii}/(2g_i)$; $O$ is linear in $H$, gauge-invariant, $\ker(O)=\mathrm{Im}(G_g)$, and $\mathrm{Sym}_n=\mathrm{Im}(G_g)\oplus\mathrm{ZeroDiag}$, giving $\mathrm{Sym}_n/\mathrm{Im}(G_g)\cong\mathbb Q^{n(n-1)/2}$ via $O$ (verified symbolically at $n=3,4,5$ with a general-$n$ index-local argument).
**Status.** machine-verified
**Evidence.** `cella:research/verification/recert_normal_form.py` · `cella:engine/src/cella/carrier.py` · `cella:engine/tests/gate_10.py`
**Relationship to classical.** variant-of slice theorems / moving-frame normal forms for linear group actions; confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-012.
**Connections.** (none recorded)

### E-0045 · Invariant-completeness dichotomy: coupling-structural vs value-symmetric invariants (Theorem 8.1)
**Corpus alias.** called "coupling kernel $K$", "coupling-data/role-label dichotomy", "Linear domains corollary" in source material
**In plain terms.** Every quantity that stays the same under all six ways of assigning roles to a three-variable relation falls into exactly one of two kinds: either it is built purely from the coupling's own local structure (spectral and holonomy data), or it depends only on the unordered multiset of the three values and not on the coupling at all. There is no third kind, and the argument is an exhaustive case split on whether a quantity references a role-labelled value directly (a worked numerical counterexample, 48 vs 96, shows how a coupling-structural-looking quantity can fail to be invariant once it references a labelled value). For linear couplings, the first kind is entirely absent — a linear coupling carries no invariant coupling-structural content.
**Precise statement.** Invariant completeness (Theorem 8.1, part iii): every role-transposition-invariant function of a well-posed three-variable coupling relation decomposes uniquely as a coupling-structural part factoring through the coupling kernel $K=(K_{\mathrm{spec}},K_{\mathrm{hol}},\kappa)$ plus a value-symmetric part factoring through the elementary symmetric polynomials $e_1,e_2,e_3$, with no third category; the proof is an exhaustive coupling-data/role-label dichotomy (a role-labelled quantity changes under the swap, worked counterexample 48 vs 96 for $P=DS^2$ at $(3,4)$), and for linear coupling ($\kappa=0$) there are no nontrivial coupling-structural invariants at all.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex` · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1_proof.py`
**Relationship to classical.** novel (nearest neighbor: Reynolds-operator isotypic splitting in classical invariant theory); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-023.
**Connections.** B-015

### E-0034 · Isospectral shape-distinct witness at n=5 (Cayley conjugation)
**Corpus alias.** called the "$n=5$ witness", "Cayley conjugation" in source material
**In plain terms.** At five roles, the handful of scalar curvature invariants is provably too few to tell configurations apart (per the dimension threshold): an explicit pair of Hessians is exhibited that agree on every scalar invariant at every order yet are genuinely different in ten "shape" coordinates that the scalars cannot see, showing the shortfall is not merely theoretical but concretely realized.
**Precise statement.** An explicit $n=5$ witness realizes the scalar-blindness threshold constructively: two Hessians $H_1$ and $H_2=R^TH_1R$, with $R$ a rational Cayley-transform rotation fixing $g$, share the entire $\sigma_r$ scalar spectrum at every order ($P$ commutes with $R$) yet differ in all ten shape coordinates and are separated by the degree-2 invariant $m_2^{\mathrm{shape}}$ ($68/3$ versus $19914692/1366875$).
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md` · `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/WITNESS_PREDECL.md`
**Relationship to classical.** novel (nearest neighbor: isospectral non-isometric constructions in spectral geometry); confidence medium. See NOMENCLATURE row N-013.
**Connections.** (none recorded)

### E-0050 · Passive covariance vs active output-role channel spectra (six charts collapse to three)
**In plain terms.** Simply relabelling the coordinates of a jet leaves every curvature-channel spectrum exactly fixed up to relabelling — that check is a covariance sanity test, not a source of new invariants. The genuinely nontrivial symmetry comes from actively re-solving the relation for a different output role, which does move the curvature-channel decomposition; carrying this out for all six ordered role-charts of a generic three-variable jet, the six spectra collapse to exactly three distinct ones (pairing under an order-2 stabilizer), all sharing one total curvature, and each individual chart has an identically vanishing interaction channel.
**Precise statement.** Passive coordinate permutation of a jet leaves the channel spectrum invariant up to relabelling (a covariance check, not an invariant), whereas active recharting yields genuine structure: the six ordered role-charts of a generic $n=3$ jet collapse to exactly three distinct output-role channel spectra (charts pair under an order-2 stabilizer) sharing one total curvature (keystone total $-1/5625$), each graph chart having identically zero interaction channel.
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/theorem_8_1_curvature_orbit_probe.py`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** B-018

### E-0063 · Projective normalization removes role-singular poles of the anisotropy field
**In plain terms.** The apparent poles of the role-anisotropy field at certain boundary points are artifacts of the coordinate chart used, not genuine singularities: passing to a projective normal coordinate makes the role transpositions act by a pure, pole-free permutation of coordinates, and an independently constructed homogeneous quantity built by clearing chart denominators telescopes to zero identically — together giving an exact, globally valid evaluation of the isotropy locus that holds even at the chart boundaries.
**Precise statement.** The role-singular poles of the anisotropy field are chart artifacts, removable by two exact-$\mathbb Q$ constructions: a projective normal $[u:v:w]=[-a:-b:1]$ on which the role transpositions act by pure pole-free coordinate permutation, and a homogeneous gap vector obtained by clearing chart denominators, which telescopes to zero identically — giving global exact evaluation of the isotropy ideal including at chart boundaries.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/papers/current/role_channel_anisotropy.pdf`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** B-017

### E-0032 · Role-jet orbit theorem (invariants factor through the $S_3$ orbit quotient)
**Corpus alias.** called the "Active Recharting Orbit Theorem" in source material
**In plain terms.** A functional of the order-$r$ jet of a role-tagged relation is invariant under active role transposition exactly when it can be computed purely from the orbit of that jet under the $S_3$ action — i.e. exactly when it factors through the orbit quotient. This corrects an earlier, mistaken claim that some finite-kernel data was automatically invariant: raw derivative data actually transforms under active recharting rather than staying fixed, and only quantities that genuinely factor through the quotient are invariant. Because transposed jets always land in the same localized rational field, this quotient can be computed exactly, with no approximation.
**Precise statement.** A functional on the order-$r$ regular jet space of a role-tagged relation is invariant under the $S_3$ active-recharting action if and only if it factors through the orbit quotient; the corrected statement replaces an earlier finite-kernel invariance claim (false for raw derivative data, which transforms rather than stays fixed), and licenses exact-$\mathbb Q$ computation since transposed jets lie in the localization $K[\Delta^{-1}]$.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex` · `cella:archive/Reference_Material/Theorems and Papers Library/files/dbp_orbit_calculus.pdf`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data. This is the theorem the spine consolidates as its Active Recharting Orbit Theorem (Thm 3.1); the underlying jet-orbit construction and correction originate in `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`, and the spine's restatement is presented in the shelf (SH entries) and stubs (U-1583, U-1584) alongside the origin.
**Connections.** (none recorded)

### E-0064 · Shape-moment sensor: isotypic decomposition of the carrier
**Corpus alias.** called "shape moment", "isotypic decomposition" in source material
**In plain terms.** Decomposing the gauge-invariant carrier by isotype (grouping its components according to which irreducible representation of the role-permutation group they transform under) shows that only three of the possible isotype slots are ever populated — the trivial, standard, and the "(n-2,2)" shape piece — while the sign and hook isotypes structurally vanish; the shape piece itself is absent at three roles, and first appears at four, where it can be checked against an explicit numerical example by two independent counting routes.
**Precise statement.** The shape-moment sensor is the $S_n$-isotypic norm vector of the carrier $O$; its module image lies exactly in $\mathrm{triv}\oplus\mathrm{std}\oplus S^{(n-2,2)}$ (the sign and $(n-2,1,1)$ components vanish structurally), its $(n-2,2)$ component vanishes identically at $n=3$ and is nonzero from $n=4$, and a fixed $n=4$ witness has isotypic norms $(147,153,24,0,0)$ with Parseval total $324$ reproduced by two independent character routes.
**Status.** machine-verified
**Evidence.** `cella:research/verification/recert_shape_moment.py` · `cella:engine/src/cella/sensors.py`
**Relationship to classical.** special-case-of classical isotypic decomposition of permutation representations; confidence high. See NOMENCLATURE row N-107.
**Connections.** (none recorded)

### E-0031 · Three-variable coupling relation, axioms, and two-channel kernel (spectral/holonomy)
**Corpus alias.** called the "DBP triple", "coupling operation", "two-channel coupling kernel", "invariant closure" in source material
**In plain terms.** A relation among three quantities linked by a coupling operation ("first quantity coupled with second gives third") is required to satisfy five formal properties — bilinearity, well-posedness, completeness, invariant preservation, and coupling dependence. Diagnosing such a relation at an operating point uses two complementary channels: a spectral channel built from the linearized coupling, and a holonomy channel measuring the residual mismatch after cycling once through all three ways of solving the relation for a different role (exactly zero for a healthy linear system). A nonlinearity parameter selects which channel is informative, and checking that a battery of invariants agrees no matter which of the three roles was solved for is a consistency test whose failure pattern diagnoses the fault.
**Precise statement.** A three-component relational system with coupling operation (first role) $\oplus$ (second role) = (third role) is axiomatized by five formal properties — bilinearity, well-posedness, completeness, invariant preservation, and coupling dependence — and analyzed by a two-channel kernel $K=(K_{\mathrm{spec}},K_{\mathrm{hol}},\kappa)$: a spectral channel (linearized coupling data), a holonomy channel (the residue of one full cycle through the three inverse-transposition maps, exactly zero for linear healthy systems), and a nonlinearity parameter selecting between them; requiring invariant closure across the three solved branches is a consistency criterion whose failure pattern classifies the inconsistency.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`
**Relationship to classical.** novel (nearest neighbor: bilinear pairing plus implicit function theorem with a fixed output); confidence medium. See NOMENCLATURE row N-029.
**Connections.** (none recorded)

## Further established results

None catalogued for this subject in the audited bundle (the `further` list is empty).

## Newly catalogued results

### Theorems, propositions, corollaries, lemmas

**U-1583 · Active Recharting Orbit Theorem (thm:orbit)** — Let $\pi_r:X_r\to X_r/S_3$ be the set-orbit map. Then $\phi:X_r\to Y$ is an order-$r$ active-recharting invariant if and only if there is a unique $\bar\phi:X_r/S_3\to Y$ satisfying $$ \phi=\bar\phi\circ\pi_r. $$ The same holds for the value-plus-jet carrier $X_r^+$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0009 · Active Role-Jet Orbit Theorem (thm:orbit)** — On the regular active-role locus, let $G=S_3$ act on $X_r$ by the active finite-jet recharting maps of §3, and let $\pi:X_r\to X_r/G$ be the orbit quotient. Then $\phi:X_r\to Y$ is a local order-$r$ DBP invariant if and only if there is a unique $\psi:X_r/G\to Y$ with $\phi=\psi\circ\pi$. Equivalently, the value of any order-$r$ DBP invariant at $x_0$ is a function of the active orbit $\mathfrak R_r(x_0)=G\cdot J_r(x_0)$. The same holds for value-plus-jet functionals with $X_r^{+}$ and $\mathfrak R_r^{+}(x_0)$.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-1437 · Campaign H spine (H1-H5) audited and confirmed; the two distinct parities (CALC-17)** — H1 (unique gauge-normal form H_perp: zero diagonal, off-diag = obstruction O; Sym3/Im(G_g) ~= Q^3), H2 (RoleChSpec gauge-invariant), H3 (closed (g,O) formulas + O-parity), H4 (injectivity via r=1 linear recovery, 6x3 rank 3), H5 (exceptional locus -> char != 2, the 32=2^5 obstruction). Audit: kappa_int=0 every chart; O-parity r=1 ODD/r=2 EVEN in O; r=1 coefficient matrix rank 3 (injective); coupling-rows minor numerator carries constant 32=2^5. A second parity, distinct from CALC-15's: Campaign H's O-parity (degree-r in the carrier O, EVEN in O for even r / ODD for odd r) is the load-bearing fact for injectivity, distinct from CALC-15's field-parity.
Tag: "Campaign H spine computer-verified (independent re-derivation); the two parities computer-verified; compilation status assessment"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0045 · Carrier = gauge-invariant Hessian quotient; dimension threshold n<=4 for scalar resolution (CALC-27)** — CL-H1: for regular g, every H has a unique gauge-normal representative with diagonal killed and off-diagonals the obstruction O_ij = H_ij - g_i H_jj/(2g_j) - g_j H_ii/(2g_i); Sym_n/Im(G_g) ~= Q^{n(n-1)/2} via [H] -> O. dim O = n(n-1)/2 = dim M^(n-2,2) at every n -- the session's carrier M^(n-2,2) IS the framework's gauge-invariant Hessian quotient. THE THRESHOLD: carrier dim = n(n-1)/2, but only n-1 scalar invariants sigma_r; shape dim S^(n-2,2) = n(n-3)/2. Scalars resolve the shape iff n-1 >= n(n-3)/2 <=> n^2-5n+2<=0 <=> n<=4. n=3: absent; n=4: YES (V4 accident, = CALC-26 rank 2); n=5: NO (kernel>=1); n=6: NO (kernel>=4); n=7: NO (kernel>=8). This coincides with the carrier-faithfulness threshold (faithful n>=5, CALC-11/12/14).
Tag: "proven (carrier dim = pair-module dim; threshold algebra; n>=5 rank-deficiency by dimension) / computer-verified (sigma_r gauge-invariance, rank 2 at n=4)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0092 · Completeness criterion** — A finite tuple $K_r$ is a complete order-$r$ DBP kernel only if it separates the same active role orbits as the quotient map:
$$K_r(\xi_1)=K_r(\xi_2)\quad\Longleftrightarrow\quad \pi(\xi_1)=\pi(\xi_2)$$
on the intended domain. A preferred kernel cannot be assumed complete merely because its entries are invariant; completeness requires orbit separation.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0109 · Corrected hierarchy of curvature-side objects for Theorem 8.1** — 1. **Implicit three-channel spectrum:** intrinsic total $K_G$, basis-relative channels; passive role permutation is covariance only.
2. **Active graph role spectra:** three nontrivial output-role curvature decompositions; total $K_G$ fixed, channel split moves by gauge.
3. **Role-jet orbit:** full sixfold exact rational object; needed if ordered role data matters.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0154 · Descent classes** — Invariants separate by the orbit data they require. *Value-only* invariants descend to the quotient of coordinate values alone; *jet-only* coupling invariants descend to the quotient of the jet without values; *mixed* value-jet invariants require the value-plus-jet orbit $\mathfrak R_r^{+}$. The curvature channels of §6 are jet-only; the power-law degree spectra of Appendix B are value-only in log-role form.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0191 · Exact rational closure** — If the original finite jet has entries in a field $\mathbb K$ and all active role denominators are nonzero, every active role-transposed jet has entries in the localisation obtained by inverting those denominators. In particular
$$J_r(x_0)\in\mathbb Q\quad\Longrightarrow\quad G\cdot J_r(x_0)\subset\mathbb Q[\Delta^{-1}],$$
where $\Delta$ is the product of the role denominators used by the active charts.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0222 · faithful coupling carrier (cor:faithful)** — On the regular role locus, the coupling-carrier map of the second jet,
$$(A,B,C)\longmapsto O=(\kappa_{c,P},\kappa_{c,D},\kappa_{c,S}),$$
has Jacobian determinant
$$\det\frac{\partial O}{\partial(A,B,C)}=\frac{8\,\Lambda_P\Lambda_D\Lambda_S}{q_0^{6}} .$$
Hence the carrier map has rank $3$ wherever $\Lambda_P\Lambda_D\Lambda_S\ne0$; it is then a local diffeomorphism and therefore separates active role orbits locally, so by the completeness criterion $O$ is a complete order-$2$ coupling kernel off the channel-isotropy loci. The carrier degenerates exactly where a coupling numerator vanishes, i.e.\ on the loci where the corresponding channel is isotropic.
Tag: "[symbolic]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0235 · First-order active $S_3$ action** — For a graph chart $P=f(D,S)$ with $a=f_D,\ b=f_S$, the input swap $s=(D\;S)$ and the active transposition $t=(D\;P)$ act by
$$s(a,b)=(b,a),$$
$$\qquad$$
$$t(a,b)=\Bigl(\tfrac1a,\,-\tfrac ba\Bigr),$$
obtained by re-solving $F=0$ for $D$ as output. These satisfy
$$s^2=t^2=e,\qquad (st)^3=e,$$
so active role transposition is an exact birational representation of $S_3$ on the regular jet locus, localised at the role denominators.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0245 · Full bidegree channel spectrum resolves the S^(n-2,2)/V4 shape at n=4, rank 2 (CALC-26)** — Setup n=4: off-diagonal Hessian H_c decomposes into S4-isotypics via three pair-partitions A=12|34,B=13|24,C=14|23: triv (sum of all 6 entries), std=S^(3,1) (within-partition differences), S^(2,2) (2-dim, partition-sum differences). Computing all 9 channel numerators kappa-hat_{r;p,q} (r=1,2,3), Jacobian w.r.t. pure-S^(2,2) deformation (epsilon,eta) has RANK 2 (full) -- the full bidegree channel spectrum resolves the S^(2,2) shape. Pure-self channels k_{r;0,r} are CONSTANT (genuinely shape-blind); coupling channels with p>=1, across all orders, carry the shape. Prediction 'scalars are blind to the shape' REFUTED for the full spectrum (true only for one scalar).
Tag: "computer-verified, exact Q, rank 2. Refutes Claude's standing 'channels blind to shape' claim (CALC-23/25 framing)."
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0287 · Gradient/Hessian transformation under role permutation** — Under pure coordinate role permutation, $$ g\mapsto P_\sigma g, \qquad H\mapsto P_\sigma H P_\sigma^T. $$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0313 · I.7a Solvability wall, all n** — Derived series measured on own commutators: S₃,S₄ solvable; **S₅ stalls at A₅**. `S₄" = V₄` = the shape-quotient kernel — one structure, three appearances. `[computer-verified]`. CALC-11.
Tag: "[computer-verified]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0344 · Invariant Preservation** — Let $\varphi$ be a function on well-posed DBP triples. (i) $K$ is $\mathcal{T}$-invariant: $K(\mathcal{T}_\sigma(\tau)) = K(\tau)$ for all $\sigma \in S_3$. (ii) If $\varphi$ factors through $K$, then $\varphi$ is a DBP invariant. (iii) If $\varphi$ is coupling-structural and a DBP invariant, then $\varphi$ factors through~$K$. (iv) The DBP invariants that do not factor through $K$ are precisely the value-symmetric functions.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0391 · L5 resolved — channels are genuine invariants of the DBP structure** — The earlier worry (channels move under the O(n) frame gauge, ∴ "irreducibly gauge-relative") was the wrong posture. The full O(n) is **not a symmetry of a DBP system** — it scrambles directive, substrate, and product, which are physically distinct *by construction*. The channels are invariant under the actual symmetry group (S₃ role permutations + signs; §7), and look like gauge only if you discard the very distinction that defines a DBP. Verified: a generic rational rotation `R ∈ O(3)` keeps `σ₂ = −3/49` and `σ₁`'s numerator while the channels move to `(−961, −3627, 2713)/30625` (still summing to −3/49); a permutation leaves them fixed. **So the DBP coordinate frame is the physical section, not a canonicalising one, and the channels are genuine invariants of the DBP-structured surface.**
Tag: "[MEASURED + ANALYTIC]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0401 · Linear domains** — For couplings with $\kappa = 0$ (linear), $K$ is constant across parameter space. There are then no non-trivial coupling-structural invariants, and the $\mathcal{T}$-invariants are exactly the value-symmetric functions: linear couplings carry no coupling-structural diagnostic content. This is the case the abandoned "$K$ separates orbits" argument could not cover, and the reason the coupling-structural qualifier in part~(iii) is load-bearing.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0417 · Minimal faithful carrier construction** — augmented Jacobian rank 6 → FAITHFUL. So the minimal faithful carrier = 4 magnitudes + 2 shape (the (2,2) doublet) = 6 = dim(second jet); the full 12 components of (A) are redundant.
Tag: "[computer-verified]."
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0432 · n=4 aliasing-locus conjecture (rank-drop = discriminant Delta_n) REFUTED (CALC-28)** — Rank-drop of a 3x2 Jacobian (rank<=1) is codimension 2, while Delta_n / role-degeneracy {g_i=g_j} is codimension 1 -- different dimensions, can't coincide; generic GCD=1 confirms no clean hypersurface factor. Category error: Delta_n is an n=3 object, where the shape is absent. Conditional bridge survives on the std-free slice: once the std channel is quotiented out, the S^(2,2) shape's aliasing locus IS role degeneracy (base A -> g1-g3).
Tag: "computer-verified (GCDs across 5 bases) / proven (codim mismatch) / interpretation (conditional std-free bridge). Refutes the CALC-27-turn 'rank-drop = Delta_n' conjecture."
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0436 · n=4 faithfulness clinch: carrier (A) vs (C)** — $$dim(second jet) = 6.$$
carrier (A): R⁶ → R¹², rank 6 → FAITHFUL.
carrier (C): R⁶ → R⁴, rank 4 → NOT FAITHFUL. Codomain dim 4 < 6 ⇒ rank ≤ 4 everywhere ⇒ (C) is faithful nowhere (not merely on a degeneracy locus).
ker(J_C) is 2-dimensional; both kernel directions are visible to (A) (J_A · dir nonzero in 11/12 components each). The information (C) discards is exactly what (A) retains.
Tag: "[computer-verified] (ranks, exact) / [proven] (dimensional argument for (C)). Carrier (A) is forced by the completeness criterion."
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0444 · Necessity of value-plus-jet orbit for coupling-structural invariants (M_{1,1} counter-pressure)** — If the original `K` excludes values, then `M_{1,1}` is a coupling-structural DBP invariant that does **not** factor through `K`. Therefore the theorem is safest only when either: 1. `K` includes the value-plus-jet orbit, or 2. the allowed invariant class excludes all value-jet contractions. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0448 · Nonlinear domains** — For couplings with $\kappa > 0$ at generic operating points, the Jacobian $J_\oplus$ varies across parameter space. Therefore $K$ separates $S_3$-orbits outside a measure-zero set (by the identity theorem for analytic functions), and the coupling-structural qualification in part~(iii) is unnecessary there: the theorem reduces to the clean biconditional --- $\varphi$ is $\mathcal{T}$-invariant if and only if $\varphi$ factors through $K$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0483 · Part III dimension-threshold formula (scalars resolve the shape iff n≤4)** — **The clean separator between "scalars suffice" and "need the carrier/monodromy" is a DIMENSION THRESHOLD, not a discriminant locus.** With `n−1` scalar invariants `σ_r` and shape `dim = n(n−3)/2`:
"`
scalars resolve the shape  ⟺  n−1 ≥ n(n−3)/2  ⟺  n²−5n+2 ≤ 0  ⟺  n ≤ 4
"`
n=4: the full `σ_r` spectrum resolves the `(2,2)` shape (rank 2 — the V₄ accident is small enough). n≥5: rank-deficient by dimension alone. This **coincides with the carrier-faithfulness threshold** (faithful n≥5). `[proven]`. CALC-26/27.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0485 · Part III — rank-drop locus is codim 2** — The rank-drop locus is **codim 2** (≠ the codim-1 role-degeneracy `Δ_n`); no clean single-hypersurface aliasing locus. Conditional bridge survives only on the std-free slice. CALC-28.
Tag: "(unlabeled in bullet; carried under CALC-28)"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0504 · Part VII — "Rank-drop locus = Δ_n" refuted** — "Rank-drop locus = Δ_n" (CALC-27-turn conjecture) — REFUTED by CALC-28 (codim 2 vs codim 1; category error). Conditional bridge survives only on the std-free slice.
Tag: "REFUTED"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0505 · Part VII — "Scalars blind to shape, need monodromy" corrected** — "Scalars blind to shape, need monodromy" (CALC-23/25 framing) — CORRECTED by CALC-26/27: the full `σ_r` spectrum resolves the shape iff n≤4 (dimension threshold, Part III). True only for a single scalar, or for n≥5.
Tag: "CORRECTED"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0508 · Passive role permutations are trivial** — For a permutation matrix `P_σ`, `(g,H) ↦ (P_σ g, P_σ H P_σᵀ)` is a passive relabelling. Since `diag(P_σ H P_σᵀ) = P_σ diag(H) P_σᵀ`, the self/coupling split is equivariant and
C_r(P_σ g, P_σ H P_σᵀ) = C_r(g, H).      [MEASURED]
The passive Sₙ orbit collapses to a singleton — a covariance check, not an invariant. The nontrivial role action is **active recharting** (§9): solving the relation in a different output role changes the defining function, hence induces a gauge transport.
Tag: "[MEASURED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0509 · Passive role permutations are trivial (equivariance of self/coupling split)** — For a permutation matrix $P_\sigma$,
$$(g,H)\mapsto(P_\sigma g,P_\sigma HP_\sigma^T)$$
is only a passive coordinate relabelling. Since
$$\operatorname{diag}(P_\sigma HP_\sigma^T)$$
$$=P_\sigma\operatorname{diag}(H)P_\sigma^T,$$
the self/coupling split is equivariant. Hence
$$\boxed{C_r(P_\sigma g,P_\sigma HP_\sigma^T)=C_r(g,H)}$$
up to label order. The passive $S_n$ orbit collapses to a singleton. It is a covariance check, not a new invariant.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0515 · Placement in Theorem 8.1′ (order-2 projection)** — Theorem 8.1′ (orbit/quotient form): a local order-r function φ is a **DBP invariant ⟺ φ factors through the S₃ role-jet orbit** `𝔎_r⁺ = Orb_{S₃}(D,S,P, jʳ(⊕))`. The orbit is the universal carrier of all local DBP invariants; coupling-structural invariants are exactly the orbit functions that do **not** descend to the value-only quotient `(D,S,P)/S₃`.
**This curvature reduction is the order-2 projection of that theorem.** At `r = 2` the carrier is the orbit of `(g, H)` under the role action; its invariant quotient is the shape-operator spectrum `{σ_1, …, σ_{n−1}}` (parity-split per §4), and the channel decomposition is a *section of the gauge fiber over* `σ_{n−1}` (and over each σ_r).
Tag: "[+ADDED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0525 · Proof of Active Role-Jet Orbit Theorem** — The maps $\mathcal T_\sigma$ define an action of $S_3$ on the regular active-role locus. By definition a DBP invariant is constant on its orbits. The quotient map $\pi$ identifies exactly the elements lying in the same orbit; hence a functional is constant on active role orbits iff it factors uniquely through the quotient. The value-plus-jet statement is identical with $X_r^{+}$. The quotient step is formal; the mathematical content is the prior construction of the active finite-jet action, in which the representatives in different output roles are rational inverse-function transforms, not passive relabellings.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0526 · Proof of faithful coupling carrier** — With $\kappa_{c,P}=-B^2/q_0^2$, $\kappa_{c,D}=-(Ab-aB)^2/(a^2q_0^2)$, $\kappa_{c,S}=-(Ca-bB)^2/(b^2q_0^2)$ and $q_0$ independent of $(A,B,C)$, the Jacobian has a single nonzero entry in the first column (from $\kappa_{c,D}$) and in the third column (from $\kappa_{c,S}$). Expanding and simplifying gives the stated determinant; the factorisation is $8\Lambda_P\Lambda_D\Lambda_S/q_0^6$ on substituting $Ab-aB=a\Lambda_D$, $Ca-bB=b\Lambda_S$, $B=\Lambda_P$. Full column rank is equivalent to a nonzero determinant, and a nonzero Jacobian gives a local diffeomorphism, hence local orbit separation; the completeness criterion then applies. The identity was confirmed in exact symbolic arithmetic.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-1696 · rational finite-jet action (prop:rationalaction)** — At orders one and two, active output-chart recharting is a rational $S_3$ action whose denominators are powers of the relevant first derivatives. At each fixed finite order the same conclusion follows recursively from the finite inverse-function theorem.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0551 · Rationality closure of role transposition** — If `a,b ∈ ℚ` and `ab ≠ 0`, every role-transposed first derivative is again in `ℚ`. Role transposition itself is an exact rational operation. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0852 · Role S3 vs monodromy S3 non-identification** — role S3 != monodromy S3
verdict: no_canonical_comparison_map
Tag: "closed"
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0579 · Role-transposition invariance of $K_G$ (application of Theorem 8.1)** — By Theorem 8.1, $K_G$ is invariant under all six permutations of the role assignment: whether a test station measures by sweeping one variable and inferring another, or fixes one and varies a second while back-calculating the third, the $K_G$ value returned is identical.
Tag: "by Theorem 8.1 of the Directive-Based Products Framework"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0580 · Role-transposition invariance of $K_G$ (patent application of Theorem 8.1)** — By Theorem 8.1, $K_G$ is invariant under all six permutations of the role assignment, whichever variable a test station sweeps, fixes, or back-calculates; this eliminates test-setup dependence from a manufacturing screen, since different factory configurations produce the same geometric fingerprint for the same component.
Tag: "By Theorem 8.1 of the Directive-Based Products Framework (referenced, not restated/proved in this document)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`

**U-0596 · Second-order S_3 group relations** — These formulas satisfy $$ t^2=e, \qquad s^2=e, \qquad (st)^3=e. $$ So the order-2 role action is again an exact rational `S_3` representation. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0619 · Standing conclusion 1: n=4 carrier forced to the 12-component pair-resolved object** — The n=4 coupling carrier is forced to be the 12-component pair-resolved object (faithfulness, CALC-06). Also appears in `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0620 · Standing conclusion 2: A_c is the n=3 shadow** — A_c is the n=3 shadow: S3 is the unique role count whose carrier collapses to a single nontrivial irrep.
Tag: "proven"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0621 · Standing conclusion 2: A_c is the n=3 shadow / S3 unique collapse** — A_c is the n=3 shadow: S₃ is the unique role count whose carrier collapses to a single nontrivial irrep.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0622 · Standing conclusion 4: minimal faithful carrier = 6 components** — $$Minimal faithful carrier = 4 magnitudes + (2,2) shape doublet = 6 components.$$ Also appears in `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`.
Tag: "[computer-verified]"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0624 · Standing conclusion 7: solvability wall measured on own commutators** — Derived series of S3 [6,3,1], S4 [24,12,4,1] solvable; S5 [120,60] stalls at A5. S4" = V4 = the carrier's shape-quotient kernel. Carrier-shape is the finer reading of the normal-subgroup lattice -- it transitions at n=3->4 (solvability blind) as well as n=4->5.
Tag: "computer-verified"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0649 · Theorem 8.1 (coupling kernel factorisation under S₃)** — Theorem 8.1 establishes that the coupling kernel factorises under the S₃ action, which is a necessary condition for the analogy to be substantive.
Tag: "established (cited from Lloyd 2026a, Theorem 8.1)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-1254 · Third-order Euler consistency gate identity** — The third-order consistency gate is $$ \mathcal E_3\mathcal E_1=\mathcal E_2^2-2\mathcal E_1\mathcal E_2. $$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-1270 · Universal property of the orbit quotient map** — The quotient map $$ \pi:X\to X/G $$ has the universal property that a function `φ:X→Y` is constant on `G`-orbits iff there exists `ψ:X/G→Y` such that $$ \phi=\psi\circ\pi. $$ Here `X` is the local jet space, or the value-plus-jet space. The orbit kernel is exactly the quotient datum. No informal dichotomy is needed. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

### Definitions and notation

**U-1582 · active chart-jet carrier** — The group $G_{\mathrm{act}}=S_3$ acts by re-solving the same relation in each output coordinate and transporting the jet by the finite inverse-function theorem. The carrier is $$ \mathcal O_r(x)=G_{\mathrm{act}}\cdot J_r(x). $$ Retaining coordinate values gives $$ \mathcal O_r^+(x) =G_{\mathrm{act}}\cdot(x_1,x_2,x_3,J_r(x)). $$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1584 · active-recharting invariant** — A function $\phi:X_r\to Y$ is an order-$r$ active-recharting invariant if $$ \phi(\mathcal T_\sigma\xi)=\phi(\xi) $$ for every $\sigma\in S_3$ wherever both sides are defined.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0010 · ActiveCurvRoleSpec_2(f)** — $$\boxed{\operatorname{ActiveCurvRoleSpec}_2(f)= \left\{ C_\rho: \rho\in\{P|D,S,\ P|S,D,\ D|P,S,\ D|S,P,\ S|D,P,\ S|P,D\} \right\}.}$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0050 · Centrifuge Outputs (natural coupling, degeneracy pattern, complexity class, resolution limits)** — (a) The natural coupling: the role assignment producing the lowest holonomy residue, the most stable recursive closure, and/or the most geometrically informative K_G values. This is the assignment most consistent with the system's inherent structure. (b) The degeneracy pattern: which role assignments are degenerate and which are well-defined. The number and pattern of degenerate configurations characterise the coupling complexity: - 0 degenerate: fully invertible coupling (rare); - 2–4 degenerate: typical for nonlinear couplings; - 5–6 degenerate: highly constrained or over-determined coupling. (c) The coupling complexity class: determined from the Hessian determinant as described in Method 1. (d) Resolution limits: if the coupling kernel values (particularly kappa) collapse to zero for specific variable assignments, this indicates a decomposition at which the geometric content vanishes -- a structural limit of the diagnostic at that configuration.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-1443 · Channel-isotropic stratum / CHANNEL_ISOTROPIC token** — Existing token: `CHANNEL_ISOTROPIC`. Use it for loci such as `Λ_ρ = 0` where the fingerprint rank drops or the role-channel orbit loses faithfulness in the certified sense. Also appears in `cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`.
Tag: "definition"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-0117 · Coupling kernel** — The *coupling kernel* $K(\tau)$ of a well-posed triple $\tau = (D, S, P)$ is the tuple $K = (K_{\mathrm{spec}},\; K_{\mathrm{hol}},\; \kappa)$, where: $K_{\mathrm{spec}}$ is the spectral data of $\oplus$ at the operating point (including the Jacobian $J_\oplus = (\partial P/\partial D,\; \partial P/\partial S)$ and higher-order derivative data), $K_{\mathrm{hol}}$ is the holonomy residue from the full role cycle $D \to S \to P \to D$, $\kappa \in [0,1]$ is the intrinsic nonlinearity parameter. $K$ captures the local coupling-relational content of the triple: how $D$, $S$, and $P$ are related through $\oplus$ and its derivatives at the operating point.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0125 · Coupling-structural** — A function $\varphi$ on well-posed triples is *coupling-structural* if it cannot be expressed as a function of the unordered multiset $\{D, S, P\}$ alone. That is, there is no function $g$ such that $\varphi(D, S, P) = g(\{D, S, P\})$ for all well-posed triples $(D, S, P)$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0146 · DBP invariant** — A function $\varphi$ on well-posed triples is a *DBP invariant* if $\varphi(\tau) = \varphi(\mathcal{T}_\sigma(\tau)) \quad \text{for all } \sigma \in S_3.$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0216 · Exponent normal ℓ for power-law coupling P=D^mS^n** — P=D^mS^n, pass to log coordinates: \log P=m\log D+n\log S. The exponent normal is \ell=(-m,-n,1). (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0221 · Factors through K** — A function $\varphi$ *factors through $K$* if there exists a function $\psi$ such that $\varphi(\tau) = \psi(K(\tau))$ for all well-posed $\tau$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0224 · Fault detection criterion** — Fault detection occurs when any invariant fails to close: |φ_i − φ_j| > ε for some threshold ε and some i ≠ j.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0250 · Gate F — exact invariance criterion** — For a candidate scalar `φ`, compute $$ \{\phi(\mathcal T_\sigma\tau):\sigma\in S_3\}. $$ Then: DBP invariant iff the six exact values are equal. No tolerance. No numerics. Exact fractions only. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0263 · Gauge transport vectors G_{P->D}, G_{P->S}** — $$\boxed{G_{P\to D}=C_D-C_P, \qquad G_{P\to S}=C_S-C_P.}$$
This records how graph normalization moves curvature between pure coupling and pure self while preserving total $K$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0264 · Gauge-normal carrier O and Lambda** — $$O_ij = H_ij - g_i H_jj/(2g_j) - g_j H_ii/(2g_i)$$
$$Lambda_{k,{j,l}} = O_jk + O_kl - O_jl$$
Tag: "standing"
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0304 · Holonomy channel K_hol** — The holonomy channel $K_{\mathrm{hol}}$ is the residue from cycling through all three transpositions in sequence ($D\to S\to P\to D$): from the measured $D$, compute $S$, then $P$ from that $S$, then recompute $D$ from that $P$, and compare to the original measured $D$. In a linear, healthy system the cycle closes exactly ($K_{\mathrm{hol}}=0$); in a nonlinear or faulted system it accumulates a measurable residue.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0352 · jet carrier (active role-jet orbit)** — Let $J_r(x_0)$ be the order-$r$ jet of the chosen local graph representative at $x_0$. The active order-$r$ role-jet orbit is $\mathfrak R_r(x_0)=G\cdot J_r(x_0)$, where the action is active role recharting. Retaining the coordinate values gives the value-plus-jet orbit $\mathfrak R_r^{+}(x_0)=G\cdot(x_0,J_r(x_0))$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0353 · Jet notation and q0** — For a graph $P=f(D,S)$ we write the first and second jet as $(a,b,A,B,C)=(f_D,f_S,f_{DD},f_{DS},f_{SS})$ and set $q_0=1+a^2+b^2$; for the implicit relation $F=P-f$ one has $g=\nabla F$ and $q_0=g^{\mathsf T}g$, so the graph normaliser and the implicit gradient norm coincide in the graph gauge. We distinguish two "three-channel" structures and never conflate them: the channel *types* $\kappa_c,\kappa_{\mathrm{int}},\kappa_s$ (coupling, interaction, self) decompose $K_G$ *within one chart*; the chart-indexed coupling channels $\kappa_{c,\rho}$, $\rho\in\{P,D,S\}$, are the coupling type evaluated in the three output-role *charts*, and the anisotropy $\mathcal{A}_c$ is their spread.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0404 · Local chart P=f(D,S) with a=f_D, b=f_S; well-posedness ab≠0** — P=f(D,S), with a=f_D, \qquad b=f_S. Full role well-posedness requires $$ a\neq 0, \qquad b\neq 0, $$ because solving for `D` and solving for `S` both use inverse-function denominators. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0405 · Local DBP graph and jet notation a,b,A,B,C** — $$P=f(D,S),$$
write
$$a=f_D,$$
$$\qquad$$
$$b=f_S,$$
$$\qquad$$
$$A=f_{DD},$$
$$\qquad$$
$$B=f_{DS},$$
$$\qquad$$
$$C=f_{SS}.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0406 · local DBP invariant** — Let $X_r$ be the order-$r$ jet space on the regular role locus and $Y$ any target set. A functional $\phi:X_r\to Y$ is an order-$r$ DBP invariant if $\phi(\mathcal T_\sigma\xi)=\phi(\xi)$ for all $\sigma\in S_3$ wherever both sides are defined. For value-plus-jet invariants, replace $X_r$ by $X_r^{+}$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0443 · Named coupling channels $\Lambda_P,\Lambda_D,\Lambda_S$, coupling carrier $O$, anisotropy scalar $\Ac$** — Define the output-role mixed numerators
$$\Lambda_P=B,\qquad$$
$$\Lambda_D=\frac{Ab-aB}{a},\qquad$$
$$\Lambda_S=\frac{Ca-bB}{b},$$
so that the chart-indexed coupling channels are $\kappa_{c,\rho}=-\Lambda_\rho^2/q_0^2$ for $\rho\in\{P,D,S\}$. The coupling carrier is $O=(\kappa_{c,P},\kappa_{c,D},\kappa_{c,S})$. The role anisotropy scalar is
$$\mathcal{A}_c=(\kappa_{c,P}-\kappa_{c,D})^2+(\kappa_{c,D}-\kappa_{c,S})^2+(\kappa_{c,S}-\kappa_{c,P})^2,$$
which vanishes exactly when all three output-role coupling channels agree.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0465 · Output-role anisotropy diagnostic A_c** — $$\boxed{\mathcal A_c= (\kappa_{c,P}-\kappa_{c,D})^2+ (\kappa_{c,D}-\kappa_{c,S})^2+ (\kappa_{c,S}-\kappa_{c,P})^2.}$$
It vanishes exactly when all three output-role coupling channels agree.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0467 · OutputRoleCurvSpec(f)** — The three output roles `{P, D, S}` are the three `κ_int = 0` points on the gauge orbit, all sharing K_G:
$$OutputRoleCurvSpec(f) = {C_P, C_D, C_S}      (input swaps collapse 6 ordered charts → 3 spectra).   [MEASURED]$$ Also appears in `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`.
Tag: "[MEASURED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0468 · OutputRoleCurvSpec_2(f)** — $$\boxed{\operatorname{OutputRoleCurvSpec}_2(f)=\{C_P,C_D,C_S\}.}$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0523 · $P$-role excess diagnostic $E_P$** — $$E_P=\kappa_{c,P}-\tfrac12(\kappa_{c,D}+\kappa_{c,S}),$$ detecting whether the declared $P$-role is geometrically special relative to the two inverse roles.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0510 · PassiveCurvCov(F)** — $$\boxed{\operatorname{PassiveCurvCov}(F)= \left[ \operatorname{ChannelSpectrum}(P_\sigma g,P_\sigma HP_\sigma^T) =\operatorname{ChannelSpectrum}(g,H) \right]_{\sigma\in S_3}.}$$
This is a sanity check, not an invariant generator.
Tag: "sanity check, not an invariant generator"
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-1177 · Projective normal coordinates (u,v,w)** — $$g=(F_D,F_S,F_P)=(-a,-b,1). Let (u,v,w)=(-a,-b,1).$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0560 · Referenced CurvRoleSpec (prior construction, judged tautological)** — That makes the written `CurvRoleSpec` tautological, not a new role diagnostic.
Tag: "tautological"
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0561 · Refusal tokens for role-chart failure** — Tokens such as `ROLE_CHART_UNAVAILABLE` and `CHANNEL_ISOTROPIC` are named and witnessed
Tag: "named and witnessed"
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0563 · Regular active-role locus (\Reg_1, \Reg_r)** — Define the first-order regular role locus
$$\mathrm{Reg}_1=\{x\in U: F(x)=0,\ F_D(x)F_S(x)F_P(x)\ne0\},$$
and more generally let $\mathrm{Reg}_r$ denote the locus on which all output charts needed for the order-$r$ active role object exist. In graph form $P=f(D,S)$ with $a=f_D,\ b=f_S$, full first-order active recharting is defined where
$$a\ne0,\qquad b\ne0 .$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0571 · Retired scalar-blindness thesis, corrected form** — $$full sigma_r spectrum resolves shape iff n <= 4$$
single scalar aliases shape at every n
$$n >= 5 requires carrier-level structure by dimension$$
Tag: "corrected"
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0578 · Role transposition (the $S_3$ action on well-posed triples)** — The transposition operator $\mathcal T$ is the $S_3$ action on well-posed triples: each $\sigma\in S_3$ reassigns which value occupies which of the three roles while preserving $D\oplus S=P$. The six elements correspond to the six ways of reading the coupling equation, e.g. $e:(D,S,P)$, the input swap $(S,D,P)$, and the two further transpositions solving for $D$ or $S$ as output; the precise form of each depends on the coupling, but every $\mathcal T_\sigma$ permutes the roles while maintaining $D\oplus S=P$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0581 · Role-coupling mixed numerators Lambda_P, Lambda_D, Lambda_S** — $$\Lambda_P=B,$$
\Lambda_D={Ab-aB\over a}={b\over a}A-B,
$$\Lambda_S={Ca-bB\over b}={a\over b}C-B.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0586 · role_orbit_fingerprint named operation** — `role_orbit_fingerprint` — canonical exact hash of a coupling point. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0588 · RoleChartCurvJet(f)** — $$\boxed{\operatorname{RoleChartCurvJet}(f) = \left\{ (\rho,\alpha_\rho,\beta_\rho,L_\rho,M_\rho,N_\rho,C_\rho) :\rho\in S_3 \right\}.}$$
Tag: "honest sixfold object"
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0589 · RoleChartCurvJet_2(f)** — $$\boxed{\operatorname{RoleChartCurvJet}_2(f)= \left\{ (\rho,\alpha_\rho,\beta_\rho,L_\rho,M_\rho,N_\rho,C_\rho) \right\}_{\rho\in S_3}.}$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0612 · Singular strata typology** — The active maps are defined only where their denominators are nonzero. Where a required denominator vanishes the corresponding output chart does not exist, and the correct object is a typed singular stratum, not a coerced scalar. Typical cases:
$$\begin{enumerate}$$
\item a coordinate cannot be solved locally as output;
$$\item a projective normal coordinate vanishes;$$
$$\item a curvature denominator degenerates;$$
\item a requested channel representative is not defined in the chosen frame.
$$\end{enumerate}$$
A singular stratum may encode a symmetry, a boundary, a chart failure, or a refusal condition; in all cases it is part of the role-jet structure rather than an exception to be removed.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0614 · Six ordered role charts** — P|D,S,
$$\quad$$
P|S,D,
$$\quad$$
D|P,S,
$$\quad$$
D|S,P,
$$\quad$$
S|D,P,
$$\quad$$
S|P,D.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0616 · Spectral channel K_spec** — The spectral channel (K_spec): The eigenvalues, singular values, or transfer function of the coupling viewed as a linear map. In electrical systems, this is the impedance spectrum Z(ω). This channel is computed by linearising the coupling at the measured operating point and extracting spectral data using standard linear algebra methods (eigendecomposition, singular value decomposition, or Fourier analysis).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0682 · Value-symmetric** — A function $\varphi$ on triples is *value-symmetric* if $\varphi(D,S,P) = \varphi(\pi(D,S,P))$ for every permutation $\pi$ of the three values, regardless of coupling. Equivalently, $\varphi$ depends only on the unordered multiset $\{D, S, P\}$, or equivalently, $\varphi$ factors through the elementary symmetric polynomials $e_1 = D + S + P$, $e_2 = DS + DP + SP$, $e_3 = DSP$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

### Formulas, constructions, examples, worked results, and open leads

**U-0014 · Alternating (anti-Reynolds) projection A[m]** — \mathcal A[m]={1\over 6}\sum_{\sigma\in S_3}\operatorname{sgn}(\sigma)m(\mathcal T_\sigma\tau). `A[m]` is a signed role detector. Squaring it gives an invariant. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0016 · Anisotropy as squared norm of standard-irrep part, $\Ac=3\lVert P_{\mathbf 2}O\rVert^2$** — Under the permutation action of the role $S_3$ on $O\in\mathbb R^3$ (permuting the three components), $\mathbb R^3$ splits as trivial $\oplus$ standard, and a direct computation gives $\mathcal{A}_c=3\,\lVert P_{\mathbf 2}O\rVert^2$, the squared norm of the standard-irrep part: $\mathcal{A}_c$ is the intrinsic isotropy defect of the coupling carrier.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0027 · Boxed compact-form summary statement** — $$\boxed{\ *DBP invariant data is carried by the active role-jet orbit;*\ *DBP channel data is the fibre over its invariant reduction.*}$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0049 · Centrifuge operation / S₃ group structure** — The centrifuge operation evaluates K_G under all permutations of variable roles. For three variables, this produces six values whose pattern of degeneracies and ratios encodes coupling topology. The permutation group S₃ acts on the coupling equivalence classes, and the coupling kernel factorises under this action (Theorem 8.1 in [Lloyd, 2026a]).
Tag: "established (references Theorem 8.1 in Lloyd 2026a); relationship to curvature decomposition "partially explored"; whether centrifuge spectrum contains geometric information beyond scalar K_G is an open question"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0067 · ChannelSpectrum invariance under S_3** — $$\boxed{\operatorname{ChannelSpectrum}(P_\sigma g,P_\sigma HP_\sigma^T) = \operatorname{ChannelSpectrum}(g,H)}$$
for every $\sigma\in S_3$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0082 · Claim 7** — A method for validating the diagnostic configuration of a system with three measured quantities, comprising testing all possible assignments of said quantities to three defined roles, computing the diagnostic for each assignment, and identifying the natural coupling as the assignment producing the most stable and informative diagnostic.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0112 · Coupling carrier / A_c retrodiction — THE GATE (CALC-02)** — $$kappa_c^(P) = -25/196; kappa_c^(D) = -1/441; kappa_c^(S) = -1/49; A_c = (kappa_P-kappa_D)^2 + (kappa_D-kappa_S)^2 + (kappa_S-kappa_P)^2 = 42793/1555848 <- target hit exactly.$$
Tag: "computer-verified"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0118 · Coupling operation ⊕** — Defining a coupling operation that mathematically relates the three components through the equation D ⊕ S = P, where ⊕ is a domain-specific coupling satisfying defined formal properties including bilinearity, well-posedness, completeness, invariant preservation, and coupling dependence.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0127 · Coupling-structural invariant kernel 𝔎_r(τ)** — $$\mathfrak K_r(\tau)$$
=
$$\operatorname{Orb}_{S_3}\big(j^r(\oplus)_\tau\big)$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0130 · Cross-role identities equating total curvature K** — A(Ab^2-2abB+a^2C)-(Ab-aB)^2=a^2(AC-B^2),
and
$$C(Ca^2-2abB+b^2A)-(Ca-bB)^2=b^2(AC-B^2),$$
prove that all three output-role charts have the same total Gaussian curvature $K$, as they must.
Tag: "prove"
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0136 · CurvRoleSpec(F) role-orbit curvature spectrum** — $$\operatorname{CurvRoleSpec}(F)=$$
$$\left\{$$
$$\operatorname{ChannelSpectrum}(P_\sigma g,P_\sigma HP_\sigma^T):$$
$$\sigma\in S_3$$
$$\right\}.$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0954 · $D$-output chart derivatives ($q_P,q_S,q_{PP},q_{PS},q_{SS}$)** — $$q_P=\frac1a,\quad q_S=-\frac ba,\quad q_{PP}=-\frac{A}{a^3},\quad q_{PS}=\frac{Ab-aB}{a^3},\quad q_{SS}=\frac{-Ab^2+2abB-a^2C}{a^3}.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0955 · $D$-output curvature tuple $C_D$** — $$C_D=\left(K,\ -\frac{(Ab-aB)^2}{a^2q_0^2},\ \frac{A(Ab^2-2abB+a^2C)}{a^2q_0^2},\ 0\right).$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0935 · D-output (directive) chart** — the $D$-output chart solves
$$D=q(P,S),$$
and uses
$$F_D(P,S,D)=D-q(P,S).$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0148 · DBP-structure correspondence table** — Role-labelled channels <-> Focus-labelled charge distances (STRUCTURAL LINK); Passive S_k relabelling <-> Permutation of foci/charges (EXACT SYMMETRY); Active role recharting <-> Solving/eliminating through a chosen charge/focus branch (EXPLORATORY); Sign/gauge transport <-> Signed-distance sheet changes (EXPLORATORY); Collapsing divisors <-> BPS, discriminant, and entropy branch divisors (DIRECT TEST TARGET); Inverse-channel local curvature <-> Local geometry near wall/discriminant strata (EXPLORATORY); Canonical invariant reduction <-> Passage to symmetric functions and reflection quotient (STRONG STRUCTURAL LINK).
Tag: "STRUCTURAL LINK / EXACT SYMMETRY / EXPLORATORY / DIRECT TEST TARGET / STRONG STRUCTURAL LINK"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-0151 · Degeneration strata typing for RoleChSpec fingerprint** — Degeneration strata now two, both witnessed: `ROLE_CHART_UNAVAILABLE` (a=0 / b=0) and `CHANNEL_ISOTROPIC` (Λ_ρ=0, rank drop).
Tag: "witnessed"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-0946 · DegSpec for multiplication P=DS** — For `P=DS`, `(m,n)=(1,1)`, \operatorname{DegSpec}(1,1)=\{2,2,0,0,0,0\}. The forward chart is degree `2`; inverse charts such as `D=P/S` are degree `0`. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0152 · Denominator power pattern across jet orders** — Thus the role-transposition tower continues rationally. The denominator pattern is the multivariate inverse-function pattern: third order lands over `a^5`; second order over `a^3`; first order over `a`. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0952 · Diagonal-permutation identity** — $$\operatorname{diag}(P_\sigma H P_\sigma^T)=P_\sigma\operatorname{diag}(H)P_\sigma^T,$$
so
$$H_s\mapsto P_\sigma H_sP_\sigma^T,$$
$$\qquad$$
$$H_c\mapsto P_\sigma H_cP_\sigma^T.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0196 · Exact-ℚ probe implementation for first/second-order role maps and projective invariants** — Python module defining s1 (first-order input swap), t1 (role swap D<->P for chart D=q(P,S), raising ZeroDivisionError when a=0), s2 and t2 (second-order analogues), compose, assert_s3_jet2 (checks s2∘s2=id, t2∘t2=id, (s2∘t2)^3=id), and first_projective_invariants(a,b) returning I1, I2, Delta computed via e1=1-a-b, e2=ab-a-b, e3=ab with a ZeroDivisionError guard when e3=0. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0204 · Example 2: Nonlinear Junction Fault (Nonlinear Regime)** — System: DC circuit containing a semiconductor junction. Sensor data: V = 0.65 V, I = 72 mA. Step 2 — Triple identification: D = V = 0.65 V, S = device characteristic, P = I = 72 mA. Step 8 — Coupling kernel (cyclic test): Execute the full role cycle D → S → P → D. Station 1: Given V and device, compute I = 72 mA. Consistent with measurement. Station 2: Given I and V, recover device parameters. Single operating point insufficient for unique recovery — equivalence class returned. Station 3: With recovered parameters (finite precision), recompute V. Result: V ≈ 0.47 V. Holonomy residue: K_hol = |0.65 − 0.47| = 0.18 V. κ is computed as large (exponential nonlinearity). Power invariant drift: from 46.8 mW to 33.9 mW (27.6% degradation per cycle). Step 9 — Fault classification: Large holonomy residue indicates strongly nonlinear coupling. If this system were expected to be operating linearly (e.g., in a forward-biased regime well above the knee), the holonomy magnitude diagnoses the degree of nonlinear deviation. If the holonomy exceeds expected bounds for the component, this indicates junction degradation or operating point drift.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0206 · Example 3: Centrifuge Validation (Landau system)** — System: The same Landau system as Example 2, with variables (phi, T, h). Centrifuge result: 6 role assignments tested. The natural coupling is D = T, S = phi, P = h (temperature drives the order parameter through the field). 4 of 6 configurations are degenerate. The non-degenerate configurations correspond to the physically meaningful role assignments.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0997 · Example: generic exact jet a=5,b=7,A=2,B=3,C=4** — $$a=5,$$
$$\qquad b=7,$$
$$\qquad A=2,$$
$$\qquad B=3,$$
$$\qquad C=4.$$
Then
$$q_0=75,$$
$$\qquad K=-{1\over 5625}.$$
The product-output chart gives
$$C_P=$$
$$\left($$
$$-{1\over5625},$$
$$-{1\over625},$$
$${8\over5625},$$
0
$$\right).$$
The directive-output chart gives
$$C_D=$$
$$\left($$
$$-{1\over5625},$$
$$-{1\over140625},$$
$$-{8\over46875},$$
0
$$\right).$$
The substrate-output chart gives
$$C_S=$$
$$\left($$
$$-{1\over5625},$$
$$-{1\over275625},$$
$$-{16\over91875},$$
0
$$\right).$$
So the active chart orbit is nontrivial, but only across output roles. The passive coordinate orbit would have returned the same tuple six times.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0215 · Exponent discriminant Δ_ℓ** — $$\Delta_\ell=(m-n)^2(m+1)^2(n+1)^2. This detects exponent-role degeneracy.$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-1009 · Exponent-pair orbit ℰ(m,n)** — $$\mathcal E(m,n)=$$
$$\left\{$$
(m,n),
(n,m),
$$\left({1\over m},-{n\over m}\right),$$
$$\left(-{n\over m},{1\over m}\right),$$
$$\left(-{m\over n},{1\over n}\right),$$
$$\left({1\over n},-{m\over n}\right)$$
$$\right\}.$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0230 · Fingerprint Jacobian closed form (RoleChSpec)** — fingerprint Jacobian in closed form, det = `8·Λ_P·Λ_D·Λ_S / q0^6` — rank 3 exactly off the channel-isotropy loci `Λ_ρ = 0` (sharper corollary from the 2026-06-28 foundational paper; the r=1 minor stands as the characteristic-aware complement).
Tag: "Witness re-based 2026-07-06 (A-008, RC-4 `3d7ed1bf`)"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-1761 · Finite two-jet witness attempt (negative)** — along the single kernel line tried, the only common return root of (C)(s) − C₀ is s = 0. The §7.3 criterion is the local-diffeomorphism / Jacobian test, so the infinitesimal kernel (CALC-06) already establishes the failure rigorously. A genuine finite pair requires solving the 2-dim fiber (C)(H) = (C)(H₀) (4 eqns, 6 unknowns) rather than a straight kernel line — deferred.
Tag: "[noted]."
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0232 · First inverse transposition (solve for the $S$-role)** — $S_{\mathrm{computed}} = P_{\mathrm{measured}} \ominus_D D_{\mathrm{measured}}$; the inverse operation $\ominus_D$ (stripping the $D$-role) is the partial inverse of $\oplus$ along the $D$ axis, guaranteed to exist by the completeness property under well-posedness.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-1021 · First scale-free jet invariant I_1** — $$I_1={e_1e_2\over e_3}$$
$$={ (1-a-b)(ab-a-b)\over ab},$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0234 · First-jet normal discriminant Δ_n** — $$\Delta_n=(u-v)^2(u-w)^2(v-w)^2$$
=(a-b)^2(a+1)^2(b+1)^2. `Δ_n=0` detects a nontrivial role stabilizer: equal input elasticities/sensitivities, or a derivative equal to the inverse-role boundary `−1`. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0241 · Forward transposition (solve for the $P$-role)** — $P_{\mathrm{computed}} = D_{\mathrm{measured}} \oplus S_{\mathrm{measured}}$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0242 · Frontier item F1 — order axis r: parity mapped, deeper order-r carrier open** — F1 -- Order axis r (largest blank by area)... PARTIALLY MAPPED in CALC-15: the channel bipolynomial generalised to all r (gated on keystone + A_c); parity law confirmed and explained ... The live order-axis target is now the order-r per-(chart, (r+1)-subset) coupling carrier (r x r coupling minor, degree-r/nonlinear), whose S_n-content could carry the deeper Specht modules S^(n-r,r).
Tag: "r=1..4 mapped; parity discharged; the deeper order-r carrier is an open design problem"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0821 · Frontier item F2 — role axis n and the solvability cliff, discharged in CALC-11** — The n=4 cleanliness is an exceptional-group accident... Import flag (Abel-Ruffini): the cannot-survive-to-n=5 reading is imported (classical Galois road), not produced on our path, and it mislabels the event -- our actual n=3->4 transition lives entirely inside the solvable region. DISCHARGED in CALC-11: the wall is now measured (derived series stalls at S5, on our own commutators), and the carrier transition is shown finer than solvability.
Tag: "the bare-S_n facts are proven group theory; solvability-as-right-reading is refuted at n=3->4; the carrier law is computer-verified at n=3,4,5"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1028 · Frontier item F3 — degeneracy loci: ranks reported, boundary varieties never factored** — Faithfulness reported rank at a generic point throughout. At n=3 we had the exact locus Lambda_P Lambda_D Lambda_S = 0 (four lines); at n=4 we never factored the degeneracy variety (the analog of 8 Lambda_P Lambda_D Lambda_S / q0^6 -- a 6x6 minor of J_A). The isotropy-locus dimension law dim Z_Sigma = 2-r is an n=3 statement, never lifted.
Tag: "generic ranks have; boundary varieties unmapped"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0757 · Gate A — first-order group law test** — For random exact rational `(a,b)` with `ab ≠ 0`, verify: $$ s^2=t^2=e, \qquad (st)^3=e. $$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0758 · Gate B — second-order group law test** — For random exact rational `(a,b,A,B,C)` with `ab ≠ 0`, verify the same identities using the second-order formulas. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-1810 · Gate C — third-order group law test** — For random exact rational third jets, verify the third-order formulas also satisfy the `S_3` relations. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-1031 · Gate D — power orbit pins** — For `P=D^mS^n`, pin: $$ \mathcal E(m,n)=
$$\left\{$$
(m,n),(n,m),(1/m,-n/m),(-n/m,1/m),(-m/n,1/n),(1/n,-m/n)
\right\}. $$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-1032 · Gate E — Euler tower pins** — For `P=D^mS^n`, verify in the forward chart: $$ \mathcal E_2/\mathcal E_1=m+n $$ when `m+n≠1`, and verify the third-order identity $$ \mathcal E_3\mathcal E_1=\mathcal E_2^2-2\mathcal E_1\mathcal E_2. $$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0252 · Gauge carrier O + transport law** — Gauge carrier O + transport law | PROVEN | 0 | yes (channels ≠ invariants) | yes (complete at order 2) | ADJACENT (gauge theory as concept; as diagnostic feature theory, fresh) | L0–L3 | The canonical representation. Admission A-002/A-007.
Tag: "PROVEN"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-1045 · Global completeness of the low-degree invariant set** — Global completeness of the low-degree invariant set | local tier CERTIFIED; global OPEN | 2 | Converts the sensor set from locally-certified to a completeness theorem — the spine of the credibility document. **Priority #2.** | L1, positioning
Tag: "local tier CERTIFIED; global OPEN"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-0299 · Healthy-system invariant closure identity** — In a healthy system satisfying the well-posedness condition: φ_1 = φ_2 = φ_3 for all φ ∈ I.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0303 · Higher-order transposition (rationality at every order)** — The active transposition $t=(D\;P)$ on the order-$r$ jet is obtained from $D=q(P,S)$ by the finite inverse-function theorem: each $q$-derivative is a rational function of the original $f$-jet with denominators a power of $a=f_D$. The first two orders are given in §3; the third-order reach proceeds identically, differentiating the relations $q_P=1/a$, $q_S=-b/a$ once more and substituting, so that every order-$r$ component lies in $\mathbb Q[\,\text{jet},a^{-1}]$ in agreement with §5. The input swap acts at every order by the index transposition $D\leftrightarrow S$, e.g.\ $s(a,b,A,B,C)=(b,a,C,B,A)$ at order $2$.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0309 · I.3 Gauge-normal form — the carrier IS the gauge-invariant Hessian quotient** — For regular `g`, every `H` has a unique gauge-normal representative (diagonal killed), off-diagonal = the obstruction
"`
O_ij = H_ij − g_i·H_jj/(2g_j) − g_j·H_ii/(2g_i) ,   Λ_{k,{j,l}} = O_jk + O_kl − O_jl
dim O = n(n−1)/2 = dim M^(n−2,2)   (carrier = framework's gauge-invariant Hessian quotient)
"`
`σ_r` are gauge-invariant; channels move inside `ker Σ` (zero-sum). `[proven + computer-verified]`. CALC-27 (Campaign H Lemma H1).
Tag: "[proven + computer-verified]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0312 · I.6 Finite two-state witness for the (2,2) shape** — Exact n=4 pair `H₀ ≠ H`, gauge-fixed (role-0 row = 0):
"`
H₀ = (H11,H22,H33)=(2,−1,3), (H12,H13,H23)=(1,−2,1)
H  = (H11,H22,H33)=(−2,−2,−6), (H12,H13,H23)=(2,−1,−1)
(C)(H₀) = (C)(H) = (6,33,33,54)  identical magnitude ;  (A) differs in all 12 comps
$$ΔA isotypic norms: triv 147, std 153, (2,2)=24, sgn=0 ;  Parseval Σ=324$$
"`
Magnitude cannot separate them; the role-pair carrier can. `[computer-verified]` / `[proven]` (pos-def Q₀ on shape plane ⇒ no on-tangent witness, closes CALC-07). CALC-30 · **[CONTAINER]**.
Tag: "[computer-verified] / [proven]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-1056 · Import-audit principle (Axiom 11 in practice) + worked example** — A named theorem / named formula / off-the-shelf decomposition carries the conclusion of a different investigative path... Standing protocol when an import names one of our phenomena: demote it to a navigation target (where to aim), never a closing argument; reproduce the phenomenon on our own machinery; keep any transition the import is blind to as positive evidence that it mislabels the event. Worked example (load-bearing): Abel-Ruffini explains the n=4->5 boundary as the solvable/non-solvable line but it is structurally blind to the n=3->4 transition (none -> quotient shape), which is the carrier's most important move and sits entirely inside the solvable region (S3, S4 both solvable). So solvability is the wrong reading of our transition; the honest object underneath is the normal-subgroup lattice, of which solvability is just one lossy projection.
Tag: "noted"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0323 · Informal claim 2 — coupling kernel and regime determination** — The method of claim 1, further comprising computing a coupling kernel having a spectral channel and a holonomy channel, and automatically determining an analysis regime based on a nonlinearity parameter computed from the system data.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0325 · Informal claim 3 — holonomy channel computation** — The method of claim 2, wherein the holonomy channel is computed by cycling through all three transpositions in sequence and measuring the residue between the starting and ending values.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0327 · Informal claim 4 — fault category determination** — The method of claim 1, wherein the fault category is determined from a combination of: which invariant failed to close, at which transposition the failure occurred, and the magnitude of the invariant discrepancy.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0337 · Informal Claim 9: role transposition invariance in testing** — The method of claim 1, wherein the K_G diagnostic is invariant under all six permutations of the variable role assignment (which variable is treated as directive, substrate, and product), such that different test station configurations produce the same diagnostic result. Also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0338 · Input-swap collapse identities within fixed output role** — $$C_{P|D,S}=C_{P|S,D},$$
$$C_{D|P,S}=C_{D|S,P},$$
$$C_{S|D,P}=C_{S|P,D}.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-1650 · intrinsic orbit--quotient--selection principle** — There is a class of systems equipped with $$ (*carrier*,* symmetry*,* quotient*, * real chamber*,* selected section*,* wall data*) $$ and morphisms preserving these data, such that: (i) the local active-recharting systems and global horizon-cover systems are objects of the class; (ii) invariant observables factor through the quotient; (iii) physical observables require the selected section; (iv) selected sections avoid the interior branch locus; (v) boundary degenerations are typed functorially by stabiliser and wall data.
Tag: "conjecture"
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0343 · Invariant closure evaluation across the three transposition frames** — For each physical invariant φ in the invariant set I, compute φ from each of the three transposition frames: φ_1 = φ(D_{measured}, S_{measured}, P_{computed}) (1); φ_2 = φ(D_{measured}, S_{computed}, P_{measured}) (2); φ_3 = φ(D_{computed}, S_{measured}, P_{measured}) (3).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0369 · KC3 — passive triviality (kill condition)** — **KC3 — passive triviality.** ∃ permutation that changes `channel_vector(g,H,r)`.
Tag: "armed"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0373 · KC7 — completeness sanity (kill condition, soft)** — **KC7 — completeness sanity.** ∃ two surfaces, same `{σ_1,…,σ_{n−1}}` and same orientation data, that are *not* related by gauge+permutation. (Soft; flags a missing invariant.)
Tag: "armed; soft"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0389 · L3 — higher jets (open lead)** — **L3 — higher jets.** This is order-2. Theorem 8.1′ has the full r-jet orbit. Is there an order-3 curvature analog (cubic / third fundamental form), and does the channel split extend to the holonomy tower `HolSpec_r`?
Tag: "[OPEN]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0394 · Lattice frame — normal-subgroup lattice as common source of the two role-axis transitions** — Both transitions we can actually see are readings of the role group's normal-subgroup lattice: S3 has only {1, A3, S3}; S4 gains the normal V4 (and A4) -- exactly the V4 whose quotient S4/V4 ~= S3 carries the (2,2) shape doublet (CALC-10); S5 collapses it (nothing proper but the simple A5). So n=3->4 = lattice gains V4 -> carrier gains the shape doublet, solvability unchanged; n=4->5 = lattice collapses -> resolvent mechanism lost and solvability fails, simultaneously.
Tag: "both transitions verified; lattice-as-common-source is a working frame on 2 data points"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0412 · Method 3: Systematic Configuration Validation (Centrifuge) procedure** — For a system with three measured quantities assigned to the three roles of a coupling relation, there are six possible role assignments; the centrifuge diagnostic tests all six, computing for each the forward/inverse transpositions, the coupling kernel ($K_G$, $K_{\mathrm{spec}}$, $K_{\mathrm{hol}}$, $\kappa$), and (if used) the recursive self-audit closure tuple, recording whether each assignment is computable or degenerate.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-1114 · n=3 faithfulness Jacobian determinant (CALC-05)** — det dO/d(A,B,C) = 8 Lambda_P Lambda_D Lambda_S / q0^6 with Lambda_P=B, Lambda_D=(Ab-aB)/a, Lambda_S=(Ca-bB)/b, q0=1+a^2+b^2 -- symbolic match True. rank 3 at generic jet (a,b,A,B,C)=(2,3,1,5,7) = dim(second jet) -> faithful at n=3.
Tag: "computer-verified"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1115 · n=3 faithfulness Jacobian determinant identity** — det ∂O/∂(A,B,C) = 8 Λ_P Λ_D Λ_S / q₀⁶ with Λ_P=B, Λ_D=(Ab−aB)/a, Λ_S=(Ca−bB)/b, q₀=1+a²+b² — symbolic match True.
$$rank 3 at generic jet (a,b,A,B,C)=(2,3,1,5,7) = dim(second jet) → faithful at n=3.$$
Tag: "[computer-verified]. Validates the Jacobian setup used for the n=4 clinch."
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0446 · New exact role-coupling spectrum for Theorem 8.1** — $$\boxed{\left( B^2, \left({b\over a}A-B\right)^2, \left({a\over b}C-B\right)^2 \right)}$$
is a new exact role-coupling spectrum for Theorem 8.1.
Tag: "new exact"
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-1143 · Order axis parity law confirmed as normalization artifact (CALC-15 + CALC-15a)** — Parity law -- CONFIRMED, and it is the normalization (not a deep arithmetic fact). Mechanism (structural, proven): the bordered-minor total is a polynomial in the rational jet, so the field is fixed entirely by norm = q^((r+2)/2) -- an integer power of q for even r (-> Q), and q^k*sqrt(q) for odd r (-> Q(sqrt q)). Order-r role anisotropy A_c^(r) is rational for all r including r=3 because A_c^(r) is degree-2 in the densities and a pure-sqrt(q) term clears under squaring. CALC-15a: cross-checked against compiled PDF: Def-1 channel triple (Lambda_P,Lambda_D,Lambda_S) = (-5/4, 1/6, 1/2); Remark 1 (section 5): the plain bordered Hessian is a different (Gauss-Kronecker-type) invariant, not the coupling channel -- verified (returns +/-1/2 on chart P, != Lambda_P=-5/4).
Tag: "gates computer-verified; parity law computer-verified on n=5, normalization mechanism proven; A_c^(r) rational computer-verified; deeper-rep order-r carrier open design problem"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0466 · Output-role coupling channel quadruples $C_P, C_D, C_S$ and OutputRoleCurvSpec** — For $P=f(D,S)$ with $q_0=1+a^2+b^2$, the three output-role charts carry the channel quadruples $(K_G,\kappa_c,\kappa_s,\kappa_{\mathrm{int}})$: $$C_P=\Bigl(K,\ -\tfrac{B^2}{q_0^2},\ \tfrac{AC}{q_0^2},\ 0\Bigr),\quad C_D=\Bigl(K,\ -\tfrac{(Ab-aB)^2}{a^2q_0^2},\ \tfrac{A(Ab^2-2abB+a^2C)}{a^2q_0^2},\ 0\Bigr),\quad C_S=\Bigl(K,\ -\tfrac{(Ca-bB)^2}{b^2q_0^2},\ \tfrac{C(Ca^2-2abB+b^2A)}{b^2q_0^2},\ 0\Bigr),$$ with the common Gaussian curvature $K=(AC-B^2)/q_0^2$. The scalar output-role curvature spectrum is $\operatorname{OutputRoleCurvSpec}(f)=\{C_P,C_D,C_S\}$; retaining ordered input labels gives the honest sixfold labelled role-jet curvature object.
Tag: "[symbolic]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-1175 · $P$-output curvature tuple $C_P$** — $$C_P=\left(K,\ -\frac{B^2}{q_0^2},\ \frac{AC}{q_0^2},\ 0\right),\qquad K=\frac{AC-B^2}{q_0^2}.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0521 · $P$-role defining function $F_P$** — $F_P(D,S,P)=P-f(D,S)$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0496 · Part VI — Frontier map F3/F4/F6/F7** — Frontier map F3/F4/F6/F7: degeneracy varieties (not just generic ranks); the local↔global residue↔cycle-type isthmus (named in 3 papers, computed in none); ambient-curvature wall gates; moduli chart vs single-surface pins. `[open]`
Tag: "[open]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-1153 · Passive coordinate permutation action** — $$(g,H)\mapsto (P_\sigma g,\;P_\sigma H P_\sigma^T)$$
is a passive coordinate permutation.
Tag: "passive coordinate permutation"
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0511 · Per-chart magnitude identity (C)_k** — (C)_k = −(1/q²) Σ_pairs Λ² = per-chart sum of squares of the coupling numerators → (C) keeps each chart's coupling magnitude, discards within-chart shape. Verified.
Tag: "Verified."
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0517 · Power-law charts: exponent orbit and role-degree spectrum** — For a power-law coupling $P=D^mS^n$ pass to log coordinates, $\log P=m\log D+n\log S$, with exponent normal $\ell=(-m,-n,1)$. Role transposition permutes the entries of this projective normal, giving the exponent-pair orbit
$$\mathcal E(m,n)=\Bigl\{(m,n),(n,m),\bigl(\tfrac1m,-\tfrac nm\bigr),\bigl(-\tfrac nm,\tfrac1m\bigr),$$
$$\bigl(-\tfrac mn,\tfrac1n\bigr),\bigl(\tfrac1n,-\tfrac mn\bigr)\Bigr\}$$
and the role-degree spectrum
$$\operatorname{DegSpec}(m,n)=\Bigl\{m+n,\ m+n,\ \tfrac{1-n}{m},\ \tfrac{1-n}{m},\ \tfrac{1-m}{n},\$$
$$\tfrac{1-m}{n}\Bigr\}.$$
For ordinary multiplication $P=DS$, $(m,n)=(1,1)$ gives $\operatorname{DegSpec}(1,1)=\{2,2,0,0,0,0\}$: the forward chart has degree $2$ while inverse charts $D=P/S$ have degree $0$ in log-role form. For the cubic mixed power $P=D^2S$, $(m,n)=(2,1)$ gives $\operatorname{DegSpec}(2,1)=\{3,3,0,0,-1,-1\}$, distinguishing it from ordinary multiplication though both are monomial.
Tag: "[symbolic]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0518 · PowJet_r role-transposed power derivative tower** — $$\mathsf{PowJet}_{r}(m,n;D,S,P)$$
=
$$\left\{$$
$$\alpha_\sigma^{\underline i}\beta_\sigma^{\underline j}$$
$${z_\sigma\over x_\sigma^iy_\sigma^j}$$
:
$$1\le i+j\le r,$$
$$\sigma\in S_3$$
$$\right\}.$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0522 · Product-role excess diagnostic $E_P$** — A product-role excess diagnostic is $E_P=\kappa_{c,P}-\tfrac12(\kappa_{c,D}+\kappa_{c,S})$, with analogues for $D$ and $S$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-1176 · Projective exponent invariants I_1^ℓ, I_2^ℓ** — $$I_1^\ell={e_1^\ell e_2^\ell\over e_3^\ell}$$
$$={ (1-m-n)(mn-m-n)\over mn}, and I_2^\ell={ (e_1^\ell)^3\over e_3^\ell}$$
$$={ (1-m-n)^3\over mn}.$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0542 · q_PPP third-order role-jet formula** — $$q_{PPP}={3A^2-aE\over a^5},$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0543 · q_PPS third-order role-jet formula** — q_{PPS}={-3A^2b+3aAB+abE-a^2F\over a^5}, (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0544 · q_PSS third-order role-jet formula** — $$q_{PSS}={$$
3A^2b^2-6aABb+a^2AC+2a^2B^2-ab^2E+2a^2bF-a^3G
$$\over a^5},$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0545 · q_SSS third-order role-jet formula** — $$q_{SSS}={$$
-3A^2b^3+9aABb^2-3a^2ACb-6a^2B^2b+3a^3BC+ab^3E-3a^2b^2F+3a^3bG-a^4H
$$\over a^5}.$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0555 · Reconciliation: session results are the general-n lift of the n=3 spine papers (CALC-29)** — Correspondence table: coupling module M^(n-2,2)=triv+std+S^(n-2,2) <-> coupling carrier O=(kappa_c^P,kappa_c^D,kappa_c^S) in triv+std (papers, n=3, shape absent). CALC-26/27 carrier resolution+threshold <-> faithfulness corollary det dO/d(A,B,C)=8*Lambda_P*Lambda_D*Lambda_S/q0^6 (orbit section 7.3). Dimension threshold n<=4 <-> dimension law dim Z_Sigma = 2-r (anis section 3), the n=3 shadow. Why CALC-28's clean conjecture failed: at n=3 the channel map (A,B,C)->(Lambda_P,Lambda_D,Lambda_S) is LINEAR with det=-1 (anisotropy paper Prop 1), so kappa_c is an invertible quadratic image and Z_Sigma is a clean codim-2 locus -- special to n=3's linear channel map; at n=4 the map into the shape isn't linear, so the locus doesn't factor.
Tag: "interpretation (correspondences, Prop-1 explanation, grounded in the papers) / proven (parity-law discharge) / conjecture-open (same S3 question)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0562 · Regime-determination rule (linear vs. nonlinear channel selection)** — When κ is below a predetermined threshold (indicating the system is operating in a substantially linear regime), the diagnostic analysis relies primarily on K_spec. When κ exceeds the threshold (indicating significant nonlinearity), the analysis engages K_hol. This regime determination is automatic and requires no manual configuration.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0574 · Reynolds symmetrization operator for value-symmetric component** — $\varphi_{\mathrm{sym}}(D,S,P) = \frac{1}{6}\sum_{\pi \in S_3} \varphi(\pi(D), \pi(S), \pi(P)).$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0575 · Role Reynolds operator R[m]** — \mathcal R[m]={1\over 6}\sum_{\sigma\in S_3} m(\mathcal T_\sigma\tau). Then `R[m]` is automatically DBP-invariant. (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0582 · Role-degree spectrum DegSpec(m,n)** — $$\operatorname{DegSpec}(m,n)=$$
$$\left\{$$
 m+n,
 m+n,
$${1-n\over m},$$
$${1-n\over m},$$
$${1-m\over n},$$
$${1-m\over n}$$
$$\right\}.$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0583 · Role-holonomy curvature numerators kappa_c,P/D/S** — $$\boxed{\kappa_{c,P}=-{\Lambda_P^2\over q_0^2}, \qquad \kappa_{c,D}=-{\Lambda_D^2\over q_0^2}, \qquad \kappa_{c,S}=-{\Lambda_S^2\over q_0^2}.}$$
These are exact role-holonomy curvature numerators.
Tag: "exact"
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0584 · Role-holonomy tower HolSpec_r(τ)** — $$\operatorname{HolSpec}_r(\tau)=$$
$$\left\{$$
$$\partial_x^i\partial_y^jf_\sigma:$$
$$i,j\ge 1,$$
$$i+j\le r,$$
$$\sigma\in S_3$$
$$\right\}.$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0587 · role_transpose_jet2 primitive** — role_transpose_jet2(a,b,A,B,C, sigma) -> exact Fraction tuple (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0590 · RoleEulerTower_r** — $$RoleEulerTower_r = multiset over all role charts of (E1,E2,...,Er)$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0591 · RoleJet_r exact rational endomorphism** — $$\mathsf{RoleJet}_r:$$
$$\mathbb Q[j^r f][a^{-1},b^{-1}]$$
$$\longrightarrow$$
$$\mathbb Q[j^r f][a^{-1},b^{-1}].$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-1233 · $S$-output chart derivatives ($r_D,r_P,r_{DD},r_{DP},r_{PP}$)** — $$r_D=-\frac ab,\quad r_P=\frac1b,\quad r_{DD}=\frac{-Ca^2+2abB-b^2A}{b^3},\quad r_{DP}=\frac{Ca-bB}{b^3},\quad r_{PP}=-\frac{C}{b^3}.$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-1234 · $S$-output curvature tuple $C_S$** — $$C_S=\left(K,\ -\frac{(Ca-bB)^2}{b^2q_0^2},\ \frac{C(Ca^2-2abB+b^2A)}{b^2q_0^2},\ 0\right).$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-1208 · S-output (substrate) chart** — the $S$-output chart solves
$$S=r(D,P),$$
and uses
$$F_S(D,P,S)=S-r(D,P).$$
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0592 · Scale-free exponent invariants $I_1^\ell, I_2^\ell$ and exponent discriminant** — Scale-free exponent invariants are
$$I_1^\ell=\frac{(1-m-n)(mn-m-n)}{mn},\qquad$$
$$I_2^\ell=\frac{(1-m-n)^3}{mn},$$
with exponent discriminant $\Delta_\ell=(m-n)^2(m+1)^2(n+1)^2$. At multiplication the coupling channel is flat, so $\mathcal{A}_c=0$; the keystone below is nowhere flat.
Tag: "[symbolic]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0594 · Second inverse transposition (solve for the $D$-role)** — $D_{\mathrm{computed}} = P_{\mathrm{measured}} \ominus_S S_{\mathrm{measured}}$; the inverse operation $\ominus_S$ (stripping the $S$-role) is the partial inverse of $\oplus$ along the $S$ axis.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-1213 · Second scale-free jet invariant I_2** — $$I_2={e_1^3\over e_3}$$
$$={ (1-a-b)^3\over ab}.$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0595 · Second-order generator (active transposition on second jet)** — With $A=f_{DD},\ B=f_{DS},\ C=f_{SS}$, the input swap acts by
s(a,b,A,B,C)=(b,a,C,B,A).
Under $t=(D\;P)$ the chart $D=q(P,S)$ has
$$q_P=\frac1a,\qquad q_S=-\frac ba,\qquad$$
$$q_{PP}=-\frac{A}{a^3},\qquad$$
$$q_{PS}=\frac{Ab-aB}{a^3},\qquad$$
$$q_{SS}=\frac{-Ab^2+2abB-a^2C}{a^3},$$
so that
$$t(a,b,A,B,C)=$$
\left(\frac1a,\,-\frac ba,\,-\frac{A}{a^3},\,\frac{Ab-aB}{a^3},\,
$$\frac{-Ab^2+2abB-a^2C}{a^3}\right).$$
The maps again satisfy the $S_3$ relations on the regular locus.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-1214 · Second-order input-swap action s(a,b,A,B,C)** — s(a,b,A,B,C)=(b,a,C,B,A). (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-1730 · The spine (common logical order and local/global instantiation)** — The spine's common logical order is: $$*carrier*\to*orbit quotient*\to*account fibre*\to*admissible selection*\to*typed strata*\to*local normal form*,$$ instantiated in parallel for the local/framed-constraint geometry (active output-chart atlas $\to$ chart-orbit quotient $\to$ curvature-channel account $\to$ admissible metric $\to$ chart/isotropy strata) and for the global-cover geometry (signed radical carrier $\to$ norm eliminant and $U=m^2$ $\to$ physical/shadow root fibre $\to$ first definite-pencil exit $\to$ collision/wall strata).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0666 · Two-channel coupling kernel K** — Employing an adaptive two-channel coupling kernel K = (K_spec, K_hol, κ) that automatically determines the appropriate analysis regime: a spectral channel (K_spec) for linear system behaviour, a holonomy channel (K_hol) for nonlinear system behaviour, and a nonlinearity parameter (κ) that is computed from the system data and determines the weighting between channels without manual configuration.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-1276 · Value Vandermonde discriminant Δ_x** — $$\Delta_x=(D-S)^2(D-P)^2(S-P)^2.$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-1816 · Value-inclusive invariant kernel 𝔎_r^+(τ)** — $$\mathfrak K_r^+(\tau)$$
=
$$\operatorname{Orb}_{S_3}\big(D,S,P, j^r(\oplus)_\tau\big).$$ (scope-corrected: §13 (per the correction note's own scoping))
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**U-0684 · Variant C (Centrifuge-projection hybrid)** — Use the centrifuge's identified natural coupling to select the elimination variable. Combines diagnostic richness with numerical stability.
Tag: "PROPOSED, NOT YET VALIDATED — Tier 2"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-0689 · Worked example: D(∂P/∂D) is coupling-structural but not T-invariant** — The quantity $\varphi = D\,(\partial P/\partial D)$ is coupling-structural --- it is assembled from the Jacobian entry $\partial P/\partial D \in K_{\mathrm{spec}}$ --- yet it multiplies by the value occupying the $D$-slot. Under $\sigma_{12}$ (swap $D \leftrightarrow S$) it becomes $S\,(\partial P/\partial S)$, generically different: for the asymmetric coupling $P = D S^2$ at $(D,S) = (3,4)$ one has $D\,\partial_D P = 48$ while $S\,\partial_S P = 96$. Hence $\varphi$ is not $\mathcal{T}$-invariant, and does not factor through $K$ despite being built from $K$'s ingredients --- precisely because it references a role-labelled value.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

## The shelf — reusable formulas, definitions & notation

**SH-0001 · active chart-jet carrier** (definition) — The group $G_{\mathrm{act}}=S_3$ acts by re-solving the same relation in each output coordinate and transporting the jet by the finite inverse-function theorem. The carrier is $$ \mathcal O_r(x)=G_{\mathrm{act}}\cdot J_r(x). $$ Retaining coordinate values gives $$ \mathcal O_r^+(x) =G_{\mathrm{act}}\cdot(x_1,x_2,x_3,J_r(x)). $$
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**SH-0002 · Active Recharting Orbit Theorem (thm:orbit)** (theorem) — Let $\pi_r:X_r\to X_r/S_3$ be the set-orbit map. Then $\phi:X_r\to Y$ is an order-$r$ active-recharting invariant if and only if there is a unique $\bar\phi:X_r/S_3\to Y$ satisfying $$ \phi=\bar\phi\circ\pi_r. $$ The same holds for the value-plus-jet carrier $X_r^+$.
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**SH-0003 · Active Role-Jet Orbit Theorem (thm:orbit)** (theorem) — On the regular active-role locus, let $G=S_3$ act on $X_r$ by the active finite-jet recharting maps of §3, and let $\pi:X_r\to X_r/G$ be the orbit quotient. Then $\phi:X_r\to Y$ is a local order-$r$ DBP invariant if and only if there is a unique $\psi:X_r/G\to Y$ with $\phi=\psi\circ\pi$. Equivalently, the value of any order-$r$ DBP invariant at $x_0$ is a function of the active orbit $\mathfrak R_r(x_0)=G\cdot J_r(x_0)$. The same holds for value-plus-jet functionals with $X_r^{+}$ and $\mathfrak R_r^{+}(x_0)$.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0004 · active-recharting invariant** (definition) — A function $\phi:X_r\to Y$ is an order-$r$ active-recharting invariant if $$ \phi(\mathcal T_\sigma\xi)=\phi(\xi) $$ for every $\sigma\in S_3$ wherever both sides are defined.
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**SH-0005 · ActiveCurvRoleSpec_2(f)** (definition) — $$\boxed{\operatorname{ActiveCurvRoleSpec}_2(f)= \left\{ C_\rho: \rho\in\{P|D,S,\ P|S,D,\ D|P,S,\ D|S,P,\ S|D,P,\ S|P,D\} \right\}.}$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0006 · Alternating (anti-Reynolds) projection A[m]** (construction) — \mathcal A[m]={1\over 6}\sum_{\sigma\in S_3}\operatorname{sgn}(\sigma)m(\mathcal T_\sigma\tau). `A[m]` is a signed role detector. Squaring it gives an invariant.
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0007 · Anisotropy as squared norm of standard-irrep part, $\Ac=3\lVert P_{\mathbf 2}O\rVert^2$** (formula) — Under the permutation action of the role $S_3$ on $O\in\mathbb R^3$ (permuting the three components), $\mathbb R^3$ splits as trivial $\oplus$ standard, and a direct computation gives $\mathcal{A}_c=3\,\lVert P_{\mathbf 2}O\rVert^2$, the squared norm of the standard-irrep part: $\mathcal{A}_c$ is the intrinsic isotropy defect of the coupling carrier.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0008 · Boxed compact-form summary statement** (formula) — $$\boxed{\ *DBP invariant data is carried by the active role-jet orbit;*\ *DBP channel data is the fibre over its invariant reduction.*}$$
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0009 · Campaign H spine (H1-H5) audited and confirmed; the two distinct parities (CALC-17)** (proposition) — H1 (unique gauge-normal form H_perp: zero diagonal, off-diag = obstruction O; Sym3/Im(G_g) ~= Q^3), H2 (RoleChSpec gauge-invariant), H3 (closed (g,O) formulas + O-parity), H4 (injectivity via r=1 linear recovery, 6x3 rank 3), H5 (exceptional locus -> char != 2, the 32=2^5 obstruction). Audit: kappa_int=0 every chart; O-parity r=1 ODD/r=2 EVEN in O; r=1 coefficient matrix rank 3 (injective); coupling-rows minor numerator carries constant 32=2^5. A second parity, distinct from CALC-15's: Campaign H's O-parity (degree-r in the carrier O, EVEN in O for even r / ODD for odd r) is the load-bearing fact for injectivity, distinct from CALC-15's field-parity.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**SH-0010 · Carrier = gauge-invariant Hessian quotient; dimension threshold n<=4 for scalar resolution (CALC-27)** (theorem) — CL-H1: for regular g, every H has a unique gauge-normal representative with diagonal killed and off-diagonals the obstruction O_ij = H_ij - g_i H_jj/(2g_j) - g_j H_ii/(2g_i); Sym_n/Im(G_g) ~= Q^{n(n-1)/2} via [H] -> O. dim O = n(n-1)/2 = dim M^(n-2,2) at every n -- the session's carrier M^(n-2,2) IS the framework's gauge-invariant Hessian quotient. THE THRESHOLD: carrier dim = n(n-1)/2, but only n-1 scalar invariants sigma_r; shape dim S^(n-2,2) = n(n-3)/2. Scalars resolve the shape iff n-1 >= n(n-3)/2 <=> n^2-5n+2<=0 <=> n<=4. n=3: absent; n=4: YES (V4 accident, = CALC-26 rank 2); n=5: NO (kernel>=1); n=6: NO (kernel>=4); n=7: NO (kernel>=8). This coincides with the carrier-faithfulness threshold (faithful n>=5, CALC-11/12/14).
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**SH-0011 · Centrifuge operation / S₃ group structure** (construction) — The centrifuge operation evaluates K_G under all permutations of variable roles. For three variables, this produces six values whose pattern of degeneracies and ratios encodes coupling topology. The permutation group S₃ acts on the coupling equivalence classes, and the coupling kernel factorises under this action (Theorem 8.1 in [Lloyd, 2026a]).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**SH-0012 · Centrifuge Outputs (natural coupling, degeneracy pattern, complexity class, resolution limits)** (definition) — (a) The natural coupling: the role assignment producing the lowest holonomy residue, the most stable recursive closure, and/or the most geometrically informative K_G values. This is the assignment most consistent with the system's inherent structure. (b) The degeneracy pattern: which role assignments are degenerate and which are well-defined. The number and pattern of degenerate configurations characterise the coupling complexity: - 0 degenerate: fully invertible coupling (rare); - 2–4 degenerate: typical for nonlinear couplings; - 5–6 degenerate: highly constrained or over-determined coupling. (c) The coupling complexity class: determined from the Hessian determinant as described in Method 1. (d) Resolution limits: if the coupling kernel values (particularly kappa) collapse to zero for specific variable assignments, this indicates a decomposition at which the geometric content vanishes -- a structural limit of the diagnostic at that configuration.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**SH-0013 · Channel-isotropic stratum / CHANNEL_ISOTROPIC token** (definition) — Existing token: `CHANNEL_ISOTROPIC`. Use it for loci such as `Λ_ρ = 0` where the fingerprint rank drops or the role-channel orbit loses faithfulness in the certified sense.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**SH-0014 · ChannelSpectrum invariance under S_3** (formula) — $$\boxed{\operatorname{ChannelSpectrum}(P_\sigma g,P_\sigma HP_\sigma^T) = \operatorname{ChannelSpectrum}(g,H)}$$
for every $\sigma\in S_3$.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0015 · Claim 7** (construction) — A method for validating the diagnostic configuration of a system with three measured quantities, comprising testing all possible assignments of said quantities to three defined roles, computing the diagnostic for each assignment, and identifying the natural coupling as the assignment producing the most stable and informative diagnostic.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**SH-0016 · Completeness criterion** (proposition) — A finite tuple $K_r$ is a complete order-$r$ DBP kernel only if it separates the same active role orbits as the quotient map:
$$K_r(\xi_1)=K_r(\xi_2)\quad\Longleftrightarrow\quad \pi(\xi_1)=\pi(\xi_2)$$
on the intended domain. A preferred kernel cannot be assumed complete merely because its entries are invariant; completeness requires orbit separation.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0017 · Coupling carrier / A_c retrodiction — THE GATE (CALC-02)** (worked-result) — $$kappa_c^(P) = -25/196; kappa_c^(D) = -1/441; kappa_c^(S) = -1/49; A_c = (kappa_P-kappa_D)^2 + (kappa_D-kappa_S)^2 + (kappa_S-kappa_P)^2 = 42793/1555848 <- target hit exactly.$$
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**SH-0018 · Coupling kernel** (definition) — The *coupling kernel* $K(\tau)$ of a well-posed triple $\tau = (D, S, P)$ is the tuple $K = (K_{\mathrm{spec}},\; K_{\mathrm{hol}},\; \kappa)$, where: $K_{\mathrm{spec}}$ is the spectral data of $\oplus$ at the operating point (including the Jacobian $J_\oplus = (\partial P/\partial D,\; \partial P/\partial S)$ and higher-order derivative data), $K_{\mathrm{hol}}$ is the holonomy residue from the full role cycle $D \to S \to P \to D$, $\kappa \in [0,1]$ is the intrinsic nonlinearity parameter. $K$ captures the local coupling-relational content of the triple: how $D$, $S$, and $P$ are related through $\oplus$ and its derivatives at the operating point.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**SH-0019 · Coupling operation ⊕** (construction) — Defining a coupling operation that mathematically relates the three components through the equation D ⊕ S = P, where ⊕ is a domain-specific coupling satisfying defined formal properties including bilinearity, well-posedness, completeness, invariant preservation, and coupling dependence.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**SH-0020 · Coupling-structural** (definition) — A function $\varphi$ on well-posed triples is *coupling-structural* if it cannot be expressed as a function of the unordered multiset $\{D, S, P\}$ alone. That is, there is no function $g$ such that $\varphi(D, S, P) = g(\{D, S, P\})$ for all well-posed triples $(D, S, P)$.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**SH-0021 · Coupling-structural invariant kernel 𝔎_r(τ)** (construction) — $$\mathfrak K_r(\tau)$$
=
$$\operatorname{Orb}_{S_3}\big(j^r(\oplus)_\tau\big)$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0022 · Cross-role identities equating total curvature K** (formula) — A(Ab^2-2abB+a^2C)-(Ab-aB)^2=a^2(AC-B^2),
and
$$C(Ca^2-2abB+b^2A)-(Ca-bB)^2=b^2(AC-B^2),$$
prove that all three output-role charts have the same total Gaussian curvature $K$, as they must.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0023 · CurvRoleSpec(F) role-orbit curvature spectrum** (construction) — $$\operatorname{CurvRoleSpec}(F)=$$
$$\left\{$$
$$\operatorname{ChannelSpectrum}(P_\sigma g,P_\sigma HP_\sigma^T):$$
$$\sigma\in S_3$$
$$\right\}.$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0024 · $D$-output chart derivatives ($q_P,q_S,q_{PP},q_{PS},q_{SS}$)** (formula) — $$q_P=\frac1a,\quad q_S=-\frac ba,\quad q_{PP}=-\frac{A}{a^3},\quad q_{PS}=\frac{Ab-aB}{a^3},\quad q_{SS}=\frac{-Ab^2+2abB-a^2C}{a^3}.$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0025 · $D$-output curvature tuple $C_D$** (formula) — $$C_D=\left(K,\ -\frac{(Ab-aB)^2}{a^2q_0^2},\ \frac{A(Ab^2-2abB+a^2C)}{a^2q_0^2},\ 0\right).$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0026 · D-output (directive) chart** (construction) — the $D$-output chart solves
$$D=q(P,S),$$
and uses
$$F_D(P,S,D)=D-q(P,S).$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0027 · DBP invariant** (definition) — A function $\varphi$ on well-posed triples is a *DBP invariant* if $\varphi(\tau) = \varphi(\mathcal{T}_\sigma(\tau)) \quad \text{for all } \sigma \in S_3.$
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**SH-0028 · Degeneration strata typing for RoleChSpec fingerprint** (construction) — Degeneration strata now two, both witnessed: `ROLE_CHART_UNAVAILABLE` (a=0 / b=0) and `CHANNEL_ISOTROPIC` (Λ_ρ=0, rank drop).
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**SH-0029 · Descent classes** (proposition) — Invariants separate by the orbit data they require. *Value-only* invariants descend to the quotient of coordinate values alone; *jet-only* coupling invariants descend to the quotient of the jet without values; *mixed* value-jet invariants require the value-plus-jet orbit $\mathfrak R_r^{+}$. The curvature channels of §6 are jet-only; the power-law degree spectra of Appendix B are value-only in log-role form.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0030 · Diagonal-permutation identity** (formula) — $$\operatorname{diag}(P_\sigma H P_\sigma^T)=P_\sigma\operatorname{diag}(H)P_\sigma^T,$$
so
$$H_s\mapsto P_\sigma H_sP_\sigma^T,$$
$$\qquad$$
$$H_c\mapsto P_\sigma H_cP_\sigma^T.$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0031 · Exact rational closure** (proposition) — If the original finite jet has entries in a field $\mathbb K$ and all active role denominators are nonzero, every active role-transposed jet has entries in the localisation obtained by inverting those denominators. In particular
$$J_r(x_0)\in\mathbb Q\quad\Longrightarrow\quad G\cdot J_r(x_0)\subset\mathbb Q[\Delta^{-1}],$$
where $\Delta$ is the product of the role denominators used by the active charts.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0032 · Exact-ℚ probe implementation for first/second-order role maps and projective invariants** (construction) — Python module defining s1 (first-order input swap), t1 (role swap D<->P for chart D=q(P,S), raising ZeroDivisionError when a=0), s2 and t2 (second-order analogues), compose, assert_s3_jet2 (checks s2∘s2=id, t2∘t2=id, (s2∘t2)^3=id), and first_projective_invariants(a,b) returning I1, I2, Delta computed via e1=1-a-b, e2=ab-a-b, e3=ab with a ZeroDivisionError guard when e3=0.
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0033 · Exponent discriminant Δ_ℓ** (formula) — $$\Delta_\ell=(m-n)^2(m+1)^2(n+1)^2. This detects exponent-role degeneracy.$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0034 · Exponent normal ℓ for power-law coupling P=D^mS^n** (definition) — P=D^mS^n, pass to log coordinates: \log P=m\log D+n\log S. The exponent normal is \ell=(-m,-n,1).
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0035 · Exponent-pair orbit ℰ(m,n)** (construction) — $$\mathcal E(m,n)=$$
$$\left\{$$
(m,n),
(n,m),
$$\left({1\over m},-{n\over m}\right),$$
$$\left(-{n\over m},{1\over m}\right),$$
$$\left(-{m\over n},{1\over n}\right),$$
$$\left({1\over n},-{m\over n}\right)$$
$$\right\}.$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0036 · Factors through K** (definition) — A function $\varphi$ *factors through $K$* if there exists a function $\psi$ such that $\varphi(\tau) = \psi(K(\tau))$ for all well-posed $\tau$.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**SH-0037 · faithful coupling carrier (cor:faithful)** (corollary) — On the regular role locus, the coupling-carrier map of the second jet,
$$(A,B,C)\longmapsto O=(\kappa_{c,P},\kappa_{c,D},\kappa_{c,S}),$$
has Jacobian determinant
$$\det\frac{\partial O}{\partial(A,B,C)}=\frac{8\,\Lambda_P\Lambda_D\Lambda_S}{q_0^{6}} .$$
Hence the carrier map has rank $3$ wherever $\Lambda_P\Lambda_D\Lambda_S\ne0$; it is then a local diffeomorphism and therefore separates active role orbits locally, so by the completeness criterion $O$ is a complete order-$2$ coupling kernel off the channel-isotropy loci. The carrier degenerates exactly where a coupling numerator vanishes, i.e.\ on the loci where the corresponding channel is isotropic.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0038 · Fault detection criterion** (definition) — Fault detection occurs when any invariant fails to close: |φ_i − φ_j| > ε for some threshold ε and some i ≠ j.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**SH-0039 · Fingerprint Jacobian closed form (RoleChSpec)** (formula) — fingerprint Jacobian in closed form, det = `8·Λ_P·Λ_D·Λ_S / q0^6` — rank 3 exactly off the channel-isotropy loci `Λ_ρ = 0` (sharper corollary from the 2026-06-28 foundational paper; the r=1 minor stands as the characteristic-aware complement).
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**SH-0040 · First inverse transposition (solve for the $S$-role)** (formula) — $S_{\mathrm{computed}} = P_{\mathrm{measured}} \ominus_D D_{\mathrm{measured}}$; the inverse operation $\ominus_D$ (stripping the $D$-role) is the partial inverse of $\oplus$ along the $D$ axis, guaranteed to exist by the completeness property under well-posedness.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**SH-0041 · First scale-free jet invariant I_1** (formula) — $$I_1={e_1e_2\over e_3}$$
$$={ (1-a-b)(ab-a-b)\over ab},$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0042 · First-jet normal discriminant Δ_n** (formula) — $$\Delta_n=(u-v)^2(u-w)^2(v-w)^2$$
=(a-b)^2(a+1)^2(b+1)^2. `Δ_n=0` detects a nontrivial role stabilizer: equal input elasticities/sensitivities, or a derivative equal to the inverse-role boundary `−1`.
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0043 · First-order active $S_3$ action** (proposition) — For a graph chart $P=f(D,S)$ with $a=f_D,\ b=f_S$, the input swap $s=(D\;S)$ and the active transposition $t=(D\;P)$ act by
$$s(a,b)=(b,a),$$
$$\qquad$$
$$t(a,b)=\Bigl(\tfrac1a,\,-\tfrac ba\Bigr),$$
obtained by re-solving $F=0$ for $D$ as output. These satisfy
$$s^2=t^2=e,\qquad (st)^3=e,$$
so active role transposition is an exact birational representation of $S_3$ on the regular jet locus, localised at the role denominators.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0044 · Forward transposition (solve for the $P$-role)** (formula) — $P_{\mathrm{computed}} = D_{\mathrm{measured}} \oplus S_{\mathrm{measured}}$.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**SH-0045 · Full bidegree channel spectrum resolves the S^(n-2,2)/V4 shape at n=4, rank 2 (CALC-26)** (proposition) — Setup n=4: off-diagonal Hessian H_c decomposes into S4-isotypics via three pair-partitions A=12|34,B=13|24,C=14|23: triv (sum of all 6 entries), std=S^(3,1) (within-partition differences), S^(2,2) (2-dim, partition-sum differences). Computing all 9 channel numerators kappa-hat_{r;p,q} (r=1,2,3), Jacobian w.r.t. pure-S^(2,2) deformation (epsilon,eta) has RANK 2 (full) -- the full bidegree channel spectrum resolves the S^(2,2) shape. Pure-self channels k_{r;0,r} are CONSTANT (genuinely shape-blind); coupling channels with p>=1, across all orders, carry the shape. Prediction 'scalars are blind to the shape' REFUTED for the full spectrum (true only for one scalar).
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**SH-0046 · Gate F — exact invariance criterion** (definition) — For a candidate scalar `φ`, compute $$ \{\phi(\mathcal T_\sigma\tau):\sigma\in S_3\}. $$ Then: DBP invariant iff the six exact values are equal. No tolerance. No numerics. Exact fractions only.
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0047 · Gauge transport vectors G_{P->D}, G_{P->S}** (definition) — $$\boxed{G_{P\to D}=C_D-C_P, \qquad G_{P\to S}=C_S-C_P.}$$
This records how graph normalization moves curvature between pure coupling and pure self while preserving total $K$.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0048 · Gauge-normal carrier O and Lambda** (definition) — $$O_ij = H_ij - g_i H_jj/(2g_j) - g_j H_ii/(2g_i)$$
$$Lambda_{k,{j,l}} = O_jk + O_kl - O_jl$$
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**SH-0049 · Gradient/Hessian transformation under role permutation** (proposition) — Under pure coordinate role permutation, $$ g\mapsto P_\sigma g, \qquad H\mapsto P_\sigma H P_\sigma^T. $$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0050 · Healthy-system invariant closure identity** (prediction) — In a healthy system satisfying the well-posedness condition: φ_1 = φ_2 = φ_3 for all φ ∈ I.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**SH-0051 · Higher-order transposition (rationality at every order)** (formula) — The active transposition $t=(D\;P)$ on the order-$r$ jet is obtained from $D=q(P,S)$ by the finite inverse-function theorem: each $q$-derivative is a rational function of the original $f$-jet with denominators a power of $a=f_D$. The first two orders are given in §3; the third-order reach proceeds identically, differentiating the relations $q_P=1/a$, $q_S=-b/a$ once more and substituting, so that every order-$r$ component lies in $\mathbb Q[\,\text{jet},a^{-1}]$ in agreement with §5. The input swap acts at every order by the index transposition $D\leftrightarrow S$, e.g.\ $s(a,b,A,B,C)=(b,a,C,B,A)$ at order $2$.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0052 · Holonomy channel K_hol** (definition) — The holonomy channel $K_{\mathrm{hol}}$ is the residue from cycling through all three transpositions in sequence ($D\to S\to P\to D$): from the measured $D$, compute $S$, then $P$ from that $S$, then recompute $D$ from that $P$, and compare to the original measured $D$. In a linear, healthy system the cycle closes exactly ($K_{\mathrm{hol}}=0$); in a nonlinear or faulted system it accumulates a measurable residue.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**SH-0053 · I.3 Gauge-normal form — the carrier IS the gauge-invariant Hessian quotient** (construction) — For regular `g`, every `H` has a unique gauge-normal representative (diagonal killed), off-diagonal = the obstruction
"`
O_ij = H_ij − g_i·H_jj/(2g_j) − g_j·H_ii/(2g_i) ,   Λ_{k,{j,l}} = O_jk + O_kl − O_jl
dim O = n(n−1)/2 = dim M^(n−2,2)   (carrier = framework's gauge-invariant Hessian quotient)
"`
`σ_r` are gauge-invariant; channels move inside `ker Σ` (zero-sum). `[proven + computer-verified]`. CALC-27 (Campaign H Lemma H1).
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**SH-0054 · Import-audit principle (Axiom 11 in practice) + worked example** (construction) — A named theorem / named formula / off-the-shelf decomposition carries the conclusion of a different investigative path... Standing protocol when an import names one of our phenomena: demote it to a navigation target (where to aim), never a closing argument; reproduce the phenomenon on our own machinery; keep any transition the import is blind to as positive evidence that it mislabels the event. Worked example (load-bearing): Abel-Ruffini explains the n=4->5 boundary as the solvable/non-solvable line but it is structurally blind to the n=3->4 transition (none -> quotient shape), which is the carrier's most important move and sits entirely inside the solvable region (S3, S4 both solvable). So solvability is the wrong reading of our transition; the honest object underneath is the normal-subgroup lattice, of which solvability is just one lossy projection.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**SH-0055 · Informal Claim 9: role transposition invariance in testing** (construction) — The method of claim 1, wherein the K_G diagnostic is invariant under all six permutations of the variable role assignment (which variable is treated as directive, substrate, and product), such that different test station configurations produce the same diagnostic result.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**SH-0056 · Input-swap collapse identities within fixed output role** (formula) — $$C_{P|D,S}=C_{P|S,D},$$
$$C_{D|P,S}=C_{D|S,P},$$
$$C_{S|D,P}=C_{S|P,D}.$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0057 · Invariant closure evaluation across the three transposition frames** (construction) — For each physical invariant φ in the invariant set I, compute φ from each of the three transposition frames: φ_1 = φ(D_{measured}, S_{measured}, P_{computed}) (1); φ_2 = φ(D_{measured}, S_{computed}, P_{measured}) (2); φ_3 = φ(D_{computed}, S_{measured}, P_{measured}) (3).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**SH-0058 · Invariant Preservation** (theorem) — Let $\varphi$ be a function on well-posed DBP triples. (i) $K$ is $\mathcal{T}$-invariant: $K(\mathcal{T}_\sigma(\tau)) = K(\tau)$ for all $\sigma \in S_3$. (ii) If $\varphi$ factors through $K$, then $\varphi$ is a DBP invariant. (iii) If $\varphi$ is coupling-structural and a DBP invariant, then $\varphi$ factors through~$K$. (iv) The DBP invariants that do not factor through $K$ are precisely the value-symmetric functions.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**SH-0059 · jet carrier (active role-jet orbit)** (definition) — Let $J_r(x_0)$ be the order-$r$ jet of the chosen local graph representative at $x_0$. The active order-$r$ role-jet orbit is $\mathfrak R_r(x_0)=G\cdot J_r(x_0)$, where the action is active role recharting. Retaining the coordinate values gives the value-plus-jet orbit $\mathfrak R_r^{+}(x_0)=G\cdot(x_0,J_r(x_0))$.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0060 · Jet notation and q0** (notation) — For a graph $P=f(D,S)$ we write the first and second jet as $(a,b,A,B,C)=(f_D,f_S,f_{DD},f_{DS},f_{SS})$ and set $q_0=1+a^2+b^2$; for the implicit relation $F=P-f$ one has $g=\nabla F$ and $q_0=g^{\mathsf T}g$, so the graph normaliser and the implicit gradient norm coincide in the graph gauge. We distinguish two "three-channel" structures and never conflate them: the channel *types* $\kappa_c,\kappa_{\mathrm{int}},\kappa_s$ (coupling, interaction, self) decompose $K_G$ *within one chart*; the chart-indexed coupling channels $\kappa_{c,\rho}$, $\rho\in\{P,D,S\}$, are the coupling type evaluated in the three output-role *charts*, and the anisotropy $\mathcal{A}_c$ is their spread.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0061 · L5 resolved — channels are genuine invariants of the DBP structure** (proposition) — The earlier worry (channels move under the O(n) frame gauge, ∴ "irreducibly gauge-relative") was the wrong posture. The full O(n) is **not a symmetry of a DBP system** — it scrambles directive, substrate, and product, which are physically distinct *by construction*. The channels are invariant under the actual symmetry group (S₃ role permutations + signs; §7), and look like gauge only if you discard the very distinction that defines a DBP. Verified: a generic rational rotation `R ∈ O(3)` keeps `σ₂ = −3/49` and `σ₁`'s numerator while the channels move to `(−961, −3627, 2713)/30625` (still summing to −3/49); a permutation leaves them fixed. **So the DBP coordinate frame is the physical section, not a canonicalising one, and the channels are genuine invariants of the DBP-structured surface.**
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**SH-0062 · Linear domains** (corollary) — For couplings with $\kappa = 0$ (linear), $K$ is constant across parameter space. There are then no non-trivial coupling-structural invariants, and the $\mathcal{T}$-invariants are exactly the value-symmetric functions: linear couplings carry no coupling-structural diagnostic content. This is the case the abandoned "$K$ separates orbits" argument could not cover, and the reason the coupling-structural qualifier in part~(iii) is load-bearing.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**SH-0063 · Local chart P=f(D,S) with a=f_D, b=f_S; well-posedness ab≠0** (definition) — P=f(D,S), with a=f_D, \qquad b=f_S. Full role well-posedness requires $$ a\neq 0, \qquad b\neq 0, $$ because solving for `D` and solving for `S` both use inverse-function denominators.
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0064 · Local DBP graph and jet notation a,b,A,B,C** (notation) — $$P=f(D,S),$$
write
$$a=f_D,$$
$$\qquad$$
$$b=f_S,$$
$$\qquad$$
$$A=f_{DD},$$
$$\qquad$$
$$B=f_{DS},$$
$$\qquad$$
$$C=f_{SS}.$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0065 · local DBP invariant** (definition) — Let $X_r$ be the order-$r$ jet space on the regular role locus and $Y$ any target set. A functional $\phi:X_r\to Y$ is an order-$r$ DBP invariant if $\phi(\mathcal T_\sigma\xi)=\phi(\xi)$ for all $\sigma\in S_3$ wherever both sides are defined. For value-plus-jet invariants, replace $X_r$ by $X_r^{+}$.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0066 · Method 3: Systematic Configuration Validation (Centrifuge) procedure** (construction) — For a system with three measured quantities assigned to the three roles of a coupling relation, there are six possible role assignments; the centrifuge diagnostic tests all six, computing for each the forward/inverse transpositions, the coupling kernel ($K_G$, $K_{\mathrm{spec}}$, $K_{\mathrm{hol}}$, $\kappa$), and (if used) the recursive self-audit closure tuple, recording whether each assignment is computable or degenerate.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**SH-0067 · n=3 faithfulness Jacobian determinant (CALC-05)** (formula) — det dO/d(A,B,C) = 8 Lambda_P Lambda_D Lambda_S / q0^6 with Lambda_P=B, Lambda_D=(Ab-aB)/a, Lambda_S=(Ca-bB)/b, q0=1+a^2+b^2 -- symbolic match True. rank 3 at generic jet (a,b,A,B,C)=(2,3,1,5,7) = dim(second jet) -> faithful at n=3.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**SH-0068 · n=3 faithfulness Jacobian determinant identity** (formula) — det ∂O/∂(A,B,C) = 8 Λ_P Λ_D Λ_S / q₀⁶ with Λ_P=B, Λ_D=(Ab−aB)/a, Λ_S=(Ca−bB)/b, q₀=1+a²+b² — symbolic match True.
$$rank 3 at generic jet (a,b,A,B,C)=(2,3,1,5,7) = dim(second jet) → faithful at n=3.$$
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**SH-0069 · n=4 aliasing-locus conjecture (rank-drop = discriminant Delta_n) REFUTED (CALC-28)** (proposition) — Rank-drop of a 3x2 Jacobian (rank<=1) is codimension 2, while Delta_n / role-degeneracy {g_i=g_j} is codimension 1 -- different dimensions, can't coincide; generic GCD=1 confirms no clean hypersurface factor. Category error: Delta_n is an n=3 object, where the shape is absent. Conditional bridge survives on the std-free slice: once the std channel is quotiented out, the S^(2,2) shape's aliasing locus IS role degeneracy (base A -> g1-g3).
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**SH-0070 · Named coupling channels $\Lambda_P,\Lambda_D,\Lambda_S$, coupling carrier $O$, anisotropy scalar $\Ac$** (definition) — Define the output-role mixed numerators
$$\Lambda_P=B,\qquad$$
$$\Lambda_D=\frac{Ab-aB}{a},\qquad$$
$$\Lambda_S=\frac{Ca-bB}{b},$$
so that the chart-indexed coupling channels are $\kappa_{c,\rho}=-\Lambda_\rho^2/q_0^2$ for $\rho\in\{P,D,S\}$. The coupling carrier is $O=(\kappa_{c,P},\kappa_{c,D},\kappa_{c,S})$. The role anisotropy scalar is
$$\mathcal{A}_c=(\kappa_{c,P}-\kappa_{c,D})^2+(\kappa_{c,D}-\kappa_{c,S})^2+(\kappa_{c,S}-\kappa_{c,P})^2,$$
which vanishes exactly when all three output-role coupling channels agree.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0071 · New exact role-coupling spectrum for Theorem 8.1** (formula) — $$\boxed{\left( B^2, \left({b\over a}A-B\right)^2, \left({a\over b}C-B\right)^2 \right)}$$
is a new exact role-coupling spectrum for Theorem 8.1.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0072 · Nonlinear domains** (corollary) — For couplings with $\kappa > 0$ at generic operating points, the Jacobian $J_\oplus$ varies across parameter space. Therefore $K$ separates $S_3$-orbits outside a measure-zero set (by the identity theorem for analytic functions), and the coupling-structural qualification in part~(iii) is unnecessary there: the theorem reduces to the clean biconditional --- $\varphi$ is $\mathcal{T}$-invariant if and only if $\varphi$ factors through $K$.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**SH-0073 · Order axis parity law confirmed as normalization artifact (CALC-15 + CALC-15a)** (prediction) — Parity law -- CONFIRMED, and it is the normalization (not a deep arithmetic fact). Mechanism (structural, proven): the bordered-minor total is a polynomial in the rational jet, so the field is fixed entirely by norm = q^((r+2)/2) -- an integer power of q for even r (-> Q), and q^k*sqrt(q) for odd r (-> Q(sqrt q)). Order-r role anisotropy A_c^(r) is rational for all r including r=3 because A_c^(r) is degree-2 in the densities and a pure-sqrt(q) term clears under squaring. CALC-15a: cross-checked against compiled PDF: Def-1 channel triple (Lambda_P,Lambda_D,Lambda_S) = (-5/4, 1/6, 1/2); Remark 1 (section 5): the plain bordered Hessian is a different (Gauss-Kronecker-type) invariant, not the coupling channel -- verified (returns +/-1/2 on chart P, != Lambda_P=-5/4).
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**SH-0074 · Output-role anisotropy diagnostic A_c** (definition) — $$\boxed{\mathcal A_c= (\kappa_{c,P}-\kappa_{c,D})^2+ (\kappa_{c,D}-\kappa_{c,S})^2+ (\kappa_{c,S}-\kappa_{c,P})^2.}$$
It vanishes exactly when all three output-role coupling channels agree.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0075 · Output-role coupling channel quadruples $C_P, C_D, C_S$ and OutputRoleCurvSpec** (construction) — For $P=f(D,S)$ with $q_0=1+a^2+b^2$, the three output-role charts carry the channel quadruples $(K_G,\kappa_c,\kappa_s,\kappa_{\mathrm{int}})$: $$C_P=\Bigl(K,\ -\tfrac{B^2}{q_0^2},\ \tfrac{AC}{q_0^2},\ 0\Bigr),\quad C_D=\Bigl(K,\ -\tfrac{(Ab-aB)^2}{a^2q_0^2},\ \tfrac{A(Ab^2-2abB+a^2C)}{a^2q_0^2},\ 0\Bigr),\quad C_S=\Bigl(K,\ -\tfrac{(Ca-bB)^2}{b^2q_0^2},\ \tfrac{C(Ca^2-2abB+b^2A)}{b^2q_0^2},\ 0\Bigr),$$ with the common Gaussian curvature $K=(AC-B^2)/q_0^2$. The scalar output-role curvature spectrum is $\operatorname{OutputRoleCurvSpec}(f)=\{C_P,C_D,C_S\}$; retaining ordered input labels gives the honest sixfold labelled role-jet curvature object.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0076 · OutputRoleCurvSpec(f)** (definition) — The three output roles `{P, D, S}` are the three `κ_int = 0` points on the gauge orbit, all sharing K_G:
$$OutputRoleCurvSpec(f) = {C_P, C_D, C_S}      (input swaps collapse 6 ordered charts → 3 spectra).   [MEASURED]$$
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**SH-0077 · OutputRoleCurvSpec_2(f)** (definition) — $$\boxed{\operatorname{OutputRoleCurvSpec}_2(f)=\{C_P,C_D,C_S\}.}$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0078 · $P$-output curvature tuple $C_P$** (formula) — $$C_P=\left(K,\ -\frac{B^2}{q_0^2},\ \frac{AC}{q_0^2},\ 0\right),\qquad K=\frac{AC-B^2}{q_0^2}.$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0079 · $P$-role defining function $F_P$** (formula) — $F_P(D,S,P)=P-f(D,S)$.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0080 · $P$-role excess diagnostic $E_P$** (definition) — $$E_P=\kappa_{c,P}-\tfrac12(\kappa_{c,D}+\kappa_{c,S}),$$ detecting whether the declared $P$-role is geometrically special relative to the two inverse roles.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0081 · Part III dimension-threshold formula (scalars resolve the shape iff n≤4)** (proposition) — **The clean separator between "scalars suffice" and "need the carrier/monodromy" is a DIMENSION THRESHOLD, not a discriminant locus.** With `n−1` scalar invariants `σ_r` and shape `dim = n(n−3)/2`:
"`
scalars resolve the shape  ⟺  n−1 ≥ n(n−3)/2  ⟺  n²−5n+2 ≤ 0  ⟺  n ≤ 4
"`
n=4: the full `σ_r` spectrum resolves the `(2,2)` shape (rank 2 — the V₄ accident is small enough). n≥5: rank-deficient by dimension alone. This **coincides with the carrier-faithfulness threshold** (faithful n≥5). `[proven]`. CALC-26/27.
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**SH-0082 · Passive coordinate permutation action** (construction) — $$(g,H)\mapsto (P_\sigma g,\;P_\sigma H P_\sigma^T)$$
is a passive coordinate permutation.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0083 · Passive role permutations are trivial** (proposition) — For a permutation matrix `P_σ`, `(g,H) ↦ (P_σ g, P_σ H P_σᵀ)` is a passive relabelling. Since `diag(P_σ H P_σᵀ) = P_σ diag(H) P_σᵀ`, the self/coupling split is equivariant and
C_r(P_σ g, P_σ H P_σᵀ) = C_r(g, H).      [MEASURED]
The passive Sₙ orbit collapses to a singleton — a covariance check, not an invariant. The nontrivial role action is **active recharting** (§9): solving the relation in a different output role changes the defining function, hence induces a gauge transport.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**SH-0084 · Passive role permutations are trivial (equivariance of self/coupling split)** (proposition) — For a permutation matrix $P_\sigma$,
$$(g,H)\mapsto(P_\sigma g,P_\sigma HP_\sigma^T)$$
is only a passive coordinate relabelling. Since
$$\operatorname{diag}(P_\sigma HP_\sigma^T)$$
$$=P_\sigma\operatorname{diag}(H)P_\sigma^T,$$
the self/coupling split is equivariant. Hence
$$\boxed{C_r(P_\sigma g,P_\sigma HP_\sigma^T)=C_r(g,H)}$$
up to label order. The passive $S_n$ orbit collapses to a singleton. It is a covariance check, not a new invariant.
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**SH-0085 · PassiveCurvCov(F)** (definition) — $$\boxed{\operatorname{PassiveCurvCov}(F)= \left[ \operatorname{ChannelSpectrum}(P_\sigma g,P_\sigma HP_\sigma^T) =\operatorname{ChannelSpectrum}(g,H) \right]_{\sigma\in S_3}.}$$
This is a sanity check, not an invariant generator.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0086 · Per-chart magnitude identity (C)_k** (formula) — (C)_k = −(1/q²) Σ_pairs Λ² = per-chart sum of squares of the coupling numerators → (C) keeps each chart's coupling magnitude, discards within-chart shape. Verified.
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**SH-0087 · Placement in Theorem 8.1′ (order-2 projection)** (theorem) — Theorem 8.1′ (orbit/quotient form): a local order-r function φ is a **DBP invariant ⟺ φ factors through the S₃ role-jet orbit** `𝔎_r⁺ = Orb_{S₃}(D,S,P, jʳ(⊕))`. The orbit is the universal carrier of all local DBP invariants; coupling-structural invariants are exactly the orbit functions that do **not** descend to the value-only quotient `(D,S,P)/S₃`.
**This curvature reduction is the order-2 projection of that theorem.** At `r = 2` the carrier is the orbit of `(g, H)` under the role action; its invariant quotient is the shape-operator spectrum `{σ_1, …, σ_{n−1}}` (parity-split per §4), and the channel decomposition is a *section of the gauge fiber over* `σ_{n−1}` (and over each σ_r).
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**SH-0088 · Power-law charts: exponent orbit and role-degree spectrum** (worked-result) — For a power-law coupling $P=D^mS^n$ pass to log coordinates, $\log P=m\log D+n\log S$, with exponent normal $\ell=(-m,-n,1)$. Role transposition permutes the entries of this projective normal, giving the exponent-pair orbit
$$\mathcal E(m,n)=\Bigl\{(m,n),(n,m),\bigl(\tfrac1m,-\tfrac nm\bigr),\bigl(-\tfrac nm,\tfrac1m\bigr),$$
$$\bigl(-\tfrac mn,\tfrac1n\bigr),\bigl(\tfrac1n,-\tfrac mn\bigr)\Bigr\}$$
and the role-degree spectrum
$$\operatorname{DegSpec}(m,n)=\Bigl\{m+n,\ m+n,\ \tfrac{1-n}{m},\ \tfrac{1-n}{m},\ \tfrac{1-m}{n},\$$
$$\tfrac{1-m}{n}\Bigr\}.$$
For ordinary multiplication $P=DS$, $(m,n)=(1,1)$ gives $\operatorname{DegSpec}(1,1)=\{2,2,0,0,0,0\}$: the forward chart has degree $2$ while inverse charts $D=P/S$ have degree $0$ in log-role form. For the cubic mixed power $P=D^2S$, $(m,n)=(2,1)$ gives $\operatorname{DegSpec}(2,1)=\{3,3,0,0,-1,-1\}$, distinguishing it from ordinary multiplication though both are monomial.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0089 · PowJet_r role-transposed power derivative tower** (construction) — $$\mathsf{PowJet}_{r}(m,n;D,S,P)$$
=
$$\left\{$$
$$\alpha_\sigma^{\underline i}\beta_\sigma^{\underline j}$$
$${z_\sigma\over x_\sigma^iy_\sigma^j}$$
:
$$1\le i+j\le r,$$
$$\sigma\in S_3$$
$$\right\}.$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0090 · Product-role excess diagnostic $E_P$** (formula) — A product-role excess diagnostic is $E_P=\kappa_{c,P}-\tfrac12(\kappa_{c,D}+\kappa_{c,S})$, with analogues for $D$ and $S$.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0091 · Projective exponent invariants I_1^ℓ, I_2^ℓ** (formula) — $$I_1^\ell={e_1^\ell e_2^\ell\over e_3^\ell}$$
$$={ (1-m-n)(mn-m-n)\over mn}, and I_2^\ell={ (e_1^\ell)^3\over e_3^\ell}$$
$$={ (1-m-n)^3\over mn}.$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0092 · Projective normal coordinates (u,v,w)** (definition) — $$g=(F_D,F_S,F_P)=(-a,-b,1). Let (u,v,w)=(-a,-b,1).$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0093 · q_PPP third-order role-jet formula** (formula) — $$q_{PPP}={3A^2-aE\over a^5},$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0094 · q_PPS third-order role-jet formula** (formula) — q_{PPS}={-3A^2b+3aAB+abE-a^2F\over a^5},
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0095 · q_PSS third-order role-jet formula** (formula) — $$q_{PSS}={$$
3A^2b^2-6aABb+a^2AC+2a^2B^2-ab^2E+2a^2bF-a^3G
$$\over a^5},$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0096 · q_SSS third-order role-jet formula** (formula) — $$q_{SSS}={$$
-3A^2b^3+9aABb^2-3a^2ACb-6a^2B^2b+3a^3BC+ab^3E-3a^2b^2F+3a^3bG-a^4H
$$\over a^5}.$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0097 · Refusal tokens for role-chart failure** (notation) — Tokens such as `ROLE_CHART_UNAVAILABLE` and `CHANNEL_ISOTROPIC` are named and witnessed
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**SH-0098 · Regime-determination rule (linear vs. nonlinear channel selection)** (construction) — When κ is below a predetermined threshold (indicating the system is operating in a substantially linear regime), the diagnostic analysis relies primarily on K_spec. When κ exceeds the threshold (indicating significant nonlinearity), the analysis engages K_hol. This regime determination is automatic and requires no manual configuration.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**SH-0099 · Regular active-role locus (\Reg_1, \Reg_r)** (definition) — Define the first-order regular role locus
$$\mathrm{Reg}_1=\{x\in U: F(x)=0,\ F_D(x)F_S(x)F_P(x)\ne0\},$$
and more generally let $\mathrm{Reg}_r$ denote the locus on which all output charts needed for the order-$r$ active role object exist. In graph form $P=f(D,S)$ with $a=f_D,\ b=f_S$, full first-order active recharting is defined where
$$a\ne0,\qquad b\ne0 .$$
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0100 · Retired scalar-blindness thesis, corrected form** (definition) — $$full sigma_r spectrum resolves shape iff n <= 4$$
single scalar aliases shape at every n
$$n >= 5 requires carrier-level structure by dimension$$
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**SH-0101 · Reynolds symmetrization operator for value-symmetric component** (formula) — $\varphi_{\mathrm{sym}}(D,S,P) = \frac{1}{6}\sum_{\pi \in S_3} \varphi(\pi(D), \pi(S), \pi(P)).$
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**SH-0102 · Role Reynolds operator R[m]** (construction) — \mathcal R[m]={1\over 6}\sum_{\sigma\in S_3} m(\mathcal T_\sigma\tau). Then `R[m]` is automatically DBP-invariant.
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0103 · Role transposition (the $S_3$ action on well-posed triples)** (definition) — The transposition operator $\mathcal T$ is the $S_3$ action on well-posed triples: each $\sigma\in S_3$ reassigns which value occupies which of the three roles while preserving $D\oplus S=P$. The six elements correspond to the six ways of reading the coupling equation, e.g. $e:(D,S,P)$, the input swap $(S,D,P)$, and the two further transpositions solving for $D$ or $S$ as output; the precise form of each depends on the coupling, but every $\mathcal T_\sigma$ permutes the roles while maintaining $D\oplus S=P$.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**SH-0104 · Role-coupling mixed numerators Lambda_P, Lambda_D, Lambda_S** (notation) — $$\Lambda_P=B,$$
\Lambda_D={Ab-aB\over a}={b\over a}A-B,
$$\Lambda_S={Ca-bB\over b}={a\over b}C-B.$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0105 · Role-degree spectrum DegSpec(m,n)** (construction) — $$\operatorname{DegSpec}(m,n)=$$
$$\left\{$$
 m+n,
 m+n,
$${1-n\over m},$$
$${1-n\over m},$$
$${1-m\over n},$$
$${1-m\over n}$$
$$\right\}.$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0106 · Role-holonomy curvature numerators kappa_c,P/D/S** (formula) — $$\boxed{\kappa_{c,P}=-{\Lambda_P^2\over q_0^2}, \qquad \kappa_{c,D}=-{\Lambda_D^2\over q_0^2}, \qquad \kappa_{c,S}=-{\Lambda_S^2\over q_0^2}.}$$
These are exact role-holonomy curvature numerators.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0107 · Role-holonomy tower HolSpec_r(τ)** (construction) — $$\operatorname{HolSpec}_r(\tau)=$$
$$\left\{$$
$$\partial_x^i\partial_y^jf_\sigma:$$
$$i,j\ge 1,$$
$$i+j\le r,$$
$$\sigma\in S_3$$
$$\right\}.$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0108 · Role-transposition invariance of $K_G$ (application of Theorem 8.1)** (proposition) — By Theorem 8.1, $K_G$ is invariant under all six permutations of the role assignment: whether a test station measures by sweeping one variable and inferring another, or fixes one and varies a second while back-calculating the third, the $K_G$ value returned is identical.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**SH-0109 · Role-transposition invariance of $K_G$ (patent application of Theorem 8.1)** (corollary) — By Theorem 8.1, $K_G$ is invariant under all six permutations of the role assignment, whichever variable a test station sweeps, fixes, or back-calculates; this eliminates test-setup dependence from a manufacturing screen, since different factory configurations produce the same geometric fingerprint for the same component.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`

**SH-0110 · role_orbit_fingerprint named operation** (notation) — `role_orbit_fingerprint` — canonical exact hash of a coupling point.
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0111 · role_transpose_jet2 primitive** (construction) — role_transpose_jet2(a,b,A,B,C, sigma) -> exact Fraction tuple
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0112 · RoleChartCurvJet(f)** (definition) — $$\boxed{\operatorname{RoleChartCurvJet}(f) = \left\{ (\rho,\alpha_\rho,\beta_\rho,L_\rho,M_\rho,N_\rho,C_\rho) :\rho\in S_3 \right\}.}$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0113 · RoleChartCurvJet_2(f)** (definition) — $$\boxed{\operatorname{RoleChartCurvJet}_2(f)= \left\{ (\rho,\alpha_\rho,\beta_\rho,L_\rho,M_\rho,N_\rho,C_\rho) \right\}_{\rho\in S_3}.}$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0114 · RoleEulerTower_r** (construction) — $$RoleEulerTower_r = multiset over all role charts of (E1,E2,...,Er)$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0115 · RoleJet_r exact rational endomorphism** (construction) — $$\mathsf{RoleJet}_r:$$
$$\mathbb Q[j^r f][a^{-1},b^{-1}]$$
$$\longrightarrow$$
$$\mathbb Q[j^r f][a^{-1},b^{-1}].$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0116 · $S$-output chart derivatives ($r_D,r_P,r_{DD},r_{DP},r_{PP}$)** (formula) — $$r_D=-\frac ab,\quad r_P=\frac1b,\quad r_{DD}=\frac{-Ca^2+2abB-b^2A}{b^3},\quad r_{DP}=\frac{Ca-bB}{b^3},\quad r_{PP}=-\frac{C}{b^3}.$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0117 · $S$-output curvature tuple $C_S$** (formula) — $$C_S=\left(K,\ -\frac{(Ca-bB)^2}{b^2q_0^2},\ \frac{C(Ca^2-2abB+b^2A)}{b^2q_0^2},\ 0\right).$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0118 · S-output (substrate) chart** (construction) — the $S$-output chart solves
$$S=r(D,P),$$
and uses
$$F_S(D,P,S)=S-r(D,P).$$
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0119 · Scale-free exponent invariants $I_1^\ell, I_2^\ell$ and exponent discriminant** (formula) — Scale-free exponent invariants are
$$I_1^\ell=\frac{(1-m-n)(mn-m-n)}{mn},\qquad$$
$$I_2^\ell=\frac{(1-m-n)^3}{mn},$$
with exponent discriminant $\Delta_\ell=(m-n)^2(m+1)^2(n+1)^2$. At multiplication the coupling channel is flat, so $\mathcal{A}_c=0$; the keystone below is nowhere flat.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0120 · Second inverse transposition (solve for the $D$-role)** (formula) — $D_{\mathrm{computed}} = P_{\mathrm{measured}} \ominus_S S_{\mathrm{measured}}$; the inverse operation $\ominus_S$ (stripping the $S$-role) is the partial inverse of $\oplus$ along the $S$ axis.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**SH-0121 · Second scale-free jet invariant I_2** (formula) — $$I_2={e_1^3\over e_3}$$
$$={ (1-a-b)^3\over ab}.$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0122 · Second-order generator (active transposition on second jet)** (formula) — With $A=f_{DD},\ B=f_{DS},\ C=f_{SS}$, the input swap acts by
s(a,b,A,B,C)=(b,a,C,B,A).
Under $t=(D\;P)$ the chart $D=q(P,S)$ has
$$q_P=\frac1a,\qquad q_S=-\frac ba,\qquad$$
$$q_{PP}=-\frac{A}{a^3},\qquad$$
$$q_{PS}=\frac{Ab-aB}{a^3},\qquad$$
$$q_{SS}=\frac{-Ab^2+2abB-a^2C}{a^3},$$
so that
$$t(a,b,A,B,C)=$$
\left(\frac1a,\,-\frac ba,\,-\frac{A}{a^3},\,\frac{Ab-aB}{a^3},\,
$$\frac{-Ab^2+2abB-a^2C}{a^3}\right).$$
The maps again satisfy the $S_3$ relations on the regular locus.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0123 · Second-order input-swap action s(a,b,A,B,C)** (formula) — s(a,b,A,B,C)=(b,a,C,B,A).
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0124 · Singular strata typology** (definition) — The active maps are defined only where their denominators are nonzero. Where a required denominator vanishes the corresponding output chart does not exist, and the correct object is a typed singular stratum, not a coerced scalar. Typical cases:
$$\begin{enumerate}$$
\item a coordinate cannot be solved locally as output;
$$\item a projective normal coordinate vanishes;$$
$$\item a curvature denominator degenerates;$$
\item a requested channel representative is not defined in the chosen frame.
$$\end{enumerate}$$
A singular stratum may encode a symmetry, a boundary, a chart failure, or a refusal condition; in all cases it is part of the role-jet structure rather than an exception to be removed.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**SH-0125 · Six ordered role charts** (notation) — P|D,S,
$$\quad$$
P|S,D,
$$\quad$$
D|P,S,
$$\quad$$
D|S,P,
$$\quad$$
S|D,P,
$$\quad$$
S|P,D.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**SH-0126 · Spectral channel K_spec** (definition) — The spectral channel (K_spec): The eigenvalues, singular values, or transfer function of the coupling viewed as a linear map. In electrical systems, this is the impedance spectrum Z(ω). This channel is computed by linearising the coupling at the measured operating point and extracting spectral data using standard linear algebra methods (eigendecomposition, singular value decomposition, or Fourier analysis).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**SH-0127 · Standing conclusion 2: A_c is the n=3 shadow** (corollary) — A_c is the n=3 shadow: S3 is the unique role count whose carrier collapses to a single nontrivial irrep.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**SH-0128 · Standing conclusion 7: solvability wall measured on own commutators** (corollary) — Derived series of S3 [6,3,1], S4 [24,12,4,1] solvable; S5 [120,60] stalls at A5. S4" = V4 = the carrier's shape-quotient kernel. Carrier-shape is the finer reading of the normal-subgroup lattice -- it transitions at n=3->4 (solvability blind) as well as n=4->5.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**SH-0129 · The spine (common logical order and local/global instantiation)** (construction) — The spine's common logical order is: $$*carrier*\to*orbit quotient*\to*account fibre*\to*admissible selection*\to*typed strata*\to*local normal form*,$$ instantiated in parallel for the local/framed-constraint geometry (active output-chart atlas $\to$ chart-orbit quotient $\to$ curvature-channel account $\to$ admissible metric $\to$ chart/isotropy strata) and for the global-cover geometry (signed radical carrier $\to$ norm eliminant and $U=m^2$ $\to$ physical/shadow root fibre $\to$ first definite-pencil exit $\to$ collision/wall strata).
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**SH-0130 · Theorem 8.1 (coupling kernel factorisation under S₃)** (theorem) — Theorem 8.1 establishes that the coupling kernel factorises under the S₃ action, which is a necessary condition for the analogy to be substantive.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**SH-0131 · Third-order Euler consistency gate identity** (corollary) — The third-order consistency gate is $$ \mathcal E_3\mathcal E_1=\mathcal E_2^2-2\mathcal E_1\mathcal E_2. $$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0132 · Two-channel coupling kernel K** (construction) — Employing an adaptive two-channel coupling kernel K = (K_spec, K_hol, κ) that automatically determines the appropriate analysis regime: a spectral channel (K_spec) for linear system behaviour, a holonomy channel (K_hol) for nonlinear system behaviour, and a nonlinearity parameter (κ) that is computed from the system data and determines the weighting between channels without manual configuration.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**SH-0133 · Value Vandermonde discriminant Δ_x** (formula) — $$\Delta_x=(D-S)^2(D-P)^2(S-P)^2.$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0134 · Value-inclusive invariant kernel 𝔎_r^+(τ)** (construction) — $$\mathfrak K_r^+(\tau)$$
=
$$\operatorname{Orb}_{S_3}\big(D,S,P, j^r(\oplus)_\tau\big).$$
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`

**SH-0135 · Value-symmetric** (definition) — A function $\varphi$ on triples is *value-symmetric* if $\varphi(D,S,P) = \varphi(\pi(D,S,P))$ for every permutation $\pi$ of the three values, regardless of coupling. Equivalently, $\varphi$ depends only on the unordered multiset $\{D, S, P\}$, or equivalently, $\varphi$ factors through the elementary symmetric polynomials $e_1 = D + S + P$, $e_2 = DS + DP + SP$, $e_3 = DSP$.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**SH-0136 · Variant C (Centrifuge-projection hybrid)** (construction) — Use the centrifuge's identified natural coupling to select the elimination variable. Combines diagnostic richness with numerical stability.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

## Open problems & live directions

No branches are catalogued for this subject in the audited bundle (the `branches` list is empty). Several entries above carry `connections` to branch IDs — B-014, B-015, B-017, B-018, B-024 — that are defined elsewhere in the corpus's branch registry and are not resolved within this bundle; they are recorded here only as pointers, not described, to avoid fabricating their content. The one substantive open direction that *is* stated within this bundle's own units is the unresolved converse of the fingerprint-faithfulness conjecture (E-0051): whether vanishing of the gauge obstruction is not just implied by but is *equivalent to* equality of the RoleChSpec fingerprint on the regular locus at three roles remains open despite exhaustive adversarial search for a counterexample.

## Sources

`cella:archive/Reference_Material/Theorems and Papers Library/00_MASTER_INDEX.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`
`cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`
`cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`
`cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/README.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.pdf`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex.pre_dichotomy_20260615_191620.bak`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1_proof.py`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1_proof.py.pre_dichotomy_20260615_191620.bak`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`
`cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`
`cella:archive/Reference_Material/Theorems and Papers Library/files/dbp_orbit_calculus.pdf`
`cella:archive/Reference_Material/Theorems and Papers Library/files/dbp_orbit_calculus.tex`
`cella:archive/Reference_Material/Theorems and Papers Library/files/role_channel_anisotropy.pdf`
`cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md`
`cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`
`cella:archive/Reference_Material/archive/old_program_sources/shape_witness/WITNESS_PREDECL.md`
`cella:archive/Reference_Material/archive/old_program_sources/theorem_8_1_curvature_orbit_probe.py`
`cella:archive/Reference_Material/archive/old_program_sources/theorem_8_1_role_jet_probe.py`
`cella:archive/Reference_Material/archive/older_versions/DBP STANDING RESULTS.md`
`cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`
`cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/EXCEPTIONAL_LOCUS_REPORT.md`
`cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/FAITHFULNESS_SEARCH_REPORT.md`
`cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/GAUGE_INVARIANCE_REPORT.md`
`cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/GAUGE_NORMAL_FORM_PROOF.md`
`cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/INJECTIVITY_IDEAL_REPORT.md`
`cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/MUTATION_REPORT.md`
`cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/RAW_CHART_ROLECHSPEC_REPORT.md`
`cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/SELF_GLUE_STRESS_REPORT.md`
`cella:archive/Reference_Material/campaign_outputs/symbolic_rolechspec/SYMBOLIC_ROLECHSPEC_FORMULAS.md`
`cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`
`cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
`cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
`cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
`cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`
`cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
`cella:archive/Reference_Material/papers/current/role_channel_anisotropy.pdf`
`cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`
`cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
`cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
`cella:archive/pre-canon/LEVER_AUDIT.md`
`cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.pdf`
`cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
`cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`
`cella:engine/src/cella/carrier.py`
`cella:engine/src/cella/sensors.py`
`cella:engine/tests/gate_10.py`
`cella:research/campaigns/G02_two_species_account/stage_0/RC2_NORMAL_FORM_NOTE.md`
`cella:research/campaigns/G10_jets_carrier/BRIEF.md`
`cella:research/campaigns/G10_jets_carrier/PREREG.md`
`cella:research/campaigns/G12_sensor_set/CLOSE.md`
`cella:research/campaigns/G12_sensor_set/stage_0/RC7_SHAPE_MOMENT_NOTE.md`
`cella:research/reports/LEAD2_Role_Singularity_Valuation_Brief.md`
`cella:research/reports/REVIEW_Exact_Role_Channel_Geometry.md`
`cella:research/verification/recert_normal_form.py`
`cella:research/verification/recert_role_channels.py`
`cella:research/verification/recert_shape_moment.py`
