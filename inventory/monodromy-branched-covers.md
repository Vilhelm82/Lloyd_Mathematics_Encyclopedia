# Inventory — Monodromy of branched covers and Galois obstructions

_141 consolidated items (65 duplicate/restated units folded in as cross-references). Companion to the [subject article](../subjects/monodromy-branched-covers.md)._

[← master inventory](../INVENTORY.md) · [subject article →](../subjects/monodromy-branched-covers.md)


## Theorems

### U-1894 · Absolute Picard-Lefschetz calibration for the two DBP corridors · 🔧 shelf
The compact actions are G_up(A)=A+2B, G_up(B)=B and G_down(A)=A-2B, G_down(B)=B. On the relative contour, G_up(delta_+)=delta_-^up+B_- and G_down(delta_+)=delta_-^down-B_-, so lambda_up=B_- and lambda_down=-B_-. — *absolute calibration*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/DBP_CCE5_ABSOLUTE_CALIBRATION_THEOREM_v1.0.md`

### U-0891 · Birational normalization of the signed-distance incidence curve (Thm 2v)
ESTABLISHED — strengthened. Entry v2, Thm 2(v): phi : C -> X is birational, and under (H1)/(H2) C is smooth, hence normal, hence the affine normalization of X (smooth + finite-birational proof; the v1 draft's false affine one-liner deleted, counterexample A^1 vs A^1 \ {0}). — *ESTABLISHED [v1.3]*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1627 · Entropy non-radical; static four-charge (Thm 4.2 / thm:entropy) · 🔧 shelf
$\gamma$ is a primitive element of the quintic field: its resolvent $\Res_u(\mathcal N,\,X-\gamma)$ is an irreducible quintic whose Galois group is again $S_5$ (Dedekind witnesses of type $(2,3)$ at $p=17,19,23$). Since $y^2=\gamma$, the field $\Q(M,\vec Q)(S_++S_-)$ contains the quintic field and its Galois closure surjects onto $S_5$: it is non-solvable. Hence, in the physical variables: 1. $S_++S_-$ admits no radical expression; its exact degree is $10$ (the polynomial $\Res_u(\mathcal N,\,Y^2-\gamma)$ is irreducible); 2. $S_+S_-=\pi^2\prod_iN_i$ is rational, so $S_+$ and $S_-$ individually admit no radical expression, and neither do $S_L$ and $S_R$; 3. $S_L^2=(\pi^2/4)\,\gamma$: the left-sector level count is itself a primitive element of the unsolvable field, while the level-matched combination $S_L^2-S_R^2=e_2$ is rational. — *Dedekind witnesses of type (2,3); Galois group S_5*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: K(y), degree 10 (U-1074, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *restatement*: entropy non-radicality (degree 10) (U-0973, `cella:docs/files/RESEARCH_LOG.md`)
- *restatement*: Witnesses for Theorem entropy, point B (U-1750, `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`)
- *restatement*: Primitive-element proof K = F(gamma) (U-1174, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1915 · Exact lossless two-bus AC-fold cover · 🔧 shelf
For rational P,Q,X,E with X,E>0, F(v)=v^2+(2QX-E^2)v+X^2(P^2+Q^2) has discriminant Delta=E^4-4E^2QX-4P^2X^2. On Delta>0 its normalized sheets are v_+=(E^2-2QX+sqrt(Delta))/2 and v_-=(E^2-2QX-sqrt(Delta))/2; the no-load physical section selects the high-voltage sheet v=E^2. — *PROMOTED*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/10_post8_universalization/R3_AC_FOLD_INDEPENDENT_REALIZATION_THEOREM_v1.0.md`

### U-1881 · Exact upper and lower DBP corridor lifts · 🔧 shelf
Let U^o=C\{0,+i,-i} and rho^2=1+sigma^2. The rational polygon gamma_up with vertices (1,0),(1/2,1),(1/2,3/2),(-1/2,3/2),(-1/2,1/2),(1/2,1/2),(1/2,1),(1,0), and its conjugate gamma_down, lift uniquely from (sigma,rho)=(1,+sqrt(2)) to (1,-sqrt(2)). Their reduced words are a_+ and a_-^(-1), their winding vectors are (0,1,0) and (0,0,-1), and the open radius-1/8 tubes avoid 0,+i,-i. — *Claim 1-3*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/03_cce2_corridors/DBP_EXACT_CORRIDOR_POSITIVE_CLEARANCE_THEOREM_v1.0.md`

### U-1039 · Generic irreducibility (minimality) of the degree-16 and degree-22 norms (C4)
The degree-16 and degree-22 norms are generically irreducible (minimal) — ESTABLISHED (C4, k-uniform; GO 07-10). The generic degree-16 and degree-22 fields therefore exist as fields. Groups remain unknown; the census experiment below is unchanged and still requires specialized witnesses. — *ESTABLISHED [v1.3]*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1644 · generic normalization--reflection chain (thm:genericcover) · 🔧 shelf
Assume the square classes of $m^2+N_i^2$ are independent. Then: (i) $E/L$ is multiquadratic with group $H_{\mathrm{sign}}=(C_2)^k$; (ii) the stabilizer of $s$ in $H_{\mathrm{sign}}$ is trivial, hence $L(s)=E$; (iii) the orbit norm \[ \Phi_k(m,M)= \prod_{\varepsilon\in\{\pm1\}^k} \left(4M-\sum_i\varepsilon_iw_i\right) \] lies in $F_0[m,M]$, is even in $m$, and equals $N_k(U,M)$; (iv) the observable-field map induces \[ F[m]/(\Phi_k)\cong E; \] (v) $N_k(U)$ is irreducible over $F$ and has degree \[ \delta_k=\frac12\left( 2^k-\mathbf 1_{2\mid k}\binom{k}{k/2} \right); \] (vi) the involution \[ \tau(m)=-m,\qquad\tau(w_i)=w_i \] has fixed field $E^\tau=F(U)$, and every $w_i$ descends to $F(U)$.

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
- *restatement*: (I1) Galois group of E over F_0(u) (U-1577, `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`)
- *restatement*: (I2) Trivial H-stabilizer of sigma (U-1578, `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`)
- *restatement*: (I3) Irreducibility of N_k (U-1579, `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`)
- *restatement*: Generic irreducibility of the axial specialization (Thm 4b) (U-1040, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *restatement*: Axial family setup: E, sigma, N_k(u;M), delta_k (U-1589, `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`)
- *restatement*: uniform pairing degree formula (U-1269, `cella:docs/files/RESEARCH_LOG.md`)
- *restatement*: Signed radicals live in F(m) (Thm 4c) (U-1220, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *special-case*: K(m), degree 10 (U-0730, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1169 · Precise deck action on the entropy fields · 🔧 shelf
tau(m) = -m,   tau(y) = y,   tau(z) = -z,
tau(Shat_+) = Shat_-,        tau(Shat_-) = Shat_+,
tau(T_+) = T_-               (temperature is MIXED, not anti-invariant),
tau(Theta) = -Theta,         Theta = S*T   (the pure odd covariant). — *[v1.3] audit §9*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`
- *restatement*: Odd covariant Theta = S*T (U-1135, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *restatement*: ERRATUM E1 — canonical odd covariant Θ=S·T (U-0985, `cella:docs/files/RESEARCH_LOG.md`)
- *restatement*: parity dictionary (odd/even under τ) (U-1152, `cella:docs/files/RESEARCH_LOG.md`)
- *restatement*: Static entropy tau actions (U-1229, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1534 · Reflection-quotient reading (W^tau = K)
The reflection-quotient reading is ESTABLISHED: W^tau = K (entry v2, Thm 5), with the deck transformation's finite fixed divisor equal to the signed axial-contact divisor u = 0, whose all-plus physical component is the static BPS/extremal contact locus (corrected remark; R18). The degree statements [K:F] = 5, [K(m):F] = 10 carry an independent generic re-derivation via Phi_4 (Thm 4a–b); point-B certificates retained as cross-checks. — *ESTABLISHED [v1.3]*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`
- *restatement*: Horizon deck transformation is the axial reflection (U-1052, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *restatement*: Axial involution tau (U-0887, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *restatement*: E-003 (U-0960, `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`)
- *restatement*: horizon swap as axial reflection (U-1053, `cella:docs/files/RESEARCH_LOG.md`)
- *restatement*: Reflection quotient F(m)/<tau> = F(u) (U-1191, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1885 · Relative homology transport along the two exact DBP corridors · 🔧 shelf
Modulo Lambda_ell=Z[A]+Z[B], G_up[delta_+]=[delta_-^up] and G_down[delta_+]=[delta_-^down]. Reversal of the odd local branch meridian changes only the compact Picard-Lefschetz correction at this quotient level. — *Claim 5*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/03_cce2_corridors/DBP_EXACT_CORRIDOR_POSITIVE_CLEARANCE_THEOREM_v1.0.md`

### U-1707 · S5 obstruction, seed mass (Thm 4.1 / thm:S5) · 🔧 shelf
Over $\Q(M,Q_1,\dots,Q_4)$ the polynomial $\mathcal N(u)$ is irreducible with Galois group $S_5$. Consequently the seed mass-square $u=m^2$ of the non-extremal four-charge black hole admits no closed-form expression in radicals in the physical variables, and the boost parametrization cannot be inverted in radicals. — *computer-certified (proof heading); Dedekind reduction witnesses of cycle type (2,3)*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: $S_5$ obstruction (thm:S5) (U-1576, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)
- *restatement*: Four-charge Galois core (U-0820, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *restatement*: K = F(u) = F(gamma), degree 5 (U-1072, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *corollary-of*: Certified consequences of the Galois core (U-0806, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1713 · Self-glue wreath law · 🔧 shelf
For $F = D^{m_D} + DS + P^{m_P} - 3$: (a) the product cover (solve for $P_n$) has monodromy $C_{m_P}\wr C_{m_P}$, order $m_P^{\,m_P+1}$; (b) the directive cover (solve for $D_1$) has monodromy $S_{m_D}\wr S_{m_D}$, order $(m_D!)^{m_D}\,m_D!$. (a) holds for all $m_P\ge 2$; (b) for all $m_D\ge 2$ at $m_P=2$, and wherever the $A$-block polynomial has degree $m_D$. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`
- *restatement*: Product-cover monodromy (U-1690, `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`)
- *restatement*: Directive-cover monodromy (U-1623, `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`)
- *restatement*: V.4 Product cover monodromy is a cyclic wreath (U-0680, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)

### U-1731 · Theorem B (fold criterion) · 🔧 shelf
**Theorem B.** (GS)(k, N) at a single point N implies `Gal(N_k / Q(M, N_1..N_k)) = S_{delta_k}` for generic N at that k.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1733 · Theorem C (verified range k=3,4,5,6) · 🔧 shelf
k = 3, degree 4  (point 4M=32,  N=(4,8,16)):
  p=17 irreducible [4] (transitive + odd); p=7 type [1,3] (3-cycle:
  among transitive quartic groups only A4, S4 contain 3-torsion);
  p=11 type [1,1,2] (odd)  =>  S_4.
  Primitive lc = 9 = 1^(2*3) * 3^2: the odd-k pole formula
  lc = prod over sign-pair classes of (imbalance)^2, confirmed.

k = 4, degree 5:  banked S_5 certificate (points A, B, C).

k = 5, degree 16 (point 4M=128, N=(4,8,16,32,64)):
  p=73 irreducible [16]; p=37 type [1,4,11] (11-cycle => primitive +
  Jordan); p=23 type [1,3,12] (odd)  =>  S_16.

k = 6, degree 22 (point 4M=256, N=(4,8,16,32,64,128)):
  p=199 irreducible [22]; p=43 type [1,8,13] (sigma^8 is a pure 13-cycle,
  13 > 22/2 kills both block shapes 2x11 and 11x2; Jordan with
  13 <= 19 = n-3 gives A_22; parity of [1,8,13] is odd)  =>  S_22. — *CERTIFIED*

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`
- *restatement*: Degree law value at k=5 (U-0943, `cella:docs/files/GALOIS_K_ELLIPSE_STRATEGIC_DIRECTION_MEMO_2026-07-10.md`)
- *restatement*: PRED-002 (U-1171, `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`)
- *restatement*: E-006 (U-0963, `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`)
- *restatement*: NPS k-ellipse degree match / k=5 prediction (U-1127, `cella:docs/files/RESEARCH_LOG.md`)
- *restatement*: k=5,6 norm-degree status upgrade (U-1076, `cella:docs/files/RESEARCH_LOG.md`)

### U-1255 · THM-001
Universal observables factor through the invariant quotient — *LEAD*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0857 · THM-003
The Galois/monodromy group obstructs radical reconstruction of physical branch data — *EVIDENCE*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1268 · unified leading-coefficient formula · 🔧 shelf
Unified lc formula: lc = (−1)^{2^{k−1}−b_k} (16M²)^{b_k} ∏_{s_ε>0} s_ε², b_k = balanced pairs

Source: `cella:docs/files/RESEARCH_LOG.md`
- *corollary-of*: odd-k leading-coefficient perfect-square law (U-1136, `cella:docs/files/RESEARCH_LOG.md`)
- *corollary-of*: even-k reproduction check (k=4) (U-0990, `cella:docs/files/RESEARCH_LOG.md`)
- *corollary-of*: odd-k wall identity at k=5 (U-1138, `cella:docs/files/RESEARCH_LOG.md`)

### U-1916 · Winding groupoid and parity reduction of the AC fold · 🔧 shelf
Native morphisms carry integer winding about Delta=0; composition adds winding, reversal negates it, and the target sheet swaps exactly for odd winding. The reduction on morphisms is Z->C_2, k->k mod 2. It is full and essentially surjective onto its declared two-sheet parity image but is not faithful, with kernel 2Z. — *PROMOTED / REFUTED*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/10_post8_universalization/R3_AC_FOLD_INDEPENDENT_REALIZATION_THEOREM_v1.0.md`

### U-0865 · Wreath laws for all m (Lemma A / Lemma B / gcd interpolation) · 🔧 shelf
**Re-scored 2026-07-06 (papers of 2026-06-28):** wreath laws now PROVEN for all m (pure power ⇒ C_m, Lemma A; trinomial ⇒ S_m, Lemma B/B′; gcd interpolation C_gcd(m,k) ≀ S_{m/gcd} — the phased/scrambled ambiguity type is *graded* by d = gcd(m,k), one U(1) datum per cyclic layer) — *PROVEN*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`


## Propositions

### U-1591 · Block completeness for separable surfaces · 🔧 shelf
Two assembly conditions remain for a general separable $h(P)=k(D,S)$: full block count and full block kernel in the directive cover. Both are governed by one object --- the \emph{$A$-block polynomial}... For pure-power $h$ this polynomial is monic of degree $m_D$, so the block count is exactly $m_D$ off its repeated-root locus $\mathrm{disc}_A=0$ --- codimension $1$, for every $m_P\ge2$... Off the locus the $m_D$ labels are distinct, and distinct labels force the full block kernel... Verified exactly, including on the second surface $D^3+DS^2+P^3-3$. — *[computer-verified, exact]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1600 · Charge-parity principle (Observation 2.8 / obs:parity)
A conserved charge couples to the sectors according to which symmetric functions of the quadratic carry it. $J$ appears only in the discriminant (equivalently only in $e_2$): it is parity-pure, purely right-moving, and $\Omega_L\equiv0$. $Q$ leaks into $e_1$: it straddles. This is why the $J$-picture of the hidden-conformal correspondence is grading-natural (the odd sector's circle is intrinsically the rotation angle, $c=12J$ with no further choices), while charged pictures require auxiliary structure --- the well-known arbitrary scale in their central charges is, in this language, the statement that no parity-pure circle exists for $Q$. On the Reissner--Nordstr\"om slice no charge is parity-pure at all. — *which to our knowledge has not been isolated as a principle (pending the picture-literature check)*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: charge-parity observation (U-0914, `cella:docs/files/RESEARCH_LOG.md`)

### U-0934 · Curvature j-invariant is S4-symmetric and blind to V4; resolvent cubic is the shape register (CALC-24 Part B) · 🔧 shelf
The curvature curve has four branch points {0,1,+-i/s}; S4 permutes them. j(s) is the S4-symmetric invariant of those points -- invariant under all of S4, including V4 -- so j cannot see the V4 pairing. The resolvent cubic of the four points has roots {1/s^2, +-i/s}, discriminant -4(s^2+1)^2/s^10 (always <0, never 0 for real s>0 => resolvent Galois = S3 = S4/V4 across the whole family). This is the carrier's magnitude/shape split (CALC-08/10) realized in the curvature setting: per-chart magnitude (C) <-> j-invariant; (2,2) shape loss <-> resolvent cubic. — *proven structural; corroborates CALC-08/10*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0950 · Descent pathway established end-to-end
The descent pathway through this identification is ESTABLISHED end-to-end (entry v2: Lemma 0 → Lemma 1 → Thm 2 → Lemma 3 → Thm 4 → Thm 5; audited and counter-audited 07-10, promoted on GO), stated for general k under the standing hypotheses N_i != 0, N_i^2 != N_j^2. — *ESTABLISHED [v1.3]*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-0956 · discriminant sign / branch behavior
past disc<0 conjugate pair, Re frozen e1/2; branch simple off origin

Source: `cella:docs/files/RESEARCH_LOG.md`

### U-1893 · Exact signed branch crossing on the DBP corridors · 🔧 shelf
Along the upper corridor q=1/m crosses (0,1) once from the lower to the upper half-plane; the lower conjugate corridor crosses from upper to lower. The crossing occurs at sigma=i/2, rho=-sqrt(3)/2, q=4sqrt(3)-6 in (0,1), with signed crossing numbers +1 and -1. — *exact braid*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/DBP_CCE5_ABSOLUTE_CALIBRATION_THEOREM_v1.0.md`

### U-1010 · extremal chirality
extremal chirality

Source: `cella:docs/files/RESEARCH_LOG.md`

### U-1044 · Geometric interpretation of the nonsolvable mass inversion
The first nonsolvable black-hole mass inversion is the reflection quotient of the first axial k-ellipse whose quotient degree exceeds four.

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1668 · local and global symmetry are independent
\bridge. After lifting local chart-labelled data to every analytically continued solution sheet, global monodromy acts on the sheet index while local chart permutation acts on the coordinate index. When analytic continuation preserves the coordinate labels, the two actions commute; they are not canonically identified. — *Bridge*

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-1103 · Loci identifications (locus 6 = locus 2; static locus 2 = locus 1)
Locus 6 IS locus 2, identically: z^2 = 2(alpha - P) = gamma - 4P, so gamma - 4P = 0  <=>  z = 0  <=>  S_+ = S_-. Not two loci. STATICALLY, locus 2 (= 6) coincides with locus 1: A, B > 0 on the physical branch and AM–GM gives 2 alpha = A + B >= 2 sqrt(AB) = 2P, i.e. alpha >= P, with equality iff A = B iff m*beta = 0 iff m = 0 (since beta = e_3(w) + 4Mu > 0). Static extremality = BPS contact. The loci separate only once rotation enters (extremality at a -> m, m != 0). — *Corrections (proven)*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1673 · No single Galois group
The monodromy group of $\widetilde F$ depends on the choice of output role. The directive cover (solve for $D_1$) and the product cover (solve for $P_2$) have different degrees and different groups. A naive ``$\operatorname{Gal}(\widetilde F/\text{base})$'' over a base in which the seam parameter $A$ is treated as free is the group of a \emph{decoupled} problem and describes no actual cover.

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`
- *restatement*: Role S3 ≠ branch S3 guard rail (U-0576, `cella:archive/pre-canon/LEVER_AUDIT.md`)

### U-1674 · non-identification guardrail
The constructions do not provide canonical identifications \[ S_3\not\cong(C_2)^k,\qquad X_r/S_3\not\cong\operatorname{Spec}\Q[U]/(N_k), \qquad \Sigma_r\not\equiv\operatorname{Norm}. \] Local chart recharting and global analytic-continuation monodromy also act on different sets.

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-1682 · ordered horizon reconstruction
\conditional. Under the generic descent and square-class hypotheses, signed radicals lie in $F(U)$, the oriented axis field is obtained by adjoining $m$, and the ordered horizon field is generated by either normalized horizon entropy. The rational entropy product reconstructs its conjugate. — *Conditional*

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-1146 · Organizing principle for horizon parity
Horizon-even objects descend through the reflection quotient.
Horizon-odd objects are covariants of the axial reflection.
Mixed thermodynamic quantities are ratios or combinations of the two. — *new organizing principle*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1693 · Proposition 1.1 (normalization identification) · 🔧 shelf
**Proposition 1.1 (normalization identification).** The normalization of the plane curve `{N_k(u, M) = 0}` over `C(N)` is `X`, via the pair of functions `(u, sigma/4)`.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1183 · R17 physical-sheet isolation + collision classification
MISSING THEOREMS ADDED: lc law + odd-k square + odd-k wall identity (R16); physical-sheet isolation + collision classification (R17). — *ADDED*

Source: `cella:docs/files/RESEARCH_LOG.md`

### U-1209 · Same-S3 independence (commuting S3×S3 pair) · 🔧 shelf
guard rail upgraded: same-S₃ PROVEN independent (commuting S₃×S₃ pair on the 3×3 bigraded array, disjoint degeneration loci over ℚ, falsification-protocol controls) — no longer merely "no canonical map". — *PROVEN*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`
- *restatement*: Same-S3 verdict: commuting S3×S3 (row/column action) (U-1709, `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`)
- *restatement*: Same-S3 verdict: disjoint degeneration loci (U-1710, `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`)

### U-1712 · Sector first laws and Smarr formulas; charge parity (Prop. 2.2 / prop:sectors) · 🔧 shelf
With sector potentials $\Omega_X=-T_X\,\partial_J S_X$, $\Phi_X=-T_X\,\partial_Q S_X$ one finds, exactly, \Omega_L \equiv 0, \Phi_L = \frac{Q}{2M}, M = 2T_LS_L+\Phi_L Q, \Omega_R = \frac{J}{M(2M^2-Q^2)}, \Phi_R = \frac{MQ}{2M^2-Q^2}, M = 2T_RS_R+2\Omega_R J+\Phi_R Q . The left sector is a complete, non-rotating, charged thermodynamic system: the angular momentum couples exclusively to the odd sector. Charge behaves differently: $Q$ appears in both $e_1$ and $\disc$, and couples to both sectors. — *exact; verified in-session*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: sector first laws + Smarr pair (U-1215, `cella:docs/files/RESEARCH_LOG.md`)

### U-1721 · Splitting–temperature identity (Prop. 2.1 / prop:splitting) · 🔧 shelf
Let $\Theta:=S\,T$ on either branch, so that $\Theta_\pm=\pm\sqrt{\disc}/2M$. Then S_+ - S_- \;=\; 4\pi\sqrt{\disc}\;=\;8\pi M\,\Theta_+ . Under the horizon swap $\Theta$ is odd, $\tau(\Theta_\pm)=-\Theta_\pm$, with invariant square $\Theta^2=\disc/4M^2$. The temperature itself is mixed --- $\tau(T_+)=T_-$, an odd numerator over a branch-dependent denominator --- and the two temperatures are Galois-conjugate over the observables, with rational symmetric functions (for $e_2\neq0$) T_+ + T_- \;=\; -\frac{2\pi\disc}{M\,e_2},\qquad T_+ T_- \;=\; -\frac{\disc}{4M^2 e_2}. At $J=Q=0$ the identity returns the Schwarzschild value $T_+=1/8\pi M$ exactly. — *verified in-session as standalone symbolic runs (Appendix, Kerr-Newman identities of Sec.2)*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: splitting-heat identity (U-1223, `cella:docs/files/RESEARCH_LOG.md`)

### U-1726 · Symmetry of the caustic · 🔧 shelf
**Symmetry of the caustic.** The global sign flip `w_i -> -w_i` (all i) is an automorphism of `X` carrying `sigma` to `-sigma`; critical points pair off with opposite critical values. Branch points of the M-cover therefore come in pairs `4M = +-c`. No further deck symmetry preserves `sigma`, so no symmetry forces critical-value coincidences: there is no structural obstruction to (GS).

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1727 · The charge ladder (Prop. 4.1 / prop:ladder) · 🔧 shelf
For $n$ charges the analogous norm has $u$-degree $1,1,4,5$ at $n=1,2,3,4$. In particular: for $n\le2$ the seed is a rational function of the observables --- explicitly, at two charges, m^2=\frac{4\,(M-Q_1-Q_2)(M+Q_1+Q_2)(M-Q_1+Q_2)(M+Q_1-Q_2)}{M^2}, the product of the four BPS walls; at $n=3$ the seed obeys an irreducible quartic (solvable by radicals, though we are not aware of the formula having been written); and $n=4$ is the first quintic. The solvability threshold sits exactly at four charges.

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: ladder / k=2 seed (U-1086, `cella:docs/files/RESEARCH_LOG.md`)
- *restatement*: Known/predicted Galois-monodromy ladder (U-0833, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1729 · The invariant at four charges (Prop. 3.1 / prop:crown) · 🔧 shelf
As an unconditional algebraic identity in the parametrization, e_2 \;=\; S_+S_- \;=\; \pi^2\bigl(4J^2 + N_1N_2N_3N_4\bigr). The Kerr--Newman $Q^4$ is the equal-charge diagonal of the four-fold product. The mass enters only through $(J,N_i)$; with quantized charges the invariant lies on a lattice --- the classical shadow of level matching. The static sectors are $S_{L,R}=2\pi m^2(\Pi_c\pm\Pi_s)$: the Galois-even/odd split is the cosh/sinh product split of the string-theoretic left/right excitation counting. — *unconditional algebraic identity (verified symbolically, per anchors)*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: four-charge e2 formula (U-1026, `cella:docs/files/RESEARCH_LOG.md`)

### U-1748 · Wall factorization of the norm (Prop. 5.1 / prop:walls) · 🔧 shelf
The product of the five branches of the mass fiber is, exactly, \prod_{k=1}^{5}u_k \;=\; \frac{256}{M^{6}}\; \prod_{\varepsilon\in\{\pm1\}^4}\bigl(M+\varepsilon_1Q_1+\varepsilon_2Q_2 +\varepsilon_3Q_3+\varepsilon_4Q_4\bigr), with leading coefficient $\mathrm{lc}(\mathcal N)=-2^{24}M^6$ independent of the charges. Equivalently $\mathcal N(0)=4^{16}\prod_{16}(M\pm Q_1\pm Q_2\pm Q_3\pm Q_4)$: the constant term of the quintic is the black hole evaluated at its own BPS limit ($m\to0$), and the Galois norm vanishes exactly on the union of the sixteen marginal-stability walls. The norm is positive throughout the physical chamber $M>\sum_i|Q_i|$ (consistently with the totally real quintics of Theorem~\ref{thm:S5}) and changes sign across walls: the chamber structure of the charge lattice is read off one coefficient. — *verified exactly at four rational points together with the charge-independence of the leading coefficient*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: Four-charge wall norm (U-1809, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *restatement*: wall-norm / leading coefficient (k=4) (U-1282, `cella:docs/files/RESEARCH_LOG.md`)


## Lemmas

### U-1601 · Collapse of the radical tower; static case (lem:collapse) · 🔧 shelf
Let $w_i=\sqrt{m^2+N_i^2}$ and $u=m^2$. Then, exactly: (i) the branch-compatible signed radicals lie in the quintic field --- there exist $g_i\in\Q[u]/(\mathcal N)$ with $g_i^2\equiv u+N_i^2$ and $\sum_i g_i\equiv 4M$ (certified as polynomial identities modulo $\mathcal N$); (ii) with $A=\prod_i(w_i+m)$, $B=\prod_i(w_i-m)$ one has $AB=\prod_iN_i^2\in\Q$, so that $y:=(S_++S_-)/\pi=\sqrt A+\sqrt B$ satisfies y^2 \;=\; \gamma(u)\;:=\;2\Bigl[e_4(w)+u\,e_2(w)+u^2+\textstyle\prod_iN_i\Bigr] \;\in\;\Q[u]/(\mathcal N). — *certified as polynomial identities modulo N*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: Canonical cover tower (static four-charge) (U-0804, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *restatement*: Entropy variable normalization (U-0974, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *restatement*: Generic tower relations alpha, beta, gamma in K (U-1041, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1658 · Lemma 2.1 (places over u = infinity) · 🔧 shelf
**Lemma 2.1 (places over u = infinity).** The completion of `E` at `u = infinity` is a product of `2^(k-1)` copies of `C(N)((t))`, `t = u^(-1/2)`, indexed by sign classes `{eta, -eta}`. At the place of class `eta`,

sigma = a_eta t^(-1) + (B_eta / 2) t + O(t^3),
a_eta = sum_i eta_i,      B_eta = sum_i eta_i N_i^2.

If `a_eta != 0` (unbalanced class): `sigma` has a simple pole, so the map `sigma : X -> P^1` is **unramified** there and the place maps to `M = infinity` with local degree one. If `a_eta = 0` (balanced class, even k): by the standing hypothesis `B_eta != 0`, `sigma` has a simple zero, so the map is **unramified** there as well.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1659 · Lemma 2.3 (contact places) · 🔧 shelf
**Lemma 2.3 (contact places).** At each of the `2^(k-1)` places over `u = -N_i^2`, with uniformizer `tau = w_i` (so `u = tau^2 - N_i^2`),

sigma = eta_i tau + sum_{j != i} eta_j w_j(tau^2 - N_i^2),
d sigma / d tau = eta_i + O(tau) != 0.

The map `sigma` is **unramified** at every contact place.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1660 · Lemma 2.4 (finite non-contact places) · 🔧 shelf
**Lemma 2.4 (finite non-contact places).** At every other place of `X`, `u` is a local uniformizer and

d sigma / d u = (1/2) sum_i eta_i / w_i .

The map `sigma` ramifies exactly where this vanishes.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1661 · Lemma A (pure power ⇒ cyclic) · 🔧 shelf
The cover $x^m = c$ over the $c$-line has monodromy group $C_m$. \emph{Proof.} $x^m - c$ ramifies only at $c = 0$ (and at $c = \infty$), where all $m$ sheets meet --- total ramification. The local monodromy is the single $m$-cycle $x_k \mapsto \omega x_k$ with $\omega = e^{2\pi i/m}$, and $\langle\,m\text{-cycle}\,\rangle = C_m$. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1663 · Lemma B (trinomial ⇒ symmetric) · 🔧 shelf
The cover $x^m + sx - c$ over the $c$-line ($s \neq 0$ fixed) has monodromy group $S_m$. \emph{Proof.} Three steps: (1) Connected: the relation exhibits the cover as the graph of a function, so the cover is connected and the monodromy transitive. (2) Branch points: the $m-1$ critical points are simple and non-degenerate (Morse), each contributing a single transposition. (3) Assembly: transitivity forces the graph on $m$ sheets whose edges are those $m-1$ transpositions to be connected; a connected graph on $m$ vertices with $m-1$ edges is a spanning tree, and transpositions along a tree generate $S_m$. (Riemann--Hurwitz check confirms genus 0.) — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1665 · Lemma B' (coprime trinomial ⇒ symmetric, all k) · 🔧 shelf
For $\gcd(m,k)=1$ with $1\le k\le m-1$ and $s\neq0$ fixed, the cover $x^m + s\,x^k - c$ over the $c$-line has monodromy $S_m$. (Lemma B is the case $k=1$.) \emph{Proof.} Four steps read off the branch data: transitive (degree-$m$ rational map argument); branch inventory (an $m$-cycle at $c=\infty$, a $k$-cycle at $c=0$ if $k>1$, and $m-k$ transpositions at distinct outer critical values, distinctness forced by $\gcd(k,m-k)=\gcd(k,m)=1$); primitive (a nontrivial block system is ruled out via the product-of-monodromies relation and $\gcd(m,k)=1$); finish (primitivity plus the presence of a transposition forces the transpositions to connect all sheets and generate $S_m$). — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1666 · Lemma C (the gcd law, interpolating A and B) · 🔧 shelf
The cover $x^m + s\,x^k - c$ over the $c$-line ($s\neq 0$ fixed, $0\le k\le m-1$) has monodromy the imprimitive wreath \[ C_{d}\wr S_{m/d}, \qquad d = \gcd(m,k), \quad \text{order } d^{\,m/d}\,(m/d)!, \] under the convention $\gcd(m,0)=m$. Lemmas A and B' are its endpoints: a pure power ($k=0$) gives $d=m$, hence $C_m\wr S_1 = C_m$; a coupling coprime to $m$ ($d=1$) gives $C_1\wr S_m = S_m$. \emph{Proof (reduction).} With $d=\gcd(m,k)$, $m=dm'$, $k=dk'$, $\gcd(m',k')=1$, substitute $y=x^d$: the roots split into $m'$ blocks of $d$; within-block monodromy is $C_d$ by Lemma A; the reduced trinomial has coprime exponents, hence full symmetric monodromy $S_{m'}$ by Lemma B'; assembling to $C_d\wr S_{m'}$. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`
- *restatement*: V.4 Lemma C (gcd law) for the cover monodromy (U-0679, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)


## Corollarys

### U-1607 · Corollary 2.2 (degree law = pole count) · 🔧 shelf
**Corollary 2.2 (degree law = pole count).** `deg(sigma : X -> P^1) = #{unbalanced classes} = delta_k.` This re-derives the NPS degree law (R2) as the pole divisor of `sigma` and identifies the even-k binomial correction as the count of balanced places, where `sigma` is finite.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1640 · Gal(N_k / C(N)(M)) as monodromy group · 🔧 shelf
Gal(N_k / C(N)(M)) = monodromy group of the map  sigma/4 : X -> P^1.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`


## Definitions

### U-0878 · Algebraic k-ellipse E_k(4M) · 🔧 shelf
E_k(4M)
 = { (x,y) : sum_i sqrt(x^2 + (y-N_i)^2) = 4M }

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1590 · Base field F_0 hypotheses · 🔧 shelf
Fix k >= 3 and a base field `F_0` of characteristic zero containing `N_1, ..., N_k` with `N_i != 0`, `N_i^2` pairwise distinct, and (for even k) `sum_i eta_i N_i^2 != 0` for every balanced sign vector `eta` (`sum eta_i = 0`). The two cases used below are `F_0 = C(N)` (geometry, N generic) and `F_0 = Q(N)` (arithmetic).

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-0895 · Bridge points and axial distance · 🔧 shelf
P = (m,0),
F_i = (0,N_i),
d(P,F_i) = sqrt(m^2 + N_i^2).

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1612 · DBP surface, worked family · 🔧 shelf
We work with \[ F(D,S,P) = D^{m_D} + DS + P^{m_P} - 3 = 0, \] with integers $m_D, m_P \ge 2$ and role assignment $(D,S,P) = (\text{directive}, \text{substrate}, \text{product})$. The two running examples are the \textbf{cubic} ($m_D=3,\,m_P=2$, i.e.~$D^3+DS+P^2-3$) and the \textbf{keystone} ($m_D=m_P=2$, i.e.~$D^2+DS+P^2-3$). Two higher fixtures, $(3,3)$ and $(4,4)$, appear in §4--§6.

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1667 · Lifted correspondence · 🔧 shelf
The lifted system is the tower \[ P_1^{m_P} = A, \qquad P_2^{m_P} = 3 - P_1^{m_D} - P_1 S_2, \] which for the cubic is $P_2^2 = 3 - P_1 C$ ($C = A+S_2$) and for the keystone $P_2^2 = 3 - P_1(P_1+S_2)$. The seam is the intermediate sheet over which the product sits. This lift is the working object for every monodromy measurement below.

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1129 · NS-001 Object · 🔧 shelf
Tuple `(B,X->B,G,C,s_phys,Omega,I,W)` — *LEAD*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0837 · NS-002 Morphism
Must preserve cover, action, chamber, branch rule, and covariants — *EMPTY*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1130 · NS-003 Equivalence
Isomorphism over base compatible with physical data — *LEAD*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1131 · NS-004 Invariants · 🔧 shelf
Descended observable algebra, norms, discriminants, parity grading — *EVIDENCE*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1133 · NS-006 Operations
Quotient, pullback/base change, product, restriction to chamber — *LEAD*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0838 · NS-008 Duality
Possible relation between cover action and charge/focus dualities — *OPEN*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0839 · NS-009 Reconstruction
Recover cover or physical branch from invariant/covariant data. [v0.2] Minimal reconstruction problem stated: which single covariants generate the total field over `B`? First instance PROVED (E-010: either normalized horizon entropy alone, pivot = area product) — *EVIDENCE*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0840 · NS-010 Representation
Realizations as k-ellipses, horizon covers, or other systems — *LEAD*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0844 · Phased vs. scrambled ambiguity typing (monodromy wreath dichotomy, L0) · 🔧 shelf
**(1) L0 now** — ambiguity typing for solves: *phased* (cyclic; one U(1) datum resolves the branch) vs *scrambled* (symmetric; branch identity unrecoverable for m ≥ 5) enters the refusal/certificate vocabulary — *core laws PROVEN*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

### U-1196 · REM-002
Joint interaction of chamber geometry and deck parity — *EVIDENCE*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1221 · Signed-radical norm p_k and axial restriction N_k · 🔧 shelf
p_k(x,y)
 = product_{eps in {+1,-1}^k}
   [4M - sum_i eps_i sqrt(x^2 + (y-N_i)^2)],

p_k(m,0) = N_k(m^2).

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1222 · Six degeneracy loci · 🔧 shelf
1. BPS/axis contact:            m = 0;
2. horizon extremality:         S_+ = S_-;
3. mass-fiber discriminant:     Disc_u N_k = 0;
4. coincident foci:             N_i^2 = N_j^2;
5. entropy square branching:    gamma = 0;
6. ordered-horizon branching:   gamma - 4P = 0.

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1239 · Temperature even/odd decomposition · 🔧 shelf
T_even = (T_+ + T_-)/2,
T_odd  = (T_+ - T_-)/2.

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`


## Notations

### U-0889 · B · 🔧 shelf
Observable parameter space — *EVIDENCE*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1597 · Certainty tiers (inline throughout) · 🔧 shelf
\textbf{[proven]}: an exact algebraic fact by closed-form argument.
\textbf{[symbolic]}: verified in exact computer algebra for the stated family (e.g.\ $m_D=2,3,4$), not proved in closed form for all parameters.
\textbf{[computer-verified]}: established by numerically certified monodromy on a specific surface under the gates of the Appendix.
\textbf{[conjecture]}: with supporting evidence stated.
\textbf{[interpretation]}: an interpretive reading, not a theorem.

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-0824 · G · 🔧 shelf
Deck, Galois, or monodromy action — *EVIDENCE*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1647 · Global cover data: signed norm, oriented axial lift, sign group, deck group · 🔧 shelf
For real parameters $(M,N_1,\ldots,N_k)$ define \[ w_i(U)=\sqrt{U+N_i^2},\qquad s_\varepsilon(U)=\sum_i\varepsilon_iw_i(U), \quad\varepsilon\in\{\pm1\}^k. \] The signed norm is the polynomial \[ N_k(U)=\prod_{\varepsilon\in\{\pm1\}^k} \left(4M-s_\varepsilon(U)\right), \] and its oriented axial lift is $q_k(m)=N_k(m^2)$. We distinguish \[ H_{\mathrm{sign}}=(C_2)^k,\qquad G_{\mathrm{deck}}=\langle\tau\rangle,\quad\tau(m)=-m, \] from $G_{\mathrm{act}}$ and any global monodromy group; here $C_2$ is the cyclic group of order two.

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-1054 · I · 🔧 shelf
Invariant and covariant observable algebra — *EVIDENCE*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1678 · Notation collision ledger · 🔧 shelf
mass square & $U=m^2$ & metric-family $u$\\ coordinate--coordinate metric weight & $\eta$ & mass-square $u$\\ channel polynomial variable & $v$ & mass-square $U$\\ gradient norm & $q=g^{\mathsf T}g$ & charge $Q$ without context\\ active chart group & $G_{\mathrm{act}}=S_3$ & global monodromy group\\ sign group & $H_{\mathrm{sign}}=(C_2)^k$ & axial deck group\\ axial deck group & $G_{\mathrm{deck}}=\langle\tau\rangle$ & charge reflection\\ mass chamber & $\Cham$ & outer KN wedge $\Wp$\\ channel tuple & $(\kc,\kint,\ks)$ & alternating tuple orders

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-1126 · NPS anchor confirmation (external, cited)
ANCHORS VERIFIED: NPS math/0702005 (degree theorem + determinantal rep + weighted/higher-dim extension confirmed from source); Jiang-Han 1908.01414 exists (contents unswept). CY 9603147 pin still on the sweep list. — *confirmed from source / unswept*

Source: `cella:docs/files/RESEARCH_LOG.md`

### U-0846 · pi:X->B · 🔧 shelf
Finite algebraic cover of branch data — *EVIDENCE*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1230 · Status vocabulary tiers · 🔧 shelf
IMPORTED / ESTABLISHED / PROOF SUPPLIED / PROOF-READY / PREDICTED / EXPLORATORY status tiers with meanings, plus the rule: "The program should promote claims only in that order. Numerical agreement is evidence, not promotion by enthusiasm."

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-0863 · Wall-arrangement interpretation dictionary · 🔧 shelf
signed focal sheets -> signed BPS walls,
physical sign chamber -> physical BPS inequality,
wall union -> zero locus of the Galois norm,
wall intersections -> higher degeneracy strata.

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`


## Formulas

### U-1596 · Caustic count (ramification divisor degree of sigma) · 🔧 shelf
**Caustic count.** Riemann–Hurwitz for `sigma : X -> P^1` of degree `delta_k`:

deg(ramification divisor) = 2g - 2 + 2 delta_k
                          = 2^(k-1) (k-3) + 2 delta_k,

supported entirely on the critical-sheet locus (Theorem A). Under (GS) this is exactly the number of folds. Values: 8 (k=3), 18 (k=4), 64 (k=5), 140 (k=6). Unconditionally this counts the solutions of `sum_i eta_i / w_i = 0` on `X` with multiplicity — a closed-form census of the critical-sheet mechanism.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-0909 · Central physical family (multi-charge mass relation) · 🔧 shelf
4M = sum_{i=1}^k sqrt(m^2 + N_i^2),
N_i = 4Q_i,
u = m^2.

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`
- *special-case*: Four-radical seed-mass relation (eq:massfiber) (U-1639, `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`)

### U-1608 · Coupling anisotropy A_c (role-channel companion) · 🔧 shelf
To each point of a DBP surface one attaches the three role-output coupling curvatures $\kappa_{c,P}, \kappa_{c,D}, \kappa_{c,S}$ (the mixed second-jet of each role's graph, normalised by $q_0 = 1 + f_D^2 + f_S^2$) and the $S_3$-symmetric \textbf{coupling anisotropy} \[ \mathcal A_c = \sum_{i<j}(\kappa_{c,i} - \kappa_{c,j})^2 = 2\big(e_1^2 - 3e_2\big) = 3\,\big\|P_{\mathbf 2}\,\kappa_c\big\|^2, \] the squared norm of the projection of the channel vector onto the standard $2$-dimensional irrep of $S_3$. ... the keystone is the witness: globally it is symmetric ($m_D=m_P=2$, recovery ratio $1$), yet locally it is irreducibly anisotropic --- at $(1,1,1)$, $\mathcal A_c = \tfrac{42793}{1555848} > 0$, computer-verified by three independent closed forms. — *[computer-verified]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1626 · Eliminant of the self-glue construction · 🔧 shelf
\boxed{\;\widetilde F_{m_D,m_P} = \operatorname{Res}_Z\!\big(Z^{m_P}-A,\; Z^{m_D}+S_2 Z - B\big) = 0\;}\qquad (A = 3 - D_1^{m_D} - D_1 S_1). This is the construction in full generality, exact in $\mathbb Q[D_1,S_1,S_2,P_2]$ for every $(m_D,m_P)$. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1628 · eq:quadratic — horizon entropy quadratic and roots · 🔧 shelf
S^2 - e_1 S + e_2 = 0,\qquad e_1 = 2\pi\,(2M^2-Q^2),\qquad e_2 = \pi^2\,(4J^2+Q^4). ... S_\pm \;=\; \pi\bigl(2M^2-Q^2 \pm 2\sqrt{\disc}\,\bigr), \qquad \disc \;=\; M^4 - M^2Q^2 - J^2 , with $e_1^2-4e_2 = 16\pi^2\disc$. — *verified symbolically*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: deck transformation = horizon swap (U-0936, `cella:docs/files/RESEARCH_LOG.md`)
- *restatement*: E-001 (U-0816, `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`)
- *restatement*: KN entropy quadratic / e1,e2 (U-1763, `cella:docs/files/RESEARCH_LOG.md`)

### U-1629 · eq:U — fundamental relation · 🔧 shelf
M^2 \;=\; U(S,J,Q)\;=\;\frac{S}{4\pi}+\frac{\pi J^2}{S}+\frac{Q^2}{2}+\frac{\pi Q^4}{4S}, with conjugate potentials $T=U_S/2M$, $\Omega=U_J/2M$, $\Phi=U_Q/2M$.

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`

### U-1656 · Left/right sector entropies and temperatures dictionary · 🔧 shelf
S_L=\tfrac12(S_++S_-)=\tfrac12 e_1=\pi(2M^2-Q^2), \qquad S_R=\tfrac12(S_+-S_-)=2\pi\sqrt{\disc}, ... T_L = \frac{1}{4\pi M} \quad\text{(mass only: $J$ and $Q$ drop out)}, T_R = \frac{\sqrt{\disc}}{M\,e_1}, \frac{1}{T_\pm} = \frac{1}{T_L}\pm\frac{1}{T_R} \quad\text{(harmonic composition)}, \Bigl(\frac{T_R}{T_L}\Bigr)^{\!2} = 1-\frac{4e_2}{e_1^2} = \frac{S_R^2}{S_L^2}. — *exact identities (Appendix); verified in-session*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: L/R dictionary (U-1085, `cella:docs/files/RESEARCH_LOG.md`)
- *restatement*: harmonic temperature relation (U-1047, `cella:docs/files/RESEARCH_LOG.md`)
- *restatement*: ratio-squared identity (U-1185, `cella:docs/files/RESEARCH_LOG.md`)

### U-1684 · Parity split of the eliminant at m_P=2 · 🔧 shelf
m_D = 2k:\quad Z^{m_D}=A^k \;\Rightarrow\; \widetilde F_{2k,2} = (B - A^k)^2 - A\,S_2^2,\\
m_D = 2k{+}1:\quad Z^{m_D}=Z A^k \;\Rightarrow\; \widetilde F_{2k+1,2} = B^2 - A\,(A^k + S_2)^2. The keystone is the even case at $k=1$, $\widetilde F_{2,2}=(B-A)^2 - A S_2^2$; the cubic is the odd case at $k=1$, $\widetilde F_{3,2}=B^2 - A(A+S_2)^2$, with $C := A+S_2$. — *[symbolic]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1702 · Reproducibility note: A-block polynomials · 🔧 shelf
The $A$-block polynomials used above are, at $m_P=2$, $A(A+S_2)^2 - B^2 = 0$, and at $m_P=3$ for $(3,3)$, $A S_2^3 - (B-A)^3 = 0$ (both degree $3$ in $A$, both irreducible with non-square discriminant at the tested points).

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`


## Constructions

### U-0886 · axial 4-ellipse identification · 🔧 shelf
4M = Σ√(m²+N_i²) is the axial section of a 4-ellipse (foci (0,N_i))

Source: `cella:docs/files/RESEARCH_LOG.md`
- *restatement*: E-002 (U-0959, `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`)

### U-0894 · Branch-typed inversion with certified-permutation continuation gates (L1) · 🔧 shelf
**(2) L1** — branch-typed inversion with certified-permutation continuation gates (census machinery = existing design; admission candidate when solves land) — *core laws PROVEN*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

### U-0898 · CAND-001 provisional data tuple · 🔧 shelf
T = (B, pi:X->B, G, C, s_phys, Omega, I, W) — *provisional*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0803 · CAND-001 provisional descriptor
Cover–chamber descent system — *provisional (This is a descriptor, not a proposed permanent name.)*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1598 · Certified numerical monodromy protocol · 🔧 shelf
Monodromy groups are obtained by numerical analytic continuation of the sheets around based loops in the punctured base, under the following gates, all of which must pass at every accepted continuation step: 1. Root residual on every defining equation, required $< 10^{-9}$. 2. Bijective closure: the nearest-neighbour sheet assignment must be a bijection. 3. Motion-ratio safety: the maximum sheet motion over minimum sheet separation must stay small, enforced as a rejection criterion. 4. Group from permutations: the group is generated from the measured permutations and its order computed by a permutation-group routine, never inferred. 5. Byte-stability: each run is repeated and the report's content hash compared; runs are byte-identical, independence further checked at a second basepoint.

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-0819 · Field architecture tower diagram · 🔧 shelf
F: physical observables --(degree 5)--> K = F(u) = F(gamma); K --(m²=u)--> K(m): axial cover; K --(y²=gamma)--> K(y): entropy-sum cover; K(m) and K(y) --> H = K(m,y): ordered horizons.

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1637 · Forward self-glue · 🔧 shelf
Take two copies of $F$. Stage one is $F(D_1,S_1,P_1)=0$; stage two is $F(D_2,S_2,P_2)=0$ with the \textbf{seam identification} $D_2 := P_1$. Writing \[ A := 3 - D_1^{m_D} - D_1 S_1, \qquad\text{so that}\qquad P_1^{m_P} = A, \] stage two becomes $P_1^{m_D} + P_1 S_2 + P_2^{m_P} - 3 = 0$. Eliminating the seam variable $P_1$ (by resultant with $P_1^{m_P} - A$) yields a four-variable hypersurface $\widetilde F(D_1,S_1,S_2,P_2)=0$.

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1655 · Layered measurement protocol (preferred) · 🔧 shelf
For an imprimitive wreath cover, the two layers are measured separately in a clean low-dimensional base rather than around a single generic line. For the directive cover: block swaps via $S_2$-loops around the seam-trinomial discriminant $-4S_2^3 - 27 B^2 = 0$, and within-block permutations via $S_1$-loops around the directive-trinomial discriminant $-4S_1^3 - 27(3-A)^2 = 0$, with $P_2$ fixed. This keeps every loop well-conditioned and never runs a lasso through a near-collision of two blocks --- the failure mode of the naive generic-line method.

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`


## Worked-Results

### U-1588 · Attractor as Vieta; duality as symmetry of e2 · 🔧 shelf
At the branch point the double root gives $S_{\rm ext}=e_1/2=\sqrt{e_2}=\pi\sqrt{4J^2+Q^4}$: the extremal entropy is the square root of the constant term, mass-independent by inspection --- the attractor-mechanism entropy formula appearing as Vieta's formula at the discriminant-zero locus. For dyonic Kerr--Newman ($Q^2\to Q_e^2+Q_m^2$) the electromagnetic duality group is exactly the symmetry group of $e_2$: $e_1,e_2,\disc$ are $SO(2)$-invariant, the sector potentials transform as duality doublets, both sector Smarr formulas hold dyonically, and $T_L=1/4\pi M$ is duality-blind (all verified exactly). — *all verified exactly*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: attractor = Vieta root (U-1752, `cella:docs/files/RESEARCH_LOG.md`)
- *restatement*: EM duality / dyonic Smarr (U-0969, `cella:docs/files/RESEARCH_LOG.md`)

### U-0908 · Cardy/CMS/Wang–Liu match
Cardy/CMS/Wang–Liu match — *match*

Source: `cella:docs/files/RESEARCH_LOG.md`

### U-1613 · Dedekind witnesses for Theorem S5 · 🔧 shelf
Point A: $M=3$, $Q=(\frac13,\frac12,\frac25,\frac37)$; irreducible; witness $p=53$, type $(2,3)$; $5$-cycles at $p=41,43$. Point B: $M=15$, $Q=(1,2,3,5)$; irreducible; witness $p=23$; $5$-cycles at $p=29,43,47$. Point C: $M=2$, $Q=(\frac27,\frac59,\frac14,\frac4{11})$; irreducible; witness $p=31$. All quintics separable and totally real; the physical root verified on each to residuals $\le10^{-15}$ (exact irreducibility making the identification rigorous).

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`

### U-1616 · Degree count and leading coefficient of the norm; two-charge closed form derivation (app:degree) · 🔧 shelf
For large $u$ each factor of \eqref{eq:norm} behaves as $4M-(\sum_i\varepsilon_i)\sqrt u+O(u^{-1/2})$. Pairing $\varepsilon$ with $-\varepsilon$: the aligned pair contributes $16M^2-16u+\dots$, each of the four $|\sum\varepsilon|=2$ pairs contributes $16M^2-4u+\dots$, and each of the three balanced pairs contributes $16M^2+O(1)$; half-integer powers cancel because $\mathcal N$ is a polynomial. Hence $\deg_u\mathcal N=1+4+0=5$ and $\mathrm{lc}=(-16)(-4)^4(4M)^6=-2^{24}M^6$. The same count gives degrees $1,1,4$ at $n=1,2,3$ charges; at $n=2$ the norm is linear in $u$ and solving it yields the wall-product closed form of Proposition~\ref{prop:ladder}.

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`
- *restatement*: Norm form of the mass fiber (eq:norm) (U-1677, `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`)

### U-0962 · E-005
Generic descent `w_i in K=F(u)` — *PROVED*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0967 · E-010 · 🔧 shelf
Ordered-horizon field reconstruction: `F(Shat_+, Shat_-) = K(m,y)`; either normalized horizon entropy ALONE generates it, pivot `Shat_+ Shat_- = P` — *PROVED*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1011 · F5: abelianization and solvability of Sym(m) wr Sym(m)
Independent solvability cliff: Sym(m) ≀ Sym(m) contains A_m, non-solvable for m ≥ 5; the cubic's S₃ ≀ S₃ is solvable; the "backward/expensive non-abelian part" is qualitatively different above m=4, only measured at m ≤ 3. The abelianization was pinned ((Z/2)² always) — but abelianization is blind to solvability; we read the one invariant that doesn't see the cliff. — *[m ≤ 3 measured; full derived series + m ≥ 5 + non-separable unmapped]*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`
- *special-case*: Abelianisation of the directive cover (U-1580, `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`)
- *restatement*: Frontier item F5 — separable/solvable walls on the monodromy side, partially native (U-0823, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)

### U-1014 · FAIL-001
Treat the complete structure as an axial k-ellipse — *Essential so far*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1015 · FAIL-002
Treat physical system as only a field extension — *Essential so far*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1016 · FAIL-003
Treat all observables as invariants/covariants — *Possibly repairable*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0828 · Galois/monodromy bridge for resolvent cubic
x⁴ − x − 1 (Gal S₄) → resolvent cubic y³ + 4y − 1, irreducible, discriminant −283 (non-square) → Gal = S₃ = S₄/V₄. The resolvent S₃ is realised as the monodromy of the resolvent cubic — but that monodromy is again S₄/V₄. — *[computer-verified]*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

### U-1646 · Genus derivation checks (g=0 at k=2, g=1 at k=3, values at k=4,5,6) · 🔧 shelf
Checks: `g = 0` at `k = 2` — the curve is rational, which **is** the two-charge closed form (the wall-product seed); `g = 1` at `k = 3` — the solvable quartic rides an elliptic curve; `g = 5, 17, 49` at `k = 4, 5, 6`.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1654 · Keystone as falsification test
The keystone $m_D = m_P = 2$ was chosen to break the morphology: if the directive cover threw up an $S_3$ or any $3$-cycle when both roles enter quadratically, the ``layer group $=$ extraction-Galois'' law would die. It does not. [Table: degree spectrum $(9,3,2,4)$ cubic vs $(4,2,2,4)$ keystone; product cover $D_4$ order 8 both; directive cover $S_3\wr S_3$ order 1296 (cubic) vs $D_4$ order 8 (keystone); cube-root strata yes (directive) vs none; block structure $3\times3$/$2\times2$ vs $2\times2$ on both.] Every entry matches the frozen prediction: both covers imprimitive with the seam as block system, all branching quadratic on the keystone, no $3$-cycle anywhere. — *[computer-verified]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1700 · Remark (Scope): five sheets and non-certified sector-temperature non-radicality
The non-radicality of the sector temperatures $T_{L,R}$ is plausible by inheritance but is not certified here. The five sheets of the quintic are realized, at the certified points, by the all-plus sign pattern and the four single-flip patterns: the Galois orbit of a four-charge black hole over its own observables consists of the hole and its four one-charge-conjugate shadows. Single charge conjugations act on the base $(e_1,e_2)$ data --- they move between quintic sheets --- while the deck transformation of each entropy pair remains $\sqrt{\disc}\mapsto-\sqrt{\disc}$. — *plausible by inheritance but is not certified here*

Source: `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`

### U-1706 · Routes to proving Lemma (GS)
1. Per fixed k, (GS) is a finite computation (a resultant discriminant check on the caustic), and the Dedekind certificate is a cheaper substitute; the verified range can be extended indefinitely one k at a time.
2. For all k uniformly, two candidate proofs: (a) hierarchical charges `N_i ~ t^i, t -> 0`, localizing each critical point into an effective three-charge cell where the k = 3 caustic (8 points on an elliptic curve) is explicit; (b) the real fold sequence along the chamber boundary, using the real sheet arrangement already controlled by the saturation theorem.
3. No symmetry obstruction exists (Section 5, caustic symmetry).

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1732 · Theorem B proof: transposition-graph connectivity argument
Under (GS), each branch point of `sigma` lies under exactly one simple fold; the fiber degenerates by exactly one quadratic merge, so the local monodromy is a single transposition. The monodromy group `G` is generated by these transpositions (Theorem A(1)) and is transitive (I3). The orbits of the subgroup generated by all transpositions in `G` are the connected components of the transposition graph; since that subgroup is `G` itself, transitivity makes the graph connected; a connected transposition graph on `delta_k` vertices generates `S_{delta_k}`. Hence the geometric group is full; the arithmetic group, squeezed between it and `S_{delta_k}`, is full. (GS) is a Zariski-open condition on N (simplicity and distinctness of critical values are open), so one witness point gives the generic statement.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1743 · Uniform primitivity mechanism (large-prime-cycle argument) · 🔧 shelf
The primitivity mechanism, uniform in n: a p-cycle with prime `p > n/2` acts trivially on any block system (p exceeds the block count, so each block is preserved; then its cycle would have to fit inside a block of size < p). Combined with Jordan (`p <= n-3`) this forces `A_n <= G`.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-0678 · V.3 The j=128 aliasing triple — the group is blind; branch config resolves
Three distinct forms `(λ,h,b) = (1,½,0),(1,1,−1),(1,¼,½)` all have `σ=1`, all `j=128`. The abstract monodromy group is `D₄` for all three (both scalar `j` AND the Galois group over-collapse). The discriminating invariant is the **branch configuration**: omega-multiplicity (2 vs 4) + block signature (indef/def) separates all three. `[proven; group + multiplicities + signatures]`. CALC-25 · **[CONTAINER]** (`mono_galois.py`). — *[proven; group + multiplicities + signatures]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- *restatement*: Abstract monodromy group D4 also aliases the j=128 triple; branch configuration discriminates (CALC-25 / Part E.5) (U-0802, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)


## Results

### U-1595 · Branch authority · 🔧 shelf
With $A$ held fixed, the product branches sit at $C = \pm 3/\sqrt A$ (for $m_P=2$), i.e.~at \[ S_2^{(+)} = +\tfrac{3}{\sqrt A} - A \ (\text{the }{+}P_1\text{ branch}),\qquad S_2^{(-)} = -\tfrac{3}{\sqrt A} - A \ (\text{the }{-}P_1\text{ branch}). \] A loop of $S_2$ around $S_2^{(+)}$ swaps only the $+P_1$ product pair ($(0\,1)$); a loop around $S_2^{(-)}$ swaps only the $-P_1$ pair ($(2\,3)$). — *[computer-verified]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1617 · Degree spectrum law, m_P=2 · 🔧 shelf
For $F = D^{m_D}+DS+P^2-3$ the degrees of $(D_1,S_1,S_2,P_2)$ in $\widetilde F$ are \[ (\deg_{D_1}, \deg_{S_1}, \deg_{S_2}, \deg_{P_2}) = (m_D^2,\; m_D,\; m_P,\; m_P^2), \] verified symbolically for $m_D \in \{2,3,4\}$. — *[symbolic]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1672 · n-stage degree spectrum · 🔧 shelf
For the $n$-stage composite with external variables $(D_1,S_1,\dots,S_n,P_n)$, the degrees in the full eliminant are \[ \deg(D_1) = m_D^{\,n},\qquad \deg(S_j) = m_P^{\,j-1} m_D^{\,n-j}\ (1\le j\le n),\qquad \deg(P_n) = m_P^{\,n}, \] verified symbolically for $n=2,3$ across $(m_D,m_P)\in\{(2,2),(3,2),(2,3),(3,3)\}$. The cubic three-stage instance is $(27,9,6,4,8)$. The recovery-arrow ratio is \[ \frac{\deg(D_1)}{\deg(P_n)} = \Big(\frac{m_D}{m_P}\Big)^{\!n}. \] — *[symbolic]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1680 · Omega signature · 🔧 shelf
$S_2$ satisfies $\partial A/\partial S_2 = 0$ and (writing $C$ for the stage-two directive) $\partial C/\partial S_2 = 1$: it moves the product directive one-to-one while leaving the seam invariant. No other coordinate does this --- $\partial A/\partial S_1 = -D_1 \neq 0$ and $\partial A/\partial D_1 = -m_D D_1^{m_D-1} - S_1 \neq 0$. — *[proven]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`


## Examples

### U-1634 · First even case beyond k=4 behaves like odd cases
The first even case beyond k = 4 behaves identically to the odd cases: the balanced classes are zeros of `sigma`, unramified and monodromically invisible (Lemma 2.1), exactly as the fold principle predicts.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1648 · Guardrail: banked degenerate special-charge example
Generic is not universal: special charge vectors degenerate (the banked `2^30 (3-u)(15-u)^4` example); physical instances need per-point certificates, unchanged.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-1917 · Precommitted exact AC-fold root fixture · 🔧 shelf
At (P,Q,X,E)=(1,0,1,2), F(v)=v^2-4v+1, Delta=12, v_high=2+sqrt(3) lies in (3,4), and v_low=2-sqrt(3) lies in (0,1). One loop swaps the roots and two loops fix them. — *hostile fixture*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/10_post8_universalization/R3_AC_FOLD_INDEPENDENT_REALIZATION_THEOREM_v1.0.md`

### U-1701 · Remark: the banked two-mechanism decomposition, explained
**Remark (the banked two-mechanism decomposition, explained).** The corpus's discriminant decomposition — sheet-collision plus critical-sheet — acquires its monodromic content: the collisions are monodromically inert; the critical sheets generate everything. This also explains structurally why the k = 5 computation destroyed the affine (C_2)^4 torsor labeling: a fold exchanges two roots of a single local analytic branch, an operation with no relation to the sign-class labels, so no label structure can be monodromy-invariant once folds exist.

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`

### U-0688 · Worked example: Abel-Ruffini is blind to the n=3->4 transition
Abel–Ruffini "explains" the n=4→5 boundary as the solvable/non-solvable line — but it is structurally blind to the n=3→4 transition (none → quotient shape), which is the carrier's most important move and sits entirely inside the solvable region (S₃, S₄ both solvable). So solvability is the wrong reading of our transition; the honest object underneath is the normal-subgroup lattice, of which solvability is just one lossy projection. We then measured the wall ourselves — the derived series stalling at A₅ (CALC-11) — instead of citing the theorem. — *(load-bearing worked example; no separate tier tag given)*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`


## Predictions

### U-0805 · Cascade recovery asymmetry on fitted staged surfaces
**(3) L2/L3, TRANSFER CONJECTURE [interpretation]** — cascade hardness: staged plants are self-glue compositions, and the recovery asymmetry `(m_D/m_P)^n` would give root-cause inversion a *derived hardness type per stage*; exact-cover theorem, untested on fitted surfaces — **named discovery-loop candidate: "cascade recovery asymmetry on fitted staged surfaces"**. — *TRANSFER CONJECTURE [interpretation]*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

### U-0810 · DBP local-to-global falsifiable question
local recharting-orbit or valuation normal form
        -> local ramification index / inertia conjugacy class
        -> branch-cycle generator
        -> global closure monodromy.

The falsifiable question is:

> Does the active-recharting orbit of a generic discriminant germ determine the local inertia conjugacy class? — *falsifiable question*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_STRATEGIC_DIRECTION_MEMO_2026-07-10.md`

### U-0822 · Frontier item F4 — local↔global isthmus never computed
The residue-cycle-type bridge -- A_c's pole residue at a role boundary and the monodromy cycle type at that ramification locus -- is named as open in the role-channel, GTD, and monodromy papers, computed in none. — *named in 3 papers; never calculated*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0832 · k=5 Galois-group outcome classification
| Outcome at k = 5 | What it means | Next programme |
|---|---|---|
| Full `S_16` | Strong evidence for a generic symmetric-group family | Formulate and prove an all-`k` monodromy theorem |
| Proper structured subgroup | Hidden sign/pencil symmetry survives elimination | Classify the resulting family; this may be the more interesting outcome |
| Degenerate specialization | Poor test point | Replace it; do not generalize from it |

Source: `cella:docs/files/GALOIS_K_ELLIPSE_STRATEGIC_DIRECTION_MEMO_2026-07-10.md`

### U-0395 · Lattice frame: normal-subgroup lattice as common source of both transitions
Both transitions we can actually see are readings of the role group's normal-subgroup lattice: S₃ has only {1, A₃, S₃}; S₄ gains the normal V₄ (and A₄) — exactly the V₄ whose quotient S₄/V₄ ≅ S₃ carries the (2,2) shape doublet (CALC-10); S₅ collapses it (nothing proper but the simple A₅). So n=3→4 = lattice gains V₄ → carrier gains the shape doublet, solvability unchanged; n=4→5 = lattice collapses → resolvent mechanism lost and solvability fails, simultaneously. — *[both transitions verified — CALC-03/08/10 + solvability of S₃,S₄; lattice-as-common-source is a working frame on 2 data points]*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

### U-1142 · Open: full involution group on K(m,y)
Determine the complete involution group on K(m,y). OPEN (R9-adjacent). — *OPEN*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-0494 · Part VI — arithmetic diagnostic (CALC-25 open 4)
Arithmetic diagnostic (CALC-25 open 4): promote `(omega-multiplicity, signature)` to a *defined diagnostic coordinate* and retrodict the curvature ladder against it. `[open]` — *[open]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

### U-1170 · PRED-001
Four independent charges are the first generic nonsolvable mass inversion — *CONFIRMED*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0847 · PRED-005
The same cover/chamber/parity/norm structure occurs in a third independent family — *OPEN*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1193 · Register R13 — rotating entropy obstruction
R13 | Rotating entropy obstruction | OPEN | Extend alpha,beta tower with J | High — *OPEN*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1194 · Register R14 — weighted multifocal black holes
R14 | Weighted multifocal black holes | EXPLORATORY | Derive one physical weighted relation | Potentially high — *EXPLORATORY*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1746 · Universality across DBP surfaces
The cover results began with the family $D^{m_D}+DS+P^{m_P}-3$, but the ingredients now hold for a general separable surface $h(P)=k(D,S)$ with $h$ a pure power. The per-role layer type is exact (Lemma C, §4)... The assembly is exact too (§7, Block completeness)... Together these give the full wreaths $C_{m_P}\wr C_{m_P}$ and $S_{m_D}\wr S_{m_D}$ (coprime directive coupling) for separable surfaces off a characterised codimension-$1$ locus --- checked on the second surface $D^3+DS^2+P^3-3$. One honest boundary remains: non-separable cross-terms break the clean radical tower, so separability is a genuine hypothesis rather than a convenience... The non-coprime directive case ($\gcd>1$) assembles into a richer iterated wreath whose block structure we have not worked out. — *[conjecture; layer law and assembly now established for the separable case]*

Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`

### U-1285 · Ω_L vanishing
Ω_L≡0

Source: `cella:docs/files/RESEARCH_LOG.md`


## Open Problems

### U-1918 · DBP-arm reduction functors and three-way selected-skeleton coherence
Construct the two DBP-arm functors into the same typed selected skeleton used by the AC fold, then prove componentwise well-definedness, fullness, faithfulness, essential surjectivity, and the comparison diagrams. The AC-fold construction alone does not establish a three-way natural isomorphism. — *ACTIVE_PROOF*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/10_post8_universalization/R3_AC_FOLD_INDEPENDENT_REALIZATION_THEOREM_v1.0.md`


## Named-Constructions

### U-1835 · generic algebraic setup for the axial cover · 🔧 shelf
$F_0=\Q(N_1,\ldots,N_k)$, $L=F_0(m)$, $w_i^2=m^2+N_i^2$, the $N_i$ algebraically independent.
$E=L(w_1,\ldots,w_k)$, $s=\sum_iw_i$, $F=F_0(M)$, $U=m^2$. — *(definitional setup, no status tag)*

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`


## Open Problems

### U-1901 · Integral geometric calibration of the full regular DBP parameter-plane groupoid
Construct a source-compatible rational or meromorphic gauge at m=1 reducing the nilpotent double-pole germ to a proved normal form while retaining the integral marking, then supply based cleared loops, local-to-global marking comparisons, integral monodromy matrices, and fundamental-group relations. — *ACTIVE_PROOF*

Source: `cella:research/campaigns/CELLA_CONTINUATION_ENGINE/06_cce5_connection/CCE_5_FULL_PUNCTURE_LOCAL_GERM_AUDIT_v1.0.md`


## Conjectures

### U-1657 · Lemma (GS), open for general k · 🔧 shelf
**Lemma (GS), open for general k.** For each k >= 7 there exists N with all critical points of `sigma` nondegenerate and all critical values distinct. — *open*

Source: `cella:docs/files/ALL_K_MONODROMY_THEOREM_NOTE_2026-07-10.md`
