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
**Evidence.** cella:research/derivations/legendre_native.py ·
  cella:archive/pre-canon/E_ATOM_DERIVATION.md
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

Each subject page: a teaching overview (what this field is, what the corpus
contributes to it, in the layered register) followed by its `E-NNN` entries.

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
  definition. Failures downgrade status / mark `disputed-pending`.
- **Phase 4 — authoring** (parallel per subject). Subject pages written from
  **verified** records in the layered register, standard names primary.
- **Phase 5 — ratification & build.** Branch→GAPS drafts to the user; finalize
  `audit/manifest.md`; generate the site.

Each phase's structured output is a file; the controller reads results, not raw
corpus. The workflow is authored and run via the Workflow tool with explicit
user opt-in (already given).

## 9. The site — `tools/build_site.py`

Python stdlib only (no external deps). Renders the markdown corpus into a
**single self-contained HTML file**: sidebar navigation, subject pages, status
badges, cross-links between entries, glossary popovers, and a nomenclature
table. One file, shareable as a link or attachment, regenerated in seconds from
the markdown. The markdown remains the source of truth; the site is derived.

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
   resuming appear as ratification-ready G-drafts.
7. The whole knowledge base regenerates to a single shareable HTML file, and
   extends to the Lloyd_Engine_V4 corpus without restructuring.

## 11. Out of scope (this build)

- Auditing `/home/wlloyd/Lloyd_Engine_V4/` (follow-up; the `lev4:` namespace and
  subject-extension model are designed in, the content is not).
- Writing the final `STATE/GAPS.md` entries in the Cella repo (the encyclopedia
  only proposes drafts; ratification is a separate maintainer action).
