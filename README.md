# Lloyd Mathematics & Science Encyclopedia

A standalone, evidence-backed encyclopedia of the mathematical and
scientific content of William Lloyd's research corpus — organized by
subject, written for a layered audience, audited for completeness, and
normalized to externally-recognized terminology. First corpus: the Cella
Framework (`cella:` namespace, see `CORPORA.md`). A follow-up corpus,
Lloyd_Engine_V4 (`lev4:`), extends the same structure without
restructuring, and is out of scope for this build.

The source of truth is the markdown in this repository. A generated,
single-file HTML rendering lives at `site/index.html` (built by
`tools/build_site.py`) — open that file for the browsable, cross-linked,
KaTeX-rendered view; the markdown here is what is edited and reviewed.

## The three-reader premise

This document is written to serve three readers from the same text, with no
separate versions to keep in sync:

1. **A curious non-specialist** — wants to know, in general, what this work
   covers and why it matters. Served by each entry's "In plain terms" and
   each subject's teaching overview.
2. **A technical evaluator** — wants the exact claim, its precise
   hypotheses and scope, and what backs it. Served by each entry's "Precise
   statement", "Status", and "Evidence" lines.
3. **A chat session** — wants a machine-readable map of the corpus's content
   and evidence pointers. Served by the entries' fixed schema and the
   generated `evidence-index.md`.

The document must stand on its own as complete, presentable evidence of the
scope and material value of the work — a cold reader needs no other context.

## How to read an entry — the layered register

Entries are the atomic unit of this encyclopedia; they live inline in their
subject page (`subjects/<slug>.md`) under a fixed shape so the same artifact
serves all three readers at once:

```markdown
### E-014 · The bilinear pinning invariant
**Standard name.** <externally-recognized term, or a standard *description* if novel>
**Corpus alias.** called the "E-atom / bilinear pinning" in source artifacts
**In plain terms.** <2–5 sentences anyone can read: what the object is, why it
  matters, what is surprising or valuable about it.>
**Precise statement.** <the mathematics exactly: definition/claim, hypotheses,
  domain of validity, and explicit scope limits.>
**Status.** machine-verified            # one of the six values below
**Evidence.** cella:research/derivations/legendre_native.py ·
  cella:archive/pre-canon/E_ATOM_DERIVATION.md
**Relationship to classical.** special-case-of → complete elliptic integral of the
  second kind E(m); the pinning pairing is novel (nearest neighbor: Legendre
  relation). See NOMENCLATURE row N-014.
**Connections.** E-012 · B-003 · subject: periods-elliptic
```

Reading top to bottom moves from the plain-language register down to the
fully precise, evidenced, cross-referenced one — a reader stops wherever
their need is satisfied.

## Status vocabulary (fixed, exactly six values)

- `machine-verified` — a re-runnable artifact exists and was confirmed present.
- `proved` — a written proof exists (not machine-checked).
- `demonstrated` — numerical/experimental evidence, no general proof.
- `conjectured` — asserted, no proof artifact found.
- `refuted` — disproved (recorded; negative results are scope too).
- `open` — posed, unresolved.

Status is always paired with an `Evidence.` line and is never upgraded by
merely stating a claim. A `machine-verified` entry whose artifact does not
resolve is a defect, not an entry — see `audit/verification-followups.md`,
which tracks every such case and what would restore it. No mathematical
content is ever removed for lack of evidence; only its status is downgraded.

## Relationship vocabulary (fixed, exactly five values)

Every internal term tracked in `NOMENCLATURE.md` (and reflected in each
entry's "Relationship to classical" line) carries exactly one of:

`identical-to` · `special-case-of` · `generalization-of` · `variant-of` ·
`novel (nearest-neighbor: X)`.

Standard names/descriptions are primary in titles and prose; internal names
are tracked as aliases. Novel work is presented as novel — never force-fit
to a classical name — with its nearest classical neighbor named. Mappings
are claims and are verified by comparing the corpus artifact's actual
definition against the classical definition, not by surface resemblance;
unresolved mappings carry `relationship: disputed-pending` rather than a
silent guess.

## Process-agnostic (hard mandate)

**No campaign, gate, session, lead, tooling, workflow, or biographical
narrative appears in any entry, subject page, glossary, or nomenclature
row.** This document is about mathematics and science only. Corpus files are
cited solely as evidence artifacts — never as process. Where a computational
method is itself a mathematical object (e.g. exact dyadic bracket
arithmetic), it appears as mathematics in its own right; the ban is on
process *narrative*, not on mathematical content about computation. A cold
reader needs no knowledge of how the research was conducted to read any
entry here.

## Repository map

| Path | What it is |
|---|---|
| `CORPORA.md` | namespace → absolute corpus root |
| `TAXONOMY.md` | the subject map; master table of contents |
| `NOMENCLATURE.md` | internal term → standard term → typed relationship |
| `GLOSSARY.md` | both-directions term lookup for the general reader |
| `branch-ledger.md` | `B-NNN` records of mathematical forks |
| `gaps-handoff.md` | ratifiable `G-`-draft proposals from still-live branches |
| `evidence-index.md` | generated: entry → evidence artifacts |
| `subjects/<slug>.md` | one page per subject; entries (`E-NNN`) live inline |
| `audit/schema.md` | the finding-record JSON schema (audit interface) |
| `audit/manifest.md` | every corpus file → disposition (completeness proof) |
| `audit/verification-followups.md` | claims whose evidence didn't fully check out |
| `audit/illustrations.md` | candidate figures per subject |
| `audit/findings/` | structured extraction records (raw audit output) |
| `docs/specs/` | the design spec and any future specs |
| `tools/build_site.py` | self-contained HTML generator (stdlib only) |
| `site/` | generated shareable HTML rendering — never hand-edited |

## Current state

The Encyclopedia is populated and assembled. As of 2026-07-15 it contains
1,915 consolidated result-bearing units, 166 substantive entries, 122
nomenclature mappings, 47 branch records, and 13 subject articles. The Cella
Continuation Engine corpus has been folded through a complete update session:
123 source artifacts were registered, 43 distinct mathematical units were
censused, 38 were added, five were folded into stronger existing results, and
no unratified clash remains. Generated inventories, indexes, ledgers and the
single-file site are rebuilt from the audited data rather than edited by hand.
