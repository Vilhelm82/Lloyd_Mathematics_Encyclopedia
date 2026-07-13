# Prompt: reconcile new units against the existing corpus

Inputs: the session's `collision_candidates.json` (new units that overlap existing ones) and
`declared_candidates.json` (supersede/correct/absorb sentences grepped from the new doc), plus
`audit/relations.json` and `audit/maintainer_rulings.md`.

For EACH new unit that collides, decide a relation and write it to `adjudication.json`:
{"decisions":[{"new_name":"...","relation":"...","existing":"U-####","subject":"<slug>","scope":"...","ratified":false}]}

relation ∈:
- `duplicate` — same result already catalogued (fold into existing as also-appears; no new item)
- `superseded-by-existing` — the new material is an OLDER/weaker form of what we already have (fold, don't add)
- `supersedes-existing` — the new material is a CORRECTED/updated/generalised form of an existing
  item (add new; mark the existing `superseded_by`; give `scope` = what it corrects/extends)
- `clash` — the new material CONTRADICTS an existing item and it is NOT a clean supersession
  (different answer to the same question). **A clash is NOT auto-resolved.**
- `distinct` — genuinely new, no real overlap (add)

RULES (hard):
- Judge the MATHEMATICS. A document saying "supersedes/retired" is a claim, not a verdict — verify
  the definitions/artifacts, then classify. Declared candidates are evidence, not decisions.
- CONSOLIDATE TO CURRENT: a `supersedes-existing` decision means the encyclopedia presents the new
  version; the old one is marked superseded (kept for provenance), citations redirect.
- A `clash` MUST be surfaced to the maintainer: append a row to `audit/maintainer_rulings.md`
  stating both sides and the contradiction, and leave `ratified:false`. `update_corpus.py merge`
  REFUSES to run while any clash is un-ratified. The maintainer sets `ratified:true` (and the
  chosen resolution) before merge proceeds.
