# Nomenclature

One row per internal term used in the corpus, mapping it to standard
(externally-recognized) terminology with a typed relationship. This is the
first-class deliverable that shows exactly where the work reconstructs the
classical literature and where it departs — a direct statement of material
value. Standard names are primary in every entry title and in prose; internal
names are tracked here as aliases so evidence stays traceable to the
artifacts, which use internal names.

Rows are populated in Phase 4 (authoring) from mappings proposed in Phase 1
(extraction, see `audit/schema.md`'s `proposed_nomenclature` field) and
verified in Phase 3 (adversarial verification) by comparing the corpus
artifact's actual definition against the classical definition.

**POPULATION-PENDING** — rows below are populated from verified audit findings (Task 4/5).

## Row template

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

## Rows

_(populated in Task 4/5)_
