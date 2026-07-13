# Three-channel curvature decomposition

**Teaching overview**

At a regular point of an implicit hypersurface $F=0$, the signed Gaussian
(Gauss-Kronecker) curvature $K_G=-\det(H_b)/q^2$ — built from the bordered
Hessian $H_b$ of $F$ and the squared gradient norm $q=|\nabla F|^2$ — can be
split, monomial by monomial, into three disjoint algebraic pieces: a
*coupling* channel $\kappa_c$ built purely from the off-diagonal (mixed
partial) entries of the Hessian, a *self* channel $\kappa_s$ built purely
from the diagonal (pure second partial) entries, and an *interaction*
channel $\kappa_{\mathrm{int}}$ that mixes both. The central fact of this
body of work is that $K_G=\kappa_c+\kappa_s+\kappa_{\mathrm{int}}$ is not an
approximation or a heuristic bookkeeping device: it is an exact polynomial
identity over $\mathbb Q[g,H]$, with the three monomial supports pairwise
disjoint and together exhausting the determinant's support (the source
material calls this the "three-channel $K_G$ decomposition" or the
"universal partition identity"). The same triple is reproduced independently
through a split shape operator, $S=S_c+S_s$, giving a second, structurally
different derivation of the same three numbers.

The decomposition generalizes upward and downward. Upward, via the Gauss
equation and the bilinearity of the wedge product in the shape operator, the
coupling/self split lifts to the full curvature tensor and to the whole
tower of elementary symmetric curvature invariants $\sigma_1,\dots,\sigma_{n-1}$
(a mixed-discriminant expansion $e_k=e_k(S_c)+\sum_{p+q=k}D_{(p,q)}(S_c,S_s)+e_k(S_s)$,
organizing the invariants into "floors": mean curvature, floor 1, has no
interaction term by linearity of trace; Gaussian curvature, floor 2, has
exactly one interaction term; floors $k\ge3$ are conjectural, verified
computationally only up to $n=3$). Downward, at $n=3$ the decomposition has
sharp structural consequences: any nonzero symmetric matrix with zero
diagonal has rank at least 2, so a rank-based coupling-confinement rule is
untestable at $n=3$; on any explicit (Monge-patch) surface the interaction
channel vanishes identically, forcing the coupling and self curvatures to
have a fixed sign relationship; and for purely bilinear three-variable
coupling, $K_G$ equals the coupling channel exactly, vanishing at generic
points exactly when the "coupling graph" recording which variable pairs
interact fails to close into a loop.

The decomposition's behavior under symmetry is itself a load-bearing part of
the calculus: translation preserves every channel; uniform scaling by
$\lambda$ scales every channel by $1/\lambda^2$, so channel *ratios* are
scale-invariant; rotation preserves the total $K_G$ while redistributing the
individual channels; and a defining-function gauge shift that fixes the
gradient (the "gauge-channel transport law") leaves the tangential shape
operator, and hence every $\sigma_r$ and $K_G$, exactly fixed, while the
individual channel displacements sum to zero without themselves vanishing.
No non-negative scalar function of the metric and Hessian data can represent
signed $K_G$ (both signs are explicitly witnessed), and the coupling
curvature genuinely depends on the gradient direction for every nonzero
coupling Hessian block — there is no gradient-independent reformulation of
it. A parallel numerator tower, normalized by a power of $q$ tied to the
scaling weight of each order, gives a family of coupling-sensitive
diagnostics that are exactly blind to self-faults and exactly invariant
under gradient rescaling.

The applied reach of the decomposition is wide and is documented in unusual
detail in the source corpus: a Mach-Zehnder interferometer's splitting-ratio
constraint has $K_G=0$ exactly at the ideal 50:50 ratio and grows
quadratically away from it, giving a fault diagnostic that is exactly
invariant under output-power perturbation and that the source material
reports as locating faults with perfect accuracy on a small photonic-mesh
benchmark and strong performance on a larger noisy one; a bearing-vibration
diagnostic on the CWRU dataset shows healthy machines as coupling-dominated
and faulty ones markedly more self-curvature-dominated; and a sum-of-squares
lift of transverse compatibility conditions in general-relativistic and
other physical systems produces a universal $-2$ Hessian eigenvalue,
independent of which system produced the conditions, recovering known
near-extremal Kerr approach exponents from pure eigenvalue computation. Two
claims in the corpus are explicitly refuted rather than merely qualified:
the "Essential Dimension Conjecture" biconditional (a cylinder-reduction
direction is proved, but its converse fails on the cone $x^2+y^2-z^2=0$),
and a claimed invariance of the coupling-to-total curvature ratio under
self-faults (false at the $n=3$ keystone; the corrected invariant is the
coupling numerator itself, not the ratio).

Some of the channel-polynomial and gauge-transport material, and part of the
Gaussian-curvature specialization, is also treated in a later draft
consolidating account, `DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1`, which frames
itself as absorbing the relevant sections of the underlying papers (the
draft explicitly does not retire the originals, which remain the primary
citations below). A large secondary layer of the corpus recasts the same
mathematics inside an engineering vocabulary of a "role-directed," "base-manifold,"
and "Product" triple for fault diagnosis across electrical, mechanical, and
chemical systems; that vocabulary is relayed here only where it names the
corpus's own catalogued constructs; it is not adopted as this page's own
terminology.

## Entries

### E-0043 · Beam-splitter Gaussian-curvature signature: the Mach-Zehnder $K_G=0$ diagnostic
**Corpus alias.** called "K_G=0 beam-splitter signature", "Class 1 structure" in source material
**In plain terms.** For a symmetric Mach-Zehnder interferometer constraint, the Gaussian curvature vanishes exactly at the ideal 50:50 splitting ratio and grows quadratically away from it; because the measured output enters the constraint linearly, the curvature is completely unaffected by perturbations in that output. Applied to a photonic mesh, this diagnostic locates faulty splitters with perfect accuracy on a 24-device test and strong performance (AUC 0.908) on a large noisy benchmark.
**Precise statement.** For the symmetric Mach-Zehnder constraint $F(r,\theta,T)=T-4r(1-r)\sin^2(\theta/2)$, the Gaussian curvature vanishes exactly at the design splitting ratio $r=1/2$ and grows as $|r-1/2|^2$ away from it, and because the measured power $T$ enters linearly, $K_G$ is exactly invariant under perturbations of $T$ (all second partials in $T$ vanish); applied to a $4\times4$ Clements photonic mesh the resulting diagnostic localizes faults with 100% accuracy (24/24) and achieves AUC 0.908 at 1% noise on a 2352-coupler benchmark.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/geometric_fault_localization_paperREV1-2.docx` · `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` · `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0041 · Bilinear coupling-graph correspondence for $n=3$ Gaussian-curvature vanishing
**Corpus alias.** called "coupling graph", "Whole Fish principle" in source material
**In plain terms.** When the coupling between three variables is purely bilinear (no self-curvature term), the Gaussian curvature equals the coupling curvature everywhere, and it vanishes at generic points exactly when the coupling polynomial factors — equivalently, when the "coupling graph" recording which variable pairs interact is not a closed loop. An open chain or additive pattern gives zero curvature; a closed triangle gives curvature $1/12$; a fully multiplicative pattern gives $1/3$. This clean correspondence is special to $n=3$ bilinear systems and fails to generalize.
**Precise statement.** For purely bilinear three-variable coupling ($H_s=0$), $K_G=\kappa_c$ everywhere, and $K_G=0$ at generic points if and only if the coupling polynomial factors, equivalently the coupling graph is open (non-closed): additive surface and open chain give $K_G=0$ while the closed triangle gives $K_G=1/12$ and the multiplicative surface $1/3$; at $n>3$ the correspondence fails in both directions, so it is exactly an $n=3$ bilinear phenomenon.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`
**Relationship to classical.** novel (nearest neighbor: support graphs in graphical models / sparse quadratic forms); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-022.
**Connections.** (none recorded)

### E-0036 · Bordered-minor channel reduction of the elementary symmetric curvature invariants
**Corpus alias.** called "channel-density polynomial", "channel account", "mixed discriminant" in source material
**In plain terms.** At a regular point of a hypersurface, the polynomial built from bordered minors of a two-parameter combination of the coupling and self Hessians splits into normalized channel curvatures that add up exactly to the elementary symmetric curvature invariant $\sigma_r$; the total is an intrinsic invariant, but the individual channel pieces are a gauge- and basis-dependent bookkeeping choice, not new invariants in their own right.
**Precise statement.** For a regular hypersurface point, the channel-density polynomial built from bordered minors of $tH_c+uH_s$ expands into normalized channel curvatures $\kappa_{r;p,q}$ with $\sum_{p+q=r}\kappa_{r;p,q}=\sigma_r$, giving the exact sequence $0\to\ker(\Sigma)\to\mathrm{ChannelAccount}_r\to\mathrm{InvariantCurvature}_r\to0$: the total is invariant while the channel decomposition is a gauge- and basis-relative representative in the affine fiber. The unnormalized densities always lie in $\mathbb Q$ even when $\sigma_r$ requires $\mathbb Q(\sqrt q)$, and for $n>3$ the expansion is governed by classical mixed discriminants with several interaction orders.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md` · `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`
**Relationship to classical.** special-case-of the bordered-Hessian formulas for $r$-th mean curvatures; confidence high. See NOMENCLATURE row N-016. (Also treated in the later consolidating draft `DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1`, which frames itself as absorbing this channel-polynomial/gauge section; the source paper remains the primary citation.)
**Connections.** (none recorded)

### E-0049 · Coupling-ratio fault diagnostic on the CWRU bearing dataset
**Corpus alias.** called "coupling ratio", "reference-gradient normalisation" in source material
**In plain terms.** Applied to real bearing-vibration data, healthy machine operation is essentially 100% coupling-dominated, while an inner-race fault raises the self-curvature term 250-fold and drops the coupling share to 88%. The coupling ratio itself stays stable under rescaling of the reference gradient, and fixing a consistent baseline reference gradient substantially improves fault-detection performance by removing operating-point drift.
**Precise statement.** On the CWRU bearing vibration dataset with a displacement-velocity-power constraint fit, healthy operation is 100% coupling-dominated ($\kappa_c/K_G=1.000$) while an inner-race fault raises self-curvature 250-fold and drops the coupling ratio to 0.882; the coupling ratio is empirically invariant under reference-gradient rescaling, and fixing a baseline reference gradient improves fault-detection statistics by 78-80% by removing operating-point drift.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/CWRU_Empirical_Validation/README.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0037 · Essential dimension and generalized cylinders: a refuted biconditional (Essential Dimension Conjecture)
**Corpus alias.** called "essential dimension" in source material
**In plain terms.** The conjecture states that a smooth polynomial hypersurface which can be rewritten, by an affine change of variables, using fewer than $n$ variables must be a generalized cylinder with vanishing Gauss-Kronecker curvature everywhere it is smooth — and that direction is proved. But the converse fails: the cone $x^2+y^2-z^2=0$ is developable (curvature zero everywhere) despite genuinely needing all 3 variables, so the "if and only if" form of the conjecture is false as stated.
**Precise statement.** If a smooth polynomial hypersurface reduces by affine substitution to fewer than $n$ essential variables, it is a generalized cylinder and its Gauss-Kronecker curvature vanishes at all generic points (proved); the converse is false — the cone $x^2+y^2-z^2=0$ has $K_G=0$ everywhere (developable) yet full essential dimension 3 — so the biconditional fails as stated and awaits a corrected form.
**Status.** refuted
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`
**Relationship to classical.** variant-of the classical essential-variables reduction (distinct from Reichstein's essential dimension); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-041.
**Connections.** B-016 (cross-subject reference; branch not catalogued in this bundle)

### E-0067 · Frame-relativity of the three-channel decomposition under Euclidean transformations
**Corpus alias.** called "frame relativity", "D-13/D-14" in source material
**In plain terms.** Translating the coordinate frame leaves every channel unchanged; uniform scaling by $\lambda$ scales every channel by $1/\lambda^2$ (so the ratios between channels are scale-invariant); rotation preserves the total $K_G$ exactly but redistributes it among the three channels; and signed permutations of the axes fix the whole channel triple exactly. In short, the individual channels depend on the coordinate frame, while their sum is an intrinsic, frame-independent quantity.
**Precise statement.** Under the three-channel decomposition, translation preserves each channel, uniform scaling by $\lambda$ scales every channel by $1/\lambda^2$ (so channel ratios are scale-invariant), rotation preserves $K_G$ exactly while redistributing the individual channels, and signed axis permutations fix the channel triple exactly: the channels are coordinate-frame-relative while their sum is intrinsic.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md` · `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/CLAIM_LEDGER.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** B-020 (cross-subject reference; branch not catalogued in this bundle)

### E-0066 · Gauge-channel transport law under defining-function shear
**Corpus alias.** called "gauge-channel transport law", "kernel-Sigma law", "single-edge law" in source material
**In plain terms.** Shifting the defining function by a shear that fixes the gradient leaves the tangential shape operator exactly unchanged (because the projection annihilates the gradient), so every symmetric invariant $\sigma_r$ and the total curvature $K_G$ stay invariant; the individual channel shifts sum to zero, and a single-edge coupling channel displacement obeys an explicit symbolic law. Gauge parameters add up at the Hessian level, but the resulting channel displacements do not simply add.
**Precise statement.** Under the defining-function gauge shift $H\to H+ga^T+ag^T$ (gradient fixed), the tangential shape operator $PHP$ is exactly fixed ($P$ annihilates $g$), so every $\sigma_r$ and the total $K_G$ are invariant, individual channel shifts sum to zero (kernel-Sigma law), and the single-edge law $\delta\kappa_c(te_i)=4tg_1g_2g_3H_{jk}/q^2$ holds symbolically; gauge parameters compose additively at the Hessian level but the induced channel displacements do not.
**Status.** machine-verified
**Evidence.** `cella:research/verification/recert_transport_law.py` · `cella:archive/Reference_Material/archive/old_program_sources/gauge_channel_transport_probe.py`
**Relationship to classical.** novel (nearest neighbor: choice-of-defining-function invariance for implicit hypersurfaces); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-052.
**Connections.** (none recorded)

### E-0044 · Gauss-Lovelock channel elevation and the ambient nonlinearity wall
**Corpus alias.** called "Gauss-Lovelock channel reduction", "nonlinearity wall", "KC8" in source material
**In plain terms.** Because the shape operator splits into coupling and self parts, and the Gauss equation's wedge product is bilinear, the channel split lifts cleanly to the full curvature tensor and the whole Lovelock tower of higher curvature invariants. But the ambient (bulk) curvature itself cannot be channel-split this way, because it is a genuinely nonlinear function of the metric — an obstruction confirmed by an explicit falsifiable test showing curvature of a sum is not the sum of curvatures, verified on rational metric families.
**Precise statement.** Via the Gauss equation $R^\Sigma=\bar R^T+S\wedge S$, bilinearity of the wedge in the shape operator $S=S_c+S_s$ lifts the channel split to the full $(0,4)$ curvature tensor and the whole Lovelock tower, while the ambient curvature admits no bilinear channelisation because it is a nonlinear functional of the metric ($\Gamma\sim g^{-1}dg$, $\bar R\sim d\Gamma+\Gamma\Gamma$) — an obstruction guarded by the falsifiable additivity test $\bar R[A+B]\neq\bar R[A]+\bar R[B]$, verified to hold on rational metric families.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
**Relationship to classical.** novel (nearest neighbor: Gauss equation splitting of intrinsic vs extrinsic curvature); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-003.
**Connections.** (none recorded)

### E-0068 · Gradient irreducibility of the coupling curvature
**Corpus alias.** called "gradient irreducibility" in source material
**In plain terms.** Writing the relevant quadratic form as $Q=H_c^2$ minus half its trace times the identity, the coupling curvature genuinely depends on which direction the gradient points, for every nonzero coupling Hessian — because $Q$ is never just a scalar multiple of the identity matrix. So there is no way to reformulate the coupling curvature to remove this gradient-direction dependence.
**Precise statement.** Writing $Q=H_c^2-\tfrac12\mathrm{tr}(H_c^2)I$, the coupling curvature $\kappa_c=g^TQg/|g|^4$ genuinely depends on the gradient direction for every nonzero $H_c$, because $Q$ is never a scalar multiple of the identity; no reformulation of the coupling curvature can be made gradient-independent.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T4_Gradient_Irreducibility/Gradient_Irreducibility.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0046 · Localization support theorem for triangle-indexed coupling channels
**Corpus alias.** called "localization channels", "support theorem" in source material
**In plain terms.** If the couplings are organized into triangle-indexed channels, a fault on a single coupling edge only ever moves the channels whose triangle contains that edge — the other channels are structurally guaranteed not to move — and, for $n\ge4$, every channel that should move actually does on pinned fixtures. So which channels move tells you exactly which edge is at fault.
**Precise statement.** For triangle channels $\Delta_S=T_S\nu^T(2I-J)_S\nu$ built from edge couplings, a coupling fault on a single edge $e^*$ moves exactly those channels whose triangle contains $e^*$ — the exclusion direction holds structurally ($\Delta_S$ is free of $\nu_{e^*}$ when $e^*\notin S$) and the inclusion direction is nonzero on all pinned fixtures for $n\ge4$ — so the faulted edge is recoverable from which channels move.
**Status.** machine-verified
**Evidence.** `cella:research/verification/recert_localization.py` · `cella:engine/src/cella/sensors.py`
**Relationship to classical.** novel (nearest neighbor: support-recovery / sensitivity localization results); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-072.
**Connections.** (none recorded)

### E-0048 · Monge-patch interaction vanishing and the coupling/self sign prohibition
**Corpus alias.** called "interaction curvature", "Monge prohibition" in source material
**In plain terms.** On any surface that is explicitly the graph of a function (a Monge patch), the interaction channel of curvature vanishes identically, because the relevant row of the Hessian is zero. In 3 variables this forces the coupling curvature to be non-positive and the self curvature to have the sign of $f_{xx}f_{yy}$ — so on such a graph, coupling and self curvature can never both be positive at once, a consequence that follows purely from the sign structure of the formulas.
**Precise statement.** On any explicit (Monge patch) surface $F=x_n-f(x_1,\dots,x_{n-1})$ the interaction channel vanishes identically ($\kappa_{\mathrm{int}}=0$), since the zero $n$-th Hessian row kills every coupling-self cross term; for $n=3$, $\kappa_c=-f_{xy}^2/Q^2\le0$ and $\kappa_s=f_{xx}f_{yy}/Q^2$ ($Q=1+f_x^2+f_y^2$), so $\kappa_c$ and $\kappa_s$ can never both be positive on a Monge patch — a sign prohibition that follows from the formula's sign structure alone.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md` · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** B-013 (cross-subject reference; branch not catalogued in this bundle)

### E-0047 · Non-representability of signed Gaussian curvature by a non-negative scalar function
**Corpus alias.** called "non-negativity impossibility", "kernel of Sigma" in source material
**In plain terms.** There is no way to write signed Gaussian curvature as a non-negative function of the metric and Hessian data — explicit examples witness both signs. The map that sums the three channels into $K_G$ has rank 1 with a 2-dimensional kernel (spanned by two explicit vectors), and on suitable test families the three-channel triple genuinely cannot be collapsed to fewer numbers, witnessing both signs of the interaction curvature.
**Precise statement.** No non-negative scalar function of $(g,H)$ can represent the signed Gaussian curvature (explicit both-sign witnesses exist), and the channel-summation map $\Sigma:\mathbb Q^3\to\mathbb Q$ has rank 1 with 2-dimensional kernel spanned by $(1,-1,0),(1,0,-1)$; on pinned fixture families the channel triple is non-collapsible, witnessing both signs of $\kappa_{\mathrm{int}}$.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/CLAIM_LEDGER.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0061 · Numerator tower: scale-correct normalization of the projected off-diagonal Hessian block
**Corpus alias.** called "numerator tower", "kappa_r normalization", "self-fault blindness" in source material
**In plain terms.** A tower of "numerator" curvatures, built from the elementary symmetric functions of the projected off-diagonal Hessian block and normalized by a power of $q$, is the scale-correct choice: under physical rescaling of the defining function, the numerator scales like $t^r$ and $q$ like $t^2$, so only at $r=2$ is the plain "divide by $q$" normalization actually invariant. This numerator tower is structurally blind to self-faults, is exactly invariant under rescaling the gradient with no quotient needed, responds to coupling faults, and at $r=2$ reproduces the certified coupling channel exactly.
**Precise statement.** The numerator tower $\kappa_r=e_r(PH_cP)/q^{r/2}$ is the scale-correct normalization under the physical rescaling $F\to tF$ ($e_r$ scales as $t^r$, $q$ as $t^2$; the uniform $/q$ normalization is invariant only at $r=2$); the tower is exactly self-fault blind (structurally, $\mathrm{offdiag}(H+D)=\mathrm{offdiag}(H)$ for diagonal $D$), exactly invariant under $g\to tg$ without any quotient ($P(tg)=P(g)$), responds to coupling faults, and at $r=2$ equals the certified coupling channel identically.
**Status.** machine-verified
**Evidence.** `cella:research/verification/recert_numerator_tower.py` · `cella:research/campaigns/G12_sensor_set/stage_a/normalization_pin.py` · `cella:engine/src/cella/sensors.py` · `cella:engine/tests/gate_12.py`
**Relationship to classical.** novel (nearest neighbor: higher mean curvatures restricted to an off-diagonal block); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-082.
**Connections.** B-012 (cross-subject reference; branch not catalogued in this bundle)

### E-0035 · Rank floor for zero-diagonal symmetric matrices (coupling-Hessian rank lemma)
**Corpus alias.** called "rank(H_c) >= 2 lemma" in source material
**In plain terms.** A symmetric matrix that is zero all along its diagonal but not identically zero can never have rank 1 — it must have rank at least 2 — so a rule that tries to select the coupling Hessian's rank based on whether it is rank-1 versus higher can never actually fire at $n=3$.
**Precise statement.** Any nonzero symmetric matrix with zero diagonal has rank $\ge2$ (a rank-1 symmetric matrix $\lambda vv^T$ with zero diagonal forces $v=0$); applied to the coupling Hessian block $H_c$, this makes any coupling-confinement rank-selection rule structurally untestable at $n=3$.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md` · `cella:archive/Reference_Material/Theorems and Papers Library/Audit Report Mean Curvature Decomposition.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0054 · Recursive self-audit of the bordered-Hessian curvature diagnostic (centrifuge validation)
**Corpus alias.** called "recursive self-audit", "closure tuple", "centrifuge validation" in source material
**In plain terms.** Gaussian curvature is invariant under reparametrization and unit changes (the classical Theorema Egregium), and this is exploited, together with a mean-curvature/isotropy-ratio companion, to detect purely linear variables. Re-running the diagnostic on its own output always terminates after finitely many steps, because each pass strictly reduces the dimension (surface field, then profile, then number, then constant), producing a closure tuple; an exhaustive search over all coordinate-role permutations identifies the best-conditioned assignment and flags degenerate ones.
**Precise statement.** The bordered-Hessian Gaussian curvature $K_G$ of a constraint surface is invariant under reparameterisation and units by the Theorema Egregium and is used with a mean-curvature/isotropy-ratio companion to detect linear variables; recursively reapplying the diagnostic to its own output terminates in finitely many steps by strict dimension reduction (surface field → profile → number → constant), yielding a closure tuple, and exhaustive $S_3$ role-permutation search identifies the best-conditioned role assignment and the degenerate configurations.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`
**Relationship to classical.** novel (nearest neighbor: model/basis selection over a finite symmetry group); confidence low, flagged low-confidence in the nomenclature mapping. See NOMENCLATURE row N-014.
**Connections.** (none recorded)

### E-0055 · Refutation of the coupling-ratio self-fault invariance law
**Corpus alias.** called "OG ratio law" in source material
**In plain terms.** The earlier claim that the ratio of coupling curvature to total Gaussian curvature stays fixed under self-faults turns out to be false: at the $n=3$ keystone configuration, a vertex self-fault does move that ratio (its rate of change is $1/18$). The corrected, sharper statement is that it is the coupling numerator itself — not the ratio — that stays invariant under a self-fault.
**Precise statement.** The classical clause that the ratio $\kappa_c/K_G$ is preserved under self-faults is false as stated — refuted exactly at the $n=3$ keystone, where $d/dt[\hat\kappa_c/\hat K]=1/18$ under a vertex self-fault — and its operational content survives only in the sharper corrected form: the self-fault invariant is the coupling numerator itself, not the ratio.
**Status.** refuted
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/eng2_battery.py`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** B-019 (cross-subject reference; branch not catalogued in this bundle)

### E-0057 · Sigma tower: elementary symmetric curvature invariants and their field-parity law
**Corpus alias.** called "sigma tower", "Lovelock parity", "chart condition vs regularity" in source material
**In plain terms.** The elementary symmetric functions of the shape operator's eigenvalues (for a codimension-1 constraint surface) can be computed exactly, for any number of variables, by two independent routes — summing principal minors, or the Faddeev-LeVerrier recursion — and they are automatically gauge-invariant. They obey a parity law: even-order invariants are rational, odd-order ones live in a quadratic extension. There is also a genuine asymmetry in the regularity needed: the tower itself only needs one nonzero component, but cross-checking it against another route needs every component nonzero.
**Precise statement.** The elementary symmetric functions $\sigma_1,\dots,\sigma_{n-1}$ of the shape operator $A=PHP$ of a codimension-1 constraint jet are computed exactly for generic $n$ by two independent routes (principal-minor sums and Faddeev-LeVerrier coefficients), are identically gauge-invariant because $P$ annihilates the gauge image, and satisfy the field-parity law: even orders lie in $\mathbb Q$, odd orders in $\mathbb Q(\sqrt q)$ — with a genuine chart/regularity asymmetry (the tower needs only $g\neq0$, while carrier-based cross-checks need every component $g_i\neq0$).
**Status.** machine-verified
**Evidence.** `cella:engine/src/cella/tower.py` · `cella:engine/tests/gate_11.py`
**Relationship to classical.** "sigma tower" is identical-to the elementary symmetric functions of the shape operator (higher-order mean curvatures $H_r$); confidence high. See NOMENCLATURE row N-108. "Lovelock parity" is variant-of the Lovelock/Lanczos-Lovelock invariant parity; confidence low, flagged low-confidence. See NOMENCLATURE row N-074.
**Connections.** (none recorded)

### E-0038 · Single-edge coupling channel: gauge displacement and the Lorentzian coupling quadratic form
**Corpus alias.** called "coupling-edge vector", "Lorentzian coupling metric 2I-J" in source material
**In plain terms.** When only one off-diagonal coupling entry of the Hessian is nonzero, moving along that coordinate axis displaces the coupling curvature by an explicit simple formula, and the channel stays pinned along that axis exactly when the paired coupling entry vanishes. The quadratic form governing the coupling channel has Lorentzian signature (two positive eigenvalues, one negative), with the self channel carrying the complementary all-positive form.
**Precise statement.** For a coupling channel with exactly one nonzero coupling edge $h=H_{ij}$, the gauge displacement of $\kappa_c$ along a coordinate axis is $\delta\kappa_c=4tg_ig_jg_kh/|g|^4$, so the channel is pinned along that axis exactly when the opposite coupling edge vanishes; the associated coupling quadratic form $\nu^T(2I-J)\nu$ has Lorentzian signature $(2,1)$ (eigenvalues $2,2,-1$), and the self channel carries the complementary Euclidean-type form.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md` · `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`
**Relationship to classical.** variant-of the Johnson association-scheme adjacency algebra; confidence medium. See NOMENCLATURE row N-073.
**Connections.** (none recorded)

### E-0040 · Sum-of-squares lift of a transverse compatibility locus: universal $-2$ eigenvalue
**Corpus alias.** called "lifted compatibility hypersurface", "universal -2 eigenvalue" in source material
**In plain terms.** When two or more compatibility conditions share a transverse common zero, lifting the system to a sum-of-squares form produces a singular point whose Hessian always has the same negative eigenvalue, exactly $-2$, regardless of which physical system produced the conditions; this was checked with zero exceptions across 327 points in four physics domains, and reproduces known near-extremal Kerr black-hole approach exponents.
**Precise statement.** For $k\ge2$ compatibility conditions with a transverse common zero $p$, the sum-of-squares lift $F_{\mathrm{joint}}=\sum F_i^2-X^2$ is singular at $(p,0)$ with Hessian $\mathrm{diag}(2J^TJ,-2)$: rank $k+1$, signature $(k,1,n-k)$, and negative eigenvalue exactly $-2$ independent of the system; verified with zero exceptions on 327 points across four physics domains, where near-extremal Kerr orbits reproduce the known $(1-a)^{1/2}$ and $(1-a)^{1/3}$ approach exponents from pure eigenvalue computation.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/gr_verification.py`
**Relationship to classical.** novel (nearest neighbor: Morse-theoretic normal form of a nondegenerate critical point); confidence medium. See NOMENCLATURE row N-071.
**Connections.** (none recorded)

### E-0053 · Symmetric-polynomial (Floor) hierarchy of the shape-operator invariants
**Corpus alias.** called "Floor hierarchy", "mixed discriminant expansion" in source material
**In plain terms.** The $k$-th elementary symmetric function of the shape operator's eigenvalues splits into a coupling term, a self term, and a mixed-discriminant interaction term, building a hierarchy of "floors" (mean curvature is floor 1, Gaussian curvature is floor 2). Floor 1 has no interaction term; floor 2 has exactly one; this is verified computationally on 138 surfaces. Floors 3 and up (which need at least 4 variables) follow from the same determinant-of-a-sum expansion in principle but have not yet been computationally checked.
**Precise statement.** The $k$-th elementary symmetric function of the shape-operator eigenvalues decomposes via the mixed-discriminant expansion $e_k=e_k(S_c)+\sum_{p+q=k}D_{(p,q)}(S_c,S_s)+e_k(S_s)$, giving an $(n-1)$-floor hierarchy whose Floor 1 (mean curvature) has no interaction term and whose Floor 2 (Gaussian) has one, verified on 138 surfaces; Floors $k\ge3$ (needing $n\ge4$) follow from the determinant-of-a-sum expansion but are computationally unverified.
**Status.** conjectured
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0042 · Symmetrized second variation of the Einstein tensor and the Schwarzschild coupling derivative
**Corpus alias.** called "rectangular loop holonomy", "second variation of the Einstein tensor" in source material
**In plain terms.** For the Schwarzschild metric, one particular third derivative of the metric coupling is, up to an explicit Jacobian factor, proportional to a Riemann curvature component. Generalizing this to full tensors, the second variation of the Einstein tensor has the pair-exchange symmetry and a modified Bianchi identity one would want, but it lacks the antisymmetry within each pair that the Riemann tensor has — so it should be understood as a symmetrized object containing Riemann as its "principal part," recoverable by antisymmetrizing it, rather than being Riemann itself.
**Precise statement.** For the Schwarzschild relation, the third derivative $\partial^3g_{tt}/\partial M\partial r^2$ of the coupling is proportional to the Riemann component $R_{trtr}$ up to an explicit Jacobian factor, and the full tensor generalization — the second variation of the Einstein tensor $\delta^2G(h_1,h_2)$ — has pair-exchange symmetry and a modified Bianchi identity but lacks within-pair antisymmetry, identifying it as the symmetrized second variation containing Riemann as its principal part (recoverable by antisymmetrisation), not Riemann itself.
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/gr_verification.py`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0065 · Three-channel decomposition of signed Gaussian curvature (universal partition identity)
**Corpus alias.** called "three-channel K_G decomposition", "universal partition identity" in source material
**In plain terms.** This is the central identity of the whole subject: the signed Gaussian curvature of an implicit surface, defined via the bordered Hessian determinant divided by the squared gradient norm, splits exactly and disjointly, monomial by monomial, into three pieces — a pure coupling channel (off-diagonal terms only), a pure self channel (diagonal terms only), and a mixed interaction channel. The underlying polynomial identity holds identically over the rationals, with each of the three monomial supports pairwise disjoint and together exhausting the determinant's support, and the same three-way split is reproduced independently via a split shape-operator computation.
**Precise statement.** The signed Gaussian curvature of a regular implicit surface $F=0$ in $\mathbb R^3$, $K_G=-\det(\text{bordered Hessian})/q^2$, decomposes exactly and disjointly by monomial class into three channels $K_G=\kappa_c+\kappa_s+\kappa_{\mathrm{int}}$ (pure off-diagonal coupling, pure diagonal self, and mixed interaction), and the identity $\det(H_b)=\Delta_c+\Delta_s+\Delta_m$ is the zero polynomial over $\mathbb Q[g,H]$ with pairwise-disjoint monomial supports exhausting the determinant's support; the same triple is reproduced by an independent split-shape-operator route.
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/campaign_outputs/three_channel_kg/CLAIM_LEDGER.md` · `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`
**Relationship to classical.** novel (nearest neighbor: classical bordered-Hessian (Gauss-Kronecker) curvature formula); confidence medium. See NOMENCLATURE row N-112. (Also treated in the later consolidating draft `DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1`, which frames itself as absorbing the Gaussian specialization and verification appendix of `Three_Channel_KG_Strong_Spec.md` in part; the source paper remains the primary citation.)
**Connections.** (none recorded)

### E-0060 · Two-channel decomposition of mean curvature (no interaction term)
**Corpus alias.** called "Floor 1", "no-interaction claim" in source material
**In plain terms.** The mean curvature of an implicit constraint surface splits exactly into a coupling part and a self part with no cross term, simply because trace is linear and the normal quadratic form is bilinear. This differs from the Gaussian-curvature case (which does have an interaction term) because mean curvature is linear in the Hessian while Gaussian curvature is quadratic in it.
**Precise statement.** The mean curvature of an implicit constraint surface decomposes exactly as $H=H_c\text{-part}+H_s\text{-part}$ with no interaction term, by linearity of trace and bilinearity of the normal quadratic form; the asymmetry with the Gaussian case (which carries an interaction term) is forced by the mean-curvature formula being linear in the Hessian while the Gaussian formula is quadratic.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

## Further established results

- (none in this bundle — the `further` field of the source bundle is empty)

## Catalogued results & reusable formulas

The complete itemised inventory for this subject — every catalogued result, definition, notation, and reusable formula, semantically consolidated — lives in the **[inventory](../inventory/three-channel-curvature-decomposition.md)** (see also the [master inventory](../INVENTORY.md)). The prose above is the consolidated current-state account; the inventory is the itemised, lookup-oriented companion.

## Open problems & live directions

**Open conjectures & directions (from the inventory):**

- Kill-condition suite (gauge invariance, zero-sum channel-vector shift under gauge, shape-operator identity for n=3, rational-numerator parity, single-edge law)  — *armed* · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- Ambient (intrinsic) curvature R̄ is conjectured non-additive in the metric, forbidding a bilinear channelisation of ambient curvature (unlike the extrinsic S∧S, — *armed; currently holds (PASS)* · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- L1 — does the channel vector {σ_r} encode the shape operator's principal-direction orientation, or is there a finer role-covariant frame whose invariant part is — *[OPEN]* · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- L2 — is the √q (odd-order, ℤ(√q)) tier of the curvature density a useful coupling diagnostic distinct from the rational tier, tying to a radical-chain exponent- — *[OPEN]* · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- L4 — for n≥4 does the (p,q) grid of channel curvatures κ_{r;p,q} carry hidden structure (generating function, recursion, Pascal-like identities, identically-zer — *[OPEN]* · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- L6/C2 — the n=3 channel quadratic form has Lorentzian signature (2,1) (Δ_c = ν^T(2I−𝟙𝟙^T)ν); does a signature law generalize to arbitrary (n,r), with null direc — *[OPEN]; staked conjecture candidate* · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- L7 — classify the curvature object on degenerate strata (g_i=0, umbilic points, Δ_n=0) as typed strata with explicit refusal rather than failure. — *[OPEN]* · `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
- Dual-confinement and floor-selection-rule package: rank(H_s)=r_s forces e_k(S_s)=0 for k>r_s (self-confinement); rank(H_c)=r_c forces e_k(S_c)=0 for k>r_c (coup — *HYPOTHESIS — Hypothesis with partial empirical support* · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md`
- Whether the channel decomposition holds correctly on the pre-registered n-variable test case F = wx+yz+w²−3 at (1,1,1,1) is untested pending an n-variable compu — *pre-registered test case (requires n-variable engine)* · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md`
- Essential-dimension conjecture (current form): K=0 at generic points iff essential dimension < n; holds on all twenty-one tested surfaces across n=3 and n=4 wit — *Conjecture; holds on all twenty-one tested surfaces across n = 3 and n = 4 with zero exceptions* · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`
- On the Schwarzschild metric constraint surface, the coupling-to-self curvature ratio κ_c/κ_s = 12/5 is constant at every radius. — *Computed, not independently verified in the current validation framework.* · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`
- The Innermost Stable Circular Orbit is a perfect cancellation event κ_c+κ_s+κ_int=0 rather than a true curvature zero, a structure the scalar K_G hides. — *Computed, not independently verified.* · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`
- The cosmological constant Λ is classified as a Class 1 geometric passenger, entering the constraint surface without changing the coupling class or decomposition — *Computed, not independently verified.* · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`
- Lloyd Exponent a=+2 universally for real-coefficient ODE functions vs a=0 for the Riemann zeta function (γ=0 real vs γ≈7/6 zeta), proposed as a geometric invari — *Computed, exploratory. Not in current publication track.* · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`
- Gradient focusing (fifth fault class): when |g|→0 the 1/|g|^4 denominator amplifies K_G with an approximately constant numerator, geometrically distinct from co — *HYPOTHESIS — Tier 3* · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`
- Symmetric-polynomial floor decomposition of e_k for k≥3 (e.g. Floor 3 / e₃ requiring n=4) is derived but not independently verified, pending an n-variable compu — *❌ NO (k ≥ 3); Derived* · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`
- Q4 series of open research questions: (4.1) a geometric-flow equation predicting K_G(t+dt) from K_G(t); (4.2) an action principle whose extremisation yields obs — *open question, testable hypothesis; unresolved/speculative* · `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`
- κ_int = 0 for explicit (Monge-patch) surfaces was discovered during implementation and is proposed as a remark or corollary not previously noted in the paper. — *candidate for inclusion as a remark or corollary* · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`
- Predicted detection-sensitivity scaling: K_G screening at a ~4% threshold (Δr=0.02) is estimated to cut the effective residual-distribution σ from 0.05 to ~0.01 — *n/a (predicted/estimated figures, not labeled verified)* · `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`
- Place-(i) limit traps (Phase 2): behavior of the generating function Σ_r Ĉ_r s^r at special points and its n→∞ asymptotics is an untried transcendence vein. — *[open]* · `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- Frontier F6: the ambient-curvature wall (R̄ does not channelise) is proven and bounded, but unexplored — are there special ambients (constant curvature, Einstei — *wall proven; its length / possible gates unmapped* · `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- Frontier F7: nearly every n=3 claim (nowhere-isotropic, gauge-transport laws, A_c>0) and the n=4 (2,2) population are witnessed only on a single keystone surfac — *pins have; moduli chart blank* · `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- Three-concept confluence (decomposition balance κ_c=κ_s, essential-dimension collapse, and AF saturation Δ_AF=0) observed coinciding at one geometric event on a — *OBSERVATION (single surface); "could be a deep structural connection or it could be an artefact of the symmetry"* · `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`


- (none in this bundle — the `branches` field of the source bundle is empty; branch ids referenced from entries above — B-012, B-013, B-016, B-019, B-020 — belong to other subjects' bundles and are not detailed here.)

## Sources

`cella:archive/Reference_Material/Theorems and Papers Library/Audit Report Mean Curvature Decomposition.md`
`cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`
`cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`
`cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`
`cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/CWRU_Empirical_Validation/README.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/README.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/geometric_fault_localization_paperREV1-2.docx`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T4_Gradient_Irreducibility/Gradient_Irreducibility.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/gr_verification.py`
`cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`
`cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`
`cella:archive/Reference_Material/Theorems and Papers Library/coupling_native_KG_hypothesis.md`
`cella:archive/Reference_Material/Theorems and Papers Library/decomposition_integration_report.md`
`cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`
`cella:archive/Reference_Material/archive/old_program_sources/THE_ENGINE_CLAIM_LEDGER.md`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/CL_ENG2_FAULT_SEMANTICS.md`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_ENG2.md`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/eng2_battery.py`
`cella:archive/Reference_Material/archive/old_program_sources/gauge_channel_transport_probe.py`
`cella:archive/Reference_Material/archive/older_versions/DBP STANDING RESULTS.md`
`cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md`
`cella:archive/Reference_Material/campaign_outputs/three_channel_kg/CLAIM_LEDGER.md`
`cella:archive/Reference_Material/campaign_outputs/three_channel_kg/FIXTURES.md`
`cella:archive/Reference_Material/campaign_outputs/three_channel_kg/SCHEMA.md`
`cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`
`cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`
`cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
`cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`
`cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`
`cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`
`cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`
`cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`
`cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`
`cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`
`cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
`cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
`cella:archive/pre-canon/LEADS.md`
`cella:archive/pre-canon/LEVER_AUDIT.md`
`cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
`cella:engine/src/cella/sensors.py`
`cella:engine/src/cella/tower.py`
`cella:engine/tests/gate_11.py`
`cella:engine/tests/gate_12.py`
`cella:research/campaigns/G02_two_species_account/BRIEF.md`
`cella:research/campaigns/G11_invariant_tower/BRIEF.md`
`cella:research/campaigns/G11_invariant_tower/PREREG.md`
`cella:research/campaigns/G12_sensor_set/BRIEF.md`
`cella:research/campaigns/G12_sensor_set/CLOSE.md`
`cella:research/campaigns/G12_sensor_set/PREREG.md`
`cella:research/campaigns/G12_sensor_set/stage_0/RC6_NUMERATOR_TOWER_NOTE.md`
`cella:research/campaigns/G12_sensor_set/stage_0/RC8_LOCALIZATION_NOTE.md`
`cella:research/campaigns/G12_sensor_set/stage_a/NORMALIZATION.md`
`cella:research/campaigns/G12_sensor_set/stage_a/REFERENCE_VALUES.md`
`cella:research/campaigns/G12_sensor_set/stage_a/normalization_pin.py`
`cella:research/campaigns/G12_sensor_set/stage_a/reference_values.py`
`cella:research/reports/REVIEW_Exact_Role_Channel_Geometry.md`
`cella:research/verification/recert_localization.py`
`cella:research/verification/recert_numerator_tower.py`
`cella:research/verification/recert_transport_law.py`
