# Updating the Encyclopedia — runbook for a CLI agent

This folds **new corpus material** into the encyclopedia via the same
census → reconcile → consolidate → author → assemble pipeline that built it, so
new results reconcile cleanly against anything they clash with or supersede.

**Principle:** the harness surfaces every clash/supersession and applies decisions;
it never silently resolves a contradiction. Deterministic work is scripted
(`tools/update_corpus.py`, `tools/build_reference.py`); judgment work is done by you,
the agent, using the prompts in `tools/prompts/`.

## The lessons this pipeline encodes (do not relax these)
1. **Census, not summary.** Extract EVERY result-bearing unit from a new doc (a finished
   paper is not a 6-line summary). Enumerate-then-extract; disposition every environment.
2. **Verbatim.** Quote statements; flag `compressed`/`paraphrased`. Verification is a grep.
3. **Math audit, not prose audit.** A document saying "retired/superseded/proven" is a
   claim, not a verdict. Judge the mathematics; a wrong citation is a defect, a status label is not.
4. **Consolidate to current state.** The same result stated many ways = ONE canonical item.
   A corrected/updated form supersedes the old *in place*; citations redirect; the old is kept
   for provenance, never shown next to the new.
5. **Clashes ratify before commit.** A genuine contradiction is surfaced to the maintainer and
   blocks the merge until ratified — never an after-the-fact note.
6. **Two documents.** Prose subject articles (readable, consolidated) + itemised inventory
   (dense, lookup). Never merge them; new units land in the inventory automatically.

## Procedure

```
# 0. See where things stand
python3 tools/update_corpus.py status

# 1. Place the new file(s) in the corpus repo, then register them (git-adds them too)
python3 tools/update_corpus.py ingest "<path-relative-to-corpus-root>" [--namespace cella]
#    -> opens audit/updates/<session>/ with pending.json

# 2. CENSUS-EXTRACT each new doc  (AGENT, prompt: tools/prompts/census.md)
#    Write the union of unit records to audit/updates/<session>/new_findings.json
#    Verify: count-floor + verbatim spot-grep (mirror tools/build_reference sanity).

# 3. Find what it touches
python3 tools/update_corpus.py scan-declared                       # supersede/correct/absorb sentences in the new doc
python3 tools/update_corpus.py collisions audit/updates/<session>/new_findings.json  # new-vs-existing object collisions

# 4. RECONCILE  (AGENT, prompt: tools/prompts/reconcile.md)
#    Adjudicate collision_candidates.json + declared_candidates.json -> adjudication.json
#    duplicate | superseded-by-existing | supersedes-existing | clash | distinct
#    Any `clash`: append both sides + the contradiction to audit/maintainer_rulings.md,
#    leave ratified:false. The MAINTAINER ratifies (sets ratified:true + resolution) before step 5.

# 5. MERGE (refuses while any un-ratified clash exists)
python3 tools/update_corpus.py merge audit/updates/<session>/new_findings.json \
                                      audit/updates/<session>/adjudication.json
#    -> assigns U-ids, folds duplicates, marks superseded existing items in place, adds new units

# 6. AUTHOR the affected subject page(s)  (AGENT, prompt: tools/prompts/author.md)
#    Only pages whose units changed. Overview reflects current state; full E-entry only for a
#    genuinely substantive new result; new conjectures -> Open problems. Do NOT touch inventory/index.

# 7. REASSEMBLE + render (regenerates inventory, index, evidence-index, manifest, nomenclature,
#    glossary, branch-ledger, and the site from the data — idempotent, always clean)
python3 tools/update_corpus.py assemble

# 8. Verify + commit both repos
#    - resolvability: every `cella:` pointer resolves on disk (build_reference guarantees split
#      multi-source pointers + path fixes)
#    - new units accounted; superseded items carry superseded_by; clashes all ratified
#    - commit the corpus repo (new files) and the encyclopedia repo (data + rendered docs + site)
#    - if the corpus repo is hosted, push so the new file's cella: pointer links resolve
```

## Notes
- **New subject needed?** If new units don't fit the 13 subjects, add a taxonomy entry in
  `audit/synthesis.json` and assign the units' `subject` to it; `assemble` picks it up.
- **Second corpus (lev4).** `ingest --namespace lev4`; set its `web-base` in `CORPORA.md`. Same flow.
- **Enrichment (nomenclature/branches) for the new material** is optional and mirrors the build:
  drop a `{nomenclature:[...],open_directions:[...]}` file at `audit/updates/<session>/enrich.json`
  and `assemble` merges it (global dedup) into `NOMENCLATURE.md` / `branch-ledger.md`.
- **Idempotent.** `python3 tools/build_reference.py` alone rebuilds every reference surface from
  the current data at any time; `tools/build_site.py` re-renders. Neither invents content.
