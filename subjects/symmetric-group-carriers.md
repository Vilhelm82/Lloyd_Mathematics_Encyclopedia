# Symmetric-group representation theory of coupling carriers

**Teaching overview**

Take an $S_n$-symmetric family of role-indexed quantities and look at the second-order (Hessian-type) coupling data it produces between pairs of roles. Which $S_n$-representation does that coupling data actually occupy? This body of work answers that question exactly, for every $n$ and at every "depth" of coupling, by identifying the *realizable coupling carrier* — the actual image of the linear map from ambient jet data to per-pair coupling numbers — as a specific, named permutation module, rather than leaving it as an unidentified subspace of the naively largest possible module.

The central result (called the carrier theorem in the source material) is that this image is isomorphic, as an $S_n$-representation, to the permutation module on unordered pairs of roles: $\mathrm{Im}(L)\cong M^{(n-2,2)}=\mathbb C[\text{role-pairs}]=\mathrm{triv}\oplus\mathrm{std}\oplus S^{(n-2,2)}$. The proof identifies the kernel of the coupling map as exactly the gauge freedom of rescaling the defining function, so that the image is the quotient $\mathrm{Sym}^2(\mathbb R^n)/(\text{gauge})\cong\mathrm{Sym}^2(\mathrm{std})$, whose character is checked to match the role-pair permutation character termwise. This is proved for all $n\ge3$, with the load-bearing steps additionally verified by direct computer computation for $n=4,\dots,9$.

A second theme is what gets thrown away by any coarser, per-role magnitude summary: exactly the two-row shape module $S^{(n-2,2)}$, of dimension $n(n-3)/2$. This module is absent (not a valid partition) at $n=3$; at $n=4$ it degenerates into an exceptional two-dimensional doublet that factors through the quotient $S_4/V_4\cong S_3$ rather than being faithful; and for $n\ge5$ it is faithful, with a faithfulness margin that grows linearly as $2(n-3)$. The $n=4$ exceptional case is shown to be one unified accident rather than three separate coincidences: the same Klein four-group $V_4$ is simultaneously the second derived subgroup of $S_4$, the kernel of the shape action, and the kernel of the resolvent cubic's Galois quotient — the three 2+2 vertex-partition permutation action, the derived series, and the Galois theory of $x^4-x-1$ all converge on the same subgroup.

The coupling story is then extended along an "order" axis: for every fixed order $r\ge2$, the $r\times r$ pure-coupling minor of the graph Hessian realizes the depth-$r$ two-row Specht module $S^{(n-r,r)}$, for every $n\ge2r$ — a single theorem covering the whole $(r,n)$-plane with no exceptional cases left open, proved via a Kostka-dominance target screen, an explicit chart-forget/deletion-map kernel identification, and closed-form pairing witnesses (with a separate treatment needed only for the arithmetically exceptional order $r=4$ and for the tight threshold $n=2r$).

Layered on top of the carrier and depth theorems is an invariant-theoretic account of the quadratic (isotypic-moment) structure: for $n\ge5$ there are exactly three independent $S_n$-invariant quadratic forms on the pair module, one per isotypic block, and the graded count of invariants of every fixed degree $d$ stabilizes once $n\ge2d$. A triangle decomposition writes the general coupling quadratic form as a sum over vertex-triangles, and its orbit-averaged ("shadow") commutant is exactly $s(g)[(n-2)I-A_1]$ for the Johnson-scheme adjacency operator $A_1$ — though the stronger claim that the un-averaged form itself always lies in the fixed three-dimensional isotypic span is refuted for $n\ge4$, with the residual identified exactly as triangle-weight fluctuation about the mean.

Finally, the characteristic-2 (modular) picture is worked out as its own stratified structure, with three genuinely distinct layers rather than one: a phantom $\mathbb Z/2$ that lives only in the gauge/kernel and washes out of the realized image; the alternating companion $\bigwedge^2(\mathrm{std})=S^{(n-2,1,1)}$, shown (contrary to an earlier verdict) to already be realized at degree 2 in the local channel curvature; and a generic mod-2 collision $[S^{(n-2,1,1)}]=[S^{(n-2,2)}]+[\mathrm{triv}]$ in the Grothendieck group, of which the $n=4$ $V_4$ phenomenon is a special case rather than the underlying cause. A separate line of work establishes that the local role-permutation $S_3$ and the global monodromy $S_3$ of an auxiliary cubic (called the "directive cubic" in some source material — an internal label, not used here except as a historical alias) are provably distinct group actions sharing only a coincidental isomorphism type, despite both being copies of $S_3$.

## Entries

### E-0070 · Carrier theorem: coupling image as the role-pair permutation module
**Corpus alias.** called the "coupling carrier $\mathrm{Im}(L)$" and the "role-pair module" in source material
**In plain terms.** The space of realizable coupling data, built from the second-order jet of a role-symmetric function, is exactly the permutation representation of $S_n$ on unordered pairs of roles — no more, no less; a purely representation-theoretic identity pins down the shape of the coupling data for every $n$.
**Precise statement.** For all $n\ge3$, the realizable coupling carrier $\mathrm{Im}(L)$ is isomorphic as an $S_n$-representation to the permutation module on 2-element role subsets, $M^{(n-2,2)}=\mathrm{triv}\oplus\mathrm{std}\oplus S^{(n-2,2)}$, via $\ker(L)=\{vg^T+gv^T\}$ (the defining-function gauge) and $\mathrm{Im}(L)\cong\mathrm{Sym}^2(\mathbb R^n)/\ker(L)\cong\mathrm{Sym}^2(\mathrm{std})$, with character matching the role-pair character $C(\mathrm{fix},2)+\#\text{2-cycles}$.
**Status.** proved (load-bearing steps machine-verified for $n=4..9$)
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/stage0_regression.py` · `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/dbp_carrier.py`
**Relationship to classical.** See NOMENCLATURE row N-101.
**Connections.** (none recorded)

### E-0071 · Dimension of the S_n-invariant quadratic forms on the pair module (n≥5)
**Corpus alias.** called the "CL-F1 quadratic basis" in source material
**In plain terms.** Once $n$ is large enough, there are exactly three independent ways to build an $S_n$-invariant quadratic quantity out of the pair-module coupling data — one per isotypic block — and no more; the count follows purely from the multiplicity-free decomposition of the module.
**Precise statement.** For $n\ge5$ the space of $S_n$-invariant quadratic forms on the pair module $M^{(n-2,2)}$ has dimension exactly $3$, with basis the isotypic moments $\{m_{2,\mathrm{triv}},\,m_{2,\mathrm{std}},\,m_{2,\mathrm{shape}}\}$: multiplicity-freeness plus Schur's lemma give the count, the Frobenius–Schur indicator $+1$ forces symmetry, and trace-orthogonality of the isotypic projectors gives independence.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/PROOF_CL_F1.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0069 · Isotypic-moment base case at n=3
**Corpus alias.** called a "signed isotypic moment" in source material
**In plain terms.** At the smallest case $n=3$, the coupling channel is exactly a weighted difference of two squared projection lengths — one onto the standard representation, one onto the trivial representation — so the familiar $n=3$ transport law is just the base case of a general-$n$ isotypic-moment family, with its extra scalar factor collapsing to $1$ at $n=3$.
**Precise statement.** At $n=3$ the coupling channel $\Delta_c(\nu)=\nu^T(2I-J)\nu$ is a signed isotypic moment: $2I-J$ has eigenvalue $+2$ on the standard 2-dimensional $S_3$-representation and $-1$ on the trivial one, so $\Delta_c=2\|\pi_{\mathrm{std}}\nu\|^2-\|\pi_{\mathrm{triv}}\nu\|^2$, exhibiting the $n=3$ law as the base case of the general-$n$ isotypic-moment family (the scalar $s(g)$ collapses to $1$ at $n=3$).
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0072 · Loss-shape theorem: the discarded shape module S^(n-2,2)
**Corpus alias.** called the "loss shape" and the "faithfulness margin" in source material
**In plain terms.** Whatever part of the coupling data a per-role magnitude summary throws away is always exactly one specific representation — the two-row shape module — and how much of the symmetric group that discarded part still "sees" grows steadily with $n$, apart from one exceptional dip.
**Precise statement.** The part of the coupling carrier discarded by any per-role magnitude summary is exactly the Specht module $S^{(n-2,2)}$ of dimension $n(n-3)/2$: absent at $n=3$, an exceptional doublet factoring through $S_4/V_4$ at $n=4$, faithful for $n\ge5$ — with faithfulness margin exactly $0$ at $n=4$ (kernel $V_4$) and $2(n-3)$ with trivial kernel for $n\ge5$.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/stage0_regression.py`
**Relationship to classical.** See NOMENCLATURE row N-045.
**Connections.** (none recorded)

### E-0073 · Modular collision of S^(n-2,1,1) and S^(n-2,2) mod 2
**Corpus alias.** called the "modular collision" in source material
**In plain terms.** Working modulo 2, the alternating and symmetric shape modules merge: one becomes the sum of the other plus the trivial representation, across a run of consecutive $n$ — showing the special $n=4$ coincidence involving the Klein four-group is one instance of a general characteristic-2 phenomenon, not its cause.
**Precise statement.** In the mod-2 Grothendieck group of $S_n$, $[S^{(n-2,1,1)}]=[S^{(n-2,2)}]+[\mathrm{triv}]$ for $n=4,\dots,7$ (computed via James decomposition-number machinery), so the characteristic-2 coincidence of the symmetric and alternating shape modules is generic, with the $n=4$ $V_4$ phenomenon its special case rather than its cause.
**Status.** demonstrated
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0074 · Order-r Specht depth theorem
**Corpus alias.** called the "depth theorem" in source material
**In plain terms.** For any fixed "order" $r$, the corresponding $r\times r$ coupling minor of the graph Hessian always realizes the two-row shape module at that depth, once $n$ is at least twice $r$ — a single completed result covering every order with no exceptions left open.
**Precise statement.** For all $r\ge2$ and $n\ge2r$, the order-$r$ pure-coupling channel $\kappa_{r;r,0}$ (the $r\times r$ coupling minor of the graph Hessian) realizes the two-row Specht module $S^{(n-r,r)}$, proved via a Kostka-dominance target screen, an explicit chart-forget map, a deletion-map kernel identification, and closed-form pairing witnesses (a star-potential witness for $r\ne4$, a rank-one/linear-form witness at $r=4$ and at the $n=2r$ threshold), completing the order axis with no remaining gaps.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md` · `cella:archive/pre-canon/LEADS.md` · `cella:archive/pre-canon/LEVER_AUDIT.md` · `cella:archive/Reference_Material/archive/older_versions/DBP STANDING RESULTS.md` · `cella:research/reports/REVIEW_Exact_Role_Channel_Geometry.md`
**Relationship to classical.** See NOMENCLATURE row N-033.
**Connections.** (none recorded)

### E-0077 · Role-permutation S3 versus monodromy S3 (distinctness)
**Corpus alias.** called the "same-$S_3$ question" in source material (also "role $S_3$ vs monodromy $S_3$"); the auxiliary cubic involved is called the "directive cubic" in some source material — a deprecated internal label, kept here only for traceability
**In plain terms.** Two different copies of $S_3$ show up in this theory — one permuting the three output charts of the $n=3$ relation, the other the monodromy group of an auxiliary cubic — and despite sharing the same abstract isomorphism type and the same 2-dimensional irreducible representation, they act on genuinely unrelated index sets with no natural way to identify one with the other.
**Precise statement.** The local role-permutation $S_3$ (acting on the three output charts of an $n=3$ relation) and the global within-block $S_3$ (Galois/monodromy group of the auxiliary cubic) are distinct, non-identified group actions: they act on incommensurable index sets with no canonical bijection, commute (a joint action $S_3\times S_3$ rather than a diagonal one), degenerate on coprime loci, and their invariants ($A_c$ and the cubic's discriminant) are functionally independent with Jacobian rank $2$; the shared 2-dimensional irrep is a representation-theoretic coincidence.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex` · `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** B-022

### E-0075 · Stabilization of graded S_n-invariant counts a_d(n)
**Corpus alias.** called "$a_d(n)$ stabilization" in source material
**In plain terms.** The number of independent degree-$d$ $S_n$-invariants built from the pair module stops growing once $n$ passes a threshold tied to $d$, and its stable value can be read off as a count of small multigraphs; checking this shows quadratic invariants alone cannot distinguish all orbits, forcing the invariant theory to climb to degree 3.
**Precise statement.** The graded counts of $S_n$-invariants on the pair module stabilize: $a_d(n)$ (the dimension of degree-$d$ invariants) equals the number of $d$-edge multigraph classes with support at most $n$ and is constant for $n\ge2d$, with $a_1=1$, $a_2=3$, $a_3=8$ (exact Molien-series computations at $n=6,7$ confirm the stable values); consequently degree-2 invariants are insufficient to separate orbits on $\sigma$-fibers and the invariant ladder must climb to degree 3.
**Status.** proved
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/CLAIM_LEDGER.md` · `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/WALL_VERDICT.md`
**Relationship to classical.** See NOMENCLATURE row N-001.
**Connections.** (none recorded)

### E-0076 · Symmetric-half containment of the coupling carrier in Sym²(std)
**Corpus alias.** called the "symmetric half" in source material
**In plain terms.** The coupling data lives entirely in the part of $\mathrm{std}\otimes\mathrm{std}$ that is symmetric under swapping the two factors — never in the antisymmetric part — confirmed by two independent checks: character orthogonality and direct projector annihilation.
**Precise statement.** The image of the coupling carrier lies entirely in the symmetric half of $\mathrm{std}\otimes\mathrm{std}$ (annihilated by the antisymmetrizer, preserved by the symmetrizer), proved by two independent routes — character orthogonality of $\mathrm{Im}(L)$ against $\bigwedge^2(\mathrm{std})$, and explicit projector annihilation of the embedding — for $n=3,\dots,8$.
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/stageA_sym_wedge_split.py` · `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/dbp_carrier.py`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0079 · Triangle decomposition and Johnson-scheme shadow law
**Corpus alias.** called the "triangle decomposition" and the "shadow law" in source material
**In plain terms.** The general-$n$ coupling quadratic form has an exact closed formula and can be broken up into a sum over vertex triangles; averaging that decomposition over the group orbit gives a clean operator built from the Johnson scheme's adjacency structure — but the stronger claim that the un-averaged form itself always lands in the invariant span fails once $n\ge4$, with the shortfall pinned down exactly as triangle-weight fluctuation about the mean.
**Precise statement.** The general-$n$ coupling quadratic form has the exact closed form $\Delta_c^{(n)}(h)=q\sum_e h_e^2-|H_cg|^2$ and decomposes in normalized coordinates as $Q_\nu=\sum_{|S|=3}T_S(2I-J)_S$ over vertex triangles; its commutant (orbit-average) shadow equals $s(g)[(n-2)I-A_1]$ with $A_1$ the Johnson scheme $J(n,2)$ adjacency operator and $s(g)=e_3(g^2)/(\binom n3 e_n(g^2))$, proved for all $n\ge3$, while the stronger fixed-$g$ isotypic-span-membership claim is refuted for $n\ge4$; the residual is exactly the fluctuation of the triangle weights about their mean.
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/shadow_law_verify.py` · `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/bprime_battery.py`
**Relationship to classical.** See NOMENCLATURE row N-106.
**Connections.** B-021

### E-0078 · Unification of the n=4 exceptional structure via S4/V4
**Corpus alias.** called the "$V_4$ accident", the "$(2,2)$ shape doublet", and the "resolvent $S_3$" in source material
**In plain terms.** All of the special things that happen at $n=4$ turn out to be the same fact seen from different angles: one Klein four-group is simultaneously the kernel of the shape action, the second derived subgroup of $S_4$, and the Galois group of the resolvent cubic of the defining quartic — a single unified accident, not three coincidences.
**Precise statement.** The $n=4$ exceptional structure is unified: the shape doublet $S^{(2,2)}$ factors through the quotient $S_4/V_4\cong S_3$ acting on the three $2{+}2$ vertex partitions, and this $V_4$ coincides simultaneously with the second derived subgroup of $S_4$, the kernel of the $S^{(n-2,2)}$ action at $n=4$, and the resolvent-cubic quotient kernel (the Galois group of the resolvent cubic of $x^4-x-1$).
**Status.** machine-verified
**Evidence.** `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/stage0_regression.py` · `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/rep_utils.py`
**Relationship to classical.** See NOMENCLATURE row N-098.
**Connections.** (none recorded)

## Further established results

- Exact mod-$p$ rank/nullspace and Smith-normal-form invariant-factor routines support integral-lattice analysis of the carrier matrices. Status: machine-verified. Evidence: `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/dbp_carrier.py`
- Irreducible $S_n$ characters are computed exactly by an independently implemented Murnaghan–Nakayama beta-set recursion, self-tested for orthonormality and known values, and used as a referee against the character-table route. Status: machine-verified. Evidence: `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/rep_utils.py`
- $\mathrm{Sym}^2(\mathrm{std}_n)=\mathrm{triv}\oplus\mathrm{std}\oplus S^{(n-2,2)}$ and $\bigwedge^2(\mathrm{std}_n)=S^{(n-2,1,1)}$ are verified by exact character decomposition for $n=3,\dots,8$, with the exceptional isomorphism $\bigwedge^2(\mathrm{std}_4)=\mathrm{std}\otimes\mathrm{sign}$ at $n=4$. Status: machine-verified. Evidence: `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/rep_utils.py`
- The derived series of $S_3$ and $S_4$ terminate while $S_5$ stalls at the perfect $A_5$, computed directly on the groups' own commutators; the carrier-shape transition (absent / quotient / faithful) is a strictly finer invariant than solvability, detecting also the $n=3$-to-$4$ transition where solvability is blind. Status: demonstrated (noted as provisional in source — see VF-005). Evidence: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md` · `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- The pair-resolved carrier is rank-6 faithful at $n=4$ while any per-chart scalar summary carrier has rank 4 and is faithful nowhere (the faithfulness clinch preceding the general loss-shape law). Status: demonstrated. Evidence: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- The quadratic isotypic moment $m_{2,\mathrm{shape}}$ generically separates conjugation pairs with nonzero shape delta (120/120 with zero ties), and conjugation orbits are open in $\sigma$-fibers at $n=5$ (local fiber completeness of degree $\le3$ invariants, partial by scope); whether a pair tied on all three quadratic moments exists remains open, with an unexplained 352+352 split law and square-lead law in the associated resultant-degree data. Status: demonstrated. Evidence: `cella:archive/Reference_Material/archive/old_program_sources/shape_witness/CLAIM_LEDGER.md`
- The v1 fixed-degree-2 ansatz for the general-$n$ coupling object was definitionally impossible for $n\ge4$ (the determinant object has degree $n-1$ in the coupling entries) and was superseded by the $e_2$-based definition before any battery ran. Status: refuted. Evidence: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_DRAFT.md`

## Newly catalogued results

### Theorems, propositions, corollaries, lemmas, consequences

**U-0002 · "Same S3?" resolved NO: local role-S3 and global within-block-S3 are distinct (CALC-36)** — reconfirms, via a structural obstruction (role transpositions map to different surfaces) and a certified nonzero Jacobian (rank 2, exact-$\mathbb Q$) between $A_c$ and the auxiliary cubic's discriminant, that the two $S_3$'s are distinct group actions; the shared standard-2 representation is a coincidence of dimension.
Tag: "framing correction proven (self_glue_monodromy sections 5/8/10); structural obstruction proven; functional-independence certified (exact-Q Jacobian rank 2); A_c gate computer-verified"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0879 · All-r LIFT closed: kappa_{r;r,0} realizes S^(n-r,r) for all r≥2, n≥2r+1 (CALC-34)** — a chart-forget map $\Phi$ and deletion map identify $\ker(\partial)=S^{(n-r,r)}$, with a closed-form star-witness pairing nonzero for generic weights when $r\ne4$ and an explicit rank-one witness closing $r=4$.
Tag: "proven (reduction; w' in ker partial; det-hollow closed form; pairing closed form; realization r>=2, r!=4) / computer-verified exact (r=4 explicit witness; all closed-form checks r=2..7) / open (threshold n=2r per r)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0880 · All-r mechanism (engine) for kappa_{r;r,0} realizing S^(n-r,r); full realization r=3..6 (CALC-33)** — the engine collapse $D_{k,T}|_{x_k=0}=(1-r)\prod_{i\in T}x_i^2$ proves nonvanishing for all $r$ but leaves a branching ambiguity, resolved for $r=3,\dots,6$ by a chart-forget/down-map kernel argument verified rigorously over $\mathbb Q$ via $GF(p)$ rank tests.
Tag: "proven (engine collapse + nonvanishing; branching obstruction) / computer-verified rigorous over Q (full realization r=3,4,5,6) / conjecture (all-r full realization)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0047 · Carrier theorem (role-pair module)** — $\mathrm{Im}(L)\cong M^{(n-2,2)}=\mathbb C[\text{role-pairs}]=\mathrm{triv}\oplus\mathrm{std}(n-1,1)\oplus S^{(n-2,2)}$.
Tag: "proven for all `n`, with load-bearing steps computer-verified for `n = 4..9`"
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0072 · Characteristic-2 boundary generalises to all n (CALC-16)** — the gauge/carrier-dimension skeleton (Part I.7b) generalizes: the carrier stays $\binom n2$-dimensional in every characteristic for all $n$, mechanism proven, gauge/carrier dimension computer-verified $n=3,\dots,7$.
Tag: "gauge/carrier dimension computer-verified n=3..7, mechanism proven; all-n RoleChSpec faithfulness in char 2 open"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0928 · Corollary 2 (tt-block vanishing)** — shadow removal zeroes all three orbit means (measured 15/15 at Stage B′), so $\mathbf 1^T R\mathbf 1=0$ and the diagonal mean is $0$, giving $P_{\mathrm{triv}}RP_{\mathrm{triv}}=0$ identically.
Tag: "measured 15/15 at B′; PROVEN"
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-0931 · Corollary 3 (n=4 block sparsity)** — at $n=4$ the triangle weights index a 4-dimensional permutation module ($\mathrm{triv}\oplus\mathrm{std}$), so fluctuations live in $\mathrm{std}$ of the label space, consistent with measured vanishing of shape–shape and triv–shape blocks; the exact selection-rule lemma is stated as mechanism, not written out, and all non-tt blocks activate once $n\ge5$.
Tag: "measured; STRUCTURAL — stated as mechanism, exact selection-rule lemma not written out"
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-0106 · Corollary 4 (CL-F5 in revised, stronger form)** — the general-$n$ bridge identity $\Delta_c^{(n)}(\nu)=\sum_S T_S\,\Delta_c^{(3)}[S](\nu|_S)$ writes the coupling channel as a $g$-weighted sum of keystone triangle channels, refuting the originally staked fixed-$g$ three-moment expansion (the fluctuation term is generically nonzero) as a proven fact, not merely a measurement.
Tag: "now proven, not just measured"
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-0933 · CORRECTION: phantom Z/2 is gauge non-saturation, not torsion of Im(L) (CALC-19)** — the integral torsion found in the quotient model is the non-saturation $\mathrm{sat}(\mathrm{gauge})/\mathrm{gauge}\cong\mathbb Z/2$; the realized image $\mathrm{Im}(L_{\mathbb Z})$ is torsion-free and saturated, correcting CALC-18 Finding 2, which conflated the two models.
Tag: "T1 complete (gate + extension + V4 reconciliation, Codex + independent reverify agree)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0128 · Cross-check audit: second independent campaign reproduces CALC-19 (CALC-20)** — a 102-claim, byte-stable-×2 independent campaign reproduces the banked role-pair theorem, the loss/margin law, wedge² non-multiplicity in Im(L), the degree-parity finding, and the torsion-free cokernel result, with no contradictions; whether the geometry realizes $S^{(n-2,1,1)}$ at second order (T2) is left as the decisive open test.
Tag: "102 records all COMPUTER_VERIFIED, two runs content-byte-stable; no contradictions"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0219 · F1-deep realizability at r=3 RESOLVED positive: order-3 minor fully realizes S^(n-3,3) (CALC-32)** — the order-3 coupling minor fully realizes $S^{(n-3,3)}$ at $n=6,7$ (maximal nondegeneracy at the threshold), while the pure-self channel is certified identically zero, so coupling — not self-data — is what makes the depth-3 shape reachable.
Tag: "computer-verified, certified (full realization n=6,7; pure-self blindness; projector gates vs CALC-31) / conjecture (all-n realization)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1017 · Faithfulness-margin pattern: margin = 2(n-3) (CALC-13)** — the pair-module law is confirmed at $n=7,8$; the faithfulness margin is $0$ at $n=4$ (kernel $V_4$) and $2(n-3)$ for $n\ge5$, with the least-faithful element settling to a single transposition for $n\ge7$.
Tag: "margin=2(n-3) and kernel=V4-only-at-n=4 are proven; loss=S^(n-2,2) is computer-verified n=4..8; all-n conjecture"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0228 · Finding 1 (CALC-18): alternating companion absent from the linear carrier** — $\langle\chi_{\mathrm{Im}(L)},\chi_{S^{(n-2,1,1)}}\rangle=0$ for $n=4,\dots,7$: the linear coupling carrier $\mathrm{Sym}^2(\mathrm{std})$ contains no alternating content.
Tag: "computer-verified, n=4..7"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1476 · Finding 2 (CALC-18, later corrected in CALC-19): integral carrier torsion claim** — Smith normal form of the gauge inclusion gives invariant factors $[1,\dots,1,2]$ for $n=4,\dots,7$, uniformly (no $n=4$ spike), a fact about the quotient model, superseded/corrected by CALC-19 as not a statement about the realized image $\mathrm{Im}(L)$.
Tag: "computer-verified, n=4..7 (superseded/corrected by CALC-19: this describes the quotient model, not Im(L))"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0229 · Finding 3 (CALC-18): correction to CALC-15 — wedge^2(std) reachable at degree 2** — the plethysm screen gives multiplicity 1 for $S^{(n-2,1,1)}$ in $\mathrm{Sym}^2(\mathrm{Sym}^2\mathrm{std})$ at $r=2$ (and 8/10 at $r=3$ for $n=5,6$), correcting CALC-15's verdict, which measured only a single per-chart scalar blind to anything beyond $\mathrm{triv}\oplus\mathrm{std}$.
Tag: "computer-verified, n=5,6"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0307 · I.1 Central theorem — the carrier is the role-pair module** — $\mathrm{Im}(L)\cong M^{(n-2,2)}=\mathbb C[\binom n2\text{ role-pairs}]=\mathrm{triv}\oplus\mathrm{std}(n-1,1)\oplus S^{(n-2,2)}$, via $\ker L=$ the defining-function gauge, $\mathrm{Im}(L)\cong\mathrm{Sym}^2(\mathrm{std})$, and character matching.
Tag: "[proven, all n] (load-bearing steps computer-verified n=4..9)"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0308 · I.2 The loss (what any magnitude summary discards) = the shape S^(n−2,2)** — per-role magnitude spans the marginal $\mathrm{triv}\oplus\mathrm{std}$; the discarded part is exactly $S^{(n-2,2)}$, dimension $n(n-3)/2$: absent at $n=3$, an exceptional quotient doublet at $n=4$ (via $S_4/V_4$), faithful for $n\ge5$.
Tag: "[proven for S^(n−2,2); loss identity computer-verified n=4..8]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0311 · I.5 The resolvent S3 is a role-QUOTIENT, not independent (the "same-S3" answer)** — the $(2,2)$ shape doublet is the standard rep of the resolvent $S_3=S_4/V_4$ with kernel $V_4$; the monodromy $S_3$ of the self-glue cubic acts on root-sheets with no canonical bijection to the roles, so the two $S_3$'s are distinct, with the resolvent $S_3$ role-determined rather than independent.
Tag: "[computer-verified / proven]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0314 · I.7b char-2 carrier dimension and phantom restoration** — the carrier is $\binom n2$-dimensional in every characteristic; at char 2 the gauge rank drops by one and is restored by the phantom $gg^T$.
Tag: "[computer-verified n=3..7; mechanism proven]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-1055 · Im(L) is the quotient Sym²(std)** — $\mathrm{Im}(L)\cong\mathrm{Sym}^2(\mathbb R^n)/G\cong\mathrm{Sym}^2(\mathrm{std})$, since $\mathrm{Sym}^2(\mathbb R^n)=\mathrm{triv}\oplus\mathrm{std}\oplus\mathrm{Sym}^2(\mathrm{std})$ and $G$ is exactly the $g$-involving part $\mathrm{Sym}^2(\mathrm{triv})\oplus(\mathrm{triv}\otimes\mathrm{std})$.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-1080 · ker L is the defining-function gauge freedom** — $\ker L=G=\{v\otimes g+g\otimes v\}$, the defining-function rescaling freedom, proved by explicit construction; $\mathrm{rank}\,L=\dim\mathrm{Sym}^2(\mathbb R^n)-n=\binom n2$, verified $n=4,\dots,7$.
Tag: "[proven] (general proof; load-bearing steps computer-verified n=4..9)"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0400 · Least-faithful element for the loss stabilizes to a transposition for n≥7** — the least-faithful element settles to a single transposition for $n\ge7$, giving $\chi_{\mathrm{shape}}=(n-3)(n-4)/2$ and margin $2(n-3)$.
Tag: "[proven] rep-theory fact about S^(n−2,2)"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-1097 · Lemma 2 (Gram form / entry table)** — writing $u_e=g_j\delta_i+g_i\delta_j$, $\Delta_c^{(n)}(h)=q|h|^2-|\sum_e h_eu_e|^2$ with $Q_{\mathrm{raw}}=qI-\mathrm{Gram}(u_e)$, giving explicit diagonal, shared-vertex, and disjoint-pair entries.
Tag: "proof given (not separately status-tagged)"
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-0407 · Locating the loss: size vs shape, Im(L) decomposition (CALC-08)** — the per-chart magnitude summary keeps each chart's coupling magnitude and discards within-chart shape; $\mathrm{Im}(L)$ (rank 6 at $n=4$) decomposes as $\mathrm{triv}\oplus\mathrm{std}\oplus(2,2)$, with the entire loss sitting in the 2-dimensional $(2,2)$ irrep, which factors through $S_4/V_4\cong S_3$.
Tag: "computer-verified"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0433 · n=4 carrier (A): S4 representation of the 12 components (CALC-03)** — the ordered-pairs permutation character $(12,2,0,0,0)$ decomposes the 12-dimensional module as $\mathrm{triv}\oplus2\!\cdot\!\mathrm{std}\oplus(\mathrm{std}\otimes\mathrm{sgn})\oplus(2,2)$; at $n=3$ the analogous module has exactly one nontrivial irrep, so $A_c$ is the lone anisotropy invariant, a collapse special to $n=3$.
Tag: "proven"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0437 · n=4 faithfulness: carrier (A) vs (C) — THE CLINCH (CALC-06)** — with $\dim(\text{2nd jet})=6$, the pair-resolved carrier (A) has rank 6 and is faithful, while the per-chart scalar carrier (C) has codomain dimension 4 and so is faithful nowhere, not merely on a degeneracy locus; both 2-dimensional kernel directions of (C) are visible to (A).
Tag: "computer-verified / proven"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0440 · n=4 ordered-pair carrier S4-representation decomposition** — same decomposition as U-0433, restated with the anisotropy (non-trivial) dimension recorded as 11 and the $n=3$ comparison spelled out.
Tag: "[proven] (representation theory; character orthogonality, hand- and code-verified)."
Source: `cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/dbp_carrier.py` (as reported in `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`)

**U-1116 · n=5 decisive test: loss goes faithful; solvability wall measured (CALC-11)** — at $n=5$, $\mathrm{rank}\,L=10$ (injective) and $\mathrm{Im}(L)=\mathrm{triv}(5)\oplus\mathrm{std}(4,1)\oplus(3,2)$, with the loss a single faithful 5-dimensional irrep (0 quotient); the derived series of $S_5$ stalls at the perfect $A_5$, non-solvable, with $S_4''=V_4$ recognized as the $n=4$ shape-quotient kernel.
Tag: "computer-verified (n=5 + derived series) / conjecture (all-n Specht law)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0442 · n=6 Specht law confirmed; clean form: Im(L) is the role-pair permutation module (CALC-12)** — at $n=6$, $\mathrm{rank}\,L=15$, loss $=S^{(4,2)}$ (dimension 9, faithful); across $n=4,5,6$, $\mathrm{Im}(L)=\mathrm{triv}\oplus\mathrm{std}(n-1,1)\oplus S^{(n-2,2)}$ is exactly the role-pair permutation module $M^{(n-2,2)}$.
Tag: "computer-verified n=3,4,5,6 (MN table independently verified) / conjecture (all-n)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1815 · Order-r density target always contains depth-r shape S^(n-r,r) (CALC-31)** — for the induced module $M^\lambda=\mathrm{Ind}_{S_1\times S_r\times S_{n-1-r}}^{S_n}(\mathrm{triv})$, $S^{(n-r,r)}\subseteq M_{\mathrm{flags}}^{(r)}$ for every $r\ge1$ and $n\ge2r$ by Kostka dominance, so the target screen can never cap depth-$r$ realizability — only realizability itself can.
Tag: "proven (the all-r/all-n dominance theorem) / computer-verified (CALC-21 gate reproduction, r=3 multiplicities n=6..10)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0480 · Part II(a) Phantom Z/2 — lives in the gauge/kernel, washed out of the image** — $\mathrm{Im}(L)$ is torsion-free/saturated; the $\mathbb Z/2=\mathrm{sat}(\mathrm{gauge})/\mathrm{gauge}$, generator $[gg^T]$, uniform in $n$, is visible in the quotient model over $\mathbb F_2$ but absent from the numerator image.
Tag: "[computer-verified n=4..8]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0481 · Part II(b) The alternating companion ∧²(std) = S^(n−2,1,1) IS realized at degree 2** — locally, in the per-(chart,pair) channel curvature $\kappa_c$, the full projection onto $\bigwedge^2(\mathrm{std})$ is realized (rank equal to $\dim S^{(n-2,1,1)}$, $n=4,5,6$); the global/monodromy route is not required.
Tag: "[computer-verified n=4,5,6]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0487 · Part IV — All-r engine (minor collapse identity)** — specializing $O_{ij}=x_ix_j$ and setting $x_k=0$ gives $D_{k,T}|_{x_k=0}=(1-r)\prod_{i\in T}x_i^2$; top-Specht nonvanishing follows by monomial independence.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0490 · Part IV — Realizability at r=3** — $r=3$ is fully realized at $n=6,7$, while the pure-self control is blind, showing coupling is required.
Tag: "[computer-verified, certified]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0491 · Part IV — Target screen (Kostka dominance)** — $S^{(n-r,r)}\subseteq M_{\mathrm{flags}}^{(r)}$ for all $r$, all $n\ge2r$, by Kostka dominance, so the target is never blind.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0492 · Part IV — THE (r,n)-PLANE DEPTH THEOREM** — for all $r\ge2$ and all $n\ge2r$, the order-$r$ pure-coupling channel $\kappa_{r;r,0}$ realizes the depth-$r$ Specht module $S^{(n-r,r)}$.
Tag: "[proven — complete, no gaps]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0493 · Part IV — Threshold n=2r (star-at-marked-vertex closed form)** — a star-at-marked-vertex closed form covers the threshold case; the cofactor $C_r$ is a nonzero linear form for all $r\ge3$, so no degenerate order arises.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0502 · Part VII — "Integral carrier has Z/2 torsion" corrected** — CALC-18 Finding 2 is corrected by CALC-19: $\mathrm{Im}(L)$ is torsion-free; the phantom is gauge non-saturation, not carrier torsion.
Tag: "CORRECTED"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0503 · Part VII — "Order axis is shallow / stays in std" refuted** — CALC-15's verdict is refuted by CALC-18/21: $\bigwedge^2$ is realized at degree 2, and the depth tower (Part IV) is real; CALC-15 measured only the per-chart std-norm, blind by construction.
Tag: "REFUTED"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0506 · Part VII — CALC-36 same-S3 re-derivation superseded** — CALC-36's re-derivation of the distinctness result is superseded: the authoritative result is CALC-10/`stageE_monodromy_alt_probe.py` (Part I.5); CALC-36's weaker Jacobian-rank check adds nothing and never lived in v7.
Tag: "SUPERSEDED"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0527 · PROOF: Im(L) is isomorphic to the role-pair permutation module for all n (CALC-14)** — three-step proof: $\ker L=G=\{v\otimes g+g\otimes v\}$ is the gauge, rank $\binom n2$; $\mathrm{Im}(L)\cong\mathrm{Sym}^2(\mathrm{std})$; character identity $\chi_{\mathrm{Sym}^2\mathrm{std}}=C(\mathrm{fix},2)+\#\text{2-cycles}$ gives $\mathrm{Sym}^2(\mathrm{std})\cong M^{(n-2,2)}$, hence $\mathrm{Im}(L)\cong M^{(n-2,2)}$; corollary: the loss is $S^{(n-2,2)}$ for all $n$ (absent/quotient/faithful with margin $2(n-3)$).
Tag: "proven (general proof; load-bearing steps computer-verified n=4..9)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0537 · Pure-coupling depth theorem** — for all $r\ge2$ and $n\ge2r$, $\kappa_{r;r,0}$ realizes $S^{(n-r,r)}$.
Tag: "proven, complete, and with no gaps"
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-1188 · Realizable numerators occupy only triv⊕std⊕(2,2); std⊗sgn is a quadratic shadow** — although the abstract 12-component module has room for $2\cdot\mathrm{std}\oplus(\mathrm{std}\otimes\mathrm{sgn})\oplus(2,2)$, the realizable numerators occupy only $\mathrm{triv}\oplus\mathrm{std}\oplus(2,2)$, so the single $(2,2)$ doublet is the genuinely new content, and the $\mathrm{std}\otimes\mathrm{sgn}$ seen elsewhere is a quadratic shadow of it, not an independent invariant.
Tag: "(refinement of earlier claim, CALC-03/04)"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0570 · Resolvent S3 is the role group's resolvent quotient S4/V4, not independent (CALC-10)** — $V_4$ is exactly $\ker(S_4\to\mathrm{Sym}(\text{3 partitions}))$; the permutation representation on the three $2{+}2$ partitions is $\mathrm{triv}\oplus(2,2)$; the Galois/monodromy bridge $x^4-x-1\to$ resolvent cubic $y^3+4y-1$ (discriminant $-283$, non-square) gives Galois group $S_3=S_4/V_4$, a new but non-independent $S_3$.
Tag: "computer-verified / proven"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0585 · Role-pair permutation module identification (clean form of the law)** — across $n=4,5,6$, $\mathrm{Im}(L)=\mathrm{triv}\oplus\mathrm{std}(n-1,1)\oplus S^{(n-2,2)}$ is exactly the permutation module of $S_n$ on the $\binom n2$ role-pairs, so the $n\!\cdot\!\binom{n-1}2$ chart-view carrier components collapse to $\binom n2$ realizable ones.
Tag: "[computer-verified n=3,4,5,6] / [conjecture] (all-n)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1225 · Standing conclusion 3: per-chart-magnitude summary loses a 2-dim (2,2) shape doublet** — any per-chart-magnitude summary (including the order-2 pure-coupling channel and the top-order Gauss–Kronecker reading) loses exactly a 2-dimensional $(2,2)$ shape doublet, governed by $S_3=S_4/V_4$.
Tag: "computer-verified"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0854 · Standing conclusion 5: shape-governing S3 is the resolvent quotient, not independent** — the $S_3$ governing the shape doublet is the role group's resolvent quotient $S_4/V_4$ (the resolvent-cubic monodromy), not an independent third $S_3$; the cubic self-glue monodromy $S_3$ is independent ($S_3\times S_3$) because it acts on root-sheets, not roles.
Tag: "computer-verified/proven"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0623 · Standing conclusion 6: realizable coupling carrier is the role-pair permutation module, all n** — $\mathrm{Im}(L)\cong M^{(n-2,2)}=\mathbb C[\binom n2\text{ pairs}]=\mathrm{triv}\oplus\mathrm{std}(n-1,1)\oplus S^{(n-2,2)}$, proved for all $n$; the loss is $S^{(n-2,2)}$ of dimension $n(n-3)/2$, absent/quotient/faithful as $n=3/4/{\ge}5$.
Tag: "proven for all n; load-bearing steps computer-verified n=4..9"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1226 · Standing conclusion 8: faithfulness of the loss is graded, margin = 2(n-3)** — faithfulness of the loss is graded, not binary: margin $=2(n-3)$ for $n\ge5$ (linear growth), with a singular dip to $0$ at $n=4$ (the $V_4$ collapse); the pair-module law is confirmed $n=4,\dots,8$.
Tag: "proven for S^(n-2,2); loss identity computer-verified n=4..8"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1236 · T2 realizability RESOLVED (positive): wedge^2=S^(n-2,1,1) realized locally at degree 2 (CALC-21)** — the gauge-normal quadratic algebra carries $\bigwedge^2(\mathrm{std})$ with full rank ($3$ at $n=4$, $6$ at $n=5$, up to $10$ at $n=6$, all matching $\dim S^{(n-2,1,1)}$); in fact the density's quadratic image is all of $M_{\mathrm{flags}}$, maximally nondegenerate.
Tag: "computer-verified n=4,5,6"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1237 · T3 RESOLVED: magnitude and orientation collide mod 2, [S^(n-2,1,1)]=[S^(n-2,2)]+[D^(n)] (CALC-22)** — checked $n=4,\dots,7$: the mod-2 collision orientation = shape + one trivial holds in every case; the $n=4$ $V_4$ phenomenon is the special case of a generic collision, not its cause.
Tag: "computer-verified n=4..7; all-n is conjecture, strong evidence, 4 consecutive cases, dimension-verified"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1248 · THEOREM (shadow law + scalar, all n ≥ 3)** — $\mathrm{shadow}(Q_\nu)=s(g)[(n-2)I-A_1]$, $s(g)=e_3(g^2)/(\binom n3 e_n(g^2))$, by linearity of the shadow over the Gram/triangle lemmas.
Tag: "PROVEN (derivation below) + CERTIFIED (machine verification)"
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-1260 · Threshold n=2r closed: complete (r,n)-plane theorem, kappa_{r;r,0} realizes S^(n-r,r) for all r≥2, n≥2r (CALC-35)** — a threshold closed-form witness with cofactor $C_r$ a nonzero linear form for $r\ge3$ closes the $n=2r$ case, completing the full $(r,n)$-plane theorem (interior case by CALC-34, threshold by this entry).
Tag: "proven (complete (r,n)-plane theorem; threshold closed form; C_r nonzero linear form r>=3; r=2 direct) / computer-verified rigorous over Q (threshold generic-O cases r=3..6; closed-form direct-vs-formula r=3..7)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

### Definitions and notation

**U-0867 · (2,2) irrep factors through S4/V4 quotient** — the $(2,2)$ irrep factors through $S_4/V_4\cong S_3$: the lost shape coordinate is governed by the $S_3$ quotient of $S_4$.
Tag: "[computer-verified]"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0115 · Coupling form Δ_c^(n)(h)** — with $q=g\cdot g$, $P=I-gg^T/q$, $M=H_c$ (symmetric, zero diagonal) and pair-module coordinates $h=(h_e)_{e=\{i,j\}}$ with $M_{ij}=h_e$, defines $\Delta_c^{(n)}(h):=-q\cdot e_2(PMP)$, $e_2(A)=(\mathrm{tr}(A)^2-\mathrm{tr}(A^2))/2$.
Tag: "certified successor of Strong-Spec §4 Δ_c"
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-0418 · Mixed bidegree grid mapped edges** — notation mapping the pure-coupling column (depth theorem, all $r$, $n\ge2r$), the $r=2$ row (triangle/shadow law), and the normalization boundary (parity law) onto the bidegree grid.
Tag: "mapped"
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0479 · Part II unifying object — std⊗std with swap τ** — the unifying object for the three prime-2 layers is $\mathrm{std}\otimes\mathrm{std}$ with swap $\tau$: the carrier is the $+1$ (symmetric) eigenspace, $\bigwedge^2=-1$, and prime 2 is exactly where that eigenspace split fails.
Tag: "(framing statement, no explicit tag)"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-1265 · Triangle weight T_S** — $T_S:=1/\prod_{m\notin S}g_m^2$ for each 3-subset $S\subseteq[n]$.
Tag: "n/a (definition)"
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

### Formulas, constructions, examples, worked results

**U-0070 · Char-2 / phantom-gauge boundary** — the mod-2 gauge/carrier picture is fully mapped and sharpens the carrier's field-of-definition story; low direct payoff, documentation-grade.
Tag: "PROVEN"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-0071 · Character identity for Sym²(std) equals the role-pair character** — $\chi_{\mathrm{Sym}^2\mathrm{std}}(g)=\tfrac12(\chi_{\mathrm{std}}(g)^2+\chi_{\mathrm{std}}(g^2))=C(\mathrm{fix},2)+\#\text{2-cycles}$, verified $n=4,\dots,9$, so $\mathrm{Sym}^2(\mathrm{std})\cong M^{(n-2,2)}$.
Tag: "[proven]; verified n=4..9"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0953 · Dimension threshold + shape moment** — the own-category theorem (proven, with a certified witness) is described as a claim about competitors' whole method class, feeding the deficit loop; a sweep is owed at the claim boundary.
Tag: "PROVEN + certified witness"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-0190 · Exact n=4 two-state carrier witness** — the standing exact witness at $n=4$, where two different Hessians share magnitude vector $(C)=(6,33,33,54)$ but differ in carrier data, with isotypic norms recorded.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-1019 · Fault semantics (numerator tower) + triangle localization** — proven for exact self-fault blindness and support/scale results, demonstrated for sensitivity and genericity; replaces the refuted ratio law, with structured-residual localization as the new output class (a sweep is owed at the adjacent boundary).
Tag: "PROVEN (blindness, scale, support) / DEMONSTRATED (sensitivity, generic)"
Source: `cella:archive/pre-canon/LEVER_AUDIT.md`

**U-1760 · Finite two-jet witness attempt (CALC-07)** — along the single kernel line tried, the only common return root of $(C)(s)-C_0$ is $s=0$; the section-7.3 local-diffeomorphism/Jacobian criterion means the infinitesimal kernel already establishes the failure rigorously, though a genuine finite pair would require solving the full 2-dimensional fiber equation, which is deferred.
Tag: "noted"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0231 · Finite two-state witness for the (2,2) shape (CALC-30)** — an exact gauge-fixed witness pair has identical magnitude carrier $(C)(H_0)=(C)(H)=(6,33,33,54)$ but shape carrier differing in all 12 components; on the $(2,2)$ tangent plane the magnitude restricts to a positive-definite quadratic form, proving no on-tangent finite witness can exist.
Tag: "computer-verified (exact-Q: the witness, (C)-equality, (A)-difference, isotypic Parseval, CALC-06/08 rank gate) / proven (positive-definite Q0 => no on-tangent witness)"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0244 · Frontier item F8 — characteristic/field-of-definition axis, char-2 mapped, other primes open** — all CALC results are over $\mathbb Q$; the char-2 gauge/carrier-dimension skeleton is generalized to all $n$, but char-2 faithfulness all-$n$, other primes, and whether $S^{(n-2,2)}$ stays irreducible mod $p$ remain unmapped.
Tag: "char-2 gauge/carrier dimension mapped all n; RoleChSpec char-2 faithfulness all-n + modular rep theory open"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1083 · Keystone numeric check for Lemma 1** — numeric check $q=14$, $h=(1,0,0)$, $Mg=(1,3,0)$: $14\cdot1-10=4=\Delta_c$.
Tag: "✓ (verified)"
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-1092 · LEAD-1 C1 — Pascal-type coefficient recurrence** — a staked conjecture candidate: a Pascal-type coefficient recurrence across $(p,q)$ bidegrees.
Tag: "staked conjecture candidate"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1811 · LEAD-1 C3 — Specht-depth threshold** — a staked conjecture candidate: which mixed bidegrees see which representation depth.
Tag: "staked conjecture candidate"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1093 · LEAD-1 C4 — forced vanishing** — a staked conjecture candidate: forced vanishing for low coupling degree $p$ below a depth threshold.
Tag: "staked conjecture candidate"
Source: `cella:archive/pre-canon/LEADS.md`

**U-0397 · LEAD-1 normalization boundary / parity law (third mapped grid edge)** — three edges of the $(r,p,q)$ grid are mapped: the pure-coupling column (depth theorem), the $r=2$ row at general $n$ (triangle/shadow law), and the normalization boundary (parity law).
Tag: "mapped"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1106 · Loss character formula χ_shape(g)** — the loss $S^{(n-2,2)}$ has character $\chi_{\mathrm{shape}}(g)=C(\mathrm{fix},2)+\#\text{2-cycles}-\mathrm{fix}=\chi_{\mathrm{pair}}-\chi_{\mathrm{triv}}-\chi_{\mathrm{std}}$, an exact representation-theoretic identity.
Tag: "exact rep-theory identity"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-1108 · Machine verification protocol (shadow_law_verify.py)** — a four-part protocol: symbolic $n=4$ identity check, exact-fraction identity at 15 banked fixtures ($n=4,5,6$), recomputed shadow/scalar matched against certified values, and Lemma-1 closed form vs direct evaluation; recorded byte-stable ×2.
Tag: "CERTIFIED ×2"
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-0416 · Minimal faithful carrier = 4 magnitudes + (2,2) shape doublet (CALC-09)** — the augmented Jacobian has rank 6, so the minimal faithful carrier is the 4 magnitudes plus the $(2,2)$ shape doublet, $=6=\dim(\text{2nd jet})$; the full 12 components of carrier (A) are redundant.
Tag: "computer-verified"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0434 · n=4 carrier on a concrete surface; isotypic populations (CALC-04)** — on a specific surface, the 12 exact-$\mathbb Q$ carrier components are tabulated; isotypic norms for trivial, standard, $\mathrm{std}\otimes\mathrm{sgn}$, and twodim are all nonzero (sign is zero), with Parseval verified.
Tag: "computer-verified, one surface"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0435 · n=4 concrete carrier components and isotypic populations** — the same 12 exact-$\mathbb Q$ carrier-component computation, restated with the gradient/data setup shown.
Tag: "[computer-verified, one surface]."
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0441 · n=5 carrier decomposition and faithful loss** — at $n=5$, $\mathrm{rank}\,L=10$ (injective, all $Q_k=5$), $\mathrm{rank}\,J_A=10$ (carrier (A) faithful), $\mathrm{rank}\,J_C=5$ (loss 5-dimensional); $\mathrm{Im}(L)=\mathrm{triv}(5)\oplus\mathrm{std}(4,1)\oplus(3,2)$, with the loss $(3,2)$ fully faithful (all 5 dimensions), confirming and exceeding the predicted $\ge4$-of-5 bound.
Tag: "[computer-verified] (n=5 carrier + derived series, exact)"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-1813 · n=6 Specht law confirmation via Murnaghan-Nakayama** — the $S_6$ character table is rebuilt from scratch via Murnaghan–Nakayama and independently verified (dimensions $\{1,1,5,5,9,9,10,10,5,5,16\}$, all norms 1) before use; carrier (A) is faithful (rank 15), the loss is $S^{(4,2)}$, dimension 9, faithful; $S_6$'s derived series stalls at $A_6$, non-solvable.
Tag: "[computer-verified n=3,4,5,6] (MN table independently verified) / [conjecture] (all-n)"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0482 · Part II(c) Magnitude and orientation collide mod 2, generically** — $[S^{(n-2,1,1)}]=[S^{(n-2,2)}]+[D^{(n)}]$ (orientation = shape + one trivial) for $n=4,\dots,7$; $V_4$ is the $n=4$ special case, not the mechanism (the collision is all-$n$).
Tag: "[computer-verified n=4..7; all-n conjectured]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0488 · Part IV — Lift (interior n≥2r+1) closed-form pairing** — $\langle\Phi(D),w'\rangle=(-1)^r2^{r-2}(r-1)(r-4)\prod(c_{q_a}-c_{p_a})$ for $r\ne4$; an explicit rank-one witness closes $r=4$.
Tag: "[proven]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0489 · Part IV — open beyond the theorem** — open beyond the depth theorem: mixed bidegrees $\kappa_{r;p,q}$ (minimal $p$ for depth $r$); other depth-$r$ irreps ($S^{(n-r,1^r)}$, three-row); full-density surjectivity onto $M_{\mathrm{flags}}^{(r)}$.
Tag: "[open]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0495 · Part VI — char-2 / modular rep theory open questions** — open: all-$n$ RoleChSpec faithfulness in char 2; other primes; whether $S^{(n-2,2)}$ stays irreducible mod $p$.
Tag: "[open]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0497 · Part VI — Modular (Part II) all-n conjecture** — open: prove $[S^{(n-2,1,1)}]=[S^{(n-2,2)}]+[D^{(n)}]$ for all $n$ and identify the extra trivial $D^{(n)}$ (possibly the phantom).
Tag: "[open]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0498 · Part VI — order-axis open items beyond the depth theorem** — open: minimal coupling degree $p$ to reach depth $r$ (general threshold open beyond CALC-26's $p\ge1$ at depth 2); other depth-$r$ irreps; full-density surjectivity (seen at $r=3,n=6$).
Tag: "[open]"
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-1156 · Permutation character on the three 2+2 partitions** — the permutation representation on the three $2{+}2$ partitions has character $(3,1,3,0,1)=\mathrm{triv}\oplus(2,2)$, so the $(2,2)$ shape doublet is the standard representation of the resolvent $S_3$ on the partitions, with kernel $V_4$.
Tag: "[computer-verified]"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0520 · Prime-2 stratification of the coupling carrier (CALC-22 synthesis)** — the prime-2 thesis resolves into three individually-pinned layers: a phantom $\mathbb Z/2$ in the gauge/kernel washed out of the image; $\bigwedge^2$ realized at degree 2 in the local channel curvature; and magnitude/orientation colliding mod 2 generically, with $V_4$ the $n=4$ special case — unified by $\mathrm{std}\otimes\mathrm{std}$ with swap $\tau$.
Tag: "stratification derived from computer-verified results T1/T2/T3"
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1210 · Sanity check n=3 for Lemma 3** — at $n=3$, the single triangle has $T_S=$ empty product $=1$, and $Q_\nu=2I-J$ matches the known $n=3$ identity.
Tag: "✓ (verified)"
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-0763 · Spectrum of (n−2)I − A₁** — the spectrum of $(n-2)I-A_1$ on $(\mathrm{triv},\mathrm{std},\mathrm{shape})$ is $(-(n-2),\,2,\,n)$, certified at Stage B′; at $n=3$, $s\equiv1$ and $(n-2)I-A_1=2I-J$, so the $n=3$ identity is the base instance of this theorem.
Tag: "certified at Stage B′"
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-1232 · Structural law: loss = S^(n-2,2) and dimension formula** — $n=3$: no shape (invalid partition), $A_c$ is the whole story; $n=4$: exceptional quotient doublet $(2,2)$; $n\ge5$: faithful shape; loss dimension $=n(n-3)/2$ (confirmed $n=4\to2$, $n=5\to5$), and $1+(n-1)+n(n-3)/2=n(n-1)/2=\dim(\text{2nd jet})$ for all $n$.
Tag: "[computer-verified at n=3,4,5; the all-n law is conjecture]"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0663 · Triangle decomposition of the general-n coupling channel** — expresses the general-$n$ coupling channel as a $T_S$-weighted sum over vertex-triangles, reusing the certified-adjacent machinery of I.3b and the edge-vector form.
Tag: "certified adjacent"
Source: `cella:archive/pre-canon/LEADS.md`

**U-1275 · V4 as kernel of S4 action on the three 2+2 partitions** — $V_4=\{e,(01)(23),(02)(13),(03)(12)\}$ is exactly $\ker(S_4\to\mathrm{Sym}(\text{3 partitions}))$, quotient order 6, surjective.
Tag: "[computer-verified]"
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

## The shelf — reusable formulas, definitions & notation

**U-0002 · "Same S3?" resolved NO: local role-S3 and global within-block-S3 are distinct (CALC-36)** (proposition) — LOCAL role $S_3$: $(\kappa_c^P,\kappa_c^D,\kappa_c^S)=(-4/49,-1/441,-4/441)$; $A_c(\text{cubic})=2258/194481$; permutes roles $\{D,S,P\}$. GLOBAL within-block $S_3$: the auxiliary cubic $D^3+D-2=0$ at $(S,P)=(1,1)$; roots $\{1,(-1\pm i\sqrt7)/2\}$; discriminant $-112$ (non-square) $\Rightarrow$ Galois group $S_3$; permutes the cubic's roots. Result 1 (structural obstruction, proven): a role transposition maps to a different surface, so role $S_3$ permutes role-charts while within-block $S_3$ permutes the cubic's roots — no canonical bijection. Result 2 (computational certification): the Jacobian determinant of $(A_c,\mathrm{disc})$ with respect to $(D,S)$ is nonzero at every generic point tested, e.g. at $(D,S)=(1,1)$, $J\det=-238720/194481\ne0$, so rank 2 and $A_c$ is functionally independent of the cubic's discriminant. Verdict: role $S_3$ and within-block $S_3$ are distinct groups; the shared standard-2 representation is a coincidence of dimension.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0867 · (2,2) irrep factors through S4/V4 quotient** (definition) — The $(2,2)$ irrep factors through $S_4/V_4\cong S_3$: the lost shape coordinate is governed by the $S_3$ quotient of $S_4$.
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0879 · All-r LIFT closed: kappa_{r;r,0} realizes S^(n-r,r) for all r≥2, n≥2r+1 (CALC-34)** (theorem) — Chart-forget $\Phi:M_{\mathrm{flags}}^{(r)}\to\mathbb C[r\text{-subsets}]$, $\Phi(D)(T)=\sum_{k\notin T}D_{k,T}$. The deletion map $\partial:\mathbb C[r\text{-subsets}]\to\mathbb C[(r-1)\text{-subsets}]$ has $\ker(\partial)=S^{(n-r,r)}$. Closed form (star-$O$ witness): $$\langle\Phi(D),w'\rangle=(-1)^r2^{r-2}(r-1)(r-4)\prod_{a=1}^r(c_{q_a}-c_{p_a})$$ (proven; verified exactly for $r=2,\dots,7$). Theorem: for all $r\ge2$ and $n\ge2r+1$, $\kappa_{r;r,0}$ realizes $S^{(n-r,r)}$. For $r\ne4$ the closed form is nonzero for generic $c$; at the lone star-degenerate order $r=4$ ($r-4=0$), an explicit rank-one witness $O_{ij}=x_ix_j$ gives a nonzero pairing (e.g. $-2464416$ at a specific integer $x$), still realized.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0880 · All-r mechanism (engine) for kappa_{r;r,0} realizing S^(n-r,r); full realization r=3..6 (CALC-33)** (theorem) — Clean reduction: $\Lambda_{k,\{j,l\}}=O_{jk}+O_{kl}-O_{jl}$. The engine (proven for all $r$): specializing $O_{ij}=x_ix_j$ and setting $x_k=0$, with $N=\mathrm{diag}(x^2)-x_Tx_T^T$, gives $D_{k,T}|_{x_k=0}=(1-r)\prod_{i\in T}x_i^2$. Nonvanishing follows from linear independence of monomials, so the fixed-chart order-$r$ coupling minor realizes the top Specht module $S^{(n-1-r,r)}$ of $S_{n-1}$, for all $r$. Why the engine alone is insufficient: $S^{(n-1-r,r)}$ of $S_{n-1}$ appears in the branching of three $S_n$-irreps ($S^{(n-r,r)}$, $S^{(n-1-r,r+1)}$, $S^{(n-1-r,r,1)}$) — ambiguous. Full realization is proven for $r=3,4,5,6$ via a chart-forget map $\Phi$ and a down-map $d$ whose kernel is exactly the top Specht $S^{(n-r,r)}$, rigorous over $\mathbb Q$ via $GF(p)$ rank tests ($r{=}3{:}n{=}7$ $21\to22$; $r{=}4{:}n{=}9$ $84\to85$; $r{=}5{:}n{=}11$ $330\to331$; $r{=}6{:}n{=}13$ $1287\to1288$, all confirmed).
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0047 · Carrier theorem (role-pair module)** (theorem) — $$\mathrm{Im}(L)\cong M^{(n-2,2)}=\mathbb C[\text{role-pairs}]=\mathrm{triv}\oplus\mathrm{std}(n-1,1)\oplus S^{(n-2,2)}.$$
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0071 · Character identity for Sym²(std) equals the role-pair character** (formula) — $$\chi_{\mathrm{Sym}^2\mathrm{std}}(g)=\tfrac12\bigl(\chi_{\mathrm{std}}(g)^2+\chi_{\mathrm{std}}(g^2)\bigr)=C(\mathrm{fix},2)+\#\text{2-cycles}=\text{role-pair character}$$ (verified $n=4,\dots,9$). So $\mathrm{Sym}^2(\mathrm{std})\cong M^{(n-2,2)}$.
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0072 · Characteristic-2 boundary generalises to all n (CALC-16)** (proposition) — char $\ne2$: gauge rank $=n\Rightarrow$ carrier $\mathrm{Sym}^2(\mathbb R^n)/G$ is $\binom n2$-dimensional. Char 2: gauge rank drops from $n$ to $n-1$, kernel $=\langle g\rangle$. The phantom $gg^T=G_g(g/2)$ has diagonal $g_i^2$, absent from the (purely off-diagonal) char-2 gauge image — independent, restoring exactly 1 dimension. Net: the carrier is $\binom n2$-dimensional in every characteristic, for all $n$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0928 · Corollary 2 (tt-block vanishing)** (corollary) — tt-block vanishing (measured 15/15 at Stage B′): shadow removal zeroes all three orbit means, hence $\mathbf 1^TR\mathbf 1=0$ and diagonal mean $0$, so $P_{\mathrm{triv}}RP_{\mathrm{triv}}=0$ identically.
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-0106 · Corollary 4 (CL-F5 in revised, stronger form)** (corollary) — CL-F5 in revised, stronger form: the general-$n$ bridge identity is $\Delta_c^{(n)}(\nu)=\sum_ST_S\cdot\Delta_c^{(3)}[S](\nu|_S)$ — the coupling channel is a $g$-weighted sum of keystone triangle channels; its isotypic (invariant) content is exactly $s(g)\cdot[(n-2)I-A_1]$. The originally staked fixed-$g$ three-moment expansion is false (Stage B, K-B1) because the fluctuation term is generically nonzero — now proven, not just measured.
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-0933 · CORRECTION: phantom Z/2 is gauge non-saturation, not torsion of Im(L) (CALC-19)** (theorem) — Quotient model $\mathrm{Sym}^2(\mathbb Z^n)/\mathrm{gauge}_{\mathbb Z}$: torsion $\mathbb Z/2$ (the gate). Generator $[gg^T]$; the torsion is exactly the non-saturation $\mathrm{sat}(\mathrm{gauge})/\mathrm{gauge}\cong\mathbb Z/2$ (since $2\cdot gg^T=G_g(g)$ is in the gauge but $gg^T$ is not). Image model $\mathrm{Im}(L_{\mathbb Z})\subset$ flags: torsion-free, saturated (Smith normal form all 1's). $\ker(L_{\mathbb Z})$ is saturated and $L$ annihilates $gg^T$, so $\ker(L_{\mathbb Z})=\mathrm{sat}(\mathrm{gauge})$ properly contains the gauge. $\mathrm{Im}(L)\cong\mathrm{Sym}^2/\mathrm{sat}(\mathrm{gauge})=\mathbb Z^{\binom n2}$, free. $L$ washes the phantom out. What CALC-18 Finding 2 got wrong: it stated the integral carrier is $\mathbb Z^{\binom n2}\oplus\mathbb Z/2$ — true of the quotient model, false of the realized carrier $\mathrm{Im}(L)$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0115 · Coupling form Δ_c^(n)(h)** (definition) — With $q=g\cdot g$, $P=I-gg^T/q$, $M=H_c$ (symmetric, zero diagonal), pair-module coordinates $h=(h_e)_{e=\{i,j\}}$, $M_{ij}=h_e$: $$\Delta_c^{(n)}(h):=-q\cdot e_2(PMP),\qquad e_2(A)=\bigl(\mathrm{tr}(A)^2-\mathrm{tr}(A^2)\bigr)/2.$$
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-0128 · Cross-check audit: second independent campaign reproduces CALC-19 (CALC-20)** (proposition) — A 102-claim second independent campaign, byte-stable across two runs, reproduces the banked role-pair theorem (loss $=S^{(n-2,2)}$, margin $2(n-3)$/$V_4$ at $n=4$), the $\bigwedge^2(\mathrm{std})$ non-multiplicity in $\mathrm{Im}(L)$ (Stage A, matching Finding 1), that O-parity is degree-parity rather than tensor-swap (Stage B), and the torsion-free cokernel of $L_{\mathrm{flag}}$ (Stage C, matching the CALC-19 resolution reached independently); Stage D reconfirms the char-2 phantom generalization. Stage E tests the global/monodromy route to $\bigwedge^2$ and finds it non-canonical (no role-canonical bijection at $n=3$). Neither campaign tests whether the geometry realizes $S^{(n-2,1,1)}$ in the second-order coupling invariants (T2) — that remains the decisive open test.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0219 · F1-deep realizability at r=3 RESOLVED positive: order-3 minor fully realizes S^(n-3,3) (CALC-32)** (theorem) — Object: $D_{k,jlm}(O)=\Lambda_{k,\{j,l\}}\cdot\Lambda_{k,\{j,m\}}\cdot\Lambda_{k,\{l,m\}}$ (half the $3\times3$ coupling minor). Result — fully realized: $n=6$ (threshold, multiplicity 1): $\mathrm{rank}\,P_{(3,3)}D=5=\dim S^{(3,3)}$, raw realized span $=60=$ all of $M_{\mathrm{flags}}^{(3)}$ (maximally nondegenerate). $n=7$ (multiplicity 2): $\mathrm{rank}\,P_{(4,3)}D=28=2\dim S^{(4,3)}$, full isotypic. Control: the pure-self channel is blind — $\mathrm{rank}\,P_{(3,3)}D_{\mathrm{self}}=0$ (vanishes on 150 generic samples; cubic space dimension $56\ll150\Rightarrow$ identically zero, certified). Coupling is required; the depth-3 shape is unreachable from pure self-data.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1017 · Faithfulness-margin pattern: margin = 2(n-3) (CALC-13)** (proposition) — Pair-module law confirmed at $n=7,8$: $\mathrm{rank}\,L=\binom n2$ and $\chi_{\mathrm{Im}(L)}(g)=\chi_{\mathrm{pair}}(g)=C(\mathrm{fix},2)+\#\text{2-cycles}$ on every conjugacy class, $n=5,\dots,8$. Margin $:=\dim-\max_{g\ne e}\chi_{\mathrm{shape}}(g)$. $n=4$: kernel $=V_4$ (order 4), not faithful, margin 0. $n\ge5$: kernel trivial, faithful, margin $=2(n-3)$ exactly — $4,6,8,10,12,\dots$, growing linearly. The least-faithful element settles to a single transposition for $n\ge7$ ($\chi_{\mathrm{shape}}=(n-3)(n-4)/2$, giving margin $2(n-3)$). The dip at $n=4$ is the $V_4$ accident: at $n=4$ the double-transpositions form a normal subgroup and act trivially on $S^{(2,2)}$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0228 · Finding 1 (CALC-18): alternating companion absent from the linear carrier** (proposition) — $\bigwedge^2(\mathrm{std})$ has character $\tfrac12(\chi_{\mathrm{std}}^2-\chi_{\mathrm{std}}\!\cdot\!\mathrm{sq})$ and decomposes as the single irreducible $S^{(n-2,1,1)}$ (norm$^2=1$, dimension $\binom{n-1}2$). Inner product $\langle\chi_{\mathrm{Im}(L)},\chi_{S^{(n-2,1,1)}}\rangle=0$ for $n=4,\dots,7$ — the linear coupling carrier $\mathrm{Im}(L)=\mathrm{Sym}^2(\mathrm{std})=\mathrm{triv}\oplus\mathrm{std}\oplus S^{(n-2,2)}$ contains no alternating content.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1476 · Finding 2 (CALC-18, later corrected in CALC-19): integral carrier torsion claim** (proposition) — Smith normal form over $\mathbb Z$ of the gauge inclusion $M_G:\mathbb Z^n\to\mathrm{Sym}^2(\mathbb Z^n)$ gives invariant factors $[1,\dots,1,2]$ — exactly one factor of 2 — for every $n=4,5,6,7$. Hence $\mathrm{Sym}^2(\mathbb Z^n)/\mathrm{Im}(G_g)\cong\mathbb Z^{\binom n2}\oplus\mathbb Z/2$, generator the phantom $[gg^T]$. The torsion is the same $\mathbb Z/2$ at $n=4$ as at $n\ge5$ — no spike at $n=4$ — evidence the phantom and the $n=4$ $V_4$ quotient are distinct 2-phenomena.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0229 · Finding 3 (CALC-18): correction to CALC-15 — wedge^2(std) reachable at degree 2** (proposition) — Plethysm screen $\langle\chi_{\mathrm{Sym}^r(\mathrm{Sym}^2\mathrm{std})},\chi_{S^{(n-2,1,1)}}\rangle=1$ at $r=2$, and $8$ ($n=5$) / $10$ ($n=6$) at $r=3$. The alternating companion appears in the degree-2 invariants of the coupling and grows thereafter. CALC-15 concluded "climbing $r$ surfaces no new representation content" — that verdict measured only the per-chart std-norm, a single scalar that by construction sees only $\mathrm{triv}\oplus\mathrm{std}$. The full degree-2 content ($\mathrm{Sym}^2(\mathrm{Sym}^2\mathrm{std})$) is rich and already carries $S^{(n-2,1,1)}$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0231 · Finite two-state witness for the (2,2) shape (CALC-30)** (worked-result) — Exact witness (gauge-fixed slice): $H_0=(H_{11},H_{22},H_{33})=(2,-1,3)$, $(H_{12},H_{13},H_{23})=(1,-2,1)$; $H=(-2,-2,-6),(2,-1,-1)$. Magnitude carrier identical: $(C)(H_0)=(C)(H)=(6,33,33,54)$, all four charts, exact. Shape carrier distinct: $A(H_0)$ and $A(H)$ differ in all 12 components; isotypic norms of $A(H)-A(H_0)$: triv $147$, std $153$, $(2,2)=24$, sgn $=\mathrm{std}\otimes\mathrm{sgn}=0$; Parseval $324=324$. Why the kernel shortcut had to fail (CALC-07): on the $(2,2)$ tangent plane $\ker(J_C)$ through $H_0$, the magnitude restricts to $Q_0=5a^2-4ab+2b^2$, positive-definite (discriminant $=-24$): the only equal-magnitude point on the linear shape plane is $H_0$ itself.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0307 · I.1 Central theorem — the carrier is the role-pair module** (theorem) — For all $n\ge3$, the realizable coupling carrier is $$\mathrm{Im}(L)\cong M^{(n-2,2)}=\mathbb C[\binom n2\text{ role-pairs}]=\mathrm{triv}\oplus\mathrm{std}(n-1,1)\oplus S^{(n-2,2)}.$$ Proof: $\ker L=$ the defining-function gauge $G=\{v\otimes g+g\otimes v\}$, so $\mathrm{Im}(L)\cong\mathrm{Sym}^2(\mathbb R^n)/G\cong\mathrm{Sym}^2(\mathrm{std})$, character $C(\mathrm{fix},2)+\#\text{2-cycles}=$ role-pair character. Proven for all $n$ (load-bearing steps computer-verified $n=4,\dots,9$).
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0308 · I.2 The loss (what any magnitude summary discards) = the shape S^(n−2,2)** (proposition) — Per-role coupling magnitude $(C)$ spans the marginal $\mathrm{triv}\oplus\mathrm{std}$; the discarded part is exactly $S^{(n-2,2)}$, $\dim=n(n-3)/2$: $n=3$: $(n-2,2)$ invalid $\to$ no shape; $A_c$ is the whole story. $n=4$: the exceptional quotient doublet $(2,2)$, factoring through $S_4/V_4\cong S_3$ (the $V_4$ accident). $n\ge5$: faithful, faithfulness margin $=2(n-3)$ (linear growth), singular dip to $0$ at $n=4$. Proven for $S^{(n-2,2)}$; loss identity computer-verified $n=4,\dots,8$.
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0397 · LEAD-1 normalization boundary / parity law (third mapped grid edge)** (worked-result) — Three edges of the $(r,p,q)$ grid are mapped: the pure-coupling column (depth theorem, all $r$, $n\ge2r$), the $r=2$ row at general $n$ (triangle/shadow law), and the normalization boundary (parity law).
Source: `cella:archive/pre-canon/LEADS.md`

**U-1097 · Lemma 2 (Gram form / entry table)** (lemma) — Let $u_e:=g_j\delta_i+g_i\delta_j\in\mathbb Q^n$ for $e=\{i,j\}$. Then $Mg=\sum_eh_e u_e$, so $$\Delta_c^{(n)}(h)=q|h|^2-\Bigl|\sum_eh_eu_e\Bigr|^2,\qquad Q_{\mathrm{raw}}=qI-\mathrm{Gram}(u_e),$$ $$Q_{\mathrm{raw}}[e][e]=q-(g_i^2+g_j^2)=\sum_{k\notin e}g_k^2,$$ $$Q_{\mathrm{raw}}[e][f]=-\langle u_e,u_f\rangle=-g_j g_k\ \text{if }e=\{i,j\},f=\{i,k\}\text{ share vertex }i,$$ $$Q_{\mathrm{raw}}[e][f]=0\ \text{if }e\cap f=\emptyset.$$ Proof: $(Mg)_i=\sum_{j\ne i}h_{ij}g_j$ is linear in $h$ with coefficient vectors $u_e$; the Gram entries are immediate. Disjoint pairs: $u_e\perp u_f$.
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-0407 · Locating the loss: size vs shape, Im(L) decomposition (CALC-08)** (proposition) — $(C)_k=-(1/q^2)\sum_{\mathrm{pairs}}\Lambda^2$ — per-chart sum of squares of the coupling numerators — so $(C)$ keeps each chart's coupling magnitude, discards within-chart shape. The linear map $L:\mathrm{Hessian}(\mathbb R^6)\to\mathrm{numerators}(\mathbb R^{12})$ has rank 6 (injective). $\mathrm{Im}(L)$ (realizable coupling numerators, 6-dimensional) $=\mathrm{trivial}\oplus\mathrm{standard}\oplus(2,2)$ — a confirmed $S_4$-invariant subrepresentation, dimension check 6. The loss sits entirely in the 2-dimensional $(2,2)$ irrep — lost dimension $=2$, exactly $\dim\ker(J_C)$. The $(2,2)$ irrep factors through $S_4/V_4\cong S_3$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1106 · Loss character formula χ_shape(g)** (formula) — The loss $S^{(n-2,2)}$ has character $\chi_{\mathrm{shape}}(g)=C(\mathrm{fix},2)+\#\text{2-cycles}-\mathrm{fix}=\chi_{\mathrm{pair}}-\chi_{\mathrm{triv}}-\chi_{\mathrm{std}}$, an exact representation-theoretic identity.
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0416 · Minimal faithful carrier = 4 magnitudes + (2,2) shape doublet (CALC-09)** (construction) — The augmented Jacobian has rank 6 $\Rightarrow$ faithful. So the minimal faithful carrier $=4$ magnitudes $+2$ shape (the $(2,2)$ doublet) $=6=\dim(\text{second jet})$; the full 12 components of carrier (A) are redundant. The genuinely independent new content beyond the magnitudes is the single $(2,2)$ doublet; the $\mathrm{std}\otimes\mathrm{sgn}$ content is a quadratic shadow of the $(2,2)$-plus-magnitude data, not an independent invariant.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0433 · n=4 carrier (A): S4 representation of the 12 components (CALC-03)** (proposition) — Ordered-pairs permutation character $\chi=(12,2,0,0,0)$ over classes $(e,(12),(12)(34),(123),(1234))$. The 12-dimensional module $=\mathrm{trivial}\oplus2\!\cdot\!\mathrm{standard}\oplus(\mathrm{standard}\otimes\mathrm{sign})\oplus(2,2)$ — multiplicities $(1,0,2,1,1)$ for (triv, sign, std, std$\otimes$sgn, 2dim). Dimension check $=12$. Anisotropy (non-trivial) dimension $=11$. $n=3$ comparison: the 3-component module $=\mathrm{triv}\oplus\mathrm{std}$ (2-dimensional standard of $S_3$), exactly one nontrivial irrep, so $A_c$ is the lone anisotropy invariant — a collapse special to $n=3$.
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0434 · n=4 carrier on a concrete surface; isotypic populations (CALC-04)** (worked-result) — For $F=\sum y_i^2+\sum_{i<j}y_iy_j-65$ at $(1,2,3,4)$, gradient $(11,12,13,14)$. The 12 carrier components (exact-$\mathbb Q$): $(0,1)\ {-8836}/{12006225}$, $(0,2)\ {-361}/{592900}$, $(0,3)\ {-6241}/{12006225}$, $(1,0)\ {-529}/{893025}$, $(1,2)\ {-361}/{893025}$, $(1,3)\ {-5041}/{14288400}$, $(2,0)\ {-27889}/{67076100}$, $(2,1)\ {-5776}/{16769025}$, $(2,3)\ {-4489}/{16769025}$, $(3,0)\ {-6241}/{19448100}$, $(3,1)\ {-5329}/{19448100}$, $(3,2)\ {-529}/{2160900}$. Isotypic norms: trivial, standard, $\mathrm{std}\otimes\mathrm{sgn}$, twodim all nonzero; sign zero. Parseval: isotypic norms sum to $\|v\|^2$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0437 · n=4 faithfulness: carrier (A) vs (C) — THE CLINCH (CALC-06)** (proposition) — $\dim(\text{second jet})=6$. Carrier (A): $\mathbb R^6\to\mathbb R^{12}$, rank 6 $\to$ faithful. Carrier (C): $\mathbb R^6\to\mathbb R^4$, rank 4 $\to$ not faithful. Codomain dimension $4<6\Rightarrow$ rank $\le4$ everywhere $\Rightarrow$ (C) is faithful nowhere (not merely on a degeneracy locus). $\ker(J_C)$ is 2-dimensional; both kernel directions are visible to (A). Carrier (A) is forced by the completeness criterion.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1116 · n=5 decisive test: loss goes faithful; solvability wall measured (CALC-11)** (proposition) — $\mathrm{rank}\,L=10$ (injective), all $Q_k=5$. $\mathrm{rank}\,J_A=10\to$ (A) faithful at $n=5$. $\mathrm{rank}\,J_C=5\to$ loss $=5$-dimensional. $\mathrm{Im}(L)$ (realizable numerators, 10-dimensional) $=\mathrm{triv}(5)\oplus\mathrm{std}(4,1)\oplus(3,2)$, dimension check 10. $(C)$ resolves $\mathrm{triv}\oplus\mathrm{std}(4,1)$ (the 5 per-chart magnitudes). Loss $=(3,2)$, a single 5-dimensional faithful irrep — all 5 dimensions faithful, 0 quotient. The prediction ($\ge4$ of 5 faithful) is confirmed, in fact all 5.
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0442 · n=6 Specht law confirmed; clean form: Im(L) is the role-pair permutation module (CALC-12)** (theorem) — $\mathrm{rank}\,L=15$ (injective); $\mathrm{rank}\,J_A=15\to$ (A) faithful; $\mathrm{rank}\,J_C=6\to$ loss $=9=n(n-3)/2$. $\mathrm{Im}(L)=\mathrm{triv}(6)\oplus\mathrm{std}(5,1)\oplus(4,2)$, dimension 15. Loss $=S^{(4,2)}$, single irrep, dimension 9, faithful. Across $n=4,5,6$, $\mathrm{Im}(L)=\mathrm{triv}\oplus\mathrm{std}(n-1,1)\oplus S^{(n-2,2)}$, exactly the decomposition of the permutation module of $S_n$ on the $\binom n2$ role-pairs. Loss dimension $=n(n-3)/2$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1815 · Order-r density target always contains depth-r shape S^(n-r,r) (CALC-31)** (theorem) — Object: $M_{\mathrm{flags}}^{(r)}=\mathrm{Ind}_{S_1\times S_r\times S_{n-1-r}}^{S_n}(\mathrm{triv})=M^\lambda$, $\lambda=\mathrm{sort\_desc}(1,r,n-1-r)$. General theorem: $S^{(n-r,r)}\subseteq M_{\mathrm{flags}}^{(r)}$ for every order $r\ge1$ and every $n\ge2r$. Proof via Kostka dominance $K_{\mu,\lambda}>0$ iff $\mu$ dominates $\lambda$, verified for $\mu=(n-r,r)$ in all cases $n\ge2r+1$ and $n=2r$. Finding: the target screen can never cap depth-$r$ realizability by target-blindness for the depth-$r$ two-row shape, at any order; therefore only realizability, not the target, can cap it.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0479 · Part II unifying object — std⊗std with swap τ** (definition) — Unifying object: $\mathrm{std}\otimes\mathrm{std}$ with swap $\tau$; carrier $=+1$ (symmetric) eigenspace, $\bigwedge^2=-1$; prime 2 = where the eigenspace split fails.
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0482 · Part II(c) Magnitude and orientation collide mod 2, generically** (formula) — $$[S^{(n-2,1,1)}]=[S^{(n-2,2)}]+[D^{(n)}]\quad(\text{orientation}=\text{shape}+\text{one trivial}),\quad n=4,\dots,7.$$ $V_4$ is the $n=4$ special case, not the mechanism (the collision is all-$n$). Computer-verified $n=4,\dots,7$; all-$n$ is conjectured.
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0487 · Part IV — All-r engine (minor collapse identity)** (proposition) — All-$r$ engine: minor collapses $D_{k,T}|_{x_k=0}=(1-r)\prod_{i\in T}x_i^2$; top-Specht nonvanishing by monomial independence.
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0488 · Part IV — Lift (interior n≥2r+1) closed-form pairing** (formula) — Lift (interior $n\ge2r+1$): closed-form pairing $$\langle\Phi(D),w'\rangle=(-1)^r2^{r-2}(r-1)(r-4)\prod(c_{q_a}-c_{p_a})$$ for $r\ne4$; explicit rank-one witness for $r=4$.
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-0492 · Part IV — THE (r,n)-PLANE DEPTH THEOREM** (theorem) — For all $r\ge2$ and all $n\ge2r$, the order-$r$ pure-coupling channel $\kappa_{r;r,0}$ (the $r\times r$ coupling minor) realizes the depth-$r$ Specht module $S^{(n-r,r)}$.
Source: `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`

**U-1156 · Permutation character on the three 2+2 partitions** (formula) — Permutation representation on the three $2{+}2$ partitions: character $(3,1,3,0,1)=\mathrm{triv}\oplus(2,2)$. So the $(2,2)$ shape doublet is the standard representation of the resolvent $S_3$ on the partitions, $V_4$ its kernel.
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-0520 · Prime-2 stratification of the coupling carrier (CALC-22 synthesis)** (construction) — Stratification closed. The prime-2 thesis resolves into three distinct, individually-pinned layers: (a) phantom $\mathbb Z/2$ in the gauge/kernel, washed out of the image, uniform in $n$ (CALC-19/20); (b) $\bigwedge^2$ realized at degree 2 in the local channel curvature, full projection (CALC-21); (c) magnitude and orientation collide mod 2 generically, orientation $=$ shape $+$ trivial, $V_4$ the $n=4$ special case (CALC-22). Unifying object: $\mathrm{std}\otimes\mathrm{std}$ with swap $\tau$ — carrier $=+1$ (symmetric) eigenspace, $\bigwedge^2=-1$, prime 2 $=$ where the eigenspace split fails.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0527 · PROOF: Im(L) is isomorphic to the role-pair permutation module for all n (CALC-14)** (theorem) — Theorem. For all $n\ge3$, $\mathrm{Im}(L)\cong M^{(n-2,2)}=\mathbb C[\text{role-pairs}]=\mathrm{triv}\oplus\mathrm{std}\oplus S^{(n-2,2)}$ as $S_n$-representations. Proof (3 steps). Numerator $\Lambda_{k,\{j,l\}}(H)=-(H_{jl}-H_{jk}-H_{kl}+H_{kk})$ on ambient $H\in\mathrm{Sym}^2(\mathbb R^n)$; $S_n$-equivariant. Step 1 [gauge]: $\ker L=G=\{v\otimes g+g\otimes v\}=$ the defining-function rescaling freedom; $\mathrm{rank}\,L=\dim\mathrm{Sym}^2(\mathbb R^n)-n=\binom n2$. Step 2 [quotient]: $\mathrm{Im}(L)\cong\mathrm{Sym}^2(\mathbb R^n)/G\cong\mathrm{Sym}^2(\mathrm{std})$. Step 3 [character]: $\chi_{\mathrm{Sym}^2\mathrm{std}}(g)=\tfrac12(\chi_{\mathrm{std}}(g)^2+\chi_{\mathrm{std}}(g^2))=C(\mathrm{fix},2)+\#\text{2-cycles}=$ role-pair character. So $\mathrm{Sym}^2(\mathrm{std})\cong M^{(n-2,2)}$. Therefore $\mathrm{Im}(L)\cong M^{(n-2,2)}$. Corollary (loss): $(C)$ spans the marginal $\mathrm{triv}\oplus\mathrm{std}$; the loss $=S^{(n-2,2)}$ for all $n$: absent at $n=3$, quotient $(2,2)$ at $n=4$, faithful $n\ge5$ with margin $2(n-3)$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0537 · Pure-coupling depth theorem** (theorem) — For all $r\ge2$ and $n\ge2r$, $\kappa_{r;r,0}$ realizes $S^{(n-r,r)}$.
Source: `cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`

**U-0570 · Resolvent S3 is the role group's resolvent quotient S4/V4, not independent (CALC-10)** (proposition) — $V_4=\{e,(01)(23),(02)(13),(03)(12)\}$ is exactly $\ker(S_4\to\mathrm{Sym}(3\text{ partitions}))$, quotient order $6=|S_3|$, surjective. Permutation representation on the three $2{+}2$ partitions: character $(3,1,3,0,1)=\mathrm{triv}\oplus(2,2)$. So the $(2,2)$ shape doublet is the standard representation of the resolvent $S_3$ on the partitions, $V_4$ its kernel. Galois/monodromy bridge: $x^4-x-1$ (Galois group $S_4$) $\to$ resolvent cubic $y^3+4y-1$, irreducible, discriminant $-283$ (non-square) $\Rightarrow$ Galois group $=S_3=S_4/V_4$. Verdict: the resolvent $S_3$ is a new group ($S_4/V_4$, absent at $n=3$) but not an independent $S_3$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0763 · Spectrum of (n−2)I − A₁** (formula) — The spectrum of $(n-2)I-A_1$ on $(\mathrm{triv},\mathrm{std},\mathrm{shape})$ is $(-(n-2),\,2,\,n)$ — the direction certified at Stage B′; at $n=3$, $s\equiv1$ and $(n-2)I-A_1=2I-J$: the $n=3$ identity is the base member of this theorem. The Stage-B′ certificates are instances of this theorem.
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-1225 · Standing conclusion 3: per-chart-magnitude summary loses a 2-dim (2,2) shape doublet** (corollary) — Any per-chart-magnitude summary (including $\kappa_{2;2,0}$ and the top-order Gauss–Kronecker reading) loses exactly a 2-dimensional $(2,2)$ shape doublet, governed by $S_3=S_4/V_4$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0854 · Standing conclusion 5: shape-governing S3 is the resolvent quotient, not independent** (corollary) — The $S_3$ governing the shape doublet is the role group's resolvent quotient $S_4/V_4$ ($=$ resolvent-cubic monodromy), not an independent third $S_3$; the monodromy-$S_3$ of the cubic self-glue was independent ($S_3\times S_3$) because it acts on root-sheets, not roles.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0623 · Standing conclusion 6: realizable coupling carrier is the role-pair permutation module, all n** (corollary) — The realizable coupling carrier is the role-pair permutation module $\mathrm{Im}(L)\cong M^{(n-2,2)}=\mathbb C[\binom n2\text{ pairs}]=\mathrm{triv}\oplus\mathrm{std}(n-1,1)\oplus S^{(n-2,2)}$, proved for all $n$ (CALC-14). $(C)$ keeps the marginal $\mathrm{triv}\oplus\mathrm{std}$; the loss is the shape $S^{(n-2,2)}$: absent at $n=3$, exceptional quotient $(2,2)$ at $n=4$ (the $V_4$ accident), faithful for $n\ge5$ with margin $2(n-3)$. Loss dimension $=n(n-3)/2$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1226 · Standing conclusion 8: faithfulness of the loss is graded, margin = 2(n-3)** (corollary) — Faithfulness of the loss is graded, not binary: margin (distance of the nearest non-identity element from acting trivially) $=2(n-3)$ for $n\ge5$ — linear growth, each rung strictly more faithful — with a singular dip to $0$ at $n=4$ (the $V_4$ collapse, below the line). Pair-module law confirmed $n=4,\dots,8$.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1232 · Structural law: loss = S^(n-2,2) and dimension formula** (formula) — $n=3$: $(n-2,2)=(1,2)$ is not a valid partition $\to$ no shape; $(C)=(A)$, no loss, $A_c$ is the faithful whole story. $n=4$: $(2,2)$, the exceptional quotient irrep (factors through $S_4/V_4$) $\to$ shape $=$ quotient doublet. $n\ge5$: faithful $\to$ shape $=$ faithful irrep ($(3,2)$ at $n=5$). Loss dimension $=\dim S^{(n-2,2)}=n(n-3)/2$ [confirmed $n=4\to2$, $n=5\to5$], and $1+(n-1)+n(n-3)/2=n(n-1)/2=\dim(\text{2nd jet})$ for all $n$.
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

**U-1236 · T2 realizability RESOLVED (positive): wedge^2=S^(n-2,1,1) realized locally at degree 2 (CALC-21)** (theorem) — The full gauge-normal quadratic algebra on $O$ carries $\bigwedge^2(\mathrm{std})$ (central projector on degree-2 $O$-monomials: $n=4$ rank $3/$target $3$; $n=5$ rank $6/$target $6$). Structural reduction: $\kappa_c=\mathrm{const}\times(\text{Hadamard square of }L(O))$; both $\mathrm{Sym}^2(\mathrm{Im}\,L)$ and $M_{\mathrm{flags}}$ carry $S^{(n-2,1,1)}$ with multiplicity 1, so by Schur this is a single scalar $c$ per $n$; $c\ne0\iff$ realized. Verdict — realized: the $S^{(n-2,1,1)}$-projection of the density's quadratic image has rank $3,6,10=$ full $\dim S^{(n-2,1,1)}$ for $n=4,5,6$. In fact the density's quadratic image is all of $M_{\mathrm{flags}}$ (rank 12, 30, 60), maximally nondegenerate.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1237 · T3 RESOLVED: magnitude and orientation collide mod 2, [S^(n-2,1,1)]=[S^(n-2,2)]+[D^(n)] (CALC-22)** (proposition) — $n=4$: shape $S^{(2,2)}=D^{(3,1)}$; orientation $S^{(2,1,1)}=D^{(4)}+D^{(3,1)}$. $n=5$: shape $S^{(3,2)}=D^{(5)}+D^{(3,2)}$; orientation $S^{(3,1,1)}=2D^{(5)}+D^{(3,2)}$. $n=6$: shape $S^{(4,2)}=D^{(6)}+D^{(5,1)}+D^{(4,2)}$; orientation $S^{(4,1,1)}=2D^{(6)}+D^{(5,1)}+D^{(4,2)}$. $n=7$: shape $S^{(5,2)}=D^{(5,2)}$; orientation $S^{(5,1,1)}=D^{(7)}+D^{(5,2)}$. Pattern (all 4 cases): $[S^{(n-2,1,1)}]=[S^{(n-2,2)}]+[D^{(n)}]$ in the mod-2 Grothendieck group — orientation $=$ shape $+$ one trivial. The collision is generic (all $n$), not a $V_4$ phenomenon; $V_4$ is the $n=4$ special case of the generic collision.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-1248 · THEOREM (shadow law + scalar, all n ≥ 3)** (theorem) — $$\mathrm{shadow}(Q_\nu)=s(g)\cdot[(n-2)I-A_1],\qquad s(g)=\frac{\sum_{|S|=3}T_S}{\binom n3}=\frac{e_3(g^2)}{\binom n3\,e_n(g^2)}.$$ Proof: linearity of the shadow over Lemma 3, then Lemma 4; and $\sum_ST_S=\sum_S\prod_{m\in S}g_m^2/e_n(g^2)=e_3(g^2)/e_n(g^2)$.
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-1260 · Threshold n=2r closed: complete (r,n)-plane theorem, kappa_{r;r,0} realizes S^(n-r,r) for all r≥2, n≥2r (CALC-35)** (theorem) — Threshold closed-form witness: $$\langle\Phi(D),w'\rangle=(-1)^r2^{r-2}\Bigl[\prod_{a\ge1}(c_{q_a}-c_{p_a})\Bigr]\cdot C_r,\qquad C_r=(r-1)(r-4)c_{q_0}-\sum_{a\ge1}(c_{q_a}+c_{p_a}).$$ For $r\ge3$, $C_r$ is a linear form with coefficient $-1$ on every $c_{q_a},c_{p_a}$ ($a=1,\dots,r-1$) $\Rightarrow$ never identically zero $\Rightarrow$ realized. $r=2$ is direct. Theorem (complete $(r,n)$-plane): for all $r\ge2$ and all $n\ge2r$, the order-$r$ pure-coupling channel $\kappa_{r;r,0}$ realizes the depth-$r$ Specht module $S^{(n-r,r)}$. Proof: $n\ge2r+1$ by U-0879 (CALC-34); $n=2r$ by this entry.
Source: `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`

**U-0663 · Triangle decomposition of the general-n coupling channel** (construction) — The triangle decomposition expresses the general-$n$ coupling channel as a $T_S$-weighted sum over vertex-triangles — the combinatorial machinery this lead needs already exists and is certified adjacent (I.3b lineage; RC-1's edge-vector form).
Source: `cella:archive/pre-canon/LEADS.md`

**U-1265 · Triangle weight T_S** (notation) — $$T_S:=1\Big/\prod_{m\notin S}g_m^2\quad\text{for each 3-subset }S\subseteq[n].$$
Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`

**U-1275 · V4 as kernel of S4 action on the three 2+2 partitions** (construction) — $V_4=\{e,(01)(23),(02)(13),(03)(12)\}$ is exactly $\ker(S_4\to\mathrm{Sym}(3\text{ partitions}))$, quotient order $6=|S_3|$, surjective onto $\mathrm{Sym}(3\text{ partitions})$.
Source: `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`

## Open problems & live directions

- **B-021.** Whether the fixed-$g$ coupling form lies exactly in the 3-dimensional isotypic span, or only its orbit average does, is settled in favor of the shadow (orbit-averaged) reading, proved exactly via the triangle decomposition and Johnson-scheme shadow law; the fixed-$g$ exact span-membership claim is refuted at every $n\ge4$ fixture for both weight normalizations, with the residual fully characterized as weight fluctuation. Source: `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_v2.md` · `cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`
- **B-022.** Whether the local role-permutation $S_3$ and the global directive-cubic/monodromy $S_3$ are canonically the same group is settled in the negative: no canonical bijection of index sets, a commuting joint action, and functionally independent invariants rule out the working hypothesis that abstract isomorphism implied canonical identification. Source: `cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex` · `cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md` · `cella:archive/Reference_Material/archive/older_versions/DBP STANDING RESULTS.md`

## Sources

`cella:archive/pre-canon/LEADS.md`
`cella:archive/pre-canon/LEVER_AUDIT.md`
`cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log.md`
`cella:archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp four role calc log v8.md`
`cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/dbp_carrier.py`
`cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/harness.py`
`cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/mutation_check.py`
`cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/rep_utils.py`
`cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/stage0_regression.py`
`cella:archive/Reference_Material/archive/old_program_sources/dbp_involution_evals/stageA_sym_wedge_split.py`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/bprime_battery.py`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/bprime_verdicts.json`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_BPRIME.md`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_DRAFT.md`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/PREREG_v2.md`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/prediction_verdicts.json`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/shadow_law_verify.py`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/SHADOW_LAW_THEOREM.md`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/stageB_battery.py`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/STAGE_BPRIME_REPORT.md`
`cella:archive/Reference_Material/archive/old_program_sources/eng2_fault_semantics/STAGE_B_REPORT.md`
`cella:archive/Reference_Material/archive/old_program_sources/shape_witness/BRIEF_v1_DRAFT.md`
`cella:archive/Reference_Material/archive/old_program_sources/shape_witness/CLAIM_LEDGER.md`
`cella:archive/Reference_Material/archive/old_program_sources/shape_witness/PROOF_CL_F1.md`
`cella:archive/Reference_Material/archive/old_program_sources/shape_witness/WALL_VERDICT.md`
`cella:archive/Reference_Material/archive/older_versions/DBP STANDING RESULTS.md`
`cella:archive/Reference_Material/papers/current/self_glue_monodromy.tex`
`cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
`cella:archive/Reference_Material/reference_state/DBP_RnD_Directions_Updated_With_Citations.md`
`cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
`cella:research/reports/REVIEW_Exact_Role_Channel_Geometry.md`
