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

## Newly catalogued results

### Theorems, propositions, corollaries, lemmas, predictions

**U-0001 · "If" direction: Essential dim < n → K = 0** — Essential dimension < n means F can be expressed in fewer variables via affine substitution. The constraint surface is a generalised cylinder with translation symmetry along (n − d) directions. At least (n − d) principal curvatures vanish identically. The Gauss-Kronecker curvature (product of all principal curvatures) is therefore zero. This is a theorem, not a conjecture. It follows from standard differential geometry of cylinders.
Tag: "EFFECTIVELY PROVEN"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

**U-0007 · Abstract reduction law (channel exact sequence)** — Let $C_r$ be a channel-account space at order $r$ and let $\Sigma:C_r\to I_r$ be a surjective reduction onto an invariant range. Then \[ 0\longrightarrow\ker\Sigma\longrightarrow C_r\xrightarrow{\ \Sigma\ }I_r\longrightarrow0 \] is exact, and $C_r/\ker\Sigma\cong I_r$ is the invariant. The fibre over a fixed value of $I_r$ is the channel account: a representative may move inside the fibre under chart or gauge change while the reduced invariant is fixed.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0012 · Alexandrov-Fenchel Engagement hypothesis** — When both Ŝ_c and Ŝ_s are positive semidefinite, the Alexandrov-Fenchel inequality holds: κ_int² ≥ 4 κ_c κ_s The interaction is bounded from below — coupling and self curvature with the same sign cannot coexist without forced crosstalk.
Tag: "OBSERVED PATTERN — Tier 3 / Hypothesis with partial evidence"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md`

**U-0013 · All time-series data is Monge** — All time-series data is Monge: Every regression-fitted surface P = f(D, S) is explicit. This means ALL deployed time-series diagnostics have κ_int = 0, guaranteeing a clean coupling/self separation.
Tag: "PROVEN — Tier 1"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`

**U-1593 · bordered-minor channel reduction (thm:reduction)** — Fix the oriented shape operator \[ P=I-\frac{gg^{\mathsf T}}q,\qquad S=-\frac{PHP}{\sqrt q}. \] Then \[ \sigma_r(S) =\frac{\widehat{\mathcal C}_r(1,1)}{q^{(r+2)/2}} =\sum_{p+s=r}\kappa_{r;p,s}. \] If $V_r=\R^{r+1}$ is the ambient coefficient space and \[ \Sigma_r:V_r\to\R,\qquad (c_0,\ldots,c_r)\longmapsto\sum_jc_j, \] then \[ 0\longrightarrow\ker\Sigma_r \longrightarrow V_r \mathop{\longrightarrow}^{\Sigma_r}\R \longrightarrow0 \] is exact. A geometrically realizable channel vector lies in the affine hyperplane over the reduced elementary extrinsic curvature $\sigma_r$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0040 · Canonical elementary curvature invariant \(\sigma_r\)** — and the canonical elementary curvature invariant is their sum: \[ \boxed{ \sigma_r = \sum_{p+q=r}\kappa_{r;p,q} = \frac{\widehat{\mathcal C}_r(1,1)}{q^{(r+2)/2}}. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0042 · Canonical invariant reduction exact sequence** — The whole construction reduces to the exact sequence \[ \boxed{ 0\longrightarrow\ker\Sigma \longrightarrow \operatorname{ChannelAccount}_r \xrightarrow{\ \Sigma\ } \operatorname{InvariantCurvature}_r \longrightarrow0. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0043 · Canonical reduction map \(\Sigma\)** — has a canonical reduction map \[ \boxed{ \Sigma:C_r\longmapsto \sum_{p+q=r}\kappa_{r;p,q}=\sigma_r. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0059 · Channel triple moves in an affine plane** — \[\boxed{\Delta\kappa_c+\Delta\kappa_s+\Delta\kappa_{int}=0.}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0068 · ChannelSpectrum specialization for n=3** — For n=3, this specializes to: trace/mean channels: \tau_c,\tau_s; Gaussian channels: \kappa_c,\kappa_s,\kappa_{int}; power traces: P_k(t,u), reducible by Cayley-Hamilton after k=2.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0069 · ChannelSpectrum specialization for n>3** — For n>3, it gives: all elementary curvature orders; separated interaction orders (p,q); exact rational densities even when normalized curvature leaves \mathbb Q.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0085 · Class Transition Detection** — The recursive self-audit may reveal that the coupling complexity class changes between levels. For example, a Class 1 coupling at Level 0 (linear passenger present) may produce a Class 2 meta-coupling at Level 1 (no linear passenger). This class transition indicates hidden structural complexity not visible to single-pass analysis.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0086 · Clean two-way decomposition** — Clean two-way decomposition: On explicit surfaces, K_G splits into exactly two components with no cross-talk. Diagnostic interpretation is unambiguous.
Tag: "PROVEN — Tier 1"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`

**U-0089 · Compact exact classifier for rational quadratic implicit surfaces** — All channels follow from \Delta_c=2\|\nu\|^2-(\mathbf1\cdot\nu)^2, \qquad \Delta_s=\frac12\|w\|^2-\frac12(\mathbf1\cdot w)^2, \qquad \Delta_m=2\nu\cdot w. This is a compact exact classifier for every rational quadratic implicit surface in three variables.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0094 · Conjecture 1 (original, companion paper v3)** — For a polynomial constraint F(x₁, ..., xₙ) = 0 defining a smooth hypersurface, the Gauss-Kronecker curvature K = 0 at all generic points if and only if the essential dimension of F is strictly less than n.
Tag: "PARTIALLY PROVEN, PARTIALLY FALSIFIED"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

**U-0096 · Consequences of the gauge law** — Consequences: 1. The total K_G is an intrinsic surface invariant. 2. The three-channel vector is a defining-function-relative diagnostic unless a canonical gauge is fixed. 3. If the physical variables/sensor channels privilege a defining expression, this is acceptable and useful. 4. If one wants gauge-invariant channel diagnostics, the split must be performed after passing to the projected second fundamental form B=PHP, not directly on H. That gives a different object and should not be mixed with the canonical keystone channels without an explicit mode label.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0102 · Convergence Guarantee (dimensional cascade)** — The recursive procedure converges within a finite number of iterations (typically 3 to 4 for three-variable systems) due to a dimensional cascade: each recursive level reduces the dimensionality of the diagnostic output by one degree, progressing from a two-dimensional surface field (infinitely many values) to a one-dimensional profile (a function of one parameter) to a single number to a constant. Once the output is a constant, further recursion produces no new information.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0926 · Corollary 1 — Cone Aspect Ratio = Condition Number** — **Corollary 1 — Cone Aspect Ratio = Condition Number:** AR = σ_max(J) / σ_min(J). Well-conditioned compatibility → round cone. Ill-conditioned → needle-like cone.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0930 · Corollary 2 — Null Axis = Family Symmetry** — **Corollary 2 — Null Axis = Family Symmetry:** If the compatibility conditions admit a one-parameter family γ(t), then γ'(0) lies in ker(J) and therefore in the null space of H. The null axis is the geometric shadow of the solution family's continuous symmetry.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0105 · Corollary 3 — Coupling Graph at Vertex** — **Corollary 3 — Coupling Graph at Vertex:** (2JᵀJ)_{jl} = 2 Σᵢ (∂Fᵢ/∂xⱼ)(∂Fᵢ/∂xₗ). Edge (j,l) present iff some constraint Fᵢ has gradient with nonzero components in both xⱼ and xₗ directions. The coupling graph is the union of gradient support graphs.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0107 · Corrected conjecture, Option 1 (exclusion)** — K = 0 at generic points on a non-developable smooth hypersurface iff essential dimension < n.
Tag: "proposed restatement"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

**U-0108 · Corrected conjecture, Option 2 (disjunction)** — K = 0 at generic points → essential dim < n OR the surface is ruled/developable.
Tag: "proposed restatement"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

**U-0116 · Coupling graph correspondence (bilinear, n=3)** — For bilinear constraint equations in three variables, K_G = 0 if and only if the coupling graph has open topology (the coupling polynomial factors). Graph closure is necessary and sufficient for nonzero curvature. At higher polynomial degree and in dimensions n > 3, this graph correspondence breaks: factorable polynomials can have nonzero curvature, and connected coupling graphs can have zero curvature.
Tag: "established for bilinear n=3; breaks at higher degree/dimension"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0121 · Coupling-channel edge-vector lemma** — \[\boxed{\Delta_c=2\|\nu\|^2-(\mathbf 1\cdot\nu)^2=u^T(2I-J)\nu,}\] where \(J=\mathbf1\mathbf1^T\). The metric \(2I-J\) has signature \((2,1)\). The pure coupling channel is therefore a Lorentzian quadratic form in the weighted coupling-edge vector.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0122 · Coupling-confinement** — **Coupling-confinement:** If rank(H_c) = r_c, then e_k(Ŝ_c) = 0 identically for all k > r_c.
Tag: "HYPOTHESIS — Hypothesis with partial empirical support"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md`

**U-0123 · Coupling-confinement first engages at n = 4 (Structural Consequence 2)** — Coupling-confinement first engages at n = 4. At n = 4, Floor 3 exists (k = 3). If rank(H_c) = 2, then e₃(Ŝ_c) = 0 — coupling curvature vanishes on the top floor.
Tag: "PROVEN (stated as Structural Consequence of the proven lemma)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`

**U-0124 · Coupling-confinement untestable at n = 3 (Structural Consequence 1)** — Coupling-confinement is untestable at n = 3. The confinement theorem says e_k(Ŝ_c) = 0 for k > rank(H_c). At n = 3, the only floor is Floor 2 (k = 2). Since rank(H_c) ≥ 2, the confinement bound never engages — coupling curvature is always allowed on Floor 2.
Tag: "PROVEN (stated as Structural Consequence of the proven lemma)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`

**U-0126 · Coupling-structural / value-symmetric complementarity** — The coupling-structural and value-symmetric classes are complementary: a function is coupling-structural if and only if it is not value-symmetric.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0135 · Curved-ambient extension (Gauss equation channel split)** — The channel reduction extends to a curved ambient space through the Gauss equation, which reads schematically \[ R^\Sigma=\overline R^{\,T}+S\wedge S, \] where $R^\Sigma$ is the intrinsic curvature of the role surface, $\overline R^{\,T}$ is the tangential part of the ambient background curvature, and the extrinsic term is quadratic in the shape operator $S$. Applying the DBP split to the shape operator, $S=S_c+S_s$, the wedge is bilinear, so \[ S\wedge S=S_c\wedge S_c+\bigl(S_c\wedge S_s+S_s\wedge S_c\bigr)+S_s\wedge S_s =R_{cc}+R_{\mathrm{int}}+R_{ss}: \] the extrinsic contribution channelises into pure-coupling, interaction, and pure-self parts exactly as in the flat case. Hence \[ \text{intrinsic invariant}=\text{ambient input}+\text{extrinsic DBP-channel account}. \] The ambient term $\overline R^{\,T}$ is \emph{not} forced into the same self/coupling split, and this is a boundary of the construction with a named cause rather than a gap in it: the extrinsic term is a bilinear function of the shape operator and therefore splits along the role frame, whereas the ambient curvature is not a bilinear function of the same role data, so no channel split is available for it unless the application supplies a separate role frame for the ambient geometry itself.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0140 · D-13 (Coordinate Dependence — OE-5 CONFIRMED)** — **D-13 (Coordinate Dependence — OE-5 CONFIRMED):** 30° rotation on the mixed surface x² + xy + z² − 3 changed the coupling ratio from 0.333 to 0.622 (+87% κ_c magnitude, +465% κ_s magnitude). The sum K_G preserved to 0.001%.
Tag: "OE-5 CONFIRMED"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

**U-0141 · D-14 (Scale Invariance)** — **D-14 (Scale Invariance):** Under uniform scaling by λ, every component scales by exactly 1/λ². All ratios preserved exactly. Tested on saddle (λ=2), mixed surface (λ=2), and paraboloid (λ=2).
Tag: "Tier 1, PROVEN (empirically characterised)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

**U-0142 · D-6 — Interaction Curvature Vanishes on Explicit Surfaces (main statement)** — For any explicit constraint surface F = x_n − f(x₁, ..., x_{n-1}), the interaction curvature κ_int = 0 identically.
Tag: "PROVEN — Tier 1"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`

**U-0153 · Deployment Implications** — 1. **Fixed installations:** Decomposition interpretation valid (sensor frame doesn't change) 2. **Fleet comparisons (same sensor frame):** Valid via coupling ratio (scale-invariant) 3. **Fleet comparisons (different sensor orientations):** Require coordinate frame alignment 4. **Cross-site K_G comparison:** Always valid (intrinsic, Theorema Egregium)
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

**U-0156 · Detection sensitivity and scaling-law impact** — At typical photonics test equipment precision (≤1% measurement noise), the detection threshold is approximately 4% (Δr = 0.02). ... If K_G screening removes all components with |Δr| > 0.02, the effective σ of the remaining truncated distribution drops from the population value (e.g., 0.05) to approximately 0.019, reducing the residual matrix error ε_c by 7×. Equivalently, the same error budget that previously constrained the mesh to N ≈ 64 now supports N ≈ 450.
Tag: "n/a (predicted/estimated figures, not labeled verified)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`

**U-0157 · det₂ additivity/interaction expansion** — det₂(A+B) = det₂(A) + det₂(B) + tr(A)tr(B) − tr(AB)
Tag: "shape-operator equivalence"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0175 · Enables Two Lights** — Enables Two Lights: The projection-based computation method relies on D-6 to guarantee the decomposition remains clean after variable elimination via the implicit function theorem.
Tag: "PROVEN — Tier 1"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`

**U-0176 · Endpoint vs opposite-vertex gauge principle for the keystone** — \[\boxed{\text{endpoint gauges of the active coupling edge preserve }\kappa_c;\text{ opposite-vertex gauges move it.}}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0182 · Equivalence-class membership, not privileged projection** — Theorem~\ref{thm:main} characterises \emph{which} scalar functions are $\T$-invariant --- those factoring through $K$, with the value-symmetric functions as the complementary residual. It does \emph{not} single out a privileged representative or projection within a class. Every candidate scalar projection of a typed geometric object --- maximum over the unit sphere, contraction along $\nabla K_{G,\mathrm{tangent}}$, principal-direction contraction, gradient-axis contraction --- factors through $K$ and is equally $\T$-invariant. The theorem is silent on which to designate ``primary''; any reading that it resolves that choice overreaches its scope.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0183 · Equivalent external formulation of coupling-structural** — Definition~\ref{def:coupling-structural} is equivalent to: $\varphi$ is coupling-structural if and only if there exist two couplings $\oplus_1$, $\oplus_2$ and values $a$, $b$ with $a \oplus_1 b = a \oplus_2 b$ such that $\varphi(a, b, a \oplus_1 b;\; \oplus_1) \neq \varphi(a, b, a \oplus_2 b;\; \oplus_2)$. The equivalence is immediate: a function of the multiset $\{D,S,P\}$ does not reference $\oplus$ and therefore assigns the same value regardless of which coupling produced the triple. Conversely, a function that is not expressible from the multiset alone must depend on coupling structure, which different couplings can realise differently at the same values.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0988 · Essential dimension conjecture** — Conjecture: K = 0 at generic points if and only if the essential dimension is strictly less than n. This conjecture holds on all twenty-one tested surfaces across n = 3 and n = 4 with zero exceptions.
Tag: "Conjecture; holds on all twenty-one tested surfaces across n = 3 and n = 4 with zero exceptions"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0186 · Exact invariance of K_G under output perturbation (Class 1 structure)** — In the MZI constraint F(r, θ, T) = T − 4r(1−r)sin²(θ/2), the measured output T enters linearly. It is the Class 1 passenger in the coupling class taxonomy of the second parent application. The following second partial derivatives vanish identically: ∂²F/∂T² = 0, ∂²F/∂T∂r = 0, ∂²F/∂T∂θ = 0. Because K_G is computed entirely from second partial derivatives of F (via the bordered Hessian), and all second derivatives involving T vanish, K_G is exactly invariant under perturbations of T.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0195 · Exact-Q density object for n=4 K_GK** — Because n=4 has q^{5/2} in the denominator, the exact-\mathbb Q object is the density \widehat K_{p,q}=[t^pu^q]\mathcal K(t,u).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0198 · Exactness is a rational-metric property, not a flat one** — `K_G = det(II)/det(I)` in a **rational tangent frame** stays in ℚ for **any rational metric** — `ḡ ≠ I` gives `K_G = −9/169` (exact, ≠ Euclidean −3/49). The **ambient** curvature of a genuinely curved rational metric is exact-ℚ too: `ds² = dx² + (1+x²/2)² dy²` → `K = −2/3`, **no √ anywhere**. Reason: curvature is a *rational* function of `(g, ∂g, ∂²g)` — Christoffels and Riemann never introduce a root. The √ enters **only** via orthonormalisation (the vielbein, a √ of ḡ) and the odd-order normalisation.
Tag: "[PROVEN + MEASURED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0199 · Exactness parity law** — If g,H\in\mathbb Q, then every coefficient [t^pu^q]\mathcal E_r(t,u)\in\mathbb Q. The normalization is q^{(r+2)/2}. Therefore: if r is even, \sigma_{r;p,q}\in\mathbb Q; if r is odd, \sigma_{r;p,q}\in \mathbb Q/\sqrt q, unless q is a rational square.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0210 · Exhaustive decomposition** — Every $\T$-invariant function $\varphi$ decomposes uniquely as $\varphi = \varphi_K + \varphi_{\mathrm{sym}}$, where $\varphi_K$ factors through $K$ (coupling-structural component) and $\varphi_{\mathrm{sym}}$ factors through the elementary symmetric polynomials $e_1, e_2, e_3$ (value-symmetric component). There is no third category.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0211 · Exhaustive disjoint grouping of expansion into Δ_c, Δ_s, Δ_m** — Pure coupling terms (only off-diagonal Hessian entries H₁₂,H₁₃,H₂₃): H₂₃²g₁² + H₁₃²g₂² + H₁₂²g₃² − 2H₁₃H₂₃g₁g₂ − 2H₁₂H₂₃g₁g₃ − 2H₁₂H₁₃g₂g₃ This is `Δ_c`. Pure self terms (only diagonal Hessian entries H₁₁,H₂₂,H₃₃): −H₂₂H₃₃g₁² − H₁₁H₃₃g₂² − H₁₁H₂₂g₃² This is `Δ_s`. Mixed interaction terms (one coupling entry and one self entry): 2H₁₂H₃₃g₁g₂ + 2H₁₃H₂₂g₁g₃ + 2H₁₁H₂₃g₂g₃ This is `Δ_m`. The partition is exhaustive and disjoint. No term is omitted and no term is counted twice. Because `K_G = −det(H_b)/q²`, the sign of each channel is the negative of the sign of its determinant component.
Tag: "exhaustive and disjoint"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0217 · Extension path for σ_2 across dimension** — for n=3, \sigma_2=K_G; for n=4, \sigma_2 is the pairwise principal-curvature sum k_1k_2+k_1k_3+k_2k_3; for general n, \sigma_2 is the scalar-curvature-like elementary invariant of the hypersurface.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0220 · F6: the ambient curvature obstruction is a proven bounded wall** — R^T doesn't channelize (not bilinear in the shape operator) — a proven, bounded wall.
Tag: "[wall proven; its length / possible gates unmapped]"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0227 · Final concise claim** — The missing geometry-side native is now specified: signed Gaussian curvature decomposes exactly as `K_G = κ_c + κ_s + κ_int`, where the three channels are the exhaustive monomial partition of the bordered-Hessian determinant relative to the privileged variable basis. The keystone surface proves the interaction channel is essential: pure coupling and pure self cancel, leaving `κ_int = K_G = −3/49`. Therefore the former non-negative scalar is not merely incomplete; it is structurally incapable of representing the object. The path forward is an eval-tier exact-ℚ build with typed-gradient/Hessian provenance, hard retrodiction gates, and only then fenced substrate-promotion review.
Tag: "strongest defensible claim"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0237 · Floor 1 — Mean Curvature Decomposition** — The mean curvature H of an implicit constraint surface decomposes exactly as: H = H_c + H_s (no interaction term) where: H_c = −g^T H_c g / (2|g|³) H_s = (|g|² tr(H_s) − g^T H_s g) / (2|g|³)
Tag: "PROVEN — Tier 1 (independently audited)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`

**U-0238 · Floor 1 — mean curvature decomposition** — Floor 1 | k=1 | Mean curvature | Components: 2 | Interaction terms: 0 (no interaction) | Independently verified? ✅ YES (Gemini audit)
Tag: "✅ YES (Gemini audit); Proven"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

**U-0239 · Floor 2 — Gaussian curvature (K_G) decomposition** — Floor 2 | k=2 | Gaussian curvature (n=3) | Components: 3 | Interaction terms: 1 (κ_int) | Independently verified? ✅ YES (138 surfaces)
Tag: "✅ YES (138 surfaces); Proven"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

**U-0240 · Floor 3 — e₃ decomposition (n=4 required)** — Floor 3 | k=3 | e₃ (n=4 required) | Components: 4 | Interaction terms: 2 distinct orders | Independently verified? ❌ NO (needs n-var engine)
Tag: "❌ NO (needs n-var engine); Not yet validated"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

**U-0243 · Frontier item F6 — ambient-curvature wall, proven bounded but never walked along** — R^T doesn't channelize (not bilinear in the shape operator) -- a proven, bounded wall. Never walked along it: are there special ambients (constant curvature, Einstein, symmetric spaces) where R^T does split, or where the obstruction itself carries channel structure?
Tag: "wall proven; its length / possible gates unmapped"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1029 · Frontier item F7 — genericity witnessed only on single points, not Zariski-dense** — Nearly every n=3 claim (nowhere-isotropic, the gauge-transport laws, A_c>0) is witnessed on the single keystone surface; the n=4 (2,2) population on one surface, one point. 'Generic' is asserted, never shown Zariski-dense.
Tag: "pins have; moduli chart blank"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0247 · Full e1/e2 axis kappa_c-preservation** — Thus \((1,0,0)\) and \((0,1,0)\) are not isolated coincidences. They lie on a full \(\kappa_c\)-preserving gauge sheet. In fact every pure \(e_1\)-axis gauge \((u,0,0)\) and every pure \(e_2\)-axis gauge \((0,v,0)\) preserves \(\kappa_c\) for all rational \(u,v\).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0253 · Gauge invariance of shape operator and σ_r; channel account shift in ker Σ** — Hence the shape operator S is unchanged, **every σ_r is preserved**, and the channel account shifts inside `ker Σ`: C_r(g̃, H̃) − C_r(g, H) ∈ ker Σ (n=3: δκ_c + δκ_s + δκ_int = 0). [MEASURED] This is the true chart-change action: not scalar change, but zero-sum redistribution of channel account.
Tag: "[MEASURED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0254 · Gauge invariance of total curvature (PGP=0)** — Because Pg=0, PGP=0. So the total curvature is unchanged.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0260 · Gauge transport of channel triple** — The reduction $\Sigma$ of §6 has a nontrivial kernel: the zero-sum plane for the Gaussian case. A channel representative is therefore gauge- and frame-relative, free to move inside the fibre over the fixed invariant. Concretely, while the graph-channel formula sets $\kint=0$ in any graph gauge, transport between graph sections of the same relation, or passage to a non-graph implicit gauge, moves weight between $\kc$, $\kint$ and $\ks$ along $\ker\Sigma$, with $\KG=\sigma_2$ held fixed. The interaction channel is therefore live precisely when the working gauge is not a graph gauge; the keystone of Appendix B exhibits an implicit relation whose entire curvature is carried by $\kint$.
Tag: "[symbolic]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-1641 · gauge-channel transport (cor:gauge)** — The oriented shape operator and every $\sigma_r$ are fixed, while \[ C_r(\widetilde F)-C_r(F)\in\ker\Sigma_r. \] For $n=3,r=2$ this is \[ \delta\kc+\delta\kint+\delta\ks=0. \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0269 · Gauss equation and the tensor-level channel split** — For `Σᵐ ⊂ (Mᵐ⁺¹, ḡ)`, unit normal ν, shape operator S, ambient curvature R̄: R^Σ = R̄ᵀ + S∧S, (S∧S)(X,Y,Z,W) = ⟨SX,Z⟩⟨SY,W⟩ − ⟨SX,W⟩⟨SY,Z⟩. `S∧S` (Kulkarni–Nomizu) is **bilinear in S**, so `S = S_c + S_s` lifts to a three-channel split of the entire extrinsic curvature **tensor**: S∧S = R_cc + R_int + R_ss, R_cc = S_c∧S_c, R_ss = S_s∧S_s, R_int = S_c∧S_s + S_s∧S_c. The reduction is therefore **not scalar-confined** — it is a (0,4)-tensor statement whose contractions give the scalar channels. Holds on all 81 tangent 4-tuples of a dim-3 hypersurface; a sample sectional curvature equals `κ_c+κ_int+κ_s` exactly.
Tag: "[PROVEN + MEASURED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0275 · General floor k decomposition** — Floor k | k | e_k | Components: k+1 | Interaction terms: k−1 | Independently verified? ❌ NO (k ≥ 3)
Tag: "❌ NO (k ≥ 3); Derived"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

**U-0278 · General single-edge lemma: endpoint gauges preserve kappa_c** — A pure gauge along either endpoint \(e_i\) or \(e_j\) adds a null vector tangent to the \(\Delta_c\)-level set. Hence \[\boxed{\delta\kappa_c(t e_i)=0,\qquad\delta\kappa_c(t e_j)=0}\] for all rational \(t\).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0279 · General single-edge lemma: setup** — Suppose a surface has, at the point, exactly one nonzero coupling edge \[H_{ij}=h,\] with \(H_{ik}=H_{jk}=0\), and let \(k\) be the remaining index. Then the base coupling vector has only one nonzero component: \[\nu_k=g_kh.\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0282 · Gradient focusing / phase-transition correspondence hypothesis** — Plausible physical interpretation: thermodynamic phase transitions correspond to gradient focusing rather than coupling singularities
Tag: "Consistent with Finding 3 (cone tip progression — near-zero gradient amplification); "Not a theorem. The mathematical content is correct: when |g| → 0, the 1/|g|⁴ factor amplifies noise catastrophically. The physical interpretation — that thermodynamic phase transitions correspond to gradient focusing rather than coupling singularities — is plausible but untested across enough systems to be called a theorem. Reframe as a hypothesis.""
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`

**U-0283 · Gradient Focusing mechanism (fifth fault class)** — At a phase transition, |g| reaches a local minimum (one gradient component → 0 because the isotherm inflects). The |g|⁴ denominator shrinks, K_G spikes — but the numerator stays approximately constant. This is geometrically distinct from coupling/self/interaction faults.
Tag: "HYPOTHESIS — Tier 3"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`

**U-0286 · Gradient irreducibility theorem** — The gradient of F — which defines the normal to the constraint surface and therefore the tangent plane on which curvature is measured — enters the coupling curvature κ_c as a free variable that cannot be eliminated by any choice of formulation. ... the coupling curvature on a surface is the cross-section of the ambient coupling tensor projected onto the tangent plane, and the tangent plane's orientation is an intrinsic part of the measurement. No decomposition, no change of coordinates, and no alternative formulation can separate the "what" (the coupling) from the "where" (the surface orientation) [Lloyd, 2026d, Theorem 4].
Tag: "geometric fact; cited as Theorem 4 in Lloyd 2026d"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0302 · Hessian structure argument (proof)** — The Hessian of F = x_n − f(x₁, ..., x_{n-1}) has a zero n-th row and n-th column (except for the diagonal entry H_nn which is also zero for explicit surfaces). This structure causes all H_c · H_s cross-products to vanish, yielding κ_int = 0 exactly.
Tag: "PROVEN — Tier 1"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`

**U-1051 · Homogeneous-degree Euler identities for E1,E2,E3** — If `f` is homogeneous of degree `r`, then on the graph `z=f(x,y)`: \[ \mathcal E_1=(1-r)z, \] \[ \mathcal E_2=-r(r-1)z, \] \[ \mathcal E_3=-r(r-1)(r-2)z. \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0306 · HVP Tests 2.4/2.5 invalidity (Structural Consequence 3)** — HVP Tests 2.4 and 2.5 are mathematically invalid as originally written (they assumed rank(H_c) = 1 was possible). Flagged for revision.
Tag: "PROVEN (stated as Structural Consequence of the proven lemma); flagged for revision"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`

**U-0341 · Invariance of \(\sigma_r\) under gauge; channel shift lies in \(\ker\Sigma\)** — Therefore every total elementary curvature \(\sigma_r\) is preserved, while the channel account may change: \[ \boxed{ C_r(\widetilde g,\widetilde H)-C_r(g,H)\in\ker\Sigma. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0342 · Invariance of total K_G under gauge** — \[\boxed{\kappa_c(u,v,w)+\kappa_s(u,v,w)+\kappa_{int}(u,v,w)=-{3\over49}}\] for every rational gauge vector \((u,v,w)\).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0345 · Invariant quotient \(C_r/\ker\Sigma\cong\sigma_r\)** — Thus the invariant object is the quotient \[ \boxed{ C_r/\ker\Sigma\cong \sigma_r, \qquad \ker\Sigma= \{\delta C_r:\sum\delta\kappa_{r;p,q}=0\}. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-1062 · ISCO as Perfect Cancellation** — The Innermost Stable Circular Orbit is a perfect cancellation event: κ_c + κ_s + κ_int = 0. It is not a true curvature zero but a cancellation of the three components. The decomposition reveals structure that scalar K_G hides.
Tag: "Computed, not independently verified."
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`

**U-0358 · K_G invariance vs channel allocation (general principle)** — \[\boxed{\text{gauge changes do not alter }K_G,\text{ but act nontrivially on the channel allocation.}}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0367 · KC1 — gauge invariance (kill condition)** — **KC1 — gauge invariance.** ∃ (g,H), gauge a, r with `sigma_numerator(g, gauge_H(g,H,a), r) ≠ sigma_numerator(g,H,r)`.
Tag: "armed"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0368 · KC2 — zero-sum residue (kill condition)** — **KC2 — zero-sum residue.** ∃ gauge where the channel-vector shift `Σ(C_r(g̃,H̃) − C_r(g,H)) ≠ 0`.
Tag: "armed"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0370 · KC4 — shape-operator identity, n=3 (kill condition)** — **KC4 — shape-operator identity (n=3).** `σ_2 ≠ channel sum`, or `σ_2·q ≠ e₂(PHP)`, or `σ_1·q⁻¹ ≠ −tr(PHP)`.
Tag: "armed"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0371 · KC5 — parity / rational numerator (kill condition)** — **KC5 — parity / rational numerator.** ∃ r with `sigma_numerator(g,H,r) ∉ ℚ` (it must always be rational; the √q lives only in the denominator).
Tag: "armed"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0372 · KC6 — single-edge law, n=3 (kill condition)** — **KC6 — single-edge law (n=3).** ∃ single-axis gauge with `δκ_c(t·e_k) ≠ 4t·∏g·H_opp/q²`.
Tag: "armed"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0374 · KC8 — ambient nonlinearity wall (kill condition, guards §14.4)** — **KC8 — ambient nonlinearity wall (guards §14.4).** The ambient curvature `R̄` must be **non-additive** in the metric: `R̄[ḡ_a + ḡ_b] ≠ R̄[ḡ_a] + R̄[ḡ_b]` for generic rational metrics — this is precisely what forbids a *bilinear* channelisation of the ambient (unlike the extrinsic `S∧S`, which is bilinear and therefore *does* channelise, §14.1). KC8 **fires** iff some generic family shows `R̄` additive/bilinear in ḡ; that would breach the §14.4 wall and mean a bilinear ambient channelisation exists — **a real discovery, not a bug.** Implemented in `dbp_riemannian_checks.py` (currently holds: `R[A+B] ≠ R[A]+R[B]`).
Tag: "armed; currently holds (PASS)"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0387 · L1 — orientation dof (open lead)** — **L1 — orientation dof.** `{σ_r}` are the scalar invariants; S also carries principal-direction orientation. Does the channel vector encode it? Is there a finer *role-covariant frame* whose invariant part is exactly `{σ_r}` and whose covariant part is a clean orientation observable?
Tag: "[OPEN]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0388 · L2 — odd-order diagnostic (open lead)** — **L2 — odd-order diagnostic.** σ_odd ∈ ℚ(√q). Is the √q-tier a useful coupling diagnostic distinct from the rational tier? Two-tier reduction (rational = Cella-exact even curvatures; √q = odd). Ties to the transfer-function exponent-family paper (radical chains).
Tag: "[OPEN]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0390 · L4 — the κ_{r;p,q} grid, n≥4 (open lead)** — **L4 — the κ_{r;p,q} grid (n≥4).** For n≥4 the channel vector has many components. Hidden structure in the (p,q) grid — generating function, recursion, Pascal-like identities, channels that are always zero or always equal?
Tag: "[OPEN]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0392 · L6 — Lorentzian signature, general (n,r) (open lead)** — **L6 — Lorentzian signature.** n=3 gives `Δ_c = νᵀ(2I−𝟙𝟙ᵀ)ν`, signature (2,1). Does the channel quadratic form have a fixed signature for general (n,r)? A light-cone reading where null directions = gauge-rigid directions?
Tag: "[OPEN]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0393 · L7 — singular-strata typing (open lead)** — **L7 — singular-strata typing.** Classify the curvature object on the boundary where the reduction degenerates (`gᵢ=0`, umbilic, `Δ_n=0`), as typed strata with explicit refusal — consistent with the substrate axiom "degeneracy is a stratum, not a failure."
Tag: "[OPEN]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0396 · LEAD-1 C2 — signature law** — (C2) signature law generalizing the n=3 Lorentzian (2,1) coupling form
Tag: "staked conjecture candidate"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1101 · Lloyd Exponent and Zeta** — Lloyd Exponent a = +2 universally for real-coefficient ODE functions; a = 0 for Riemann zeta. γ = 0 for all real functions, γ ≈ 7/6 for zeta — geometric invariant distinguishing real from complex analytic zero structure.
Tag: "Computed, exploratory. Not in current publication track."
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`

**U-0403 · Load-Bearing Claim (no interaction term / linear vs. quadratic contrast with Floor 2)** — The "no interaction term" result is load-bearing. It was flagged as the focus of the independent audit. The absence of κ_int on Floor 1 (unlike Floor 2 where κ_int exists) follows from the linearity of trace and bilinearity of quadratic forms — the mean curvature formula is LINEAR in H_F, whereas the Gaussian curvature formula is QUADRATIC, which is why Floor 2 generates an interaction term but Floor 1 does not.
Tag: "load-bearing; CLEARED on all 6 subtleties; load-bearing no-interaction claim verified"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`

**U-0836 · Local degree recovery r=E2/E1** — If `r\neq 1`, then the degree is locally recoverable by \[ r={\mathcal E_2\over \mathcal E_1}. \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0408 · Lorentzian classification of pure coupling metric** — The pure coupling metric is 2I-J, where J is the all-ones matrix. Its eigenvalues are 2,2,-1, so the pure coupling channel is Lorentzian: \Delta_c>0: spacelike coupling, \kappa_c<0; \Delta_c=0: lightlike coupling, \kappa_c=0 despite possible nonzero coupling Hessian; \Delta_c<0: timelike coupling, \kappa_c>0.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0409 · Lorentzian quadratic form for pure coupling channel \(\Delta_c\)** — Then \[ \boxed{ \Delta_c=\nu^T(2I-\mathbf1\mathbf1^T)\nu, } \] so the pure coupling channel is governed by a Lorentzian quadratic form.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0425 · Multiple simultaneous faults localized without ambiguity** — Because K_G is computed independently for each MZI, the diagnostic signatures of different faulty components do not interfere. Multiple simultaneous faults are localized without ambiguity. This is a direct consequence of the per-component geometric computation — no inverse problem is being solved, so there is no ill-posedness.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0453 · Null tangency proves exact preservation of kappa_c under e1, e2** — Both are null directions for the Lorentzian coupling metric and are tangent to the \(\Delta_c\)-level surface through \(\nu=(0,0,2)\). Hence they preserve \(\Delta_c\), and therefore preserve \(\kappa_c\), exactly.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0473 · Parity law** — The normalization exponent `(r+2)/2` is an **integer when r is even and a half-integer when r is odd**. Therefore: r even → σ_r ∈ ℚ (rational; even-order curvature) r odd → σ_r ∈ ℚ(√q) (carries √q; odd-order curvature) `Ĉ_r(1,1)` (the numerator) is always rational; the √q enters only through `q^{(r+2)/2}`.
Tag: "[ANALYTIC + MEASURED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0474 · Parity law consequences (n=3, n=4, Cella bridge, Lovelock connection)** — n=3: `σ_2 = K_G ∈ ℚ` (even), `σ_1 = 2·mean curvature ∈ ℚ(√q)` (odd). The three-channel object lives in ℚ precisely because it refines the *even* invariant K_G. n=4: `σ_2 ∈ ℚ`, but the Gauss–Kronecker `σ_3 ∈ ℚ(√q)` — only its density is rational. [MEASURED] **Cella bridge:** this is why `κ²` and `H²` are exact in ℚ in the eval tier — squaring kills the √q. Any n>3 exactness gate must test the rational *numerators* / the densities, not the odd-order curvatures themselves. **Lovelock connection (§14.2):** the intrinsic scalar tower uses **only the even** σ_{2j} — exactly the rational ones above. Reason: intrinsic curvature is contractions of Riemann, and Riemann ~ S∧S carries *two* shape factors, so every intrinsic scalar has an **even** number of S-factors → even σ → ℚ. **The parity law is the Lovelock parity.** The √q (odd) sector is the extrinsic-only, mean-curvature-type part that never enters an intrinsic scalar.
Tag: "[ANALYTIC + MEASURED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0475 · Parity law extended to the ambient** — > **Parity law, extended to the ambient:** even-order curvature — intrinsic *and* ambient — lies in ℚ for a rational metric; the √q sector is exactly the odd-order, extrinsic-only part. And the Gauss–Lovelock tower uses **only even** σ_{2j} — because Riemann ~ S∧S carries *two* shape factors, every intrinsic scalar carries an even number of S-factors. **The §4 parity law IS the Lovelock parity.**
Tag: "[ANALYTIC + MEASURED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0476 · Parity of channel-word trace** — This avoids choosing a tangent basis. For even k, the trace is rational for rational g,H. For odd k, it lives in \mathbb Q/\sqrt q unless density-scaled.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0477 · Part 1 — κ_int vanishing (D-6)** — **Part 1 (PROVEN — D-6):** κ_int = 0 identically. This is a theorem. See `Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/`.
Tag: "PROVEN"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-0478 · Part 2 — sign constraint on κ_c and κ_s** — **Part 2 (Corollary of Monge formula):** κ_c and κ_s cannot both be positive. Specifically: ... Since κ_c ≤ 0 always on a Monge patch, κ_c and κ_s cannot both be positive.
Tag: "Corollary of Monge formula"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-0484 · Part III — pure-self channels are shape-blind, coupling channels carry the shape** — Pure-self channels `κ_{r;0,r}` are genuinely shape-blind (built from diagonal only); coupling channels `p≥1` carry the shape. CALC-26.
Tag: "(unlabeled in bullet; carried under CALC-26)"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0486 · Part III — single scalar aliases the shape at every n** — A *single* scalar (`j`, `K_G`, one channel) aliases the shape at every n; the full `σ_r` spectrum resolves it iff n≤4. The `j=128` aliasing triple aliased because one scalar can't resolve even the 2-dim n=4 shape.
Tag: "(carried from CALC-26/27, [proven] context)"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0501 · Part VI — Place-(i) limit traps (Phase 2)** — Place-(i) limit traps (Phase 2): generating function `Σ_r Ĉ_r s^r` at special points; n→∞ asymptotics — the untried transcendence vein. `[open]`
Tag: "[open]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0507 · Part VIII — Parity law** — ``` σ_even ∈ ℚ , σ_odd ∈ ℚ(√q) (= Lovelock parity) ``` The even scalar curvature is rational; the mean-curvature / odd orders carry one factor `√q` (the unit normal). It is the `q^((r+2)/2)` normalization, not a deep arithmetic fact; invisible to the squared anisotropy invariant `A_c^(r)` (rational at every order). Two *distinct* by-r parities exist: this **field parity** (CALC-15) and Campaign H's **O-parity** (degree-r in the carrier O — the injectivity-load-bearing one, CALC-17). `[proven]` (`DBP_Curvature_Role_Reduction.md` §4). Discharges anisotropy §8.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-1168 · Pre-registered test case** — Run the pre-registered test case: F = wx + yz + w² − 3 at (1,1,1,1) — requires n-variable engine
Tag: "pre-registered test case (requires n-variable engine)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md`

**U-1180 · Proposition (Universal Singularity Structure)** — Let p be a regular compatibility point and q = (p, 0) ∈ Rⁿ⁺¹. **(i)** q is a singular point of M: ∇F_joint(q) = 0. **(ii)** The Hessian H = ∇²F_joint(q) has block structure: ``` H = [ 2 JᵀJ 0 ] [ 0 -2 ] ``` **(iii)** H has rank k+1, nullity n−k, and signature: k positive eigenvalues (from singular values of J), 1 negative eigenvalue (= −2, the X-direction), (n−k) zero eigenvalues (kernel of JᵀJ). **(iv)** Local geometry near q is a cone: −u₀² + σ₁²v₁² + σ₂²v₂² + ... + σₖ²vₖ² = 0, with ellipsoidal cross-section axes ∝ 1/σᵢ, extruded along (n−k) null directions. **(v)** The negative eigenvalue is exactly −2, independent of Fᵢ, n, k, or p. Proof sketch: (i) ∂F_joint/∂xⱼ = 2 Σᵢ Fᵢ · ∂Fᵢ/∂xⱼ and ∂F_joint/∂X = −2X. At q, all Fᵢ = 0 and X = 0, so gradient vanishes. (ii) ∂²F_joint/∂xⱼ∂xₗ = 2 Σᵢ [(∂Fᵢ/∂xⱼ)(∂Fᵢ/∂xₗ) + Fᵢ · ∂²Fᵢ/∂xⱼ∂xₗ]. At q, Fᵢ = 0, so H_spatial = 2JᵀJ. Cross terms ∂²/∂xⱼ∂X = 0. ∂²/∂X² = −2. (iii) JᵀJ has rank k (since J has rank k). Full H has k positive + 1 negative + (n−k) zero eigenvalues. Rank = k+1. (iv) Direct from quadratic form of H in principal coordinates. (v) ∂²(ΣFᵢ² − X²)/∂X² = −2 universally.
Tag: "provisional result awaiting independent verification"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0538 · Q4.1 — geometric flow for curvature evolution** — **The question.** Given K_G(t) on a degrading system's constraint surface, can K_G(t + dt) be predicted from K_G(t) and its spatial derivatives alone? ... What success looks like. A single ordinary or partial differential equation in K_G that predicts remaining useful life within ±20% on held-out units, without any physical model of the degradation mechanism.
Tag: "open question, testable hypothesis with falsification criteria; unresolved/speculative"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0539 · Q4.2 — coupling action principle** — **The question.** Physical field equations typically arise from an action principle: the system evolves to extremise (usually minimise) a functional of the field. Is there a functional of the coupling curvature whose extremisation yields the observed curvature evolution? ... What success looks like. A functional S[K_G] whose Euler-Lagrange equation reproduces the observed curvature flow from Question 4.1.
Tag: "open question, testable hypothesis; unresolved/speculative"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-1181 · Q4.3 — failure as geometric singularity** — **The question.** When a physical system fails, does the constraint surface develop a geometric singularity (a point where curvature diverges, the gradient vanishes, or the topology changes)? ... What success looks like. A consistent geometric signature of failure across multiple datasets and domains. If failure always corresponds to the same type of geometric event (e.g., essential dimension drop), that would be a universal geometric characterisation of system failure.
Tag: "open question, testable hypothesis; unresolved/speculative"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0540 · Q4.4 — conserved quantities of coupling geometry** — **The question.** In every field theory, conservation laws arise from symmetries (Noether's theorem). ... Do these symmetries produce conserved quantities — geometric properties that remain constant even as the system degrades? ... What success looks like. A geometric quantity that is conserved during degradation. Such a quantity would be the coupling analogue of energy in mechanics — a property of the coupling that is redistributed but not destroyed as the system evolves.
Tag: "open question, testable hypothesis; unresolved/speculative"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0541 · Q4.5 — decomposition predicts fault mechanism** — **The question.** The decomposition separates K_G into coupling, self, and interaction components. Does a coupling-dominated K_G shift (κ_c changing, κ_s stable) reliably correspond to a physically distinct fault mechanism from a self-dominated shift? ... What success looks like. A mapping: coupling faults → κ_c shifts, sensor/component faults → κ_s shifts, operating-point changes → κ_int shifts. If this mapping holds across datasets, the decomposition provides fault mechanism classification from geometry alone.
Tag: "open question, testable hypothesis; unresolved/speculative"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0549 · rank(H_c) ≥ 2 Lemma** — For any nonzero symmetric matrix M ∈ Sym(n, ℝ) with zero diagonal entries (M_ii = 0 for all i), the rank of M is at least 2.
Tag: "PROVEN"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`

**U-0556 · Recovery of Theorem 5 (bilinear n=3 special case)** — For bilinear forms in three variables, essential dimension < 3 is equivalent to factorability. Theorem 5 is the special case of the (corrected) conjecture where ruled surfaces don't arise (bilinear forms with closed graph are irreducible and non-ruled).
Tag: "Recovery of Theorem 5"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

**U-0565 · Relationship to Essential Dimension (Theorem 5 as special case)** — Theorem 5 is the special case of the Essential Dimension Conjecture restricted to bilinear forms in three variables, where factorability and essential dimension coincide.
Tag: "PROVEN"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`

**U-0593 · Schwarzschild κ_c/κ_s = 12/5** — The coupling-to-self curvature ratio on the Schwarzschild metric constraint surface is 12/5 at every radius. This is a constant — it doesn't depend on where you are on the surface.
Tag: "Computed, not independently verified in the current validation framework."
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`

**U-1216 · Selection rule** — **Selection rule:** Interaction term (p, q) on Floor k = p+q survives iff rank(H_c) ≥ p AND rank(H_s) ≥ q.
Tag: "HYPOTHESIS — Hypothesis with partial empirical support"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md`

**U-1217 · Self-confinement** — **Self-confinement:** If rank(H_s) = r_s, then e_k(Ŝ_s) = 0 identically for all k > r_s.
Tag: "HYPOTHESIS — Hypothesis with partial empirical support"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Dual_Confinement/Dual Confinement.md`

**U-0599 · Session gauge lemma (Ê_r translation invariance)** — Session gauge lemma banked: `Ê_r(H+gbᵀ+bgᵀ)=Ê_r(H)` all r `[PROVEN, row/col reduction]`.
Tag: "[PROVEN, row/col reduction]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0605 · Shape-operator grounding of σ_r; completeness of {σ_r}** — The σ_r are not an ad-hoc construction: **σ_r is the r-th elementary symmetric function of the shape operator S's eigenvalues** (the principal curvatures). Equivalently `Ĉ_r(1,1) = (−1)^{r+1} Σ_{|I|=r+1} det(bordered H_I)` is the standard bordered-minor expression for the r-th Gauss–Kronecker curvature numerator. This is *why* `{σ_1, …, σ_{n−1}}` is the **complete set of scalar curvature invariants**: any role-invariant scalar of the curvature 2-jet is a function of S's spectrum, and the elementary symmetric functions generate all symmetric functions of the principal curvatures. A statement like "σ_r is *the* intrinsic invariant" is true per-rung; **completeness is the whole tower.** > Scope caveat: `{σ_r}` exhausts the *scalar* invariants. The shape operator also carries the orientation of its principal directions, which is **not** a scalar and not captured by `{σ_r}`. Whether the channel vector secretly encodes that orientation is upgrade lead **L1**.
Tag: "[ANALYTIC]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0609 · Single-axis pinning criterion for \(\kappa_c\)** — Thus a single-axis gauge preserves \(\kappa_c\) exactly when the opposite coupling edge vanishes: \[ \boxed{ te_i\text{ pins }\kappa_c \iff H_{jk}=0. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0610 · Single-edge coupling corollary (n=3)** — Weighted coupling-edge vector `ν = (g₁H₂₃, g₂H₁₃, g₃H₁₂)`. Then Δ_c = νᵀ(2I − 𝟙𝟙ᵀ)ν — a Lorentzian quadratic form, signature (2,1). For a single-axis gauge `a = t·e_i`, with `{i,j,k} = {1,2,3}`: δκ_c(t·e_i) = 4t · g₁g₂g₃ · H_jk / q² (H_jk = the coupling edge opposite vertex i) ⟹ t·e_i pins κ_c ⟺ H_jk = 0. [PROVEN + MEASURED, 200 surfaces × 3 axes] When the opposite edge vanishes, the displacement lies on the κ_c-null ray `(0,1,−1)` of `ker Σ`; geometrically, the endpoint gauges of the active edge move ν along **null directions** of the Lorentzian form. `∏g = e₃` of the projective normal, so κ_c also goes rigid on the normal-coordinate boundary.
Tag: "[PROVEN + MEASURED, 200 surfaces × 3 axes]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0611 · Single-scalar aliasing at every n** — a single scalar such as `j`, `K_G`, or one channel aliases shape at every `n`
Tag: (none recorded)
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0625 · Structural explanation of kappa_c pinning via edge incidence** — This proves that the observed pinning of \(\kappa_c\) under \(e_1,e_2\) is not accidental. It is the edge-incidence structure of the keystone coupling: the original mixed Hessian lives on edge \((1,2)\), and gauges at the endpoints of that edge move \(\nu\) along null tangent directions, while a gauge at the opposite vertex does not.
Tag: "proves"
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0629 · Symmetric Polynomial Hierarchy (k-th elementary symmetric polynomial decomposition)** — The k-th elementary symmetric polynomial of the shape operator eigenvalues decomposes into k+1 terms of definite coupling-self order via the mixed discriminant expansion: e_k = e_k(Ŝ_c) + Σ_{p+q=k, p≥1, q≥1} D_{(p,q)}(Ŝ_c, Ŝ_s) + e_k(Ŝ_s)
Tag: "DERIVED, AWAITING n-VARIABLE VALIDATION — Tier 2; Theorem (in waiting)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

**U-0630 · Symmetry-derived K_G = 0 signature of the 50:50 beam splitter** — At r = 0.5 exactly, the following conditions hold: (i) The gradient component ∂F/∂r = −4(1−2r) · sin²(θ/2) vanishes because 1−2r = 0. The constraint surface becomes locally cylindrical in the r-direction. (ii) The bordered Hessian determinant vanishes in the r-dependent sector, yielding K_G = 0. (iii) For any r ≠ 0.5, the derivative 4(1−2r) ≠ 0, the gradient acquires an r-component, and K_G ≠ 0. Therefore K_G = 0 is the unique geometric signature of a perfect 50:50 beam splitter. The magnitude of the curvature is proportional to |r − 0.5|², forming a parabolic calibration curve that encodes both the presence and severity of splitting ratio error.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0634 · Tangent projector kills gauge shift** — Because the tangent projector \(P=I-gg^T/q\) satisfies \(Pg=0\), \[ P(ga^T+ag^T)P=0. \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0638 · The ambient does not channelise — proven boundary (KC8)** — A **bilinear** channelisation of the ambient curvature R̄ does **not** exist, for an exact reason: R̄ is **nonlinear** in the metric (`Γ ~ ḡ⁻¹∂ḡ`, `R̄ ~ ∂Γ + ΓΓ`), whereas the channel scheme works *because* `S∧S` is bilinear in S. A nonlinear object has no linear self/coupling/interaction partition. This is a derived wall, not a hedge.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0645 · The κ_s trap: naive mirrored formula is wrong** — Do not mirror the `κ_c` formula naively. This tempting expression is wrong in general: (2gᵀH_s²g − q tr(H_s²)) / (2q²) It omits the `tr(H_s)²` and `tr(H_s)(gᵀH_sg)` structure. The asymmetry is real: `H_c` is traceless, while `H_s` is not. A test suite must include a mutation that swaps in this false mirror and proves the gate catches it.
Tag: "wrong in general"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0647 · Theorem 4 — Gradient Irreducibility** — The gradient components g_i enter κ_c as free variables. A perturbation that changes g while holding H_c fixed generically changes κ_c.
Tag: "PROVEN — Tier 1"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T4_Gradient_Irreducibility/Gradient_Irreducibility.md`

**U-0648 · Theorem 5 — Bilinear Coupling Graph Correspondence (n = 3)** — For constraint surfaces where H_s = 0 everywhere (purely bilinear coupling): (a) K_G = κ_c everywhere on the surface. (b) κ_c = 0 at generic points iff the coupling polynomial factors. (c) Factorability is equivalent to the coupling graph having open topology. Therefore: K_G = 0 iff the coupling graph is open. Graph closure is necessary and sufficient for nonzero Gaussian curvature in bilinear systems.
Tag: "PROVEN"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`

**U-0656 · Three-concept confluence at one geometric event** — Three framework concepts meet at one geometric event: 1. **Decomposition:** coupling-self balance (κ_c = κ_s) 2. **Essential dimension:** polynomial factors, dimension collapses 3. **AF saturation:** Δ_AF = 0 maintained through the transition
Tag: "OBSERVATION (single surface); "could be a deep structural connection or it could be an artefact of the symmetry""
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-0661 · Total pure-gauge determinant vanishes** — Thus \Delta_c+ \Delta_s+ \Delta_m=0,
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0664 · trS = τ_c+τ_s** — \operatorname{tr}S=\tau_c+\tau_s.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0669 · Universal Class 1 to Class 2 transition property under recursive closure** — All Class 1 systems transition to Class 2 under recursive closure (Method 2 of the second parent application), confirming the universal class transition property.
Tag: "confirming the universal class transition property"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-1273 · Upgrade criterion — pattern on ≥3 independent surfaces** — If the pattern holds on ≥3 independent surfaces with different symmetry groups, upgrade to Tier 2
Tag: "Tier 3 (proposed upgrade condition, not yet met)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-1279 · Vanishing mixed holonomy terms for separable charts** — For separable charts, all mixed terms vanish.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0690 · Zero-sum channel redistribution, n=3,r=2** — For \(n=3,r=2\), this is exactly \[ \boxed{ \delta\kappa_c+\delta\kappa_s+\delta\kappa_{int}=0. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0866 · κ_int = 0 property as candidate remark/corollary** — Today's implementation confirms all closed-form expressions from the paper (Equations 7–9), validates all nine Table 1 surfaces plus the Appendix B mixed surface, and discovers the κ_int = 0 property for explicit surfaces (not previously noted in the paper — a candidate for inclusion as a remark or corollary).
Tag: "candidate for inclusion as a remark or corollary"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0705 · Λ as Class 1 Geometric Passenger** — The cosmological constant Λ is classified as a Class 1 geometric passenger — it enters the constraint surface without changing the coupling class or the decomposition ratios.
Tag: "Computed, not independently verified."
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/GR_Applications/Gr_Applications.md`

### Definitions and notation

**U-0004 · a1,b1,a2,b2,c invariants for tangent dim 3** — in tangent dimension 3, i.e. ambient n=4, write a_1=\operatorname{tr}A, \quad b_1=\operatorname{tr}B, \quad a_2=\operatorname{tr}A^2, \quad b_2=\operatorname{tr}B^2, \quad c=\operatorname{tr}(AB),
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0005 · a3,b3,d,e invariants** — a_3=\operatorname{tr}A^3, \quad b_3=\operatorname{tr}B^3, \quad d=\operatorname{tr}(A^2B), \quad e=\operatorname{tr}(AB^2).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0006 · A=S_c, B=S_s** — A=S_c, \qquad B=S_s.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0874 · AF gap metric Δ_AF** — The AF gap metric Δ_AF = κ_int² − 4κ_cκ_s measures distance from AF saturation.
Tag: "OBSERVED PATTERN — Tier 3 / Hypothesis with partial evidence"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md`

**U-0018 · Averaged mean curvature H_mean** — H_{mean}=\frac{\tau_c+\tau_s}{n-1}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0020 · Basis-relative signed split of H** — H = H_c + H_s,\qquad H_s=\operatorname{diag}(H),\qquad H_c=H-H_s, with g=\nabla F, q=g^Tg, and the hypersurface F=0 at a regular point g\ne 0.
Tag: "starting object"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0023 · Bordered Hessian** — H_b = [ 0 g₁ g₂ g₃ g₁ H₁₁ H₁₂ H₁₃ g₂ H₁₂ H₂₂ H₂₃ g₃ H₁₃ H₂₃ H₃₃ ]
Tag: "signed scalar reference"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0039 · Canonical channel definition: determinant partition** — Expand `det(H_b)` and partition the monomials by whether they contain only coupling Hessian entries, only self Hessian entries, or both. The expansion decomposes exactly as: det(H_b) = Δ_c + Δ_s + Δ_m
Tag: "canonical implementation form"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0052 · Channel barycentric coordinates R_c,R_s,R_int** — When K_G\ne0, define the normalized channel barycentric coordinates R_c=\frac{\kappa_c}{K_G}, \qquad R_s=\frac{\kappa_s}{K_G}, \qquad R_{int}=\frac{\kappa_{int}}{K_G}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0054 · Channel coupling-graph topology classes** — no edge single edge chain triangle star bipartite complete
Tag: (none recorded)
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0058 · Channel pieces σ_{r;p,q}** — since \mathcal E_r(t,u) is homogeneous of degree r, define the channel pieces by \sigma_{r;p,q}=\frac{[t^p u^q]\mathcal E_r(t,u)}{q^{(r+2)/2}}, \qquad p+q=r.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-1442 · Channel tuple slot-labeling convention guard** — RC-1 convention hazard: never quote channel tuples without slot labels. Current case law: internal tuple order can differ from labelled `(κ_c, κ_s, κ_int)`. The stdout originally printed `(-1/49,-3/49,+1/49)` without slot labels, creating a false contradiction. ... Never quote a channel tuple without slot labels. ... Therefore every output must say one of: `channels_c_s_int = (...)`, `channels_c_int_s = (...)`, `(kc,ks,kint) = (...)`, `(kc,kint,ks) = (...)`. Unlabelled `channels = (...)` is banned.
Tag: "case law / correction guard"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-0060 · Channel vector \(C_r\)** — Equivalently, the channel vector \[ C_r=(\kappa_{r;r,0},\kappa_{r;r-1,1},\ldots,\kappa_{r;0,r}) \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0061 · Channel-density polynomial \(\widehat{\mathcal C}_r(t,u)\)** — For \(1\le r\le n-1\), define the channel-density polynomial \[ \widehat{\mathcal C}_r(t,u) = (-1)^{r+1} \sum_{|I|=r+1} \det \begin{pmatrix} 0 & g_I^T\\ g_I & (tH_c+uH_s)_I \end{pmatrix}. \] Expand \[ \widehat{\mathcal C}_r(t,u) = \sum_{p+q=r}t^pu^q\widehat\kappa_{r;p,q}. \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0062 · Channel-density polynomial Ĉ_r(t,u)** — Ĉ_r(t,u) = (−1)^{r+1} Σ_{|I|=r+1} det [ 0 g_Iᵀ ] [ g_I (t·H_c + u·H_s)_I ] `Ĉ_r` is homogeneous of degree `r` in `(t,u)`. Expand Ĉ_r(t,u) = Σ_{p+q=r} t^p u^q · κ̂_{r;p,q}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0088 · Closure Tuple** — The recursive self-audit produces a closure tuple: (K_G^0, K_G^1, n*, K_Ginfinity) where: - K_G^0 is the primary (Level 0) Gaussian curvature; - K_G^1 is the meta-level (Level 1) Gaussian curvature; - n* is the closure depth (number of iterations to convergence); - K_Ginfinity is the fixed-point curvature value at convergence. This closure tuple provides a complete characterisation of the coupling at all levels of diagnostic self-examination. Two couplings with identical closure tuples are diagnostically equivalent at every level.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0919 · Compatibility point** — A **compatibility point** is a point p where all k conditions vanish simultaneously: F₁(p) = F₂(p) = ... = Fₖ(p) = 0.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0098 · Constraint Surface** — Given the coupling equation F(D, S, P) = 0, the set of all (D, S, P) triples satisfying this equation defines a two-dimensional surface (the constraint surface) embedded in three-dimensional variable space. This surface encodes the complete coupling relationship between the three components.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0114 · Coupling edge vector nu** — For any three-variable surface, define the coupling edge vector \[\nu=(\nu_1,\nu_2,\nu_3)=(g_1H_{23},\;g_2H_{13},\;g_3H_{12}).\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0119 · Coupling vector ν** — For a surface in \mathbb R^3, assume first that g_1g_2g_3\ne 0. Define the coupling vector u=(g_1H_{23},\;g_2H_{13},\;g_3H_{12})
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0133 · Curvature density σ̂_{r;p,q}** — the universally exact object is the curvature density \widehat\sigma_{r;p,q}:=[t^pu^q]\mathcal E_r(t,u)\in\mathbb Q. For Cella, this matters: in odd curvature order, exact-\mathbb Q closure belongs to the density unless the account is extended to \mathbb Q(\sqrt q) or the point has square gradient norm.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0144 · DBP coordinate frame** — The self/coupling split is taken in this **DBP coordinate frame** — *not* an orthonormal vielbein. The σ_r are frame-independent invariants, but the channels carry their D/S/P meaning only in the coordinate frame, and orthonormalising (a √ of the metric) is the *sole* source of irrationality — see §14.3. Orthonormalising also rotates the channels off the role axes, mixing them.
Tag: "[ANALYTIC]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0150 · Defining-function gauge \(\widetilde F=\mu F\)** — A defining-function gauge \[ \widetilde F=\mu F, \qquad \mu(x)=1, \qquad a=\nabla\log\mu(x), \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0942 · Definition of q_0** — q_0=1+a^2+b^2.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0160 · Diagnostic Interpretation of K_G, coupling complexity class, and isotropy ratio** — (a) Gaussian curvature K_G: - K_G near zero: nearly flat constraint surface, indicating quasi-linear coupling consistent with normal operation in many systems; - K_G large and positive: bowl-shaped geometry, indicating strongly convergent coupling; - K_G large and negative: saddle geometry, indicating the coupling curves in opposite directions along different axes -- a structurally significant operating point such as a critical point, phase transition, or regime boundary; - Progressive changes in K_G over time: indicate changes in coupling geometry that may precede acute faults. (b) Coupling complexity classification: - Class 1: the determinant of the Hessian matrix H_F equals zero, indicating at least one component enters the coupling linearly (a "linear passenger"); - Class 2: the determinant of H_F is nonzero, indicating all three components enter the coupling nonlinearly. (c) Isotropy ratio R: - R near zero with high K_G: all components equally involved in a strongly nonlinear coupling; - R near one: identifies which component is the linear passenger, guiding diagnostic interpretation.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0170 · Electrical invariant set I** — In electrical systems, the invariant set I includes: real power (P = V I cos θ), energy (∫P dt), phase relationship (θ = arg(Z)), and the well-posedness condition itself (0 < |Z| < ∞).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0172 · Elementary symmetric curvatures σ_r(S)** — Let \sigma_r(S) denote the r-th elementary symmetric curvature of the shape operator S, for 1\le r\le m: \det(I+zS)=\sum_{r=0}^{m} z^r\sigma_r(S), \qquad \sigma_0=1. Here \sigma_1=\operatorname{tr}S, \sigma_2 is the second elementary curvature, and \sigma_m is Gaussian-Kronecker curvature.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0986 · Essential dimension** — The essential dimension of the constraint polynomial — the minimum number of independent linear combinations of variables needed to express it.
Tag: "the true invariant"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0989 · Euler tensor contractions E1,E2,E3** — \mathcal E_1=z-xf_x-yf_y, \mathcal E_2=-\left(x^2f_{xx}+2xyf_{xy}+y^2f_{yy}\right), \mathcal E_3=-\left(x^3f_{xxx}+3x^2yf_{xxy}+3xy^2f_{xyy}+y^3f_{yyy}\right).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0213 · Explicit surface (Monge patch)** — For any explicit surface F = x_n − f(x₁, ..., x_{n-1}):
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-1020 · Finite rectangle holonomy Δ_{h,k}f** — \Delta_{h,k}f =f(x+h,y+k)-f(x+h,y)-f(x,y+k)+f(x,y).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0258 · Gauge transform of defining function** — The total shape operator is invariant under changing the defining function by a nonzero factor. Let \widetilde F=\mu F. On the surface F=0, after normalizing locally to \mu=1, \widetilde g=g, \qquad \widetilde H=H+G, \qquad G=ga^T+ag^T, \quad a=\nabla\log\mu.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0259 · Gauge transport law (defining-function gauge)** — A defining-function gauge `F̃ = μF` with `μ(x) = 1`, `a = ∇log μ(x)`, fixes the gradient and shifts the Hessian: g̃ = g, H̃ = H + gaᵀ + agᵀ. Because `Pg = 0`, `P(gaᵀ + agᵀ)P = 0`.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0266 · Gauge-renormalized defining function and gauge vector a** — For a gauge-renormalized defining function \[\widetilde F=\mu F,\] with \(\mu=1\) on the point, write \[a=\nabla\log \mu=(u,v,w).\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0273 · Gaussian-Kronecker curvature K_GK** — Set r=m=n-1. The Gaussian-Kronecker curvature is K_{GK}=\sigma_{n-1}(S).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0298 · Healthy baseline and detection threshold definition** — The healthy baseline is K_G ≈ 0 (with a small systematic offset from the vanishing gradient at r = 0.5). The detection threshold is determined by the measurement noise floor and the minimum splitting ratio error of concern.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0300 · Hessian diagonal/self and off-diagonal/coupling split** — H_s = diag(H₁₁,H₂₂,H₃₃) H_c = H − H_s So: tr(H_c) = 0 tr(H_c H_s) = 0 This split is **basis-relative**. That is not a defect here; it is the point. The physical sensor/channel basis is the diagnostic basis. Only the sum `K_G` is intrinsic. The channels are explanatory coordinates, not coordinate-free curvature invariants.
Tag: "basis-relative by design"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0316 · Identification of pure-channel terms D_{n-1}, D_0** — Thus: D_{n−1} = κ_c pure coupling D_0 = κ_s pure self 0<k<n−1 = interaction channels
Tag: "generalization to n > 3"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0366 · Kappa_c-pinning condition** — The pure coupling channel is preserved exactly when \[\Delta\kappa_c=0.\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0386 · KGThreeChannelPayload result carrier** — @dataclass(frozen=True) class KGThreeChannelPayload: surface_id: str point: tuple gradient: tuple hessian: tuple q: Fraction bordered_det: Fraction delta_c: Fraction delta_s: Fraction delta_m: Fraction kappa_c: Fraction kappa_s: Fraction kappa_int: Fraction K_G: Fraction checks: dict scope: str provenance: object
Tag: "typed result payload"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0402 · lloyd_diagnose decomposition output fields** — kappa_coupling: κ_c — curvature from inter-variable coupling; kappa_self: κ_s — curvature from individual nonlinearity; kappa_interaction: κ_int — coupling-self interaction on tangent plane; sum: κ_c + κ_s + κ_int (should equal K_G); cross_derivatives: All H_ij (i≠j) with variable-name labels; coupling_graph: Edge list, edge count, possible edges, closure status; dominant_source: "coupling", "self", "interaction", or "none"; coupling_fraction: |κ_c| / (|κ_c| + |κ_s| + |κ_int|); coupling_ratio: κ_c / K_G (gradient-scaling invariant, Section 10.2); self_ratio: κ_s / K_G; interaction_ratio: κ_int / K_G
Tag: "n/a (implementation description)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0450 · Normalized channel curvatures \(\kappa_{r;p,q}\)** — Then the normalized channel curvatures are \[ \kappa_{r;p,q}=\frac{\widehat\kappa_{r;p,q}}{q^{(r+2)/2}}, \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0516 · Power traces P_k(t,u)** — The power traces P_k(t,u)=\operatorname{tr}(tA+uB)^k carry the noncommutative channel information. Because trace is cyclic, words collapse into cyclic classes.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0529 · Property 1 — Bilinearity** — Property 1 — Bilinearity: For fixed Directive, the map from Substrate to Product is linear, and vice versa.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0530 · Property 2 — Well-posedness** — Property 2 — Well-posedness: There exists a domain-specific condition C under which the coupling is injective in each argument (i.e., different inputs produce different outputs). In electrical systems, the well-posedness condition is that impedance is neither zero (short circuit) nor infinite (open circuit).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0531 · Property 3 — Completeness** — Property 3 — Completeness: Under the well-posedness condition, knowledge of any two components of the triple uniquely determines the third (up to equivalence class).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0532 · Property 4 — Invariant preservation** — Property 4 — Invariant preservation: There exist quantities computable from the triple that depend only on the coupling relationship as a whole, not on which component is being solved for.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0533 · Property 5 — Coupling dependence** — Property 5 — Coupling dependence: The Product cannot be constructed from the Directive or Substrate alone; it requires the active coupling of both.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0534 · Proposed Five-Fault Taxonomy** — 1. **Coupling fault** — κ_c changes via cross-derivative shift 2. **Self fault** — κ_s changes via diagonal Hessian shift 3. **Interaction fault** — κ_int changes via joint coupling-self shift 4. **Gradient modulation** — gradient drifts but Hessian structure fixed 5. **Gradient focusing** — |g| minimises at fixed numerator (NEW)
Tag: "HYPOTHESIS — Tier 3"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`

**U-0557 · Reduction map Σ and ker Σ** — The channel vector `C_r = (κ_{r;r,0}, …, κ_{r;0,r})` has the **reduction map** Σ : C_r ↦ Σ κ_{r;p,q} = σ_r, ker Σ = { δC_r : Σ δκ_{r;p,q} = 0 }. > **The channel decomposition is not itself an intrinsic scalar invariant.** It is an exact account of how the invariant curvature `σ_r` is distributed across self / coupling / interaction channels in a chosen chart, basis, and defining-function gauge. The total is invariant; the channel account is a representative in the affine fiber over it.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-1195 · Regular compatibility point** — The point is **regular** if the k × n Jacobian J = [∂Fᵢ/∂xⱼ] has full row rank k at p (transverse intersection).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0564 · Regularity (well-posedness)** — Everything below lives on the regular locus `∏ gᵢ ≠ 0` for the role/edge results; on `gᵢ = 0` (a normal coordinate vanishes) the corresponding active output chart does not exist and the object must **refuse**, not divide by zero (see §13.3, lead L7).
Tag: "[ANALYTIC]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0567 · Reparameterisation Equivalence and Equivalence Classification** — Reparameterisation equivalence: if the post-harmonisation residual is below a threshold (for example, RMS < 10^-3), the two systems' profiles are reparameterisation-equivalent -- they are the same geometric shape at different rates. In differential geometry, two curves related by monotonic reparameterisation are the same curve. Equivalence Classification: The cross-domain comparison classifies system pairs as: - Geometrically identical: post-harmonisation RMS approximately equal to 0 and residual curvature approximately equal to 0. The systems share the same constraint surface geometry. - Parametrically different: significant pre-harmonisation mismatch but negligible post-harmonisation mismatch. Same shape, different rate. - Structurally different: significant mismatch persists after harmonisation. Different coupling geometry.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0597 · Self vector w** — and the self vector w=\left(\frac{g_2g_3}{g_1}H_{11}, \frac{g_1g_3}{g_2}H_{22}, \frac{g_1g_2}{g_3}H_{33}\right).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-1218 · Self-curvature κ_s (referenced formula)** — κ_s | Self-curvature | (see Eq. 8) | Curvature from individual-variable nonlinearity (H_ii)
Tag: "exact"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0600 · Setup: F, g, H, q and self/coupling Hessian split** — Let \(F:\mathbb R^n\to\mathbb R\) define a smooth hypersurface \(F=0\) at a regular point \(x\), with \[ g=\nabla F(x),\qquad H=\nabla^2F(x),\qquad q=g^Tg\ne0. \] Fix the privileged coordinate basis and split the Hessian into self and coupling parts: \[ H=H_s+H_c, \qquad H_s=\operatorname{diag}(H), \qquad H_c=H-H_s. \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0601 · Setup: implicit surface, gradient, Hessian** — F : ℝ³ → ℝ S = {x ∈ ℝ³ : F(x) = 0} p ∈ S Assume `F` is twice differentiable at `p` and the point is regular: g = ∇F(p) ≠ 0 H = Hess F(p) q = g·g = |g|² g = (g₁,g₂,g₃) H = [ H₁₁ H₁₂ H₁₃ H₁₂ H₂₂ H₂₃ H₁₃ H₂₃ H₃₃ ]
Tag: "regular point assumption"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0603 · Shape operator decomposition** — Shape operator decomposition Ŝ = Ŝ_c + Ŝ_s
Tag: "Dependencies"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

**U-0604 · Shape operator S** — S = −PHP/√q (shape operator; eigenvalues = principal curvatures, one zero along n). [+ADDED]
Tag: "[+ADDED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-1724 · Status discipline labels (Established / Realization / Bridge / Conditional)** — Established & A self-contained proof is included or reduces to a precise classical theorem whose hypotheses are checked.\\ Realization & Proved for a named family, not promoted to a universal statement for framed constraint hypersurfaces.\\ Bridge & An exact comparison or common architecture; no equivalence is asserted.\\ Conditional & Depends on a banked computation, certificate, or companion proof that must be re-verified before publication.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0626 · Structured Coupling (generalised coupling property)** — The coupling is a smooth (continuously differentiable) function F(D, S, P) = 0 relating the three components. In the linear regime, the coupling is bilinear: for fixed Directive, the map from Substrate to Product is linear, and vice versa. In the nonlinear regime, the coupling is a smooth nonlinear function of all three components. The departure from bilinearity is quantified by the nonlinearity parameter kappa, defined as the norm of the difference between the coupling and its best linear approximation at the operating point. The diagnostic method automatically determines the appropriate analysis regime based on the computed value of kappa: when kappa is below a predetermined threshold, the system is diagnosed using linear methods; when kappa exceeds the threshold, nonlinear methods are engaged.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0627 · Substrate-facing status codes** — REGULAR_EXACT_Q g ≠ 0, all values exact fractions SINGULAR_STRATUM g = 0, curvature undefined at this point OUT_OF_SCOPE non-rational input outside exact-ℚ gate REFUSED required typed primitive unavailable or non-provenanced The important behavior is **refuse, do not lie**. At a singular point such as the cone apex, there is no curvature value to return; the correct result is a stratum/refusal, not `0`, `NaN`, or a placeholder.
Tag: "refuse, do not lie"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0636 · Tangential projector P** — For any channel word X_1\cdots X_k, where each X_i\in\{c,s\}, set H_{X_i}=H_c or H_s. Let P=I-\frac{gg^T}{q}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0639 · The Directive (D)** — The Directive (D): The driving force, governing rule, or input signal of the system. In an electrical system, this is typically the applied voltage. In a mechanical system, this may be the applied force or torque. In a chemical process, this may be the reactant concentration or temperature gradient. The Directive is characterised as "pure directionality" — it specifies what the system is being asked to do, but does not itself produce the observable output.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0643 · The Product (P)** — The Product (P): The observable output phenomenon that exists only while the coupling between Directive and Substrate is active. In an electrical system, this is the current flow. In a mechanical system, this is the displacement or velocity. In a chemical process, this is the reaction product. The Product ceases to exist when the coupling is deactivated (e.g., current ceases when voltage is removed from a circuit).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0644 · The Substrate (S)** — The Substrate (S): The physical medium through which the Directive acts. In an electrical system, this is the circuit impedance (resistance, inductance, capacitance). In a mechanical system, this is the physical structure (mass, stiffness, damping). In a chemical process, this is the reaction vessel and catalyst. The Substrate exists independently of whether the coupling is active.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-1253 · Third derivative labels E,F,G,H** — E=f_{DDD}, \qquad F=f_{DDS}, \qquad G=f_{DSS}, \qquad H=f_{SSS}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0653 · Three-channel curvature decomposition H = H_c + H_s** — H=H_c+H_s, \qquad H_s=\operatorname{diag}(H), \qquad H_c=H-H_s.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0654 · Three-channel decomposition of K_G** — K_G = κ_c + κ_s + κ_int where: - `κ_c` is the pure coupling channel: curvature carried only by off-diagonal Hessian structure. - `κ_s` is the pure self/nonlinearity channel: curvature carried only by diagonal Hessian structure. - `κ_int` is the interaction channel: curvature that exists only because self and coupling structure are simultaneously present.
Tag: "Reference specification for an eval-tier native build first; substrate promotion remains fenced"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0655 · Three-channel spectrum and general elementary curvature channel spectrum** — For `n=3`, the channel spectrum is \[ (K_G,\kappa_c,\kappa_s,\kappa_{int}). \] For higher dimension, replace it by the full elementary curvature channel spectrum \[ \{\sigma_{r;p,q}\}. \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-1264 · Transverse quadratic R** — R=a^2C-2abB+b^2A=(b,-a) \begin{pmatrix}A&B\\B&C\end{pmatrix} \begin{pmatrix}b\\-a\end{pmatrix}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0665 · Two-channel characteristic polynomial χ(z;t,u)** — \chi(z;t,u)=\det(I+z(tS_c+uS_s)).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0681 · V4/Cella terminology mapping for scope discipline** — V4 as-built = existing typed/stratified substrate Cella ratified = exact account law in the eval tier cella-as-trunk = proposed/fenced substrate re-founding three-channel K_G = missing geometry-side native object
Tag: "target object, not a named-equation import"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0686 · Weighted coupling-edge vector \(\nu\), n=3** — Define the weighted coupling-edge vector \[ \nu=(g_1H_{23},\,g_2H_{13},\,g_3H_{12}). \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0687 · Well-posed triple, coupling operation, recovery operations** — The objects of study are \emph{well-posed triples} $\tau = (D, S, P)$ satisfying a coupling relation $D \oplus S = P$, where $\oplus$ is a binary operation satisfying five standing properties (existence of forward map, existence of both inverses, measurability of invariants, and continuity). ... what matters is that $\oplus$ determines $P$ from $(D,S)$ and admits recovery operations $\ominus_D$ and $\ominus_S$ such that $S = P \ominus_D D$ and $D = P \ominus_S S$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

### Formulas, constructions, examples, worked results

**U-0868 · 2A. Schwarzschild Photon Sphere (4D lift, k=2)** — ### 2A. Schwarzschild Photon Sphere (4D lift, k=2) - Variables: [r, B, M, X] where B = b² = (L/E)² - Conditions: circular null orbit (B(r−2M) − r³ = 0) + extremum (Br − 3r³ = 0) - Critical point: r = 3M, B = 27M² - Eigenvalues: [−2.000, ~0, 216.0, 1836.0] - Rank: 3, Signature: (++−0), H_XX: −2.000000 - Aspect ratio: 2.91 (condition number of pair J) - Coupling graph: 2/3 edges (r-M coupling absent at symmetric point) - Null eigenvector: mass-scaling direction confirmed
Tag: "confirmed"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0869 · 2B. Schwarzschild ISCO (5D lift, k=3)** — ### 2B. Schwarzschild ISCO (5D lift, k=3) - Variables: [r, E, x, a, X] where x = Lz − aE, evaluated at a = 0 - Conditions: circular orbit (F₀) + radial extremum (F₁) + marginal stability (F₂) - Critical point: r = 6M, E = 2√2/3, x = 2√3 - Eigenvalues: [−2.000, ~0, 58.697, 18271.4, 18749659.2] - Rank: 4, Signature: (+++−0), H_XX: −2.000000 - Aspect ratio: 565.3 (√(18749659/58.7)) - Coupling graph: 3/3 edges in spatial block - Null eigenvector: [0.837, 0.008, 0.483, −0.256, 0.000] — mass-scaling direction, r/x ≈ √3 confirmed
Tag: "confirmed"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0003 · 2C. Morris-Thorne Wormhole Throat (4D lift, k=2)** — ### 2C. Morris-Thorne Wormhole Throat (4D lift, k=2) - Variables: [r, b₀, Φ₀, X] (throat radius, shape parameter, redshift) - Rank: 3, Signature: (++−0), H_XX: −2 - Aspect ratio: 3.8 - Coupling graph: 3/3 edges
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0870 · 2D. Kerr Photon Orbits (4D lift, k=2)** — ### 2D. Kerr Photon Orbits (4D lift, k=2) - Variables: [r, u, a, X] where u is related to impact parameter via spin curve - Conditions: null orbit (u² − r³ = 0) + spin constraint (2au − r²(3−r) = 0) - At a = 0: both branches merge to Schwarzschild r = 3M (Investigation 1 confirmed) - Coupling graph transition: at a = 0, H_{u-a} = 0.000 (edge absent). At a = 0.01, H_{u-a} = 0.413 (edge activates). The u-a edge is the one that turns on when spin breaks spherical symmetry. - H_XX = −2.0000 at every spin tested
Tag: "confirmed"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0871 · 2E. Kerr ISCO (5D lift, k=3)** — ### 2E. Kerr ISCO (5D lift, k=3) - Variables: [r, E, x, a, X] - Conditions: F₀ (circular orbit), F₁ (radial extremum), F₂ (marginal stability) - At a = 0: merges to Schwarzschild ISCO (Investigation 1 confirmed) - H_XX = −2.0000 at every spin tested
Tag: "confirmed"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0872 · 2F. Rayleigh-Bénard Convection Onset (4D lift, k=2) — NON-GR** — ### 2F. Rayleigh-Bénard Convection Onset (4D lift, k=2) — NON-GR - Variables: [Ra, k, Ta, X] (Rayleigh number, wavenumber, Taylor number, mismatch) - Conditions: marginal stability (Ra·k² − (π²+k²)³ − π²Ta = 0) + critical wavenumber ((π²+k²)²(2k²−π²) − π²Ta = 0) - Critical point at Ta = 0: Ra_c = 27π⁴/4 ≈ 657.51, k_c = π/√2 ≈ 2.221 - Eigenvalues: [−2.0, ~0, 243.52, 7585687] - Rank: 3, Signature: (++−0), H_XX: −2.000000 - Aspect ratio: 176.5 - Coupling graph: 2/3 edges (same structure as Schwarzschild photon sphere) - **Null axis alignment: |cos θ| = 1.000000** (perfect alignment with rotation-parameter family tangent) - Family tangent predicted analytically: (dRa/dTa, dk/dTa, 1) = (2, √2/(9π³), 1) - Pair Jacobian: det(J) = 9610.5, condition number = 394.6 - Engine vs analytical Hessian max diff: 4.66 × 10⁻⁹ (cross-check confirms engine accuracy) - All 7 theorem checks: PASS - Rotation sweep Ta = 0 to 10000: H_XX = −2 and signature preserved everywhere (Ta ≥ 1000 shows tolerance artefact where null eigenvalue ~10⁻⁸ crosses relative threshold, but ratio to next eigenvalue is 10⁹:1)
Tag: "PASS"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0008 · Active role recharting → three DBP output (graph) charts** — Solving `F = 0` for each output variable gives three **graph charts**, each with `κ_int = 0` (a graph chart has no interaction channel). For a graph `z = h(x,y)` with first jet `(α,β)` and second jet `(L,M,N)`: κ_c = −M²/Q², κ_s = LN/Q², κ_int = 0, K_G = (LN−M²)/Q², Q = 1+α²+β². The implicit (non-graph) representation is a fourth point on the same orbit with `κ_int ≠ 0`. The continuous gauge orbit (§6) is the ambient; the three DBP roles are its three graph-normalization sections.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0011 · Additive Fermat-type surface** — For F=A x^a+B y^b+C z^c-D, there is no coupling Hessian, so \kappa_c=0, \qquad \kappa_{int}=0, \qquad K_G=\kappa_s.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0875 · AF saturation maintained through transition** — Δ_AF still equals 0 — AF saturation maintained
Tag: "OBSERVATION (single surface)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-0015 · Ambient (basis-free) channel-word trace formula** — \operatorname{tr}(S_{X_1}\cdots S_{X_k}) =(-1)^k q^{-k/2} \operatorname{tr}(PH_{X_1}PH_{X_2}\cdots PH_{X_k}P).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0017 · Appendix B mixed-surface cross-check** — The mixed surface x₁² + x₁x₂ + x₃² − 3 at (1,1,1) produces: κ_c = −1/49 = −0.02041 (coupling and self cancel); κ_s = +1/49 = +0.02041; κ_int = −3/49 = −0.06122 (interaction is the sole contributor to K_G). All values match the paper's analytical derivation to machine precision. This surface represents a regime where individual-component nonlinearity and inter-variable coupling mask each other geometrically — a condition uniquely identifiable through κ_int that would be invisible to any method examining coupling or self-curvature in isolation.
Tag: "match the paper's analytical derivation to machine precision"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0019 · Base channel triple at zero gauge** — \[\left(-{1\over49},{1\over49},-{3\over49}\right),\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0021 · Before/after diagnostic output example** — Before (scalar K_G only): System diagnosis: K_G = -0.031; Shape: Hyperbolic (saddle); Coupling class: Class 1; → "Curvature detected. Something changed." After (decomposed K_G): System diagnosis: K_G = -0.031; κ_c = -17.97 (coupling); κ_s = +17.94 (self); κ_int = ~0 (interaction); Coupling ratio: 0.50; Coupling graph: V-Vt (1/3 edges, OPEN); Dominant source: coupling (50%); → "Near-cancellation: coupling and self curvatures are 600× larger than total K_G but nearly cancel. A conventional monitor sees K_G ≈ 0 and reports 'flat — no problem.' The decomposition reveals violent internal structure hidden by cancellation."
Tag: "n/a (illustrative diagnostic example)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0022 · Bordered determinant / adjugate identity** — det(H_b) = − gᵀ adj(H) g we have: K_G = gᵀ adj(H) g / q² The bordered-Hessian form is the better implementation cross-check because it naturally exposes the determinant expansion that yields the channels.
Tag: "signed scalar reference"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0024 · Bordered Hessian Gaussian curvature formula (problem formula)** — K_G = −det(H_b)/|∇F|⁴
Tag: "PROPOSED, NOT YET VALIDATED — Tier 2"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-1592 · bordered-minor channel polynomial $\widehat{\mathcal C}_r(t,v)$ and channel coefficients $\kappa_{r;p,s}$** — Let $F:\R^n\to\R$ define a regular hypersurface point and put \[ g=\nabla F,\qquad H=\nabla^2F,\qquad q=g^{\mathsf T}g\neq0. \] In the distinguished coordinate frame, split \[ H=H_c+H_s,\qquad H_s=\operatorname{diag}(H),\qquad H_c=H-H_s. \] For $1\leq r\leq n-1$ define \[ \widehat{\mathcal C}_r(t,v) =(-1)^{r+1}\sum_{|I|=r+1} \det\begin{pmatrix} 0&g_I^{\mathsf T}\\ g_I&(tH_c+vH_s)_I \end{pmatrix} =\sum_{p+s=r}t^pv^s\widehat\kappa_{r;p,s}. \] Set \[ \kappa_{r;p,s} =\frac{\widehat\kappa_{r;p,s}}{q^{(r+2)/2}}. \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0025 · Bordered-minor polynomial E_r(t,u)** — \mathcal E_r(t,u)=(-1)^{r+1}\sum_{|I|=r+1}\det\begin{pmatrix}0 & g_I^T\\ g_I & (tH_c+uH_s)_I\end{pmatrix} where I ranges over all coordinate subsets of size r+1, and g_I,H_I mean restriction to those coordinates.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0028 · CALC-01 keystone channel reduction retrodiction** — κ_c (t²) = −1/49 κ_int (t·u) = −3/49 κ_s (u²) = +1/49 K_G = κ_c + κ_int + κ_s = −3/49
Tag: "[computer-verified]. Validates the §6 machinery."
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0896 · CALC-02 A_c retrodiction (THE GATE)** — κ_c^(P) = −25/196 κ_c^(D) = −1/441 κ_c^(S) = −1/49 A_c = (κ_P−κ_D)² + (κ_D−κ_S)² + (κ_S−κ_P)² = 42793/1555848 ← target hit exactly.
Tag: "[computer-verified]. GATE PASS."
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0038 · Canonical 3-channel K_G recap** — K_G=\kappa_c+\kappa_s+\kappa_{int},\qquad \kappa_c=-\Delta_c/q^2, \quad \kappa_s=-\Delta_s/q^2, \quad \kappa_{int}=-\Delta_m/q^2.
Tag: "the canonical spec gives"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0041 · Canonical invariant reduction (short exact sequence)** — The construction is the short exact sequence 0 → ker Σ → ChannelAccount_r --Σ--> InvariantCurvature_r → 0. In words: channel account = canonical invariant + zero-sum gauge residue. > **Compute the full channel spectrum, then reduce by the summation quotient. The quotient is the intrinsic curvature invariant σ_r; the fiber is the exact channel account explaining how that invariant is represented in the chosen chart, basis, and gauge.**
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0048 · Case split: Q not proportional to identity** — For any nonzero H_c, Q is not proportional to the identity: - **Unequal cross-derivatives:** H_c² has unequal diagonal entries, preventing Q from being scalar. - **Equal cross-derivatives:** H_c² has identical diagonal entries BUT nonzero off-diagonal entries (products of distinct cross-derivatives), which again prevents Q from being a scalar multiple of I. Both cases covered in v3 (the original paper only addressed the unequal case).
Tag: "PROVEN — Tier 1"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T4_Gradient_Irreducibility/Gradient_Irreducibility.md`

**U-1441 · Certified keystone channel values** — The certified keystone labels are: `(κ_c, κ_s, κ_int) = (-1/49, +1/49, -3/49)`, `K_G = -3/49`, `κ_c + κ_s = 0`, `κ_int survives`.
Tag: "certified keystone labels"
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-0051 · Channel account = canonical invariant + zero-sum gauge residue** — In words: \[ \boxed{ \text{channel account} = \text{canonical invariant} + \text{zero-sum gauge residue}. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0053 · Channel barycentric coordinates sum to 1** — They satisfy R_c+R_s+R_{int}=1.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0055 · Channel definitions via det₂ of shape-operator pieces** — Applying this to `Ŝ = Ŝ_c + Ŝ_s` gives: κ_c = det₂(Ŝ_c) κ_s = det₂(Ŝ_s) κ_int = tr(Ŝ_c)tr(Ŝ_s) − tr(Ŝ_cŜ_s)
Tag: "shape-operator equivalence"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0056 · Channel formulas κ_c, κ_s, κ_int from Δ terms** — κ_c = −Δ_c / q² κ_s = −Δ_s / q² κ_int = −Δ_m / q² and therefore: K_G = κ_c + κ_s + κ_int This monomial partition is the **canonical implementation form** for `n = 3`. It is exact, signed, rational in `(g,H)`, and it contains no square root. That last point matters: exact-ℚ computation should use `q = g·g`, never `|g|`, unless a later typed layer explicitly needs a normalized normal vector.
Tag: "exact, signed, rational; canonical implementation form"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0057 · Channel geometry algebra** — The canonical 3-channel K_G is now only the first surface-level member of a larger algebra: \text{Channel geometry} = \left\{\sigma_{r;p,q}:1\le r\le n-1,\;p+q=r\right\}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0063 · Channel-generating polynomial K(t,u)** — \mathcal K(t,u)=(-1)^n\det\begin{pmatrix}0 & g^T\\ g & tH_c+uH_s\end{pmatrix}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0064 · Channelized coupling trace τ_c** — \tau_c=\frac{2\sum_{i<j}g_i g_j H_{ij}}{q^{3/2}}=\frac{g^TH_cg}{q^{3/2}}
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0065 · Channelized self trace τ_s** — \tau_s=\frac{g^TH_sg-q\operatorname{tr}(H_s)}{q^{3/2}}=-\frac{\sum_i(q-g_i^2)H_{ii}}{q^{3/2}}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0066 · ChannelSpectrum carrier object** — The implementation target should therefore not be a hard-coded three-number return alone. The stronger target is a channel spectrum carrier: \mathsf{ChannelSpectrum}(r,p,q,\widehat\sigma_{r;p,q},q,parity,normalization,provenance).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0073 · Claim 1** — A method for diagnosing a system modelled as a three-component coupling F(x_1, x_2, x_3) = 0, comprising computing the Gaussian curvature of the constraint surface defined by said coupling equation at one or more operating points, and classifying the system state based on the computed curvature values.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0074 · Claim 10** — The method of claim 9, further comprising a destructive interference step in which the normalised profiles are subtracted and the residual is analysed via Fourier decomposition to identify whether differences are in overall shape or fine structure.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0075 · Claim 11** — A system implementing the method of any preceding claim, comprising a computational processor, input means for receiving system data, and output means for presenting diagnostic results.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0076 · Claim 12** — A computer-readable medium containing instructions that, when executed by a processor, cause the processor to perform the method of any of claims 1 to 10.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` · `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0077 · Claim 2** — The method of claim 1, wherein the Gaussian curvature is computed via the bordered Hessian determinant of the coupling equation divided by the fourth power of the gradient magnitude.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0078 · Claim 3** — The method of claim 1, further comprising computing the isotropy ratio from the unit normal vector of the constraint surface to determine coupling symmetry.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0079 · Claim 4** — The method of claim 1, further comprising computing the Gaussian curvature at a plurality of operating points to produce a curvature profile characterised by a critical value, approach exponent, concentration ratio, and profile shape.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0080 · Claim 5** — A method for self-auditing a diagnostic of a system modelled as a three-component coupling, comprising: (a) computing a primary diagnostic of the system to obtain diagnostic output values; (b) identifying three quantities from said diagnostic output values as a new three-component coupling; (c) computing a secondary diagnostic of said new coupling; (d) repeating steps (b) and (c) until convergence; (e) producing a closure tuple comprising the primary diagnostic value, the secondary diagnostic value, the convergence depth, and the fixed-point value.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0081 · Claim 6** — The method of claim 5, wherein convergence is guaranteed within a finite number of iterations by a dimensional cascade.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0083 · Claim 8** — The method of claim 7, further comprising identifying degenerate configurations and determining the coupling complexity class from the determinant of the Hessian matrix.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0084 · Claim 9** — A method for detecting structural equivalence between two systems, each modelled as a three-component coupling, comprising: (a) computing a normalised curvature profile for each system; (b) computing an optimal monotonic reparameterisation between the two profiles via quantile matching; (c) computing the residual between the harmonised profiles; (d) classifying the system pair as geometrically identical, parametrically different, or structurally different based on the residual magnitude and spectral content.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0087 · Closed-form channel expressions in g, H** — A direct trace reduction gives the closed forms: κ_c = (2gᵀH_c²g − q tr(H_c²)) / (2q²) κ_s = (q(tr(H_s)² − tr(H_s²)) + 2gᵀH_s²g − 2tr(H_s)(gᵀH_sg)) / (2q²) κ_int = (2gᵀH_cH_sg − tr(H_s)(gᵀH_cg)) / q² These are algebraically equivalent to the determinant partition above.
Tag: "algebraically equivalent to the determinant partition"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0807 · Codim ≥ 2 constraint systems** — Codim ≥ 2 constraint systems | OPEN (gaps mapped by the weld survey) | 2 | Real sensor networks are systems, not one hypersurface. The single biggest applied unlock; nothing currently covers it. **Portfolio priority #1.** | L1/L2 core
Tag: "OPEN (gaps mapped by the weld survey)"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-0091 · Complete Symmetry Table** — | Property | K_G | κ_c | κ_s | κ_int | Ratios (κ_c/K_G etc.) | |:---:|:---:|:---:|:---:|:---:|:---:| | Translation | ✅ Preserved | ✅ Preserved | ✅ Preserved | ✅ Preserved | ✅ Preserved | | Rotation | ✅ Preserved | ❌ Redistributed | ❌ Redistributed | ❌ Redistributed | ❌ Changed | | Scaling (λ) | ✅ 1/λ² | ✅ 1/λ² | ✅ 1/λ² | ✅ 1/λ² | ✅ Preserved | | Gradient scaling | ✅ Preserved | — | — | — | ✅ Preserved (CWRU) |
Tag: "PROVEN (empirically characterised)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

**U-0093 · Computation time benchmarks for the bordered Hessian diagnostic** — For a mesh of N_MZI components, the total computation scales linearly with N_MZI. Demonstrated performance: 6 MZIs diagnosed in 0.04 seconds; 2,352 couplers diagnosed in 1.3 seconds (1,860 couplers/second); estimated 1.1 seconds for a 64×64 mesh (~2,048 MZIs).
Tag: "demonstrated performance"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0921 · Computation time performance figures** — Demonstrated performance: 6 MZIs diagnosed in 0.04 seconds; 2,352 couplers diagnosed in 1.3 seconds (1,860 couplers/second); estimated 1.1 seconds for a 64×64 mesh (∼2,048 MZIs).
Tag: "Demonstrated performance (estimated figure noted separately for the 64x64 case)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`

**U-0099 · Constraint surface characterisation across coupler physics** — (a) Synchronous coupler: K_G = 2.5×10⁻⁴ (flat baseline, Class 1). ... (b) Asynchronous coupler: K_G = −336.5 (saddle geometry, Class 1). ... (c) Kerr nonlinear coupler: K_G = 0.030 (bowl geometry, Class 1). The closure concentration ratio of 263 indicates that single-point K_G captures only 0.4% of total geometric content. (d) Lossy coupler: K_G = 1.958 (bowl geometry, Class 1). Loss-stable diagnostic. (e) Ring resonator at critical coupling: K_G = 1.388 (bowl geometry, Class 2). The K_G spike to −418.7 at the critical coupling condition (a = t) geometrically identifies the singularity and the principal escape direction. All Class 1 systems transition to Class 2 under recursive closure (Method 2 of the second parent application), confirming the universal class transition property.
Tag: "n/a (reported values)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`

**U-0100 · Constraint surface characterisation across five photonic presets** — (a) Synchronous coupler: K_G = 2.5×10⁻⁴ (flat baseline, Class 1). The near-zero K_G confirms the locally cylindrical geometry at the design point. (b) Asynchronous coupler: K_G = −336.5 (saddle geometry, Class 1). The K_G ∝ 1/Δβ² relationship directly quantifies fabrication sensitivity as a geometric invariant. (c) Kerr nonlinear coupler: K_G = 0.030 (bowl geometry, Class 1). The closure concentration ratio of 263 indicates that single-point K_G captures only 0.4% of total geometric content; the recursive closure pipeline of the second parent application is essential. (d) Lossy coupler: K_G = 1.958 (bowl geometry, Class 1). Loss-stable diagnostic. (e) Ring resonator at critical coupling: K_G = 1.388 (bowl geometry, Class 2). The K_G spike to −418.7 at the critical coupling condition (a = t) geometrically identifies the singularity and the principal escape direction.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0101 · Continuous-monitoring / predictive-maintenance embodiment** — In a further embodiment, the system operates in continuous monitoring mode, repeatedly executing the diagnostic method at a defined sampling interval and logging the coupling kernel values (particularly K_hol and κ) over time. Trend analysis of these values enables predictive maintenance: gradual increases in holonomy residue or nonlinearity parameter indicate progressive system degradation before an acute fault occurs.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0103 · Core function signatures** — def split_hessian(H): """Return (H_c, H_s) with H_s diagonal and H_c off-diagonal.""" def bordered_hessian_det(g, H): """Exact determinant of the 4x4 bordered Hessian.""" def kg_three_channel_from_gH(g, H): """Exact n=3 channel computation from already-derived rational g,H.""" def derive_gH_from_surface(surface, point): """Use V4 typed differentiation primitives to produce exact g,H with provenance.""" def kg_three_channel(surface, point): """Full native eval path: derive g,H, compute channels, attach provenance."""
Tag: "Core functions"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0110 · Counterexample: the cone x² + y² − z² = 0 (D-12)** — The cone x² + y² − z² = 0 has: - K_G = 0 everywhere (it is a ruled/developable surface) - Essential dimension 3 = n (the polynomial is algebraically irreducible — no affine substitution reduces it) The cone is swept by straight lines through the origin. All ruled surfaces have K_G = 0 (they are developable). But ruled surfaces are NOT characterised by low essential dimension.
Tag: "FALSIFIED BY CONE (D-12)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

**U-0111 · Coupled-mode theory constraint equation for a directional coupler** — F(κ, Δβ, R) = R − [κ²/(κ²+Δβ²)] · sin²(√(κ²+Δβ²) · L) = 0, where κ is the coupling coefficient (μm⁻¹), Δβ is the propagation constant mismatch (μm⁻¹), R is the power transfer ratio, and L is the interaction length (fixed per device). This equation defines a two-dimensional constraint surface in the three-dimensional variable space (κ, Δβ, R), encoding the complete coupling geometry of the device.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0113 · Coupling curvature κ_c** — κ_c | Coupling curvature | (2g^T H_c² g − |g|² tr(H_c²)) / 2|g|⁴ | Curvature from cross-variable coupling (H_ij, i≠j)
Tag: "exact"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0120 · Coupling-channel Delta_c gauge shift** — The coupling-channel shift is \[\boxed{\delta\Delta_c=2\nu^T(2I-J)\delta\nu+\delta\nu^T(2I-J)\delta\nu.}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0129 · Cross-domain validation of K_G against unrelated physical systems** — The photonic directional coupler constraint surface is geometrically equivalent to quantum Rabi oscillations (RMS = 0.016), confirming that both are SU(2) rotations. It is structurally different from Van der Waals criticality (RMS > 1.0) and ideal gas coupling (RMS = 0.274), confirming discriminative power.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0131 · Curvature decomposition** — The scalar curvature K_G decomposes exactly as K_G = κ_c + κ_s + κ_int, where κ_c (coupling curvature) measures curvature from inter-variable coupling, κ_s (self-curvature) measures curvature from individual-variable nonlinearity, and κ_int (interaction curvature) measures their geometric interplay on the tangent plane.
Tag: "derived independently through algebraic classification of the bordered Hessian determinant and through tangent-plane projection via the shape operator; both routes yield identical closed-form expressions, establishing the decomposition's uniqueness"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0132 · Curvature decomposition identity** — K_G = κ_c + κ_s + κ_int
Tag: "exact (not an approximation) and unique (the algebraic and geometric derivation routes produce identical expressions — Theorem 3)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0134 · Curvature-channel projection (channel-density polynomial, normalised channel curvatures, reduced elementary curvature invariant)** — For a hypersurface relation $F=0$ at a regular point set $g=\nabla F$, $H=\nabla^2F$, $q=g^{\mathsf T}g\ne0$. In the distinguished coordinate basis split \[ H=H_c+H_s,\qquad H_s=\operatorname{diag}(H),\qquad H_c=H-H_s . \] For $1\le r\le n-1$ define the channel-density polynomial \[ \widehat{\mathcal C}_r(t,u) =(-1)^{r+1}\sum_{|I|=r+1}\det \begin{pmatrix}0 & g_I^{\mathsf T}\\ g_I & (tH_c+uH_s)_I\end{pmatrix} =\sum_{p+q=r}t^p u^q\,\widehat\kappa_{r;p,q}. \] The normalised channel curvatures are $\kappa_{r;p,q}=\widehat\kappa_{r;p,q}/q^{(r+2)/2}$, and the reduced elementary curvature invariant is \[ \sigma_r=\sum_{p+q=r}\kappa_{r;p,q}=\frac{\widehat{\mathcal C}_r(1,1)}{q^{(r+2)/2}} . \] Thus the reduction is summation, $\Sigma:C_r\mapsto\sum_{p+q=r}\kappa_{r;p,q}=\sigma_r$: the channel vector is the representative, its sum is the invariant.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0137 · CWRU decomposed fault detection** — Normal: κ_c mean −0.446, κ_s mean −0.0002, κ_c/K_G ratio 1.000. IR fault 21mil: κ_c mean −0.378, κ_s mean −0.048, κ_c/K_G ratio 0.882. Normal bearing operation is 100% coupling-dominated. Self-curvature is negligible (κ_s = −0.0002). All constraint surface geometry arises from inter-channel coupling. The inner race fault introduces self-curvature that didn't exist before (κ_s: −0.0002 → −0.048, a 250× increase). The fault creates individual-channel nonlinearity. The coupling ratio drops from 1.000 to 0.882. The framework classifies this as a coupling fault — the inter-variable coupling structure has changed.
Tag: "diagnostic findings"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0138 · CWRU scalar K_G fault detection** — All fault types detected at STRONG significance level (KS p-value < 0.001). Normal baseline K_G mean −0.454. Inner race 7mil (smallest): KS 0.441, Cohen's d 1.117, K_G → −0.219, Flattens (toward 0). Inner race 21mil (severe): KS 0.225, Cohen's d 0.150, K_G → −0.422, Flattens (mild). Ball 7mil (smallest): KS 0.289, Cohen's d 0.324, K_G → −0.525, Deepens (more negative). Outer race 7mil (smallest): KS 0.212, Cohen's d 0.173, K_G → −0.416, Flattens (mild). Different fault types shift K_G in different directions. Inner race faults flatten the constraint surface; ball faults deepen it. This geometric signature discriminates fault type without training data.
Tag: "STRONG significance level (KS p-value < 0.001)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0139 · D-10: Reference-Gradient Normalisation** — | Metric | Without ref-gradient | With ref-gradient | Improvement | |--------|:---:|:---:|:---:| | K_G KS statistic | 0.231 | 0.410 | +78% | | κ_c KS statistic | 0.250 | 0.451 | +80% | | Ratio KS statistic | 0.574 | 0.574 | unchanged (invariant) | The coupling ratio is gradient-scaling invariant by construction — confirmed empirically (0.574 with and without normalisation). This validates the theoretical prediction in companion paper Section 10.2.
Tag: "DEMONSTRATED; confirmed empirically"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/CWRU_Empirical_Validation/README.md`

**U-0143 · D-9: Normal Bearing Operation is 100% Coupling-Dominated** — κ_c/K_G = 1.000 for healthy operation κ_s = −0.0002 (negligible) All constraint surface geometry arises from inter-channel coupling, not individual-channel nonlinearity
Tag: "DEMONSTRATED"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/CWRU_Empirical_Validation/README.md`

**U-0149 · Decomposition identity verification across test surfaces** — Verified on 17 physicist test surfaces locally, then 12 surfaces via live MCP tools. Every identity holds to machine precision. Table: V = IR (Ohm) K_G=−5.95e-4, κ_c=−5.95e-4, κ_s=0, κ_int=0, Δ=4.3e-19, dominant coupling (100%); x·y·z = 1 K_G=+0.333, κ_c=+0.333, κ_s=0, κ_int=0, Δ=2.2e-16, dominant coupling (100%); P = ½ρv² K_G=−1.58e-8, κ_c=−1.58e-8, κ_s=~0, κ_int=0, dominant coupling (100%); C = BW·log(1+SNR) K_G=−5.77e-6, κ_c=−5.77e-6, κ_s=~0, κ_int=0, dominant coupling (100%); P = I²R K_G=−4.55e-5, κ_c=−4.55e-5, κ_s=0, κ_int=0, dominant coupling (100%); ω² = k² + m² (KG massive) K_G=−3.85e-8, κ_c=0, κ_s=−3.85e-8, κ_int=0, Δ=1.2e-18, dominant self (100%); Diode e^(V/Vt) K_G=−3.11e-2, κ_c=−17.97, κ_s=+17.94, κ_int=~0, Δ=2.5e-11, dominant coupling (50%); GR Schwarzschild K_G=−2.89e-14, κ_c=−6.94e-14, κ_s=+4.05e-14, κ_int=~0, Δ=1.2e-25, dominant coupling (63%); van der Waals K_G=−0.125, κ_c=−0.125, κ_s=0, κ_int=~0, Δ=2.8e-17, dominant coupling (100%); z = x²y + xy² K_G=−0.033, κ_c=−0.044, κ_s=+0.011, κ_int=~0, dominant coupling (80%); x₁²+x₁x₂+x₃²−3 (mixed) K_G=−3/49, κ_c=−1/49, κ_s=+1/49, κ_int=−3/49, dominant interaction (60%); Y = X + H (flat) K_G=0, κ_c=0, κ_s=0, κ_int=0, dominant none.
Tag: "verified to machine precision"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0945 · DegSpec for cubic mixed power P=D^2S** — For `P=D^2S`, `(m,n)=(2,1)`, \operatorname{DegSpec}(2,1)=\{3,3,0,0,-1,-1\}. This distinguishes it sharply from ordinary multiplication despite both being purely monomial.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0948 · Denominator range bound** — Denominator (1 + f_x² + f_y²)² is always in [1, 9]
Tag: "PROPOSED, NOT YET VALIDATED — Tier 2"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-0155 · Detection sensitivity and scaling law connection** — At typical photonics test equipment precision (≤1% measurement noise), the detection threshold is approximately 4% (Δr = 0.02). This threshold connects directly to the Hamerly et al. scaling law. If K_G screening removes all components with |Δr| > 0.02, the effective σ of the remaining truncated distribution drops from the population value (e.g., 0.05) to approximately 0.019, reducing the residual matrix error ε_c by 7×. Equivalently, the same error budget that previously constrained the mesh to N ≈ 64 now supports N ≈ 450.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0159 · Diagnostic Field Extension (curvature profile)** — The Gaussian curvature K_G may be computed not only at the current operating point but across a range of operating conditions, producing a curvature profile (diagnostic field) that maps the geometric structure of the coupling across its operating domain. This profile is characterised by: - The critical value lambda_1: the K_G value at any critical point of the coupling; - The approach exponent alpha: the rate at which K_G approaches its critical value near a critical point; - The concentration ratio rho: the ratio of K_G at the critical point to K_G far from criticality; - The baseline curvature lambdainfinity: the K_G value far from any critical point; - The profile shape: classified as Plateau (broadly elevated near critical point), Spike (sharply peaked), Flat (uniformly low), or Regime-dependent (varying across the operating range).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0161 · Diagnostic output specification** — The method outputs: (a) A fault/no-fault determination (binary). (b) If fault: the fault category as determined by the pattern analysis of Step 9. (c) The severity level as determined by the invariant gap magnitude. (d) The analysis regime (linear or nonlinear) as determined by κ. (e) The specific invariant(s) that failed to close, providing a starting point for physical investigation. (f) Optionally: the holonomy residue K_hol as a quantitative characterisation of the coupling nonlinearity, which may be logged for trend analysis and predictive maintenance.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0162 · Direct Comparison (Destructive Interference)** — Subtract one normalised profile from the other to produce a residual signal. Compute: (a) The root-mean-square (RMS) residual: a scalar measure of overall profile mismatch. (b) The spectral decomposition (via Fourier transform) of the residual: identifies whether differences are in overall shape (low-frequency components) or fine structure (high-frequency components). (c) The geometric content of the residual: compute the curvature of the residual trajectory to determine whether the differences have geometric structure or are parametric only.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0163 · Directive-Based Product (DBP) triple** — Modelling the system as a Directive-Based Product (DBP) triple comprising three components: a Directive (the driving force or governing rule of the system), a Substrate (the physical medium through which the force acts), and a Product (the observable output phenomenon that exists only while the coupling between Directive and Substrate is active).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0164 · e3-axis fails to preserve kappa_c** — The pure \(e_3\)-axis does not: \[\Delta\kappa_c(0,0,w)={6w\over49}.\] So the asymmetry is structural.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0166 · Edge vector gauge shifts (delta nu components)** — \[\boxed{\delta\nu_1=g_1(g_2a_3+g_3a_2),}\] \[\boxed{\delta\nu_2=g_2(g_1a_3+g_3a_1),}\] \[\boxed{\delta\nu_3=g_3(g_1a_2+g_2a_1).}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0167 · Edge-vector shift under pure e3 gauge (non-null)** — A pure \(e_3\)-gauge gives \[\delta\nu=(3w,3w,0),\] which is not tangent to the same level surface. It changes \[\Delta\kappa_c={6w\over49}.\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0168 · Edge-vector shifts under pure e1 and e2 gauges** — A pure \(e_1\)-gauge gives \[\delta\nu=(0,2u,2u).\] A pure \(e_2\)-gauge gives \[\delta\nu=(6v,0,6v).\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0169 · Electrical (Ohm's law) instantiation of the coupling** — In an electrical AC circuit, the coupling is defined by Ohm's law: V = IZ, where V is voltage (Directive), Z is impedance (Substrate), and I is current (Product).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0968 · Elementary symmetric coordinates e1,e2,e3** — e_1=u+v+w=1-a-b, \qquad e_2=uv+uw+vw=ab-a-b, \qquad e_3=uvw=ab.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0173 · Empirical Demonstration (graph-closure progression)** — The progression from the additive surface (no edges, K_G = 0) through the open chain x₁x₂ + x₂x₃ (two edges, K_G = 0) to the closed triangle x₁x₂ + x₂x₃ + x₃x₁ (three edges, K_G = 1/12) and the multiplicative coupling x₁x₂x₃ (K_G = 1/3). Curvature emerges precisely at graph closure.
Tag: "PROVEN"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`

**U-0174 · Empirical support tally** — 21/21 polynomial test surfaces consistent with the original conjecture (before cone was identified). The cone was already in the test suite as Test 1.3.1 but wasn't in the essential dimension table. Adding it: 21/22 consistent, 1 counterexample (the cone).
Tag: "Empirical Support"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

**U-0972 · Engine Details — HyperDualN automatic differentiation** — Hessian computed via HyperDualN automatic differentiation (exact chain rule, not finite differences). Engine v2: 349/350 stress tests pass, scale-aware tolerances, auto-precision escalation. The engine derives all results from first principles — no analytical Hessian is provided to it, it discovers the structure from the constraint function alone.
Tag: "349/350 stress tests pass"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0987 · Essential dimension collapse 3→1** — Essential dimension drops 3 → 1
Tag: "OBSERVATION (single surface)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-0184 · Eval-tier module and test file layout** — src/lloyd_v4/evals/three_channel_kg/ __init__.py channels.py bordered.py primitives.py retrodiction_gate.py README.md tests/ test_three_channel_kg_exact.py test_three_channel_kg_retrodiction.py test_three_channel_kg_mutants.py test_three_channel_kg_provenance.py
Tag: "Eval-tier first"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0187 · Exact kappa_c(u,v,w) transport law** — \[\boxed{\kappa_c(u,v,w)={12uv+6uw+18vw+6w-1\over 49}.}\]
Tag: "exact channel transport law"
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0188 · Exact kappa_int(u,v,w) transport law** — \[\boxed{\kappa_{int}(u,v,w)=-{24uv+12uw+3u+36vw+13v+8w+3\over 49}.}\]
Tag: "exact channel transport law"
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0189 · Exact kappa_s(u,v,w) transport law** — \[\boxed{\kappa_s(u,v,w)={12uv+6uw+3u+18vw+13v+2w+1\over 49}.}\]
Tag: "exact channel transport law"
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0192 · Exact rational densities for r=1** — \widehat\tau_c=2\sum_{i<j}g_i g_j H_{ij}, \qquad \widehat\tau_s=g^TH_sg-q\operatorname{tr}(H_s).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0193 · Exact retrodiction probe (KEYSTONES data + retrodiction_gate function)** — from fractions import Fraction as Q Z = [[Q(0),Q(0),Q(0)], [Q(0),Q(0),Q(0)], [Q(0),Q(0),Q(0)]] TRI = [[Q(0),Q(1),Q(1)], [Q(1),Q(0),Q(1)], [Q(1),Q(1),Q(0)]] KEYSTONES = { "plane": ([Q(1),Q(1),Q(1)], Z, (Q(0), Q(0), Q(0), Q(0))), "open_chain": ([Q(1),Q(2),Q(1)], [[Q(0),Q(1),Q(0)], [Q(1),Q(0),Q(1)], [Q(0),Q(1),Q(0)]], (Q(0), Q(0), Q(0), Q(0))), "closed_triangle": ([Q(2),Q(2),Q(2)], TRI, (Q(1,12), Q(1,12), Q(0), Q(0))), "multilinear": ([Q(1),Q(1),Q(1)], TRI, (Q(1,3), Q(1,3), Q(0), Q(0))), "paraboloid": ([Q(-2),Q(-2),Q(1)], [[Q(-2),Q(0),Q(0)], [Q(0),Q(-2),Q(0)], [Q(0),Q(0),Q(0)]], (Q(4,81), Q(0), Q(4,81), Q(0))), "sphere_rational_point": ([Q(6,5),Q(8,5),Q(0)], [[Q(2),Q(0),Q(0)], [Q(0),Q(2),Q(0)], [Q(0),Q(0),Q(2)]], (Q(1), Q(0), Q(1), Q(0))), "saddle": ([Q(-1),Q(-1),Q(1)], [[Q(0),Q(-1),Q(0)], [Q(-1),Q(0),Q(0)], [Q(0),Q(0),Q(0)]], (Q(-1,9), Q(-1,9), Q(0), Q(0))), "mixed_keystone": ([Q(3),Q(1),Q(2)], [[Q(2),Q(1),Q(0)], [Q(1),Q(0),Q(0)], [Q(0),Q(0),Q(2)]], (Q(-3,49), Q(-1,49), Q(1,49), Q(-3,49))), "cone_developable": ([Q(6),Q(8),Q(-10)], [[Q(2),Q(0),Q(0)], [Q(0),Q(2),Q(0)], [Q(0),Q(0),Q(-2)]], (Q(0), Q(0), Q(0), Q(0))), } def retrodiction_gate(): failures = [] for name, (g, H, expected) in KEYSTONES.items(): out = kg_three_channel_from_gH(g, H) got = (out["K_G"], out["kappa_c"], out["kappa_s"], out["kappa_int"]) if got != expected: failures.append((name, got, expected)) if out["K_G"] != out["kappa_c"] + out["kappa_s"] + out["kappa_int"]: failures.append((name, "additivity failed", None)) if out["K_G"] != -out["bordered_det"] / (out["q"] * out["q"]): failures.append((name, "bordered determinant failed", None)) if failures: message = "three-channel K_G retrodiction gate failed:\n" message += "\n".join(f"{name}: got {got}, expected {expected}" for name, got, expected in failures) raise AssertionError(message) return True
Tag: "exact retrodiction probe"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0197 · Exact-ℚ retrodiction gate table** — A native build is not promotable until every row below passes with exact rational equality. No tolerances. No float comparisons. No sign erasure. | Surface | Point | Expected K_G | κ_c | κ_s | κ_int | Why it is in the gate | | x₁+x₂+x₃−3 | (1,1,1) | 0 | 0 | 0 | 0 | Flat zero-Hessian sanity check. | | x₁x₂+x₂x₃−2 | (1,1,1) | 0 | 0 | 0 | 0 | Open-chain coupling can still be developable/flat. | | x₁x₂+x₂x₃+x₃x₁−3 | (1,1,1) | 1/12 | 1/12 | 0 | 0 | Pure coupling positive curvature. | | x₁x₂x₃−1 | (1,1,1) | 1/3 | 1/3 | 0 | 0 | Multilinear pure-coupling case. | | x₃−x₁²−x₂² | (1,1,2) | 4/81 | 0 | 4/81 | 0 | Pure self positive curvature. | | x₁²+x₂²+x₃²−1 | (3/5,4/5,0) | 1 | 0 | 1 | 0 | Sphere at rational point; avoids irrational coordinates. | | x₃−x₁x₂ | (1,1,1) | −1/9 | −1/9 | 0 | 0 | Pure coupling negative curvature. | | x₁²+x₁x₂+x₃²−3 | (1,1,1) | −3/49 | −1/49 | 1/49 | −3/49 | Keystone cancellation; interaction carries the result. | | x₁²+x₂²−x₃² | (3,4,5) | 0 | 0 | 0 | 0 | Full-rank indefinite Hessian but developable cone; kills rank heuristics. |
Tag: "not promotable until every row below passes with exact rational equality"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0200 · Example 1: Intrinsic Geometric Diagnostics (Nonlinear Regime, semiconductor diode)** — System: A semiconductor diode operating at V = 0.65 V, I = 72 mA, with thermal voltage S = 0.026 V. The coupling equation is F(V, I, S) = I - I_0(e^(V/S) - 1) = 0. Step 1: Compute the partial derivatives of F at the operating point. Step 2: Compute the bordered Hessian BH and gradient magnitude |gradF|. Step 3: K_G = det(BH) / |gradF|^4 = 0.105 (positive, indicating bowl geometry). Step 4: Isotropy ratio R = 1.000 (one component -- current I -- enters linearly, confirming it is the linear passenger). Step 5: det(H_F) = 0 → Class 1 coupling. Diagnosis: The positive K_G indicates the coupling is in a stable nonlinear regime. The isotropy ratio identifies current as the linear passenger. The Class 1 classification is consistent with the diode equation structure (I enters linearly; V and S enter nonlinearly via the exponential).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0201 · Example 1: Power Factor Fault in an AC Motor Circuit (Linear Regime)** — System: 240V single-phase AC supply feeding an induction motor rated at 1800W. Sensor data: V = 240 V RMS, I = 10 A RMS. Step 2 — Triple identification: D = V = 240 V, S = Z (unknown), P = I = 10 A. Step 3 — Coupling: V = IZ (Ohm's law for AC circuits). Step 5 — Solve for Substrate: Z = V/I = 240/10 = 24 Ω (magnitude only). Step 7 — Invariant check: Apparent power S = VI = 2400 VA. Expected real power from rated load: 1800 W. The power invariant does not close: 2400 ≠ 1800. Gap = 600 VA. Step 8 — Coupling kernel: System is linear (κ ≈ 0). K_spec reveals complex impedance with phase angle θ = arccos(1800/2400) = 41.4°. Full impedance: Z = 18 + j15.87 Ω. Step 9 — Fault classification: Power invariant failure at the Solve-for-Substrate transposition. Phase relationship is nonzero. Diagnosis: reactive power component present (power factor = 0.75). Reactive power Q = 1590 VAR. Fault category: excessive reactive loading. Step 10 — Output: Fault detected. Category: power factor degradation. Severity: moderate (power factor 0.75). Regime: linear. Recommended action: power factor correction (capacitor sizing calculable from the reactive power value).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0202 · Example 1: Single Fault Localization in a 4×4 Clements Mesh** — System: A 4×4 Clements mesh comprising 6 MZIs arranged in 4 layers. MZI_4 has a splitting ratio fault of r = 0.55 (design value 0.50). All other MZIs have r = 0.50. Step 1: Set all MZIs except MZI_0 to pass-through (θ = 0). Set MZI_0 to θ = π/2. Measure T. Compute K_G = −0.00103 (healthy baseline). Result: MZI_0 cleared. Step 2: Repeat for MZI_1 through MZI_3. All return K_G ≈ −0.00103. Result: MZI_1, MZI_2, MZI_3 cleared. Step 3: Test MZI_4. Compute K_G = 0.02328 (deviation of 0.02431 from baseline, exceeding threshold of 0.002). Result: MZI_4 flagged as faulty. Step 4: Test MZI_5. Compute K_G ≈ −0.00103. Result: MZI_5 cleared. Localization accuracy: 6/6 correct. The faulty MZI is identified and all healthy MZIs are cleared. Total computation time: 0.04 seconds.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0203 · Example 2: Multiple Simultaneous Faults** — System: Same 4×4 Clements mesh. MZI_1 has r = 0.54, MZI_4 has r = 0.47. All other MZIs have r = 0.50. The isolation protocol tests each MZI individually. MZI_1 returns K_G deviating from baseline; MZI_4 returns K_G deviating from baseline; all other MZIs return K_G consistent with baseline. Both faults are correctly localized, all healthy MZIs are correctly cleared. Score: 6/6 correct. The K_G signatures do not interfere because the diagnostic is computed independently for each component.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0205 · Example 2: Recursive Self-Audit (Landau theory of phase transitions)** — System: Landau theory of phase transitions, F(phi, T, h) = (T - T^c)phi + phi^3 - h = 0. Level 0: At the critical point (phi → 0, T = T^c), K_G^0 = 1.000. Class 1 (h is linear passenger). Level 1: Construct the meta-constraint from the Level 0 outputs (K_G, distance from critical point tau, profile parameter b). The meta-surface F^1(K, tau, b) = K·(4tau^2 + b*tau + 1)^2 - 1 = 0 has K_G^1 = 0.155. Class 2 (no linear passenger at the meta-level). Class transition detected: The coupling is Class 1 at Level 0 but Class 2 at Level 1. The recursive self-audit reveals hidden complexity not visible to single-pass analysis. Closure tuple: (1.000, 0.155, 3, approximately equal to 0).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0207 · Example 3: Exact Invariance Under Imperfect Isolation** — System: Same 4×4 Clements mesh. MZI_0 is under test. A neighbouring MZI has a residual phase offset of 0.1 rad (imperfect pass-through), contributing 0.25% residual coupling to the measured output T. The perturbation in T shifts the measured cross-port power by approximately 0.0025. However, because ∂²F/∂T² = ∂²F/∂T∂r = ∂²F/∂T∂θ = 0 (T enters linearly), the computed K_G changes by 1.3 × 10⁻¹³. The diagnostic result is unaffected. The exact invariance under T perturbation is confirmed.
Tag: "confirmed"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0208 · Example 4: Cross-Domain Equivalence (Van der Waals gas vs Curie-Weiss magnet)** — System A: Van der Waals gas near its critical point. K_G profile computed as a function of reduced temperature. System B: Curie-Weiss magnet near the Curie point. K_G profile computed as a function of reduced temperature. Direct comparison: RMS mismatch = 0.35 (significant). After harmonisation: K_G profiles match to RMS < 10^-4. The two systems are parametrically different but geometrically equivalent -- they share the same constraint surface shape despite being different physical systems. Both exhibit K_G → 1 at the critical point (a universal geometric invariant of critical phenomena).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0209 · Example 4: Scaling Law Impact** — A photonic foundry produces MZIs with splitting ratio standard deviation σ = 0.05. Using the Hamerly scaling law ε_c = (2/3)Nσ²: Without screening: At N = 64, ε_c = 0.107. The maximum practical mesh dimension for this error budget is N ≈ 64. With K_G screening: All components with |Δr| > 0.02 are identified and removed. The effective σ of the screened population drops to approximately 0.019. At this σ, the same error budget (ε_c = 0.107) supports N ≈ 450 — a 7× improvement in the scaling ceiling.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0214 · Explicit-surface coupling curvature (two-way split)** — κ_c = −f_xy² / (1 + f_x² + f_y²)² — from the cross-derivative alone
Tag: "closed-form"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-1006 · Explicit-surface Gaussian curvature formula** — K = (f_xx · f_yy − f_xy²) / (1 + f_x² + f_y²)²
Tag: "PROPOSED, NOT YET VALIDATED — Tier 2"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-1007 · Explicit-surface interaction curvature vanishing** — κ_int = 0 for all explicit surfaces (provable from Hessian structure)
Tag: "provable"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-1008 · Explicit-surface self-curvature (two-way split)** — κ_s = f_xx · f_yy / (1 + f_x² + f_y²)² — from the product of diagonal second derivatives
Tag: "closed-form"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0218 · Extension to general directional coupler diagnostics** — The method extends beyond the symmetric MZI to the full coupled-mode theory constraint surface F(κ, Δβ, R) = 0, enabling diagnosis of: (a) Gap errors: detected via K_G deviation from baseline, with geometric sensitivity proportional to exp(−2γd) (exponentially higher at small gaps). (b) Cladding voids: detected via simultaneous perturbation of κ (reduced) and Δβ (increased), producing a distinctive K_G signature. (c) Thermal drift: detected via Δβ perturbation from transverse thermal gradients, producing a K_G shift proportional to the temperature gradient magnitude. (d) Combined faults: multiple simultaneous fault mechanisms produce composite K_G deviations that are additive in the curvature domain.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0223 · Fault classification logic (fault signature)** — (a) Which invariant failed? Different invariants correspond to different physical conservation laws. A power invariant failure indicates energy is being dissipated, stored, or generated in an unaccounted manner. A phase invariant failure indicates reactive component degradation. A well-posedness condition failure indicates a fundamental structural change (approaching short or open circuit). (b) At which transposition did the failure occur? ... Failure at the forward transposition (Solve for Product) indicates the output is not consistent with the input and medium ... Failure at the first inverse transposition (Solve for Substrate) indicates the medium is not consistent with the input and output ... Failure at the second inverse transposition (Solve for Directive) indicates the driving force is not consistent with the medium and output ... (c) What is the magnitude of the discrepancy? The size of the invariant gap quantifies the severity of the fault. Small gaps may indicate degradation or drift. Large gaps indicate acute failure. (d) What does the coupling kernel reveal? When κ is small, the fault is occurring in a linear regime and K_spec identifies which spectral component (frequency, mode) is affected. When κ is large, the system is operating nonlinearly and K_hol characterises the coupling "curvature" ... The combination of (a), (b), (c), and (d) produces a fault signature that is specific to the fault category without requiring prior knowledge of that fault type.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0225 · Fault Introduction Creates Self-Curvature** — Inner race fault: κ_s increases by 250× (from −0.0002 to −0.048) Coupling ratio drops from 1.000 to 0.882 The fault creates individual-channel nonlinearity that didn't previously exist
Tag: "DEMONSTRATED"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/CWRU_Empirical_Validation/README.md`

**U-1018 · Fault localization / isolation protocol** — For a mesh of N_MZI Mach-Zehnder interferometers, the fault localization proceeds as follows: (a) For each MZI in the mesh: set all other MZIs to pass-through (θ = 0). Set the test MZI to an operating phase (e.g., θ = π/2). (b) Measure the cross-port power transfer T at the test MZI's output. (c) Compute K_G from the constraint equation F(r, θ, T) = 0 at the measured operating point, using the bordered Hessian formula. (d) Compare the computed K_G against the healthy baseline. A deviation exceeding a threshold flags the component as faulty. The healthy baseline is K_G ≈ 0 (with a small systematic offset from the vanishing gradient at r = 0.5).
Tag: "n/a (method description)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`

**U-0226 · Fault localization isolation protocol** — For a mesh of N_MZI Mach-Zehnder interferometers, the fault localization proceeds as follows: (a) For each MZI in the mesh: set all other MZIs to pass-through (θ = 0). Set the test MZI to an operating phase (e.g., θ = π/2). (b) Measure the cross-port power transfer T at the test MZI's output. (c) Compute K_G from the constraint equation F(r, θ, T) = 0 at the measured operating point, using the bordered Hessian formula. (d) Compare the computed K_G against the healthy baseline. A deviation exceeding a threshold flags the component as faulty.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0233 · First non-multilinear power case a=2,b=1,c=1** — The first non-multilinear power case a=2,b=1,c=1 gives, at (1,1,1), K_G=2/9, \qquad \kappa_c=1/3, \qquad \kappa_s=0, \qquad \kappa_{int}=-1/9. So increasing a single power creates interaction curvature even when the total remains positive.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-1024 · First-derivative ratio bound** — First derivatives f_x = −g_i/g_k are ratios with |f_x| ≤ 1 by construction
Tag: "PROPOSED, NOT YET VALIDATED — Tier 2"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-0236 · Fixed denominator |g|^4** — \[|g|^4=(3^2+1^2+2^2)^2=14^2=196.\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0246 · Full det(H_b) expansion (Derivation I)** — det(H_b) = −H₁₁H₂₂g₃² + 2H₁₁H₂₃g₂g₃ − H₁₁H₃₃g₂² + H₁₂²g₃² − 2H₁₂H₁₃g₂g₃ − 2H₁₂H₂₃g₁g₃ + 2H₁₂H₃₃g₁g₂ + H₁₃²g₂² + 2H₁₃H₂₂g₁g₃ − 2H₁₃H₂₃g₁g₂ − H₂₂H₃₃g₁² + H₂₃²g₁²
Tag: "bordered-Hessian expansion"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0248 · Full even Lovelock tower channel decomposition (any ambient)** — The full even tower is the Lovelock scalars `L_k` of `R^Σ = R̄ᵀ + S∧S`: L_k^Σ = L_k(R̄ᵀ) + Σ_{j=1}^k Σ_{p+q=2j} Λ_{k,j;p,q} (exact channel decomposition, ANY ambient). Each `Λ_{k,j;p,q}` is a genuine channel term: p coupling-factors and q self-factors of S contracted against k−j ambient-curvature factors (the p-vs-q split keeps the role semantics; the ambient *weights* it).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0249 · Gap-sensitivity of coupling coefficient** — κ ∝ exp(−γd), where a ±10 nm gap variation causes a 15–30% change in the coupling coefficient.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0251 · Gate semantics: seven required equalities** — A passing implementation must prove all of these: 1. got.K_G == expected.K_G 2. got.κ_c == expected.κ_c 3. got.κ_s == expected.κ_s 4. got.κ_int == expected.κ_int 5. got.K_G == got.κ_c + got.κ_s + got.κ_int 6. got.K_G == −det(H_b)/q² 7. det(H_b) == Δ_c + Δ_s + Δ_m Any mismatch is a hard failure. A warning is too soft. If this gate fails, the geometry-side spine remains fenced.
Tag: "hard failure"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-1033 · Gauge relation between graph-normalized defining functions** — F_D=-{1\over a}F_P+O(F_P^2), \qquad F_S=-{1\over b}F_P+O(F_P^2).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0255 · Gauge shift Delta kappa_c** — \[\boxed{\Delta\kappa_c={6(2uv+uw+3vw+w)\over49},}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0256 · Gauge shift Delta kappa_int** — \[\boxed{\Delta\kappa_{int}=-{24uv+12uw+3u+36vw+13v+8w\over49}.}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0257 · Gauge shift Delta kappa_s** — \[\boxed{\Delta\kappa_s={12uv+6uw+3u+18vw+13v+2w\over49},}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0261 · Gauge transport of gradient and Hessian** — fixes the gradient and shifts the Hessian by \[ \boxed{ \widetilde g=g, \qquad \widetilde H=H+ga^T+ag^T. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0262 · Gauge transport on the keystone** — A defining-function gauge $\widetilde F=\mu F$ with $\mu(p)=1$ and $a=\nabla\log\mu(p)$ fixes the gradient and shifts the Hessian by \[ \widetilde g=g,\qquad \widetilde H=H+ga^{\mathsf T}+ag^{\mathsf T}. \] Writing the gauge vector as $a=(u,v,w)$ on the keystone surface above, the channels transport by the exact rational laws \begin{align*} \kc(u,v,w)&=\tfrac1{49}\bigl(12uv+6uw+18vw+6w-1\bigr),\\ \ks(u,v,w)&=\tfrac1{49}\bigl(12uv+6uw+3u+18vw+13v+2w+1\bigr),\\ \kint(u,v,w)&=-\tfrac1{49}\bigl(24uv+12uw+3u+36vw+13v+8w+3\bigr), \end{align*} and for every rational gauge vector \[ \kc(u,v,w)+\ks(u,v,w)+\kint(u,v,w)=-\tfrac3{49}. \] The channel triple therefore moves inside the affine zero-sum plane $\Delta\kc+\Delta\ks+\Delta\kint=0$ while the Gaussian curvature is held fixed, concretely realising the kernel of the reduction $\Sigma$ (§6) and the gauge transport of §7. The pure coupling channel is pinned, $\kc=-\tfrac1{49}$, exactly on the locus \[ w(u+3v+1)+2uv=0, \] so channel pinning is a structural condition on the gauge, not an accident: a generic gauge moves every channel, a special gauge fixes a chosen one.
Tag: "[symbolic]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0265 · Gauge-null channel direction** — but the channel vector moves along (\kappa_c,\kappa_s,\kappa_{int})=\lambda(1,1,-2). This is the gauge-null channel direction.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0267 · Gauge-shifted Hessian for the keystone** — \[\widetilde H=\begin{pmatrix}2+6u&1+u+3v&2u+3w\\1+u+3v&2v&2v+w\\2u+3w&2v+w&2+4w\end{pmatrix}.\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0268 · Gauge/chart invariance constraint on channel triple** — So any chart or gauge change preserving the represented surface may move the channel triple, but only inside the affine plane \[ \boxed{ \kappa_c+\kappa_s+\kappa_{int}=K_G. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0270 · Gaussian curvature K_G of the constraint surface (bordered Hessian formula)** — K_G = det(BH) / |gradF|^4, where BH is the 4x4 bordered Hessian matrix: BH = | 0 F_D F_S F_P | / | F_D F_DD F_DS F_DP | / | F_S F_SD F_SS F_SP | / | F_P F_PD F_PS F_PP |, and |gradF|^2 = F_D^2 + F_S^2 + F_P^2 is the squared gradient magnitude. The subscripts denote partial derivatives of the coupling equation F with respect to the system variables. The Gaussian curvature K_G is parameterisation-independent by Gauss's Theorema Egregium: it depends only on the intrinsic geometry of the constraint surface, not on how the system variables are measured, scaled, or parameterised.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0271 · Gaussian curvature vanishes at a=2** — At a = 2: - K_G = (a−2)²/(3c²) = 0
Tag: "OBSERVATION (single surface)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-0272 · Gaussian curvature via bordered Hessian** — K_G = det(H*) / |∇F|⁴
Tag: "as described in the second parent application"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`

**U-1037 · General Euler contraction E_k formula** — More generally, \[ \mathcal E_k=-r^{\underline k}z \quad (k\ge 2). \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0276 · General mixed-discriminant form D_(p,q)** — The general mixed-discriminant form is: D_(p,q) = C(n−1,p) · Δ(Ŝ_c repeated p times, Ŝ_s repeated q times) p + q = n−1 where `Δ` is the symmetric mixed discriminant normalized by `Δ(M,…,M)=det(M)`.
Tag: "generalization to n > 3"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0277 · General quadratic mixed surface setup** — For the general quadratic surface F=ax^2+by^2+cz^2+2fxy+2exz+2dyz-C, write H_{11}=2a, \quad H_{22}=2b, \quad H_{33}=2c, \quad H_{12}=2f, \quad H_{13}=2e, \quad H_{23}=2d.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0280 · Generalization discipline: unaggregated interaction sum** — For `n=3`, there is one interaction channel, so `κ_int` is unambiguous. For `n>3`, there are multiple interaction orders. Do not collapse them prematurely. The honest generalization is: K = κ_c + κ_s + Σ interaction_(p,q) Only after the separated interaction orders pass exact gates may a convenience aggregate be exposed.
Tag: "honest generalization"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0281 · Generalization to n>3: mixed-discriminant sum** — For a hypersurface in `ℝⁿ`, the tangent shape operator has dimension `(n−1)×(n−1)`: Ŝ = Ŝ_c + Ŝ_s By multilinearity of determinant in the columns: K = det(Ŝ_c + Ŝ_s) = Σ_{k=0}^{n−1} D_k where `D_k` is the sum of determinants obtained by choosing `k` columns from `Ŝ_c` and the remaining `n−1−k` columns from `Ŝ_s`.
Tag: "generalization to n > 3"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0284 · Gradient Focusing metric K_G** — K_G = numerator / |g|⁴.
Tag: "HYPOTHESIS — Tier 3"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`

**U-0285 · Gradient invariance on the point** — \[\widetilde g=g,\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0288 · Gradients of Δ_c and Δ_s in phase coordinates** — \nabla_\nu\Delta_c=4\nu-2(\mathbf1\cdot\nu)\mathbf1, \qquad \nabla_w\Delta_s=w-(\mathbf1\cdot w)\mathbf1.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0289 · Gradients of Δ_m in phase coordinates** — \nabla_\nu\Delta_m=2w, \qquad \nabla_w\Delta_m=2\nu.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0290 · Graph-channel curvature formula (kappa_c, kappa_s, kappa_int)** — Q=1+\alpha^2+\beta^2, \boxed{ \kappa_c=-{M^2\over Q^2}, \qquad \kappa_s={LN\over Q^2}, \qquad \kappa_{int}=0, }
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0291 · Graph-channel formula** — For any local graph $z=h(x,y)$ with $\alpha=h_x,\ \beta=h_y$, $L=h_{xx},\ M=h_{xy},\ N=h_{yy}$ and $Q=1+\alpha^2+\beta^2$, \[ \kc=-\frac{M^2}{Q^2},\qquad \ks=\frac{LN}{Q^2},\qquad \kint=0,\qquad \KG=\frac{LN-M^2}{Q^2}. \] Every graph-normalised output chart therefore has zero graph-channel interaction; interaction reappears in non-graph implicit gauges or under gauge transport between graph sections (§7).
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0294 · H_c (coupling mean-curvature term)** — H_c = −g^T H_c g / (2|g|³)
Tag: "PROVEN — Tier 1 (independently audited)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`

**U-0295 · H_s (self mean-curvature term)** — H_s = (|g|² tr(H_s) − g^T H_s g) / (2|g|³)
Tag: "PROVEN — Tier 1 (independently audited)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`

**U-0296 · Hamerly et al. self-configuration error scaling law** — the residual matrix error after self-configuration scales as ε_c = (2/3)Nσ², where N is the mesh dimension and σ is the splitting ratio standard deviation. The fraction of achievable unitary transformations collapses exponentially as exp(−N³σ²/3). At σ = 5% (typical for broadband couplers), practical computation degrades beyond approximately N = 64.
Tag: "proved (Hamerly, Bandyopadhyay, and Englund, Nature Communications, 2022)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0297 · Harmonisation via Reparameterisation (power-law fit, quantile matching)** — If the direct comparison reveals significant mismatch: (a) Power-law reparameterisation: fit a power-law mapping delta_1 = a · delta_2^b between the two systems' parameterisation variables. The parameters (a, b) characterise the rate difference between the systems. (b) Optimal monotonic reparameterisation (quantile matching): for each normalised profile value v in [0, 1], find the parameterisation values delta_1 and delta_2 at which the respective profiles equal v. The resulting mapping delta_1(delta_2) is the optimal monotonic reparameterisation. Apply this mapping and recompute the residual.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0301 · Hessian gauge transport law** — \[\boxed{\widetilde H=H+ga^T+ag^T.}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-1049 · Hessian structure for explicit surfaces F = z − f(x,y)** — For any constraint of the form F(x,y,z) = z − f(x,y) = 0, the interaction curvature vanishes exactly. This is because the Hessian has the structure: H = | −f_xx −f_xy 0 | | −f_xy −f_yy 0 | | 0 0 0 | The zero third row/column makes the H_c·H_s cross-products vanish in the interaction formula. This means the windowed time-series decomposition (which fits P = f(D,S)) always gives a clean two-way split with no ambiguity.
Tag: "exact"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-1050 · Holonomy Taylor tower** — \Delta_{h,k}f = \sum_{i,j\ge 1}{h^ik^j\over i!j!}\partial_x^i\partial_y^jf.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0305 · Honest general statement: intrinsic = ambient + extrinsic** — Honest general statement: intrinsic curvature = ambient (input; exact-ℚ; irreducible by nonlinearity) + extrinsic (fully channelised — tensor §14.1, Lovelock scalars §14.2; exact-ℚ on even rungs §14.3).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0310 · I.4 A_c keystone anchor (THE GATE)** — On `F = D²+DS+P²−3` at `(1,1,1)`: `κ_c^(P,D,S) = (−25/196, −1/441, −1/49)`, `A_c = 42793/1555848`. Every downstream instrument is gated against this exact value. `[computer-verified]`. CALC-02/15a.
Tag: "[computer-verified]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0317 · Informal claim 1 — method for diagnosing faults** — A method for diagnosing faults in an engineered system, comprising: (a) acquiring sensor data from the system; (b) identifying a system triple comprising a Directive, a Substrate, and a Product from the sensor data; (c) computing a forward transposition and at least one inverse transposition of a coupling equation relating the three components; (d) evaluating closure of at least one physical invariant across the transposition frames; (e) determining the presence and category of a fault from the pattern and magnitude of any invariant discrepancy.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0318 · Informal Claim 10: cross-domain validation** — The method of claim 1, further comprising cross-domain validation by comparing the photonic constraint surface K_G profile against K_G profiles from unrelated physical systems using the cross-domain equivalence method, to confirm the diagnostic measures genuine constraint geometry.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0319 · Informal Claim 11: fault localization system** — A system for localizing splitting ratio faults in a photonic computing mesh, comprising: a photonic test interface configured to sequentially isolate individual MZIs; a computational processor configured to compute the Gaussian curvature of the coupled-mode constraint surface for each MZI; and a diagnostic output module configured to report faulty components and their inferred splitting ratio errors.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0320 · Informal Claim 12: continuous monitoring configuration** — The system of claim 11, configured for continuous monitoring during mesh operation, wherein the K_G diagnostic is periodically computed during maintenance windows to detect progressive splitting ratio drift.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0321 · Informal Claim 13: mesh reconfiguration integration** — The system of claim 11, integrated with mesh reconfiguration protocols, wherein detection of a component fault triggers re-routing of computational paths around the degraded component.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0322 · Informal Claim 1: fault localization method** — A method for localizing splitting ratio faults in individual Mach-Zehnder interferometers within a photonic computing mesh, comprising: (a) for each MZI in the mesh, computing the Gaussian curvature K_G of the coupled-mode theory constraint surface at the MZI's operating point; (b) comparing the computed K_G against a healthy baseline derived from the K_G = 0 symmetry condition at the design splitting ratio; (c) identifying an MZI as faulty when its K_G deviation from baseline exceeds a threshold determined by the measurement noise floor.
Tag: "informal claims - formal claims will be drafted for the complete application"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0324 · Informal Claim 2: bordered Hessian computation** — The method of claim 1, wherein the Gaussian curvature is computed via the bordered Hessian determinant of the coupled-mode constraint equation divided by the fourth power of the gradient magnitude.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0326 · Informal Claim 3: symmetry-derived healthy baseline** — The method of claim 1, wherein the healthy baseline is derived from a symmetry property of the MZI constraint equation: the vanishing of the derivative of the splitting function 4r(1−r) at r = 0.5, which renders K_G = 0 as the unique geometric signature of a perfect 50:50 beam splitter.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0328 · Informal Claim 4: exact invariance under output perturbation** — The method of claim 1, wherein the diagnostic is exactly invariant under perturbations of the measured output power due to the linear participation of the output variable in the constraint equation, such that imperfect isolation of adjacent MZIs during testing does not affect the computed K_G.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0329 · Informal claim 5 — electrical-system application** — The method of claim 1, applied to an electrical system wherein the Directive is voltage, the Substrate is impedance, and the Product is current, and the coupling equation is Ohm's law or a nonlinear device characteristic.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0330 · Informal Claim 5: isolation protocol** — The method of claim 1, further comprising an isolation protocol in which, for each MZI under test, all other MZIs in the mesh are set to a pass-through configuration while the test MZI operates at a diagnostic phase, and the cross-port power transfer is measured to determine the operating point for K_G computation.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0331 · Informal claim 6 — diagnostic system** — A system for diagnosing faults in an engineered system, comprising: a sensor input module; a computational processor configured to execute the method of claim 1; and a diagnostic output module.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0332 · Informal Claim 6: detection threshold tied to scaling law** — The method of claim 1, wherein the detection threshold corresponds to a splitting ratio error at which individual component errors begin to dominate the mesh error budget under a scaling law relating residual matrix error to mesh dimension and splitting ratio variance.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0333 · Informal claim 7 — continuous monitoring system** — The system of claim 6, configured for continuous monitoring and further comprising a trend analysis module that logs coupling kernel values over time to detect progressive system degradation.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0334 · Informal Claim 7: known-good-die screening application** — The method of claim 1, applied to screening photonic computing mesh components during manufacturing, wherein the K_G diagnostic is used to implement known-good-die selection by accepting components with K_G within the healthy baseline tolerance and rejecting components with K_G exceeding the fault threshold.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0335 · Informal claim 8 — computer-readable medium** — A computer-readable medium containing instructions that, when executed by a processor, cause the processor to perform the method of claim 1.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0336 · Informal Claim 8: general directional coupler fault types** — The method of claim 1, wherein the K_G diagnostic is applied to the general coupled-mode theory constraint surface F(κ, Δβ, R) = 0 to detect gap errors, cladding voids, thermal drift, and combined faults in directional couplers, each fault type producing a distinct K_G signature.
Tag: "informal claims"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0339 · Interaction curvature κ_int** — κ_int | Interaction curvature | (2g^T H_c H_s g − tr(H_s)(g^T H_c g)) / |g|⁴ | Cross-talk between coupling and self on the tangent plane
Tag: "exact"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-1058 · Investigation 1: Schwarzschild Limit (a → 0)** — ### Investigation 1: Schwarzschild Limit (a → 0) **Result:** Both prograde and retrograde Kerr branches coalesce smoothly to Schwarzschild values. Photon convergence (max |λ_pro − λ_Schw|): - a = 0.001: 3.0 - a = 0.01: 30.0 - a = 0.1: 288 ISCO convergence (max |λ_pro − λ_Schw|): - a = 0.001: 7.7 × 10⁴ - a = 0.01: 7.6 × 10⁵ - a = 0.1: 6.5 × 10⁶ All H_XX = −2.0000 at every spin value for both photon and ISCO, prograde and retrograde.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-1059 · Investigation 2: Extremal Limit (a → 1)** — ### Investigation 2: Extremal Limit (a → 1) **Result:** Cones survive with finite geometry. Position degenerates but eigenstructure doesn't. Photon orbit at a = 0.9999999 (ε = 10⁻⁷): - λ_min → 3.70, λ_max → 56.4 (finite limits, cone doesn't collapse) - r − r_h → 6.92 × 10⁻⁵ (position approaching horizon) - Aspect ratio → 3.90 ISCO at a = 0.9999999: - λ₁ → 1.35, λ₂ → 42.0, λ₃ → 465.3 (all finite) - r − r_h → 6.97 × 10⁻³ Power-law exponents (λ ~ (1−a)^α): λ_min: Photon α 0.155, ISCO α 0.177, same class YES. λ_max: Photon α 0.090, ISCO α 0.358, same class NO. |det J|: Photon α 0.596, ISCO α 0.983, same class NO. r − r_h: Photon α 0.547 ≈ 1/2, ISCO α 0.354 ≈ 1/3, same class NO. The r − r_h exponents recover known GR asymptotics: Photon: r_pro − r_h ~ (1−a)^(1/2) from the horizon formula (both go as √ε). ISCO: r_ISCO − r_h ~ (1−a)^(1/3) from the Bardeen formula (cube root in Z₁). The 1/2 vs 1/3 difference means photon orbits and ISCOs approach extremality in different universality classes. ISCO |det J| ~ (1−a)^0.983 ≈ (1−a)¹ — the triple-constraint Jacobian loses regularity at a rate almost exactly proportional to distance from extremality.
Tag: "numerical fits with R² ~ 0.99, not analytical derivations"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-1060 · Investigation 3: Null Eigenvector (Mass-Scaling)** — ### Investigation 3: Null Eigenvector (Mass-Scaling) **Result:** The null eigenvector at Schwarzschild has zero X-component and aligns with the mass-scaling direction. Photon null eigenvector at a = 0: [0.343, 0.891, −0.297, 0.000] in [r, u, a, X] - X-component = 0 (exactly, to machine precision) - The direction is tangent to the r = 3M, u = 3√3·M family parameterised by M ISCO null eigenvector at a = 0: [0.837, 0.008, 0.483, −0.256, 0.000] in [r, E, x, a, X] - X-component = 0 (exactly) - r/x ratio ≈ 0.837/0.483 ≈ 1.733 ≈ √3 (the ISCO radius ratio r = 6M, x ~ 2√3·M)
Tag: "exactly, to machine precision"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0349 · Investigation 4: Coupling Graph Transition** — ### Investigation 4: Coupling Graph Transition **Result:** The u-a edge activates when spin turns on. At a = 0 (Schwarzschild): H_{u-a} = 0.000000 → edge ABSENT (2/3 edges) At a = 0.01 (Kerr): H_{u-a} = 0.413290 → edge PRESENT (3/3 edges) This is explained by Corollary 3: the edge requires some Fᵢ to have gradient components in both u and a. At a = 0, the spin constraint F_spin = 2au − r²(3−r) has ∂F_spin/∂a = 2u but ∂F_null/∂a = 0, and the cross term in JᵀJ requires both constraints to contribute — which they only do when a ≠ 0.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-1061 · Investigation 5: Non-GR Confirmation (Rayleigh-Bénard)** — ### Investigation 5: Non-GR Confirmation (Rayleigh-Bénard) **Result:** Theorem holds outside general relativity. All 7 checks pass at Ta = 0: H_XX = −2: PASS. Rank = k+1 = 3: PASS. Nullity = 1: PASS. Signature (++−0): PASS. Gradient = 0: PASS. Pair J regular: PASS. Null axis alignment > 0.99: PASS (actual: 1.000000). Rotation sweep (Ta = 0 to 10000) table of Ra_c, k_c, Aspect, Rank, H_XX, Sig OK across Ta = 0, 10, 50, 100, 500, 1000, 5000, 10000, with H_XX = −2.0 and signature OK at every row. *Ta ≥ 1000: rank reports as 2 due to null eigenvalue (~10⁻⁸) crossing relative tolerance, but ratio to next eigenvalue is 10⁹:1. This is a finite-difference noise artefact, not a theorem violation. H_XX = −2 holds exactly everywhere.
Tag: "PASS"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-1064 · Isotropic surface exact AF saturation** — Verified (exact saturation) on isotropic surface: F = x₁² + x₂² + x₃² + a(x₁x₂ + x₂x₃ + x₃x₁) − 3 at (1,1,1): κ_c = a²/(3c²) where c = 2 + 2a κ_s = 4/(3c²) κ_int = −4a/(3c²) κ_int² = 16a²/(9c⁴) = 4 κ_c κ_s EXACTLY Δ_AF = 0 for all a The S₃ symmetry forces Ŝ_c and Ŝ_s into perfect eigenvector alignment — the AF equality condition.
Tag: "Verified (exact saturation)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md`

**U-1065 · Isotropic test surface F at (1,1,1)** — the isotropic surface F = x₁² + x₂² + x₃² + a(x₁x₂ + x₂x₃ + x₃x₁) − 3 at (1,1,1)
Tag: "OBSERVATION (single surface)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-0350 · Isotropy Ratio R** — The isotropy ratio R is computed from the unit normal vector n = gradF / |gradF| as: R = 1 - min(n_i^2) / max(n_i^2), where n_i are the components of the unit normal vector. The isotropy ratio measures how symmetrically the three system components participate in the coupling at the operating point: - R near zero indicates all three components participate equally (symmetric coupling); - R near one indicates one component is effectively decoupled from the other two (asymmetric coupling, indicating a "linear passenger" that enters the coupling equation linearly while the other two enter nonlinearly).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0355 · K_G at (1,1,1) for monomial hypersurface** — At (1,1,1), this reduces to q=a^2+b^2+c^2, K_G=\frac{abc(a+b+c)}{(a^2+b^2+c^2)^2}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0356 · K_G closed form / three-term curvature decomposition (CALC-01)** — kappa_c (t^2) = -1/49; kappa_int (t*u) = -3/49; kappa_s (u^2) = +1/49; K_G = kappa_c + kappa_int + kappa_s = -3/49
Tag: "computer-verified"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0357 · K_G for additive Fermat-type surface** — With g_x=Aa x^{a-1},\quad H_{xx}=Aa(a-1)x^{a-2}, and analogously for y,z, K_G= \frac{ g_x^2H_{yy}H_{zz} +g_y^2H_{xx}H_{zz} +g_z^2H_{xx}H_{yy} }{(g_x^2+g_y^2+g_z^2)^2}. This includes spheres, ellipsoids in implicit diagonal form, paraboloids, and rational superquadrics whenever the evaluated powers stay in the exact account class.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0359 · K_G total for monomial hypersurface** — K_G= \frac{abc(a+b+c)}{x^2y^2z^2q^2}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0360 · K_{0,3} via Newton identities** — K_{0,3}=\frac{b_1^3-3b_1b_2+2b_3}{6}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0361 · K_{1,2} via Newton identities** — K_{1,2}=\frac{a_1b_1^2-a_1b_2-2b_1c+2e}{2}
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0362 · K_{2,1} via Newton identities** — K_{2,1}=\frac{a_1^2b_1-2a_1c-b_1a_2+2d}{2}
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0363 · K_{3,0} via Newton identities** — K_{3,0}=\frac{a_1^3-3a_1a_2+2a_3}{6}
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0364 · K_{GK;p,q} channel pieces** — K_{GK;p,q}=\frac{[t^pu^q]\mathcal K(t,u)}{q^{(n+1)/2}}, \qquad p+q=n-1.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0365 · kappa_c in terms of Delta_c** — Since \[\kappa_c=-{\Delta_c\over |g|^4},\] this gives the exact gauge law for \(\kappa_c\).
Tag: "exact gauge law"
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0375 · Keystone base coupling vector** — For the keystone, \[H_{12}=1,\qquad H_{13}=H_{23}=0,\] so the base coupling vector is \[\nu=(0,0,2).\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0376 · Keystone calculation, fully worked** — Take F = x₁² + x₁x₂ + x₃² − 3, p = (1,1,1). Then g = ∇F(p) = (2x₁+x₂, x₁, 2x₃)|(1,1,1) = (3,1,2); q = g·g = 3²+1²+2² = 14; q² = 196. H = [[2,1,0],[1,0,0],[0,0,2]], so H₁₁=2, H₂₂=0, H₃₃=2, H₁₂=1, H₁₃=0, H₂₃=0. Coupling channel: Δ_c = g₃²H₁₂² = 2²·1² = 4, κ_c = −Δ_c/q² = −4/196 = −1/49. Self channel: Δ_s = −(g₂²H₁₁H₃₃) = −(1²·2·2) = −4, κ_s = −Δ_s/q² = +4/196 = +1/49. Interaction channel: Δ_m = 2(g₁g₂H₁₂H₃₃) = 2(3·1·1·2) = 12, κ_int = −Δ_m/q² = −12/196 = −3/49. Total: K_G = κ_c+κ_s+κ_int = −1/49+1/49−3/49 = −3/49. The cancellation is the whole theorem-dragon in miniature. A single-channel or non-negative scalar cannot see it.
Tag: "fully worked"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0377 · Keystone channel ratios** — For the keystone, (R_c,R_s,R_{int})=\left(\frac13,-\frac13,1\right). That is the cleanest diagnostic statement of the regime: the interaction channel contributes 100% of the final curvature after pure coupling and pure self cancel each other exactly.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0378 · Keystone discriminator preview** — F = x₁² + x₁x₂ + x₃² − 3, p = (1,1,1) κ_c = −1/49 κ_s = +1/49 κ_int = −3/49 K_G = −3/49 Here `κ_c` and `κ_s` cancel exactly. The surviving curvature is interaction curvature.
Tag: "Reference specification for an eval-tier native build first; substrate promotion remains fenced"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0379 · Keystone example: \(F=x_1^2+x_1x_2+x_3^2-3\) at (1,1,1)** — For the keystone \[ F=x_1^2+x_1x_2+x_3^2-3 \quad\text{at}\quad(1,1,1), \] this gives the canonical base representative \[ \boxed{ (\kappa_c,\kappa_s,\kappa_{int}) = \left(-\frac1{49},\frac1{49},-\frac3{49}\right), \qquad K_G=-\frac3{49}. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0380 · Keystone example: coupling-edge pinning by gauge choice** — For the keystone, the only active coupling edge is \(H_{12}=1\). Therefore the \(e_1\) and \(e_2\) gauges preserve \(\kappa_c\), while the \(e_3\) gauge moves it.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0381 · Keystone gradient and Hessian at the point** — \[g=(3,1,2),\] \[H=\begin{pmatrix}2&1&0\\1&0&0\\0&0&2\end{pmatrix},\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0382 · Keystone in phase-space form** — For F=x_1^2+x_1x_2+x_3^2-3 \quad\text{at}\quad (1,1,1), we have g=(3,1,2),\qquad q=14, \nu=(0,0,2), \qquad w=(4/3,0,3). Thus \Delta_c=4, \qquad \Delta_s=-4, \qquad \Delta_m=12. Therefore \kappa_c=-1/49, \qquad \kappa_s=+1/49, \qquad \kappa_{int}=-3/49, \qquad K_G=-3/49. The keystone is not merely a signed-curvature example. It is an exact cancellation of the Lorentzian coupling and self quadratic forms, leaving only the bilinear interaction pairing.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0383 · Keystone instance matches the single-edge lemma** — For the keystone, \((i,j,k)=(1,2,3)\), \(g=(3,1,2)\), \(h=1\), and \(|g|^4=196\), so \[\delta\kappa_c={4t\cdot3\cdot1\cdot2\over196}={6t\over49},\] matching the exact keystone law.
Tag: "exact keystone law"
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0384 · Keystone surface and evaluation point** — \[K_G=\kappa_c+\kappa_s+\kappa_{int}\] for the keystone surface \[F=x_1^2+x_1x_2+x_3^2-3\] at \((1,1,1)\)
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0385 · Keystone surface channel decomposition** — Keystone `F = x₁² + x₁x₂ + x₃² − 3` at `(1,1,1)`: (κ_c, κ_s, κ_int) = (−1/49, 1/49, −3/49), K_G = −3/49. [MEASURED]
Tag: "[MEASURED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-1100 · Lifted Compatibility Hypersurface** — **Lifted Compatibility Hypersurface:** Define F_joint(x₁, ..., xₙ, X) = Σᵢ Fᵢ(x)² − X². The zero set M = {(x, X) : F_joint = 0} is a codimension-1 object in Rⁿ⁺¹. X measures total residual mismatch: X² = Σ Fᵢ². Compatibility points are where X = 0.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-1102 · Local graph jets and induced (g,H)** — z=h(x,y), with first jet \alpha=h_x, \qquad\beta=h_y, and second jet L=h_{xx}, \qquad M=h_{xy}, \qquad N=h_{yy}, the graph defining function is F=z-h(x,y). Then g=(-\alpha,-\beta,1), \qquad H=\begin{pmatrix}-L&-M&0\\-M&-N&0\\0&0&0\end{pmatrix}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-1110 · Master Classification Table** — | System | k | Dim | Signature | H_XX | Rank | Aspect | Edges | Domain | |--------|---|-----|-----------|------|------|--------|-------|--------| | Schwarzschild ISCO | 2→3 | 5D | +++−0 | −2 | 4 | 565 | 3/3 | GR | | Schwarzschild photon | 2 | 4D | ++−0 | −2 | 3 | 2.9 | 2/3 | GR | | Morris-Thorne throat | 2 | 4D | ++−0 | −2 | 3 | 3.8 | 3/3 | GR | | Kerr photon pro (a=0.9) | 2 | 4D | ++−0 | −2 | 3 | 2.4 | 3/3 | GR | | Kerr photon ret (a=0.9) | 2 | 4D | ++−0 | −2 | 3 | 3.6 | 3/3 | GR | | Kerr ISCO pro (a=0.9) | 3 | 5D | +++−0 | −2 | 4 | 51.7 | 6/6 | GR | | Kerr ISCO ret (a=0.9) | 3 | 5D | +++−0 | −2 | 4 | 2139 | 6/6 | GR | | **Rayleigh-Bénard (Ta=0)** | **2** | **4D** | **++−0** | **−2** | **3** | **176.5** | **2/3** | **Fluid** | Total verification: 327 points across 4 physics domains (3 spacetimes + 1 Navier-Stokes), zero exceptions to the theorem. Breakdown: 7 single-spin classifications + 312 spin-sweep points (78 per branch × 2 branches × 2 orbit types) + 8 rotation-sweep points = 327.
Tag: "zero exceptions to the theorem"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0410 · Mean curvature H of the constraint surface** — H = (|gradF|^2 · trace(H_F) - gradF^T · H_F · gradF) / (2 · |gradF|^3), where H_F is the 3x3 Hessian matrix of second partial derivatives of F.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0411 · Method 2: Recursive Self-Audit (Closure Diagnostic) procedure** — The recursive self-audit comprises: Level 0: Compute the primary diagnostic (K_G, H, R, and profile characteristics) on the original constraint surface. Level n (n greater than or equal to 1): Identify three quantities from the Level n-1 outputs as a new triple. Construct the constraint relating these three quantities. Compute K_G on this meta-constraint surface. This produces the Level n diagnostic value. Termination: The recursion terminates when |K_G^n - K_G^(n-1)| falls below a specified tolerance, indicating no new non-trivial geometric content is being extracted.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0413 · Method 4: Cross-Domain Equivalence Detection — Profile Extraction** — Two systems with different physical implementations may share the same underlying coupling geometry. The cross-domain equivalence method detects such shared structure by comparing the geometric profiles of the two systems' constraint surfaces. For each system, compute the K_G profile as a function of a common parameterisation variable (for example, distance from a critical point, operating condition, or normalised input level). Normalise each profile to the range [0, 1] by dividing by the maximum value.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0415 · Minimal exact-ℚ reference implementation (kg_three_channel_from_gH)** — from fractions import Fraction as Q def kg_three_channel_from_gH(g, H): """Exact three-channel signed Gaussian curvature for n=3....""" g1, g2, g3 = map(Q, g) H11 = Q(H[0][0]); H22 = Q(H[1][1]); H33 = Q(H[2][2]) H12 = Q(H[0][1]); H13 = Q(H[0][2]); H23 = Q(H[1][2]) q = g1*g1 + g2*g2 + g3*g3 if q == 0: raise ValueError("singular stratum: gradient is zero, K_G undefined") den = q*q delta_c = (g1*g1*H23*H23 + g2*g2*H13*H13 + g3*g3*H12*H12 - 2*g1*g2*H13*H23 - 2*g1*g3*H12*H23 - 2*g2*g3*H12*H13) delta_s = -(g1*g1*H22*H33 + g2*g2*H11*H33 + g3*g3*H11*H22) delta_m = 2*(g1*g2*H12*H33 + g1*g3*H13*H22 + g2*g3*H11*H23) kappa_c = -delta_c / den kappa_s = -delta_s / den kappa_int = -delta_m / den K_G = kappa_c + kappa_s + kappa_int bordered_det = delta_c + delta_s + delta_m assert K_G == -bordered_det / den return {"K_G": K_G, "kappa_c": kappa_c, "kappa_s": kappa_s, "kappa_int": kappa_int, "delta_c": delta_c, "delta_s": delta_s, "delta_m": delta_m, "bordered_det": bordered_det, "q": q}
Tag: "minimal exact-ℚ reference implementation"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0419 · Monomial hypersurface F=x^a y^b z^c-1** — Consider F=x^a y^b z^c-1 at a regular point on the surface, with positive integer exponents and nonzero coordinates. On F=0, define q=\left(\frac{a}{x}\right)^2+ \left(\frac{b}{y}\right)^2+ \left(\frac{c}{z}\right)^2.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0420 · MR-1d (Translation)** — MR-1d (Translation): 2 surfaces, all components individually preserved. PASS.
Tag: "PASS"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

**U-0421 · MR-2d (Rotation)** — MR-2d (Rotation): 1 surface, components redistributed, sum preserved. OE-5 CONFIRMED.
Tag: "OE-5 CONFIRMED"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

**U-0422 · MR-3d (Scaling)** — MR-3d (Scaling): 3 surfaces, all components scale by 1/λ², all ratios preserved. PASS.
Tag: "PASS"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

**U-0423 · Multi-domain (domain-independent module) embodiment** — In a further embodiment, the system is configured for multiple engineering domains (electrical, mechanical, chemical, industrial) by providing domain-specific implementations of the coupling operation ⊕ and its inverses, while the transposition engine, invariant evaluation, coupling kernel computation, and fault classification modules remain domain-independent.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0424 · Multilinear monomial case a=b=c=1** — The multilinear case a=b=c=1 gives K_G=1/3, \qquad \kappa_c=1/3, \qquad \kappa_s=0, \qquad \kappa_{int}=0.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-1112 · MZI constraint equation** — F(r, θ, T) = T − 4r(1−r) · sin²(θ/2) = 0
Tag: "n/a (definitional)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`

**U-0426 · n > 3 counterexample to naive edge-count/curvature correspondence** — At n > 3, graph topology inverts: the 4-ring has 4 edges but K = 0; the disconnected pair x₁x₂ + x₃x₄ has 2 edges but K ≠ 0
Tag: "PROVEN"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`

**U-0427 · n-variable floor and diagnostic channel count** — For an n-variable system: n−1 floors total, n(n+1)/2 − 1 total diagnostic channels.
Tag: "Derived"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

**U-0429 · n=3 explicit-surface curvature decomposition (F = z − f(x,y))** — κ_c = −f_xy² / (1 + f_x² + f_y²)² κ_s = f_xx · f_yy / (1 + f_x² + f_y²)² κ_int = 0 (exact, by structure) K_G = κ_c + κ_s
Tag: "PROVEN — Tier 1"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`

**U-0430 · n=3 specialisation (flat case)** — K_G = κ_c + κ_s + κ_int, ker Σ = {(a,b,c) : a+b+c = 0}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0431 · n=3 specialization of K_GK channels** — For n=3, this gives K_{GK;2,0}=\kappa_c, \qquad K_{GK;1,1}=\kappa_{int}, \qquad K_{GK;0,2}=\kappa_s.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0438 · n=4 four-piece K_GK decomposition** — For n=4, this gives four pieces: K_{GK}=K_{3,0}+K_{2,1}+K_{1,2}+K_{0,3}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0439 · n=4 four-term case** — For `n=4`, there are four terms: (3,0) κ_c (2,1) interaction (1,2) interaction (0,3) κ_s
Tag: "generalization to n > 3"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0445 · Negative tests M1-M10** — The test suite should include mutations proving that these fail: M1. Replace signed K_G with a non-negative square/proxy. M2. Return K_G without returning κ_c, κ_s, κ_int. M3. Use the naive mirrored κ_s formula. M4. Drop Δ_m. M5. Flip the bordered-Hessian sign. M6. Treat rank(H_s) > 0 as implying κ_s ≠ 0. M7. Treat H_c = 0 / H_s = 0 cases as generic rather than pure-case reductions. M8. Allow float tolerance to mask a rational mismatch. M9. Compute g,H by hand in the real path rather than through typed differentiation primitives. M10. Promote eval-tier success directly to substrate without provenance review. The keystone row should kill M1, M2, M4, and M5. The cone row should kill M6. A deliberately chosen self-curved surface should kill M3.
Tag: "must fail"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0447 · Nonlinear (diode) instantiation of the coupling** — In nonlinear systems (e.g., semiconductor junctions), the coupling takes the form of the device characteristic equation (e.g., I = I_0(e^{V/V_T} - 1) for a diode).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0449 · Nonlinearity parameter κ** — The nonlinearity parameter (κ): Computed as the deviation of the measured coupling from its linearised approximation: κ = ‖⊕ − ⊕_lin‖, where ⊕_lin is the best linear approximation to the coupling at the measured operating point.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0451 · Normalized channel curvatures and canonical elementary curvature invariant** — κ_{r;p,q} = κ̂_{r;p,q} / q^{(r+2)/2} σ_r = Σ_{p+q=r} κ_{r;p,q} = Ĉ_r(1,1) / q^{(r+2)/2}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0455 · Numerical Verification (Canonical Surface)** — F = x₁² + x₁x₂ + x₃² − 3 at (1,1,1): H_c = −3/(14√14) ≈ −0.0572703 H_s = 15/(14√14) ≈ 0.2863513 H_c + H_s = 6/(7√14) ≈ 0.2290811 = H ✓
Tag: "Independent verification: mpmath confirmed exact value of 6/(7√14) = 0.229081064496363758..."
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`

**U-0456 · Numerical verification of exact invariance under residual coupling** — Numerical verification confirms this: with residual coupling of 0.25% from a neighbouring MZI with 0.1 rad phase offset, the K_G perturbation is 1.3 × 10⁻¹³ — thirteen orders of magnitude below any detection threshold.
Tag: "numerical verification confirms"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0458 · Off-diagonal Hessian gauge shift** — Under gauge \(a=(a_1,a_2,a_3)\), the off-diagonal Hessian entries shift by \[H'_{ij}=H_{ij}+g_i a_j+a_i g_j.\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0461 · Operating Envelope Constraint OE-5** — Filed as Operating Envelope Constraint OE-5 (note: this OE-5 is distinct from the decomposition coordinate-dependence OE-5). Every regression-fitted constraint surface in the existing TEP/CMAPSS pipelines is a Monge patch and cannot access the regime where both κ_c > 0 and κ_s > 0. Physics-derived implicit constraint equations are required for full hierarchy diagnostics including any AF-related monitoring.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-0462 · Opposite-vertex gauge shift of Delta_c** — A pure gauge along the opposite vertex \(e_k\) generally changes \(\kappa_c\) linearly: \[\boxed{\delta\Delta_c=-4t\,g_i g_j g_k h,}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0463 · Opposite-vertex gauge shift of kappa_c** — and therefore \[\boxed{\delta\kappa_c={4t\,g_i g_j g_k h\over |g|^4}.}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-1150 · P = I²R has zero self-curvature** — The P = I²R result is notable: despite the I² quadratic term, self-curvature is exactly zero. A single diagonal Hessian entry cancels in the shape operator projection. The curvature is entirely from the I·R coupling cross-derivative.
Tag: "notable / footnote result"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0842 · P = I²R zero self-curvature (theoretical discovery restatement)** — Despite containing the quadratic term I², the constraint P − I²R = 0 has κ_s = 0 exactly. The self-curvature formula involves differences that cancel when there is only one non-zero diagonal Hessian entry. The I² nonlinearity produces no constraint surface curvature on its own — it requires the coupling to R to generate curvature. This validates Theorem 2's claim that the decomposition captures geometric, not algebraic, structure.
Tag: "validates Theorem 2's claim"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0469 · P_1 power trace** — P_1=t\operatorname{tr}A+u\operatorname{tr}B.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0470 · P_2 power trace** — P_2=t^2\operatorname{tr}A^2+2tu\operatorname{tr}(AB)+u^2\operatorname{tr}B^2.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0471 · P_3 power trace** — P_3=t^3\operatorname{tr}A^3 +3t^2u\operatorname{tr}(A^2B) +3tu^2\operatorname{tr}(AB^2) +u^3\operatorname{tr}B^3.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0472 · P_4 power trace** — P_4={}t^4\operatorname{tr}A^4 +4t^3u\operatorname{tr}(A^3B) +4tu^3\operatorname{tr}(AB^3) +u^4\operatorname{tr}B^4 +4t^2u^2\operatorname{tr}(A^2B^2) +2t^2u^2\operatorname{tr}(ABAB).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0760 · Parity law / exact number tower** — Parity law / exact number tower | PROVEN | 0 | Modest as standalone novelty (a normalization fact); load-bearing as enabler — certificates over ℚ, and the derived defence to the isometric-bending attack. | L0 (A-003), L3 adversarial stage
Tag: "PROVEN"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-0512 · Perfect coupling-self balance at a=2** — κ_c = κ_s = 4/(3c²) — perfect coupling-self balance
Tag: "OBSERVATION (single surface)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-0513 · Pinning surface equation (expanded)** — \[\boxed{2uv+uw+3vw+w=0.}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0514 · Pinning surface equation (factored)** — \[\boxed{w(u+3v+1)+2uv=0.}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-1162 · Polynomial factorization of F at a=2** — Polynomial factors: F = (x₁ + x₂ + x₃)² − 3
Tag: "OBSERVATION (single surface)"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-0524 · Promotion checklist** — The geometry-side fence can only be reconsidered after all are true: [ ] Exact monomial n=3 implementation exists in eval tier. [ ] Gradient/Hessian are produced by typed primitives, not hand-supplied in the native path. [ ] Retrodiction gate passes exactly in ℚ. [ ] Independent bordered-Hessian determinant cross-check passes. [ ] Shape-operator closed forms match monomial forms on randomized exact rational cases. [ ] Negative tests fail the known bad substitutes. [ ] Singular strata refuse loudly. [ ] Basis-dependence caveat is present in docs. [ ] HR138 is relabelled as κ_c-special-case evidence. [ ] Theorem 8.1 is not frozen until the full three-channel gate passes. [ ] Substrate promotion is separately signed off. The shorter strategic sentence: The native geometry object is not a scalar upgrade; it is a provenance-bearing, signed, exact-ℚ, three-channel observable whose keystone proof is the −3/49 interaction regime.
Tag: "reconsidered after all are true"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0536 · Provenance obligations checklist** — A native V4/Cella computation must record: surface expression/source point V4 primitive used for gradient V4 primitive used for Hessian Hessian split operation bordered determinant operation channel determinant components final additivity check exact-ℚ equality checks trace/provenance id The result is `substrate_derived` only if the observable can be traced through these primitives. A mathematically correct formula pasted into the repo is still merely a named-equation fallback if the provenance chain is absent.
Tag: "substrate_derived only if traceable"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0546 · QSqrt exact carrier for the radical (odd) sector** — `QSqrt` is implemented and gate-certified (14/14 ×2), so odd-order invariants are now exactly computable in the engine for the first time.
Tag: "gate-certified"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1182 · QSqrt odd-sector engine implementation** — LEADS says `QSqrt` is now implemented and gate-certified, so odd-order invariants are exactly computable in the engine.
Tag: "implemented and gate-certified"
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0550 · Rational sheet for w on the pinning surface** — When \(u+3v+1\neq0\), this gives the rational sheet \[\boxed{w=-{2uv\over u+3v+1}.}\]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0558 · Reference implementation (channel_density / sigma_numerator / channel_vector / gauge_H)** — def channel_density(g, H, r, t, u): ... def q_of(g): return sum(x*x for x in g) def sigma_numerator(g,H,r): return channel_density(g, H, r, Q(1), Q(1)) # σ_r = this / q^((r+2)/2) def channel_vector(g,H,r): ... a = solve(V, y); return {(p, r-p): a[p] for p in range(r+1)} def gauge_H(g,H,a): return [[H[i][j]+g[i]*a[j]+a[i]*g[j] for j in range(len(g))] for i in range(len(g))] (`det`, `solve`, `PHP`, `e2` are in the harness.) The channel vector is recovered exactly by solving a Vandermonde system on the homogeneous-degree-r polynomial — works for any `n, r`.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-1190 · Reference-gradient normalisation** — Reference-gradient normalisation (Section 10.2 of the paper) is also implemented: store the median gradient from baseline data and use it as a fixed denominator for all subsequent windows. This isolates structural coupling changes from operating-point drift.
Tag: "implemented"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0559 · Reference-gradient normalisation improvement** — K_G KS statistic without ref-gradient 0.231, with ref-gradient 0.410, improvement +78%. κ_c KS statistic 0.250 → 0.451, +80%. κ_s KS statistic 0.588 → 0.553 (already strong). Ratio KS statistic 0.574 → 0.574 (unchanged — invariant). The reference-gradient approach removes operating-point drift from the curvature measurement, making structural changes more visible. The ratio is already gradient-scaling invariant by construction, confirming the theoretical prediction.
Tag: "confirming the theoretical prediction"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0572 · Retrodiction cases from Lorentzian coupling classification** — This explains several retrodiction cases immediately: open chain: nonzero coupling but lightlike \nu, hence \kappa_c=0; closed triangle: timelike \nu, hence positive \kappa_c; saddle: spacelike \nu, hence negative \kappa_c.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0573 · Retrodiction table for four observed gauges** — | gauge \(a=(u,v,w)\) | \(K_G\) | \((\kappa_c,\kappa_s,\kappa_{int})\) | |---|---:|---:| | \((1,0,0)\) | \(-3/49\) | \((-1/49,4/49,-6/49)\) | | \((0,1,0)\) | \(-3/49\) | \((-1/49,2/7,-16/49)\) | | \((1,-2,3)\) | \(-3/49\) | \((-97/49,-130/49,32/7)\) | | \((-1/2,5,1)\) | \(-3/49\) | \((62/49,247/98,-377/98)\) | All four are direct evaluations of the transport law above.
Tag: "exact retrodiction"
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0598 · Self-channel curvature kappa_s,D/S/P via R** — \boxed{ \kappa_{s,D}={AR\over a^2q_0^2}, \qquad \kappa_{s,S}={CR\over b^2q_0^2}, \qquad \kappa_{s,P}={AC\over q_0^2}. }
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0602 · Shape operator and its channel split** — n = g/|g| P = I − nnᵀ = I − ggᵀ/q `P` projects onto the tangent plane. The implicit-surface shape operator, restricted to the tangent plane, is: Ŝ = −(1/|g|) P H P Split it by the same Hessian split: Ŝ_c = −(1/|g|) P H_c P Ŝ_s = −(1/|g|) P H_s P Ŝ = Ŝ_c + Ŝ_s
Tag: "shape-operator equivalence"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0606 · Signed Gaussian curvature via bordered Hessian** — For a regular implicit surface in `ℝ³`, the signed Gaussian curvature is: K_G = − det(H_b) / q²
Tag: "signed scalar reference"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0608 · Single-axis gauge shift of \(\kappa_c\)** — For a pure single-axis gauge \(a=te_i\), with \(\{i,j,k\}=\{1,2,3\}\), \[ \boxed{ \delta\kappa_c(te_i) = \frac{4t\,g_1g_2g_3H_{jk}}{q^2}. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0615 · Space-form collapse of the Lovelock tower** — **In a space form** `R̄ᵀ = c·(g∧g)` the weighting degenerates to a scalar and the channels collapse to pure σ-channels: L_k^Σ = C(m,2k)(2k)! Σ_{j=0}^k C(k,j) c^{k−j} σ_{2j}(S)/C(m,2j), σ_{2j} = Σ_{p+q=2j} κ_{2j;p,q}. k=1: `Scal_Σ = m(m−1)c + 2σ₂`. k=2: `L₂ = m(m−1)(m−2)(m−3)c² + 4(m−2)(m−3)c·σ₂ + 24σ₄`. Flat (c=0): `L_k^Σ = (2k)!·σ_{2k}`.
Tag: "[k=1,2 coefficients checked by hand against the contracted Gauss equation; σ₄ channelisation MEASURED on Σ⁴⊂ℝ⁵, exact-ℚ — check A3]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0628 · Symmetric MZI constraint equation and K_G formula** — F(r, θ, T) = T − 4r(1−r) · sin²(θ/2) = 0, where θ is the differential phase and T is the cross-port power transfer. The Gaussian curvature K_G is computed from the bordered Hessian of F as described in the second parent application (AU 2026902926, Method 1, Section 4.2.2): K_G = det(H*) / |∇F|⁴
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0631 · System embodiment (diagnostic system architecture)** — (a) Sensor input module: One or more sensors measuring the physical quantities corresponding to the Directive, Substrate, and Product of the system under diagnosis ... (b) Computational processor: A digital processor (microcontroller, DSP, FPGA, or general-purpose computer) programmed to execute Steps 2 through 9 of the method described above ... (c) Diagnostic output module: A display, data logging system, alarm system, or communication interface that presents the diagnostic results ... (d) Software module: Software executing the diagnostic algorithm, comprising: a triple definition module ...; a coupling computation module that implements ⊕ and its inverse operations ⊖_D and ⊖_S ...; a transposition engine that computes all three transpositions from sensor data; an invariant evaluation module ...; a coupling kernel computation module that computes K_spec, K_hol, and κ ...; a fault classification module ...
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0632 · System Embodiment (four modules)** — The methods of the invention may be implemented as extensions to the diagnostic system described in the parent application, comprising: (a) An intrinsic geometry module that computes K_G, H, and R from the coupling equation and sensor data, using the bordered Hessian computation described in Method 1. (b) A recursive audit module that applies the diagnostic to its own outputs, iterating until convergence and producing the closure tuple, as described in Method 2. (c) A centrifuge module that systematically tests all role assignments and outputs the natural coupling, degeneracy pattern, and complexity class, as described in Method 3. (d) A cross-domain comparison module that compares K_G profiles of two or more systems, performs harmonisation via quantile matching, and classifies system pairs as geometrically identical, parametrically different, or structurally different, as described in Method 4. These modules may operate independently or in combination with the diagnostic method of the parent application. The intrinsic geometry module (a) may be used as a standalone diagnostic without requiring the transposition engine or invariant closure evaluation of the parent application.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0633 · System embodiment: photonic fault-localization diagnostic system** — (a) A photonic constraint module that encodes the coupled-mode theory constraint equation F(κ, Δβ, R) = 0 and the MZI constraint equation F(r, θ, T) = 0, computes their partial derivatives analytically, and evaluates the bordered Hessian at measured operating points. (b) A mesh localization module that implements the isolation protocol, sequentially testing each MZI in a cascaded mesh and computing K_G for each component. (c) A fault classification module that compares each component's K_G against the healthy baseline, flags deviations exceeding a noise-floor-derived threshold, and reports the inferred splitting ratio error via the parabolic calibration curve. (d) A screening integration module that interfaces with wafer-level test equipment to provide known-good-die screening based on per-component K_G signatures, outputting accept/reject decisions and per-component quality scores for each mesh on a wafer. (e) A cross-domain validation module that confirms the diagnostic is measuring genuine constraint geometry by comparing photonic K_G profiles against profiles from unrelated physical systems, using the cross-domain equivalence method of the second parent application.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0635 · Tangent-plane two-eigenvalue product formula (det₂)** — On a two-dimensional tangent plane, use: det₂(M) = 1/2( tr(M)² − tr(M²) ) where `det₂` means the product of the two nonzero tangent-plane eigenvalues.
Tag: "shape-operator equivalence"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-1728 · The Gaussian three-channel theorem** — For a regular implicit surface in $\R^3$, \[ \KG=\kc+\kint+\ks. \] For a graph $z=h(x,y)$, with $Q_0=1+h_x^2+h_y^2$, \[ \kc=-\frac{h_{xy}^2}{Q_0^2},\qquad \ks=\frac{h_{xx}h_{yy}}{Q_0^2},\qquad \kint=0. \] Thus the three active output-chart graph records lie on the one-dimensional slice \[ \kint=0,\qquad \kc+\ks=\KG \] inside the two-dimensional affine account plane over $\KG$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0640 · The keystone: interaction-only curvature** — Consider the implicit relation \[ F=x_1^2+x_1x_2+x_3^2-3\qquad\text{at}\qquad p=(1,1,1). \] Then $g=(3,1,2)$, $q=14$, and \[ H=\begin{pmatrix}2&1&0\\1&0&0\\0&0&2\end{pmatrix}. \] The channel-density polynomial of §6 gives \[ \kc=-\tfrac1{49},\qquad \ks=\tfrac1{49},\qquad \kint=-\tfrac3{49}, \qquad\text{so}\qquad \KG=\kc+\kint+\ks=-\tfrac3{49}. \] The coupling and self channels cancel exactly and the surviving curvature is interaction curvature. Any non-negative scalar proxy, or any single-channel account that omits $\kint$, cannot represent this object; the keystone is the discriminating witness that the three-channel decomposition is not reducible to a single number. (Channels confirmed in exact arithmetic against the direct Gauss--Kronecker value $\KG=-3/49$.)
Tag: "[symbolic]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0642 · The Lloyd Framework (constraint-surface diagnostic)** — The Lloyd Framework models any system governed by a constraint equation F(x₁, ..., xₙ) = 0 as an implicit hypersurface in variable space. The Gaussian curvature K_G (for n = 3) or Gauss-Kronecker curvature K (for general n) of this surface provides a coordinate-independent measure of the coupling geometry. Monitoring K over time detects coupling changes — including changes invisible to conventional single-channel or linear multivariate diagnostics.
Tag: "validated, verified by independent computational systems"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-1247 · The Solution — variable elimination via implicit function theorem** — Eliminate the variable with the largest gradient component using the implicit function theorem to obtain an explicit surface z = f(x, y). Compute curvature from the explicit formula.
Tag: "PROPOSED, NOT YET VALIDATED — Tier 2"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-0657 · Three-variable Gaussian case: channel triple \(C_2\) and \(K_G\)** — For \(n=3\), \(r=2\), the theorem reduces to \[ C_2=(\kappa_c,\kappa_{int},\kappa_s), \] with \[ \boxed{ K_G=\kappa_c+\kappa_s+\kappa_{int}. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0658 · Three-variable Gaussian decomposition $\KG=\kc+\kint+\ks$** — For $n=3$, $r=2$ the sum has three terms; writing $\kc=\kappa_{2;2,0}$ (the $t^2$, pure-coupling term), $\kint=\kappa_{2;1,1}$ (the $tu$ cross term), $\ks=\kappa_{2;0,2}$ (the $u^2$, pure-self term), \[ C_2=(\kc,\kint,\ks),\qquad \KG=\kc+\kint+\ks . \] The zero-sum transport plane is $\ker\Sigma=\{(u,v,w):u+v+w=0\}$: a gauge or chart change may move the channel triple within the affine plane over $\KG$, but cannot change the reduced Gaussian curvature.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0659 · Total determinant numerator Δ** — \Delta=\Delta_c+ \Delta_s+ \Delta_m =2\|\nu\|^2-(\mathbf 1\cdot\nu)^2 +\frac12\|w\|^2-\frac12(\mathbf 1\cdot w)^2 +2\nu\cdot w.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0660 · Total Gaussian curvature K_G of a graph chart** — \boxed{ K_G={LN-M^2\over Q^2}. } So a graph-normalized DBP chart always has zero graph-channel interaction.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0670 · Universal scalar-curvature law (contracted Gauss equation) and m=2 shadow** — Contracting the Gauss equation gives the universal scalar-curvature law, valid in **every** dimension m: Scal_Σ = Scal̄ − 2 Ric̄(ν,ν) + 2 σ₂(S), 2σ₂(S) = (tr S)² − tr(S²) = 2(κ_c + κ_int + κ_s). For m=2 (`Scal_Σ = 2K_Σ`, `Scal̄ − 2Ric̄(ν,ν) = 2K̄(TΣ)`, `σ₂ = det S`) this collapses to the §2 surface law: K_Σ = K̄(TΣ) + κ_c + κ_s + κ_int. ← the Euclidean statement, now one shadow of the tower.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-1277 · Van der Waals AF disengagement** — Correctly predicted disengagement on Van der Waals: rank(H_s) = 1 (only V is nonlinear), so κ_s = 0 on Floor 2 by self-confinement. AF bound permanently disengaged. The critical point is a gradient focusing event, not an AF transition. This was the right result and validated the confinement theorem in the process.
Tag: "Correctly predicted"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md`

**U-1280 · Variant A (Single best projection)** — Eliminate argmax|g_i|. Simplest. Falls back to bordered Hessian if g_k ≈ 0.
Tag: "PROPOSED, NOT YET VALIDATED — Tier 2"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-0683 · Variant B (Stability-weighted ensemble — "two lights")** — Compute from all three eliminations, weight by w_k = |g_k|²/|∇F|². Best-conditioned projection dominates. Weighted average is exact (K_G is intrinsic).
Tag: "PROPOSED, NOT YET VALIDATED — Tier 2"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-0685 · Verified anchors (n=3): σ_2=K_G, σ_1=tr(S)** — Verified anchors (n=3): `σ_2·q = e₂(PHP)` and `σ_1·q⁻¹·(−1) = tr(PHP)`, i.e. `σ_2 = K_G` and `σ_1 = tr(S)`. [MEASURED]
Tag: "[MEASURED]"
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0864 · Whole Fish principle example** — The Whole Fish principle says the curvature of the whole cannot be recovered from the curvatures of the parts. Each pairwise coupling surface (xy = 1, yz = 1, zx = 1) is intrinsically flat (K_G = 0). Their union (xy + yz + zx = 3) has K_G = 1/12. The curvature is an emergent property of the closed coupling — it exists only in the whole and cannot be attributed to any component.
Tag: "established finding referenced as the Whole Fish principle"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0691 · Zero-sum transport plane \(\ker\Sigma\), n=3** — The zero-sum transport plane is \[ \boxed{ \ker\Sigma =\{(a,b,c):a+b+c=0\}. } \]
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0692 · Δ equivalent quadratic form** — \Delta =\frac12\|2\nu+w\|^2 -(\mathbf 1\cdot\nu)^2 -\frac12(\mathbf 1\cdot w)^2. The curvature channels are then -\Delta_*/q^2.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0693 · Δ_c in phase-space coordinates** — \Delta_c=2\|\nu\|^2-(\mathbf 1\cdot \nu)^2.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0694 · Δ_c, Δ_s, Δ_m monomial expressions** — Δ_c = g₁²H₂₃² + g₂²H₁₃² + g₃²H₁₂² − 2g₁g₂H₁₃H₂₃ − 2g₁g₃H₁₂H₂₃ − 2g₂g₃H₁₂H₁₃ Δ_s = −(g₁²H₂₂H₃₃ + g₂²H₁₁H₃₃ + g₃²H₁₁H₂₂) Δ_m = 2(g₁g₂H₁₂H₃₃ + g₁g₃H₁₃H₂₂ + g₂g₃H₁₁H₂₃)
Tag: "canonical implementation form"
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0695 · Δ_c=Δ_s for pure gauge Hessian** — For a pure gauge Hessian H=G in \mathbb R^3, the determinant pieces are \Delta_c= \Delta_s =-4g_1g_2g_3(a_1a_2g_3+a_1a_3g_2+a_2a_3g_1),
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0696 · Δ_m for pure gauge Hessian** — \Delta_m= +8g_1g_2g_3(a_1a_2g_3+a_1a_3g_2+a_2a_3g_1),
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0697 · Δ_m in phase-space coordinates** — \Delta_m=2\nu\cdot w.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0698 · Δ_s in phase-space coordinates** — \Delta_s=\frac12\|w\|^2-\frac12(\mathbf 1\cdot w)^2 =-(w_1w_2+w_1w_3+w_2w_3).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0699 · κ_c for monomial hypersurface** — \kappa_c= \frac{3a^2b^2c^2}{x^2y^2z^2q^2}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0700 · κ_c formula (Monge patch)** — κ_c = −f_xy² / (1 + f_x² + f_y²)² ← always ≤ 0 (negative of a square over a positive)
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-0701 · κ_c in terms of Q and g** — Writing Q = H_c² − ½tr(H_c²)I, we have κ_c = g^T Q g / |g|⁴.
Tag: "PROVEN — Tier 1"
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T4_Gradient_Irreducibility/Gradient_Irreducibility.md`

**U-0702 · κ_int for monomial hypersurface** — \kappa_{int}= -\frac{2abc(3abc-ab-ac-bc)}{x^2y^2z^2q^2}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0703 · κ_s for monomial hypersurface** — \kappa_s= \frac{abc(3abc-2ab-2ac-2bc+a+b+c)}{x^2y^2z^2q^2}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0704 · κ_s formula (Monge patch)** — κ_s = f_xx · f_yy / (1 + f_x² + f_y²)² ← sign depends on f_xx · f_yy
Tag: (none recorded)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-0706 · ν, w phase-space vectors for quadratic surfaces** — Then, wherever g_1g_2g_3\ne0, the phase-space vectors are \nu=(2dg_1,2eg_2,2fg_3), w=\left( \frac{2ag_2g_3}{g_1}, \frac{2bg_1g_3}{g_2}, \frac{2cg_1g_2}{g_3} \right).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0707 · σ_2 channel decomposition (all n)** — For every coordinate triple I=\{i,j,k\}, use the canonical 3D determinant partition on the restricted gradient and Hessian: \Delta_c^{ijk},\qquad \Delta_s^{ijk},\qquad \Delta_m^{ijk}. Then for arbitrary ambient dimension n, the second elementary curvature decomposes as \sigma_{2,c}=-\frac{\sum_{i<j<k}\Delta_c^{ijk}}{q^2}, \qquad \sigma_{2,s}=-\frac{\sum_{i<j<k}\Delta_s^{ijk}}{q^2}, \qquad \sigma_{2,int}=-\frac{\sum_{i<j<k}\Delta_m^{ijk}}{q^2}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0708 · σ_r(S) as sum of channels** — \sigma_r(S)=\sum_{p+q=r}\sigma_{r;p,q}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0709 · σ_r(S) from E_r(1,1)** — \sigma_r(S)=\frac{\mathcal E_r(1,1)}{q^{(r+2)/2}}
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0710 · χ expansion in channel spectrum** — \chi(z;t,u)=\sum_{r=0}^{n-1}z^r\sum_{p+q=r}t^pu^q\sigma_{r;p,q}.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0711 · χ for hypersurfaces in R^4** — \chi(z;t,u)=1 +z(t\sigma_{1;c}+u\sigma_{1;s}) +z^2(t^2\sigma_{2;2,0}+tu\sigma_{2;1,1}+u^2\sigma_{2;0,2}) +z^3(t^3K_{3,0}+t^2uK_{2,1}+tu^2K_{1,2}+u^3K_{0,3}).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0712 · χ for surfaces in R^3** — \chi(z;t,u)=1+z(t\tau_c+u\tau_s)+z^2(t^2\kappa_c+tu\kappa_{int}+u^2\kappa_s).
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

## The shelf — reusable formulas, definitions & notation

**U-0004 · a1,b1,a2,b2,c invariants for tangent dim 3** (notation) — in tangent dimension 3, i.e. ambient n=4, write a_1=\operatorname{tr}A, \quad b_1=\operatorname{tr}B, \quad a_2=\operatorname{tr}A^2, \quad b_2=\operatorname{tr}B^2, \quad c=\operatorname{tr}(AB),
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0005 · a3,b3,d,e invariants** (notation) — a_3=\operatorname{tr}A^3, \quad b_3=\operatorname{tr}B^3, \quad d=\operatorname{tr}(A^2B), \quad e=\operatorname{tr}(AB^2).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0006 · A=S_c, B=S_s** (notation) — A=S_c, \qquad B=S_s.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0007 · Abstract reduction law (channel exact sequence)** (proposition) — Let $C_r$ be a channel-account space at order $r$ and let $\Sigma:C_r\to I_r$ be a surjective reduction onto an invariant range. Then \[ 0\longrightarrow\ker\Sigma\longrightarrow C_r\xrightarrow{\ \Sigma\ }I_r\longrightarrow0 \] is exact, and $C_r/\ker\Sigma\cong I_r$ is the invariant. The fibre over a fixed value of $I_r$ is the channel account: a representative may move inside the fibre under chart or gauge change while the reduced invariant is fixed.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0008 · Active role recharting → three DBP output (graph) charts** (construction) — Solving `F = 0` for each output variable gives three **graph charts**, each with `κ_int = 0` (a graph chart has no interaction channel). For a graph `z = h(x,y)` with first jet `(α,β)` and second jet `(L,M,N)`: κ_c = −M²/Q², κ_s = LN/Q², κ_int = 0, K_G = (LN−M²)/Q², Q = 1+α²+β². The implicit (non-graph) representation is a fourth point on the same orbit with `κ_int ≠ 0`. The continuous gauge orbit (§6) is the ambient; the three DBP roles are its three graph-normalization sections.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0011 · Additive Fermat-type surface** (construction) — For F=A x^a+B y^b+C z^c-D, there is no coupling Hessian, so \kappa_c=0, \qquad \kappa_{int}=0, \qquad K_G=\kappa_s.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0874 · AF gap metric Δ_AF** (definition) — The AF gap metric Δ_AF = κ_int² − 4κ_cκ_s measures distance from AF saturation.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Alexandrov_Fenchel_Engagement/Alexandrov-Fenchel Engagement.md`

**U-0015 · Ambient (basis-free) channel-word trace formula** (formula) — \operatorname{tr}(S_{X_1}\cdots S_{X_k}) =(-1)^k q^{-k/2} \operatorname{tr}(PH_{X_1}PH_{X_2}\cdots PH_{X_k}P).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0018 · Averaged mean curvature H_mean** (definition) — H_{mean}=\frac{\tau_c+\tau_s}{n-1}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0020 · Basis-relative signed split of H** (notation) — H = H_c + H_s,\qquad H_s=\operatorname{diag}(H),\qquad H_c=H-H_s, with g=\nabla F, q=g^Tg, and the hypersurface F=0 at a regular point g\ne 0.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0022 · Bordered determinant / adjugate identity** (formula) — det(H_b) = − gᵀ adj(H) g we have: K_G = gᵀ adj(H) g / q² The bordered-Hessian form is the better implementation cross-check because it naturally exposes the determinant expansion that yields the channels.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0023 · Bordered Hessian** (definition) — H_b = [ 0 g₁ g₂ g₃ g₁ H₁₁ H₁₂ H₁₃ g₂ H₁₂ H₂₂ H₂₃ g₃ H₁₃ H₂₃ H₃₃ ]
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0024 · Bordered Hessian Gaussian curvature formula (problem formula)** (formula) — K_G = −det(H_b)/|∇F|⁴
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-1592 · bordered-minor channel polynomial $\widehat{\mathcal C}_r(t,v)$ and channel coefficients $\kappa_{r;p,s}$** (construction) — Let $F:\R^n\to\R$ define a regular hypersurface point and put \[ g=\nabla F,\qquad H=\nabla^2F,\qquad q=g^{\mathsf T}g\neq0. \] In the distinguished coordinate frame, split \[ H=H_c+H_s,\qquad H_s=\operatorname{diag}(H),\qquad H_c=H-H_s. \] For $1\leq r\leq n-1$ define \[ \widehat{\mathcal C}_r(t,v) =(-1)^{r+1}\sum_{|I|=r+1} \det\begin{pmatrix} 0&g_I^{\mathsf T}\\ g_I&(tH_c+vH_s)_I \end{pmatrix} =\sum_{p+s=r}t^pv^s\widehat\kappa_{r;p,s}. \] Set \[ \kappa_{r;p,s} =\frac{\widehat\kappa_{r;p,s}}{q^{(r+2)/2}}. \]
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1593 · bordered-minor channel reduction (thm:reduction)** (theorem) — Fix the oriented shape operator \[ P=I-\frac{gg^{\mathsf T}}q,\qquad S=-\frac{PHP}{\sqrt q}. \] Then \[ \sigma_r(S) =\frac{\widehat{\mathcal C}_r(1,1)}{q^{(r+2)/2}} =\sum_{p+s=r}\kappa_{r;p,s}. \] If $V_r=\R^{r+1}$ is the ambient coefficient space and \[ \Sigma_r:V_r\to\R,\qquad (c_0,\ldots,c_r)\longmapsto\sum_jc_j, \] then \[ 0\longrightarrow\ker\Sigma_r \longrightarrow V_r \mathop{\longrightarrow}^{\Sigma_r}\R \longrightarrow0 \] is exact. A geometrically realizable channel vector lies in the affine hyperplane over the reduced elementary extrinsic curvature $\sigma_r$.
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0025 · Bordered-minor polynomial E_r(t,u)** (formula) — \mathcal E_r(t,u)=(-1)^{r+1}\sum_{|I|=r+1}\det\begin{pmatrix}0 & g_I^T\\ g_I & (tH_c+uH_s)_I\end{pmatrix} where I ranges over all coordinate subsets of size r+1, and g_I,H_I mean restriction to those coordinates.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0038 · Canonical 3-channel K_G recap** (formula) — K_G=\kappa_c+\kappa_s+\kappa_{int},\qquad \kappa_c=-\Delta_c/q^2, \quad \kappa_s=-\Delta_s/q^2, \quad \kappa_{int}=-\Delta_m/q^2.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0039 · Canonical channel definition: determinant partition** (definition) — Expand `det(H_b)` and partition the monomials by whether they contain only coupling Hessian entries, only self Hessian entries, or both. The expansion decomposes exactly as: det(H_b) = Δ_c + Δ_s + Δ_m
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0040 · Canonical elementary curvature invariant \(\sigma_r\)** (theorem) — and the canonical elementary curvature invariant is their sum: \[ \boxed{ \sigma_r = \sum_{p+q=r}\kappa_{r;p,q} = \frac{\widehat{\mathcal C}_r(1,1)}{q^{(r+2)/2}}. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0041 · Canonical invariant reduction (short exact sequence)** (construction) — The construction is the short exact sequence 0 → ker Σ → ChannelAccount_r --Σ--> InvariantCurvature_r → 0. In words: channel account = canonical invariant + zero-sum gauge residue. > **Compute the full channel spectrum, then reduce by the summation quotient. The quotient is the intrinsic curvature invariant σ_r; the fiber is the exact channel account explaining how that invariant is represented in the chosen chart, basis, and gauge.**
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0042 · Canonical invariant reduction exact sequence** (theorem) — The whole construction reduces to the exact sequence \[ \boxed{ 0\longrightarrow\ker\Sigma \longrightarrow \operatorname{ChannelAccount}_r \xrightarrow{\ \Sigma\ } \operatorname{InvariantCurvature}_r \longrightarrow0. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0043 · Canonical reduction map \(\Sigma\)** (theorem) — has a canonical reduction map \[ \boxed{ \Sigma:C_r\longmapsto \sum_{p+q=r}\kappa_{r;p,q}=\sigma_r. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-1441 · Certified keystone channel values** (formula) — The certified keystone labels are: `(κ_c, κ_s, κ_int) = (-1/49, +1/49, -3/49)`, `K_G = -3/49`, `κ_c + κ_s = 0`, `κ_int survives`.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-0051 · Channel account = canonical invariant + zero-sum gauge residue** (formula) — In words: \[ \boxed{ \text{channel account} = \text{canonical invariant} + \text{zero-sum gauge residue}. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0052 · Channel barycentric coordinates R_c,R_s,R_int** (definition) — When K_G\ne0, define the normalized channel barycentric coordinates R_c=\frac{\kappa_c}{K_G}, \qquad R_s=\frac{\kappa_s}{K_G}, \qquad R_{int}=\frac{\kappa_{int}}{K_G}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0053 · Channel barycentric coordinates sum to 1** (formula) — They satisfy R_c+R_s+R_{int}=1.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0054 · Channel coupling-graph topology classes** (notation) — no edge single edge chain triangle star bipartite complete
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0055 · Channel definitions via det₂ of shape-operator pieces** (formula) — Applying this to `Ŝ = Ŝ_c + Ŝ_s` gives: κ_c = det₂(Ŝ_c) κ_s = det₂(Ŝ_s) κ_int = tr(Ŝ_c)tr(Ŝ_s) − tr(Ŝ_cŜ_s)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0056 · Channel formulas κ_c, κ_s, κ_int from Δ terms** (formula) — κ_c = −Δ_c / q² κ_s = −Δ_s / q² κ_int = −Δ_m / q² and therefore: K_G = κ_c + κ_s + κ_int This monomial partition is the **canonical implementation form** for `n = 3`. It is exact, signed, rational in `(g,H)`, and it contains no square root. That last point matters: exact-ℚ computation should use `q = g·g`, never `|g|`, unless a later typed layer explicitly needs a normalized normal vector.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0057 · Channel geometry algebra** (construction) — The canonical 3-channel K_G is now only the first surface-level member of a larger algebra: \text{Channel geometry} = \left\{\sigma_{r;p,q}:1\le r\le n-1,\;p+q=r\right\}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0058 · Channel pieces σ_{r;p,q}** (definition) — since \mathcal E_r(t,u) is homogeneous of degree r, define the channel pieces by \sigma_{r;p,q}=\frac{[t^p u^q]\mathcal E_r(t,u)}{q^{(r+2)/2}}, \qquad p+q=r.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0059 · Channel triple moves in an affine plane** (corollary) — \[\boxed{\Delta\kappa_c+\Delta\kappa_s+\Delta\kappa_{int}=0.}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-1442 · Channel tuple slot-labeling convention guard** (notation) — RC-1 convention hazard: never quote channel tuples without slot labels. Current case law: internal tuple order can differ from labelled `(κ_c, κ_s, κ_int)`. The stdout originally printed `(-1/49,-3/49,+1/49)` without slot labels, creating a false contradiction. ... Never quote a channel tuple without slot labels. ... Therefore every output must say one of: `channels_c_s_int = (...)`, `channels_c_int_s = (...)`, `(kc,ks,kint) = (...)`, `(kc,kint,ks) = (...)`. Unlabelled `channels = (...)` is banned.
Source: `cella:archive/Reference_Material/papers/current/Lead_C_Role_Singularity_Valuation_Theorem_Brief.md`

**U-0060 · Channel vector \(C_r\)** (definition) — Equivalently, the channel vector \[ C_r=(\kappa_{r;r,0},\kappa_{r;r-1,1},\ldots,\kappa_{r;0,r}) \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0061 · Channel-density polynomial \(\widehat{\mathcal C}_r(t,u)\)** (definition) — For \(1\le r\le n-1\), define the channel-density polynomial \[ \widehat{\mathcal C}_r(t,u) = (-1)^{r+1} \sum_{|I|=r+1} \det \begin{pmatrix} 0 & g_I^T\\ g_I & (tH_c+uH_s)_I \end{pmatrix}. \] Expand \[ \widehat{\mathcal C}_r(t,u) = \sum_{p+q=r}t^pu^q\widehat\kappa_{r;p,q}. \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0062 · Channel-density polynomial Ĉ_r(t,u)** (definition) — Ĉ_r(t,u) = (−1)^{r+1} Σ_{|I|=r+1} det [ 0 g_Iᵀ ] [ g_I (t·H_c + u·H_s)_I ] `Ĉ_r` is homogeneous of degree `r` in `(t,u)`. Expand Ĉ_r(t,u) = Σ_{p+q=r} t^p u^q · κ̂_{r;p,q}.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0063 · Channel-generating polynomial K(t,u)** (formula) — \mathcal K(t,u)=(-1)^n\det\begin{pmatrix}0 & g^T\\ g & tH_c+uH_s\end{pmatrix}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0064 · Channelized coupling trace τ_c** (formula) — \tau_c=\frac{2\sum_{i<j}g_i g_j H_{ij}}{q^{3/2}}=\frac{g^TH_cg}{q^{3/2}}
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0065 · Channelized self trace τ_s** (formula) — \tau_s=\frac{g^TH_sg-q\operatorname{tr}(H_s)}{q^{3/2}}=-\frac{\sum_i(q-g_i^2)H_{ii}}{q^{3/2}}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0066 · ChannelSpectrum carrier object** (construction) — The implementation target should therefore not be a hard-coded three-number return alone. The stronger target is a channel spectrum carrier: \mathsf{ChannelSpectrum}(r,p,q,\widehat\sigma_{r;p,q},q,parity,normalization,provenance).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0073 · Claim 1** (construction) — A method for diagnosing a system modelled as a three-component coupling F(x_1, x_2, x_3) = 0, comprising computing the Gaussian curvature of the constraint surface defined by said coupling equation at one or more operating points, and classifying the system state based on the computed curvature values.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0074 · Claim 10** (construction) — The method of claim 9, further comprising a destructive interference step in which the normalised profiles are subtracted and the residual is analysed via Fourier decomposition to identify whether differences are in overall shape or fine structure.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0077 · Claim 2** (construction) — The method of claim 1, wherein the Gaussian curvature is computed via the bordered Hessian determinant of the coupling equation divided by the fourth power of the gradient magnitude.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0078 · Claim 3** (construction) — The method of claim 1, further comprising computing the isotropy ratio from the unit normal vector of the constraint surface to determine coupling symmetry.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0079 · Claim 4** (construction) — The method of claim 1, further comprising computing the Gaussian curvature at a plurality of operating points to produce a curvature profile characterised by a critical value, approach exponent, concentration ratio, and profile shape.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0080 · Claim 5** (construction) — A method for self-auditing a diagnostic of a system modelled as a three-component coupling, comprising: (a) computing a primary diagnostic of the system to obtain diagnostic output values; (b) identifying three quantities from said diagnostic output values as a new three-component coupling; (c) computing a secondary diagnostic of said new coupling; (d) repeating steps (b) and (c) until convergence; (e) producing a closure tuple comprising the primary diagnostic value, the secondary diagnostic value, the convergence depth, and the fixed-point value.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0081 · Claim 6** (construction) — The method of claim 5, wherein convergence is guaranteed within a finite number of iterations by a dimensional cascade.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0083 · Claim 8** (construction) — The method of claim 7, further comprising identifying degenerate configurations and determining the coupling complexity class from the determinant of the Hessian matrix.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0084 · Claim 9** (construction) — A method for detecting structural equivalence between two systems, each modelled as a three-component coupling, comprising: (a) computing a normalised curvature profile for each system; (b) computing an optimal monotonic reparameterisation between the two profiles via quantile matching; (c) computing the residual between the harmonised profiles; (d) classifying the system pair as geometrically identical, parametrically different, or structurally different based on the residual magnitude and spectral content.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0085 · Class Transition Detection** (prediction) — The recursive self-audit may reveal that the coupling complexity class changes between levels. For example, a Class 1 coupling at Level 0 (linear passenger present) may produce a Class 2 meta-coupling at Level 1 (no linear passenger). This class transition indicates hidden structural complexity not visible to single-pass analysis.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0087 · Closed-form channel expressions in g, H** (formula) — A direct trace reduction gives the closed forms: κ_c = (2gᵀH_c²g − q tr(H_c²)) / (2q²) κ_s = (q(tr(H_s)² − tr(H_s²)) + 2gᵀH_s²g − 2tr(H_s)(gᵀH_sg)) / (2q²) κ_int = (2gᵀH_cH_sg − tr(H_s)(gᵀH_cg)) / q² These are algebraically equivalent to the determinant partition above.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0088 · Closure Tuple** (definition) — The recursive self-audit produces a closure tuple: (K_G^0, K_G^1, n*, K_Ginfinity) where: - K_G^0 is the primary (Level 0) Gaussian curvature; - K_G^1 is the meta-level (Level 1) Gaussian curvature; - n* is the closure depth (number of iterations to convergence); - K_Ginfinity is the fixed-point curvature value at convergence. This closure tuple provides a complete characterisation of the coupling at all levels of diagnostic self-examination. Two couplings with identical closure tuples are diagnostically equivalent at every level.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0089 · Compact exact classifier for rational quadratic implicit surfaces** (proposition) — All channels follow from \Delta_c=2\|\nu\|^2-(\mathbf1\cdot\nu)^2, \qquad \Delta_s=\frac12\|w\|^2-\frac12(\mathbf1\cdot w)^2, \qquad \Delta_m=2\nu\cdot w. This is a compact exact classifier for every rational quadratic implicit surface in three variables.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0919 · Compatibility point** (definition) — A **compatibility point** is a point p where all k conditions vanish simultaneously: F₁(p) = F₂(p) = ... = Fₖ(p) = 0.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0091 · Complete Symmetry Table** (formula) — | Property | K_G | κ_c | κ_s | κ_int | Ratios (κ_c/K_G etc.) | |:---:|:---:|:---:|:---:|:---:|:---:| | Translation | ✅ Preserved | ✅ Preserved | ✅ Preserved | ✅ Preserved | ✅ Preserved | | Rotation | ✅ Preserved | ❌ Redistributed | ❌ Redistributed | ❌ Redistributed | ❌ Changed | | Scaling (λ) | ✅ 1/λ² | ✅ 1/λ² | ✅ 1/λ² | ✅ 1/λ² | ✅ Preserved | | Gradient scaling | ✅ Preserved | — | — | — | ✅ Preserved (CWRU) |
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

**U-0098 · Constraint Surface** (definition) — Given the coupling equation F(D, S, P) = 0, the set of all (D, S, P) triples satisfying this equation defines a two-dimensional surface (the constraint surface) embedded in three-dimensional variable space. This surface encodes the complete coupling relationship between the three components.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0101 · Continuous-monitoring / predictive-maintenance embodiment** (construction) — In a further embodiment, the system operates in continuous monitoring mode, repeatedly executing the diagnostic method at a defined sampling interval and logging the coupling kernel values (particularly K_hol and κ) over time. Trend analysis of these values enables predictive maintenance: gradual increases in holonomy residue or nonlinearity parameter indicate progressive system degradation before an acute fault occurs.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0102 · Convergence Guarantee (dimensional cascade)** (prediction) — The recursive procedure converges within a finite number of iterations (typically 3 to 4 for three-variable systems) due to a dimensional cascade: each recursive level reduces the dimensionality of the diagnostic output by one degree, progressing from a two-dimensional surface field (infinitely many values) to a one-dimensional profile (a function of one parameter) to a single number to a constant. Once the output is a constant, further recursion produces no new information.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0103 · Core function signatures** (construction) — def split_hessian(H): """Return (H_c, H_s) with H_s diagonal and H_c off-diagonal.""" def bordered_hessian_det(g, H): """Exact determinant of the 4x4 bordered Hessian.""" def kg_three_channel_from_gH(g, H): """Exact n=3 channel computation from already-derived rational g,H.""" def derive_gH_from_surface(surface, point): """Use V4 typed differentiation primitives to produce exact g,H with provenance.""" def kg_three_channel(surface, point): """Full native eval path: derive g,H, compute channels, attach provenance."""
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0926 · Corollary 1 — Cone Aspect Ratio = Condition Number** (corollary) — **Corollary 1 — Cone Aspect Ratio = Condition Number:** AR = σ_max(J) / σ_min(J). Well-conditioned compatibility → round cone. Ill-conditioned → needle-like cone.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0930 · Corollary 2 — Null Axis = Family Symmetry** (corollary) — **Corollary 2 — Null Axis = Family Symmetry:** If the compatibility conditions admit a one-parameter family γ(t), then γ'(0) lies in ker(J) and therefore in the null space of H. The null axis is the geometric shadow of the solution family's continuous symmetry.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0105 · Corollary 3 — Coupling Graph at Vertex** (corollary) — **Corollary 3 — Coupling Graph at Vertex:** (2JᵀJ)_{jl} = 2 Σᵢ (∂Fᵢ/∂xⱼ)(∂Fᵢ/∂xₗ). Edge (j,l) present iff some constraint Fᵢ has gradient with nonzero components in both xⱼ and xₗ directions. The coupling graph is the union of gradient support graphs.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0110 · Counterexample: the cone x² + y² − z² = 0 (D-12)** (worked-result) — The cone x² + y² − z² = 0 has: - K_G = 0 everywhere (it is a ruled/developable surface) - Essential dimension 3 = n (the polynomial is algebraically irreducible — no affine substitution reduces it) The cone is swept by straight lines through the origin. All ruled surfaces have K_G = 0 (they are developable). But ruled surfaces are NOT characterised by low essential dimension.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Essential_Dimension_Conjecture/Essential Dimension Conjecture.md`

**U-0111 · Coupled-mode theory constraint equation for a directional coupler** (formula) — F(κ, Δβ, R) = R − [κ²/(κ²+Δβ²)] · sin²(√(κ²+Δβ²) · L) = 0, where κ is the coupling coefficient (μm⁻¹), Δβ is the propagation constant mismatch (μm⁻¹), R is the power transfer ratio, and L is the interaction length (fixed per device). This equation defines a two-dimensional constraint surface in the three-dimensional variable space (κ, Δβ, R), encoding the complete coupling geometry of the device.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0113 · Coupling curvature κ_c** (formula) — κ_c | Coupling curvature | (2g^T H_c² g − |g|² tr(H_c²)) / 2|g|⁴ | Curvature from cross-variable coupling (H_ij, i≠j)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0114 · Coupling edge vector nu** (definition) — For any three-variable surface, define the coupling edge vector \[\nu=(\nu_1,\nu_2,\nu_3)=(g_1H_{23},\;g_2H_{13},\;g_3H_{12}).\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0116 · Coupling graph correspondence (bilinear, n=3)** (proposition) — For bilinear constraint equations in three variables, K_G = 0 if and only if the coupling graph has open topology (the coupling polynomial factors). Graph closure is necessary and sufficient for nonzero curvature. At higher polynomial degree and in dimensions n > 3, this graph correspondence breaks: factorable polynomials can have nonzero curvature, and connected coupling graphs can have zero curvature.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0119 · Coupling vector ν** (definition) — For a surface in \mathbb R^3, assume first that g_1g_2g_3\ne 0. Define the coupling vector u=(g_1H_{23},\;g_2H_{13},\;g_3H_{12})
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0120 · Coupling-channel Delta_c gauge shift** (formula) — The coupling-channel shift is \[\boxed{\delta\Delta_c=2\nu^T(2I-J)\delta\nu+\delta\nu^T(2I-J)\delta\nu.}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0121 · Coupling-channel edge-vector lemma** (lemma) — \[\boxed{\Delta_c=2\|\nu\|^2-(\mathbf 1\cdot\nu)^2=u^T(2I-J)\nu,}\] where \(J=\mathbf1\mathbf1^T\). The metric \(2I-J\) has signature \((2,1)\). The pure coupling channel is therefore a Lorentzian quadratic form in the weighted coupling-edge vector.
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0123 · Coupling-confinement first engages at n = 4 (Structural Consequence 2)** (corollary) — Coupling-confinement first engages at n = 4. At n = 4, Floor 3 exists (k = 3). If rank(H_c) = 2, then e₃(Ŝ_c) = 0 — coupling curvature vanishes on the top floor.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`

**U-0124 · Coupling-confinement untestable at n = 3 (Structural Consequence 1)** (corollary) — Coupling-confinement is untestable at n = 3. The confinement theorem says e_k(Ŝ_c) = 0 for k > rank(H_c). At n = 3, the only floor is Floor 2 (k = 2). Since rank(H_c) ≥ 2, the confinement bound never engages — coupling curvature is always allowed on Floor 2.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`

**U-0126 · Coupling-structural / value-symmetric complementarity** (proposition) — The coupling-structural and value-symmetric classes are complementary: a function is coupling-structural if and only if it is not value-symmetric.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0131 · Curvature decomposition** (formula) — The scalar curvature K_G decomposes exactly as K_G = κ_c + κ_s + κ_int, where κ_c (coupling curvature) measures curvature from inter-variable coupling, κ_s (self-curvature) measures curvature from individual-variable nonlinearity, and κ_int (interaction curvature) measures their geometric interplay on the tangent plane.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0132 · Curvature decomposition identity** (formula) — K_G = κ_c + κ_s + κ_int
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0133 · Curvature density σ̂_{r;p,q}** (definition) — the universally exact object is the curvature density \widehat\sigma_{r;p,q}:=[t^pu^q]\mathcal E_r(t,u)\in\mathbb Q. For Cella, this matters: in odd curvature order, exact-\mathbb Q closure belongs to the density unless the account is extended to \mathbb Q(\sqrt q) or the point has square gradient norm.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0134 · Curvature-channel projection (channel-density polynomial, normalised channel curvatures, reduced elementary curvature invariant)** (construction) — For a hypersurface relation $F=0$ at a regular point set $g=\nabla F$, $H=\nabla^2F$, $q=g^{\mathsf T}g\ne0$. In the distinguished coordinate basis split \[ H=H_c+H_s,\qquad H_s=\operatorname{diag}(H),\qquad H_c=H-H_s . \] For $1\le r\le n-1$ define the channel-density polynomial \[ \widehat{\mathcal C}_r(t,u) =(-1)^{r+1}\sum_{|I|=r+1}\det \begin{pmatrix}0 & g_I^{\mathsf T}\\ g_I & (tH_c+uH_s)_I\end{pmatrix} =\sum_{p+q=r}t^p u^q\,\widehat\kappa_{r;p,q}. \] The normalised channel curvatures are $\kappa_{r;p,q}=\widehat\kappa_{r;p,q}/q^{(r+2)/2}$, and the reduced elementary curvature invariant is \[ \sigma_r=\sum_{p+q=r}\kappa_{r;p,q}=\frac{\widehat{\mathcal C}_r(1,1)}{q^{(r+2)/2}} . \] Thus the reduction is summation, $\Sigma:C_r\mapsto\sum_{p+q=r}\kappa_{r;p,q}=\sigma_r$: the channel vector is the representative, its sum is the invariant.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0135 · Curved-ambient extension (Gauss equation channel split)** (proposition) — The channel reduction extends to a curved ambient space through the Gauss equation, which reads schematically \[ R^\Sigma=\overline R^{\,T}+S\wedge S, \] where $R^\Sigma$ is the intrinsic curvature of the role surface, $\overline R^{\,T}$ is the tangential part of the ambient background curvature, and the extrinsic term is quadratic in the shape operator $S$. Applying the DBP split to the shape operator, $S=S_c+S_s$, the wedge is bilinear, so \[ S\wedge S=S_c\wedge S_c+\bigl(S_c\wedge S_s+S_s\wedge S_c\bigr)+S_s\wedge S_s =R_{cc}+R_{\mathrm{int}}+R_{ss}: \] the extrinsic contribution channelises into pure-coupling, interaction, and pure-self parts exactly as in the flat case. Hence \[ \text{intrinsic invariant}=\text{ambient input}+\text{extrinsic DBP-channel account}. \] The ambient term $\overline R^{\,T}$ is \emph{not} forced into the same self/coupling split, and this is a boundary of the construction with a named cause rather than a gap in it: the extrinsic term is a bilinear function of the shape operator and therefore splits along the role frame, whereas the ambient curvature is not a bilinear function of the same role data, so no channel split is available for it unless the application supplies a separate role frame for the ambient geometry itself.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0140 · D-13 (Coordinate Dependence — OE-5 CONFIRMED)** (proposition) — **D-13 (Coordinate Dependence — OE-5 CONFIRMED):** 30° rotation on the mixed surface x² + xy + z² − 3 changed the coupling ratio from 0.333 to 0.622 (+87% κ_c magnitude, +465% κ_s magnitude). The sum K_G preserved to 0.001%.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

**U-0141 · D-14 (Scale Invariance)** (proposition) — **D-14 (Scale Invariance):** Under uniform scaling by λ, every component scales by exactly 1/λ². All ratios preserved exactly. Tested on saddle (λ=2), mixed surface (λ=2), and paraboloid (λ=2).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Decomposition_Symmetry_Profile/Decomposition Symmetry Profile.md`

**U-0142 · D-6 — Interaction Curvature Vanishes on Explicit Surfaces (main statement)** (theorem) — For any explicit constraint surface F = x_n − f(x₁, ..., x_{n-1}), the interaction curvature κ_int = 0 identically.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`

**U-0144 · DBP coordinate frame** (notation) — The self/coupling split is taken in this **DBP coordinate frame** — *not* an orthonormal vielbein. The σ_r are frame-independent invariants, but the channels carry their D/S/P meaning only in the coordinate frame, and orthonormalising (a √ of the metric) is the *sole* source of irrationality — see §14.3. Orthonormalising also rotates the channels off the role axes, mixing them.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0150 · Defining-function gauge \(\widetilde F=\mu F\)** (definition) — A defining-function gauge \[ \widetilde F=\mu F, \qquad \mu(x)=1, \qquad a=\nabla\log\mu(x), \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0942 · Definition of q_0** (notation) — q_0=1+a^2+b^2.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0948 · Denominator range bound** (formula) — Denominator (1 + f_x² + f_y²)² is always in [1, 9]
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-0157 · det₂ additivity/interaction expansion** (lemma) — det₂(A+B) = det₂(A) + det₂(B) + tr(A)tr(B) − tr(AB)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0159 · Diagnostic Field Extension (curvature profile)** (construction) — The Gaussian curvature K_G may be computed not only at the current operating point but across a range of operating conditions, producing a curvature profile (diagnostic field) that maps the geometric structure of the coupling across its operating domain. This profile is characterised by: - The critical value lambda_1: the K_G value at any critical point of the coupling; - The approach exponent alpha: the rate at which K_G approaches its critical value near a critical point; - The concentration ratio rho: the ratio of K_G at the critical point to K_G far from criticality; - The baseline curvature lambdainfinity: the K_G value far from any critical point; - The profile shape: classified as Plateau (broadly elevated near critical point), Spike (sharply peaked), Flat (uniformly low), or Regime-dependent (varying across the operating range).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0160 · Diagnostic Interpretation of K_G, coupling complexity class, and isotropy ratio** (definition) — (a) Gaussian curvature K_G: - K_G near zero: nearly flat constraint surface, indicating quasi-linear coupling consistent with normal operation in many systems; - K_G large and positive: bowl-shaped geometry, indicating strongly convergent coupling; - K_G large and negative: saddle geometry, indicating the coupling curves in opposite directions along different axes -- a structurally significant operating point such as a critical point, phase transition, or regime boundary; - Progressive changes in K_G over time: indicate changes in coupling geometry that may precede acute faults. (b) Coupling complexity classification: - Class 1: the determinant of the Hessian matrix H_F equals zero, indicating at least one component enters the coupling linearly (a "linear passenger"); - Class 2: the determinant of H_F is nonzero, indicating all three components enter the coupling nonlinearly. (c) Isotropy ratio R: - R near zero with high K_G: all components equally involved in a strongly nonlinear coupling; - R near one: identifies which component is the linear passenger, guiding diagnostic interpretation.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0161 · Diagnostic output specification** (construction) — The method outputs: (a) A fault/no-fault determination (binary). (b) If fault: the fault category as determined by the pattern analysis of Step 9. (c) The severity level as determined by the invariant gap magnitude. (d) The analysis regime (linear or nonlinear) as determined by κ. (e) The specific invariant(s) that failed to close, providing a starting point for physical investigation. (f) Optionally: the holonomy residue K_hol as a quantitative characterisation of the coupling nonlinearity, which may be logged for trend analysis and predictive maintenance.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0162 · Direct Comparison (Destructive Interference)** (construction) — Subtract one normalised profile from the other to produce a residual signal. Compute: (a) The root-mean-square (RMS) residual: a scalar measure of overall profile mismatch. (b) The spectral decomposition (via Fourier transform) of the residual: identifies whether differences are in overall shape (low-frequency components) or fine structure (high-frequency components). (c) The geometric content of the residual: compute the curvature of the residual trajectory to determine whether the differences have geometric structure or are parametric only.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0163 · Directive-Based Product (DBP) triple** (construction) — Modelling the system as a Directive-Based Product (DBP) triple comprising three components: a Directive (the driving force or governing rule of the system), a Substrate (the physical medium through which the force acts), and a Product (the observable output phenomenon that exists only while the coupling between Directive and Substrate is active).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0166 · Edge vector gauge shifts (delta nu components)** (formula) — \[\boxed{\delta\nu_1=g_1(g_2a_3+g_3a_2),}\] \[\boxed{\delta\nu_2=g_2(g_1a_3+g_3a_1),}\] \[\boxed{\delta\nu_3=g_3(g_1a_2+g_2a_1).}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0169 · Electrical (Ohm's law) instantiation of the coupling** (formula) — In an electrical AC circuit, the coupling is defined by Ohm's law: V = IZ, where V is voltage (Directive), Z is impedance (Substrate), and I is current (Product).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0170 · Electrical invariant set I** (definition) — In electrical systems, the invariant set I includes: real power (P = V I cos θ), energy (∫P dt), phase relationship (θ = arg(Z)), and the well-posedness condition itself (0 < |Z| < ∞).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0968 · Elementary symmetric coordinates e1,e2,e3** (formula) — e_1=u+v+w=1-a-b, \qquad e_2=uv+uw+vw=ab-a-b, \qquad e_3=uvw=ab.
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0172 · Elementary symmetric curvatures σ_r(S)** (definition) — Let \sigma_r(S) denote the r-th elementary symmetric curvature of the shape operator S, for 1\le r\le m: \det(I+zS)=\sum_{r=0}^{m} z^r\sigma_r(S), \qquad \sigma_0=1. Here \sigma_1=\operatorname{tr}S, \sigma_2 is the second elementary curvature, and \sigma_m is Gaussian-Kronecker curvature.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0173 · Empirical Demonstration (graph-closure progression)** (worked-result) — The progression from the additive surface (no edges, K_G = 0) through the open chain x₁x₂ + x₂x₃ (two edges, K_G = 0) to the closed triangle x₁x₂ + x₂x₃ + x₃x₁ (three edges, K_G = 1/12) and the multiplicative coupling x₁x₂x₃ (K_G = 1/3). Curvature emerges precisely at graph closure.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`

**U-0176 · Endpoint vs opposite-vertex gauge principle for the keystone** (corollary) — \[\boxed{\text{endpoint gauges of the active coupling edge preserve }\kappa_c;\text{ opposite-vertex gauges move it.}}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0986 · Essential dimension** (definition) — The essential dimension of the constraint polynomial — the minimum number of independent linear combinations of variables needed to express it.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0988 · Essential dimension conjecture** (prediction) — Conjecture: K = 0 at generic points if and only if the essential dimension is strictly less than n. This conjecture holds on all twenty-one tested surfaces across n = 3 and n = 4 with zero exceptions.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0989 · Euler tensor contractions E1,E2,E3** (definition) — \mathcal E_1=z-xf_x-yf_y, \mathcal E_2=-\left(x^2f_{xx}+2xyf_{xy}+y^2f_{yy}\right), \mathcal E_3=-\left(x^3f_{xxx}+3x^2yf_{xxy}+3xy^2f_{xyy}+y^3f_{yyy}\right).
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0184 · Eval-tier module and test file layout** (construction) — src/lloyd_v4/evals/three_channel_kg/ __init__.py channels.py bordered.py primitives.py retrodiction_gate.py README.md tests/ test_three_channel_kg_exact.py test_three_channel_kg_retrodiction.py test_three_channel_kg_mutants.py test_three_channel_kg_provenance.py
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0186 · Exact invariance of K_G under output perturbation (Class 1 structure)** (proposition) — In the MZI constraint F(r, θ, T) = T − 4r(1−r)sin²(θ/2), the measured output T enters linearly. It is the Class 1 passenger in the coupling class taxonomy of the second parent application. The following second partial derivatives vanish identically: ∂²F/∂T² = 0, ∂²F/∂T∂r = 0, ∂²F/∂T∂θ = 0. Because K_G is computed entirely from second partial derivatives of F (via the bordered Hessian), and all second derivatives involving T vanish, K_G is exactly invariant under perturbations of T.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0187 · Exact kappa_c(u,v,w) transport law** (formula) — \[\boxed{\kappa_c(u,v,w)={12uv+6uw+18vw+6w-1\over 49}.}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0188 · Exact kappa_int(u,v,w) transport law** (formula) — \[\boxed{\kappa_{int}(u,v,w)=-{24uv+12uw+3u+36vw+13v+8w+3\over 49}.}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0189 · Exact kappa_s(u,v,w) transport law** (formula) — \[\boxed{\kappa_s(u,v,w)={12uv+6uw+3u+18vw+13v+2w+1\over 49}.}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0192 · Exact rational densities for r=1** (formula) — \widehat\tau_c=2\sum_{i<j}g_i g_j H_{ij}, \qquad \widehat\tau_s=g^TH_sg-q\operatorname{tr}(H_s).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0193 · Exact retrodiction probe (KEYSTONES data + retrodiction_gate function)** (construction) — from fractions import Fraction as Q Z = [[Q(0),Q(0),Q(0)], [Q(0),Q(0),Q(0)], [Q(0),Q(0),Q(0)]] TRI = [[Q(0),Q(1),Q(1)], [Q(1),Q(0),Q(1)], [Q(1),Q(1),Q(0)]] KEYSTONES = { "plane": ([Q(1),Q(1),Q(1)], Z, (Q(0), Q(0), Q(0), Q(0))), "open_chain": ([Q(1),Q(2),Q(1)], [[Q(0),Q(1),Q(0)], [Q(1),Q(0),Q(1)], [Q(0),Q(1),Q(0)]], (Q(0), Q(0), Q(0), Q(0))), "closed_triangle": ([Q(2),Q(2),Q(2)], TRI, (Q(1,12), Q(1,12), Q(0), Q(0))), "multilinear": ([Q(1),Q(1),Q(1)], TRI, (Q(1,3), Q(1,3), Q(0), Q(0))), "paraboloid": ([Q(-2),Q(-2),Q(1)], [[Q(-2),Q(0),Q(0)], [Q(0),Q(-2),Q(0)], [Q(0),Q(0),Q(0)]], (Q(4,81), Q(0), Q(4,81), Q(0))), "sphere_rational_point": ([Q(6,5),Q(8,5),Q(0)], [[Q(2),Q(0),Q(0)], [Q(0),Q(2),Q(0)], [Q(0),Q(0),Q(2)]], (Q(1), Q(0), Q(1), Q(0))), "saddle": ([Q(-1),Q(-1),Q(1)], [[Q(0),Q(-1),Q(0)], [Q(-1),Q(0),Q(0)], [Q(0),Q(0),Q(0)]], (Q(-1,9), Q(-1,9), Q(0), Q(0))), "mixed_keystone": ([Q(3),Q(1),Q(2)], [[Q(2),Q(1),Q(0)], [Q(1),Q(0),Q(0)], [Q(0),Q(0),Q(2)]], (Q(-3,49), Q(-1,49), Q(1,49), Q(-3,49))), "cone_developable": ([Q(6),Q(8),Q(-10)], [[Q(2),Q(0),Q(0)], [Q(0),Q(2),Q(0)], [Q(0),Q(0),Q(-2)]], (Q(0), Q(0), Q(0), Q(0))), } def retrodiction_gate(): failures = [] for name, (g, H, expected) in KEYSTONES.items(): out = kg_three_channel_from_gH(g, H) got = (out["K_G"], out["kappa_c"], out["kappa_s"], out["kappa_int"]) if got != expected: failures.append((name, got, expected)) if out["K_G"] != out["kappa_c"] + out["kappa_s"] + out["kappa_int"]: failures.append((name, "additivity failed", None)) if out["K_G"] != -out["bordered_det"] / (out["q"] * out["q"]): failures.append((name, "bordered determinant failed", None)) if failures: message = "three-channel K_G retrodiction gate failed:\n" message += "\n".join(f"{name}: got {got}, expected {expected}" for name, got, expected in failures) raise AssertionError(message) return True
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0195 · Exact-Q density object for n=4 K_GK** (proposition) — Because n=4 has q^{5/2} in the denominator, the exact-\mathbb Q object is the density \widehat K_{p,q}=[t^pu^q]\mathcal K(t,u).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0197 · Exact-ℚ retrodiction gate table** (construction) — A native build is not promotable until every row below passes with exact rational equality. No tolerances. No float comparisons. No sign erasure. | Surface | Point | Expected K_G | κ_c | κ_s | κ_int | Why it is in the gate | | x₁+x₂+x₃−3 | (1,1,1) | 0 | 0 | 0 | 0 | Flat zero-Hessian sanity check. | | x₁x₂+x₂x₃−2 | (1,1,1) | 0 | 0 | 0 | 0 | Open-chain coupling can still be developable/flat. | | x₁x₂+x₂x₃+x₃x₁−3 | (1,1,1) | 1/12 | 1/12 | 0 | 0 | Pure coupling positive curvature. | | x₁x₂x₃−1 | (1,1,1) | 1/3 | 1/3 | 0 | 0 | Multilinear pure-coupling case. | | x₃−x₁²−x₂² | (1,1,2) | 4/81 | 0 | 4/81 | 0 | Pure self positive curvature. | | x₁²+x₂²+x₃²−1 | (3/5,4/5,0) | 1 | 0 | 1 | 0 | Sphere at rational point; avoids irrational coordinates. | | x₃−x₁x₂ | (1,1,1) | −1/9 | −1/9 | 0 | 0 | Pure coupling negative curvature. | | x₁²+x₁x₂+x₃²−3 | (1,1,1) | −3/49 | −1/49 | 1/49 | −3/49 | Keystone cancellation; interaction carries the result. | | x₁²+x₂²−x₃² | (3,4,5) | 0 | 0 | 0 | 0 | Full-rank indefinite Hessian but developable cone; kills rank heuristics. |
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0198 · Exactness is a rational-metric property, not a flat one** (theorem) — `K_G = det(II)/det(I)` in a **rational tangent frame** stays in ℚ for **any rational metric** — `ḡ ≠ I` gives `K_G = −9/169` (exact, ≠ Euclidean −3/49). The **ambient** curvature of a genuinely curved rational metric is exact-ℚ too: `ds² = dx² + (1+x²/2)² dy²` → `K = −2/3`, **no √ anywhere**. Reason: curvature is a *rational* function of `(g, ∂g, ∂²g)` — Christoffels and Riemann never introduce a root. The √ enters **only** via orthonormalisation (the vielbein, a √ of ḡ) and the odd-order normalisation.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0199 · Exactness parity law** (proposition) — If g,H\in\mathbb Q, then every coefficient [t^pu^q]\mathcal E_r(t,u)\in\mathbb Q. The normalization is q^{(r+2)/2}. Therefore: if r is even, \sigma_{r;p,q}\in\mathbb Q; if r is odd, \sigma_{r;p,q}\in \mathbb Q/\sqrt q, unless q is a rational square.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0210 · Exhaustive decomposition** (corollary) — Every $\T$-invariant function $\varphi$ decomposes uniquely as $\varphi = \varphi_K + \varphi_{\mathrm{sym}}$, where $\varphi_K$ factors through $K$ (coupling-structural component) and $\varphi_{\mathrm{sym}}$ factors through the elementary symmetric polynomials $e_1, e_2, e_3$ (value-symmetric component). There is no third category.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0211 · Exhaustive disjoint grouping of expansion into Δ_c, Δ_s, Δ_m** (proposition) — Pure coupling terms (only off-diagonal Hessian entries H₁₂,H₁₃,H₂₃): H₂₃²g₁² + H₁₃²g₂² + H₁₂²g₃² − 2H₁₃H₂₃g₁g₂ − 2H₁₂H₂₃g₁g₃ − 2H₁₂H₁₃g₂g₃ This is `Δ_c`. Pure self terms (only diagonal Hessian entries H₁₁,H₂₂,H₃₃): −H₂₂H₃₃g₁² − H₁₁H₃₃g₂² − H₁₁H₂₂g₃² This is `Δ_s`. Mixed interaction terms (one coupling entry and one self entry): 2H₁₂H₃₃g₁g₂ + 2H₁₃H₂₂g₁g₃ + 2H₁₁H₂₃g₂g₃ This is `Δ_m`. The partition is exhaustive and disjoint. No term is omitted and no term is counted twice. Because `K_G = −det(H_b)/q²`, the sign of each channel is the negative of the sign of its determinant component.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0213 · Explicit surface (Monge patch)** (definition) — For any explicit surface F = x_n − f(x₁, ..., x_{n-1}):
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-0214 · Explicit-surface coupling curvature (two-way split)** (formula) — κ_c = −f_xy² / (1 + f_x² + f_y²)² — from the cross-derivative alone
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-1006 · Explicit-surface Gaussian curvature formula** (formula) — K = (f_xx · f_yy − f_xy²) / (1 + f_x² + f_y²)²
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-1007 · Explicit-surface interaction curvature vanishing** (formula) — κ_int = 0 for all explicit surfaces (provable from Hessian structure)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-1008 · Explicit-surface self-curvature (two-way split)** (formula) — κ_s = f_xx · f_yy / (1 + f_x² + f_y²)² — from the product of diagonal second derivatives
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0218 · Extension to general directional coupler diagnostics** (construction) — The method extends beyond the symmetric MZI to the full coupled-mode theory constraint surface F(κ, Δβ, R) = 0, enabling diagnosis of: (a) Gap errors: detected via K_G deviation from baseline, with geometric sensitivity proportional to exp(−2γd) (exponentially higher at small gaps). (b) Cladding voids: detected via simultaneous perturbation of κ (reduced) and Δβ (increased), producing a distinctive K_G signature. (c) Thermal drift: detected via Δβ perturbation from transverse thermal gradients, producing a K_G shift proportional to the temperature gradient magnitude. (d) Combined faults: multiple simultaneous fault mechanisms produce composite K_G deviations that are additive in the curvature domain.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0223 · Fault classification logic (fault signature)** (construction) — (a) Which invariant failed? Different invariants correspond to different physical conservation laws. A power invariant failure indicates energy is being dissipated, stored, or generated in an unaccounted manner. A phase invariant failure indicates reactive component degradation. A well-posedness condition failure indicates a fundamental structural change (approaching short or open circuit). (b) At which transposition did the failure occur? ... Failure at the forward transposition (Solve for Product) indicates the output is not consistent with the input and medium ... Failure at the first inverse transposition (Solve for Substrate) indicates the medium is not consistent with the input and output ... Failure at the second inverse transposition (Solve for Directive) indicates the driving force is not consistent with the medium and output ... (c) What is the magnitude of the discrepancy? The size of the invariant gap quantifies the severity of the fault. Small gaps may indicate degradation or drift. Large gaps indicate acute failure. (d) What does the coupling kernel reveal? When κ is small, the fault is occurring in a linear regime and K_spec identifies which spectral component (frequency, mode) is affected. When κ is large, the system is operating nonlinearly and K_hol characterises the coupling "curvature" ... The combination of (a), (b), (c), and (d) produces a fault signature that is specific to the fault category without requiring prior knowledge of that fault type.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-1018 · Fault localization / isolation protocol** (construction) — For a mesh of N_MZI Mach-Zehnder interferometers, the fault localization proceeds as follows: (a) For each MZI in the mesh: set all other MZIs to pass-through (θ = 0). Set the test MZI to an operating phase (e.g., θ = π/2). (b) Measure the cross-port power transfer T at the test MZI's output. (c) Compute K_G from the constraint equation F(r, θ, T) = 0 at the measured operating point, using the bordered Hessian formula. (d) Compare the computed K_G against the healthy baseline. A deviation exceeding a threshold flags the component as faulty. The healthy baseline is K_G ≈ 0 (with a small systematic offset from the vanishing gradient at r = 0.5).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`

**U-0226 · Fault localization isolation protocol** (construction) — For a mesh of N_MZI Mach-Zehnder interferometers, the fault localization proceeds as follows: (a) For each MZI in the mesh: set all other MZIs to pass-through (θ = 0). Set the test MZI to an operating phase (e.g., θ = π/2). (b) Measure the cross-port power transfer T at the test MZI's output. (c) Compute K_G from the constraint equation F(r, θ, T) = 0 at the measured operating point, using the bordered Hessian formula. (d) Compare the computed K_G against the healthy baseline. A deviation exceeding a threshold flags the component as faulty.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-1020 · Finite rectangle holonomy Δ_{h,k}f** (definition) — \Delta_{h,k}f =f(x+h,y+k)-f(x+h,y)-f(x,y+k)+f(x,y).
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-1024 · First-derivative ratio bound** (formula) — First derivatives f_x = −g_i/g_k are ratios with |f_x| ≤ 1 by construction
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-0237 · Floor 1 — Mean Curvature Decomposition** (theorem) — The mean curvature H of an implicit constraint surface decomposes exactly as: H = H_c + H_s (no interaction term) where: H_c = −g^T H_c g / (2|g|³) H_s = (|g|² tr(H_s) − g^T H_s g) / (2|g|³)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`

**U-0246 · Full det(H_b) expansion (Derivation I)** (formula) — det(H_b) = −H₁₁H₂₂g₃² + 2H₁₁H₂₃g₂g₃ − H₁₁H₃₃g₂² + H₁₂²g₃² − 2H₁₂H₁₃g₂g₃ − 2H₁₂H₂₃g₁g₃ + 2H₁₂H₃₃g₁g₂ + H₁₃²g₂² + 2H₁₃H₂₂g₁g₃ − 2H₁₃H₂₃g₁g₂ − H₂₂H₃₃g₁² + H₂₃²g₁²
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0248 · Full even Lovelock tower channel decomposition (any ambient)** (formula) — The full even tower is the Lovelock scalars `L_k` of `R^Σ = R̄ᵀ + S∧S`: L_k^Σ = L_k(R̄ᵀ) + Σ_{j=1}^k Σ_{p+q=2j} Λ_{k,j;p,q} (exact channel decomposition, ANY ambient). Each `Λ_{k,j;p,q}` is a genuine channel term: p coupling-factors and q self-factors of S contracted against k−j ambient-curvature factors (the p-vs-q split keeps the role semantics; the ambient *weights* it).
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0249 · Gap-sensitivity of coupling coefficient** (formula) — κ ∝ exp(−γd), where a ±10 nm gap variation causes a 15–30% change in the coupling coefficient.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0251 · Gate semantics: seven required equalities** (construction) — A passing implementation must prove all of these: 1. got.K_G == expected.K_G 2. got.κ_c == expected.κ_c 3. got.κ_s == expected.κ_s 4. got.κ_int == expected.κ_int 5. got.K_G == got.κ_c + got.κ_s + got.κ_int 6. got.K_G == −det(H_b)/q² 7. det(H_b) == Δ_c + Δ_s + Δ_m Any mismatch is a hard failure. A warning is too soft. If this gate fails, the geometry-side spine remains fenced.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0253 · Gauge invariance of shape operator and σ_r; channel account shift in ker Σ** (proposition) — Hence the shape operator S is unchanged, **every σ_r is preserved**, and the channel account shifts inside `ker Σ`: C_r(g̃, H̃) − C_r(g, H) ∈ ker Σ (n=3: δκ_c + δκ_s + δκ_int = 0). [MEASURED] This is the true chart-change action: not scalar change, but zero-sum redistribution of channel account.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0254 · Gauge invariance of total curvature (PGP=0)** (proposition) — Because Pg=0, PGP=0. So the total curvature is unchanged.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-1033 · Gauge relation between graph-normalized defining functions** (formula) — F_D=-{1\over a}F_P+O(F_P^2), \qquad F_S=-{1\over b}F_P+O(F_P^2).
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0255 · Gauge shift Delta kappa_c** (formula) — \[\boxed{\Delta\kappa_c={6(2uv+uw+3vw+w)\over49},}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0256 · Gauge shift Delta kappa_int** (formula) — \[\boxed{\Delta\kappa_{int}=-{24uv+12uw+3u+36vw+13v+8w\over49}.}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0257 · Gauge shift Delta kappa_s** (formula) — \[\boxed{\Delta\kappa_s={12uv+6uw+3u+18vw+13v+2w\over49},}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0258 · Gauge transform of defining function** (definition) — The total shape operator is invariant under changing the defining function by a nonzero factor. Let \widetilde F=\mu F. On the surface F=0, after normalizing locally to \mu=1, \widetilde g=g, \qquad \widetilde H=H+G, \qquad G=ga^T+ag^T, \quad a=\nabla\log\mu.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0259 · Gauge transport law (defining-function gauge)** (definition) — A defining-function gauge `F̃ = μF` with `μ(x) = 1`, `a = ∇log μ(x)`, fixes the gradient and shifts the Hessian: g̃ = g, H̃ = H + gaᵀ + agᵀ. Because `Pg = 0`, `P(gaᵀ + agᵀ)P = 0`.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0260 · Gauge transport of channel triple** (proposition) — The reduction $\Sigma$ of §6 has a nontrivial kernel: the zero-sum plane for the Gaussian case. A channel representative is therefore gauge- and frame-relative, free to move inside the fibre over the fixed invariant. Concretely, while the graph-channel formula sets $\kint=0$ in any graph gauge, transport between graph sections of the same relation, or passage to a non-graph implicit gauge, moves weight between $\kc$, $\kint$ and $\ks$ along $\ker\Sigma$, with $\KG=\sigma_2$ held fixed. The interaction channel is therefore live precisely when the working gauge is not a graph gauge; the keystone of Appendix B exhibits an implicit relation whose entire curvature is carried by $\kint$.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0261 · Gauge transport of gradient and Hessian** (formula) — fixes the gradient and shifts the Hessian by \[ \boxed{ \widetilde g=g, \qquad \widetilde H=H+ga^T+ag^T. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0262 · Gauge transport on the keystone** (worked-result) — A defining-function gauge $\widetilde F=\mu F$ with $\mu(p)=1$ and $a=\nabla\log\mu(p)$ fixes the gradient and shifts the Hessian by \[ \widetilde g=g,\qquad \widetilde H=H+ga^{\mathsf T}+ag^{\mathsf T}. \] Writing the gauge vector as $a=(u,v,w)$ on the keystone surface above, the channels transport by the exact rational laws \begin{align*} \kc(u,v,w)&=\tfrac1{49}\bigl(12uv+6uw+18vw+6w-1\bigr),\\ \ks(u,v,w)&=\tfrac1{49}\bigl(12uv+6uw+3u+18vw+13v+2w+1\bigr),\\ \kint(u,v,w)&=-\tfrac1{49}\bigl(24uv+12uw+3u+36vw+13v+8w+3\bigr), \end{align*} and for every rational gauge vector \[ \kc(u,v,w)+\ks(u,v,w)+\kint(u,v,w)=-\tfrac3{49}. \] The channel triple therefore moves inside the affine zero-sum plane $\Delta\kc+\Delta\ks+\Delta\kint=0$ while the Gaussian curvature is held fixed, concretely realising the kernel of the reduction $\Sigma$ (§6) and the gauge transport of §7. The pure coupling channel is pinned, $\kc=-\tfrac1{49}$, exactly on the locus \[ w(u+3v+1)+2uv=0, \] so channel pinning is a structural condition on the gauge, not an accident: a generic gauge moves every channel, a special gauge fixes a chosen one.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-1641 · gauge-channel transport (cor:gauge)** (corollary) — The oriented shape operator and every $\sigma_r$ are fixed, while \[ C_r(\widetilde F)-C_r(F)\in\ker\Sigma_r. \] For $n=3,r=2$ this is \[ \delta\kc+\delta\kint+\delta\ks=0. \]
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0265 · Gauge-null channel direction** (formula) — but the channel vector moves along (\kappa_c,\kappa_s,\kappa_{int})=\lambda(1,1,-2). This is the gauge-null channel direction.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0266 · Gauge-renormalized defining function and gauge vector a** (definition) — For a gauge-renormalized defining function \[\widetilde F=\mu F,\] with \(\mu=1\) on the point, write \[a=\nabla\log \mu=(u,v,w).\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0268 · Gauge/chart invariance constraint on channel triple** (formula) — So any chart or gauge change preserving the represented surface may move the channel triple, but only inside the affine plane \[ \boxed{ \kappa_c+\kappa_s+\kappa_{int}=K_G. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0269 · Gauss equation and the tensor-level channel split** (theorem) — For `Σᵐ ⊂ (Mᵐ⁺¹, ḡ)`, unit normal ν, shape operator S, ambient curvature R̄: R^Σ = R̄ᵀ + S∧S, (S∧S)(X,Y,Z,W) = ⟨SX,Z⟩⟨SY,W⟩ − ⟨SX,W⟩⟨SY,Z⟩. `S∧S` (Kulkarni–Nomizu) is **bilinear in S**, so `S = S_c + S_s` lifts to a three-channel split of the entire extrinsic curvature **tensor**: S∧S = R_cc + R_int + R_ss, R_cc = S_c∧S_c, R_ss = S_s∧S_s, R_int = S_c∧S_s + S_s∧S_c. The reduction is therefore **not scalar-confined** — it is a (0,4)-tensor statement whose contractions give the scalar channels. Holds on all 81 tangent 4-tuples of a dim-3 hypersurface; a sample sectional curvature equals `κ_c+κ_int+κ_s` exactly.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0270 · Gaussian curvature K_G of the constraint surface (bordered Hessian formula)** (formula) — K_G = det(BH) / |gradF|^4, where BH is the 4x4 bordered Hessian matrix: BH = | 0 F_D F_S F_P | / | F_D F_DD F_DS F_DP | / | F_S F_SD F_SS F_SP | / | F_P F_PD F_PS F_PP |, and |gradF|^2 = F_D^2 + F_S^2 + F_P^2 is the squared gradient magnitude. The subscripts denote partial derivatives of the coupling equation F with respect to the system variables. The Gaussian curvature K_G is parameterisation-independent by Gauss's Theorema Egregium: it depends only on the intrinsic geometry of the constraint surface, not on how the system variables are measured, scaled, or parameterised.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0271 · Gaussian curvature vanishes at a=2** (worked-result) — At a = 2: - K_G = (a−2)²/(3c²) = 0
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-0272 · Gaussian curvature via bordered Hessian** (formula) — K_G = det(H*) / |∇F|⁴
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`

**U-0273 · Gaussian-Kronecker curvature K_GK** (definition) — Set r=m=n-1. The Gaussian-Kronecker curvature is K_{GK}=\sigma_{n-1}(S).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-1037 · General Euler contraction E_k formula** (formula) — More generally, \[ \mathcal E_k=-r^{\underline k}z \quad (k\ge 2). \]
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0275 · General floor k decomposition** (prediction) — Floor k | k | e_k | Components: k+1 | Interaction terms: k−1 | Independently verified? ❌ NO (k ≥ 3)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

**U-0276 · General mixed-discriminant form D_(p,q)** (formula) — The general mixed-discriminant form is: D_(p,q) = C(n−1,p) · Δ(Ŝ_c repeated p times, Ŝ_s repeated q times) p + q = n−1 where `Δ` is the symmetric mixed discriminant normalized by `Δ(M,…,M)=det(M)`.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0277 · General quadratic mixed surface setup** (construction) — For the general quadratic surface F=ax^2+by^2+cz^2+2fxy+2exz+2dyz-C, write H_{11}=2a, \quad H_{22}=2b, \quad H_{33}=2c, \quad H_{12}=2f, \quad H_{13}=2e, \quad H_{23}=2d.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0278 · General single-edge lemma: endpoint gauges preserve kappa_c** (lemma) — A pure gauge along either endpoint \(e_i\) or \(e_j\) adds a null vector tangent to the \(\Delta_c\)-level set. Hence \[\boxed{\delta\kappa_c(t e_i)=0,\qquad\delta\kappa_c(t e_j)=0}\] for all rational \(t\).
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0279 · General single-edge lemma: setup** (lemma) — Suppose a surface has, at the point, exactly one nonzero coupling edge \[H_{ij}=h,\] with \(H_{ik}=H_{jk}=0\), and let \(k\) be the remaining index. Then the base coupling vector has only one nonzero component: \[\nu_k=g_kh.\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0280 · Generalization discipline: unaggregated interaction sum** (formula) — For `n=3`, there is one interaction channel, so `κ_int` is unambiguous. For `n>3`, there are multiple interaction orders. Do not collapse them prematurely. The honest generalization is: K = κ_c + κ_s + Σ interaction_(p,q) Only after the separated interaction orders pass exact gates may a convenience aggregate be exposed.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0281 · Generalization to n>3: mixed-discriminant sum** (formula) — For a hypersurface in `ℝⁿ`, the tangent shape operator has dimension `(n−1)×(n−1)`: Ŝ = Ŝ_c + Ŝ_s By multilinearity of determinant in the columns: K = det(Ŝ_c + Ŝ_s) = Σ_{k=0}^{n−1} D_k where `D_k` is the sum of determinants obtained by choosing `k` columns from `Ŝ_c` and the remaining `n−1−k` columns from `Ŝ_s`.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0284 · Gradient Focusing metric K_G** (formula) — K_G = numerator / |g|⁴.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`

**U-0285 · Gradient invariance on the point** (formula) — \[\widetilde g=g,\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0286 · Gradient irreducibility theorem** (theorem) — The gradient of F — which defines the normal to the constraint surface and therefore the tangent plane on which curvature is measured — enters the coupling curvature κ_c as a free variable that cannot be eliminated by any choice of formulation. ... the coupling curvature on a surface is the cross-section of the ambient coupling tensor projected onto the tangent plane, and the tangent plane's orientation is an intrinsic part of the measurement. No decomposition, no change of coordinates, and no alternative formulation can separate the "what" (the coupling) from the "where" (the surface orientation) [Lloyd, 2026d, Theorem 4].
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0288 · Gradients of Δ_c and Δ_s in phase coordinates** (formula) — \nabla_\nu\Delta_c=4\nu-2(\mathbf1\cdot\nu)\mathbf1, \qquad \nabla_w\Delta_s=w-(\mathbf1\cdot w)\mathbf1.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0289 · Gradients of Δ_m in phase coordinates** (formula) — \nabla_\nu\Delta_m=2w, \qquad \nabla_w\Delta_m=2\nu.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0290 · Graph-channel curvature formula (kappa_c, kappa_s, kappa_int)** (formula) — Q=1+\alpha^2+\beta^2, \boxed{ \kappa_c=-{M^2\over Q^2}, \qquad \kappa_s={LN\over Q^2}, \qquad \kappa_{int}=0, }
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0291 · Graph-channel formula** (formula) — For any local graph $z=h(x,y)$ with $\alpha=h_x,\ \beta=h_y$, $L=h_{xx},\ M=h_{xy},\ N=h_{yy}$ and $Q=1+\alpha^2+\beta^2$, \[ \kc=-\frac{M^2}{Q^2},\qquad \ks=\frac{LN}{Q^2},\qquad \kint=0,\qquad \KG=\frac{LN-M^2}{Q^2}. \] Every graph-normalised output chart therefore has zero graph-channel interaction; interaction reappears in non-graph implicit gauges or under gauge transport between graph sections (§7).
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0294 · H_c (coupling mean-curvature term)** (formula) — H_c = −g^T H_c g / (2|g|³)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`

**U-0295 · H_s (self mean-curvature term)** (formula) — H_s = (|g|² tr(H_s) − g^T H_s g) / (2|g|³)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`

**U-0296 · Hamerly et al. self-configuration error scaling law** (formula) — the residual matrix error after self-configuration scales as ε_c = (2/3)Nσ², where N is the mesh dimension and σ is the splitting ratio standard deviation. The fraction of achievable unitary transformations collapses exponentially as exp(−N³σ²/3). At σ = 5% (typical for broadband couplers), practical computation degrades beyond approximately N = 64.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0297 · Harmonisation via Reparameterisation (power-law fit, quantile matching)** (construction) — If the direct comparison reveals significant mismatch: (a) Power-law reparameterisation: fit a power-law mapping delta_1 = a · delta_2^b between the two systems' parameterisation variables. The parameters (a, b) characterise the rate difference between the systems. (b) Optimal monotonic reparameterisation (quantile matching): for each normalised profile value v in [0, 1], find the parameterisation values delta_1 and delta_2 at which the respective profiles equal v. The resulting mapping delta_1(delta_2) is the optimal monotonic reparameterisation. Apply this mapping and recompute the residual.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0298 · Healthy baseline and detection threshold definition** (definition) — The healthy baseline is K_G ≈ 0 (with a small systematic offset from the vanishing gradient at r = 0.5). The detection threshold is determined by the measurement noise floor and the minimum splitting ratio error of concern.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0300 · Hessian diagonal/self and off-diagonal/coupling split** (definition) — H_s = diag(H₁₁,H₂₂,H₃₃) H_c = H − H_s So: tr(H_c) = 0 tr(H_c H_s) = 0 This split is **basis-relative**. That is not a defect here; it is the point. The physical sensor/channel basis is the diagnostic basis. Only the sum `K_G` is intrinsic. The channels are explanatory coordinates, not coordinate-free curvature invariants.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0301 · Hessian gauge transport law** (formula) — \[\boxed{\widetilde H=H+ga^T+ag^T.}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0302 · Hessian structure argument (proof)** (proposition) — The Hessian of F = x_n − f(x₁, ..., x_{n-1}) has a zero n-th row and n-th column (except for the diagonal entry H_nn which is also zero for explicit surfaces). This structure causes all H_c · H_s cross-products to vanish, yielding κ_int = 0 exactly.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`

**U-1049 · Hessian structure for explicit surfaces F = z − f(x,y)** (construction) — For any constraint of the form F(x,y,z) = z − f(x,y) = 0, the interaction curvature vanishes exactly. This is because the Hessian has the structure: H = | −f_xx −f_xy 0 | | −f_xy −f_yy 0 | | 0 0 0 | The zero third row/column makes the H_c·H_s cross-products vanish in the interaction formula. This means the windowed time-series decomposition (which fits P = f(D,S)) always gives a clean two-way split with no ambiguity.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-1050 · Holonomy Taylor tower** (formula) — \Delta_{h,k}f = \sum_{i,j\ge 1}{h^ik^j\over i!j!}\partial_x^i\partial_y^jf.
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-1051 · Homogeneous-degree Euler identities for E1,E2,E3** (proposition) — If `f` is homogeneous of degree `r`, then on the graph `z=f(x,y)`: \[ \mathcal E_1=(1-r)z, \] \[ \mathcal E_2=-r(r-1)z, \] \[ \mathcal E_3=-r(r-1)(r-2)z. \]
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0305 · Honest general statement: intrinsic = ambient + extrinsic** (formula) — Honest general statement: intrinsic curvature = ambient (input; exact-ℚ; irreducible by nonlinearity) + extrinsic (fully channelised — tensor §14.1, Lovelock scalars §14.2; exact-ℚ on even rungs §14.3).
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0310 · I.4 A_c keystone anchor (THE GATE)** (worked-result) — On `F = D²+DS+P²−3` at `(1,1,1)`: `κ_c^(P,D,S) = (−25/196, −1/441, −1/49)`, `A_c = 42793/1555848`. Every downstream instrument is gated against this exact value. `[computer-verified]`. CALC-02/15a.
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0316 · Identification of pure-channel terms D_{n-1}, D_0** (definition) — Thus: D_{n−1} = κ_c pure coupling D_0 = κ_s pure self 0<k<n−1 = interaction channels
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0318 · Informal Claim 10: cross-domain validation** (construction) — The method of claim 1, further comprising cross-domain validation by comparing the photonic constraint surface K_G profile against K_G profiles from unrelated physical systems using the cross-domain equivalence method, to confirm the diagnostic measures genuine constraint geometry.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0319 · Informal Claim 11: fault localization system** (construction) — A system for localizing splitting ratio faults in a photonic computing mesh, comprising: a photonic test interface configured to sequentially isolate individual MZIs; a computational processor configured to compute the Gaussian curvature of the coupled-mode constraint surface for each MZI; and a diagnostic output module configured to report faulty components and their inferred splitting ratio errors.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0320 · Informal Claim 12: continuous monitoring configuration** (construction) — The system of claim 11, configured for continuous monitoring during mesh operation, wherein the K_G diagnostic is periodically computed during maintenance windows to detect progressive splitting ratio drift.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0321 · Informal Claim 13: mesh reconfiguration integration** (construction) — The system of claim 11, integrated with mesh reconfiguration protocols, wherein detection of a component fault triggers re-routing of computational paths around the degraded component.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0322 · Informal Claim 1: fault localization method** (construction) — A method for localizing splitting ratio faults in individual Mach-Zehnder interferometers within a photonic computing mesh, comprising: (a) for each MZI in the mesh, computing the Gaussian curvature K_G of the coupled-mode theory constraint surface at the MZI's operating point; (b) comparing the computed K_G against a healthy baseline derived from the K_G = 0 symmetry condition at the design splitting ratio; (c) identifying an MZI as faulty when its K_G deviation from baseline exceeds a threshold determined by the measurement noise floor.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0324 · Informal Claim 2: bordered Hessian computation** (construction) — The method of claim 1, wherein the Gaussian curvature is computed via the bordered Hessian determinant of the coupled-mode constraint equation divided by the fourth power of the gradient magnitude.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0326 · Informal Claim 3: symmetry-derived healthy baseline** (construction) — The method of claim 1, wherein the healthy baseline is derived from a symmetry property of the MZI constraint equation: the vanishing of the derivative of the splitting function 4r(1−r) at r = 0.5, which renders K_G = 0 as the unique geometric signature of a perfect 50:50 beam splitter.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0328 · Informal Claim 4: exact invariance under output perturbation** (construction) — The method of claim 1, wherein the diagnostic is exactly invariant under perturbations of the measured output power due to the linear participation of the output variable in the constraint equation, such that imperfect isolation of adjacent MZIs during testing does not affect the computed K_G.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0330 · Informal Claim 5: isolation protocol** (construction) — The method of claim 1, further comprising an isolation protocol in which, for each MZI under test, all other MZIs in the mesh are set to a pass-through configuration while the test MZI operates at a diagnostic phase, and the cross-port power transfer is measured to determine the operating point for K_G computation.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0332 · Informal Claim 6: detection threshold tied to scaling law** (construction) — The method of claim 1, wherein the detection threshold corresponds to a splitting ratio error at which individual component errors begin to dominate the mesh error budget under a scaling law relating residual matrix error to mesh dimension and splitting ratio variance.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0334 · Informal Claim 7: known-good-die screening application** (construction) — The method of claim 1, applied to screening photonic computing mesh components during manufacturing, wherein the K_G diagnostic is used to implement known-good-die selection by accepting components with K_G within the healthy baseline tolerance and rejecting components with K_G exceeding the fault threshold.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0336 · Informal Claim 8: general directional coupler fault types** (construction) — The method of claim 1, wherein the K_G diagnostic is applied to the general coupled-mode theory constraint surface F(κ, Δβ, R) = 0 to detect gap errors, cladding voids, thermal drift, and combined faults in directional couplers, each fault type producing a distinct K_G signature.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0339 · Interaction curvature κ_int** (formula) — κ_int | Interaction curvature | (2g^T H_c H_s g − tr(H_s)(g^T H_c g)) / |g|⁴ | Cross-talk between coupling and self on the tangent plane
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0341 · Invariance of \(\sigma_r\) under gauge; channel shift lies in \(\ker\Sigma\)** (theorem) — Therefore every total elementary curvature \(\sigma_r\) is preserved, while the channel account may change: \[ \boxed{ C_r(\widetilde g,\widetilde H)-C_r(g,H)\in\ker\Sigma. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0342 · Invariance of total K_G under gauge** (corollary) — \[\boxed{\kappa_c(u,v,w)+\kappa_s(u,v,w)+\kappa_{int}(u,v,w)=-{3\over49}}\] for every rational gauge vector \((u,v,w)\).
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0345 · Invariant quotient \(C_r/\ker\Sigma\cong\sigma_r\)** (corollary) — Thus the invariant object is the quotient \[ \boxed{ C_r/\ker\Sigma\cong \sigma_r, \qquad \ker\Sigma= \{\delta C_r:\sum\delta\kappa_{r;p,q}=0\}. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-1065 · Isotropic test surface F at (1,1,1)** (construction) — the isotropic surface F = x₁² + x₂² + x₃² + a(x₁x₂ + x₂x₃ + x₃x₁) − 3 at (1,1,1)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-0350 · Isotropy Ratio R** (formula) — The isotropy ratio R is computed from the unit normal vector n = gradF / |gradF| as: R = 1 - min(n_i^2) / max(n_i^2), where n_i are the components of the unit normal vector. The isotropy ratio measures how symmetrically the three system components participate in the coupling at the operating point: - R near zero indicates all three components participate equally (symmetric coupling); - R near one indicates one component is effectively decoupled from the other two (asymmetric coupling, indicating a "linear passenger" that enters the coupling equation linearly while the other two enter nonlinearly).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0355 · K_G at (1,1,1) for monomial hypersurface** (formula) — At (1,1,1), this reduces to q=a^2+b^2+c^2, K_G=\frac{abc(a+b+c)}{(a^2+b^2+c^2)^2}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0356 · K_G closed form / three-term curvature decomposition (CALC-01)** (formula) — kappa_c (t^2) = -1/49; kappa_int (t*u) = -3/49; kappa_s (u^2) = +1/49; K_G = kappa_c + kappa_int + kappa_s = -3/49
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0357 · K_G for additive Fermat-type surface** (formula) — With g_x=Aa x^{a-1},\quad H_{xx}=Aa(a-1)x^{a-2}, and analogously for y,z, K_G= \frac{ g_x^2H_{yy}H_{zz} +g_y^2H_{xx}H_{zz} +g_z^2H_{xx}H_{yy} }{(g_x^2+g_y^2+g_z^2)^2}. This includes spheres, ellipsoids in implicit diagonal form, paraboloids, and rational superquadrics whenever the evaluated powers stay in the exact account class.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0358 · K_G invariance vs channel allocation (general principle)** (corollary) — \[\boxed{\text{gauge changes do not alter }K_G,\text{ but act nontrivially on the channel allocation.}}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0359 · K_G total for monomial hypersurface** (formula) — K_G= \frac{abc(a+b+c)}{x^2y^2z^2q^2}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0360 · K_{0,3} via Newton identities** (formula) — K_{0,3}=\frac{b_1^3-3b_1b_2+2b_3}{6}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0361 · K_{1,2} via Newton identities** (formula) — K_{1,2}=\frac{a_1b_1^2-a_1b_2-2b_1c+2e}{2}
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0362 · K_{2,1} via Newton identities** (formula) — K_{2,1}=\frac{a_1^2b_1-2a_1c-b_1a_2+2d}{2}
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0363 · K_{3,0} via Newton identities** (formula) — K_{3,0}=\frac{a_1^3-3a_1a_2+2a_3}{6}
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0364 · K_{GK;p,q} channel pieces** (formula) — K_{GK;p,q}=\frac{[t^pu^q]\mathcal K(t,u)}{q^{(n+1)/2}}, \qquad p+q=n-1.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0365 · kappa_c in terms of Delta_c** (formula) — Since \[\kappa_c=-{\Delta_c\over |g|^4},\] this gives the exact gauge law for \(\kappa_c\).
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0366 · Kappa_c-pinning condition** (definition) — The pure coupling channel is preserved exactly when \[\Delta\kappa_c=0.\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0378 · Keystone discriminator preview** (worked-result) — F = x₁² + x₁x₂ + x₃² − 3, p = (1,1,1) κ_c = −1/49 κ_s = +1/49 κ_int = −3/49 K_G = −3/49 Here `κ_c` and `κ_s` cancel exactly. The surviving curvature is interaction curvature.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0384 · Keystone surface and evaluation point** (construction) — \[K_G=\kappa_c+\kappa_s+\kappa_{int}\] for the keystone surface \[F=x_1^2+x_1x_2+x_3^2-3\] at \((1,1,1)\)
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0386 · KGThreeChannelPayload result carrier** (definition) — @dataclass(frozen=True) class KGThreeChannelPayload: surface_id: str point: tuple gradient: tuple hessian: tuple q: Fraction bordered_det: Fraction delta_c: Fraction delta_s: Fraction delta_m: Fraction kappa_c: Fraction kappa_s: Fraction kappa_int: Fraction K_G: Fraction checks: dict scope: str provenance: object
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-1100 · Lifted Compatibility Hypersurface** (construction) — **Lifted Compatibility Hypersurface:** Define F_joint(x₁, ..., xₙ, X) = Σᵢ Fᵢ(x)² − X². The zero set M = {(x, X) : F_joint = 0} is a codimension-1 object in Rⁿ⁺¹. X measures total residual mismatch: X² = Σ Fᵢ². Compatibility points are where X = 0.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0402 · lloyd_diagnose decomposition output fields** (definition) — kappa_coupling: κ_c — curvature from inter-variable coupling; kappa_self: κ_s — curvature from individual nonlinearity; kappa_interaction: κ_int — coupling-self interaction on tangent plane; sum: κ_c + κ_s + κ_int (should equal K_G); cross_derivatives: All H_ij (i≠j) with variable-name labels; coupling_graph: Edge list, edge count, possible edges, closure status; dominant_source: "coupling", "self", "interaction", or "none"; coupling_fraction: |κ_c| / (|κ_c| + |κ_s| + |κ_int|); coupling_ratio: κ_c / K_G (gradient-scaling invariant, Section 10.2); self_ratio: κ_s / K_G; interaction_ratio: κ_int / K_G
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0836 · Local degree recovery r=E2/E1** (corollary) — If `r\neq 1`, then the degree is locally recoverable by \[ r={\mathcal E_2\over \mathcal E_1}. \]
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-1102 · Local graph jets and induced (g,H)** (construction) — z=h(x,y), with first jet \alpha=h_x, \qquad\beta=h_y, and second jet L=h_{xx}, \qquad M=h_{xy}, \qquad N=h_{yy}, the graph defining function is F=z-h(x,y). Then g=(-\alpha,-\beta,1), \qquad H=\begin{pmatrix}-L&-M&0\\-M&-N&0\\0&0&0\end{pmatrix}.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0408 · Lorentzian classification of pure coupling metric** (proposition) — The pure coupling metric is 2I-J, where J is the all-ones matrix. Its eigenvalues are 2,2,-1, so the pure coupling channel is Lorentzian: \Delta_c>0: spacelike coupling, \kappa_c<0; \Delta_c=0: lightlike coupling, \kappa_c=0 despite possible nonzero coupling Hessian; \Delta_c<0: timelike coupling, \kappa_c>0.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0409 · Lorentzian quadratic form for pure coupling channel \(\Delta_c\)** (corollary) — Then \[ \boxed{ \Delta_c=\nu^T(2I-\mathbf1\mathbf1^T)\nu, } \] so the pure coupling channel is governed by a Lorentzian quadratic form.
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-1110 · Master Classification Table** (worked-result) — | System | k | Dim | Signature | H_XX | Rank | Aspect | Edges | Domain | |--------|---|-----|-----------|------|------|--------|-------|--------| | Schwarzschild ISCO | 2→3 | 5D | +++−0 | −2 | 4 | 565 | 3/3 | GR | | Schwarzschild photon | 2 | 4D | ++−0 | −2 | 3 | 2.9 | 2/3 | GR | | Morris-Thorne throat | 2 | 4D | ++−0 | −2 | 3 | 3.8 | 3/3 | GR | | Kerr photon pro (a=0.9) | 2 | 4D | ++−0 | −2 | 3 | 2.4 | 3/3 | GR | | Kerr photon ret (a=0.9) | 2 | 4D | ++−0 | −2 | 3 | 3.6 | 3/3 | GR | | Kerr ISCO pro (a=0.9) | 3 | 5D | +++−0 | −2 | 4 | 51.7 | 6/6 | GR | | Kerr ISCO ret (a=0.9) | 3 | 5D | +++−0 | −2 | 4 | 2139 | 6/6 | GR | | **Rayleigh-Bénard (Ta=0)** | **2** | **4D** | **++−0** | **−2** | **3** | **176.5** | **2/3** | **Fluid** | Total verification: 327 points across 4 physics domains (3 spacetimes + 1 Navier-Stokes), zero exceptions to the theorem. Breakdown: 7 single-spin classifications + 312 spin-sweep points (78 per branch × 2 branches × 2 orbit types) + 8 rotation-sweep points = 327.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0410 · Mean curvature H of the constraint surface** (formula) — H = (|gradF|^2 · trace(H_F) - gradF^T · H_F · gradF) / (2 · |gradF|^3), where H_F is the 3x3 Hessian matrix of second partial derivatives of F.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0411 · Method 2: Recursive Self-Audit (Closure Diagnostic) procedure** (construction) — The recursive self-audit comprises: Level 0: Compute the primary diagnostic (K_G, H, R, and profile characteristics) on the original constraint surface. Level n (n greater than or equal to 1): Identify three quantities from the Level n-1 outputs as a new triple. Construct the constraint relating these three quantities. Compute K_G on this meta-constraint surface. This produces the Level n diagnostic value. Termination: The recursion terminates when |K_G^n - K_G^(n-1)| falls below a specified tolerance, indicating no new non-trivial geometric content is being extracted.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0413 · Method 4: Cross-Domain Equivalence Detection — Profile Extraction** (construction) — Two systems with different physical implementations may share the same underlying coupling geometry. The cross-domain equivalence method detects such shared structure by comparing the geometric profiles of the two systems' constraint surfaces. For each system, compute the K_G profile as a function of a common parameterisation variable (for example, distance from a critical point, operating condition, or normalised input level). Normalise each profile to the range [0, 1] by dividing by the maximum value.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0415 · Minimal exact-ℚ reference implementation (kg_three_channel_from_gH)** (construction) — from fractions import Fraction as Q def kg_three_channel_from_gH(g, H): """Exact three-channel signed Gaussian curvature for n=3....""" g1, g2, g3 = map(Q, g) H11 = Q(H[0][0]); H22 = Q(H[1][1]); H33 = Q(H[2][2]) H12 = Q(H[0][1]); H13 = Q(H[0][2]); H23 = Q(H[1][2]) q = g1*g1 + g2*g2 + g3*g3 if q == 0: raise ValueError("singular stratum: gradient is zero, K_G undefined") den = q*q delta_c = (g1*g1*H23*H23 + g2*g2*H13*H13 + g3*g3*H12*H12 - 2*g1*g2*H13*H23 - 2*g1*g3*H12*H23 - 2*g2*g3*H12*H13) delta_s = -(g1*g1*H22*H33 + g2*g2*H11*H33 + g3*g3*H11*H22) delta_m = 2*(g1*g2*H12*H33 + g1*g3*H13*H22 + g2*g3*H11*H23) kappa_c = -delta_c / den kappa_s = -delta_s / den kappa_int = -delta_m / den K_G = kappa_c + kappa_s + kappa_int bordered_det = delta_c + delta_s + delta_m assert K_G == -bordered_det / den return {"K_G": K_G, "kappa_c": kappa_c, "kappa_s": kappa_s, "kappa_int": kappa_int, "delta_c": delta_c, "delta_s": delta_s, "delta_m": delta_m, "bordered_det": bordered_det, "q": q}
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0419 · Monomial hypersurface F=x^a y^b z^c-1** (construction) — Consider F=x^a y^b z^c-1 at a regular point on the surface, with positive integer exponents and nonzero coordinates. On F=0, define q=\left(\frac{a}{x}\right)^2+ \left(\frac{b}{y}\right)^2+ \left(\frac{c}{z}\right)^2.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0423 · Multi-domain (domain-independent module) embodiment** (construction) — In a further embodiment, the system is configured for multiple engineering domains (electrical, mechanical, chemical, industrial) by providing domain-specific implementations of the coupling operation ⊕ and its inverses, while the transposition engine, invariant evaluation, coupling kernel computation, and fault classification modules remain domain-independent.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-1112 · MZI constraint equation** (formula) — F(r, θ, T) = T − 4r(1−r) · sin²(θ/2) = 0
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`

**U-0427 · n-variable floor and diagnostic channel count** (formula) — For an n-variable system: n−1 floors total, n(n+1)/2 − 1 total diagnostic channels.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

**U-0429 · n=3 explicit-surface curvature decomposition (F = z − f(x,y))** (formula) — κ_c = −f_xy² / (1 + f_x² + f_y²)² κ_s = f_xx · f_yy / (1 + f_x² + f_y²)² κ_int = 0 (exact, by structure) K_G = κ_c + κ_s
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/Interaction Curvature Vanishes on Explicit Surfaces.md`

**U-0430 · n=3 specialisation (flat case)** (formula) — K_G = κ_c + κ_s + κ_int, ker Σ = {(a,b,c) : a+b+c = 0}.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0431 · n=3 specialization of K_GK channels** (example) — For n=3, this gives K_{GK;2,0}=\kappa_c, \qquad K_{GK;1,1}=\kappa_{int}, \qquad K_{GK;0,2}=\kappa_s.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0438 · n=4 four-piece K_GK decomposition** (example) — For n=4, this gives four pieces: K_{GK}=K_{3,0}+K_{2,1}+K_{1,2}+K_{0,3}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0445 · Negative tests M1-M10** (construction) — The test suite should include mutations proving that these fail: M1. Replace signed K_G with a non-negative square/proxy. M2. Return K_G without returning κ_c, κ_s, κ_int. M3. Use the naive mirrored κ_s formula. M4. Drop Δ_m. M5. Flip the bordered-Hessian sign. M6. Treat rank(H_s) > 0 as implying κ_s ≠ 0. M7. Treat H_c = 0 / H_s = 0 cases as generic rather than pure-case reductions. M8. Allow float tolerance to mask a rational mismatch. M9. Compute g,H by hand in the real path rather than through typed differentiation primitives. M10. Promote eval-tier success directly to substrate without provenance review. The keystone row should kill M1, M2, M4, and M5. The cone row should kill M6. A deliberately chosen self-curved surface should kill M3.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0447 · Nonlinear (diode) instantiation of the coupling** (formula) — In nonlinear systems (e.g., semiconductor junctions), the coupling takes the form of the device characteristic equation (e.g., I = I_0(e^{V/V_T} - 1) for a diode).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0449 · Nonlinearity parameter κ** (formula) — The nonlinearity parameter (κ): Computed as the deviation of the measured coupling from its linearised approximation: κ = ‖⊕ − ⊕_lin‖, where ⊕_lin is the best linear approximation to the coupling at the measured operating point.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0450 · Normalized channel curvatures \(\kappa_{r;p,q}\)** (definition) — Then the normalized channel curvatures are \[ \kappa_{r;p,q}=\frac{\widehat\kappa_{r;p,q}}{q^{(r+2)/2}}, \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0451 · Normalized channel curvatures and canonical elementary curvature invariant** (formula) — κ_{r;p,q} = κ̂_{r;p,q} / q^{(r+2)/2} σ_r = Σ_{p+q=r} κ_{r;p,q} = Ĉ_r(1,1) / q^{(r+2)/2}.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0455 · Numerical Verification (Canonical Surface)** (worked-result) — F = x₁² + x₁x₂ + x₃² − 3 at (1,1,1): H_c = −3/(14√14) ≈ −0.0572703 H_s = 15/(14√14) ≈ 0.2863513 H_c + H_s = 6/(7√14) ≈ 0.2290811 = H ✓
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Floor1_Mean_Curvature_Decomposition/Mean Curvature Decomposition.md`

**U-0458 · Off-diagonal Hessian gauge shift** (formula) — Under gauge \(a=(a_1,a_2,a_3)\), the off-diagonal Hessian entries shift by \[H'_{ij}=H_{ij}+g_i a_j+a_i g_j.\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0461 · Operating Envelope Constraint OE-5** (construction) — Filed as Operating Envelope Constraint OE-5 (note: this OE-5 is distinct from the decomposition coordinate-dependence OE-5). Every regression-fitted constraint surface in the existing TEP/CMAPSS pipelines is a Monge patch and cannot access the regime where both κ_c > 0 and κ_s > 0. Physics-derived implicit constraint equations are required for full hierarchy diagnostics including any AF-related monitoring.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-0462 · Opposite-vertex gauge shift of Delta_c** (formula) — A pure gauge along the opposite vertex \(e_k\) generally changes \(\kappa_c\) linearly: \[\boxed{\delta\Delta_c=-4t\,g_i g_j g_k h,}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0463 · Opposite-vertex gauge shift of kappa_c** (formula) — and therefore \[\boxed{\delta\kappa_c={4t\,g_i g_j g_k h\over |g|^4}.}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0469 · P_1 power trace** (formula) — P_1=t\operatorname{tr}A+u\operatorname{tr}B.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0470 · P_2 power trace** (formula) — P_2=t^2\operatorname{tr}A^2+2tu\operatorname{tr}(AB)+u^2\operatorname{tr}B^2.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0471 · P_3 power trace** (formula) — P_3=t^3\operatorname{tr}A^3 +3t^2u\operatorname{tr}(A^2B) +3tu^2\operatorname{tr}(AB^2) +u^3\operatorname{tr}B^3.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0472 · P_4 power trace** (formula) — P_4={}t^4\operatorname{tr}A^4 +4t^3u\operatorname{tr}(A^3B) +4tu^3\operatorname{tr}(AB^3) +u^4\operatorname{tr}B^4 +4t^2u^2\operatorname{tr}(A^2B^2) +2t^2u^2\operatorname{tr}(ABAB).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0473 · Parity law** (proposition) — The normalization exponent `(r+2)/2` is an **integer when r is even and a half-integer when r is odd**. Therefore: r even → σ_r ∈ ℚ (rational; even-order curvature) r odd → σ_r ∈ ℚ(√q) (carries √q; odd-order curvature) `Ĉ_r(1,1)` (the numerator) is always rational; the √q enters only through `q^{(r+2)/2}`.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0475 · Parity law extended to the ambient** (proposition) — > **Parity law, extended to the ambient:** even-order curvature — intrinsic *and* ambient — lies in ℚ for a rational metric; the √q sector is exactly the odd-order, extrinsic-only part. And the Gauss–Lovelock tower uses **only even** σ_{2j} — because Riemann ~ S∧S carries *two* shape factors, every intrinsic scalar carries an even number of S-factors. **The §4 parity law IS the Lovelock parity.**
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0477 · Part 1 — κ_int vanishing (D-6)** (theorem) — **Part 1 (PROVEN — D-6):** κ_int = 0 identically. This is a theorem. See `Tier_1_Proven/D6_Interaction_Vanishing_Explicit_Surfaces/`.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-0478 · Part 2 — sign constraint on κ_c and κ_s** (corollary) — **Part 2 (Corollary of Monge formula):** κ_c and κ_s cannot both be positive. Specifically: ... Since κ_c ≤ 0 always on a Monge patch, κ_c and κ_s cannot both be positive.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-0507 · Part VIII — Parity law** (theorem) — ``` σ_even ∈ ℚ , σ_odd ∈ ℚ(√q) (= Lovelock parity) ``` The even scalar curvature is rational; the mean-curvature / odd orders carry one factor `√q` (the unit normal). It is the `q^((r+2)/2)` normalization, not a deep arithmetic fact; invisible to the squared anisotropy invariant `A_c^(r)` (rational at every order). Two *distinct* by-r parities exist: this **field parity** (CALC-15) and Campaign H's **O-parity** (degree-r in the carrier O — the injectivity-load-bearing one, CALC-17). `[proven]` (`DBP_Curvature_Role_Reduction.md` §4). Discharges anisotropy §8.
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0512 · Perfect coupling-self balance at a=2** (formula) — κ_c = κ_s = 4/(3c²) — perfect coupling-self balance
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-0513 · Pinning surface equation (expanded)** (formula) — \[\boxed{2uv+uw+3vw+w=0.}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0514 · Pinning surface equation (factored)** (formula) — \[\boxed{w(u+3v+1)+2uv=0.}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-1162 · Polynomial factorization of F at a=2** (formula) — Polynomial factors: F = (x₁ + x₂ + x₃)² − 3
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Essential_Dimension_Collapse_AF/Essential Dimension Collapse at AF Saturation.md`

**U-0516 · Power traces P_k(t,u)** (definition) — The power traces P_k(t,u)=\operatorname{tr}(tA+uB)^k carry the noncommutative channel information. Because trace is cyclic, words collapse into cyclic classes.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0524 · Promotion checklist** (construction) — The geometry-side fence can only be reconsidered after all are true: [ ] Exact monomial n=3 implementation exists in eval tier. [ ] Gradient/Hessian are produced by typed primitives, not hand-supplied in the native path. [ ] Retrodiction gate passes exactly in ℚ. [ ] Independent bordered-Hessian determinant cross-check passes. [ ] Shape-operator closed forms match monomial forms on randomized exact rational cases. [ ] Negative tests fail the known bad substitutes. [ ] Singular strata refuse loudly. [ ] Basis-dependence caveat is present in docs. [ ] HR138 is relabelled as κ_c-special-case evidence. [ ] Theorem 8.1 is not frozen until the full three-channel gate passes. [ ] Substrate promotion is separately signed off. The shorter strategic sentence: The native geometry object is not a scalar upgrade; it is a provenance-bearing, signed, exact-ℚ, three-channel observable whose keystone proof is the −3/49 interaction regime.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0529 · Property 1 — Bilinearity** (definition) — Property 1 — Bilinearity: For fixed Directive, the map from Substrate to Product is linear, and vice versa.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0530 · Property 2 — Well-posedness** (definition) — Property 2 — Well-posedness: There exists a domain-specific condition C under which the coupling is injective in each argument (i.e., different inputs produce different outputs). In electrical systems, the well-posedness condition is that impedance is neither zero (short circuit) nor infinite (open circuit).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0531 · Property 3 — Completeness** (definition) — Property 3 — Completeness: Under the well-posedness condition, knowledge of any two components of the triple uniquely determines the third (up to equivalence class).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0532 · Property 4 — Invariant preservation** (definition) — Property 4 — Invariant preservation: There exist quantities computable from the triple that depend only on the coupling relationship as a whole, not on which component is being solved for.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0533 · Property 5 — Coupling dependence** (definition) — Property 5 — Coupling dependence: The Product cannot be constructed from the Directive or Substrate alone; it requires the active coupling of both.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0534 · Proposed Five-Fault Taxonomy** (definition) — 1. **Coupling fault** — κ_c changes via cross-derivative shift 2. **Self fault** — κ_s changes via diagonal Hessian shift 3. **Interaction fault** — κ_int changes via joint coupling-self shift 4. **Gradient modulation** — gradient drifts but Hessian structure fixed 5. **Gradient focusing** — |g| minimises at fixed numerator (NEW)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_3_Hypotheses/Gradient_Focusing_Classification/Gradient Focusing Classification.md`

**U-1180 · Proposition (Universal Singularity Structure)** (proposition) — Let p be a regular compatibility point and q = (p, 0) ∈ Rⁿ⁺¹. **(i)** q is a singular point of M: ∇F_joint(q) = 0. **(ii)** The Hessian H = ∇²F_joint(q) has block structure: ``` H = [ 2 JᵀJ 0 ] [ 0 -2 ] ``` **(iii)** H has rank k+1, nullity n−k, and signature: k positive eigenvalues (from singular values of J), 1 negative eigenvalue (= −2, the X-direction), (n−k) zero eigenvalues (kernel of JᵀJ). **(iv)** Local geometry near q is a cone: −u₀² + σ₁²v₁² + σ₂²v₂² + ... + σₖ²vₖ² = 0, with ellipsoidal cross-section axes ∝ 1/σᵢ, extruded along (n−k) null directions. **(v)** The negative eigenvalue is exactly −2, independent of Fᵢ, n, k, or p. Proof sketch: (i) ∂F_joint/∂xⱼ = 2 Σᵢ Fᵢ · ∂Fᵢ/∂xⱼ and ∂F_joint/∂X = −2X. At q, all Fᵢ = 0 and X = 0, so gradient vanishes. (ii) ∂²F_joint/∂xⱼ∂xₗ = 2 Σᵢ [(∂Fᵢ/∂xⱼ)(∂Fᵢ/∂xₗ) + Fᵢ · ∂²Fᵢ/∂xⱼ∂xₗ]. At q, Fᵢ = 0, so H_spatial = 2JᵀJ. Cross terms ∂²/∂xⱼ∂X = 0. ∂²/∂X² = −2. (iii) JᵀJ has rank k (since J has rank k). Full H has k positive + 1 negative + (n−k) zero eigenvalues. Rank = k+1. (iv) Direct from quadratic form of H in principal coordinates. (v) ∂²(ΣFᵢ² − X²)/∂X² = −2 universally.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0536 · Provenance obligations checklist** (construction) — A native V4/Cella computation must record: surface expression/source point V4 primitive used for gradient V4 primitive used for Hessian Hessian split operation bordered determinant operation channel determinant components final additivity check exact-ℚ equality checks trace/provenance id The result is `substrate_derived` only if the observable can be traced through these primitives. A mathematically correct formula pasted into the repo is still merely a named-equation fallback if the provenance chain is absent.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0546 · QSqrt exact carrier for the radical (odd) sector** (construction) — `QSqrt` is implemented and gate-certified (14/14 ×2), so odd-order invariants are now exactly computable in the engine for the first time.
Source: `cella:archive/pre-canon/LEADS.md`

**U-0549 · rank(H_c) ≥ 2 Lemma** (lemma) — For any nonzero symmetric matrix M ∈ Sym(n, ℝ) with zero diagonal entries (M_ii = 0 for all i), the rank of M is at least 2.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/Rank_Hc_Lemma/(H_c) ≥ 2 Lemma.md`

**U-0550 · Rational sheet for w on the pinning surface** (formula) — When \(u+3v+1\neq0\), this gives the rational sheet \[\boxed{w=-{2uv\over u+3v+1}.}\]
Source: `cella:archive/Reference_Material/papers/current/Gauge_Channel_Transport_Law.md`

**U-0557 · Reduction map Σ and ker Σ** (definition) — The channel vector `C_r = (κ_{r;r,0}, …, κ_{r;0,r})` has the **reduction map** Σ : C_r ↦ Σ κ_{r;p,q} = σ_r, ker Σ = { δC_r : Σ δκ_{r;p,q} = 0 }. > **The channel decomposition is not itself an intrinsic scalar invariant.** It is an exact account of how the invariant curvature `σ_r` is distributed across self / coupling / interaction channels in a chosen chart, basis, and defining-function gauge. The total is invariant; the channel account is a representative in the affine fiber over it.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0558 · Reference implementation (channel_density / sigma_numerator / channel_vector / gauge_H)** (construction) — def channel_density(g, H, r, t, u): ... def q_of(g): return sum(x*x for x in g) def sigma_numerator(g,H,r): return channel_density(g, H, r, Q(1), Q(1)) # σ_r = this / q^((r+2)/2) def channel_vector(g,H,r): ... a = solve(V, y); return {(p, r-p): a[p] for p in range(r+1)} def gauge_H(g,H,a): return [[H[i][j]+g[i]*a[j]+a[i]*g[j] for j in range(len(g))] for i in range(len(g))] (`det`, `solve`, `PHP`, `e2` are in the harness.) The channel vector is recovered exactly by solving a Vandermonde system on the homogeneous-degree-r polynomial — works for any `n, r`.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-1190 · Reference-gradient normalisation** (construction) — Reference-gradient normalisation (Section 10.2 of the paper) is also implemented: store the median gradient from baseline data and use it as a fixed denominator for all subsequent windows. This isolates structural coupling changes from operating-point drift.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-1195 · Regular compatibility point** (definition) — The point is **regular** if the k × n Jacobian J = [∂Fᵢ/∂xⱼ] has full row rank k at p (transverse intersection).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/GR_PAPER_BRIEF.md`

**U-0564 · Regularity (well-posedness)** (definition) — Everything below lives on the regular locus `∏ gᵢ ≠ 0` for the role/edge results; on `gᵢ = 0` (a normal coordinate vanishes) the corresponding active output chart does not exist and the object must **refuse**, not divide by zero (see §13.3, lead L7).
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0567 · Reparameterisation Equivalence and Equivalence Classification** (definition) — Reparameterisation equivalence: if the post-harmonisation residual is below a threshold (for example, RMS < 10^-3), the two systems' profiles are reparameterisation-equivalent -- they are the same geometric shape at different rates. In differential geometry, two curves related by monotonic reparameterisation are the same curve. Equivalence Classification: The cross-domain comparison classifies system pairs as: - Geometrically identical: post-harmonisation RMS approximately equal to 0 and residual curvature approximately equal to 0. The systems share the same constraint surface geometry. - Parametrically different: significant pre-harmonisation mismatch but negligible post-harmonisation mismatch. Same shape, different rate. - Structurally different: significant mismatch persists after harmonisation. Different coupling geometry.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0597 · Self vector w** (definition) — and the self vector w=\left(\frac{g_2g_3}{g_1}H_{11}, \frac{g_1g_3}{g_2}H_{22}, \frac{g_1g_2}{g_3}H_{33}\right).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0598 · Self-channel curvature kappa_s,D/S/P via R** (formula) — \boxed{ \kappa_{s,D}={AR\over a^2q_0^2}, \qquad \kappa_{s,S}={CR\over b^2q_0^2}, \qquad \kappa_{s,P}={AC\over q_0^2}. }
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-1218 · Self-curvature κ_s (referenced formula)** (notation) — κ_s | Self-curvature | (see Eq. 8) | Curvature from individual-variable nonlinearity (H_ii)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T1-3_Curvature_Decomposition/decomposition_integration_report.md`

**U-0599 · Session gauge lemma (Ê_r translation invariance)** (lemma) — Session gauge lemma banked: `Ê_r(H+gbᵀ+bgᵀ)=Ê_r(H)` all r `[PROVEN, row/col reduction]`.
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0600 · Setup: F, g, H, q and self/coupling Hessian split** (notation) — Let \(F:\mathbb R^n\to\mathbb R\) define a smooth hypersurface \(F=0\) at a regular point \(x\), with \[ g=\nabla F(x),\qquad H=\nabla^2F(x),\qquad q=g^Tg\ne0. \] Fix the privileged coordinate basis and split the Hessian into self and coupling parts: \[ H=H_s+H_c, \qquad H_s=\operatorname{diag}(H), \qquad H_c=H-H_s. \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0601 · Setup: implicit surface, gradient, Hessian** (notation) — F : ℝ³ → ℝ S = {x ∈ ℝ³ : F(x) = 0} p ∈ S Assume `F` is twice differentiable at `p` and the point is regular: g = ∇F(p) ≠ 0 H = Hess F(p) q = g·g = |g|² g = (g₁,g₂,g₃) H = [ H₁₁ H₁₂ H₁₃ H₁₂ H₂₂ H₂₃ H₁₃ H₂₃ H₃₃ ]
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0602 · Shape operator and its channel split** (construction) — n = g/|g| P = I − nnᵀ = I − ggᵀ/q `P` projects onto the tangent plane. The implicit-surface shape operator, restricted to the tangent plane, is: Ŝ = −(1/|g|) P H P Split it by the same Hessian split: Ŝ_c = −(1/|g|) P H_c P Ŝ_s = −(1/|g|) P H_s P Ŝ = Ŝ_c + Ŝ_s
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0603 · Shape operator decomposition** (notation) — Shape operator decomposition Ŝ = Ŝ_c + Ŝ_s
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

**U-0604 · Shape operator S** (definition) — S = −PHP/√q (shape operator; eigenvalues = principal curvatures, one zero along n). [+ADDED]
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0605 · Shape-operator grounding of σ_r; completeness of {σ_r}** (theorem) — The σ_r are not an ad-hoc construction: **σ_r is the r-th elementary symmetric function of the shape operator S's eigenvalues** (the principal curvatures). Equivalently `Ĉ_r(1,1) = (−1)^{r+1} Σ_{|I|=r+1} det(bordered H_I)` is the standard bordered-minor expression for the r-th Gauss–Kronecker curvature numerator. This is *why* `{σ_1, …, σ_{n−1}}` is the **complete set of scalar curvature invariants**: any role-invariant scalar of the curvature 2-jet is a function of S's spectrum, and the elementary symmetric functions generate all symmetric functions of the principal curvatures. A statement like "σ_r is *the* intrinsic invariant" is true per-rung; **completeness is the whole tower.** > Scope caveat: `{σ_r}` exhausts the *scalar* invariants. The shape operator also carries the orientation of its principal directions, which is **not** a scalar and not captured by `{σ_r}`. Whether the channel vector secretly encodes that orientation is upgrade lead **L1**.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0606 · Signed Gaussian curvature via bordered Hessian** (formula) — For a regular implicit surface in `ℝ³`, the signed Gaussian curvature is: K_G = − det(H_b) / q²
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0608 · Single-axis gauge shift of \(\kappa_c\)** (formula) — For a pure single-axis gauge \(a=te_i\), with \(\{i,j,k\}=\{1,2,3\}\), \[ \boxed{ \delta\kappa_c(te_i) = \frac{4t\,g_1g_2g_3H_{jk}}{q^2}. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0609 · Single-axis pinning criterion for \(\kappa_c\)** (corollary) — Thus a single-axis gauge preserves \(\kappa_c\) exactly when the opposite coupling edge vanishes: \[ \boxed{ te_i\text{ pins }\kappa_c \iff H_{jk}=0. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0610 · Single-edge coupling corollary (n=3)** (corollary) — Weighted coupling-edge vector `ν = (g₁H₂₃, g₂H₁₃, g₃H₁₂)`. Then Δ_c = νᵀ(2I − 𝟙𝟙ᵀ)ν — a Lorentzian quadratic form, signature (2,1). For a single-axis gauge `a = t·e_i`, with `{i,j,k} = {1,2,3}`: δκ_c(t·e_i) = 4t · g₁g₂g₃ · H_jk / q² (H_jk = the coupling edge opposite vertex i) ⟹ t·e_i pins κ_c ⟺ H_jk = 0. [PROVEN + MEASURED, 200 surfaces × 3 axes] When the opposite edge vanishes, the displacement lies on the κ_c-null ray `(0,1,−1)` of `ker Σ`; geometrically, the endpoint gauges of the active edge move ν along **null directions** of the Lorentzian form. `∏g = e₃` of the projective normal, so κ_c also goes rigid on the normal-coordinate boundary.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0611 · Single-scalar aliasing at every n** (proposition) — a single scalar such as `j`, `K_G`, or one channel aliases shape at every `n`
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0615 · Space-form collapse of the Lovelock tower** (formula) — **In a space form** `R̄ᵀ = c·(g∧g)` the weighting degenerates to a scalar and the channels collapse to pure σ-channels: L_k^Σ = C(m,2k)(2k)! Σ_{j=0}^k C(k,j) c^{k−j} σ_{2j}(S)/C(m,2j), σ_{2j} = Σ_{p+q=2j} κ_{2j;p,q}. k=1: `Scal_Σ = m(m−1)c + 2σ₂`. k=2: `L₂ = m(m−1)(m−2)(m−3)c² + 4(m−2)(m−3)c·σ₂ + 24σ₄`. Flat (c=0): `L_k^Σ = (2k)!·σ_{2k}`.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-1724 · Status discipline labels (Established / Realization / Bridge / Conditional)** (notation) — Established & A self-contained proof is included or reduces to a precise classical theorem whose hypotheses are checked.\\ Realization & Proved for a named family, not promoted to a universal statement for framed constraint hypersurfaces.\\ Bridge & An exact comparison or common architecture; no equivalence is asserted.\\ Conditional & Depends on a banked computation, certificate, or companion proof that must be re-verified before publication.
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0626 · Structured Coupling (generalised coupling property)** (definition) — The coupling is a smooth (continuously differentiable) function F(D, S, P) = 0 relating the three components. In the linear regime, the coupling is bilinear: for fixed Directive, the map from Substrate to Product is linear, and vice versa. In the nonlinear regime, the coupling is a smooth nonlinear function of all three components. The departure from bilinearity is quantified by the nonlinearity parameter kappa, defined as the norm of the difference between the coupling and its best linear approximation at the operating point. The diagnostic method automatically determines the appropriate analysis regime based on the computed value of kappa: when kappa is below a predetermined threshold, the system is diagnosed using linear methods; when kappa exceeds the threshold, nonlinear methods are engaged.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0627 · Substrate-facing status codes** (definition) — REGULAR_EXACT_Q g ≠ 0, all values exact fractions SINGULAR_STRATUM g = 0, curvature undefined at this point OUT_OF_SCOPE non-rational input outside exact-ℚ gate REFUSED required typed primitive unavailable or non-provenanced The important behavior is **refuse, do not lie**. At a singular point such as the cone apex, there is no curvature value to return; the correct result is a stratum/refusal, not `0`, `NaN`, or a placeholder.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0628 · Symmetric MZI constraint equation and K_G formula** (formula) — F(r, θ, T) = T − 4r(1−r) · sin²(θ/2) = 0, where θ is the differential phase and T is the cross-port power transfer. The Gaussian curvature K_G is computed from the bordered Hessian of F as described in the second parent application (AU 2026902926, Method 1, Section 4.2.2): K_G = det(H*) / |∇F|⁴
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf`

**U-0629 · Symmetric Polynomial Hierarchy (k-th elementary symmetric polynomial decomposition)** (theorem) — The k-th elementary symmetric polynomial of the shape operator eigenvalues decomposes into k+1 terms of definite coupling-self order via the mixed discriminant expansion: e_k = e_k(Ŝ_c) + Σ_{p+q=k, p≥1, q≥1} D_{(p,q)}(Ŝ_c, Ŝ_s) + e_k(Ŝ_s)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Symmetric_Polynomial_Hierarchy/Symmetric Polynomial Hierarchy.md`

**U-0630 · Symmetry-derived K_G = 0 signature of the 50:50 beam splitter** (proposition) — At r = 0.5 exactly, the following conditions hold: (i) The gradient component ∂F/∂r = −4(1−2r) · sin²(θ/2) vanishes because 1−2r = 0. The constraint surface becomes locally cylindrical in the r-direction. (ii) The bordered Hessian determinant vanishes in the r-dependent sector, yielding K_G = 0. (iii) For any r ≠ 0.5, the derivative 4(1−2r) ≠ 0, the gradient acquires an r-component, and K_G ≠ 0. Therefore K_G = 0 is the unique geometric signature of a perfect 50:50 beam splitter. The magnitude of the curvature is proportional to |r − 0.5|², forming a parabolic calibration curve that encodes both the presence and severity of splitting ratio error.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0631 · System embodiment (diagnostic system architecture)** (construction) — (a) Sensor input module: One or more sensors measuring the physical quantities corresponding to the Directive, Substrate, and Product of the system under diagnosis ... (b) Computational processor: A digital processor (microcontroller, DSP, FPGA, or general-purpose computer) programmed to execute Steps 2 through 9 of the method described above ... (c) Diagnostic output module: A display, data logging system, alarm system, or communication interface that presents the diagnostic results ... (d) Software module: Software executing the diagnostic algorithm, comprising: a triple definition module ...; a coupling computation module that implements ⊕ and its inverse operations ⊖_D and ⊖_S ...; a transposition engine that computes all three transpositions from sensor data; an invariant evaluation module ...; a coupling kernel computation module that computes K_spec, K_hol, and κ ...; a fault classification module ...
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0632 · System Embodiment (four modules)** (construction) — The methods of the invention may be implemented as extensions to the diagnostic system described in the parent application, comprising: (a) An intrinsic geometry module that computes K_G, H, and R from the coupling equation and sensor data, using the bordered Hessian computation described in Method 1. (b) A recursive audit module that applies the diagnostic to its own outputs, iterating until convergence and producing the closure tuple, as described in Method 2. (c) A centrifuge module that systematically tests all role assignments and outputs the natural coupling, degeneracy pattern, and complexity class, as described in Method 3. (d) A cross-domain comparison module that compares K_G profiles of two or more systems, performs harmonisation via quantile matching, and classifies system pairs as geometrically identical, parametrically different, or structurally different, as described in Method 4. These modules may operate independently or in combination with the diagnostic method of the parent application. The intrinsic geometry module (a) may be used as a standalone diagnostic without requiring the transposition engine or invariant closure evaluation of the parent application.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-010426-02.pdf`

**U-0633 · System embodiment: photonic fault-localization diagnostic system** (construction) — (a) A photonic constraint module that encodes the coupled-mode theory constraint equation F(κ, Δβ, R) = 0 and the MZI constraint equation F(r, θ, T) = 0, computes their partial derivatives analytically, and evaluates the bordered Hessian at measured operating points. (b) A mesh localization module that implements the isolation protocol, sequentially testing each MZI in a cascaded mesh and computing K_G for each component. (c) A fault classification module that compares each component's K_G against the healthy baseline, flags deviations exceeding a noise-floor-derived threshold, and reports the inferred splitting ratio error via the parabolic calibration curve. (d) A screening integration module that interfaces with wafer-level test equipment to provide known-good-die screening based on per-component K_G signatures, outputting accept/reject decisions and per-component quality scores for each mesh on a wafer. (e) A cross-domain validation module that confirms the diagnostic is measuring genuine constraint geometry by comparing photonic K_G profiles against profiles from unrelated physical systems, using the cross-domain equivalence method of the second parent application.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-040426-03.pdf` (also appears in `cella:archive/Reference_Material/Theorems and Papers Library/Patents/patent_photonic_provisional_draft.docx`)

**U-0634 · Tangent projector kills gauge shift** (lemma) — Because the tangent projector \(P=I-gg^T/q\) satisfies \(Pg=0\), \[ P(ga^T+ag^T)P=0. \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0635 · Tangent-plane two-eigenvalue product formula (det₂)** (formula) — On a two-dimensional tangent plane, use: det₂(M) = 1/2( tr(M)² − tr(M²) ) where `det₂` means the product of the two nonzero tangent-plane eigenvalues.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0636 · Tangential projector P** (notation) — For any channel word X_1\cdots X_k, where each X_i\in\{c,s\}, set H_{X_i}=H_c or H_s. Let P=I-\frac{gg^T}{q}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0638 · The ambient does not channelise — proven boundary (KC8)** (theorem) — A **bilinear** channelisation of the ambient curvature R̄ does **not** exist, for an exact reason: R̄ is **nonlinear** in the metric (`Γ ~ ḡ⁻¹∂ḡ`, `R̄ ~ ∂Γ + ΓΓ`), whereas the channel scheme works *because* `S∧S` is bilinear in S. A nonlinear object has no linear self/coupling/interaction partition. This is a derived wall, not a hedge.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0639 · The Directive (D)** (definition) — The Directive (D): The driving force, governing rule, or input signal of the system. In an electrical system, this is typically the applied voltage. In a mechanical system, this may be the applied force or torque. In a chemical process, this may be the reactant concentration or temperature gradient. The Directive is characterised as "pure directionality" — it specifies what the system is being asked to do, but does not itself produce the observable output.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-1728 · The Gaussian three-channel theorem** (formula) — For a regular implicit surface in $\R^3$, \[ \KG=\kc+\kint+\ks. \] For a graph $z=h(x,y)$, with $Q_0=1+h_x^2+h_y^2$, \[ \kc=-\frac{h_{xy}^2}{Q_0^2},\qquad \ks=\frac{h_{xx}h_{yy}}{Q_0^2},\qquad \kint=0. \] Thus the three active output-chart graph records lie on the one-dimensional slice \[ \kint=0,\qquad \kc+\ks=\KG \] inside the two-dimensional affine account plane over $\KG$.
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-0640 · The keystone: interaction-only curvature** (worked-result) — Consider the implicit relation \[ F=x_1^2+x_1x_2+x_3^2-3\qquad\text{at}\qquad p=(1,1,1). \] Then $g=(3,1,2)$, $q=14$, and \[ H=\begin{pmatrix}2&1&0\\1&0&0\\0&0&2\end{pmatrix}. \] The channel-density polynomial of §6 gives \[ \kc=-\tfrac1{49},\qquad \ks=\tfrac1{49},\qquad \kint=-\tfrac3{49}, \qquad\text{so}\qquad \KG=\kc+\kint+\ks=-\tfrac3{49}. \] The coupling and self channels cancel exactly and the surviving curvature is interaction curvature. Any non-negative scalar proxy, or any single-channel account that omits $\kint$, cannot represent this object; the keystone is the discriminating witness that the three-channel decomposition is not reducible to a single number. (Channels confirmed in exact arithmetic against the direct Gauss--Kronecker value $\KG=-3/49$.)
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0642 · The Lloyd Framework (constraint-surface diagnostic)** (construction) — The Lloyd Framework models any system governed by a constraint equation F(x₁, ..., xₙ) = 0 as an implicit hypersurface in variable space. The Gaussian curvature K_G (for n = 3) or Gauss-Kronecker curvature K (for general n) of this surface provides a coordinate-independent measure of the coupling geometry. Monitoring K over time detects coupling changes — including changes invisible to conventional single-channel or linear multivariate diagnostics.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0643 · The Product (P)** (definition) — The Product (P): The observable output phenomenon that exists only while the coupling between Directive and Substrate is active. In an electrical system, this is the current flow. In a mechanical system, this is the displacement or velocity. In a chemical process, this is the reaction product. The Product ceases to exist when the coupling is deactivated (e.g., current ceases when voltage is removed from a circuit).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-1247 · The Solution — variable elimination via implicit function theorem** (construction) — Eliminate the variable with the largest gradient component using the implicit function theorem to obtain an explicit surface z = f(x, y). Compute curvature from the explicit formula.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-0644 · The Substrate (S)** (definition) — The Substrate (S): The physical medium through which the Directive acts. In an electrical system, this is the circuit impedance (resistance, inductance, capacitance). In a mechanical system, this is the physical structure (mass, stiffness, damping). In a chemical process, this is the reaction vessel and catalyst. The Substrate exists independently of whether the coupling is active.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Patents/LLOYD-280326-01.pdf`

**U-0648 · Theorem 5 — Bilinear Coupling Graph Correspondence (n = 3)** (theorem) — For constraint surfaces where H_s = 0 everywhere (purely bilinear coupling): (a) K_G = κ_c everywhere on the surface. (b) κ_c = 0 at generic points iff the coupling polynomial factors. (c) Factorability is equivalent to the coupling graph having open topology. Therefore: K_G = 0 iff the coupling graph is open. Graph closure is necessary and sufficient for nonzero Gaussian curvature in bilinear systems.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T5_Bilinear_Graph_Correspondence/Bilinear Coupling Graph Correspondence.md`

**U-1253 · Third derivative labels E,F,G,H** (notation) — E=f_{DDD}, \qquad F=f_{DDS}, \qquad G=f_{DSS}, \qquad H=f_{SSS}.
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0653 · Three-channel curvature decomposition H = H_c + H_s** (definition) — H=H_c+H_s, \qquad H_s=\operatorname{diag}(H), \qquad H_c=H-H_s.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0654 · Three-channel decomposition of K_G** (definition) — K_G = κ_c + κ_s + κ_int where: - `κ_c` is the pure coupling channel: curvature carried only by off-diagonal Hessian structure. - `κ_s` is the pure self/nonlinearity channel: curvature carried only by diagonal Hessian structure. - `κ_int` is the interaction channel: curvature that exists only because self and coupling structure are simultaneously present.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0655 · Three-channel spectrum and general elementary curvature channel spectrum** (notation) — For `n=3`, the channel spectrum is \[ (K_G,\kappa_c,\kappa_s,\kappa_{int}). \] For higher dimension, replace it by the full elementary curvature channel spectrum \[ \{\sigma_{r;p,q}\}. \]
Source: `cella:archive/Reference_Material/archive/older_versions/Theorem_8_1_New_Math_Extension.md` (scope-corrected: §13 (per the correction note's own scoping))

**U-0657 · Three-variable Gaussian case: channel triple \(C_2\) and \(K_G\)** (worked-result) — For \(n=3\), \(r=2\), the theorem reduces to \[ C_2=(\kappa_c,\kappa_{int},\kappa_s), \] with \[ \boxed{ K_G=\kappa_c+\kappa_s+\kappa_{int}. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0658 · Three-variable Gaussian decomposition $\KG=\kc+\kint+\ks$** (formula) — For $n=3$, $r=2$ the sum has three terms; writing $\kc=\kappa_{2;2,0}$ (the $t^2$, pure-coupling term), $\kint=\kappa_{2;1,1}$ (the $tu$ cross term), $\ks=\kappa_{2;0,2}$ (the $u^2$, pure-self term), \[ C_2=(\kc,\kint,\ks),\qquad \KG=\kc+\kint+\ks . \] The zero-sum transport plane is $\ker\Sigma=\{(u,v,w):u+v+w=0\}$: a gauge or chart change may move the channel triple within the affine plane over $\KG$, but cannot change the reduced Gaussian curvature.
Source: `cella:archive/Reference_Material/papers/current/dbp_orbit_calculus.tex`

**U-0659 · Total determinant numerator Δ** (formula) — \Delta=\Delta_c+ \Delta_s+ \Delta_m =2\|\nu\|^2-(\mathbf 1\cdot\nu)^2 +\frac12\|w\|^2-\frac12(\mathbf 1\cdot w)^2 +2\nu\cdot w.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0660 · Total Gaussian curvature K_G of a graph chart** (formula) — \boxed{ K_G={LN-M^2\over Q^2}. } So a graph-normalized DBP chart always has zero graph-channel interaction.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0661 · Total pure-gauge determinant vanishes** (corollary) — Thus \Delta_c+ \Delta_s+ \Delta_m=0,
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-1264 · Transverse quadratic R** (notation) — R=a^2C-2abB+b^2A=(b,-a) \begin{pmatrix}A&B\\B&C\end{pmatrix} \begin{pmatrix}b\\-a\end{pmatrix}.
Source: `cella:archive/Reference_Material/papers/current/Theorem_8_1_Curvature_Orbit_Correction.md`

**U-0664 · trS = τ_c+τ_s** (corollary) — \operatorname{tr}S=\tau_c+\tau_s.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0665 · Two-channel characteristic polynomial χ(z;t,u)** (definition) — \chi(z;t,u)=\det(I+z(tS_c+uS_s)).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0670 · Universal scalar-curvature law (contracted Gauss equation) and m=2 shadow** (formula) — Contracting the Gauss equation gives the universal scalar-curvature law, valid in **every** dimension m: Scal_Σ = Scal̄ − 2 Ric̄(ν,ν) + 2 σ₂(S), 2σ₂(S) = (tr S)² − tr(S²) = 2(κ_c + κ_int + κ_s). For m=2 (`Scal_Σ = 2K_Σ`, `Scal̄ − 2Ric̄(ν,ν) = 2K̄(TΣ)`, `σ₂ = det S`) this collapses to the §2 surface law: K_Σ = K̄(TΣ) + κ_c + κ_s + κ_int. ← the Euclidean statement, now one shadow of the tower.
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-1280 · Variant A (Single best projection)** (construction) — Eliminate argmax|g_i|. Simplest. Falls back to bordered Hessian if g_k ≈ 0.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-0683 · Variant B (Stability-weighted ensemble — "two lights")** (construction) — Compute from all three eliminations, weight by w_k = |g_k|²/|∇F|². Best-conditioned projection dominates. Weighted average is exact (K_G is intrinsic).
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Two_Lights_Computation/Two Lights Computation Method.md`

**U-0685 · Verified anchors (n=3): σ_2=K_G, σ_1=tr(S)** (formula) — Verified anchors (n=3): `σ_2·q = e₂(PHP)` and `σ_1·q⁻¹·(−1) = tr(PHP)`, i.e. `σ_2 = K_G` and `σ_1 = tr(S)`. [MEASURED]
Source: `cella:archive/Reference_Material/papers/current/DBP_Curvature_Role_Reduction.md`

**U-0686 · Weighted coupling-edge vector \(\nu\), n=3** (definition) — Define the weighted coupling-edge vector \[ \nu=(g_1H_{23},\,g_2H_{13},\,g_3H_{12}). \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0687 · Well-posed triple, coupling operation, recovery operations** (notation) — The objects of study are \emph{well-posed triples} $\tau = (D, S, P)$ satisfying a coupling relation $D \oplus S = P$, where $\oplus$ is a binary operation satisfying five standing properties (existence of forward map, existence of both inverses, measurability of invariants, and continuity). ... what matters is that $\oplus$ determines $P$ from $(D,S)$ and admits recovery operations $\ominus_D$ and $\ominus_S$ such that $S = P \ominus_D D$ and $D = P \ominus_S S$.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T8.1_Invariant_Maximality/theorem_8_1.tex`

**U-0864 · Whole Fish principle example** (worked-result) — The Whole Fish principle says the curvature of the whole cannot be recovered from the curvatures of the parts. Each pairwise coupling surface (xy = 1, yz = 1, zx = 1) is intrinsically flat (K_G = 0). Their union (xy + yz + zx = 3) has K_G = 1/12. The curvature is an emergent property of the closed coupling — it exists only in the whole and cannot be attributed to any component.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/coupling_field_theory_paper.md`

**U-0690 · Zero-sum channel redistribution, n=3,r=2** (corollary) — For \(n=3,r=2\), this is exactly \[ \boxed{ \delta\kappa_c+\delta\kappa_s+\delta\kappa_{int}=0. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0691 · Zero-sum transport plane \(\ker\Sigma\), n=3** (formula) — The zero-sum transport plane is \[ \boxed{ \ker\Sigma =\{(a,b,c):a+b+c=0\}. } \]
Source: `cella:archive/Reference_Material/papers/current/Canonical_Invariant_Reduction_Theorem.md`

**U-0692 · Δ equivalent quadratic form** (formula) — \Delta =\frac12\|2\nu+w\|^2 -(\mathbf 1\cdot\nu)^2 -\frac12(\mathbf 1\cdot w)^2. The curvature channels are then -\Delta_*/q^2.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0693 · Δ_c in phase-space coordinates** (formula) — \Delta_c=2\|\nu\|^2-(\mathbf 1\cdot \nu)^2.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0694 · Δ_c, Δ_s, Δ_m monomial expressions** (formula) — Δ_c = g₁²H₂₃² + g₂²H₁₃² + g₃²H₁₂² − 2g₁g₂H₁₃H₂₃ − 2g₁g₃H₁₂H₂₃ − 2g₂g₃H₁₂H₁₃ Δ_s = −(g₁²H₂₂H₃₃ + g₂²H₁₁H₃₃ + g₃²H₁₁H₂₂) Δ_m = 2(g₁g₂H₁₂H₃₃ + g₁g₃H₁₃H₂₂ + g₂g₃H₁₁H₂₃)
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_Strong_Spec.md`

**U-0695 · Δ_c=Δ_s for pure gauge Hessian** (formula) — For a pure gauge Hessian H=G in \mathbb R^3, the determinant pieces are \Delta_c= \Delta_s =-4g_1g_2g_3(a_1a_2g_3+a_1a_3g_2+a_2a_3g_1),
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0696 · Δ_m for pure gauge Hessian** (formula) — \Delta_m= +8g_1g_2g_3(a_1a_2g_3+a_1a_3g_2+a_2a_3g_1),
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0697 · Δ_m in phase-space coordinates** (formula) — \Delta_m=2\nu\cdot w.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0698 · Δ_s in phase-space coordinates** (formula) — \Delta_s=\frac12\|w\|^2-\frac12(\mathbf 1\cdot w)^2 =-(w_1w_2+w_1w_3+w_2w_3).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0699 · κ_c for monomial hypersurface** (formula) — \kappa_c= \frac{3a^2b^2c^2}{x^2y^2z^2q^2}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0700 · κ_c formula (Monge patch)** (formula) — κ_c = −f_xy² / (1 + f_x² + f_y²)² ← always ≤ 0 (negative of a square over a positive)
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-0701 · κ_c in terms of Q and g** (formula) — Writing Q = H_c² − ½tr(H_c²)I, we have κ_c = g^T Q g / |g|⁴.
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_1_Proven/T4_Gradient_Irreducibility/Gradient_Irreducibility.md`

**U-0702 · κ_int for monomial hypersurface** (formula) — \kappa_{int}= -\frac{2abc(3abc-ab-ac-bc)}{x^2y^2z^2q^2}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0703 · κ_s for monomial hypersurface** (formula) — \kappa_s= \frac{abc(3abc-2ab-2ac-2bc+a+b+c)}{x^2y^2z^2q^2}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0704 · κ_s formula (Monge patch)** (formula) — κ_s = f_xx · f_yy / (1 + f_x² + f_y²)² ← sign depends on f_xx · f_yy
Source: `cella:archive/Reference_Material/Theorems and Papers Library/Tier_2_Derived/Monge_Prohibition/Monge Prohibition.md`

**U-0706 · ν, w phase-space vectors for quadratic surfaces** (formula) — Then, wherever g_1g_2g_3\ne0, the phase-space vectors are \nu=(2dg_1,2eg_2,2fg_3), w=\left( \frac{2ag_2g_3}{g_1}, \frac{2bg_1g_3}{g_2}, \frac{2cg_1g_2}{g_3} \right).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0707 · σ_2 channel decomposition (all n)** (formula) — For every coordinate triple I=\{i,j,k\}, use the canonical 3D determinant partition on the restricted gradient and Hessian: \Delta_c^{ijk},\qquad \Delta_s^{ijk},\qquad \Delta_m^{ijk}. Then for arbitrary ambient dimension n, the second elementary curvature decomposes as \sigma_{2,c}=-\frac{\sum_{i<j<k}\Delta_c^{ijk}}{q^2}, \qquad \sigma_{2,s}=-\frac{\sum_{i<j<k}\Delta_s^{ijk}}{q^2}, \qquad \sigma_{2,int}=-\frac{\sum_{i<j<k}\Delta_m^{ijk}}{q^2}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0708 · σ_r(S) as sum of channels** (formula) — \sigma_r(S)=\sum_{p+q=r}\sigma_{r;p,q}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0709 · σ_r(S) from E_r(1,1)** (formula) — \sigma_r(S)=\frac{\mathcal E_r(1,1)}{q^{(r+2)/2}}
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0710 · χ expansion in channel spectrum** (formula) — \chi(z;t,u)=\sum_{r=0}^{n-1}z^r\sum_{p+q=r}t^pu^q\sigma_{r;p,q}.
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0711 · χ for hypersurfaces in R^4** (formula) — \chi(z;t,u)=1 +z(t\sigma_{1;c}+u\sigma_{1;s}) +z^2(t^2\sigma_{2;2,0}+tu\sigma_{2;1,1}+u^2\sigma_{2;0,2}) +z^3(t^3K_{3,0}+t^2uK_{2,1}+tu^2K_{1,2}+u^3K_{0,3}).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

**U-0712 · χ for surfaces in R^3** (formula) — \chi(z;t,u)=1+z(t\tau_c+u\tau_s)+z^2(t^2\kappa_c+tu\kappa_{int}+u^2\kappa_s).
Source: `cella:archive/Reference_Material/papers/current/Three_Channel_KG_New_Math_Extension.md`

## Open problems & live directions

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
