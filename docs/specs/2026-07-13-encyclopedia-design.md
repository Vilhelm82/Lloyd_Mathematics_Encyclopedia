# Lloyd Mathematics & Science Encyclopedia — Design

**Date:** 2026-07-13
**Status:** Draft for user review
**Scope:** A standalone, evidence-backed encyclopedia of the mathematical and
scientific content of William Lloyd's research corpus — organized by subject,
written for a layered audience, audited for completeness, and normalized to
externally-recognized terminology. First corpus: the Cella Framework. Second
corpus (`/home/wlloyd/Lloyd_Engine_V4/`): a follow-up extension, out of scope
for this build.

---

## 1. Purpose and non-goals

**Purpose.** Produce a knowledge base that simultaneously serves three readers:
a curious non-specialist (what does this work cover, in general?), a technical
evaluator (what exactly is claimed, and what backs it?), and a chat session (a
machine-readable map of the corpus's content and evidence). It must stand as
complete, presentable evidence of the scope and material value of the work.

**Hard non-goals — the encyclopedia is agnostic to the research process.**
No campaigns, gates, sessions, leads, tooling, workflow, or biographical
narrative appear in any entry. The document is about **mathematics and science
only**. Corpus files are cited solely as *evidence artifacts*. Where a
computational method is itself a mathematical object (e.g. exact dyadic bracket
arithmetic), it appears as mathematics in its own right — the ban is on process
*narrative*, not on mathematical content about computation.

**Epistemic rule.** The encyclopedia records each result's status **by pointing
at evidence**; it never upgrades a claim's status by stating it. "Machine-
verified" means a re-runnable artifact exists and was confirmed to exist;
"conjectured" means no proof artifact was found. This mirrors the corpus's own
re-verification principle and keeps the document honest cold.

**Math audit, not prose audit (hard rule — applies to extraction, verification,
and every re-audit).** A claim's mathematical validity and its nomenclature
classification are determined by the *mathematics* — the actual definitions,
proofs, and re-runnable artifacts — never by a document's **process-status
labels**. Words like "retired", "reverted", "restart-trap", "deprecated",
"settled", "proven", or "certified" in a log or handoff are statements about a
research campaign's priority or a claim's *documentary* standing; they are
**claims, not evidence**, and carry ZERO weight on whether the mathematics is
correct. A verifier must NEVER dispute, downgrade, or exclude a result because a
document says it was retired/reverted (nor accept one because a document says
"proven"). Assess the math: re-run the artifact if one exists; otherwise classify
by the actual mathematical content and the evidence that exists. A process-status
label is, at most, non-normative context — and being process narrative, it does
not belong in an entry at all. (This rule was added after an early verify pass
wrongly disputed a valid factorability predicate solely because a corpus log
labelled its campaign "retired" — see VF-009.)

## 2. Repository layout (standalone git repo)

```
~/Lloyd_Mathematics_Encyclopedia/
├── README.md              # human entry point: what this is, how to read it
├── TAXONOMY.md            # the subject map; master table of contents
├── NOMENCLATURE.md        # internal term → standard term → typed relationship
├── GLOSSARY.md            # terms for the general reader; both-directions lookup
├── branch-ledger.md       # B-NNN records of mathematical forks
├── evidence-index.md      # generated: entry → evidence artifacts
├── subjects/<slug>.md     # one page per subject; entries (E-NNN) live inline
├── audit/
│   ├── manifest.md        # every corpus file → disposition (completeness proof)
│   ├── verification-followups.md  # claims whose evidence didn't fully check out
│   ├── illustrations.md   # candidate figures per subject (for site + PDF)
│   └── findings/          # structured extraction records (audit raw output)
├── docs/specs/            # this design + future specs
├── tools/build_site.py    # self-contained HTML generator (stdlib only)
└── site/                  # generated shareable HTML rendering
```

Source of truth is the markdown. The site is always **generated**, never edited.

## 3. The entry — schema and register

Entries are the atomic unit, living inline in their subject page. Each has a
fixed internal gradient so one artifact serves all three readers:

```markdown
### E-014 · The bilinear pinning invariant
**Standard name.** <externally-recognized term, or a standard *description* if novel>
**Corpus alias.** called the "E-atom / bilinear pinning" in source artifacts
**In plain terms.** <2–5 sentences anyone can read: what the object is, why it
  matters, what is surprising or valuable about it.>
**Precise statement.** <the mathematics exactly: definition/claim, hypotheses,
  domain of validity, and explicit scope limits.>
**Status.** machine-verified            # one of the six values in §3.1
  <!-- if a VF downgraded this claim, append: · status provisional — see VF-NNN -->
**Evidence.** `cella:research/derivations/legendre_native.py` ·
  `cella:archive/pre-canon/E_ATOM_DERIVATION.md`
**Relationship to classical.** special-case-of → complete elliptic integral of the
  second kind E(m); the pinning pairing is novel (nearest neighbor: Legendre
  relation). See NOMENCLATURE row N-014.
**Connections.** E-012 · B-003 · subject: periods-elliptic
```

### 3.1 Status vocabulary (fixed, exactly six)

- `machine-verified` — a re-runnable artifact exists and was confirmed present.
- `proved` — a written proof exists (not machine-checked).
- `demonstrated` — numerical/experimental evidence, no general proof.
- `conjectured` — asserted, no proof artifact found.
- `refuted` — disproved (record it; negative results are scope too).
- `open` — posed, unresolved.

Status is always paired with the `Evidence` line. A `machine-verified` entry
whose artifact does not resolve is a defect, not an entry.

### 3.2 Multi-corpus evidence pointers

Evidence pointers are namespaced by corpus: `cella:<repo-relative-path>` now,
`lev4:<path>` when Lloyd_Engine_V4 is audited. Adding the second corpus extends
subjects and adds entries; no restructuring. A short `CORPORA.md` maps each
namespace to its absolute repo root.

**Pointer delimiter convention (mandatory).** Corpus paths contain spaces,
parentheses, and unicode (e.g. `Theorems and Papers Library/(H_c) ≥ 2 Lemma.md`).
Every evidence pointer in prose is therefore **wrapped in backticks** —
`` `cella:<path>` `` — so it is unambiguously delimited, renders as code (immune
to markdown emphasis/link processing), and is machine-extractable by a
`` `(cella|lev4):[^`]+` `` regex. In JSON finding records the `evidence_artifacts`
values are plain strings (JSON quoting suffices); the backtick rule applies to
rendered markdown (entries, indexes, ledgers).

## 4. Nomenclature normalization (§ first-class deliverable)

The corpus speaks an internal language ("E-atom", "role channels", "DBP metric",
"cleanliness"). The encyclopedia is written in **externally-recognized
terminology**, with the internal names tracked as aliases. This is legibility
*and* evidence: showing exactly where the work reconstructs the classical and
where it departs is a direct statement of material value.

**`NOMENCLATURE.md` — one row per internal term:**

```markdown
## N-014 e-atom
internal:      E-atom
standard:      complete elliptic integral of the second kind, E(m)
relationship:  special-case-of        # see the five typed values below
justification: cella:research/derivations/legendre_native.py defines it as
               ∫₀^{π/2}√(1−m sin²θ)dθ up to the stated normalization — identical
               to E(m) on the stated domain.
status:        verified                # verified | disputed-pending
```

**Typed `relationship` — exactly five values:**
`identical-to` · `special-case-of` · `generalization-of` · `variant-of` ·
`novel (nearest-neighbor: X)`.

**Rules.**
1. Standard names/descriptions are primary in every entry title and in prose.
2. Every entry carries a `Corpus alias` line so evidence remains traceable
   (the artifacts themselves use internal names).
3. A `novel` object is NOT force-fit to a classical name — it gets a standard
   *description*, its nearest classical neighbor named, and `relationship: novel`.
   Misrepresenting novel work as a reinvention is as much a defect as hiding a
   reinvention behind jargon.
4. Mappings are **claims and are verified** (Phase 3): each is checked by
   comparing the corpus artifact's actual definition against the classical
   definition — not surface resemblance. Unresolved mappings ship as
   `relationship: disputed-pending`, never silently guessed.
5. `GLOSSARY.md` teaches both directions: look up a leftover internal term, or
   find where a familiar classical name lives in the corpus.

## 5. Subject taxonomy — seeded, then derived

Seeded from known corpus content, but the audit has final say: the taxonomy is
**rebuilt from the actual finding records** in synthesis (Phase 2), so the
document reflects what is present, not what was guessed. Seed subjects:

- Exact arithmetic & number towers (ℚ, ℚ(√q), dyadic certification)
- Residue / defect algebra (two-species accounting)
- Differential geometry of constraint surfaces (jets, gauge-normal carriers,
  invariant/σ towers, curvature)
- Elliptic integrals & periods (Legendre relation, E/K, the DBP metric)
- Local curvature calculus for inverse-channel metrics (PFC)
- Galois theory, branched covers & wreath structures (Kummer modules, inertia,
  branch stratification)
- Arithmetic geometry (higher Cohn-Vossen, global grid constants)
- Exact computational methodology as mathematics (certificate schemas,
  refusal typing) — included only where the method is a mathematical object.

The encyclopedia is **curated to substance, not indexed per file**: the audit
reads every file, but only mathematically significant, deduplicated content is
elevated. Significance is three-tier — `substantive` → a full entry; `minor` →
a one-line "further results" item; `trivial` → manifest only, no page presence.
Duplicated/superseded claims collapse to one entry with the rest as notes.

Each subject page has four parts:
1. **Teaching overview** — what this field is, what the corpus contributes to it,
   in the layered register.
2. **Entries** — its `E-NNN` records (the `substantive` results).
3. **Further established results** — one line + evidence pointer per `minor`
   result: kept for completeness, not expanded into full entries.
4. **Open problems & live directions** — a short section linking the `B-NNN`
   (branch ledger) and `G-NNN` (gap) items tagged to this subject, so a reader
   sees not just what is settled but where the live frontier is. Each item: one
   plain sentence + its ledger link. This makes the subject page self-contained
   about both results and open questions.

## 6. Branch ledger — recover forgotten forks

Every mathematical decision point where one route was pursued and another
abandoned-but-valuable gets a record, framed **mathematically** (two candidate
routes), never procedurally:

```markdown
## B-007 · Extremal characterization: two candidate routes
context:    <the mathematical question and the two routes that diverge from it>
taken:      <route pursued; what it yielded → E-NNN>
untaken:    <the other route, stated mathematically>
still-live: YES — <what it would yield; what resuming would require>
proposed:   G-draft in gaps-handoff.md   # awaiting user ratification
```

Branches assessed still-live produce **draft G-entries in `gaps-handoff.md`**.
Nothing enters the Cella `STATE/GAPS.md` until the user ratifies — the
encyclopedia proposes, the maintainer disposes.

## 7. Completeness proof — `audit/manifest.md`

Every corpus file (~290 in Cella) is listed with its disposition: the entry/
branch/glossary/nomenclature record its content fed, OR an explicit "no
mathematical content — excluded (reason)". This is the coverage guarantee that
backs "complete evidence of scope": no file is silently unread. The manifest is
generated from the Phase-1 finding records (every reader must account for every
file in its chunk) and finalized in Phase 5.

## 8. The audit & authoring pipeline (multi-agent workflow — approved)

Token-intensive by design; the fan-out + adversarial verification is the point.

- **Phase 0 — manifest & chunking** (inline, mechanical). Enumerate the corpus;
  partition into ~10–12 balanced reader assignments by area.
- **Phase 1 — extraction** (parallel readers, one per chunk). Each file →
  a structured finding record: mathematical content; claims + evidence type +
  artifact path; branch points; orphan flag; subject tags; `proposed-
  nomenclature` (internal term, candidate standard term, candidate relationship).
  Records, not prose. Every file in the chunk must be accounted for.
- **Phase 2 — synthesis** (barrier). Merge records; dedup claims; **derive the
  taxonomy**; correlate branch points *across areas* (cross-area forks surface
  here and only here); assemble the draft nomenclature map.
- **Phase 3 — adversarial verification** (parallel). Checkers re-read sources
  against sampled extractions; **100% artifact-existence checks** on every
  `machine-verified` tag; **every nomenclature mapping verified** definition-vs-
  definition. **Content is never stripped on a verification failure** — the
  claim stays; only its status is adjusted and it is logged (see §8.1). Contested
  mappings mark `disputed-pending`.
- **Phase 4 — authoring** (parallel per subject). Subject pages written from
  **verified** records in the layered register, standard names primary. Each
  subject author also emits, into `audit/illustrations.md`, a short list of
  candidate figures for that subject (see §8.2).
- **Phase 5 — ratification & build.** Branch→GAPS drafts to the user; finalize
  `audit/manifest.md` and `audit/verification-followups.md`; generate the site.

### 8.1 Verification follow-ups — never lose content

When a `machine-verified` artifact does not resolve, or a claim cannot be
confirmed against its cited source, the entry is **kept**; its status is
downgraded to what the remaining evidence supports (`machine-verified` →
`proved`/`demonstrated`/`conjectured` as appropriate, or `conjectured` if no
artifact survives), and a row is added to `audit/verification-followups.md`:

```markdown
## VF-003 · E-0024 · depth theorem / Specht realization
raised:      2026-07-13 (audit run wf_…)
claimed:     proved
found:       source asserts the result but flags "no surviving artifacts"; no proof
             text located anywhere in the corpus
now-status:  conjectured        # downgraded status the entry currently carries
recheck:     exists_proof(cella:research/verification/**  matching "Specht"/"depth")
             — a machine-checkable condition that, if satisfied, closes this VF
to-restore:  supply a re-runnable proof/certificate artifact, or a written proof
status:      open               # open | resolved | accepted
resolution:  null               # when resolved: what satisfied `recheck` + the new status
```

This list is the maintainer's cleanup queue: nothing is silently dropped, and
every provisional status is enumerated with the exact action that would upgrade
it. A high VF count is a finding about evidence hygiene, not a reason to remove
mathematics.

**How a VF closes — evidence, re-checkable, never memory.** Each VF carries a
`recheck` condition (a machine-checkable predicate over the live corpus: an
artifact exists at a path, a proof appears under `research/verification/`, a
definition now matches) and a `status`:
- `open` — unresolved; the entry carries the downgraded status.
- `resolved` — the `recheck` predicate is now satisfied; `resolution` records
  what satisfied it (the artifact/proof that appeared, and the date), and the
  linked entry's status is upgraded accordingly.
- `accepted` — the maintainer has decided the downgrade is permanent (the claim
  genuinely is only `conjectured`/etc.); it is not re-checked.

Because the whole audit is a **re-runnable workflow**, closure is automatic and
answerable at any time: re-running the audit — or the standalone reconciliation
step (§8.3) — re-evaluates every `open` VF's `recheck` against the current
corpus. If you later re-prove a result or add its certificate, the next
reconciliation flips the VF to `resolved` and upgrades the entry; if not, it
stays `open`. You never rely on remembering that VF-003 was outstanding. Every
entry whose status was downgraded by a VF also carries a back-link in its record
(`status provisional — see VF-NNN`) so a reader tracking that claim finds its
open question directly.

### 8.3 Reconciliation — closing the loop on re-audit

Closure is keyed to the **claim, not the artifact**. A VF asserts "claim C lacks
sufficient evidence for status S"; *any* evidence that establishes C — including
a different test with an independent body of evidence found as a by-product of
unrelated work — resolves it. Reconciliation therefore has two tiers:

- **Fast path (mechanical):** evaluate the VF's `recheck` predicate against the
  live corpus (path exists, proof grep hits). Cheap; catches the case where the
  exact anticipated artifact appears. This alone will NOT catch a by-product
  re-proof via different evidence — that is what the semantic path is for.
- **Semantic path (the general case):** because a full re-audit re-extracts the
  entire corpus and re-derives every claim's status from scratch, a new
  differently-evidenced result that establishes C independently raises C's
  re-derived status. Reconciliation closes a VF when the linked entry's status
  **re-derived from the current full corpus** meets or exceeds the claimed level
  — whatever route produced the evidence.

For the semantic path to link the new result to the old open question rather than
spawn an orphan entry, two invariants hold across audit runs:
1. **Stable claim identity** — entries carry a content-hash / canonical-claim key
   so the same mathematical statement gets the same identity run-to-run, and a
   VF references that identity, not just a mutable `E-NNN`.
2. **Cross-run claim matching in synthesis** — synthesis matches each newly
   extracted claim against existing entries and open VFs by that identity (and,
   for near-matches, an agent judgment step); a new result recognized as
   establishing an open VF's claim is linked to it, not filed separately.

On resolution → set `status: resolved`, fill `resolution` with the substantiating
evidence and date, and **record the route**: `same-artifact` (the expected proof
appeared) or `independent` (a different test/body of evidence re-proved it). An
`independent` resolution is the stronger outcome — corroboration by a second
route — and is surfaced as such in the entry (`Evidence.` gains the new artifact
alongside the original). On non-satisfaction → leave `open`. Never auto-touch
`accepted` rows.

Diffing the VF list across two audit runs yields exactly the set of results that
became substantiated (and by which route) or regressed between them — a running
ledger of the corpus's evidence hygiene over time. This mirrors the corpus's own
rule: trust attaches to re-runnable evidence, and status changes happen in place.

### 8.2 Illustration candidates — enrich the presentation

Authoring does not generate figures in this build, but it **identifies** them so
they can be produced (for the HTML site and any later PDF). Each subject's
authors add candidate figures to `audit/illustrations.md`:

```markdown
## subject: periods-elliptic
- fig: E(m) and K(m) over m∈(0,1) with the Legendre-relation product K·E' + …
  concept: shows the pinning identity as a conserved quantity
  medium: line plot (generatable from cella:research/derivations/legendre_native.py data)
  status: candidate
- fig: schematic of the branch stratification poset
  concept: how inertia strata organize
  medium: node-edge diagram (hand-authored / graphviz)
  status: candidate
```

Each candidate names the concept it clarifies, a suggested medium, and — where a
corpus artifact already holds the data — a note that it is directly generatable
(a cheap follow-up: matplotlib/graphviz from existing numbers). Generation is a
tagged follow-up, not part of this build.

Each phase's structured output is a file; the controller reads results, not raw
corpus. The workflow is authored and run via the Workflow tool with explicit
user opt-in (already given).

## 9. The site — `tools/build_site.py`

Python stdlib only (no external deps). Renders the markdown corpus into a
**single self-contained HTML file**: sidebar navigation, subject pages, status
badges, cross-links between entries, glossary popovers, a nomenclature table,
and each subject's "open problems" section. One file, shareable as a link or
attachment, regenerated in seconds from the markdown. The markdown remains the
source of truth; the site is derived.

**Math rendering.** The corpus is full of elliptic integrals, jets, Galois
actions, valuations — LaTeX-in-prose that must render as mathematics, not raw
markup. The single HTML file includes **one CDN `<script>` for KaTeX** (with its
auto-render extension; MathJax is the fallback option). This keeps the "one file,
zero install for the reader" property — the reader needs no toolchain, only a
browser. Caveat: math rendering then requires network access on first view; the
prose degrades to readable `$…$` source offline. If fully-offline rendering is
later required, KaTeX's fonts+CSS+JS can be vendored inline into the file (larger,
still one file) as a follow-up — the generator is written so this is a flag, not
a rewrite. Entries author mathematics in standard LaTeX delimiters (`$…$`,
`$$…$$`) so the same source feeds a future LaTeX/PDF build unchanged.

## 10. Success criteria

1. A non-specialist can read any entry's "In plain terms" and the subject
   overview and correctly state what the work covers there.
2. A technical evaluator can, for any entry, find the precise statement, its
   status, and a resolvable evidence pointer — and verify a `machine-verified`
   claim by running the named artifact.
3. Every corpus file appears in `audit/manifest.md` with a disposition; no
   silent omissions.
4. No entry contains process/campaign/session/biographical language; a cold
   reader needs no knowledge of how the research was conducted.
5. Every entry title and its prose use externally-recognized terminology;
   `NOMENCLATURE.md` maps each internal term with a typed, justified,
   verified relationship to the classical literature; novel objects are
   presented as novel, not force-fit.
6. Every still-live abandoned branch is recorded and assessed; those worth
   resuming appear as ratification-ready G-drafts. Each subject page surfaces its
   live `B-`/`G-` items in an "open problems" section.
7. The whole knowledge base regenerates to a single shareable HTML file with
   mathematics rendered (KaTeX via CDN), and extends to the Lloyd_Engine_V4
   corpus without restructuring.
8. No mathematical content is ever removed for lack of evidence: every
   unconfirmed `machine-verified` claim is kept with a downgraded status and an
   entry in `audit/verification-followups.md` naming what would re-substantiate it.
9. Each subject page has a candidate-illustrations list in `audit/illustrations.md`,
   each figure naming the concept it clarifies and a suggested (ideally
   corpus-data-generatable) medium.

## 11. Out of scope (this build)

- Auditing `/home/wlloyd/Lloyd_Engine_V4/` (follow-up; the `lev4:` namespace and
  subject-extension model are designed in, the content is not).
- Writing the final `STATE/GAPS.md` entries in the Cella repo (the encyclopedia
  only proposes drafts; ratification is a separate maintainer action).
