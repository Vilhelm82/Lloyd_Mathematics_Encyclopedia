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

## MR-002 · DBP_LANDEN_TRACE_THEOREM v1.0 — flaw SCOPED to the anti-translation sector (revised 2026-07-13 after review)
date:    2026-07-13 (revised same day after full v1.1 review vs banked v1.0 claims)
ruling:  v1.0 was NOT wholly flawed. Sound and retained in v1.1 (whose verifier
         re-runs every v1.0 gate): the degree-two isogenies to E_128, the trace
         identity (v1.1 Thm 3.1), pole transport/residues, the non-torsion proof of
         P=(-7,20i), and the not-claimed scalar-relation boundary. The FLAW is
         confined to v1.0's treatment of the anti-translation sector: it described
         the anti-translation period as an unresolved analytic component (and let
         non-torsion suggest an obstruction it does not imply — cf. v1.1 Cor 5.2).
         v1.1 corrects it: alpha_eps = R_eps d log f_eps is exactly logarithmic
         (Thm 5.1), anti-periods exact (-4pi primary; CPV 0 dual, one-sided +-4pi*i),
         completing the splitting and period formulas (7.4)/(7.6).
apply:   (1) All citations redirect to v1.1 — it contains every sound v1.0 result
         plus the correction. This is also forced: v1.0 is DELETED from disk (was
         never git-tracked); the ~7 backbone citations to it dangle and are
         re-pointed to the corresponding v1.1 sections at merge.
         (2) Inventory/manifest disposition for v1.0: "deleted; partially flawed
         (anti-translation sector), wholly contained-and-corrected in v1.1; cite
         v1.1 only; historical provenance."
         (3) Anything citing v1.0 specifically for the anti-translation
         characterization is flagged — that content is corrected, not carried.
         (4) Relations-sweep calibration stands: `corrects` (sector-scoped) vs
         `supersedes`. Flaw scoping matters: a corrects-edge names WHAT it corrects.
note:    v1.1 itself is untracked in git (docs/files copy) — recommend committing it
         in the Cella repo; it is now the sole defining source for this theorem.

## MR-003 · Deprecated internal vocabulary: "Directive", "substrate", "product"
date:    2026-07-13
ruling:  When drafting DBP_UNIFIED_THEOREM_SPINE_DRAFT_v0_1 the maintainer
         deliberately DROPPED the internal jargon "Directive", "substrate", and
         "product" — "they have no reason to be labelled that way." The spine's
         vocabulary is the preferred corpus-internal naming going forward.
apply:   (1) Nomenclature/glossary: rows for these terms are marked
         `deprecated-alias` — mapped to the spine-era / standard name, never used
         in entry titles or prose. (2) Authoring: where an older doc and the spine
         describe the same object, prefer spine vocabulary (then the standard
         classical term per the normal nomenclature rules); old jargon appears
         only in "corpus alias (historical)" lines for traceability to sources.
         (3) Relations/consolidation already treats the spine as the framing
         account (see absorption edges) — this ruling extends that to naming.
