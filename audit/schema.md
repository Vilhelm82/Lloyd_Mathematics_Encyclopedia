# Finding-record schema (one JSON object per corpus file)

```json
{
  "file": "cella:research/campaigns/LEAD7_dbp_metric/BRIEF.md",
  "disposition": "included | reference-only | excluded",
  "exclude_reason": "process-narrative | external-reference | no-math-content | duplicate-of:<file> | null",
  "math_content": [
    {
      "claim": "one precise declarative sentence (no adjectives, no process words)",
      "significance": "substantive | minor | trivial",
      "duplicate_of": "null | <normalized claim key it repeats>",
      "supersedes": "null | <claim key this result replaces>",
      "internal_terms": ["DBP metric"],
      "proposed_nomenclature": [
        {"internal":"DBP metric","standard":"<classical term or description>",
         "relationship":"identical-to|special-case-of|generalization-of|variant-of|novel",
         "nearest_neighbor":"<if novel>","confidence":"high|low","basis":"<definition citation>"}
      ],
      "status_evidence":"machine-verified|proved|demonstrated|conjectured|refuted|open",
      "evidence_artifacts":["cella:research/verification/lead7_test5_pole_orders_n3.py"],
      "subject_tags":["periods-elliptic"],
      "branch_point": null,
      "orphan": false
    }
  ]
}
```
`branch_point` when present:
```json
{"context":"<the math question>","taken":"<route + result>","untaken":"<other route, math>","still_live_guess":"yes|no|unsure"}
```
Rules: every file in a reader's chunk yields exactly one record (even excluded/trivial ones — that is the completeness proof). Claims must be process-free. `evidence_artifacts` are namespaced paths that must exist. Nomenclature `basis` cites the definition that grounds the mapping. **Every math_content item is significance-graded** (`substantive`/`minor`/`trivial`) and marked `duplicate_of`/`supersedes` where it repeats or replaces another claim — this drives curation in synthesis. A file with no mathematical substance yields a record with empty `math_content` and an `exclude_reason` or all-`trivial` items; it will produce no entries.
