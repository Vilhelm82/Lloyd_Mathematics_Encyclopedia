# Inventory — Definite pencils, total reality and physical-root selection

_75 consolidated items (49 duplicate/restated units folded in as cross-references). Companion to the [subject article](../subjects/spectral-selection-pencils.md)._

[← master inventory](../INVENTORY.md) · [subject article →](../subjects/spectral-selection-pencils.md)


## Theorems

### U-1814 · NPS determinantal representation and spectrahedron · 🔧 shelf
p_k(x,y) = det L_k(x,y),

E_k = { (x,y) : L_k(x,y) >= 0 }. — *imported (Nie-Parrilo-Sturmfels)*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1791 · R5a — Definite-pencil theorem (chamber, reality, degree, inertia) · 🔧 shelf
(1) L_0 ≻ 0, and Cham is exactly the region where this holds (Lemma A).
(2) q(m) = det(L_0 - mZ) = N_k(m^2) has deg_m q = rank Z = D_k, lc != 0,
    and EVERY root of q is real. q is even (X_all-conjugation, §7 Rem. A).
(3) Inertia: exactly #{eps : a_eps > 0} = D_k/2 positive m-roots, counted
    with multiplicity.

*(Audit 4.5: PASS. The `Z`-spectrum is `{a_eps}`; zero eigenspace has dimension `binom(k,k/2)` for even `k`, zero for odd.)* — *Audit 4.5: PASS*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: Theorem R5(i) and (ii) (U-1734, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)

### U-1794 · R5b(3) — strict coefficient-sign alternation · 🔧 shelf
(3) Strict coefficient-sign alternation: writing
    N_k(u) = c_0 + c_1 u + ... + c_n u^n, n = D_k/2, we have
    (-1)^r c_r > 0 for every r — a free exact falsification gate for any
    symbolic expansion of N_k on the chamber.

*Proof.* Block Schur:
det(L_0 - mZ) = det(A)·det(B - m^2 C^T A^{-1} C)
 = det(L_0)·det(I - u·T^T T) with u = m^2; T^T T ⪰ 0 has eigenvalues
σ_j(T)^2. Rank: deg_u N_k = rank(T^T T) = rank C = D_k/2. Alternation:
c_r = det(L_0)·(-1)^r e_r(σ_1^2, ..., σ_n^2) with all σ_j^2 > 0. ∎

*(Audit 6.1, 6.5; counter-audited. Cross-check: at `k = 4`, `n = 5`, the law gives `c_5 < 0`, matching `lc(N_4) = -2^{24} M^6` from §3.1b. The direct complex-square-root argument of v1 (audit 4.6 PASS) is retained as a second proof of positivity.)* — *Audit 6.1, 6.5; counter-audited*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: Strict coefficient-sign alternation (§6.5) (U-1725, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)
- *corollary-of*: Alternation law reproduces leading-coefficient sign (U-0882, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1795 · R5c-0 — Sheet saturation
**R5c-0 (Saturation).** On `Cham`:

Every positive-imbalance sheet (a_eps > 0) crosses the level 4M at exactly
one u > 0, and that crossing is transverse (order 1). Sheets with
a_eps <= 0 have NO crossing. Consequently:
  - every multiple root of N_k on Cham is a COLLISION of crossings from
    distinct positive-imbalance sheets;
  - the critical-sheet mechanism (sum_i eps_i / w_i = 0 tangency) produces
    NO axial discriminant point inside the strict chamber — for ANY sheet,
    not only the physical one.

*Proof.* By R5a+R5b every root of `N_k` is real and `> 0`, so the total
root multiplicity in `(0, ∞)` equals `deg N_k = D_k/2` — the **budget**.
(The saturation theorem is thus a corollary of total reality, not
independent of it.) Each sheet with `a_eps > 0` satisfies
`s_eps(0) <= Σ|N_i| < 4M` and `s_eps(u) = a_eps·sqrt(u) + O(u^{-1/2}) → ∞`,
hence crosses at least once (IVT). Near any root `u_0 > 0` all `w_i` are
analytic and positive, so `ord_{u_0} N_k = Σ_eps ord_{u_0}(4M - s_eps)`.
The `D_k/2` positive-imbalance sheets therefore contribute at least
`D_k/2` to the budget; equality forces each to contribute exactly `1`
(one crossing, transverse — a tangency would cost `>= 2`) and all other
sheets to contribute `0`. ∎ — *Audit 6.2; counter-audited*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: Consequences of sheet-saturation (§6.2) (U-1605, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)
- *special-case*: Isolation upgrade: physical sheet free of both discriminant mechanisms (U-1063, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *special-case*: E-009 (U-0966, `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`)
- *special-case*: Physical-sheet isolation theorem (U-1768, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *restatement*: Remark C′ — root count, now a theorem (U-1802, `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`)

### U-1796 · R5c-1 — Unique least root · 🔧 shelf
**R5c-1 (Unique least root).** `u_phys` is the **unique least** root of
`N_k` at every point of `Cham`, and it is simple (order 1) without (H1) or
(H2).

*Proof.* Simplicity is R5c-0 applied to the all-plus sheet (equivalently,
the v1 argument — audit 4.7 PASS). Leastness: at a shadow crossing `u` of
sheet `eps` with `I_- = {i : eps_i = -1} != ∅`,

4M = s_eps(u) = g(u) - 2·Σ_{i ∈ I_-} w_i(u)   ⇒   g(u) > 4M = g(u_phys),

and `g` strictly increasing gives `u > u_phys`. ∎ *(Audit 6.3.)* — *Audit 6.3*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: Theorem R5(iv) — unconditional physical-root simplicity (U-1736, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)
- *restatement*: Physical root is the unique least root (§6.3) (U-1687, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)
- *restatement*: Physical strict chamber as distinguished real section (U-0845, `cella:docs/files/GALOIS_K_ELLIPSE_STRATEGIC_DIRECTION_MEMO_2026-07-10.md`)

### U-1799 · R5e — Generic simplicity for all k (corrected wording) · 🔧 shelf
Assume (H1), (H2). For a degree-`n` polynomial `f`,

Disc(f) = (-1)^{n(n-1)/2} · Res(f, f') / lc(f),

a polynomial in the coefficients of `f`. Thm 4b (B-1) gives `N_k`
irreducible over `F`, hence separable (char 0), hence
`Res_u(N_k, dN_k/du) != 0` in `F`; with `lc(N_k) != 0` on `M > 0` (B-2) —
and `M > 0` holds on all of `Cham` — `Disc_u N_k` is a **nonzero
polynomial** in `(M, N)`. Its real zero set meets `Cham` in a proper
relatively-closed real-algebraic subset `Sigma`; on `Cham \ Sigma` all
`D_k/2` roots of `N_k` are simple. On all of `Cham`, by R5c-0, every
multiple root is an inter-sheet **collision** among positive-imbalance
sheets — never a tangency.

**Scope (audit 4.8.3, guardrail-grade):** generic irreducibility proves
the discriminant *polynomial* is nonzero. It does **not** prove
irreducibility, separability, or `S_5` at every real point satisfying
(H1)/(H2): specialized instances require per-point certification. — *audit 4.8.3, guardrail-grade*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *earlier-conjecture*: Theorem R5(v) — generic simplicity (U-1737, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)
- *corrected-earlier-form*: Exact discriminant/resultant identity (correction to R5(v)) (U-1631, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)

### U-1720 · spectral chamber and physical selection (thm:cover) · 🔧 shelf
\established. Let \[ D_k= \begin{cases} 2^k,&k\text{ odd},\\ 2^k-\binom{k}{k/2},&k\text{ even}, \end{cases} \qquad\delta_k=D_k/2. \] For every real $(M,N)\in\Cham$, including zero or repeated charges: (i) $\rank C=\delta_k$ and \[ N_k(U)=\det(L_0) \prod_{j=1}^{\delta_k} \left(1-U\sigma_j(T)^2\right); \] (ii) every root of $N_k$ is real and strictly positive; (iii) each sign vector with positive imbalance $a_\varepsilon=\sum_i\varepsilon_i>0$ crosses the level $4M$ exactly once and transversely, while zero- and negative-imbalance sheets do not cross; (iv) the all-plus root $U_{\mathrm{phys}}$ is the unique least root; (v) \[ U_{\mathrm{phys}} =\lambda_{\max}\left( L_0^{-1/2}ZL_0^{-1/2} \right)^{-2} =\left[ \max_{v\neq0}\frac{v^{\mathsf T}Zv} {v^{\mathsf T}L_0v} \right]^{-2}; \] (vi) if $N_k(U)=\sum_{r=0}^{\delta_k}c_rU^r$, then $(-1)^rc_r>0$ for every $r$. — *Established*

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-0859 · THM-005
Hyperbolicity plus a physical chamber forces total reality of the restricted cover — *SUPERSEDED [v0.3] — split into THM-005a / THM-005b per audit*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1777 · THM-005a
A definite symmetric pencil over the strict chamber gives a real axial fiber; an anti-commuting parity involution gives a positive quotient fiber and a first-exit eigenvalue selection formula — *PROVED in the axial k-ellipse realization (E-012). Native count: NO*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`
- *restatement*: THM-005a (recommended ledger split) (U-1738, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)
- *restatement*: THM-005a classification — translated/proved (U-1807, `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`)

### U-0860 · THM-005b
The physically selected branch is identified with the first spectrahedral exit AND with the distinguished BPS wall component, compatibly with cover covariants and wall data — *PROVED in the founding realization; abstract candidate-language form LEAD. Native count: not yet*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`
- *restatement*: THM-005b (recommended ledger split) (U-1739, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)
- *restatement*: THM-005b classification — candidate-native bridge (U-1808, `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`)

### U-1742 · two-realization quotient--selection separation (thm:separation)
The local chart and global cover realizations share the following exact separation. (a) In the local realization, the reduced invariant $\sigma_r$ does not determine a channel representative whenever $\ker\Sigma_r\neq0$. Graph normalization, defining-function gauge, or a metric construction supplies additional representative data. (b) In the global realization, the polynomial $N_k(U)$ determines an unordered root multiset and does not by itself label one root as physical. On the strict chamber, an oriented definite pencil selects the physical root as its first positive boundary exit. (c) Neither selection is part of the bare invariant quotient.

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`


## Propositions

### U-1594 · Boundary unramification
The banked boundary lemmas show that `sigma` is unramified:

```text
at every place above u=infinity;
at every radical branch place u=-a_i;
at every balanced infinity place when k is even.
```

Consequently every critical point is finite and lies away from `w_i=0`.

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1615 · Degeneracy criterion · 🔧 shelf
Thus a critical point is degenerate exactly when

```text
C_1 = C_3 = 0.                                (2.3)
```

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1625 · Dominance, generic finiteness, and ramification degree of C -> B · 🔧 shelf
The map `C -> B` is dominant and generically finite. One route is the banked Riemann–Hurwitz count: every generic fiber has the finite positive ramification degree

```text
2^(k-1)(k-3)+2 delta_k,
```

and all ramification lies in the finite locus (2.1).

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1783 · Finding 2 — spectrahedral first-exit is canonically distinguished
**Finding 2 (honest, strengthened by the audit): the absorption is LARGER
than v1 claimed.** v1 asserted "hyperbolicity theory has no distinguished
root." That is too strong: given a definite base point and an **oriented
ray**, spectrahedral theory canonically distinguishes the first boundary
exit, `m_first = 1/λ_max(S)` — and in this realization `m_first = m_phys`
(R5c-2). Equivariant definite-pencil theory therefore absorbs:

- bare total reality;
- positivity after the even quotient (parity grading + definiteness);
- root multiplicity as spectral (singular-value) multiplicity;
- first-exit / least-root SELECTION — the mechanism itself. — *honest, strengthened by the audit*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *earlier-conjecture*: Absorption classification box (R4) (U-1581, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)
- *restatement*: FAIL-005 (U-1759, `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`)

### U-1651 · Irreducibility and dimension of C
The equation `C_1=0` is irreducible on the torus. Indeed, after choosing `w_1,...,w_{k-1}`, it uniquely determines

```text
1/w_k = -sum_{i<k}1/w_i,
```

and the right side cannot vanish at a point of `C`. Hence `C` is isomorphic to a nonempty open subset of

```text
A^1_u x (G_m)^(k-1),
```

so `C` is irreducible of dimension `k`.

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1675 · Nondegeneracy on B_1
Since `C` is irreducible, the degenerate locus

```text
D = {C_1=C_3=0}
```

is a proper closed subset of `C`, of dimension at most `k-1`. Its image in the `k`-dimensional parameter space therefore has proper Zariski closure. Remove that closure from `B`.

On the resulting nonempty open subset `B_1`, every critical point satisfies `C_3!=0`, so (2.2) shows that every critical point is a nondegenerate fold.

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1788 · Pencil attribution — sign-conjugate NPS pencil
**[v2, R1] Attribution.** This is the **sign-conjugate NPS pencil**: it is orthogonally equivalent to the sign convention displayed by Nie–Parrilo–Sturmfels (simultaneously flipping the signs of the slot Pauli matrices is an orthogonal conjugation), hence has the same determinant and the same positive-semidefinite region. All spectral statements below are convention-independent. — *[v2, R1]*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: Sign-conjugate NPS pencil (R1 repair) (U-1716, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)

### U-1692 · Proper closed non-separation locus and construction of B_GS
Therefore `h` is not identically zero on any irreducible component of the pair scheme. Its zero locus has codimension one wherever nonempty. Because the pair scheme is finite over `B_1`, the image of this zero locus is a proper closed subset of `B_1`.

Remove the union of these images and call the remaining nonempty open subset `B_GS`. For every parameter point in `B_GS`, no two distinct critical points have equal critical value.

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1699 · Relative critical scheme R -> B_1 is finite étale
Equivalently, the relative critical scheme

```text
R -> B_1
```

is finite étale: finiteness follows because it is a closed quasi-finite subscheme of the proper family `X -> B_1`, and étaleness is the implicit-function consequence of `C_3!=0`.

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1801 · Remark B — closed-chamber limit (qualified)
**Remark B (closed-chamber limit — qualified) [v2, R5-corr].** On the
nontrivial closed chamber (`M > 0`), real-rootedness and nonnegativity pass
to the boundary `4M = Σ|N_i|` at fixed degree (lc nonvanishing, B-2), and
the physical branch reaches `u = 0` — the all-plus component of the signed
axial-contact divisor (R18). If all charges are nonzero it is the **unique**
signed sheet at that contact; **zero-charge channels permit additional
shadow sheets to meet the same point** (flipping signs in zero channels
does not move `s_eps(0)`). The degenerate origin `(M, N) = (0, 0)` is
excluded from any fixed-degree continuity statement (even-`k` lc collapse).
Remark-grade. — *[v2, R5-corr]; Remark-grade*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *corrected-earlier-form*: Zero-charge boundary qualification of Remark B (R5) (U-1751, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)

### U-1803 · Remark D — arithmetic specializations (corrected)
**Remark D (arithmetic specializations — corrected) [v2, R2].** Every
strict-chamber specialization of `N_4` has five positive real roots counted
with multiplicity (R5b). At any rational or algebraic chamber
specialization for which `N_4` is *additionally certified* irreducible with
Galois group `S_5`, the resulting quintic field is totally real. **Generic
`S_5` does not imply `S_5` at every chamber point** (Hilbert irreducibility
is an almost-all statement, I-3); arithmetic instances must be certified
per point. Branch I inherits this wording. — *[v2, R2]*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *earlier-conjecture*: totally real arithmetic, correctly scoped (U-1740, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)
- *restatement*: Totally real S_5 quintic arithmetic conditioned on per-point certification (U-1778, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *special-case*: S5 theorem (four-charge mass fiber) (U-1771, `cella:docs/files/RESEARCH_LOG.md`)

### U-1805 · Spectral fact for A(x,y) and det L(m,0) · 🔧 shelf
**Spectral fact** (commuting slots; audit 4.2 PASS): `spec A(x,y) = { s_eps : eps ∈ {±1}^k }` and

det L(m, 0) = Phi_k(m, M) = N_k(m^2)        (identically; no normalization). — *audit 4.2 PASS*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`


## Lemmas

### U-1785 · Lemma A — strict chamber is the definiteness locus · 🔧 shelf
**Lemma A.** `λ_min(L_0) = 4M - Σ_i |N_i|`. Hence `L_0 ≻ 0 ⟺ (M,N) ∈ Cham` and `L_0 ⪰ 0 ⟺ 4M >= Σ_i |N_i|`. *(Audit 4.3: PASS exactly — "a genuine exact bridge.")*

*Proof.* `spec A(0,0) = { -Σ_i eps_i N_i } = { Σ_i eps_i |N_i| }` as a set; maximum `Σ_i |N_i|`. ∎ — *Audit 4.3: PASS exactly*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: chamber equals definiteness (lem:definite) (U-1599, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)
- *restatement*: Lemma A — chamber equals definiteness locus (U-1662, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)

### U-1786 · Lemma B — definite symmetric pencils are real-rooted along lines · 🔧 shelf
**Lemma B (classical).** `L_0 ≻ 0`, `Z` symmetric, `q(t) = det(L_0 - tZ)`. Then with `S = L_0^{-1/2} Z L_0^{-1/2}` (symmetric, real spectrum `μ_j`):

q(t) = det(L_0) · product_j (1 - t·μ_j);
deg q = rank Z,  lc(q) != 0;  all roots real, roots = 1/μ_j (μ_j != 0),
root multiplicity = eigenvalue multiplicity;
inertia: #positive (negative) roots, with multiplicity,
         = #positive (negative) eigenvalues of Z    (Sylvester).

*(Audit 4.4: PASS exactly.)* HV's converse is nowhere used. — *Audit 4.4: PASS exactly; classical*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: Lemma B — definite symmetric pencils (U-1664, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)

### U-1676 · Nonvanishing of the covector (6.3)
The covector in (6.3) never vanishes on the off-diagonal pair scheme. If it vanished, then

```text
1/w_i = 1/z_i for every i,
```

so `w_i=z_i` for every `i`. The relations

```text
w_i^2=u+a_i,
z_i^2=v+a_i
```

would then give `u=v`, making `P=Q`, contrary to (6.1).

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`


## Corollarys

### U-1638 · four-channel global simplicity
For $k=4$, if $N_i^2\neq N_j^2$ for $i\neq j$, then all five roots are simple at every strict-chamber point. The physical root is first, and larger $|N_i|$ gives the later associated single-minus shadow root.

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-1787 · M > 0 automatic on Cham · 🔧 shelf
On `Cham`, `M > 0` automatically (`4M > Σ|N_i| >= 0`) **[v2, audit 4.8.2 — (H1) not needed for this]**. — *[v2, audit 4.8.2]*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

### U-1137 · Odd-k wall identity · 🔧 shelf
prod(branches) = 4^(2k) * product_{2^k walls} (M ± Q_1 ± ... ± Q_k) / lc,

with a CONSTANT denominator at odd k (k=5: 1215^2), versus M^6 at k=4. — *certified at k=5*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1686 · physical analytic section · 🔧 shelf
The map $(M,N)\mapsto U_{\mathrm{phys}}(M,N)$ is real-analytic on the strict chamber and is fixed by continuation around every loop contained in that chamber.

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`

### U-1798 · R5d(2) — shadow-root ordering by charge magnitude · 🔧 shelf
(2) the four shadow roots are canonically and strictly ordered by charge
    magnitude: |N_i| > |N_j|  ⇒  u_shadow(i) > u_shadow(j).

*Proof.* ... Ordering: `|N_i| > |N_j| ⇒ w_i(u) > w_j(u)` for all `u >= 0`, so
`h_i := g - 2w_i < h_j` pointwise; at `u_j` (crossing of `j`),
`h_i(u_j) < h_j(u_j) = 4M`; since `h_i` has a single transverse crossing
and `h_i → +∞`, the set `{h_i > 4M}` is `(u_i, ∞)`, forcing `u_j < u_i`. ∎
*(Audit 6.6; counter-audited, ordering step completed via saturation.)* — *Audit 6.6; counter-audited*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: k=4 canonical shadow-root ordering (§6.6) (U-1652, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)

### U-1804 · Remark E — what strictness buys
**Remark E (what strictness buys).** Unchanged from v1: definiteness of
`L_0`; `N_k(0) > 0`; `u_phys > 0`. The boundary costs exactly strictness,
per Remark B. — *Unchanged from v1*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

### U-1741 · Transfer of (GS) to charge parameters N_i · 🔧 shelf
On the open set `N_i!=0`, the map

```text
(N_1,...,N_k) -> (a_1,...,a_k)
```

is finite étale. The inverse image of `B_GS` is therefore a nonempty Zariski-open subset of the charge-parameter space. Thus (GS) holds for generic `N` for every `k>=3`.

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`


## Definitions

### U-1609 · Critical-value difference h · 🔧 shelf
define the critical-value difference

```text
h = c_P-c_Q = sum_i w_i-sum_i z_i.            (6.2)
```

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1671 · Multiquadratic curve X_a · 🔧 shelf
Let `X_a` be the smooth projective multiquadratic curve with function field

```text
C(u)(sqrt(u+a_1),...,sqrt(u+a_k)).
```

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-0452 · NS-007 Subobject/degeneration
Wall restriction, branch collision (two mechanisms: sheet-collision sub-balances + critical-sheet `sum eps_i/w_i = 0` [v0.2, E-008]), channel shutoff. [v0.3, audit] Chamber restriction: the critical-sheet mechanism exists in the broader discriminant geometry but is ABSENT from strict-chamber axial crossings (E-013 saturation) — chamber multiplicity is collision-only — *LEAD*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`
- *restatement*: Two discriminant mechanisms (U-1779, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1683 · Parameter space B · 🔧 shelf
Let `B` be the open parameter space on which

```text
a_i != 0,
a_i != a_j for i != j,
```

and, for even `k`, every balanced infinity coefficient

```text
sum_i eta_i a_i
```

is nonzero.

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1789 · Physical root u_phys (monotone-selection definition) · 🔧 shelf
The **physical root** `u_phys > 0` is the unique solution of `g(u) := s_{(+,...,+)}(u) = 4M` on `u >= 0` (strict monotonicity of `g`; audit 4.1 PASS). — *audit 4.1 PASS*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: Setup and physical root (§4.1) (U-1714, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)
- *restatement*: Physical root existence and uniqueness on the axis (U-1767, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-0851 · REM-001
Distinguished physical branch inside a finite algebraic cover [v0.3 NARROWED: chamber + oriented ray select the branch spectrally (first exit, E-012); the recurring lost datum is now precisely the PHYSICAL INTERPRETATION of that selection — which ray, why, and what the selected branch means] — *EVIDENCE — narrowed, not dissolved*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1800 · Remark A — matricial deck avatar (parity grading of the spectral problem)
**Remark A (matricial deck avatar — now load-bearing).** `X_all = σ_x^{⊗k}`
realizes `τ : m → -m` by conjugation; the pencil's `Ad(X_all)`-even part is
`L_0`, odd part `m·Z`. In v1 this was decoration; in v2 it is the engine of
R5b: **the deck involution is the parity grading of the spectral problem**,
and the mass fiber is the singular-value spectrum of the odd block in the
even metric. Feeds Branch B item 3 and Branch F. — *now load-bearing*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: Matricial avatar of the deck involution (U-1764, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1744 · Universal finite critical locus C · 🔧 shelf
The universal finite critical locus is the hypersurface

```text
C = {C_1=0} subset Y.                         (3.2)
```

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`


## Notations

### U-1754 · C · 🔧 shelf
Distinguished real or hyperbolic chamber [v0.3: in the founding family, C is REPRESENTABLE — identically the definiteness/hyperbolicity region of the pencil (E-012 Lemma A); as reality-datum it is not extra data] — *EVIDENCE*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1606 · Core variables a_i, w_i, sigma · 🔧 shelf
a_i = N_i^2,
w_i^2 = u+a_i,
sigma = w_1+...+w_k.

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1784 · Hypotheses (H1), (H2) · 🔧 shelf
Hypotheses **(H1)** `N_i != 0`, **(H2)** `N_i^2 != N_j^2` are invoked only where flagged.

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

### U-1790 · Pointwise setup notation (w_i, s_eps, a_eps, Phi_k, D_k) · 🔧 shelf
w_i(u) = sqrt(u + N_i^2)        (real branch, u >= -min_i N_i^2),
s_eps(u) = sum_i eps_i w_i(u),   a_eps = sum_i eps_i            (imbalance),
Phi_k(m, M) = product_{eps} (4M - s_eps(m^2)) = N_k(m^2),
D_k = 2^k (k odd),  2^k - binom(k, k/2) (k even);  deg_u N_k = D_k/2.

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

### U-1772 · s_phys · 🔧 shelf
Physical branch or section-selection rule [v0.3: in the founding family the RULE is spectral (first exit / least root, E-012); the datum that is not representable is the rule's physical MEANING] — *LEAD*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`


## Formulas

### U-1610 · Critical-value gradient in parameter coordinates · 🔧 shelf
In coordinates on the parameter space,

```text
partial c_P/partial a_i = 1/(2w_i(P)).         (5.2)
```

This formula is the separation mechanism.

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1621 · Differential of h · 🔧 shelf
By (5.1),

```text
d h
 = (1/2) sum_i (1/w_i-1/z_i) da_i.            (6.3)
```

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1622 · Differential of the critical value · 🔧 shelf
Therefore the differential of the critical value is

```text
d c_P
  = (1/2) sum_i da_i/w_i(P).                  (5.1)
```

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1633 · First derivative of sigma (C_1) · 🔧 shelf
d sigma/du
  = (1/2) C_1,

C_1 = sum_i 1/w_i.                            (2.1)

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1642 · Generalized-eigenvalue / Rayleigh-quotient formula for u_phys (§6.4) · 🔧 shelf
Set ```text S = L_0^(-1/2) Z L_0^(-1/2). ``` The positive `m`-roots are reciprocals of the positive eigenvalues of `S`. Since the physical root is the least positive root, ```text m_phys = 1/lambda_max(S), u_phys = 1/lambda_max(S)^2. ``` Equivalently, ```text lambda_max(S)   = max_{v != 0} (v^T Z v)/(v^T L_0 v),  u_phys   = [max_{v != 0} (v^T Z v)/(v^T L_0 v)]^(-2). ``` — *exact certified-selection route requested in the R5 queue*

Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`
- *restatement*: First-exit / spectrahedral selection formula (R4) (U-1635, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)

### U-1094 · Leading-coefficient law lc(N_k) · 🔧 shelf
lc(N_k) = (-1)^(2^(k-1) - b_k) * (16 M^2)^(b_k) * product_{s_eps > 0} s_eps^2. — *ESTABLISHED 07-10*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`
- *special-case*: (B-2) Leading-coefficient law (U-1780, `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`)
- *special-case*: Odd/even-k leading coefficient values (U-1139, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1128 · NPS planar degree law D_k · 🔧 shelf
D_k = 2^k                              if k is odd,
D_k = 2^k - binom(k,k/2)               if k is even. — *imported (Nie-Parrilo-Sturmfels)*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`
- *restatement*: Axial mass-norm degree deg_u N_k (U-0888, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)
- *restatement*: Definition of delta_k by parity (U-1614, `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`)
- *special-case*: Degree table k=1..6 (U-0944, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1766 · Pencil-rank cross-check of degree counts · 🔧 shelf
Both counts now carry an independent pencil re-derivation: `deg_m Phi_k = rank Z = D_k` and `deg_u N_k = rank C = D_k/2` (entry R5 v2, R5a/R5b) — consistency cross-checks, flagged as such. — *[v1.4]*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1688 · Physical-root sensitivity formulas (§6.7) · 🔧 shelf
Implicit differentiation of ```text sum_i sqrt(u_phys+N_i^2)=4M ``` gives ```text partial u_phys / partial M   = 8 / sum_i 1/w_i(u_phys) > 0,  partial u_phys / partial N_j   = -2 N_j / [w_j(u_phys) sum_i 1/w_i(u_phys)]. ``` Thus the selected mass-square root increases strictly with `M` and decreases as a fixed-sign charge magnitude increases. These formulas provide condition numbers for certified numerical continuation. — *condition numbers for certified numerical continuation*

Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

### U-1792 · R5b — spectral factorization formula of N_k(u) via singular values of T · 🔧 shelf
N_k(u) = det(L_0) · product_{j=1}^{D_k/2} ( 1 - u·σ_j(T)^2 ),

the product over the **nonzero singular values of `T`, with multiplicity**. — *Audit 6.1, 6.5; counter-audited*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: R5b(2) — root multiplicity equals singular-value multiplicity (U-1793, `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`)
- *restatement*: Parity-block/singular-value factorization consequences (§6.1) (U-1685, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)

### U-1797 · R5c-3 — Sensitivity / condition-number formulas · 🔧 shelf
**R5c-3 (Sensitivity / condition numbers).** Implicit differentiation of
`g(u_phys) = 4M`:

∂u_phys/∂M   =  8 / Σ_i (1/w_i(u_phys))  >  0,
∂u_phys/∂N_j = -2 N_j / [ w_j(u_phys) · Σ_i (1/w_i(u_phys)) ].

The selected mass-square root increases strictly in `M` and decreases as a
fixed-sign charge magnitude grows; these are the condition numbers for
certified numerical continuation. *(Audit 6.7; verified.)* — *Audit 6.7; verified*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`

### U-1711 · Second derivative of sigma (C_3) · 🔧 shelf
d^2 sigma/du^2
  = -(1/4) C_3,

C_3 = sum_i 1/w_i^3.                          (2.2)

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-1718 · Slot-operator eigenvalue spectrum (§4.2) · 🔧 shelf
each slot operator has eigenvalues ```text ±sqrt(x^2 + (y-N_i)^2). ``` — *PASS, with citation/sign-convention repair*

Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`


## Constructions

### U-1679 · Off-diagonal ordered-pair scheme · 🔧 shelf
Form the off-diagonal ordered-pair scheme

```text
P = (R x_{B_1} R) minus diagonal.              (6.1)
```

It is finite étale over `B_1`.

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`

### U-0547 · R6/R7 hypothesis ↔ failure-locus dictionary · 🔧 shelf
Table mapping (H1) d_i squarefree fails at N_i=0 (degenerate channel, k->k-1 reduction); (H2) d_i pairwise coprime fails at N_i^2=N_j^2 (focal coincidence, certified strata (1,4), (1,2)+cubic); Lemma 1 under specialization fails at sub-balance varieties = sheet-collision components of Disc_u N_k; m=0 fiber = finite ramification divisor of W/K (signed axial-contact divisor), all-plus component = static BPS/extremal contact.

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1770 · Rank-drop dictionary for the LMI pencil · 🔧 shelf
Rank-drop dictionary started: locus 3 on the axis = repeated singular value of T; boundary of Cham = λ_min(L_0) = 0; m = 0 fiber = the even/odd block split itself. — *[v1.4]*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1698 · Recommended R5a–R5e theorem/corollary/proposition structure · 🔧 shelf
```text Theorem R5a — Definite-pencil result   chamber = definiteness;   axial m-polynomial is real-rooted;   degree and inertia.  Corollary R5b — Equivariant spectral quotient   parity-block/singular-value factorization;   all u-roots positive;   alternating coefficient signs.  Theorem R5c — Signed-sheet saturation and physical selection   one transverse crossing per positive-imbalance sheet;   no other crossings;   physical root is unique least root;   generalized-eigenvalue/first-exit formula.  Corollary R5d — Four-channel global simplicity   under H2, all five roots are simple everywhere in the strict chamber;   charge magnitudes canonically order the four shadow roots.  Proposition R5e — Generic higher-k collision locus   generic simplicity from the nonzero discriminant;   every chamber multiple root is an inter-sheet collision;   no critical-sheet tangency occurs on the strict axial slice. ``` — *strongest paper structure; recommended restructuring*

Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

### U-1715 · sign-conjugate Nie--Parrilo--Sturmfels pencil $L(m)$ and mass chamber $\Cham$ · 🔧 shelf
Let $X_i,Z_i$ be Pauli matrices acting in the $i$th tensor slot and put \[ L_0=4MI+\sum_iN_iX_i,\qquad Z=\sum_iZ_i,\qquad L(m)=L_0-mZ. \] This is the sign-conjugate form of the Nie--Parrilo--Sturmfels pencil, with \[ \det L(m)=N_k(m^2). \] Define \[ \Cham=\left\{(M,N):4M>\sum_i|N_i|\right\}. \]

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
- *special-case*: Strict physical chamber Cham (U-1806, `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`)

### U-1745 · Universal parameter space Y and map q · 🔧 shelf
Work on

```text
Y = A^1_u x (G_m)^k_w
```

with the parameter map

```text
q:Y -> A^k_a,
q(u,w)_i = w_i^2-u.                           (3.1)
```

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`


## Worked-Results

### U-0917 · Collision classification and certified strata
the sheet-collision components of the discriminant are the signed sub-balance varieties sum_{i in D} sigma_i w_i = 0 ... Among the real sheets of the physical chamber these reduce to focal coincidences N_i^2 = N_j^2; certified factorizations: all-equal charges ⇒ (simple physical)(quadruple shadow) — pattern (1,4); one pair equal ⇒ multiplicities (1,2)+(irreducible cubic). Complex sub-balance loci (e.g. w_1 = w_2 + w_3) exist off the real chamber and are the braid generators for the monodromy campaign (R9/Q1). Degeneration lattice = partition lattice of the focus set, with the physical sheet always outside it. — *strata ESTABLISHED by run; v1.3 SCOPE CORRECTION*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1781 · Distinct-charge witness (3,1,2,3,4)
**Distinct-charge witness (replacement).** `(M, N) = (3, 1, 2, 3, 4)`:
`4M = 12 > 10 = Σ|N_i|`, (H1)/(H2) hold. Queued Cella certificate: exact
Sturm-sequence or rational-interval isolation of the five roots (a
floating-point pre-read shows five separated positive roots; per the
aperture doctrine the float is the scout, and only the exact certificate
will be banked). — *floating-point pre-read (not yet exact-certified)*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: Exact interval isolation at (3,1,2,3,4): five simple positive roots (U-1758, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1756 · E-012 · 🔧 shelf
R5 package: strict chamber = definiteness region of the axial pencil (exact identity); every mass-square root real and STRICTLY POSITIVE; deck involution = parity grading, `N_k(u) = det(L_0)·prod_j(1 - u σ_j(T)^2)`; physical root = unique least root; exact selection `u_phys = λ_max(S)^{-2} = ||T||^{-2}` (Rayleigh / first spectrahedral exit); strict coefficient alternation; sensitivity/condition-number formulas — *PROVED*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`
- *earlier-conjecture*: E-007 (U-0964, `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`)
- *earlier-conjecture*: Rigid-convexity consequence on the strict chamber (U-1204, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1757 · E-013 · 🔧 shelf
Sheet saturation: every positive-imbalance sheet crosses exactly once, transversely; no other sheet crosses; every strict-chamber multiple root is an inter-sheet COLLISION (critical-sheet mechanism void on the strict axial chamber). `k = 4`: GLOBAL simplicity under (H2) alone + canonical shadow ordering by charge magnitude. Exact (1,4) degeneracy certificate `N_4 = 2^30(3-u)(15-u)^4` at `(2,1,1,1,1)` — *PROVED*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-1782 · Exact degeneracy witness (2,1,1,1,1) — factorization pattern (1,4)
**Exact degeneracy witness (retained, repurposed).** The point
`(M, N) = (2, 1, 1, 1, 1)` lies in `Cham` but violates (H2). Grouping the
sixteen sheets by imbalance (`a ∈ {±4, ±2, 0}` with multiplicities
`(1,1,4,4,6)`) gives the **exact** factorization

N_4(u) = 2^30 · (3 - u) · (15 - u)^4,
u_phys = 3 (simple),     u_shadow = 15 (multiplicity 4),

independently re-verified symbolically in the counter-audit. This is an
exact certificate of Branch E's all-equal stratum pattern **(1, 4)** — the
first fully explicit instance — and a live demonstration of R5d's
contrapositive (four (H2)-violations ⇒ fourfold shadow collision). It
cannot certify simplicity; it certifies the degeneracy lattice. — *independently re-verified symbolically in the counter-audit*

Source: `cella:docs/files/LOG_ENTRY_R5_total_reality_v2.md`
- *restatement*: specialization guardrail: $(M,N_1,N_2,N_3,N_4)=(2,1,1,1,1)$ (U-1719, `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`)
- *restatement*: Equal-charge degeneracy witness (R3) (U-1630, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)
- *restatement*: Exact (1,4) degeneracy certificate at (2,1,1,1,1) (U-0754, `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`)

### U-1691 · Promotion ruling summary
```text Core theorem R5(i)-(iv):       PASS Generic-simplicity clause (v): PASS AFTER WORDING REPAIR Draft as written:              REVISE E-012 enactment:               GO AFTER REQUIRED REVISIONS PRED-003:                      CONFIRM, strengthened to strict positivity OBJ-004:                       COMPLETE after revision THM-005 native-theorem count:  DO NOT RATIFY FROM R5 ALONE CAND-001 stage:                HOLD AT S2 ``` — *Promotion ruling*

Source: `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`

### U-1749 · Witness point showing C_3 not identically zero
take

```text
w_1=...=w_{k-1}=1,
w_k=-1/(k-1).
```

Then

```text
C_1 = (k-1)-(k-1) = 0,

C_3 = (k-1)-(k-1)^3
    = (k-1)(1-(k-1)^2) != 0                  (4.1)
```

for every `k>=3`.

Source: `cella:docs/files/GS_GENERIC_MORSE_LEMMA_PROOF_2026-07-10.md`


## Predictions

### U-1765 · Open: separate horizon swap / entropy-sign / charge-sign actions
Separate horizon swap, simultaneous entropy-sign reversal, and charge-sign actions. OPEN; [v1.4] the matricial avatar supplies the concrete arena (spin-flip vs slot-wise sign actions on the pencil). — *OPEN*

Source: `cella:docs/files/GALOIS_K_ELLIPSE_RESEARCH_MAP_v1_4.md`

### U-1769 · PRED-003
All generic mass-square roots are real/nonnegative in the strict physical chamber — *CONFIRMED [v0.3] — STRENGTHENED: all roots (not just generic) real and STRICTLY POSITIVE; `N_k(0) = det L_0 > 0`*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`
- *restatement*: Theorem R5(iii) — strict positivity of every u-root (U-1735, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)
- *earlier-conjecture*: PRED-003 status strengthening (U-1689, `cella:docs/files/AUDIT_REPORT_R5_TOTAL_REALITY_AND_LEDGER_v0_2.md`)


## Named-Constructions

### U-1836 · parity block decomposition of the pencil · 🔧 shelf
Let $X_{\mathrm{all}}=\sigma_x^{\otimes k}$. It commutes with $L_0$
and anticommutes with $Z$. In its two eigenspaces,
\[
L_0=\begin{pmatrix}A&0\\0&B\end{pmatrix},\qquad
Z=\begin{pmatrix}0&C\\C^{\mathsf T}&0\end{pmatrix},
\qquad A,B\succ0.
\]
Set $T=A^{-1/2}CB^{-1/2}$. — *(definitional setup, no status tag)*

Source: `cella:archive/Reference_Material/papers/current/DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1.tex`
