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

## Catalogued results & reusable formulas

The complete itemised inventory for this subject — every catalogued result, definition, notation, and reusable formula, semantically consolidated — lives in the **[inventory](../inventory/symmetric-group-carriers.md)** (see also the [master inventory](../INVENTORY.md)). The prose above is the consolidated current-state account; the inventory is the itemised, lookup-oriented companion.

## Open problems & live directions

**Open conjectures & directions (from the inventory):**

- Determine the minimal coupling degree p for mixed bidegree κ_{r;p,q} to reach representation depth r (general threshold open; p≥1 established at depth 2 per CAL — *[open]* · `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- Prove [S^(n−2,1,1)] = [S^(n−2,2)] + [D^(n)] for all n, and identify the extra trivial phantom summand D^(n). — *[open]* · `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md`
- Establish all-n faithfulness of RoleChSpec in characteristic 2 (CL-H10 analog) and other primes, and determine whether S^(n−2,2) stays irreducible mod p, includ — *[open], char-2 gauge/carrier dimension mapped all n; RoleChSpec char-2 faithfulness all-n + modular rep theory open* · `cella:archive/Reference_Material/reference_state/DBP_STANDING_RESULTS_v1.1.md` · `cella:archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md`
- (C1) Pascal-type coefficient recurrence across mixed bidegrees (p,q). — *staked conjecture candidate* · `cella:archive/pre-canon/LEADS.md`
- (C3) Specht-depth threshold — determine which mixed bidegrees see which representation depth. — *staked conjecture candidate* · `cella:archive/pre-canon/LEADS.md`
- (C4) Forced vanishing for low p below a depth threshold. — *staked conjecture candidate* · `cella:archive/pre-canon/LEADS.md`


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
