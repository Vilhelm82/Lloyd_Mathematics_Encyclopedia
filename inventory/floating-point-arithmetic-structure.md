# Inventory — Arithmetic structure of floating-point rounding

_45 consolidated items (9 duplicate/restated units folded in as cross-references). Itemised, lookup-oriented companion to the [subject article](../subjects/floating-point-arithmetic-structure.md)._

[← master inventory](../INVENTORY.md) · [subject article →](../subjects/floating-point-arithmetic-structure.md)


## Theorems

### U-1004 · Explicit Diagnostic Limitations (The Degeneracy Proof)
Beyond window-count fragility, adversarial stress-testing reveals that the diagnostic threshold is mathematically porous to specific hybrid structures, specifically $f(x) = \log^2(x)$ and $f(x) = \sqrt{x} \log(x)$. Asymptotic Taylor analysis proves that the instantaneous local scaling exponent of these functions decays as $O(1/t)$ where $t = \log(1/f)$. This constitutes a **proven topological degeneracy**: inside the finite dynamic range of binary64, this decay is information-theoretically indistinguishable from an algebraic branch plus a slow power-law correction ($M_A$). — *proves; proven topological degeneracy*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`
- *restatement*: A bounded blind spot of the AIC/BIC harness (U-0765, `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`)

### U-0784 · Precision-scaling separation test (thm:precision-separation, Theorem 2) · 🔧 shelf
Suppose measurements at precision $p$ and path $k$ have $R_{p,k}(f)=(a+u_p b_k)f^{\alpha-1}L(f)(1+o(1))+o(u_p f^{\alpha-1}L(f))$, with $a$ the path-invariant geometric amplitude and $b_k$ the path-dependent conditioning amplitude. Then the measured branch amplitude $C_{p,k}:=\lim_{f\to0^+}R_{p,k}(f)/(f^{\alpha-1}L(f))$ satisfies $C_{p,k}=a+u_p b_k$, and with $\ge2$ distinct precisions $a,b_k$ are identifiable per path by a linear fit in $u_p$. — *verified, eval-layer (R^2=1.0)*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0786 · Robust branch transfer law (thm:robust-transfer, Theorem 1) · 🔧 shelf
Assume $g$ has the controlled branch expansion \eqref{eq:controlled-branch}. Let $\eta(f):=\delta f/f$ and assume $\eta(f)\to0$ as $f\to0^+$. Then
\begin{equation}\label{eq:finite-difference-transfer}
    \frac{\Delta_{\delta f}g(f)}{\delta f}
    =c f^{\alpha-1}L(f)\left(\alpha+\frac{DL}{L}+o(1)+O(\eta(f))\right),
\end{equation}
and, since $\alpha\ne0$, $T_{\delta f}(f)\sim|\alpha c| f^{\alpha-1}L(f)$ as $f\to0^+$, with limiting log--log transfer slope $\lim_{f\to0^+}D\log T_{\delta f}(f)=\alpha-1$. — *proven (chain rule); verified eval-layer*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-1246 · The $c_2$ Integer-Lattice Property · 🔧 shelf
The $c_2$ integer-lattice theorem states that the reassociated form $c_2 = \text{round}(V_n + (x_{\text{term}} - 1))$ lands exactly on an integer multiple of $\text{ulp}(f)$. The scope is mathematically explicit: it holds for the normal range ($f \ge 2^{-1021}$). For $n=2$, the bound is tight ($|j| \le 1$). For $n=3$, the observed rank expands, demonstrating that universality is structural while rank is route-dependent. — *theorem (scope explicit; n=2 bound tight)*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`
- *restatement*: c2 integer-lattice, n=2 (thm:c2, Substrate Theorem) (U-0767, `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`)

### U-1249 · Theorem 2: The F1 Instrument Artifact and Open Precision-Scaling Boundaries
The previously asserted collapse of the precision-scaling diagnostic ($R^2$ departure) on the F1 path is not a substrate boundary, but an instrument artifact. Sandbox multi-precision tracing confirms that the verification oracle (`decimal_50` and `float128`) simply reached its intrinsic noise floor. However, this does not establish that the precision-scaling manifold is mathematically continuous across the full normal range. For the SR, Schwarzschild, and Pure Algebraic fixtures, the forward F1 residual scales exactly to zero at these analytical limits—meaning the diagnostic fit degenerates because there is no signal to measure. Furthermore, the critical F2 path—where the open $b_k \neq 0$ Sterbenz-region sub-claim lives—has not yet been fully measured. The exact mathematical boundaries of the separation manifold inside the Sterbenz region therefore remain strictly open. — *Theorem 2; confirmed (instrument artifact); remains strictly open (Sterbenz-region boundary)*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

### U-1776 · Theorem 4.1.1: The Subnormal Square-Root Identity · 🔧 shelf
While proportional scaling collapses, the structural preservation of the input operand for $n=2$ becomes absolute. It is mathematically guaranteed that for all subnormal inputs $f < 2^{-1022}$, the canonical square-root round-trip yields $V_2 \equiv f$ exactly. Because the intermediate root $R < 2^{-511}$ evaluates in the normal range, its maximum absolute rounding error is bounded by $2^{-565}$. The continuous error upon squaring ($2r\delta < 2^{-1075}$) is strictly smaller than the subnormal round-to-nearest-even threshold ($0.5 \cdot 2^{-1074}$). Consequently, the subnormal truncation perfectly annihilates the continuous error, resulting in a strict zero-residual identity ($j=0$) everywhere below the normal boundary. — *mathematically guaranteed*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`
- *restatement*: Subnormal square-root identity (U-0797, `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`)


## Propositions

### U-1134 · Observation 3 (Formerly Theorem 3): Cross-Fixture Lattice Alignments
The lattice grain patterns observed across algebraic fixtures (e.g., the 0.5 grain in transformed-operand fixtures and the 0.25 grain in identity-operand fixtures) are not independent universal mathematical laws. Rather, they are empirical artifacts stemming directly from **The $c_2$ Integer-Lattice Property**. Because exact subtraction (via BACL) absorbs localized operation rounding within the normal range, the residual projections naturally align to these specific grid spacings depending on the chosen route. Therefore, the cross-fixture consistency is a symptom of the underlying lattice invariants, not a distinct theorem of universality. — *Formerly Theorem 3, now Observation (downgraded from 'universal' theorem status)*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`
- *restatement*: Consequence: the lattice grain is derived, not merely observed (U-0769, `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`)

### U-0457 · Observation 4: Topological Decoupling at the Subnormal Boundary
The scaling invariance supporting the precision-scaling manifold is strictly bound to the normal range ($f \ge 2^{-1022}$). When operands cross into the subnormal regime, the mathematical topology changes. Sandbox traces confirm that while the proportional binade scaling collapses (and the log-log separation diagnostic becomes mathematically invalid), the residual structure maps directly onto the uniform subnormal grid ($2^{-1074}$). — *Observation; confirmed*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

### U-0799 · Two-term finite-window bias (prop:bias) · 🔧 shelf
If $g(f)=g_0+c f^\alpha(1+a f^\rho+O_2(f^{\rho+\epsilon}))$ with $\alpha\ne0,\rho>0,\epsilon>0$, then for $\delta f/f=o(f^\rho)$,
$D\log|g'(f)|=\alpha-1+\frac{a\rho(\alpha+\rho)}{\alpha}f^\rho+O(f^{2\rho})+O(f^{\rho+\epsilon})$.

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`


## Lemmas

### U-0776 · Exponent-only non-identifiability (lem:nonident) · 🔧 shelf
If $R(f)=C f^{\alpha-1}L(f)(1+o(1))$, then from the exponent and total amplitude $C$ alone one cannot uniquely split $R$ into geometric and arithmetic-conditioning components of the same exponent: any $C=A+B$ fits.

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0790 · Sterbenz, restated (lem:sterbenz) · 🔧 shelf
For IEEE~754 floats $a,b$ of the same precision with $a/2\le b\le 2a$, the difference $a-b$ is computed exactly.

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`


## Corollarys

### U-0927 · Corollary 1: Top-Down Lattice Pre-Alignment · 🔧 shelf
In finite-precision algebraic chains, delaying catastrophic cancellation preserves the BACL invariant. If a chain contains an exact Sterbenz subtraction that drops the operand into a lower binade, performing it *early* (e.g., $V_n - 1$) misaligns the preserved absolute error from subsequent operations, fracturing the residual lattice. Conversely, reassociating the chain to absorb local rounding in the highest active binade (e.g., $x - 1$) structurally pre-aligns the operands. The final cancellation is therefore governed by BACL, resulting in a strict integer-lattice footprint. — *Corollary*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

### U-0785 · Pure algebraic branch (cor:pure-algebraic) · 🔧 shelf
If $g(f)=g_0+c f^\alpha+O_2(f^{\alpha+\rho})$ with $c\ne0,\alpha\ne0,\rho>0$ (where $h=O_2(f^\mu)$ means $h^{(k)}=O(f^{\mu-k})$, $k=0,1,2$) and $\delta f/f\to0$, then $D\log T_{\delta f}(f)=\alpha-1+O(f^\rho)+O(\delta f/f)+o(1)$.

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`


## Definitions

### U-0890 · Binade-Aligned Cancellation Lattice (BACL) Invariant · 🔧 shelf
For normal floating-point numbers $a, b \in \mathbb{F}^+$ where $\text{ulp}(a) \ge \text{ulp}(b)$, the exact real difference satisfies $a - b = j \cdot \text{ulp}(b)$ for some integer $j \in \mathbb{Z}$. Subtraction within a structured binade hierarchy naturally collapses into an integer-lattice grain. — *verified substrate fact*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`
- *restatement*: BACL invariant (thm:bacl, Substrate Theorem) (U-0766, `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`)

### U-0770 · Controlled branch expansion (def:controlled-branch) · 🔧 shelf
A branch observable has controlled exponent $\alpha$ if
\begin{equation}\label{eq:controlled-branch}
    g(f)=g_0+c f^{\alpha}L(f)(1+r(f)),
    \qquad c\ne0,\quad \alpha\ne0,
\end{equation}
where $L(f)>0$ is $C^2$ on $(0,\varepsilon)$ and slowly varying in logarithmic scale, $DL/L\to0$ and $D(DL/L)\to0$ as $f\to0^+$, and the remainder is controlled by $r\to0,\ Dr\to0,\ D^2r\to0$. The pure algebraic case is $L\equiv1$.

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0778 · Four-form classification (F1, F2, F3, F4) · 🔧 shelf
Each fixture is evaluated through four algebraically-equivalent routings of the identity $R^n-f=0$ ($R=\sqrt[n]{f}$); all four are algebraically zero, so non-zero values are arithmetic-path residuals:
\[
F_1:=R^2-f_{\mathrm{direct}},\quad
F_2:=R^2-1+x_{\mathrm{term}},\quad
F_3:=R-\sqrt{f_{\mathrm{direct}}},\quad
F_4:=R-\sqrt{f_{\mathrm{alt}}}.
\]

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-1558 · The Information Loss Function (Backward Navigation) · 🔧 shelf
Independent of the forward evaluation boundaries, the backward navigation graph across the exact subtraction node carries an irreducible width. At input binade index $k$, any attempt to invert the Sterbenz node forces an interval-bounded preimage whose relative uncertainty ($\Delta f / f$) scales exactly by $2^{W(k)}$, where $W(k) = \min(53, -\lfloor \alpha k + \log_2|c| \rfloor)$. This establishes a formal information-theoretic boundary on trace invertibility without asserting uninterrupted continuous geometry for the forward precision-scaling evaluation. — *establishes a formal information-theoretic boundary*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`
- *restatement*: Information-loss function W(k) (U-0780, `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`)


## Notations

### U-0788 · Status vocabulary · 🔧 shelf
A recurring status vocabulary is used throughout, displayed in grey brackets after each empirical claim: \status{proven} (derived and reproduced with zero counterexamples on the stated scope), \status{verified, eval-layer} (reproduced by running code, but a measurement/observation rather than a substrate derivation), \status{partial} (core holds, a sub-claim open), \status{open}, and \status{refuted}.

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`


## Formulas

### U-0775 · Exact-rational re-measurement of Sterbenz-region b_k · 🔧 shelf
Re-running the $F_2$ Sterbenz-region probe with residuals carried as exact rationals (\texttt{Fraction}) escapes that floor: $97\%$ of Sterbenz cells then yield $\ge2$ distinct nonzero residuals, and the fit gives
\[
b_k^{\text{Sterbenz}}=0.720\ (R^2{=}1.0),\qquad b_k^{\text{regular}}=0.400\ (R^2{=}1.0),\qquad \text{ratio }1.80.
\]
This \textbf{refutes} the vanishing prediction by exact measurement. \emph{However}, at every tier the F2 Sterbenz residual sits at that tier's own rounding floor ($\text{residual}/u_p\in\{0,\pm1\}$, $\sim59\%$ exactly zero, parity-random sign), so $\text{RMS}\propto u_p$ by construction and $b_k$ here measures the \textbf{unit-roundoff floor coefficient}, not an emergent substrate boundary. — *verified, eval-layer*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-1762 · First-order scaling law for $c_2$ lattice rank vs. root degree · 🔧 shelf
The first-order scaling law predicts that $|j|_{\text{max}} \approx O(n \cdot \epsilon_{\text{root}})$. — *predicts*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`


## Constructions

### U-0774 · directional_alpha_probe primitive · 🔧 shelf
The \texttt{directional\_alpha\_probe} primitive (Task~018) composes the slope fit with a typed-stratum classifier, recovering $\alpha$ to $\sim10^{-10}$ on clean cases and refusing cleanly when transfer evidence is cancellation-dominated.

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-1122 · Nested-Window Bias Model · 🔧 shelf
To separate pure fractional exponents from slow non-algebraic divergence, V5 implements a nested-window diagnostic modeling the finite-window bias $s(f) = s_\infty + B f^\rho$. This multi-model harness successfully isolates the true algebraic invariant ($s_\infty$) and explicitly rejects iterated-logarithm drift via a strict stability gate. However, this gate is **window-count fragile**: adversarial probing reveals it requires a minimum depth of $n_{\text{windows}} \ge 3$ to successfully reject certain essential structures (e.g., Fixture E), below which it produces false STABLE readings. — *successfully isolates; window-count fragile (adversarial probing)*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`
- *restatement*: Nested-window diagnostic (U-0781, `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`)


## Worked-Results

### U-0772 · Cross-fixture extension of sub-lattice dominance, with corrected prediction
$c_2$ dominates $c_1$ on lattice class in all four fixtures (byte-stable artifact). The campaign's \emph{stronger} pre-registered prediction --- that $c_1$ be specifically half/quarter-integer in all four --- is \textbf{false}: $c_1$ is quarter-integer only in Schwarzschild and is ``irregular'' in SR, pure algebraic, and cube-root. Only the weaker statement (``$c_2$ dominates $c_1$ on lattice class in all four'') is carried. — *verified, eval-layer; one sub-prediction refuted*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-1755 · Derived Combinatorial Property of the Subnormal Cube Root
In stark contrast to the $n=2$ identity, the subnormal cube-root round-trip ($n=3$) produces a strictly asymmetric residual lattice, mapping predominantly (~98.7%) to the integer set $\{-4, \dots, +1\} \cdot 2^{-1074}$, with localized excursions spanning $\{-7, \dots, +3\}$ depending on the exact `numpy.cbrt` implementation evaluated. This is a mathematically bounded consequence of the convex error amplification of the inverse derivative ($3R^2$) interacting with the uniform subnormal grid. — *mathematically bounded consequence*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`
- *restatement*: Subnormal cube-root combinatorics (U-0796, `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`)

### U-0970 · Empirical Reality Check ($n=4$)
Sandbox multi-precision traces for quartic fixtures reveal a perfectly clean integer lattice (0.25 residual grain, strictly bounded), demonstrating no immediate rank expansion or shattering at $n=4$. This cleanliness is a structural artifact of operation composition: the V4 substrate evaluates quartic roots via composed square roots (`sqrt(sqrt(f))`). Because IEEE 754 guarantees exact rounding for the native `sqrt` operation, the cascading truncation error is tightly minimized, artificially preserving the BACL invariant deeper into the chain. — *Empirical Reality Check*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

### U-0777 · F1/F2 common-mode structure
$F_1$ and $F_2$ are computed from the bit-identical $R^2$ operand (confirmed in fixture source and by \texttt{.hex()} equality, all four fixtures). Hence $F_1-F_2=(1-x_{\mathrm{term}})-f_{\mathrm{direct}}$, in which $R^2$ cancels: exactly in real arithmetic (so the difference is $R$-independent), and in float64 \emph{to within one unit in the last place} (exact at $\sim40$--$45\%$ of cells, sub-ULP $\le1.11\times10^{-16}$ elsewhere). $F_4$ uses a distinct operand $f_{\mathrm{alt}}\ne f_{\mathrm{direct}}$, so its round-off is form-specific. — *verified, eval-layer*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0779 · Higher radical degrees are grid-conditioned, not bounded
The integer-lattice property itself (zero non-integer residuals) is grid-independent and holds for $n\ge3$. The \emph{rank} (the spread of $|j|$) is route- and grid-dependent: on a fixed grid, \texttt{numpy.cbrt}\,+\,float64 cubing produces a markedly wider $|j|$ spread than \texttt{pow}$(\cdot,1/3)$ (a robust qualitative route signature), but the specific maximum is an artifact of the grid --- on the audit's hybrid grid $\max|j|=7$ for \texttt{numpy.cbrt} vs.\ $2$ for \texttt{pow}, whereas a plain dense \texttt{linspace} gives $8$ and a denser grid $11$. The paper therefore states the \emph{route ordering} (\texttt{numpy.cbrt} rank $\gg$ \texttt{pow} rank) as the finding, and does \textbf{not} treat any particular $\max|j|$ as a bound. — *verified, eval-layer*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0783 · Parity trap
On the $V_n<1$ side of the constraint, the late-reassociation residual takes only $\{-\tfrac12,0,+\tfrac12\}\,\mathrm{ulp}(1)$ with a large fraction exactly at $\pm\tfrac12\,\mathrm{ulp}(1)$ ($5075/10000$ in one run), whereas the $V_n>1$ side takes $\{-1,0,+1\}\,\mathrm{ulp}(1)$ with none at half-ulp --- a strictly one-sided half-ulp clustering driven by parity, reproduced across all four fixtures. — *verified, eval-layer*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0787 · Route-optimality inversion
The Late-vs-Early reassociation optimum crosses over at the Sterbenz boundary --- Late reassociation wins on lattice burden inside the Sterbenz region, Early outside --- in all four fixtures, stable across grid density (hence a fixed lattice property, not resampling noise). This is a binary64-only lattice-burden phenomenon (cf.\ Observation~\ref{obs:sublattice}), \textbf{not} a precision-scaling boundary; earlier conflation of the two is corrected here. — *verified, eval-layer*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0791 · Sterbenz-exact boundary and directional density bias data
The $F_2$ chain begins with $R^n-1$, which is Sterbenz-exact when $R^n\ge1/2$: Schwarzschild $r\ge4$; SR $\beta\le1/\sqrt2$; pure algebraic $x\le1/2$; cube-root $x\le1/2$. The directional density of $F_2$ firings is biased toward the Sterbenz-exact half-space; reproduced per-side counts: Schwarzschild boundary $r=4.0$: below $6/0.054$, above $22/0.880$, bias above (Sterbenz side); SR boundary $\beta=1/\sqrt2$: below $86/0.896$, above $9/0.220$, bias below; Pure algebraic boundary $x=0.5$: below $55/0.797$, above $9/0.132$, bias below; Cube-root boundary $x=0.5$: below $65/0.942$, above $33/0.485$, bias below. — *verified, eval-layer*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0798 · Synthetic validation of transfer law on V4 primitives
On the synthetic family $g(f)=c f^\alpha$, calling the V4 primitives reproduces the predicted slope $\alpha-1$ to $\sim10^{-11}$. The four headline digit strings below were reproduced bit-for-bit by running the current primitives on the canonical grid $f\in\{10^{-6},\dots,10^{-1}\}$, $\delta f/f=10^{-6}$ (revalidation cluster~B). [Table: $\alpha=0.5$ predicted $-0.5$ measured $-0.500000000021128$, $R^2=1.0$; $\alpha=1.5$ predicted $+0.5$ measured $+0.499999999988428$; $\alpha=2.0$ predicted $+1.0$ measured $+1.000000000001573$; $\alpha=3.0$ predicted $+2.0$ measured $+1.999999999992809$.] — *verified, eval-layer*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0800 · V4 eval-layer retest of nested-window diagnostic
It correctly rejects iterated-logarithm Fixture~E as non-algebraic ($M_E$ wins; $\Delta\mathrm{AIC}=1749$) and recovers Fixture~C's $s_\infty=1.25$ exactly. The drift gate is \textbf{window-count fragile}: Fixture~E reads STABLE at $n_{\text{windows}}=2$ and UNSTABLE for $n_{\text{windows}}\ge3$ (drift ratio $\{2{:}1.05,\,3{:}2.45,\,4{:}3.08\}$). Pin $n_{\text{windows}}\ge3$. The headline ``$0/9$ false-accepts'' holds only for the C/D/E fixture set; an adversarial probe finds $2/9$. The claim that off-grid algebraic exponents are \emph{mis-rejected} is \textbf{refuted}: they are still classified algebraic; only $s_\infty$ recovery accuracy degrades. — *partial (mixed per item: verified eval-layer / partial / refuted)*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0801 · Validated core of precision-scaling separation
Task~017c executed the multi-precision battery (\texttt{float32}, \texttt{float64}, \texttt{float128} where applicable, Decimal oracle) on all four fixtures. The linear-in-$u_p$ model fits the regular-region $C_{p,k}$ at $R^2=1.0$ across all four fixtures and load-bearing paths; an independent OLS reproduces $R^2=1.0$ to eight decimals on the twelve load-bearing $F_1/F_2/F_4$ rows. ($F_3$'s $R^2=1.0$ is a degenerate calibration-zero sentinel and carries no evidence.) — *verified, eval-layer*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`


## Predictions

### U-0873 · Addendum: The Sterbenz Phase Transition (Hypothesis)
Current empirical data suggests the optimal pre-alignment route may undergo a phase transition at the Sterbenz boundary. Inside the Sterbenz region ($V_n \approx 1$), early cancellation appears to trap absolute error, implying "late" reassociation is required to pre-align the global integer lattice. Outside this region, the error mechanics invert, favoring "early" classic subtraction. While this strongly supports the V4 engine's dynamic, runtime typed status calculus for routing, this transition remains a working hypothesis pending a definitive cross-boundary F2 campaign. — *Hypothesis; working hypothesis pending a definitive cross-boundary F2 campaign*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`

### U-0773 · Cross-fixture slope-space lead: E converges toward alpha=1
The C-extractor $E:=\log_2|\text{base\_operand}|$ has a local log--log slope at the branch that converges across fixtures toward $\alpha=1$. \status{verified, eval-layer; open lead.} ... This is the single cross-fixture-invariant candidate in the current toolset and is therefore carried as an \emph{open lead}: a measurement-robustness result across two fixtures, not yet an assertion that $\alpha=1$ is a substrate invariant. — *verified, eval-layer; open lead*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0782 · Open challenges (six forward tasks)
(1) Precision-scaling slope separation: the regular-region $R^2=1.0$ core is validated; $F_1/F_2/F_4$ slope distinguishability and the cbrt $F_1$ geometric intercept remain open. (2) Cross-fixture $\alpha\to1$ slope (Gate-2 candidate): an open lead, its disciplined, pre-registered extension across more fixtures is the most direct route to a cross-fixture-invariant object. (3) Operation-level derivation of Observation~\ref{obs:cross-fixture}: deriving the full five-feature classification from per-operation rounding propagation is forward. (4) Multi-fixture refinery audits: whether the full Pareto structure generalises is open. (5) Substrate-promoted nested-window harness: the eval-layer diagnostic is not yet a typed substrate primitive. (6) Subnormal $C_n$ and correctly-rounded higher roots: $C_{\text{subnormal}}$ and $C_n$ ($n\ge3$) are frozen open; a correctly-rounded cube root would sharpen \S\ref{sec:substrate} and \S\ref{sec:subnormal}. — *open*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0848 · PRED-006
The precision-flow rounding structure defines a faithful CAND-001 tuple: `pi` = degree-2 dyadic/rounding cover; `C` = binade/representable chamber; `s_phys` = rounding rule (round-to-nearest as branch selection); `W ⊇` {ULP/binade walls, dyadic-death locus}; `Omega` = Refinement-Law flow; covariant = signed residual (sign flips under local reflection, magnitude descends). Structural thread: `ord_v(u)` parity governs horizon-cover ramification, `ord_2(b_0)` governs precision-flow periodicity — same valuation-parity instrument — *OPEN — [v0.3] ACTIVE HEAD of the queue*

Source: `cella:docs/files/MATHEMATICAL_OBJECT_EMERGENCE_LEDGER_v0_3.md`

### U-0792 · Sub-claim: cbrt F1 intercept
\textbf{cbrt $F_1$ intercept} \status{partial}: its $95\%$ CI is $[5.1\times10^{-21},\,5.8\times10^{-17}]$ --- excludes zero, but entirely below the oracle precision floor ($u_p\approx1.1\times10^{-16}$); the geometric component is identifiable only as bounded-above. — *partial*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0793 · Sub-claim: F1/F2/F4 slope distinguishability
\textbf{$F_1/F_2/F_4$ slope distinguishability} \status{open/refuted}: with only $3$--$6$ distinct $u_p$ values the $b_k$ confidence intervals overlap (their lower bounds run down to $\sim0$) in all four fixtures; the slopes do \emph{not} statistically separate. Point slopes differ (e.g.\ Schwarzschild $F_1{=}0.173$, $F_2{=}0.231$, $F_4{=}1.088$) but this is not significant at the available precision count. — *open/refuted*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0794 · Sub-claim: Sterbenz-region b_k vanishing
\textbf{Sterbenz-region $b_k$} \status{refuted, reframed}: the over-strong prediction that $b_k$ vanishes inside the Sterbenz-exact half-space is not supported in any fixture. The verified observation is the opposite --- the $F_2$ Sterbenz-region $b_k$ CI upper bound is \emph{larger} than the regular-region bound in every fixture: [table] Schwarzschild $0.231\to0.665$; SR $0.383\to0.738$; pure algebraic $0.364\to0.738$; cube-root $0.437\to0.990$. — *refuted, reframed*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-1775 · The Shattering Limit
For native, non-composed higher-order root implementations, or as $n$ continues to grow, the cumulative intermediate truncation errors are expected to eventually violate the Conjecture C binade preservation constraint. At this boundary, the lattice rank is projected to undergo a discrete topological shattering into unstructured noise. — *expected / projected*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`


## Observations

### U-0771 · Cross-fixture classification invariants (obs:cross-fixture)
Across the four fixtures, the following classification-level features are jointly observed at float64 on the reference grid: (1) $F_3$ silence: $F_3=0$ at every cell, every precision. (2) $F_2$ non-integer (half-integer) lattice in every fixture; the nonzero $F_2$ residuals lie on a half-integer lattice in all four fixtures, and the '0.5 vs 0.25' figure from earlier drafts is a measurement-convention artifact, not a substrate distinction. (3) $F_4$ integer lattice character (residual $0$) at float64 (float32 $F_4$ is silent on this grid). (4) $F_1\parallel F_2$ polarity coupling: where both fire on a cell, their signs agree with $100\%$ frequency across the perturbation grids. (5) Sterbenz boundary directional density bias: the predicted boundary shift produces a directional density bias in $F_2$ firings in every fixture. — *verified, eval-layer (mixed per item)*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0789 · Sterbenz boundary as a b_k component (obs:sterbenz)
The Sterbenz exact-subtraction condition is a derivable, operand-dependent, path-specific mechanism contributing to the arithmetic-path conditioning amplitude $b_k$ of Theorem~\ref{thm:precision-separation}; it predicts a fixture-shifted directional density bias, confirmed in every fixture. It is one identifiable component of $b_k$, not the whole.

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`

### U-0795 · Sub-lattice alignment (obs:sublattice)
$c_2$ is the sole Pareto-frontier member; $c_1$ is strictly dominated by $c_2$ on \texttt{lattice\_class} (integer vs.\ non-integer) and \texttt{max\_integer\_residual} ($0$ vs.\ $0.25$), while tying on $b_k$ (overlapping confidence intervals) and operation-chain depth (both $2$). The cancellation control $c_3$ stays off-frontier. — *verified, eval-layer*

Source: `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`


## Conjectures

### U-1773 · The No-Binade-Drop Property (Conjecture C) · 🔧 shelf
A correctly-rounded square root operation applied to a normal float $f$ preserves the binade floor under canonical squaring. (Proven exhaustively for all 1,022 normal-range odd binade boundaries). — *verified substrate fact; Proven exhaustively for all 1,022 normal-range odd binade boundaries*

Source: `cella:archive/Reference_Material/papers/Transfer-Function Exponent Family at Algebraic Branch Points.md`
- *restatement*: Conjecture C, no-binade-drop (thm:conjecture-c, Substrate Theorem) (U-0768, `cella:archive/Reference_Material/papers/transfer_function_exponent_family_v6.tex`)
