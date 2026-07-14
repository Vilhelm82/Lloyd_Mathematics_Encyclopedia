# Role-jet orbit invariants and equivariant theory

**Teaching overview**

Start with a three-variable relation $F(D,S,P)=0$ that can locally be solved for any one of its three variables in terms of the other two — write it, say, as a graph $P=f(D,S)$. There are six ways to read such a relation: choose which variable plays the role of "output," and choose the order of the remaining two "inputs." These six readings are not merely six coordinate relabellings of the same data; re-solving the relation for a different output actually changes the defining function, through the finite inverse-function theorem, and this produces a genuine action of the symmetric group $S_3$ on the finite jet (the tuple of partial derivatives up to some order) of the relation at a point. This body of work builds the calculus of that action: how it acts explicitly at first, second, and third order; what it means for a functional of the jet to be invariant under it; and what data completely captures the invariant content of a relation up to that action (the source material's internal name for this whole three-role structure is a "DBP triple," an aside that recurs throughout but plays no role in the mathematics beyond fixing notation for the three positions $D,S,P$ in the relation).

The central theorem of the calculus (called Theorem 8.1 in the source material, later reframed as the Active Recharting Orbit Theorem) is a orbit-quotient statement in the usual sense of invariant theory: a functional of the jet is invariant under the role action exactly when it factors through the quotient of jet space by the $S_3$-orbit. Because the transposition maps at each order are honest rational functions of the original jet — never merely permutations of coordinate labels — the quotient can be computed exactly, in $\mathbb Q[\Delta^{-1}]$ for a denominator $\Delta$ built from the role Jacobians, with no approximation or numerical tolerance anywhere in the calculus. A second, sharper theorem (also part of the Theorem 8.1 family) then classifies *what kind* of invariant a role-invariant functional must be: it is uniquely a sum of a piece built from the coupling's own local structure (captured by a two-channel kernel — a spectral channel from the linearized relation, and a holonomy channel measuring the residue of one full cycle through all three inverse maps) and a piece depending only on the unordered multiset of the three values, with no third possibility. For linear relations the first piece vanishes identically: a linear coupling carries no invariant "coupling-structural" content beyond the values themselves.

A second strand of the calculus specializes the order-2 jet action to curvature. Writing a role-tagged relation as a graph and computing its three output-role curvature decompositions (self, coupling, interaction channels) gives an honest sixfold object — the six ordered role-charts — which collapses to exactly three distinct spectra once the harmless input-order symmetry is quotiented out. The spread of these three curvature numbers (the coupling anisotropy) is shown, by an elementary but load-bearing representation-theoretic computation, to be exactly three times the squared norm of the standard-irrep part of the channel triple under the natural permutation action — so the "how much do the three role-readings disagree" question has a clean invariant-theoretic answer, and the apparent poles of that disagreement field turn out to be removable chart artifacts once a projective normal coordinate is used.

The calculus then asks a fingerprint/faithfulness question that recurs at several orders and role-counts: does a chosen finite tuple of invariants (a "carrier") completely determine the jet up to the role action, or does it merely give partial information? At three roles the answer is sharp and largely settled: the order-2 coupling carrier is a local diffeomorphism, hence a complete invariant kernel, away from an explicit vanishing locus, and one direction of a stronger fingerprint-faithfulness conjecture (vanishing gauge obstruction implies equal fingerprint) is proved outright, with the converse surviving extensive adversarial search but not yet proved. At four or more roles the same question turns into a dimension-counting problem: the number of available scalar invariants runs out before it can resolve the finer "shape" representation once there are five or more roles, a shortfall demonstrated not just abstractly but by an explicit pair of configurations that are scalar-indistinguishable yet shape-distinct.

Much of the calculus is machine-checked in exact rational arithmetic: the first- and second-order group-law identities, the coupling-carrier Jacobian factorization, the anisotropy-as-squared-norm identity, the gauge-normal-form/carrier decomposition, and the isotypic shape-moment decomposition all carry symbolic verification certificates, with several results (the finite-jet action, the completeness criterion, the exact rational closure of role transposition) proved as theorems rather than merely checked numerically. One direction of the calculus is deliberately left open as a conjecture — the converse of the fingerprint-faithfulness statement — and a proposed comparison between the role-permutation group and an unrelated monodromy group acting on a different construction was examined and explicitly closed as having no canonical comparison map, rather than left dangling.

The finite-order actions are now compatible as one projective system: active
recharting commutes exactly with truncation between any two finite jet orders.
This removes an order-by-order ambiguity without asserting analytic
convergence of an infinite germ. Conversely, the role, five-sheet horizon and
rank-four elliptic carriers are not equivalent before reduction; their common
comparison target must be an explicitly selected skeleton.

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

### E-0165 · Finite-tower naturality of active role recharts
**Corpus alias.** "finite-tower naturality" in source material
**In plain terms.** Re-solving a relation for another output role is compatible across every finite Taylor order: calculating at high order and truncating gives exactly the same jet as truncating first and calculating only at the lower order.
**Precise statement.** Let $J_N=\mathbb Q[D,S]_{\ge1}/(D,S)^{N+1}$ and $\tau_{N,r}:J_N\to J_r$ for $2\le r\le N$. On the regular active-role locus, the swap generator $s$ and recursively defined inverse-rechart generator $t$ commute with $\tau_{N,r}$; hence $$\tau_{N,r}(wf)=w\tau_{N,r}(f)$$ for every finite word $w\in\langle s,t\rangle$. This is a projective-system theorem at all finite orders, not an assertion of convergence for an infinite analytic germ.
**Status.** proved
**Evidence.** `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/09_cce8_role_cover/CCE_8_FINITE_TOWER_NATURALITY_THEOREM_v1.0.md`
**Relationship to classical.** special-case-of functoriality of formal inverse series and finite jet truncation.
**Connections.** (none recorded)

## Further established results

None catalogued for this subject in the audited bundle (the `further` list is empty).

## Catalogued results & reusable formulas

The complete itemised inventory for this subject — every catalogued result, definition, notation, and reusable formula, semantically consolidated — lives in the **[inventory](../inventory/role-jet-orbit-invariants.md)** (see also the [master inventory](../INVENTORY.md)). The prose above is the consolidated current-state account; the inventory is the itemised, lookup-oriented companion.

## Open problems & live directions

**Open conjectures & directions (from the inventory):**

- Construct explicit reduction functors from the role, horizon and elliptic carriers to a common selected skeleton; unreduced full-carrier equivalence is refuted by dimension, isotropy and monodromy mismatches. Evidence: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/09_cce8_role_cover/CCE_8_STAGE_REPORT_v1.0.md`
- KC3 (passive triviality kill condition): does there exist a permutation that changes channel_vector(g,H,r)? If so the invariant construction is falsified. — *armed* · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- KC7 (completeness sanity, soft kill condition): do two surfaces exist with the same {sigma_1,...,sigma_{n-1}} and orientation data that are not related by gauge — *armed; soft* · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- L3 (higher jets): is there an order-3 curvature analog (cubic/third fundamental form), and does the channel split extend to a holonomy tower HolSpec_r? — *[OPEN]* · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- Intrinsic orbit-quotient-selection principle: conjectured common categorical framework (carrier, symmetry, quotient, real chamber, selected section, wall data)  — *conjecture* · `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
- Healthy-system invariant closure identity: in a healthy (well-posed) system, phi_1 = phi_2 = phi_3 for every invariant phi in the invariant family I. · `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`
- Frontier map (F3/F4/F6/F7): degeneracy varieties beyond generic ranks remain unfactored (F3, consolidated with the 'boundary varieties unmapped' note); the loca — *[open]* · `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- Gate A/B/C: verify the S3 group-law identities s^2=t^2=e, (st)^3=e hold on random exact-rational first-, second-, and third-order jets. · `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`
- Gate D/E: for the power-law coupling P=D^m S^n, pin the orbit E(m,n) of exponent pairs under the S3 action, and verify the Euler-tower identities E_2/E_1=m+n an · `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`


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
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1_proof.py`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1_proof.py`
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
