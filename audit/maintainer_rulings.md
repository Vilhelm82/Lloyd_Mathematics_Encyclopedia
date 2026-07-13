# Maintainer rulings — cross-document relationships the corpus does not state

Authoritative input from the maintainer (Will). Consumed by the merge/consolidation
stage and by subject-page authoring. These are supersession/upgrade signals of the
same standing as in-document tags: applied, not re-judged.

## MR-001 · Galois horizon paper is materially upgraded by two later documents
date:    2026-07-13
ruling:  `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md` (same content
         as `cella:research/paper/Theorems/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.1.md`)
         and `cella:docs/files/LOCAL_CURVATURE_CALCULUS_COMPLETE_v1.0.md`
         **materially upgrade** `cella:archive/Reference_Material/papers/current/galois_horizon_cover_v1_0.tex`.
apply:   (1) Any subject page presenting the Galois horizon material must present the
         CURRENT account — the paper as upgraded by these two documents — not the
         frozen v1.0 account. Where they overlap, the later documents' formulations
         govern; the paper remains cited as the origin.
         (2) In the inventory, paper units that the two later docs refine are marked
         `upgraded-by: <doc>` (kept, not dropped — provenance stays visible).
         (3) The dedup/merge step must check these three sources against each other
         explicitly when collapsing duplicate/refined claims.

---
**Status change (2026-07-13):** rulings are an OVERRIDE channel, not the discovery
mechanism. Cross-document relationships are discovered systematically by the
relations sweep (grep candidate edges from in-document statements + agent
classification) and by object-collision detection at merge (units sharing
internal_terms across sources → refinement candidates). MR-001 doubles as the
known-answer test: the sweep must rediscover it independently or the sweep is
too weak to trust.

## MR-002 · DBP_LANDEN_TRACE_THEOREM v1.0 is FLAWED (not merely superseded)
date:    2026-07-13
ruling:  `cella:docs/files/DBP_LANDEN_TRACE_THEOREM_COMPLETE_v1.0.md` contains flawed
         mathematics, corrected by v1.1 (maintainer comparison). The campaign copy of
         v1.1 states the correction scope in-corpus: "Supersedes mathematically: v1.0
         wherever v1.0 described the anti-translation period as an unresolved analytic
         component."
apply:   (1) v1.0 must NEVER be cited as evidence/basis for a current claim. Known
         exposure at ruling time: ~7 citations in audit/synthesis.json (incl. one
         nomenclature basis "v1.0 section 3" and an entry citing "v1.0 Theorem 7.1").
         The merge stage redirects each to the corresponding v1.1 content; any claim
         resting on v1.0-ONLY content (nothing corresponding in v1.1) is flagged for
         maintainer review, not silently kept or dropped.
         (2) Manifest disposition for v1.0: "flawed — corrected by v1.1; do not cite;
         kept for provenance only."
         (3) Distinction for the pipeline: superseded = older but sound (cite latest
         by preference); FLAWED = never citable. The relations sweep should
         distinguish `corrects` (implies prior flaw) from `supersedes` (newer
         version) — this ruling is the calibration example for `corrects`.
