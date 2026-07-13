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
