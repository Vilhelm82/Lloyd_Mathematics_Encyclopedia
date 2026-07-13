# Definite pencils, total reality and physical-root selection

**Teaching overview**

Take $k$ real "charges" $N_1,\dots,N_k$ and a mass parameter $M$, and build the
linear pencil $L(m)=L_0-mZ$ on a $2^k$-dimensional tensor space, with
$L_0=4MI+\sum_iN_iX_i$ and $Z=\sum_iZ_i$ built from Pauli matrices acting
slot-wise (the source material calls this the sign-conjugate
Nie–Parrilo–Sturmfels pencil). Its determinant is a single polynomial
$N_k(m^2)$ in the mass-square variable $u=m^2$, of degree $D_k/2$. The
question this body of work answers is: among that polynomial's roots, which
one is the physically meaningful mass, and in what precise sense is it
singled out? The corpus's own consolidating statement of the whole package —
covering reality, factorization, saturation and selection at once — is
Theorem 7.3 of the unified theorem-spine draft (internal label
"thm:cover"); the account below follows that packaging while keeping the
individual derivations, audits and corrections that built it visible.

The first step is an exact coincidence: the physically natural inequality
$4M>\sum_i|N_i|$ (the "strict chamber") turns out to be *identical* to the
region where $L_0$ is positive definite, via the clean identity
$\lambda_{\min}(L_0)=4M-\sum_i|N_i|$ (the source material's "chamber =
definiteness" lemma, internally "Lemma A"). This single bridge is what lets
the whole apparatus of classical definite-pencil and hyperbolic-polynomial
theory be brought to bear on a problem that starts out looking like
mathematical physics.

The second step exploits the pencil's built-in symmetry. A natural spin-flip
involution ($X_{\mathrm{all}}=\sigma_x^{\otimes k}$, the source material's
"matricial deck avatar") splits $L_0$ and $Z$ into even and odd blocks, and
this block structure turns the determinant into an exact singular-value
factorization: every root of $N_k$ is literally the inverse square of a
singular value of a single off-diagonal matrix $T$. That one identity is the
source of nearly everything downstream — it forces every root to be real,
forces strict positivity on the chamber (singular values squared are
nonnegative, and the chamber excludes zero), identifies root multiplicity
with singular-value multiplicity, and yields a strict sign-alternation law
for the coefficients of $N_k$ that doubles as a cheap falsification check on
any symbolic expansion.

Beyond bare reality, a "sheet" bookkeeping argument sharpens things further.
Writing $\det L(m)$ as a product over sign patterns
$\varepsilon\in\{\pm1\}^k$ of factors $4M-s_\varepsilon(m^2)$, a budget count
(the total root multiplicity in $(0,\infty)$ must equal the polynomial's
degree) forces every sheet with positive sign-imbalance to cross the level
$4M$ exactly once, transversally, and forces every other sheet not to cross
at all — "sheet saturation." Because the crossing count exactly exhausts the
degree, this pins down that the all-plus sheet gives the unique *least*
positive root, the physical root, and that this root is simple
unconditionally, with no extra genericity hypothesis needed. The physical
root itself then has a closed form: it is the inverse square of the largest
generalized eigenvalue of $(Z,L_0)$, equivalently the extremal Rayleigh
quotient $\max_v(v^{\mathsf T}Zv)/(v^{\mathsf T}L_0v)$ — the pencil's first
spectrahedral exit along the oriented mass ray — and implicit
differentiation of its defining equation gives exact sensitivity (condition
number) formulas for how it moves with $M$ and with each charge.

At $k=4$, an extra genericity hypothesis — the squared charges pairwise
distinct — upgrades simplicity to a *global* statement: all five roots are
simple everywhere on the strict chamber, with the four shadow roots
canonically ordered by charge magnitude. An explicit witness at equal
charges, $(M,N)=(2,1,1,1,1)$, shows exactly what happens when that
hypothesis fails: the physical root stays simple while the four shadow roots
collapse into one multiplicity-four root. A companion, fully independent
Morse-theoretic argument proves — for generic charge parameters and every
$k\ge3$ — that the branch points of the associated multiquadratic cover are
simple and pairwise separated in critical value, the generic-simplicity fact
that certifies the $k=4$ case and is conjectured (though not yet proved) to
extend beyond it.

Finally, an explicit audit weighs this whole package against classical
theory. The verdict: total reality, positivity, spectral multiplicity, and
first-exit/least-root selection are all faithfully *translated* by
equivariant definite-pencil and spectrahedral theory — not new abstract
mathematics — while the physical choice of chamber and oriented ray, and its
coupling to a horizon/thermodynamic or BPS-wall interpretation, survive as
the candidate-native residue that the audit could not absorb, an identified
but still-open theorem target (branch B-040 below). Extending the whole
selection package from this static (non-rotating) pencil to the rotating,
indefinite-pencil case remains explicitly open (branch B-036).

## Entries

### E-0138 · Closed-form physical-root selection via the largest generalized eigenvalue
**Corpus alias.** called "first spectrahedral exit", "selection formula" in source material
**In plain terms.** The physical root is not just characterized indirectly (as "the least root") — it has an explicit closed-form recipe: it is the inverse square of the largest generalized eigenvalue of the charge operator against the mass operator, equivalently the point where the pencil first exits positive-semidefiniteness as the mass parameter increases along its ray.
**Precise statement.** $$U_{\mathrm{phys}} = \lambda_{\max}\bigl(L_0^{-1/2}ZL_0^{-1/2}\bigr)^{-2} = \|T\|_{\mathrm{op}}^{-2},$$ the inverse square of the largest generalized eigenvalue of $Zv=\lambda L_0v$ — the first spectrahedral exit of the pencil along the oriented mass ray — characterized variationally as the Rayleigh-quotient extremum $\bigl[\max_{v\neq0}(v^{\mathsf T}Zv)/(v^{\mathsf T}L_0v)\bigr]^{-2}$.
**Status.** proved
**Evidence.** `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md` · `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data (nomenclature ID N-047 recorded; row not yet populated).
**Connections.** B-040

### E-0136 · Coincidence of the strict physical chamber with positive-definiteness of the pencil
**Corpus alias.** called "chamber = definiteness", "Lemma A" in source material
**In plain terms.** The physically natural condition on the mass and charges — that four times the mass exceeds the sum of the charge magnitudes — turns out to say exactly the same thing as a purely spectral condition: that the pencil's mass-independent block is positive definite. The two descriptions of the "allowed" region are not just related, they coincide exactly.
**Precise statement.** For the Pauli-tensor pencil $L(m)=L_0-mZ$ of the axial $k$-charge mass norm ($L_0=4MI+\sum_iN_iX_i$, $Z=\sum_iZ_i$, on a $2^k$-dimensional space), the strict physical chamber $\{4M>\sum_i|N_i|\}$ coincides exactly with the positive-definiteness region of $L_0$, via $\lambda_{\min}(L_0)=4M-\sum_i|N_i|$.
**Status.** proved
**Evidence.** `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md` · `cella:docs/files/LOG_ENTRY_DRAFT_R5_total_reality.md` · `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data (nomenclature ID N-031 recorded; row not yet populated).
**Connections.** (none recorded)

### E-0139 · Global root simplicity and canonical shadow ordering at $k=4$
**Corpus alias.** called "global simplicity", "shadow ordering" in source material
**In plain terms.** Under one extra assumption — that no two charges have the same square — the four-charge case has a very clean global picture: not just the physical root but *all five* roots stay simple everywhere in the allowed region, and the four non-physical ("shadow") roots line up in a fixed order determined purely by which charge is largest.
**Precise statement.** Under the single hypothesis that the $N_i^2$ are pairwise distinct, all five roots of $N_4$ are simple at every point of the strict physical chamber, and the four shadow roots are canonically ordered by charge magnitude (larger charge, later root).
**Status.** proved
**Evidence.** `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md` · `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data.
**Connections.** (none recorded)

### E-0137 · Parity-block singular-value factorization of the Pauli-tensor pencil
**Corpus alias.** called "parity-block SVD factorization", "coefficient alternation" in source material
**In plain terms.** The pencil's built-in spin-flip symmetry splits it into an even block and an odd block; expressed that way, the determinant polynomial becomes an exact product over the singular values of a single matrix built from the odd block — so every root of the polynomial is directly readable off that matrix's singular values, and the polynomial's coefficients are forced to alternate in sign.
**Precise statement.** Under the involution $X_{\mathrm{all}}=\sigma_x^{\otimes k}$ the pencil block-decomposes as $L_0=\operatorname{diag}(A,B)$, $Z=\begin{pmatrix}0&C\\C^{\mathsf T}&0\end{pmatrix}$ with $A,B$ positive definite, giving the exact singular-value factorization $$N_k(u)=\det(L_0)\prod_j\bigl(1-u\,\sigma_j(T)^2\bigr),\qquad T=A^{-1/2}CB^{-1/2};$$ the mass-square roots are the inverse-squared singular values of $T$ and the coefficients strictly alternate in sign.
**Status.** proved
**Evidence.** `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md` · `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md` · `cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data (nomenclature ID N-084 recorded; row not yet populated).
**Connections.** (none recorded)

### E-0140 · Total reality, sheet saturation, and the physical root as unique least root
**Corpus alias.** called "total reality", "sheet saturation", "physical-root rigidity" in source material
**In plain terms.** Not only is every root of the determinant polynomial real and strictly positive on the allowed region, but a precise bookkeeping of "which sign-pattern crosses which level, and how many times" shows that exactly one crossing happens per relevant sign pattern, and the physical, all-positive sign pattern is always the one that crosses first (at the smallest mass-square value) — making the physical root the least root, and simple, with no extra assumptions.
**Precise statement.** On the strict chamber every root of $N_k(u)=\det(L(m))$, $u=m^2$, is real and strictly positive; every positive-imbalance signed sheet crosses the level $4M$ exactly once and transversely while no other sheet crosses (sheet saturation), so the physical root is the unique least root and is simple unconditionally.
**Status.** proved
**Evidence.** `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md` · `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md` · `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`
**Relationship to classical.** not mapped to a nomenclature row in the supplied data (nomenclature ID N-114 recorded; row not yet populated).
**Connections.** (none recorded)

## Further established results

No further-results entries were included in this subject's bundle.

## Catalogued results & reusable formulas

The complete itemised inventory for this subject — every catalogued result, definition, notation, and reusable formula, semantically consolidated — lives in the **[inventory](../inventory/spectral-selection-pencils.md)** (see also the [master inventory](../INVENTORY.md)). The prose above is the consolidated current-state account; the inventory is the itemised, lookup-oriented companion.

## Open problems & live directions

**Open conjectures & directions (from the inventory):**

- All (not just generic) mass-square roots are real and strictly positive in the strict physical chamber, with N_k(0) = det L_0 > 0 — *CONFIRMED [v0.3] — STRENGTHENED: all roots (not just generic) real and STRICTLY POSITIVE; `N_k(0) = det L_0 > 0`* · `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`
- Separate and classify horizon-swap, simultaneous entropy-sign reversal, and charge-sign actions on the pencil (the matricial avatar supplies the arena: spin-fli — *OPEN* · `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`
- THM-005a: definite pencil over the strict chamber implies real axial fiber; parity involution implies positive quotient fiber; first-exit eigenvalue formula — *TRANSLATED / PROVED in this realization. Native count: NO.* · `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`


- **B-036.** Whether to extend the static (non-rotating) tower to rotation via algebraic structure first or via the physical-selection problem was resolved in favor of the algebraic route — the Kummer-rank-jump and three-channel closure theorems are both now proved — leaving the rotating physical/spectral selection problem, where the definite-pencil machinery of the static case fails on an indefinite pencil, explicitly deferred as high-risk and still live; resolving it would give a rotating analogue of the total-reality/selection package developed here, the last missing physical layer of the rotating tower. Sources: `cella:docs/files/GALOIS_K_ELLIPSE_STRATEGIC_DIRECTION_MEMO_2026-07-10.md` · `cella:docs/files/ROTATING_KUMMER_RANK_JUMP_LEMMA_REPORT_2026-07-10.md`
- **B-040.** Whether the total-reality/selection theorem is native mathematics or is absorbed by classical hyperbolic-polynomial/spectrahedral theory was audited: reality, positivity, multiplicity, and least-root selection are translated (absorbed) by equivariant definite-pencil theory, leaving only the physical chamber/ray selection and its thermodynamic coupling as a candidate-native residue — a sharper statement of exactly which selection content is new remains an identified but open theorem target. Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

## Sources

`cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
`cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`
`cella:docs/files/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
`cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`
`cella:docs/files/GALOIS_K_ELLIPSE_STRATEGIC_DIRECTION_MEMO_2026-07-10.md`
`cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`
`cella:docs/files/LOG_ENTRY_DRAFT_R5_total_reality.md`
`cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
`cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`
`cella:docs/files/RESEARCH_LOG.md`
`cella:docs/files/ROTATING_KUMMER_RANK_JUMP_LEMMA_REPORT_2026-07-10.md`
