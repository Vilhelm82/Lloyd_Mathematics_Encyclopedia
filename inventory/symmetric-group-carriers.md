# Inventory — Symmetric-group representation theory of coupling carriers

_43 consolidated items (48 duplicate/restated units folded in as cross-references). Itemised, lookup-oriented companion to the [subject article](../subjects/symmetric-group-carriers.md)._

[← master inventory](../INVENTORY.md) · [subject article →](../subjects/symmetric-group-carriers.md)


## Theorems

### U-0933 · CORRECTION: phantom Z/2 is gauge non-saturation, not torsion of Im(L) (CALC-19) · 🔧 shelf
Quotient model Sym^2(Z^n)/gauge_Z: torsion Z/2 (gate). Generator [g g^T]; the torsion is exactly the non-saturation sat(gauge)/gauge ~= Z/2 (2*g g^T = G_g(g) in gauge but g g^T not in gauge). Image model Im(L_Z) subset flags: torsion-free, saturated (SNF all 1). ker(L_Z) is saturated and L annihilates g g^T, so ker(L_Z) = sat(gauge) properly contains gauge. Im(L) ~= Sym^2/sat(gauge) = Z^{C(n,2)}, free. L washes the phantom out. What CALC-18 Finding 2 got wrong: it stated the integral carrier is Z^{C(n,2)} + Z/2 -- true of the quotient model, false of the realised carrier Im(L). — *T1 complete (gate + extension + V4 reconciliation, Codex + independent reverify agree)*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Part II(a) Phantom ℤ/2 — lives in the gauge/kernel, washed out of the image (U-0480, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *corrected-earlier-form*: Finding 2 (CALC-18, later corrected in CALC-19): integral carrier torsion claim (U-1476, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *restatement*: Part VII — "Integral carrier has ℤ/2 torsion" corrected (U-0502, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)

### U-1815 · Order-r density target always contains depth-r shape S^(n-r,r) (CALC-31) · 🔧 shelf
Object: M_flags^(r) = Ind_{S_1 x S_r x S_{n-1-r}}^{S_n}(triv) = M^lambda, lambda = sort_desc(1, r, n-1-r). GENERAL THEOREM: S^(n-r,r) subset M_flags^(r) for every order r>=1 and every n>=2r. Proof via Kostka K_{mu,lambda}>0 iff mu dominates lambda (dominance), verified for mu=(n-r,r) in all cases n>=2r+1 and n=2r. FINDING: the target screen can NEVER cap F1-deep by target-blindness for the depth-r two-row shape, at any order; therefore the only thing that can cap F1-deep is realizability, not the target. — *proven (the all-r/all-n dominance theorem) / computer-verified (CALC-21 gate reproduction, r=3 multiplicities n=6..10)*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Part IV — Target screen (Kostka dominance) (U-0491, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)

### U-0527 · PROOF: Im(L) is isomorphic to the role-pair permutation module for all n (CALC-14) · 🔧 shelf
Theorem. For all n >= 3, Im(L) ~= M^(n-2,2) = C[role-pairs] = triv + std + S^(n-2,2) as S_n-reps. Proof (3 steps). Numerator Lambda_{k,{j,l}}(H) = -(H_{jl} - H_{jk} - H_{kl} + H_{kk}) on ambient H in Sym^2(R^n); S_n-equivariant. Step 1 [gauge]: ker L = G = {v tensor g + g tensor v} = the defining-function rescaling freedom; rank L = dim Sym^2(R^n) - n = C(n,2). Step 2 [quotient]: Im(L) ~= Sym^2(R^n)/G ~= Sym^2(std). Step 3 [character]: chi_{Sym^2std}(g) = 1/2(chi_std(g)^2 + chi_std(g^2)) = C(fix,2) + #2cycles = role-pair character. So Sym^2(std) ~= M^(n-2,2). Therefore Im(L) ~= M^(n-2,2). Corollary (loss): (C) spans the marginal triv+std; the loss = S^(n-2,2) for all n: absent at n=3, quotient (2,2) at n=4, faithful n>=5 with margin 2(n-3). — *proven (general proof; load-bearing steps computer-verified n=4..9)*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Carrier theorem (role-pair module) (U-0047, `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`)
- *restatement*: I.1 Central theorem — the carrier is the role-pair module (U-0307, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *corollary-of*: Standing conclusion 6: realizable coupling carrier is the role-pair permutation module, all n (U-0623, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *earlier-conjecture*: Role-pair permutation module identification (clean form of the law) (U-0585, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)
- *earlier-conjecture*: n=6 Specht law confirmed; clean form: Im(L) is the role-pair permutation module (CALC-12) (U-0442, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *special-case*: n=6 Specht law confirmation via Murnaghan-Nakayama (U-1813, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)
- *special-case*: n=5 decisive test: loss goes faithful; solvability wall measured (CALC-11) (U-1116, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *restatement*: n=5 carrier decomposition and faithful loss (U-0441, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

### U-1236 · T2 realizability RESOLVED (positive): wedge^2=S^(n-2,1,1) realized locally at degree 2 (CALC-21) · 🔧 shelf
The full gauge-normal quadratic algebra on O carries wedge^2(std) (central projector on degree-2 O-monomials: n=4 rank 3 / target 3, n=5 rank 6 / target 6). Structural reduction: kappa_c = const * (Hadamard square of L(O)); both Sym^2(Im L) and M_flags carry S^(n-2,1,1) with multiplicity 1, so by Schur this is a single scalar c per n; c!=0 <=> realized. Verdict -- REALIZED: the S^(n-2,1,1)-projection of the density's quadratic image has rank 3,6,10 = full dim S^(n-2,1,1) for n=4,5,6. In fact the density's quadratic image is all of M_flags (rank 12,30,60), maximally nondegenerate. — *computer-verified n=4,5,6*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Part II(b) The alternating companion ∧²(std) = S^(n−2,1,1) IS realized at degree 2 (U-0481, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *earlier-conjecture*: Finding 3 (CALC-18): correction to CALC-15 — wedge^2(std) reachable at degree 2 (U-0229, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *corollary-of*: Part VII — "Order axis is shallow / stays in std" refuted (U-0503, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)

### U-1248 · THEOREM (shadow law + scalar, all n ≥ 3) · 🔧 shelf
```
shadow(Q_ν) = s(g)·[(n−2)·I − A₁] ,  s(g) = (Σ_{|S|=3} T_S)/C(n,3)
            = e_3(g²)/(C(n,3)·e_n(g²))
```
Proof. Linearity of shadow over Lemma 3, then Lemma 4; and Σ_S T_S = Σ_S ∏_{m∈S} g_m²/e_n(g²) = e_3(g²)/e_n(g²). ∎ — *PROVEN (derivation below) + CERTIFIED (machine verification)*

Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

### U-1260 · Threshold n=2r closed: complete (r,n)-plane theorem, kappa_{r;r,0} realizes S^(n-r,r) for all r>=2, n>=2r (CALC-35) · 🔧 shelf
Threshold closed-form witness: <Phi(D),w'> = (-1)^r 2^{r-2} [prod_{a>=1}(c_{q_a}-c_{p_a})] * C_r, C_r=(r-1)(r-4)c_{q_0} - sum_{a>=1}(c_{q_a}+c_{p_a}). For r>=3, C_r is a LINEAR FORM with coefficient -1 on every c_{q_a},c_{p_a} (a=1..r-1) => never identically zero => realized. r=2 direct. THEOREM (complete (r,n)-plane): for all r>=2 and all n>=2r, the order-r pure-coupling channel kappa_{r;r,0} realizes the depth-r Specht module S^(n-r,r). Proof: n>=2r+1 (CALC-34); n=2r (this entry). — *proven (complete (r,n)-plane theorem; threshold closed form; C_r nonzero linear form r>=3; r=2 direct) / computer-verified rigorous over Q (threshold generic-O cases r=3..6; closed-form direct-vs-formula r=3..7)*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Pure-coupling depth theorem (U-0537, `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`)
- *restatement*: Part IV — THE (r,n)-PLANE DEPTH THEOREM (U-0492, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *special-case*: All-r LIFT closed: kappa_{r;r,0} realizes S^(n-r,r) for all r>=2, n>=2r+1 (CALC-34) (U-0879, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *special-case*: All-r mechanism (engine) for kappa_{r;r,0} realizing S^(n-r,r); full realization r=3..6 (CALC-33) (U-0880, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *restatement*: Part IV — Lift (interior n≥2r+1) closed-form pairing (U-0488, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *restatement*: Part IV — All-r engine (minor collapse identity) (U-0487, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *restatement*: Part IV — Threshold n=2r (star-at-marked-vertex closed form) (U-0493, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *special-case*: F1-deep realizability at r=3 RESOLVED positive: order-3 minor fully realizes S^(n-3,3) (CALC-32) (U-0219, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *restatement*: Part IV — Realizability at r=3 (U-0490, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)


## Propositions

### U-0072 · Characteristic-2 boundary generalises to all n (CALC-16) · 🔧 shelf
char != 2: gauge rank = n -> carrier Sym^2(R^n)/G = C(n,2)-dim. char 2: gauge rank drops n -> n-1, kernel = <g>. The phantom g g^T = G_g(g/2) has diagonal g_i^2, absent from the (purely off-diagonal) char-2 gauge image -> independent, restores exactly 1 dimension. Net: the carrier is C(n,2)-dimensional in EVERY characteristic, for all n. — *gauge/carrier dimension computer-verified n=3..7, mechanism proven; all-n RoleChSpec faithfulness in char 2 open*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: I.7b char-2 carrier dimension and phantom restoration (U-0314, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *restatement*: Char-2 / phantom-gauge boundary (U-0070, `cella:archive/pre-canon/LEVER_AUDIT.md`)

### U-0128 · Cross-check audit: second independent campaign reproduces CALC-19 (CALC-20) · 🔧 shelf
102 graded claims, byte-stable x2, reproduce Stage 0 (banked role-pair theorem, loss=S^(n-2,2), margin 2(n-3)/V4 at n=4), Stage A (wedge^2(std) mult 0 in Im(L), = CALC-18 Finding 1), Stage B (O-parity is degree-parity, not tensor-swap), Stage C (L_flag cokernel torsion-free; = CALC-19's two-presentation resolution, reached independently), Stage D (char-2 phantom generalises, consistent with CALC-19). The campaign's Stage E tested the global/monodromy route to wedge^2 and found it non-canonical (no role-canonical bijection at n=3). Neither campaign tested whether the geometry realises S^(n-2,1,1) in the second-order coupling invariants (T2) -- that remains the decisive open test. — *102 records all COMPUTER_VERIFIED, two runs content-byte-stable; no contradictions*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-1017 · Faithfulness-margin pattern: margin = 2(n-3) (CALC-13) · 🔧 shelf
Pair-module law confirmed at n=7,8: rank L = C(n,2) and chi_Im(L)(g) = chi_pair(g) = C(fix,2)+#2cycles on every conjugacy class, for n=5,6,7,8. margin := dim - max_{g!=e} chi_shape(g). n=4: kernel = V4 (order 4), not faithful, margin 0. n>=5: kernel trivial, faithful, margin = 2(n-3) exactly -- 4,6,8,10,12,... growing linearly. The least-faithful element settles to a single transposition for n>=7 (chi_shape=(n-3)(n-4)/2, giving margin 2(n-3)). The dip at n=4 is the V4 accident: at n=4 the double-transpositions form a normal subgroup and act trivially on S^(2,2). — *margin=2(n-3) and kernel=V4-only-at-n=4 are proven; loss=S^(n-2,2) is computer-verified n=4..8; all-n conjecture*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Standing conclusion 8: faithfulness of the loss is graded, margin = 2(n-3) (U-1226, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *restatement*: Least-faithful element for the loss stabilizes to a transposition for n>=7 (U-0400, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

### U-0228 · Finding 1 (CALC-18): alternating companion absent from the linear carrier · 🔧 shelf
wedge^2(std) has character 1/2(chi_std^2 - chi_std . sq) and decomposes as the single irreducible S^(n-2,1,1) (norm^2=1, dim C(n-1,2)). Inner product <chi_{Im(L)}, chi_{S^(n-2,1,1)}> = 0 for n=4..7 -> the linear coupling carrier Im(L) = Sym^2(std) = triv + std + S^(n-2,2) contains no alternating content. — *computer-verified, n=4..7*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0311 · I.5 The resolvent S₃ is a role-QUOTIENT, not independent (the "same-S₃" answer)
The `(2,2)` shape doublet is the standard rep of the resolvent `S₃ = S₄/V₄`, `V₄` its kernel — **role-determined, NOT an independent third S₃**. The self-glue monodromy's within-block S₃ acts on root-sheets of the stage-2 trinomial, which carry no canonical bijection to the 3 roles ⟹ **the role S₃ and the monodromy S₃ are distinct**; verdict `no_canonical_comparison_map`. `[computer-verified / proven]`. CALC-10 · **[EVAL]** `stageE_monodromy_alt_probe.py` (this is the authoritative closure; see Part VII re CALC-36). — *[computer-verified / proven]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- *restatement*: 'Same S3?' resolved NO: local role-S3 and global within-block-S3 are distinct (CALC-36) (U-0002, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *restatement*: Part VII — CALC-36 same-S₃ re-derivation superseded (U-0506, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)

### U-0407 · Locating the loss: size vs shape, Im(L) decomposition (CALC-08) · 🔧 shelf
(C)_k = -(1/q^2) sum_pairs Lambda^2 -- per-chart sum of squares of the coupling numerators -> (C) keeps each chart's coupling magnitude, discards within-chart shape. linear map L: Hessian(R^6) -> numerators(R^12) has rank 6 (injective). Im(L) (realizable coupling numerators, 6-dim) = trivial + standard + (2,2) -- confirmed S4-invariant subrep, dim check 6. THE LOSS sits entirely in the 2-dimensional (2,2) irrep -- lost dimension = 2, exactly dim ker(J_C). The (2,2) irrep factors through S4/V4 isomorphic to S3. — *computer-verified*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Standing conclusion 3: per-chart-magnitude summary loses a 2-dim (2,2) shape doublet (U-1225, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)

### U-0433 · n=4 carrier (A): S4 representation of the 12 components (CALC-03) · 🔧 shelf
ordered-pairs permutation character chi = (12, 2, 0, 0, 0) over classes (e, (12), (12)(34), (123), (1234)). 12-dim module = trivial + 2*standard + (standard tensor sign) + (2,2) -- multiplicities (1, 0, 2, 1, 1) for (triv, sign, std, std tensor sgn, 2dim). Dim check = 12. anisotropy (non-trivial) dimension = 11. n=3 comparison: 3-component module = triv + std(2-dim of S3), exactly one nontrivial irrep -> A_c is the lone anisotropy invariant. — *proven*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *exact-duplicate*: n=4 ordered-pair carrier S4-representation decomposition (U-0440, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

### U-0437 · n=4 faithfulness: carrier (A) vs (C) — THE CLINCH (CALC-06) · 🔧 shelf
dim(second jet) = 6. carrier (A): R^6 -> R^12, rank 6 -> FAITHFUL. carrier (C): R^6 -> R^4, rank 4 -> NOT FAITHFUL. Codomain dim 4 < 6 => rank <= 4 everywhere => (C) is faithful nowhere (not merely on a degeneracy locus). ker(J_C) is 2-dimensional; both kernel directions are visible to (A). Carrier (A) is forced by the completeness criterion. — *computer-verified / proven*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### U-0570 · Resolvent S3 is the role group's resolvent quotient S4/V4, not independent (CALC-10) · 🔧 shelf
V4 = {e,(01)(23),(02)(13),(03)(12)} is exactly ker(S4 -> Sym(3 partitions)); quotient order 6 = |S3|, surjective. Permutation rep on the three 2+2 partitions: character (3,1,3,0,1) = triv + (2,2). So the (2,2) shape doublet is the standard rep of the resolvent S3 on the partitions, V4 its kernel. Galois/monodromy bridge: x^4-x-1 (Gal S4) -> resolvent cubic y^3+4y-1, irreducible, discriminant -283 (non-square) -> Gal = S3 = S4/V4. Verdict: the resolvent S3 is a new group (S4/V4, absent at n=3) but NOT an independent S3. — *computer-verified / proven*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Standing conclusion 5: shape-governing S3 is the resolvent quotient, not independent (U-0854, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)
- *restatement*: (2,2) irrep factors through S4/V4 quotient (U-0867, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)
- *restatement*: V4 as kernel of S4 action on the three 2+2 partitions (U-1275, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)
- *restatement*: Permutation character on the three 2+2 partitions (U-1156, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

### U-1237 · T3 RESOLVED: magnitude and orientation collide mod 2, [S^(n-2,1,1)]=[S^(n-2,2)]+[D^(n)] (CALC-22) · 🔧 shelf
n=4: shape S^(2,2)=D^(3,1); orient S^(2,1,1)=D^(4)+D^(3,1). n=5: shape S^(3,2)=D^(5)+D^(3,2); orient S^(3,1,1)=2*D^(5)+D^(3,2). n=6: shape S^(4,2)=D^(6)+D^(5,1)+D^(4,2); orient S^(4,1,1)=2*D^(6)+D^(5,1)+D^(4,2). n=7: shape S^(5,2)=D^(5,2); orient S^(5,1,1)=D^(7)+D^(5,2). Pattern (all 4 cases): [S^(n-2,1,1)] = [S^(n-2,2)] + [D^(n)] in the mod-2 Grothendieck group -- orientation = shape + one trivial. The collision is GENERIC (all n) -> not a V4 phenomenon; V4 is the n=4 SPECIAL CASE of the generic collision. — *computer-verified n=4..7; all-n is conjecture, strong evidence, 4 consecutive cases, dimension-verified*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Part II(c) Magnitude and orientation collide mod 2, generically (U-0482, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
- *restatement*: Part VI — Modular (Part II) all-n conjecture (U-0497, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)


## Lemmas

### U-1055 · Im(L) is the quotient Sym²(std)
Im(L) ≅ Sym²(ℝ^n)/G ≅ Sym²(std), since Sym²(ℝ^n) = triv ⊕ std ⊕ Sym²(std) and G is exactly the g-involving part Sym²(triv) ⊕ (triv⊗std). — *[proven]*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

### U-1080 · ker L is the defining-function gauge freedom
ker L = G = {v⊗g + g⊗v} = the defining-function rescaling freedom F → φF (which shifts H by ∇φ⊗g + g⊗∇φ). Proven by explicit construction v_a = H_{a0} − ½H_{00}. So rank L = dim Sym²(ℝ^n) − n = C(n,2). (verified n=4..7: rank L = C(n,2), ker dim = n, gauge generators independent and span ker) — *[proven] (general proof; load-bearing steps computer-verified n=4..9)*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

### U-1097 · Lemma 2 (Gram form / entry table) · 🔧 shelf
Let u_e := g_j·δ_i + g_i·δ_j ∈ ℚⁿ for e = {i,j}. Then Mg = Σ_e h_e·u_e, so
```
Δ_c^(n)(h) = q·|h|² − |Σ_e h_e u_e|²  ,   Q_raw = q·I − Gram(u_e)
Q_raw[e][e] = q − (g_i²+g_j²) = Σ_{k∉e} g_k²
Q_raw[e][f] = −⟨u_e,u_f⟩ = −g_j·g_k   if e={i,j}, f={i,k} share vertex i
Q_raw[e][f] = 0                        if e ∩ f = ∅
```
Proof. (Mg)_i = Σ_{j≠i} h_{ij} g_j is linear in h with coefficient vectors u_e; the Gram entries are immediate. Disjoint pairs: u_e ⊥ u_f. ∎ — *proof given (not separately status-tagged)*

Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`


## Corollarys

### U-0928 · Corollary 2 (tt-block vanishing) · 🔧 shelf
tt-block vanishing (measured 15/15 at B′): shadow removal zeroes all three orbit means, hence 1ᵀR1 = 0 and diag-mean 0 ⟹ P_triv R P_triv = 0 identically. PROVEN. — *measured 15/15 at B′; PROVEN*

Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

### U-0931 · Corollary 3 (n=4 block sparsity)
n=4 block sparsity (measured): at n=4 the weights T_S are indexed by 3-subsets ↔ their complement vertices, a 4-dim permutation module (triv⊕std); fluctuations live in std of the label space — a selection rule consistent with the measured vanishing of shape-shape and triv↔shape blocks at n=4. [STRUCTURAL — stated as mechanism, exact selection-rule lemma not written out; at n≥5 the 3-subset module gains shape and all non-tt blocks activate, as measured.] — *measured; STRUCTURAL — stated as mechanism, exact selection-rule lemma not written out*

Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

### U-0106 · Corollary 4 (CL-F5 in revised, stronger form) · 🔧 shelf
CL-F5 in revised, stronger form: the general-n bridge identity is `Δ_c^(n)(ν) = Σ_S T_S·Δ_c^(3)[S](ν|_S)` — the coupling channel is a g-weighted sum of keystone triangle channels; its isotypic (invariant) content is exactly s(g)·[(n−2)I − A₁]. The originally staked fixed-g three-moment expansion is false (Stage B, K-B1) BECAUSE the fluctuation term is generically nonzero — now proven, not just measured. — *now proven, not just measured*

Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`
- *restatement*: Triangle decomposition of the general-n coupling channel (U-0663, `cella:archive/pre-canon/LEADS.md`)


## Definitions

### U-0115 · Coupling form Δ_c^(n)(h) · 🔧 shelf
q = g·g, P = I − ggᵀ/q, M = H_c (symmetric, zero diagonal), pair module coordinates h = (h_e)_{e={i,j}} with M_ij = h_e. The coupling form (PREREG_v2 DF-B2, certified successor of Strong-Spec §4 Δ_c):
```
Δ_c^(n)(h) := −q · e_2(P M P) ,   e_2(A) = (tr(A)² − tr(A²))/2
``` — *certified successor of Strong-Spec §4 Δ_c*

Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`


## Notations

### U-0418 · Mixed bidegree grid mapped edges
pure-coupling column: depth theorem, all r, n >= 2r
r = 2 row: triangle / shadow law
normalization boundary: parity law — *mapped*

Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`
- *restatement*: LEAD-1 normalization boundary / parity law (third mapped grid edge) (U-0397, `cella:archive/pre-canon/LEADS.md`)

### U-1265 · Triangle weight T_S · 🔧 shelf
T_S := 1/∏_{m∉S} g_m² for each 3-subset S ⊆ [n] — *n/a (definition)*

Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`


## Formulas

### U-0071 · Character identity for Sym²(std) equals the role-pair character · 🔧 shelf
χ_{Sym²std}(g) = ½(χ_std(g)² + χ_std(g²)) = C(fix,2) + #2cycles = role-pair character. (verified n=4..9) So Sym²(std) ≅ M^(n−2,2). — *[proven]; verified n=4..9*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

### U-1106 · Loss character formula χ_shape(g) · 🔧 shelf
the loss S^(n−2,2) has character χ_shape(g) = C(fix,2) + #2cycles − fix (= χ_pair − χ_triv − χ_std), an exact rep-theory identity. — *exact rep-theory identity*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

### U-0763 · Spectrum of (n−2)I − A₁ · 🔧 shelf
Spectrum of (n−2)I − A₁ on (triv, std, shape) = (−(n−2), 2, n) — the direction certified at Stage B′; at n=3, s ≡ 1 and (n−2)I−A₁ = 2I−J: I.3a is the n=3 member. The Stage-B′ certificates are instances of this theorem. — *certified at Stage B′*

Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

### U-1232 · Structural law: loss = S^(n-2,2) and dimension formula · 🔧 shelf
n=3: (n−2,2) = (1,2) is not a valid partition → no shape; (C)=(A), no loss, A_c is the faithful whole story.
n=4: (2,2), the exceptional quotient irrep (factors through S₄/V₄) → shape = quotient doublet (CALC-08/10).
n≥5: faithful → shape = faithful irrep ((3,2) at n=5).
Loss dim = dim S^{(n−2,2)} = n(n−3)/2 [confirmed n=4→2, n=5→5], and 1 + (n−1) + n(n−3)/2 = n(n−1)/2 = dim(2nd jet) for all n. — *[computer-verified at n=3,4,5; the all-n law is conjecture]*

Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`
- *restatement*: I.2 The loss (what any magnitude summary discards) = the shape S^(n−2,2) (U-0308, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)


## Constructions

### U-1108 · Machine verification protocol (shadow_law_verify.py)
`shadow_law_verify.py`: (V1) SYMBOLIC n=4: Q_ν == Σ_S T_S(2I−J)_S with symbolic g (sympy, exact); (V2) exact-Fraction identity check at all 15 banked fixtures (n=4,5,6; Stage-B + B′ g's); (V3) shadow + scalar recomputed from the decomposition and matched against the B′ certified values; (V4) Lemma-1 closed form vs direct e_2 evaluation, symbolic n=4. Records ×2 byte-stable beside this file. — *CERTIFIED ×2*

Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

### U-0416 · Minimal faithful carrier = 4 magnitudes + (2,2) shape doublet (CALC-09) · 🔧 shelf
augmented Jacobian rank 6 -> FAITHFUL. So the minimal faithful carrier = 4 magnitudes + 2 shape (the (2,2) doublet) = 6 = dim(second jet); the full 12 components of (A) are redundant. The genuinely independent new content beyond the magnitudes is the single (2,2) doublet; the std tensor sgn seen in CALC-04 is a quadratic shadow of the (2,2)+magnitude data, not an independent invariant. — *computer-verified*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Realizable numerators occupy only triv⊕std⊕(2,2); std⊗sgn is a quadratic shadow (U-1188, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

### U-0520 · Prime-2 stratification of the coupling carrier (CALC-22 synthesis) · 🔧 shelf
STRATIFICATION CLOSED. The prime-2 thesis resolves into three distinct, individually-pinned layers: (a) phantom Z/2 in the gauge/kernel, washed out of the image, uniform in n [CALC-19/20]; (b) wedge^2 realised at degree 2 in the local channel curvature, full projection [CALC-21]; (c) magnitude & orientation collide mod 2 generically, orient=shape+trivial, V4 the n=4 special case [CALC-22]. Unifying object: std tensor std with swap tau -- carrier = +1 (symmetric) eigenspace, wedge^2 = -1, prime 2 = where the eigenspace split fails. — *stratification derived from computer-verified results T1/T2/T3*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Part II unifying object — std⊗std with swap τ (U-0479, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)


## Worked-Results

### U-0953 · Dimension threshold + shape moment
Dimension threshold + shape moment | PROVEN + certified witness | 1 | **yes — about competitors' whole method class** | yes | SWEEP OWED at claim boundary | L1, L3, audit | The own-category theorem. Feeds the deficit loop. — *PROVEN + certified witness*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

### U-1019 · Fault semantics (numerator tower) + triangle localization
Fault semantics (numerator tower) + triangle localization | PROVEN (blindness, scale, support) / DEMONSTRATED (sensitivity, generic) | 0–1 | yes (exact self-fault blindness) | yes (scale outright) | ADJACENT (structured residuals — sweep owed) | L1, L3 | Replaces the refuted ratio law; localization is the new output class. — *PROVEN (blindness, scale, support) / DEMONSTRATED (sensitivity, generic)*

Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

### U-0231 · Finite two-state witness for the (2,2) shape (CALC-30) · 🔧 shelf
Exact witness (gauge-fixed slice): H0 = (H11,H22,H33)=(2,-1,3), (H12,H13,H23)=(1,-2,1); H = (-2,-2,-6),(2,-1,-1). Magnitude carrier identical: (C)(H0) = (C)(H) = (6,33,33,54), all four charts, exact. Shape carrier distinct: A(H0) and A(H) differ in all 12 components; isotypic norms of A(H)-A(H0): triv 147, std 153, (2,2)=24, sgn=std tensor sgn=0; Parseval 324=324. Why the kernel shortcut had to fail (CALC-07): on the (2,2) tangent plane ker(J_C) through H0, the magnitude restricts to Q0 = 5a^2-4ab+2b^2, positive-definite (disc=-24): the only equal-magnitude point on the linear shape plane is H0 itself. — *computer-verified (exact-Q: the witness, (C)-equality, (A)-difference, isotypic Parseval, CALC-06/08 rank gate) / proven (positive-definite Q0 => no on-tangent witness)*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Exact n=4 two-state carrier witness (U-0190, `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`)
- *earlier-conjecture*: Finite two-jet witness attempt (CALC-07) (U-1760, `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`)

### U-1083 · Keystone numeric check for Lemma 1
(Keystone check: q=14, h=(1,0,0), Mg=(1,3,0): 14·1 − 10 = 4 = Δ_c. ✓) — *✓ (verified)*

Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

### U-0434 · n=4 carrier on a concrete surface; isotypic populations (CALC-04) · 🔧 shelf
F = sum y_i^2 + sum_{i<j} y_i y_j - 65 at (1,2,3,4); gradient (11,12,13,14). 12 carrier components (exact-Q): (0,1) -8836/12006225, (0,2) -361/592900, (0,3) -6241/12006225, (1,0) -529/893025, (1,2) -361/893025, (1,3) -5041/14288400, (2,0) -27889/67076100, (2,1) -5776/16769025, (2,3) -4489/16769025, (3,0) -6241/19448100, (3,1) -5329/19448100, (3,2) -529/2160900. Isotypic norms: trivial, standard, std tensor sgn, twodim all nonzero; sign zero. Parseval: isotypic norms sum to ||v||^2. — *computer-verified, one surface*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *exact-duplicate*: n=4 concrete carrier components and isotypic populations (U-0435, `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

### U-1210 · Sanity check n=3 for Lemma 3
(Sanity n=3: one S, T_S = empty product = 1, Q_ν = 2I−J = I.3a. ✓) — *✓ (verified)*

Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`


## Predictions

### U-0244 · Frontier item F8 — characteristic/field-of-definition axis, char-2 mapped, other primes open
All CALC results are over Q (char 0). CALC-16 generalised the gauge/carrier-dimension skeleton to all n (carrier C(n,2)-dim in every characteristic). Unmapped: the all-n RoleChSpec faithfulness in char 2 (CL-H10 analog); other primes (char 3, p) and the modular representation theory of the carrier -- does S^(n-2,2) stay irreducible mod p, and do new phantoms appear at primes dividing structure constants? — *char-2 gauge/carrier dimension mapped all n; RoleChSpec char-2 faithfulness all-n + modular rep theory open*

Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- *restatement*: Part VI — char-2 / modular rep theory open questions (U-0495, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)

### U-1092 · LEAD-1 C1 — Pascal-type coefficient recurrence
(C1) Pascal-type coefficient recurrence across (p,q) — *staked conjecture candidate*

Source: `cella:archive/pre-canon/LEADS.md`

### U-1811 · LEAD-1 C3 — Specht-depth threshold
(C3) Specht-depth threshold — which mixed bidegrees see which representation depth — *staked conjecture candidate*

Source: `cella:archive/pre-canon/LEADS.md`

### U-1093 · LEAD-1 C4 — forced vanishing
(C4) forced vanishing for low p below a depth threshold — *staked conjecture candidate*

Source: `cella:archive/pre-canon/LEADS.md`

### U-0498 · Part VI — order-axis open items beyond the depth theorem
Order-axis, beyond the depth theorem: mixed bidegrees `κ_{r;p,q}` — minimal coupling degree `p` to reach depth r (CALC-26: p≥1 at depth 2; general threshold open); other depth-r irreps (alternating `S^(n−r,1^r)`, three-row `S^(n−r−1,r,1)`); full-density surjectivity of the order-r density onto `M_flags^(r)` (seen at r=3,n=6). `[open]` — *[open]*

Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- *restatement*: Part IV — open beyond the theorem (U-0489, `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`)
