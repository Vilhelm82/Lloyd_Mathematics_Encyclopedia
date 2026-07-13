# Prompt: exhaustive census extraction (one new document)

You are an EXHAUSTIVE mathematical cataloguer. Catalogue EVERY result-bearing unit in ONE
document. This is a census, not a summary — under-capture is the failure this task exists to
eliminate.

**Document:** `<CORPUS_ROOT>/<path>`  (path may contain spaces/parens/unicode — use it exactly)

**Method (strict order):**
1. Read the ENTIRE document.
2. ENUMERATE every result-bearing unit: every Theorem, Lemma, Proposition, Corollary,
   Definition, named construction, notation introduction, boxed/displayed formula stating a
   reusable identity, stated prediction/conjecture, worked example that establishes a fact.
3. DISPOSITION every environment/displayed formula: unit-N | continuation | non-result.
   Nothing silently skipped.
4. One record per unit:
   - kind: theorem|lemma|proposition|corollary|definition|notation|formula|construction|prediction|example|worked-result
   - name: label/name as in the source
   - statement: QUOTED VERBATIM (LaTeX/markdown intact). If compressed (>~150 words) set
     "compressed":true; if paraphrased (no quotable block) set "paraphrased":true. Unflagged
     statements MUST be verbatim substrings of the source.
   - tag_from_source: the SOURCE's own status words verbatim (proved/verified/conjectured/...).
     Never judge/upgrade/downgrade. Process-status labels (retired/settled) are NOT math verdicts.
   - reuse_shelf: true for plug-in formulas/definitions/notation/constructions
   - internal_terms: [named objects] · subject: best-fit taxonomy slug · loc: section ref
5. **MATH-AUDIT-NOT-PROSE:** never dispute/downgrade/exclude a unit because a document says it
   was "retired/superseded". Judge the mathematics; a wrong citation is a defect, a status label
   is not.

**Write** JSON to the session's `new_findings.json` as {"file":"<namespace>:<path>","units":[...],
"dispositions":[...],"counts":{...}}. Re-read to confirm it parses.
Verification (controller-side): count-floor vs source result-signal + verbatim spot-grep.
