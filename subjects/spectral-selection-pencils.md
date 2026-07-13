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

## Newly catalogued results

### Theorems, propositions, corollaries, lemmas, consequences

**U-0882 · Alternation law reproduces leading-coefficient sign** — the sign-alternation law $(-1)^rc_r>0$ on the strict chamber reproduces the leading-coefficient sign directly: at $k=4$, $n=5$ gives $c_5<0$, matching $-2^{24}M^6$.
Tag: "[v1.4]"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1594 · Boundary unramification** — the trace $\sigma=\sum_iw_i$ is unramified above $u=\infty$, at every radical branch place $u=-a_i$, and at every balanced-infinity place for even $k$, so every critical point is finite and lies away from $w_i=0$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1599 · chamber equals definiteness (lem:definite)** — $L_0\succ0 \iff (M,N)\in\Cham$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1605 · Consequences of sheet-saturation (§6.2)** — "one root per unbalanced sign-pair" becomes a theorem; no signed sheet is tangent at its crossing; the critical-sheet condition $\sum_i\varepsilon_i/w_i=0$ cannot produce an axial discriminant point inside the strict chamber; every chamber multiple root is a collision of distinct positive-imbalance sheets.
Tag: "several strong consequences of sheet-saturation"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1615 · Degeneracy criterion** — a critical point of $\sigma$ is degenerate exactly when $C_1=C_3=0$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1625 · Dominance, generic finiteness, and ramification degree of $C\to B$** — the critical locus $C\to B$ is dominant and generically finite, with every generic fibre carrying finite ramification degree $2^{k-1}(k-3)+2\delta_k$, all lying in the finite critical locus.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1783 · Finding 2 — spectrahedral first-exit is canonically distinguished** — corrects the overstatement "hyperbolicity theory has no distinguished root": given a definite base point and an oriented ray, spectrahedral theory canonically distinguishes the first boundary exit $m_{\mathrm{first}}=1/\lambda_{\max}(S)=m_{\mathrm{phys}}$, so equivariant definite-pencil theory absorbs total reality, positivity, spectral multiplicity, and first-exit/least-root selection itself.
Tag: "honest, strengthened by the audit"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1635 · First-exit / spectrahedral selection formula (R4)** — once a definite base point and oriented ray are fixed, spectrahedral theory gives the first boundary exit $m_{\mathrm{first}}=\sup\{m\ge0:L_0-mZ\succeq0\}=1/\lambda_{\max}\bigl(L_0^{-1/2}ZL_0^{-1/2}\bigr)=\sqrt{u_{\mathrm{phys}}}$.
Tag: "the sentence \"hyperbolicity theory has no distinguished root\" is too strong; corrected result"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1638 · four-channel global simplicity** — for $k=4$, if the $N_i^2$ are pairwise distinct then all five roots are simple at every strict-chamber point, the physical root first, larger $|N_i|$ giving the later shadow root.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1651 · Irreducibility and dimension of $C$** — the critical hypersurface $C_1=0$ is irreducible on the torus (solving for $1/w_k$ via the rest), hence isomorphic to an open subset of $\mathbb A^1_u\times\mathbb G_m^{k-1}$ and irreducible of dimension $k$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1063 · Isolation upgrade: physical sheet free of both discriminant mechanisms** — on the real physical chamber $\sum_i1/w_i>0$ strictly, so the physical sheet contains no critical point; combined with collision-freeness, the physical sheet is free of both discriminant mechanisms.
Tag: "ESTABLISHED (prose) [v1.3]"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1652 · $k=4$ canonical shadow-root ordering (§6.6)** — if $|N_i|>|N_j|$ then $w_i(u)>w_j(u)$ for all $u\ge0$, so the $i$-minus sheet crosses later: larger charge magnitude gives the larger shadow root.
Tag: "canonical ordering, part of §6.6"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1662 · Lemma A — chamber equals definiteness locus** — $\lambda_{\min}(L_0)=4M-\sum_i|N_i|$, hence $L_0\succ0\iff 4M>\sum_i|N_i|$ and $L_0\succeq0\iff 4M\ge\sum_i|N_i|$: an exact bridge between the strict BPS chamber and the definiteness region.
Tag: "PASS exactly"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1785 · Lemma A — strict chamber is the definiteness locus** — the same identity $\lambda_{\min}(L_0)=4M-\sum_i|N_i|$, proved via $\operatorname{spec}A(0,0)=\{\sum_i\varepsilon_iN_i\}$, maximized at $\sum_i|N_i|$.
Tag: "Audit 4.3: PASS exactly"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1664 · Lemma B — definite symmetric pencils** — with $S=L_0^{-1/2}ZL_0^{-1/2}$, $\det(L_0-mZ)=\det(L_0)\prod_j(1-m\mu_j)$ with $\mu_j$ real; rank, degree, reality, multiplicity and inertia all follow, and congruence preserves rank and inertia.
Tag: "PASS exactly"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1786 · Lemma B — definite symmetric pencils are real-rooted along lines** — classical: for $L_0\succ0$, $Z$ symmetric, $q(t)=\det(L_0-tZ)=\det(L_0)\prod_j(1-t\mu_j)$, $\deg q=\operatorname{rank}Z$, all roots real, root multiplicity equals eigenvalue multiplicity, inertia given by Sylvester's law.
Tag: "Audit 4.4: PASS exactly; classical"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1787 · $M>0$ automatic on $\Cham$** — on $\Cham$, $M>0$ follows automatically from $4M>\sum|N_i|\ge0$, without needing (H1).
Tag: "[v2, audit 4.8.2]"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1675 · Nondegeneracy on $B_1$** — the degenerate locus $D=\{C_1=C_3=0\}$ is a proper closed subset of the irreducible $C$, so removing its image leaves a nonempty open $B_1$ on which every critical point is a nondegenerate fold.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1676 · Nonvanishing of the covector (6.3)** — the differential $dh=\tfrac12\sum_i(1/w_i-1/z_i)\,da_i$ never vanishes on the off-diagonal pair scheme, since $w_i=z_i$ for all $i$ would force $u=v$ and $P=Q$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1814 · NPS determinantal representation and spectrahedron** — $p_k(x,y)=\det L_k(x,y)$, with spectrahedron $E_k=\{(x,y):L_k(x,y)\succeq0\}$ (imported from Nie–Parrilo–Sturmfels).
Tag: "imported (Nie-Parrilo-Sturmfels)"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1137 · Odd-$k$ wall identity** — $\prod(\text{branches})=4^{2k}\prod_{2^k\,\text{walls}}(M\pm Q_1\pm\cdots\pm Q_k)/\mathrm{lc}$, with a constant denominator at odd $k$ (e.g. $1215^2$ at $k=5$) versus $M^6$ at $k=4$.
Tag: "certified at k=5"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1765 · Open: separate horizon swap / entropy-sign / charge-sign actions** — separating horizon swap, simultaneous entropy-sign reversal, and charge-sign actions remains open; the matricial deck avatar supplies the concrete arena (spin-flip versus slot-wise sign actions on the pencil).
Tag: "OPEN"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1685 · Parity-block/singular-value factorization consequences (§6.1)** — every root is $u_j=\sigma_j(T)^{-2}$; root multiplicity equals singular-value multiplicity; the degree $D_k/2$ equals $\operatorname{rank}C$; strict positivity is immediate.
Tag: "consequences of the parity-block factorization; cleanest spectral form of R5"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1788 · Pencil attribution — sign-conjugate NPS pencil** — the pencil used is orthogonally equivalent to the Nie–Parrilo–Sturmfels sign convention (a simultaneous slot-wise Pauli sign flip is an orthogonal conjugation), so it has the same determinant and positive-semidefinite region; all spectral statements are convention-independent.
Tag: "[v2, R1]"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1686 · physical analytic section** — the map $(M,N)\mapsto U_{\mathrm{phys}}(M,N)$ is real-analytic on the strict chamber and single-valued under continuation around any loop contained in it.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1767 · Physical root existence and uniqueness on the axis** — $f(m)=\sum_i\sqrt{m^2+N_i^2}$ equals $\sum_i|N_i|$ at $m=0$ and is strictly increasing for $m>0$, so a physical root exists exactly when $4M\ge\sum_i|N_i|$ and is unique for $m\ge0$.
Tag: (none recorded)
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1687 · Physical root is the unique least root (§6.3)** — at any shadow crossing, $g(u)=4M+2\sum_{i\in I_-}w_i(u)>4M=g(u_{\mathrm{phys}})$, and since $g$ is strictly increasing, every shadow root exceeds $u_{\mathrm{phys}}$: the physical root is the unique least root at every strict-chamber point.
Tag: "substantially stronger than simplicity; should be added to Theorem R5 or as its first corollary"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-0845 · Physical strict chamber as distinguished real section** — the physical strict chamber is unramified and selects the least positive real root; it should be treated as a distinguished real section of the global cover, not as evidence that global monodromy is small.
Tag: (none recorded)
Source: `cella:docs/files/GALOIS_K_ELLIPSE_STRATEGIC_DIRECTION_MEMO_2026-07-10.md`

**U-1768 · Physical-sheet isolation theorem** — two sign branches share a root only where $\sum_i(\varepsilon_i-\varepsilon_i')w_i=0$, which against the all-plus branch is a sum of strictly positive terms and so never zero: the physical sheet participates in no collision, for every $k$, everywhere on the real domain.
Tag: "ESTABLISHED, prose proof"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1769 · PRED-003** — all generic mass-square roots are real/nonnegative in the strict physical chamber.
Tag: "CONFIRMED [v0.3] — STRENGTHENED: all roots (not just generic) real and STRICTLY POSITIVE; $N_k(0)=\det L_0>0$"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1689 · PRED-003 status strengthening** — status moves OPEN → CONFIRMED, strengthening "nonnegative" to "strictly positive."
Tag: "OPEN → CONFIRMED"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1692 · Proper closed non-separation locus and construction of $B_{GS}$** — the critical-value difference $h$ is not identically zero on any component of the pair scheme, so its zero locus is codimension one and its image in $B_1$ proper closed; removing it leaves a nonempty open $B_{GS}$ on which distinct critical points never share a critical value.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1791 · R5a — Definite-pencil theorem (chamber, reality, degree, inertia)** — $L_0\succ0$ exactly on $\Cham$; $q(m)=\det(L_0-mZ)=N_k(m^2)$ has degree $\operatorname{rank}Z=D_k$, nonzero leading coefficient, and every root real; inertia gives exactly $D_k/2$ positive $m$-roots with multiplicity.
Tag: "Audit 4.5: PASS"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1793 · R5b(2) — root multiplicity equals singular-value multiplicity.**
Tag: "Audit 6.1, 6.5; counter-audited"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1794 · R5b(3) — strict coefficient-sign alternation** — writing $N_k(u)=\sum_rc_ru^r$, $(-1)^rc_r>0$ for every $r$, proved by a block-Schur factorization $\det(L_0-mZ)=\det(L_0)\det(I-uT^{\mathsf T}T)$ with $u=m^2$; a free exact falsification gate for symbolic expansions of $N_k$.
Tag: "Audit 6.1, 6.5; counter-audited"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1795 · R5c-0 — Sheet saturation** — on $\Cham$, every positive-imbalance sheet crosses the level $4M$ exactly once, transversally, and no other sheet crosses at all; hence every chamber multiple root is a collision among positive-imbalance sheets and the critical-sheet tangency mechanism never occurs inside the chamber.
Tag: "Audit 6.2; counter-audited"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1796 · R5c-1 — Unique least root** — $u_{\mathrm{phys}}$ is the unique least root of $N_k$ at every point of $\Cham$, and is simple without either (H1) or (H2).
Tag: "Audit 6.3"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1798 · R5d(2) — shadow-root ordering by charge magnitude** — $|N_i|>|N_j|\Rightarrow u_{\mathrm{shadow}}(i)>u_{\mathrm{shadow}}(j)$, proved from $w_i(u)>w_j(u)$ pointwise via the single-crossing property.
Tag: "Audit 6.6; counter-audited"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1799 · R5e — Generic simplicity for all $k$ (corrected wording)** — generic irreducibility of $N_k$ over $F$ forces separability, so $\operatorname{Disc}_uN_k$ is a nonzero polynomial whose real zero set meets $\Cham$ in a proper closed subset outside which every root is simple; this proves the discriminant is nonzero, not irreducibility/$S_5$ at every real chamber point, which needs per-point certification.
Tag: "audit 4.8.3, guardrail-grade"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1699 · Relative critical scheme $R\to B_1$ is finite étale** — finiteness follows from closed quasi-finiteness inside the proper family, étaleness from $C_3\neq0$ via the implicit function theorem.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1801 · Remark B — closed-chamber limit (qualified)** — on the closed chamber $M>0$, real-rootedness and nonnegativity pass to the boundary $4M=\sum|N_i|$ at fixed degree, and the physical branch reaches $u=0$; it is the unique signed sheet there unless some charge is zero, in which case extra shadow sheets can meet the same point; the degenerate origin $(0,0)$ is excluded.
Tag: "[v2, R5-corr]; Remark-grade"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1802 · Remark C′ — root count, now a theorem** — "one root per positive-imbalance sheet" is R5c-0 verbatim, and with multiplicity it is R5a(3) by inertia; the equal-charge witness shows why "with multiplicity" is needed.
Tag: "[v2, R6]"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1803 · Remark D — arithmetic specializations (corrected)** — every strict-chamber specialization of $N_4$ has five positive real roots with multiplicity; only specializations additionally certified irreducible with Galois group $S_5$ give a totally real quintic field, since generic $S_5$ does not transfer to every chamber point (Hilbert irreducibility is almost-all).
Tag: "[v2, R2]"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1804 · Remark E — what strictness buys** — unchanged from v1: definiteness of $L_0$, $N_k(0)>0$, $u_{\mathrm{phys}}>0$; the boundary costs exactly strictness.
Tag: "Unchanged from v1"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1204 · Rigid-convexity consequence on the strict chamber** — in the strict chamber the origin lies inside the $k$-ellipse and the axis passes through its interior, so the determinantal polynomial restricted to that line is real-rooted.
Tag: (none recorded)
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1771 · S5 theorem (four-charge mass fiber)** — verified at three points, including $(2,3)$ at $p=53/23/31$: totally real, physical root verified.
Tag: "verified"
Source: `cella:docs/files/RESEARCH_LOG.md`

**U-1714 · Setup and physical root (§4.1)** — with $g(u)=\sum_i\sqrt{u+N_i^2}$ continuous and strictly increasing on $u\ge0$, $g(0)<4M$ and $g(u)\to\infty$ give exactly one $u_{\mathrm{phys}}>0$ with $g(u_{\mathrm{phys}})=4M$, valid even with zero or repeated charges.
Tag: "PASS"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1720 · spectral chamber and physical selection (thm:cover)** — the full R5 package as a single theorem: the rank/factorization of $N_k(U)$ via $T$'s singular values, total positivity and reality, single transverse crossings, the physical root as unique least root with its Rayleigh-quotient closed form, and strict coefficient-sign alternation, for every real $(M,N)\in\Cham$.
Tag: "Established"
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1805 · Spectral fact for $A(x,y)$ and $\det L(m,0)$** — commuting slots give $\operatorname{spec}A(x,y)=\{s_\varepsilon:\varepsilon\in\{\pm1\}^k\}$ and $\det L(m,0)=\Phi_k(m,M)=N_k(m^2)$ identically.
Tag: "audit 4.2 PASS"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1725 · Strict coefficient-sign alternation (§6.5)** — from the singular-value factorization, $(-1)^rc_r>0$ throughout the strict chamber: a cheap exact falsification check and a new family of coefficient inequalities.
Tag: "new family of coefficient inequalities"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1734 · Theorem R5(i) and (ii)** — the spectrum of $Z$ is $\{\sum_i\varepsilon_i\}$, with zero eigenspace of dimension $\binom{k}{k/2}$ for even $k$ (zero for odd $k$), giving $\operatorname{rank}Z=D_k$; the deck/spin-flip conjugation proves evenness independently.
Tag: "PASS"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1735 · Theorem R5(iii) — strict positivity of every $u$-root** — any complex square root $m_0$ of a root $u_0$ of $N_k$ satisfies $q(m_0)=0$, forced real by real-rootedness of $q$, so $u_0\ge0$; $N_k(0)=\det L_0>0$ excludes zero, so every $u$-root is strictly positive.
Tag: "PASS"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1736 · Theorem R5(iv) — unconditional physical-root simplicity** — at $u_{\mathrm{phys}}$ every radical is strictly positive (even with $N_i=0$) and every shadow factor differs from the all-plus factor by a strictly positive sum, so the all-plus factor's derivative $-\tfrac12\sum_i1/w_i(u_{\mathrm{phys}})<0$ gives multiplicity one without (H1) or (H2).
Tag: "PASS"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1737 · Theorem R5(v) — generic simplicity** — generic irreducibility of $N_k$ in characteristic zero gives generic separability and a nonzero generic discriminant; off its proper real-algebraic zero locus, all roots are simple.
Tag: "PASS in substance; rewrite required"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-0859 · THM-005** — hyperbolicity plus a physical chamber forces total reality of the restricted cover.
Tag: "SUPERSEDED [v0.3] — split into THM-005a / THM-005b per audit"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1777 · THM-005a** — a definite symmetric pencil over the strict chamber gives a real axial fiber; an anti-commuting parity involution gives a positive quotient fiber and a first-exit eigenvalue selection formula.
Tag: "PROVED in the axial k-ellipse realization (E-012). Native count: NO"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1738 · THM-005a (recommended ledger split)** — the same statement as U-1777, filed as translated/proved in the axial $k$-ellipse realization; native count no.
Tag: "TRANSLATED / PROVED in the axial k-ellipse realization; Native count: NO"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1807 · THM-005a classification — translated/proved** — restates THM-005a's classification: translated/proved in this realization; native count no.
Tag: "TRANSLATED / PROVED in this realization. Native count: NO."
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-0860 · THM-005b** — the physically selected branch is identified with the first spectrahedral exit and with the distinguished BPS wall component, compatibly with cover covariants and wall data.
Tag: "PROVED in the founding realization; abstract candidate-language form LEAD. Native count: not yet"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1739 · THM-005b (recommended ledger split)** — the same statement as U-0860, filed as a candidate-native bridge, proved in the founding realization, with the abstract form still LEAD.
Tag: "CANDIDATE-NATIVE BRIDGE; PROVED in the founding realization; Native count: NOT YET"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1808 · THM-005b classification — candidate-native bridge** — restates THM-005b's classification: candidate-native bridge, proved in the founding realization, abstract form remains LEAD, native count not yet.
Tag: "CANDIDATE-NATIVE BRIDGE; PROVED in the founding realization; Native count: NOT YET."
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1740 · totally real arithmetic, correctly scoped** — every strict-chamber specialization has five positive real roots with multiplicity; any rational/algebraic specialization separately certified irreducible with Galois group $S_5$ defines a totally real $S_5$ quintic field.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1778 · Totally real $S_5$ quintic arithmetic conditioned on per-point certification** — the same conditional totally-real-field statement, with the caveat that generic $S_5$ does not transfer pointwise (Hilbert irreducibility is almost-all).
Tag: "[v1.4, corrected wording per audit R2]"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1741 · Transfer of (GS) to charge parameters $N_i$** — on $N_i\neq0$, $(N_1,\dots,N_k)\mapsto(a_1,\dots,a_k)$ is finite étale, so the generic-simplicity property (GS) transfers to a nonempty Zariski-open subset of charge-parameter space for every $k\ge3$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1779 · Two discriminant mechanisms** — sheet collision ($s_\varepsilon=s_{\varepsilon'}$, a vanishing signed sub-balance) versus a critical sheet (a double root within one signed sheet, $\sum_i\varepsilon_i/w_i=0$).
Tag: "[v1.3] audit §6"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1742 · two-realization quotient–selection separation (thm:separation)** — in the local chart realization the reduced invariant does not by itself determine a channel representative when $\ker\Sigma_r\neq0$; in the global cover realization $N_k(U)$ gives an unordered root multiset with no intrinsic physical label — on the strict chamber the oriented definite pencil supplies the selection as its first positive boundary exit; neither selection is part of the bare invariant quotient.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1751 · Zero-charge boundary qualification of Remark B (R5)** — on the closed chamber $M>0$, real-rootedness and nonnegativity pass to the boundary; the physical branch reaches $u=0$ as the unique signed sheet there when all charges are nonzero, but zero-charge channels permit extra shadow sheets to meet the same point.
Tag: "suggested replacement (correction of Remark B)"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

### Definitions and notation

**U-1754 · $C$** — distinguished real or hyperbolic chamber; in the founding family $C$ is representable, identically the definiteness/hyperbolicity region of the pencil, so as a reality-datum it is not extra data.
Tag: "EVIDENCE"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1606 · Core variables $a_i,w_i,\sigma$** — $a_i=N_i^2$, $w_i^2=u+a_i$, $\sigma=w_1+\cdots+w_k$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1609 · Critical-value difference $h$** — $h=c_P-c_Q=\sum_iw_i-\sum_iz_i$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1784 · Hypotheses (H1), (H2)** — (H1) $N_i\neq0$; (H2) $N_i^2\neq N_j^2$; invoked only where flagged.
Tag: (none recorded)
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1671 · Multiquadratic curve $X_a$** — the smooth projective curve with function field $\mathbb C(u)\bigl(\sqrt{u+a_1},\ldots,\sqrt{u+a_k}\bigr)$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-0452 · NS-007 Subobject/degeneration** — wall restriction and branch collision (sheet-collision sub-balances plus the critical-sheet condition), channel shutoff; chamber restriction shows the critical-sheet mechanism is absent from strict-chamber axial crossings, so chamber multiplicity is collision-only.
Tag: "LEAD"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1683 · Parameter space $B$** — the open locus where $a_i\neq0$, $a_i\neq a_j$ ($i\neq j$), and, for even $k$, every balanced-infinity coefficient $\sum_i\eta_ia_i$ is nonzero.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1789 · Physical root $u_{\mathrm{phys}}$ (monotone-selection definition)** — the unique solution of $g(u):=s_{(+,\ldots,+)}(u)=4M$ on $u\ge0$, by strict monotonicity of $g$.
Tag: "audit 4.1 PASS"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1790 · Pointwise setup notation ($w_i$, $s_\varepsilon$, $a_\varepsilon$, $\Phi_k$, $D_k$)** — $w_i(u)=\sqrt{u+N_i^2}$, $s_\varepsilon(u)=\sum_i\varepsilon_iw_i(u)$, imbalance $a_\varepsilon=\sum_i\varepsilon_i$, $\Phi_k(m,M)=\prod_\varepsilon(4M-s_\varepsilon(m^2))=N_k(m^2)$, with $D_k=2^k$ ($k$ odd) or $2^k-\binom{k}{k/2}$ ($k$ even) and $\deg_uN_k=D_k/2$.
Tag: (none recorded)
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-0851 · REM-001** — distinguished physical branch inside a finite algebraic cover; narrowed to: chamber plus oriented ray select the branch spectrally (first exit), leaving the physical interpretation of that selection — which ray, why, and what it means — as the remaining lost datum.
Tag: "EVIDENCE — narrowed, not dissolved"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1800 · Remark A — matricial deck avatar (parity grading of the spectral problem)** — $X_{\mathrm{all}}=\sigma_x^{\otimes k}$ realizes $\tau:m\to-m$ by conjugation, with $L_0$ its even part and $mZ$ its odd part; the deck involution is the parity grading of the spectral problem, and the mass fiber is the singular-value spectrum of the odd block in the even metric.
Tag: "now load-bearing"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1772 · $s_{\mathrm{phys}}$** — the physical branch/section-selection rule; in the founding family the rule is spectral (first exit/least root), leaving only the rule's physical meaning non-representable.
Tag: "LEAD"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1716 · Sign-conjugate NPS pencil (R1 repair)** — the pencil used is orthogonally equivalent to the sign convention displayed by Nie–Parrilo–Sturmfels, hence has the same determinant and spectrahedral region.
Tag: "suggested replacement text; attribution repair"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1806 · Strict physical chamber $\Cham$** — $\Cham=\{4M>\sum_i|N_i|\}$.
Tag: (none recorded)
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1744 · Universal finite critical locus $C$** — the hypersurface $C=\{C_1=0\}\subset Y$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### Formulas, constructions, examples, worked results

**U-1780 · (B-2) Leading-coefficient law** — $\mathrm{lc}(N_k)\neq0$ whenever $M\neq0$; used in R5e and Remark C′.
Tag: "ESTABLISHED"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1581 · Absorption classification box (R4)** — absorbed by equivariant definite-pencil theory: bare total reality, positivity after the even quotient, multiplicity as spectral multiplicity, first-exit/least-root selection; not supplied by that theory alone: why this chamber/ray is physically selected, the horizon/thermodynamic meaning of the selected branch, the BPS meaning of the norm-wall component, coupling to the wider cover/covariant/reconstruction package.
Tag: "honest absorption conclusion"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-0888 · Axial mass-norm degree $\deg_uN_k$** — $2^{k-1}$ for $k$ odd, $2^{k-1}-\tfrac12\binom{k}{k/2}$ for $k$ even.
Tag: (none recorded)
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-0917 · Collision classification and certified strata** — sheet-collision components of the discriminant are signed sub-balance varieties $\sum_{i\in D}\sigma_iw_i=0$; on the real chamber these reduce to focal coincidences $N_i^2=N_j^2$, with certified factorizations (all-equal charges give pattern $(1,4)$; one equal pair gives $(1,2)$ plus an irreducible cubic); complex sub-balance loci are the braid generators for the monodromy campaign; the degeneration lattice is the partition lattice of the focus set, with the physical sheet always outside it.
Tag: "strata ESTABLISHED by run; v1.3 SCOPE CORRECTION"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1610 · Critical-value gradient in parameter coordinates** — $\partial c_P/\partial a_i=1/(2w_i(P))$, the separation mechanism.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1614 · Definition of $\delta_k$ by parity** — $\delta_k=2^{k-1}$ for $k$ odd, $2^{k-1}-\tfrac12\binom{k}{k/2}$ for $k$ even.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-0944 · Degree table $k=1..6$** — planar/$m$-degree $D_k$ and $u=m^2$ norm degree tabulated for $k=1,\ldots,6$ ($2,2,8,10,32,44$ and $1,1,4,5,16,22$ respectively); $k\le4$ imported and established, $k=5,6$ established for the norm and generic minimal/physical degree, with specialized instances open.
Tag: "IMPORTED + ESTABLISHED / ESTABLISHED"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1621 · Differential of $h$** — $dh=\tfrac12\sum_i(1/w_i-1/z_i)\,da_i$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1622 · Differential of the critical value** — $dc_P=\tfrac12\sum_i\,da_i/w_i(P)$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1781 · Distinct-charge witness $(3,1,2,3,4)$** — $4M=12>10=\sum|N_i|$, (H1)/(H2) both hold; a floating-point pre-read shows five separated positive roots, with the exact Sturm/rational-interval certificate queued.
Tag: "floating-point pre-read (not yet exact-certified)"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-0964 · E-007** — LMI/rigid convexity may imply total reality in the physical chamber.
Tag: "SUPERSEDED [v0.3] → E-012"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-0966 · E-009** — the physical (all-plus) sheet is free of both discriminant mechanisms: collision-free, and $\sum_i1/w_i>0$ strictly on the chamber.
Tag: "PROVED (prose)"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1756 · E-012** — the R5 package: strict chamber = definiteness region of the axial pencil exactly; every mass-square root real and strictly positive; deck involution = parity grading with $N_k(u)=\det(L_0)\prod_j(1-u\sigma_j(T)^2)$; physical root = unique least root with exact selection $u_{\mathrm{phys}}=\lambda_{\max}(S)^{-2}=\|T\|^{-2}$; strict coefficient alternation; sensitivity/condition-number formulas.
Tag: "PROVED"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1757 · E-013** — sheet saturation: every positive-imbalance sheet crosses exactly once transversally, no other sheet crosses, every strict-chamber multiple root is an inter-sheet collision; at $k=4$, global simplicity under (H2) alone plus canonical shadow ordering by charge magnitude; exact $(1,4)$ degeneracy certificate $N_4=2^{30}(3-u)(15-u)^4$ at $(2,1,1,1,1)$.
Tag: "PROVED"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1630 · Equal-charge degeneracy witness (R3)** — at $(M,N)=(2,1,1,1,1)$, in the strict chamber but violating (H2), exact grouping by sign gives $N_4(u)=2^{30}(3-u)(15-u)^4$: $u_{\mathrm{phys}}=3$ simple, $u_{\mathrm{shadow}}=15$ with multiplicity four; retained as a degeneracy witness, not a generic-simplicity certificate.
Tag: "excellent degeneracy witness; cannot certify generic simplicity"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-0754 · Exact (1,4) degeneracy certificate at $(2,1,1,1,1)$** — $N_4(u)=2^{30}(3-u)(15-u)^4$, $u_{\mathrm{phys}}=3$, $u_{\mathrm{shadow}}=15$ ($\times4$), independently re-verified in the R5 counter-audit; the first explicit instance of the all-equal stratum and a demonstration of R5d's contrapositive.
Tag: "banked; independently re-verified"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1782 · Exact degeneracy witness $(2,1,1,1,1)$ — factorization pattern $(1,4)$** — the sixteen sheets group by imbalance $a\in\{\pm4,\pm2,0\}$ with multiplicities $(1,1,4,4,6)$ to give $N_4(u)=2^{30}(3-u)(15-u)^4$, $u_{\mathrm{phys}}=3$ simple, $u_{\mathrm{shadow}}=15$ multiplicity four, independently re-verified symbolically; certifies the degeneracy lattice, not simplicity.
Tag: "independently re-verified symbolically in the counter-audit"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1631 · Exact discriminant/resultant identity (correction to R5(v))** — $\operatorname{Disc}(f)=(-1)^{n(n-1)/2}\operatorname{Res}(f,f')/\mathrm{lc}(f)$; the discriminant is itself polynomial in the coefficients, not an unspecified rational function.
Tag: "required wording repair"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1758 · Exact interval isolation at $(3,1,2,3,4)$: five simple positive roots** — replaces the invalid all-equal witness with an exact Sturm/interval isolation certificate.
Tag: "queued [v1.4]"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1759 · FAIL-005** — absorbing the full R5 package (chamber, reality, positivity, multiplicity, selection): the mechanism does not fail, it absorbs; the failure point is the interpretation layer — physical choice of chamber/ray, horizon/thermodynamic meaning of the selected branch, BPS wall semantics, coupling to covariants/reconstruction.
Tag: "Essential so far — and now precisely localized"
Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

**U-1633 · First derivative of $\sigma$ ($C_1$)** — $d\sigma/du=\tfrac12C_1$, $C_1=\sum_i1/w_i$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1642 · Generalized-eigenvalue / Rayleigh-quotient formula for $u_{\mathrm{phys}}$ (§6.4)** — with $S=L_0^{-1/2}ZL_0^{-1/2}$, $m_{\mathrm{phys}}=1/\lambda_{\max}(S)$, $u_{\mathrm{phys}}=1/\lambda_{\max}(S)^2=[\max_{v\neq0}(v^{\mathsf T}Zv)/(v^{\mathsf T}L_0v)]^{-2}$.
Tag: "exact certified-selection route requested in the R5 queue"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1094 · Leading-coefficient law $\mathrm{lc}(N_k)$** — $\mathrm{lc}(N_k)=(-1)^{2^{k-1}-b_k}(16M^2)^{b_k}\prod_{s_\varepsilon>0}s_\varepsilon^2$.
Tag: "ESTABLISHED 07-10"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1764 · Matricial avatar of the deck involution** — $\tau$ acts on the axial NPS pencil as conjugation by the total spin flip $X_{\mathrm{all}}=\sigma_x^{\otimes k}$; the pencil's even/odd split under $\operatorname{Ad}(X_{\mathrm{all}})$ is $L_0$/$mZ$, giving the parity grading of the spectral problem and identifying the mass fiber with the singular-value spectrum of the odd block in the even metric.
Tag: "ESTABLISHED [v1.4]"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1128 · NPS planar degree law $D_k$** — $D_k=2^k$ for $k$ odd, $2^k-\binom{k}{k/2}$ for $k$ even.
Tag: "imported (Nie-Parrilo-Sturmfels)"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1139 · Odd/even-$k$ leading coefficient values** — odd $k$: sign positive, $M$-free, a perfect square of the hyperoctahedral product $\prod_{s_\varepsilon>0}s_\varepsilon$ ($k=3$: $9$; $k=5$: $1215^2=1476225$, both certified symbolically in $M$); even $k$: reproduces the certified $k=4$ value $-2^{24}M^6$, with the $M$-weight living in the balanced $(k/2,k/2)$ pair-decay classes.
Tag: "certified"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1679 · Off-diagonal ordered-pair scheme** — $P=(R\times_{B_1}R)\setminus\Delta$, finite étale over $B_1$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1766 · Pencil-rank cross-check of degree counts** — $\deg_m\Phi_k=\operatorname{rank}Z=D_k$ and $\deg_uN_k=\operatorname{rank}C=D_k/2$, giving an independent pencil re-derivation of both degree counts as a flagged consistency cross-check.
Tag: "[v1.4]"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1688 · Physical-root sensitivity formulas (§6.7)** — implicit differentiation of $\sum_i\sqrt{u_{\mathrm{phys}}+N_i^2}=4M$ gives $\partial u_{\mathrm{phys}}/\partial M=8/\sum_i(1/w_i(u_{\mathrm{phys}}))>0$ and $\partial u_{\mathrm{phys}}/\partial N_j=-2N_j/[w_j(u_{\mathrm{phys}})\sum_i(1/w_i(u_{\mathrm{phys}}))]$: condition numbers for certified numerical continuation.
Tag: "condition numbers for certified numerical continuation"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1691 · Promotion ruling summary** — core Theorem R5(i)-(iv): PASS; generic-simplicity clause (v): PASS after wording repair; draft as written: REVISE; E-012 enactment: GO after required revisions; PRED-003: confirmed and strengthened to strict positivity; OBJ-004: complete after revision; THM-005 native-theorem count: do not ratify from R5 alone; CAND-001 stage: hold at S2.
Tag: "Promotion ruling"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1792 · R5b — spectral factorization formula of $N_k(u)$ via singular values of $T$** — $N_k(u)=\det(L_0)\prod_{j=1}^{D_k/2}(1-u\,\sigma_j(T)^2)$, the product over the nonzero singular values of $T$ with multiplicity.
Tag: "Audit 6.1, 6.5; counter-audited"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-1797 · R5c-3 — Sensitivity / condition-number formulas** — $\partial u_{\mathrm{phys}}/\partial M=8/\sum_i(1/w_i(u_{\mathrm{phys}}))>0$, $\partial u_{\mathrm{phys}}/\partial N_j=-2N_j/[w_j(u_{\mathrm{phys}})\sum_i(1/w_i(u_{\mathrm{phys}}))]$.
Tag: "Audit 6.7; verified"
Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

**U-0547 · R6/R7 hypothesis ↔ failure-locus dictionary** — maps (H1)'s failure to $N_i=0$ (degenerate channel, $k\to k-1$ reduction), (H2)'s failure to $N_i^2=N_j^2$ (focal coincidence, certified strata $(1,4)$ and $(1,2)$+cubic), Lemma 1's specialization failure to the sub-balance varieties forming $\operatorname{Disc}_uN_k$, and the $m=0$ fiber to the finite ramification divisor of $W/K$ with all-plus component the static BPS/extremal contact.
Tag: (none recorded)
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1770 · Rank-drop dictionary for the LMI pencil** — locus $3$ on the axis equals a repeated singular value of $T$; the boundary of $\Cham$ equals $\lambda_{\min}(L_0)=0$; the $m=0$ fiber is the even/odd block split itself.
Tag: "[v1.4]"
Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

**U-1698 · Recommended R5a–R5e theorem/corollary/proposition structure** — proposed restructuring into Theorem R5a (definite-pencil result), Corollary R5b (equivariant spectral quotient), Theorem R5c (signed-sheet saturation and physical selection), Corollary R5d (four-channel global simplicity), Proposition R5e (generic higher-$k$ collision locus).
Tag: "strongest paper structure; recommended restructuring"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1711 · Second derivative of $\sigma$ ($C_3$)** — $d^2\sigma/du^2=-\tfrac14C_3$, $C_3=\sum_i1/w_i^3$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1715 · sign-conjugate Nie–Parrilo–Sturmfels pencil $L(m)$ and mass chamber $\Cham$** — with $X_i,Z_i$ Pauli matrices in slot $i$: $L_0=4MI+\sum_iN_iX_i$, $Z=\sum_iZ_i$, $L(m)=L_0-mZ$, $\det L(m)=N_k(m^2)$, $\Cham=\{(M,N):4M>\sum_i|N_i|\}$.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1718 · Slot-operator eigenvalue spectrum (§4.2)** — each slot operator has eigenvalues $\pm\sqrt{x^2+(y-N_i)^2}$.
Tag: "PASS, with citation/sign-convention repair"
Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

**U-1719 · specialization guardrail: $(M,N_1,N_2,N_3,N_4)=(2,1,1,1,1)$** — generic $S_5$ does not persist at every chamber point: here $N_4(U)=2^{30}(3-U)(15-U)^4$, the physical root simple while four shadow sheets collide.
Tag: (none recorded)
Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

**U-1745 · Universal parameter space $Y$ and map $q$** — $Y=\mathbb A^1_u\times(\mathbb G_m)^k_w$ with parameter map $q:Y\to\mathbb A^k_a$, $q(u,w)_i=w_i^2-u$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

**U-1749 · Witness point showing $C_3$ not identically zero** — at $w_1=\cdots=w_{k-1}=1$, $w_k=-1/(k-1)$: $C_1=0$ but $C_3=(k-1)(1-(k-1)^2)\neq0$ for every $k\ge3$.
Tag: (none recorded)
Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

## The shelf — reusable formulas, definitions & notation

**U-1780 · (B-2) Leading-coefficient law** (formula) — $\mathrm{lc}(N_k)\neq0$ whenever $M\neq0$.

**U-0888 · Axial mass-norm degree $\deg_uN_k$** (formula) — $$\deg_uN_k=\begin{cases}2^{k-1}&k\text{ odd},\\2^{k-1}-\tfrac12\binom{k}{k/2}&k\text{ even}.\end{cases}$$

**U-1754 · $C$** (notation) — Distinguished real or hyperbolic chamber; in the founding family, $C$ is identically the definiteness/hyperbolicity region of the pencil (Lemma A).

**U-1599 · chamber equals definiteness (lem:definite)** (lemma) — $$L_0\succ0\iff(M,N)\in\Cham.$$

**U-1605 · Consequences of sheet-saturation (§6.2)** (corollary) — Choosing the positive-imbalance representative of each unbalanced sign-pair, one root per pair follows as a theorem; no signed sheet is tangent at its crossing; the critical-sheet condition $\sum_i\varepsilon_i/w_i=0$ produces no axial discriminant point inside the strict chamber; every chamber multiple root is a collision of distinct positive-imbalance sheets.

**U-1606 · Core variables $a_i,w_i,\sigma$** (notation) — $$a_i=N_i^2,\qquad w_i^2=u+a_i,\qquad \sigma=w_1+\cdots+w_k.$$

**U-1609 · Critical-value difference $h$** (definition) — $$h=c_P-c_Q=\sum_iw_i-\sum_iz_i.$$

**U-1610 · Critical-value gradient in parameter coordinates** (formula) — $$\frac{\partial c_P}{\partial a_i}=\frac{1}{2w_i(P)}.$$

**U-1614 · Definition of $\delta_k$ by parity** (formula) — $$\delta_k=\begin{cases}2^{k-1}&k\text{ odd},\\2^{k-1}-\tfrac12\binom{k}{k/2}&k\text{ even}.\end{cases}$$

**U-1615 · Degeneracy criterion** (proposition) — A critical point is degenerate exactly when $$C_1=C_3=0.$$

**U-0944 · Degree table $k=1..6$** (worked-result) —

| $k$ | planar/$m$ degree $D_k$ | $u=m^2$ norm degree | status |
|---|---|---|---|
| 1 | 2 | 1 | imported + established |
| 2 | 2 | 1 | imported + established |
| 3 | 8 | 4 | imported + established |
| 4 | 10 | 5 | imported + established |
| 5 | 32 | 16 | norm degree established; generic minimal/physical degree established (Thm 4b); specialized instances open |
| 6 | 44 | 22 | norm degree established; generic minimal/physical degree established (Thm 4b); specialized instances open |

**U-1621 · Differential of $h$** (formula) — $$dh=\frac12\sum_i\Bigl(\frac1{w_i}-\frac1{z_i}\Bigr)\,da_i.$$

**U-1622 · Differential of the critical value** (formula) — $$dc_P=\frac12\sum_i\frac{da_i}{w_i(P)}.$$

**U-1625 · Dominance, generic finiteness, and ramification degree of $C\to B$** (proposition) — $C\to B$ is dominant and generically finite; every generic fibre has finite ramification degree $$2^{k-1}(k-3)+2\delta_k,$$ all lying in the finite critical locus.

**U-1756 · E-012** (worked-result) — The R5 package: strict chamber = definiteness region of the axial pencil exactly; every mass-square root real and strictly positive; $N_k(u)=\det(L_0)\prod_j(1-u\sigma_j(T)^2)$; physical root = unique least root with $u_{\mathrm{phys}}=\lambda_{\max}(S)^{-2}=\|T\|^{-2}$; strict coefficient alternation; sensitivity/condition-number formulas.

**U-1757 · E-013** (worked-result) — Sheet saturation: every positive-imbalance sheet crosses exactly once, transversely; no other sheet crosses; every strict-chamber multiple root is an inter-sheet collision. At $k=4$: global simplicity under (H2) alone, plus canonical shadow ordering by charge magnitude. Exact $(1,4)$ degeneracy certificate $N_4=2^{30}(3-u)(15-u)^4$ at $(2,1,1,1,1)$.

**U-1630 · Equal-charge degeneracy witness (R3)** (worked-result) — At $(M,N_1,N_2,N_3,N_4)=(2,1,1,1,1)$, in $\Cham$ but violating (H2): $$N_4(u)=2^{30}(3-u)(15-u)^4,\qquad u_{\mathrm{phys}}=3\ \text{simple},\qquad u_{\mathrm{shadow}}=15\ \text{(multiplicity four)}.$$ Retained as a degeneracy witness; it cannot certify generic simplicity.

**U-0754 · Exact (1,4) degeneracy certificate at $(2,1,1,1,1)$** (example) — $$N_4(u)=2^{30}\cdot(3-u)\cdot(15-u)^4,\qquad u_{\mathrm{phys}}=3,\qquad u_{\mathrm{shadow}}=15\ (\times4).$$ Independently re-verified in the R5 counter-audit; the first fully explicit instance of the all-equal stratum.

**U-1631 · Exact discriminant/resultant identity (correction to R5(v))** (formula) — For a degree-$n$ polynomial $f$: $$\operatorname{Disc}(f)=(-1)^{n(n-1)/2}\,\operatorname{Res}(f,f')/\mathrm{lc}(f),$$ itself polynomial in the coefficients of $f$.

**U-1633 · First derivative of $\sigma$ ($C_1$)** (formula) — $$\frac{d\sigma}{du}=\frac12C_1,\qquad C_1=\sum_i\frac1{w_i}.$$

**U-1635 · First-exit / spectrahedral selection formula (R4)** (proposition) — $$m_{\mathrm{first}}=\sup\{m\ge0:L_0-mZ\succeq0\}=\frac{1}{\lambda_{\max}\bigl(L_0^{-1/2}ZL_0^{-1/2}\bigr)},$$ and in this realization $m_{\mathrm{first}}=\sqrt{u_{\mathrm{phys}}}$.

**U-1642 · Generalized-eigenvalue / Rayleigh-quotient formula for $u_{\mathrm{phys}}$ (§6.4)** (formula) — With $S=L_0^{-1/2}ZL_0^{-1/2}$: $$m_{\mathrm{phys}}=\frac1{\lambda_{\max}(S)},\qquad u_{\mathrm{phys}}=\frac1{\lambda_{\max}(S)^2}=\Bigl[\max_{v\neq0}\frac{v^{\mathsf T}Zv}{v^{\mathsf T}L_0v}\Bigr]^{-2}.$$

**U-1784 · Hypotheses (H1), (H2)** (notation) — (H1) $N_i\neq0$; (H2) $N_i^2\neq N_j^2$.

**U-1652 · $k=4$ canonical shadow-root ordering (§6.6)** (corollary) — If $|N_i|>|N_j|$ then $w_i(u)>w_j(u)$ for every $u\ge0$, so the $i$-minus sheet crosses later: larger charge magnitude gives the larger associated shadow root.

**U-1094 · Leading-coefficient law $\mathrm{lc}(N_k)$** (formula) — $$\mathrm{lc}(N_k)=(-1)^{2^{k-1}-b_k}\,(16M^2)^{b_k}\prod_{s_\varepsilon>0}s_\varepsilon^2.$$

**U-1662 · Lemma A — chamber equals definiteness locus** (lemma) — $$\lambda_{\min}(L_0)=4M-\sum_i|N_i|.$$ Hence $L_0\succ0\iff4M>\sum_i|N_i|$ and $L_0\succeq0\iff4M\ge\sum_i|N_i|$: an exact bridge between the strict BPS chamber and the definiteness region.

**U-1785 · Lemma A — strict chamber is the definiteness locus** (lemma) — $$\lambda_{\min}(L_0)=4M-\sum_i|N_i|.$$ Hence $L_0\succ0\iff(M,N)\in\Cham$ and $L_0\succeq0\iff4M\ge\sum_i|N_i|$. Proof: $\operatorname{spec}A(0,0)=\{\sum_i\varepsilon_iN_i\}$ as a set, with maximum $\sum_i|N_i|$.

**U-1664 · Lemma B — definite symmetric pencils** (lemma) — With $S=L_0^{-1/2}ZL_0^{-1/2}$: $$\det(L_0-mZ)=\det(L_0)\prod_j(1-m\mu_j),$$ the $\mu_j$ real. Rank, degree, reality, multiplicity and inertia all follow; congruence preserves rank and inertia.

**U-1786 · Lemma B — definite symmetric pencils are real-rooted along lines** (lemma) — For $L_0\succ0$, $Z$ symmetric, $q(t)=\det(L_0-tZ)$, with $S=L_0^{-1/2}ZL_0^{-1/2}$ (symmetric, spectrum $\mu_j$): $$q(t)=\det(L_0)\prod_j(1-t\mu_j);\qquad \deg q=\operatorname{rank}Z,\quad \mathrm{lc}(q)\neq0;$$ all roots real, equal to $1/\mu_j$ ($\mu_j\neq0$), root multiplicity = eigenvalue multiplicity; inertia (number of positive/negative roots with multiplicity) = number of positive/negative eigenvalues of $Z$ (Sylvester's law).

**U-1787 · $M>0$ automatic on $\Cham$** (corollary) — On $\Cham$, $M>0$ follows automatically since $4M>\sum|N_i|\ge0$.

**U-1764 · Matricial avatar of the deck involution** (construction) — $\tau$ acts on the axial NPS pencil as conjugation by $X_{\mathrm{all}}=\sigma_x^{\otimes k}$; the pencil's $\operatorname{Ad}(X_{\mathrm{all}})$-even part is $L_0$, odd part $mZ$: the deck involution is the parity grading of the spectral problem, and the mass fiber is the singular-value spectrum of the odd block in the even metric.

**U-1671 · Multiquadratic curve $X_a$** (definition) — The smooth projective multiquadratic curve with function field $$\mathbb C(u)\bigl(\sqrt{u+a_1},\ldots,\sqrt{u+a_k}\bigr).$$

**U-1814 · NPS determinantal representation and spectrahedron** (theorem) — $$p_k(x,y)=\det L_k(x,y),\qquad E_k=\{(x,y):L_k(x,y)\succeq0\}.$$

**U-1128 · NPS planar degree law $D_k$** (formula) — $$D_k=\begin{cases}2^k&k\text{ odd},\\2^k-\binom{k}{k/2}&k\text{ even}.\end{cases}$$

**U-1137 · Odd-$k$ wall identity** (corollary) — $$\prod(\text{branches})=4^{2k}\prod_{2^k\,\text{walls}}(M\pm Q_1\pm\cdots\pm Q_k)/\mathrm{lc},$$ with a constant denominator at odd $k$ (e.g. $1215^2$ at $k=5$) versus $M^6$ at $k=4$.

**U-1139 · Odd/even-$k$ leading coefficient values** (worked-result) — Odd $k$: sign positive, $M$-free, a perfect square of the hyperoctahedral product $\prod_{s_\varepsilon>0}s_\varepsilon$ ($k=3$: $\mathrm{lc}=9$; $k=5$: $\mathrm{lc}=1215^2=1476225$, both certified with symbolic $M$). Even $k$: reproduces the certified $k=4$ value $-2^{24}M^6$, with the $M$-weight living entirely in the balanced $(k/2,k/2)$ pair-decay classes.

**U-1679 · Off-diagonal ordered-pair scheme** (construction) — $$P=(R\times_{B_1}R)\setminus\Delta,$$ finite étale over $B_1$.

**U-1683 · Parameter space $B$** (definition) — The open parameter space on which $a_i\neq0$, $a_i\neq a_j$ for $i\neq j$, and, for even $k$, every balanced infinity coefficient $\sum_i\eta_ia_i$ is nonzero.

**U-1685 · Parity-block/singular-value factorization consequences (§6.1)** (corollary) — Every root is $u_j=\sigma_j(T)^{-2}$; root multiplicity = singular-value multiplicity; the degree $D_k/2$ is $\operatorname{rank}C$; strict positivity is immediate.

**U-1766 · Pencil-rank cross-check of degree counts** (formula) — Both degree counts carry an independent pencil re-derivation: $\deg_m\Phi_k=\operatorname{rank}Z=D_k$ and $\deg_uN_k=\operatorname{rank}C=D_k/2$.

**U-1686 · physical analytic section** (corollary) — The map $(M,N)\mapsto U_{\mathrm{phys}}(M,N)$ is real-analytic on the strict chamber and is fixed by continuation around every loop contained in that chamber.

**U-1687 · Physical root is the unique least root (§6.3)** (theorem) — At any shadow crossing $u$ of sheet $\varepsilon$ with $I_-=\{i:\varepsilon_i=-1\}\neq\emptyset$: $$4M=s_\varepsilon(u)=g(u)-2\sum_{i\in I_-}w_i(u),$$ so $g(u)=4M+2\sum_{i\in I_-}w_i(u)>4M=g(u_{\mathrm{phys}})$; since $g$ is strictly increasing, $u>u_{\mathrm{phys}}$. Hence $u_{\mathrm{phys}}$ is the unique least root of $N_k(u)$ at every strict-chamber point.

**U-1789 · Physical root $u_{\mathrm{phys}}$ (monotone-selection definition)** (definition) — $u_{\mathrm{phys}}>0$ is the unique solution of $g(u):=s_{(+,\ldots,+)}(u)=4M$ on $u\ge0$, by strict monotonicity of $g$.

**U-1688 · Physical-root sensitivity formulas (§6.7)** (formula) — Implicit differentiation of $\sum_i\sqrt{u_{\mathrm{phys}}+N_i^2}=4M$ gives $$\frac{\partial u_{\mathrm{phys}}}{\partial M}=\frac{8}{\sum_i1/w_i(u_{\mathrm{phys}})}>0,\qquad \frac{\partial u_{\mathrm{phys}}}{\partial N_j}=\frac{-2N_j}{w_j(u_{\mathrm{phys}})\sum_i1/w_i(u_{\mathrm{phys}})}.$$

**U-1790 · Pointwise setup notation ($w_i$, $s_\varepsilon$, $a_\varepsilon$, $\Phi_k$, $D_k$)** (notation) — $$w_i(u)=\sqrt{u+N_i^2},\qquad s_\varepsilon(u)=\sum_i\varepsilon_iw_i(u),\qquad a_\varepsilon=\sum_i\varepsilon_i,$$ $$\Phi_k(m,M)=\prod_\varepsilon\bigl(4M-s_\varepsilon(m^2)\bigr)=N_k(m^2),\qquad D_k=2^k\ (k\text{ odd}),\ 2^k-\binom{k}{k/2}\ (k\text{ even}),\qquad \deg_uN_k=D_k/2.$$

**U-1791 · R5a — Definite-pencil theorem (chamber, reality, degree, inertia)** (theorem) — (1) $L_0\succ0$ exactly on $\Cham$. (2) $q(m)=\det(L_0-mZ)=N_k(m^2)$ has $\deg_mq=\operatorname{rank}Z=D_k$, $\mathrm{lc}\neq0$, and every root of $q$ is real ($q$ is even). (3) Inertia: exactly $\#\{\varepsilon:a_\varepsilon>0\}=D_k/2$ positive $m$-roots, with multiplicity.

**U-1792 · R5b — spectral factorization formula of $N_k(u)$ via singular values of $T$** (formula) — $$N_k(u)=\det(L_0)\cdot\prod_{j=1}^{D_k/2}\bigl(1-u\,\sigma_j(T)^2\bigr),$$ the product over the nonzero singular values of $T$, with multiplicity.

**U-1793 · R5b(2) — root multiplicity equals singular-value multiplicity** (corollary).

**U-1794 · R5b(3) — strict coefficient-sign alternation** (theorem) — Writing $N_k(u)=c_0+c_1u+\cdots+c_nu^n$, $n=D_k/2$: $$(-1)^rc_r>0\quad\text{for every } r.$$ Proof (block Schur): $\det(L_0-mZ)=\det(A)\det(B-m^2C^{\mathsf T}A^{-1}C)=\det(L_0)\det(I-uT^{\mathsf T}T)$ with $u=m^2$; $T^{\mathsf T}T\succeq0$ has eigenvalues $\sigma_j(T)^2$, so $\deg_uN_k=\operatorname{rank}(T^{\mathsf T}T)=\operatorname{rank}C=D_k/2$ and $c_r=\det(L_0)(-1)^re_r(\sigma_1^2,\ldots,\sigma_n^2)$ with all $\sigma_j^2>0$.

**U-1796 · R5c-1 — Unique least root** (theorem) — $u_{\mathrm{phys}}$ is the unique least root of $N_k$ at every point of $\Cham$, and is simple (order 1) without (H1) or (H2).

**U-1797 · R5c-3 — Sensitivity / condition-number formulas** (formula) — Implicit differentiation of $g(u_{\mathrm{phys}})=4M$: $$\frac{\partial u_{\mathrm{phys}}}{\partial M}=\frac{8}{\sum_i(1/w_i(u_{\mathrm{phys}}))}>0,\qquad \frac{\partial u_{\mathrm{phys}}}{\partial N_j}=\frac{-2N_j}{w_j(u_{\mathrm{phys}})\cdot\sum_i(1/w_i(u_{\mathrm{phys}}))}.$$

**U-1798 · R5d(2) — shadow-root ordering by charge magnitude** (corollary) — The four shadow roots are canonically and strictly ordered by charge magnitude: $$|N_i|>|N_j|\ \Longrightarrow\ u_{\mathrm{shadow}}(i)>u_{\mathrm{shadow}}(j).$$

**U-1799 · R5e — Generic simplicity for all $k$ (corrected wording)** (theorem) — Assuming (H1), (H2): $\operatorname{Disc}(f)=(-1)^{n(n-1)/2}\operatorname{Res}(f,f')/\mathrm{lc}(f)$ is a polynomial in the coefficients of $f$; generic irreducibility of $N_k$ over $F$ gives separability (char 0), hence $\operatorname{Res}_u(N_k,dN_k/du)\neq0$, so $\operatorname{Disc}_uN_k$ is a nonzero polynomial in $(M,N)$ whose real zero set meets $\Cham$ in a proper relatively-closed real-algebraic subset $\Sigma$; on $\Cham\setminus\Sigma$ all $D_k/2$ roots are simple. Scope: this proves the discriminant polynomial is nonzero, not irreducibility/$S_5$ at every real point satisfying (H1)/(H2) — specialized instances require per-point certification.

**U-0547 · R6/R7 hypothesis ↔ failure-locus dictionary** (construction) — (H1) $d_i$ squarefree fails at $N_i=0$ (degenerate channel, $k\to k-1$ reduction); (H2) $d_i$ pairwise coprime fails at $N_i^2=N_j^2$ (focal coincidence, certified strata $(1,4)$, $(1,2)$+cubic); Lemma 1 under specialization fails at sub-balance varieties = sheet-collision components of $\operatorname{Disc}_uN_k$; the $m=0$ fiber is the finite ramification divisor of $W/K$ (signed axial-contact divisor), with the all-plus component the static BPS/extremal contact.

**U-1770 · Rank-drop dictionary for the LMI pencil** (construction) — Locus $3$ on the axis: repeated singular value of $T$; boundary of $\Cham$: $\lambda_{\min}(L_0)=0$; $m=0$ fiber: the even/odd block split itself.

**U-1698 · Recommended R5a–R5e theorem/corollary/proposition structure** (construction) — Theorem R5a (definite-pencil result: chamber = definiteness; real-rooted axial $m$-polynomial; degree and inertia); Corollary R5b (equivariant spectral quotient: parity-block/singular-value factorization; all $u$-roots positive; alternating coefficient signs); Theorem R5c (signed-sheet saturation and physical selection: one transverse crossing per positive-imbalance sheet, no other crossings, physical root is unique least root, generalized-eigenvalue/first-exit formula); Corollary R5d (four-channel global simplicity: under (H2), all five roots simple everywhere in the strict chamber, charge magnitudes canonically order the four shadow roots); Proposition R5e (generic higher-$k$ collision locus: generic simplicity from the nonzero discriminant, every chamber multiple root an inter-sheet collision, no critical-sheet tangency on the strict axial slice).

**U-1772 · $s_{\mathrm{phys}}$** (notation) — Physical branch or section-selection rule; in the founding family the rule is spectral (first exit / least root), and the datum that is not representable is the rule's physical meaning.

**U-1711 · Second derivative of $\sigma$ ($C_3$)** (formula) — $$\frac{d^2\sigma}{du^2}=-\frac14C_3,\qquad C_3=\sum_i\frac1{w_i^3}.$$

**U-1714 · Setup and physical root (§4.1)** (lemma) — $g(u)=\sum_i\sqrt{u+N_i^2}$, $\Cham=\{4M>\sum_i|N_i|\}$; $g$ is continuous and strictly increasing on $u\ge0$, with $g(0)<4M$ and $g(u)\to\infty$, so there is exactly one $u_{\mathrm{phys}}>0$ with $g(u_{\mathrm{phys}})=4M$ — valid with zero or repeated charges.

**U-1715 · sign-conjugate Nie–Parrilo–Sturmfels pencil $L(m)$ and mass chamber $\Cham$** (construction) — Let $X_i,Z_i$ be Pauli matrices acting in the $i$th tensor slot and put $$L_0=4MI+\sum_iN_iX_i,\qquad Z=\sum_iZ_i,\qquad L(m)=L_0-mZ.$$ This is the sign-conjugate form of the Nie–Parrilo–Sturmfels pencil, with $\det L(m)=N_k(m^2)$. Define $$\Cham=\Bigl\{(M,N):4M>\sum_i|N_i|\Bigr\}.$$

**U-1716 · Sign-conjugate NPS pencil (R1 repair)** (definition) — The sign-conjugate NPS pencil is orthogonally equivalent to the sign convention displayed by NPS, and therefore has the same determinant and spectrahedral region.

**U-1718 · Slot-operator eigenvalue spectrum (§4.2)** (formula) — Each slot operator has eigenvalues $$\pm\sqrt{x^2+(y-N_i)^2}.$$

**U-1720 · spectral chamber and physical selection (thm:cover)** (theorem) — Let $$D_k=\begin{cases}2^k,&k\text{ odd},\\2^k-\binom{k}{k/2},&k\text{ even},\end{cases}\qquad \delta_k=D_k/2.$$ For every real $(M,N)\in\Cham$, including zero or repeated charges: (i) $\operatorname{rank}C=\delta_k$ and $$N_k(U)=\det(L_0)\prod_{j=1}^{\delta_k}\bigl(1-U\sigma_j(T)^2\bigr);$$ (ii) every root of $N_k$ is real and strictly positive; (iii) each sign vector with positive imbalance $a_\varepsilon=\sum_i\varepsilon_i>0$ crosses the level $4M$ exactly once and transversely, while zero- and negative-imbalance sheets do not cross; (iv) the all-plus root $U_{\mathrm{phys}}$ is the unique least root; (v) $$U_{\mathrm{phys}}=\lambda_{\max}\bigl(L_0^{-1/2}ZL_0^{-1/2}\bigr)^{-2}=\Bigl[\max_{v\neq0}\frac{v^{\mathsf T}Zv}{v^{\mathsf T}L_0v}\Bigr]^{-2};$$ (vi) if $N_k(U)=\sum_{r=0}^{\delta_k}c_rU^r$, then $(-1)^rc_r>0$ for every $r$.

**U-1805 · Spectral fact for $A(x,y)$ and $\det L(m,0)$** (proposition) — With commuting slots, $\operatorname{spec}A(x,y)=\{s_\varepsilon:\varepsilon\in\{\pm1\}^k\}$ and $$\det L(m,0)=\Phi_k(m,M)=N_k(m^2)$$ identically (no normalization).

**U-1725 · Strict coefficient-sign alternation (§6.5)** (proposition) — From the singular-value factorization, if $N_k(u)=c_0+c_1u+\cdots+c_nu^n$, $n=D_k/2$, then throughout the strict chamber $$(-1)^rc_r>0,\qquad r=0,\ldots,n.$$

**U-1806 · Strict physical chamber $\Cham$** (definition) — $$\Cham=\Bigl\{4M>\sum_i|N_i|\Bigr\}.$$

**U-1734 · Theorem R5(i) and (ii)** (theorem) — The spectrum of $Z$ is $\sum_i\varepsilon_i$; its zero eigenspace has dimension $\binom{k}{k/2}$ for even $k$ and dimension zero for odd $k$, giving exactly $\operatorname{rank}Z=D_k$; the deck/spin-flip conjugation proves evenness independently.

**U-1735 · Theorem R5(iii) — strict positivity of every $u$-root** (theorem) — If $N_k(u_0)=0$, any complex $m_0$ with $m_0^2=u_0$ satisfies $q(m_0)=0$; real-rootedness of $q$ forces $m_0$ real and hence $u_0\ge0$. Since $N_k(0)=\det(L_0)>0$, zero is excluded, so every $u$-root is strictly positive.

**U-1736 · Theorem R5(iv) — unconditional physical-root simplicity** (theorem) — At $u_{\mathrm{phys}}$, every radical is strictly positive, including channels with $N_i=0$; every shadow factor differs from the all-plus factor by a nonempty positive sum, so no shadow factor vanishes there; the derivative of the all-plus factor is $$-\frac12\sum_i\frac1{w_i(u_{\mathrm{phys}})}<0.$$ Hence the physical root has multiplicity one without (H1) or (H2).

**U-1737 · Theorem R5(v) — generic simplicity** (theorem) — The banked generic irreducibility of $N_k$ in characteristic zero implies generic separability and a nonzero generic resultant/discriminant; after clearing parameter denominators, its zero locus is a proper real-algebraic subset, off which all roots are simple.

**U-1741 · Transfer of (GS) to charge parameters $N_i$** (corollary) — On the open set $N_i\neq0$, the map $(N_1,\ldots,N_k)\to(a_1,\ldots,a_k)$ is finite étale, so the inverse image of $B_{GS}$ is a nonempty Zariski-open subset of the charge-parameter space: (GS) holds for generic $N$, for every $k\ge3$.

**U-1744 · Universal finite critical locus $C$** (definition) — The universal finite critical locus is the hypersurface $$C=\{C_1=0\}\subset Y.$$

**U-1745 · Universal parameter space $Y$ and map $q$** (construction) — Work on $$Y=\mathbb A^1_u\times(\mathbb G_m)^k_w$$ with the parameter map $$q:Y\to\mathbb A^k_a,\qquad q(u,w)_i=w_i^2-u.$$

**U-1751 · Zero-charge boundary qualification of Remark B (R5)** (proposition) — On the nontrivial closed chamber ($M>0$), real-rootedness and nonnegativity pass to the boundary at fixed degree; the physical branch reaches $u=0$. If all charges are nonzero it is the unique signed sheet at that contact; zero-charge channels permit additional shadow sheets to meet the same point.

## Open problems & live directions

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
