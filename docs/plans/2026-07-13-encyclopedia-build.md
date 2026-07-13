# Encyclopedia Build — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans. Steps use checkbox (`- [ ]`) syntax. Tasks 4–5 are executed via the **Workflow** tool (multi-agent), already user-approved; the rest are ordinary tasks.

**Goal:** Build a standalone, evidence-backed, process-agnostic encyclopedia of the mathematical/scientific content of the Cella Framework corpus — subject-organized, layered-register entries, nomenclature normalized to classical terms, forgotten branches recovered, rendered to a single shareable HTML file.

**Architecture:** Source-of-truth markdown in `~/Lloyd_Mathematics_Encyclopedia/`. A multi-agent audit (extract → synthesize → adversarially-verify) produces verified structured finding records; authoring turns verified records into subject pages; a stdlib generator renders markdown → single-file HTML with KaTeX. Corpus files are cited as namespaced evidence pointers (`cella:`), never as process.

**Tech Stack:** Python 3 stdlib (site generator), git, the Workflow tool (audit/authoring fan-out), markdown.

## Global Constraints

- **Process-agnostic (hard):** no campaign/gate/session/lead/tooling/biographical language in any entry, subject page, glossary, or nomenclature row. Corpus files appear only as `Evidence.` artifact pointers. Where a computational method is itself a mathematical object it may appear as mathematics — the ban is on process *narrative*.
- **Evidence, never assertion:** status is one of exactly six values (`machine-verified` · `proved` · `demonstrated` · `conjectured` · `refuted` · `open`) and is always paired with a resolvable `Evidence.` line. Writing a claim never upgrades its status.
- **Never strip content on verification failure:** a missing/broken artifact downgrades status and adds a `VF-` row to `audit/verification-followups.md`; the mathematical claim stays.
- **Standard names primary:** entry titles and prose use externally-recognized terminology; internal names are tracked aliases; `relationship` is one of exactly five values (`identical-to` · `special-case-of` · `generalization-of` · `variant-of` · `novel (nearest-neighbor: X)`); novel work is presented as novel, not force-fit.
- **Evidence pointers are namespaced AND backtick-wrapped in prose:** `` `cella:<repo-relative-path>` `` (this build). Corpus paths contain spaces/parens/unicode, so every pointer in rendered markdown (entries, indexes, ledgers) is wrapped in backticks and machine-extracted via `` `(cella|lev4):[^`]+` ``. `CORPORA.md` maps namespace → absolute root (`cella` → `/home/wlloyd/Cella Framework`). Note: the corpus includes ~57 space-containing paths and untracked files (a tiered `archive/Reference_Material/Theorems and Papers Library/`); resolution must use exact paths, not tokenized ones.
- **Corpus scope (confirmed with maintainer 2026-07-13):** IN as the work — `research/{campaigns,verification,reports,paper,derivations}`, `docs/{files,m2_out_2026-07-10,architecture,pathfinder}`, `archive/pre-canon`, **and `archive/Reference_Material` (all of it — it is the maintainer's own in-repo work, NOT external reference; there is no external material in the corpus).** EXCLUDED (process only) — `archive/handoffs`, `STATE/`, `.superpowers/`, `docs/superpowers`, `docs/PROJECT_INSTRUCTIONS.md`, `.mcp.json`, reorg specs/plans. Every file gets a manifest disposition regardless.
- **Status discipline for narrative-only results (esp. Reference_Material):** including a file as the maintainer's work does NOT upgrade its evidence. A claim found only in prose/narrative with no re-runnable artifact is `proved`/`demonstrated`/`conjectured` per what the document actually shows — `machine-verified` requires an existing re-runnable artifact. Status follows evidence, always; in-scope ≠ machine-verified.
- **Curation, not indexing (entries ≠ files):** the audit READS every in-scope file, but the encyclopedia ELEVATES only mathematically substantive, deduplicated content. A file may be fully read and produce zero entries. Three-tier significance governs elevation:
  - `substantive` — a genuine definition, theorem, method, invariant, or result → full `E-NNN` entry.
  - `minor` — a real but small/derivative result, corollary, or special case → a one-line item in the subject's "Further established results" list (kept, not lost, not bloated into a full entry).
  - `trivial` — administrative, restated, or content-free w.r.t. mathematics → manifest line only, no encyclopedia presence.
  Duplicated/superseded claims across files collapse to ONE entry; the others become a supersession/also-appears note, never parallel entries. The `audit/manifest.md` is the *coverage* proof ("everything was read"); the entries are the *substance* ("here is what matters"). A reader must never mistake the encyclopedia for a file index.
- **Spec is authoritative** for all schemas/templates: `docs/specs/2026-07-13-encyclopedia-design.md`.

---

## File Structure

Created/owned by this plan (all under `~/Lloyd_Mathematics_Encyclopedia/`):

| Path | Responsibility | Task |
|------|----------------|------|
| `README.md`, `CORPORA.md` | Human entry point; namespace→root map | 1 |
| `TAXONOMY.md` | Subject map (seed → rebuilt from findings) | 1 seed, 4 rebuild |
| `NOMENCLATURE.md`, `GLOSSARY.md` | Term map (typed relationships); reader glossary | 1 schema, 4/5 fill |
| `branch-ledger.md`, `gaps-handoff.md` | B-NNN forks; ratifiable G-drafts | 1 schema, 4/5 fill |
| `evidence-index.md` | Generated: entry → artifacts | 6 |
| `subjects/<slug>.md` | Subject pages with E-NNN entries + open-problems | 5 |
| `audit/schema.md` | The finding-record JSON schema (interface for Task 4) | 1 |
| `audit/chunks.md` | Phase-0 corpus partition | 3 |
| `audit/findings/*.json` | Phase-1 extraction records | 4 |
| `audit/manifest.md` | Every corpus file → disposition (completeness proof) | 4 draft, 6 final |
| `audit/verification-followups.md` | Downgraded/unconfirmed claims (VF-NNN) | 4/6 |
| `audit/illustrations.md` | Candidate figures per subject | 5 |
| `tools/build_site.py` | stdlib markdown→single-HTML generator (KaTeX CDN) | 2 |
| `site/index.html` | Generated rendering | 6 |

---

### Task 1: Scaffold the repo — files, schemas, templates

**Files:** all the "schema/seed" rows above. No tests (content scaffolding).

**Interfaces produced:** the finding-record JSON schema (`audit/schema.md`) that Task 4's readers emit against; the entry/nomenclature/branch/VF/illustration markdown templates (copied verbatim from the spec §3, §4, §6, §8.1, §8.2).

- [ ] **Step 1: Write `CORPORA.md`** — namespace table:

```markdown
# Corpora
| namespace | root | status |
|-----------|------|--------|
| cella | /home/wlloyd/Cella Framework | audited (this build) |
| lev4  | /home/wlloyd/Lloyd_Engine_V4 | follow-up (not yet audited) |
```

- [ ] **Step 2: Write `audit/schema.md`** — the Phase-1 finding-record schema, the central interface. One record per corpus file:

````markdown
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
````

- [ ] **Step 3: Write template files** with the spec's verbatim templates + a POPULATION-PENDING note in each: `NOMENCLATURE.md` (§4 N-row), `branch-ledger.md` (§6 B-record), `gaps-handoff.md` (G-draft note), `audit/manifest.md` (header + column spec), `audit/verification-followups.md` (§8.1 VF-row), `audit/illustrations.md` (§8.2 per-subject block), `GLOSSARY.md` (both-directions note), `evidence-index.md` (generated-file note).

- [ ] **Step 4: Write `TAXONOMY.md`** with the seed subjects (spec §5) each as a heading with a one-line scope, marked "seed — rebuilt from audit findings in Task 4".

- [ ] **Step 5: Write `README.md`** — what this is, the three-reader premise, how to read an entry (the layered register), the status + relationship vocabularies, and "process-agnostic" statement. Point to `site/index.html` for the rendered view.

- [ ] **Step 6: Commit**

```bash
cd /home/wlloyd/Lloyd_Mathematics_Encyclopedia
git add -A && git commit -m "scaffold: schemas, templates, seed taxonomy, README"
```

---

### Task 2: `tools/build_site.py` — the single-file HTML generator (TDD)

**Files:** Create `tools/build_site.py`; Test `tools/test_build_site.py`. Python stdlib only.

**Interfaces:**
- Produces: `build_site.py` with `render_site(src_dir: Path) -> str` (returns one HTML string) and a `__main__` that writes `site/index.html`.
- Consumes: the markdown files (subjects/, TAXONOMY, NOMENCLATURE, GLOSSARY, branch-ledger). Robust to missing/empty files (renders an empty-state page) so it runs before authoring.

- [ ] **Step 1: Write the failing test — empty corpus renders a valid shell**

```python
# tools/test_build_site.py
from pathlib import Path
import build_site
def test_empty_renders_shell(tmp_path):
    (tmp_path / "subjects").mkdir()
    (tmp_path / "TAXONOMY.md").write_text("# Taxonomy\n")
    html = build_site.render_site(tmp_path)
    assert "<!doctype html" in html.lower()
    assert "katex" in html.lower()            # KaTeX CDN present
    assert "Taxonomy" in html
```

- [ ] **Step 2: Run it, verify it fails** — `cd tools && python3 -m pytest test_build_site.py -x` → fails (no `render_site`).

- [ ] **Step 3: Implement `render_site`** — minimal: read markdown files; a small stdlib markdown→HTML converter (headings, bold, lists, links, code, tables, `$…$` left intact for KaTeX); assemble one HTML doc with: `<head>` containing a KaTeX CDN `<link>`+`<script>`+auto-render `<script>` (delimiters `$…$`, `$$…$$`) and inline CSS; a sidebar nav built from subject files + top docs; a main pane concatenating rendered sections with `id` anchors; status badges (CSS classes per status value); the whole thing theme-light, print-friendly. Return the string; `__main__` writes `site/index.html`.

- [ ] **Step 4: Run tests, pass.** Add tests: an entry with `$E(m)$` keeps the LaTeX delimiters in output (KaTeX renders client-side); a `status: machine-verified` line becomes a badge span; a cross-link `E-014` becomes an anchor. Implement until green.

- [ ] **Step 5: Smoke-render the current (scaffold) repo** — `python3 tools/build_site.py && test -s site/index.html` → non-empty. Open-check the `<title>` and that no raw `<script>` from content is injected (escape HTML in text nodes).

- [ ] **Step 6: Commit** — `git add tools site && git commit -m "feat: stdlib single-file HTML site generator with KaTeX"`

---

### Task 3: Phase 0 — corpus scope + chunk manifest

**Files:** Create `audit/chunks.md`. Mechanical (a script + judgment).

- [ ] **Step 1: Enumerate in-scope files** from the Cella repo per the Global-Constraints scope default:

```bash
cd "/home/wlloyd/Cella Framework"
git ls-files research docs/files docs/m2_out_2026-07-10 docs/architecture docs/pathfinder archive/pre-canon archive/Reference_Material > /tmp/enc_inscope.txt
wc -l /tmp/enc_inscope.txt   # ~290 files
```

- [ ] **Step 2: Partition into ~14–16 balanced chunks** by area and content volume (huge `.md`/`.tex` count more than a tiny `.json`). Write `audit/chunks.md`: each chunk = an id, a file list (namespaced `cella:` paths), and a one-line area label. `archive/Reference_Material` is in-scope work — chunk it by its subdirectories, same as any other area. Binary/zip/pdf files: list them with an intended handling note (pdf → read text; zip → list-contents only unless a member is uniquely cited).

- [ ] **Step 3: Sanity-check coverage** — every path in `/tmp/enc_inscope.txt` appears in exactly one chunk:

```bash
# count files assigned in chunks.md vs enumerated; must match
```
Report the two counts; they must be equal.

- [ ] **Step 4: Commit** — `git add audit/chunks.md && git commit -m "audit: corpus scope + chunk partition (phase 0)"`

---

### Task 4: Phases 1–3 — extraction, synthesis, adversarial verification (WORKFLOW)

**Execution:** authored + run via the **Workflow** tool. Not TDD. Deliverables are files under `audit/`. The controller reads results, not raw corpus.

**Interfaces:**
- Consumes: `audit/chunks.md`, `audit/schema.md`.
- Produces: `audit/findings/<chunk>.json` (validated finding records) · a merged `audit/synthesis.json` (deduped claims, derived taxonomy, correlated branch points, draft nomenclature) · `audit/manifest.md` (draft) · `audit/verification-followups.md` (VF rows) · a `verified` flag on each record.

- [ ] **Step 1: Author the workflow script** (`Workflow` tool, `scriptPath` persisted). Structure:
  - `meta` with phases `Extract`, `Synthesize`, `Verify`.
  - **Extract (parallel, one agent per chunk):** each agent reads its chunk's files IN the Cella repo, emits an array of finding records conforming to `audit/schema.md` (use the agent `schema` option so output is validated JSON). Prompt embeds: the schema, the process-agnostic rule, the six status values + evidence-must-exist rule, the five relationship values, and "account for every file (included/reference-only/excluded)".
  - **Synthesize (barrier — needs all extractions):** one agent (or a small map-reduce) merges all records and **curates**: (a) collapse `duplicate_of`/`supersedes` chains so each distinct result is ONE canonical claim (others become also-appears/supersession notes, not entries); (b) partition surviving claims by `significance` — `substantive` → entry candidates, `minor` → subject "further results" candidates, `trivial` → dropped to manifest only; (c) derive the subject taxonomy from actual `subject_tags`; (d) correlate `branch_point`s across files (same context from two files = one B-record); (e) assemble the nomenclature candidate list. Emits `audit/synthesis.json` (curated: entry-candidates, further-results, dropped-trivial counts) + a proposed `TAXONOMY.md` rebuild. **Report the funnel: files read → raw claims → after dedup → substantive entries → minor → trivial-dropped**, so curation is visible and auditable.
  - **Verify (parallel):** checkers take (a) every `machine-verified` claim → confirm the `evidence_artifacts` path exists in the Cella repo (100%); (b) a sample of other claims → re-read source vs claim; (c) every nomenclature mapping → compare corpus definition vs classical definition, mark `verified` or `disputed-pending`. Failures: downgrade status + emit a VF row; NEVER drop the claim. Use `schema` for verdict objects.
- [ ] **Step 2: Run the workflow** (`Workflow` tool). Watch `/workflows`; on completion read the journal/result summary, not the raw corpus.
- [ ] **Step 3: Controller validation** — confirm: (a) file count in findings == chunk file count (completeness); (b) every `machine-verified` survivor has an existence-checked artifact; (c) VF list captures all downgrades; (d) taxonomy derived. If a chunk agent returned null/partial, re-dispatch just that chunk (resume).
- [ ] **Step 4: Commit** — `git add audit && git commit -m "audit: extraction + synthesis + verification (phases 1-3)"`

---



### Task 4b: Relations sweep (cross-document upgrade/supersession discovery)

Runs after extraction, before merge. Discovers what MR-rulings would otherwise hand-enter:
- [ ] **Step 1 (mechanical, ~free):** grep every in-scope doc for (a) mentions of other corpus doc names/stems, (b) relation phrases (supersede/correct/upgrade/replace/extend/improve/refine/formerly/"previous version"). Emit candidate edge list `audit/relations_candidates.json`.
- [ ] **Step 2 (targeted agents, Sonnet):** only for docs with candidates — classify each edge `upgrades|corrects|extends|uses|contradicts` with the verbatim grounding sentence. No grounding sentence → no edge. Write `audit/relations.json`.
- [ ] **Step 3 (merge input):** merge consumes relations.json + object-collision pairs (units sharing internal_terms across sources) + draft chains + maintainer_rulings.md (override only). Consolidation presents upgraded accounts; inventory marks `upgraded-by`.
- [ ] **Known-answer test:** the sweep must independently rediscover MR-001 (LANDEN v1.1 + LOCAL_CURVATURE v1.0 upgrade galois_horizon_cover v1.0). Failure = sweep defect; fix before trusting its output.
- Extraction contract addendum (future runs incl. lev4): each unit/record gains optional `relations:[{target_doc, relation, grounding_quote}]` so in-document declarations are captured at read time.

### Task 5: Phase 4 — authoring (WORKFLOW)

**Execution:** Workflow tool, parallel per subject. Deliverables are the human-facing markdown.

**Interfaces:**
- Consumes: `audit/synthesis.json` (verified), `audit/schema.md`, the spec's entry/nomenclature/branch templates.
- Produces: `subjects/<slug>.md` (each: overview + E-entries + open-problems), `NOMENCLATURE.md` (filled), `branch-ledger.md` (filled), `GLOSSARY.md` (filled), `audit/illustrations.md` (per-subject candidates), the rebuilt `TAXONOMY.md`.

- [ ] **Step 1: Author the authoring workflow** — one agent per subject (from the derived taxonomy). Each agent receives only the verified, **curated** finding records tagged to its subject + the templates, and writes: the subject overview (layered register), one `E-NNN` entry per **substantive** claim (standard name primary, corpus alias, plain/precise/status/evidence/relationship/connections), a **"Further established results"** list of the `minor` items (one line + evidence pointer each — kept, not elevated), the "open problems" section (its `B-`/`G-` items), and its `audit/illustrations.md` block. `trivial` claims are NOT written anywhere but the manifest. A separate agent assembles `NOMENCLATURE.md` + `GLOSSARY.md` from the verified mapping; another assembles `branch-ledger.md` from correlated branch points and drafts `gaps-handoff.md` G-entries for still-live branches. Global `E-`/`N-`/`B-` id assignment is centralized (controller passes each subject an id range) to avoid collisions.
- [ ] **Step 2: Run the workflow;** read results.
- [ ] **Step 3: Controller validation** — every verified claim maps to an entry; every entry has a resolvable `Evidence.` line; no process language (grep a stoplist: `campaign|gate|session|lead-?[0-9]|MCP|workflow` in `subjects/` — audit hits, allow only genuine math uses); every `N-` row has a `relationship` from the five; every subject page has all three sections.
- [ ] **Step 4: Commit** — `git add subjects NOMENCLATURE.md GLOSSARY.md branch-ledger.md gaps-handoff.md TAXONOMY.md audit/illustrations.md && git commit -m "author: subject pages, nomenclature, branch ledger, illustrations (phase 4)"`

---

### Task 6: Phase 5 — assembly, generation, handoff

**Files:** `evidence-index.md`, finalize `audit/manifest.md` + `audit/verification-followups.md`, `site/index.html`.

- [ ] **Step 1: Generate `evidence-index.md`** — a small stdlib script walks `subjects/*.md`, extracts each entry's id + `Evidence.` artifacts by matching backtick-delimited pointers `` `(cella|lev4):[^`]+` `` (NOT whitespace tokenization — paths contain spaces), resolves each against its namespace root from `CORPORA.md` (`os.path.exists` on the exact path), and writes the index. Every unresolved pointer must already be a VF row (else add it). Report resolved/unresolved counts.
- [ ] **Step 2: Finalize `audit/manifest.md`** — every corpus file (in-scope, reference-only, excluded) with its disposition and the entry/branch/exclusion it fed. Assert the file count equals the Task-3 enumeration total. This is the completeness proof.
- [ ] **Step 2b: VF reconciliation (spec §8.3)** — normalize every row in `audit/verification-followups.md` to the lifecycle schema (`raised`/`recheck`/`status`/`resolution` fields, keyed to the entry's stable `claim_key`); set `status: open`. Then close via two tiers: (i) mechanical — evaluate each `open` VF's `recheck` predicate against the live corpus (`os.path.exists`, targeted grep); (ii) semantic — a VF also closes if the linked entry's status, re-derived from the current full corpus in this run, meets/exceeds the claimed level via ANY evidence (this is what catches an independent-route/by-product re-proof). On close: `status: resolved`, fill `resolution` with the substantiating evidence + date + route (`same-artifact` | `independent`), upgrade the entry's status/Evidence, drop its provisional back-link. Every entry still downgraded keeps a `status provisional — see VF-NNN` back-link. Report open/resolved(by route)/accepted counts. (First audit has no prior VFs to reconcile; this is the mechanism from the 2nd audit on.)
  - Prereq for cross-run closure: each entry carries a **stable `claim_key`** = a content hash of the normalized claim text, computed deterministically during assembly (Task 6) — no synthesis re-run needed — and stored on the entry. It gives the same statement one identity across re-audits, so a new differently-evidenced result MATCHES an open VF's claim (by `claim_key`, plus an agent near-match judgment) instead of spawning an orphan entry. First audit: just stamp the keys; cross-run matching begins at audit #2.
- [ ] **Step 3: Build the site** — `python3 tools/build_site.py`; open-check `site/index.html`: nav lists every subject, math delimiters present for KaTeX, badges render, cross-links anchor, open-problems sections present.
- [ ] **Step 4: Prepare the GAPS handoff** — present `gaps-handoff.md` G-drafts to the user for ratification; on approval (separate action) they are added to the Cella `STATE/GAPS.md`. Do NOT write into the Cella repo without explicit ratification.
- [ ] **Step 5: Commit + final review** — `git add -A && git commit -m "assemble: evidence index, manifest, site (phase 5)"`. Then dispatch the final whole-repo review (superpowers:requesting-code-review) over the encyclopedia: spec-coverage, process-agnosticism, evidence resolvability, nomenclature typing, completeness manifest.

---

## Self-review notes

- **Spec coverage:** entry schema §3 → Task 5; status §3.1 → global constraint + Task 4 verify; nomenclature §4 → Task 4 verify + Task 5; taxonomy §5 → Task 3/4; branch ledger §6 → Task 4/5; manifest §7 → Task 4/6; pipeline §8 → Tasks 3–6; VF §8.1 → Task 4/6; illustrations §8.2 → Task 5; site §9 → Task 2/6; success criteria §10 → validations in Tasks 4–6.
- **The finding-record schema (Task 1 Step 2) is the load-bearing interface** — Tasks 4 and 5 both bind to it; keep it precise.
- **Workflow tasks (4,5) are not TDD** — their acceptance is the controller-validation step (completeness count, artifact resolvability, process-language grep, id-collision check), not unit tests.
- **No content is written into the Cella repo** except via the ratified GAPS handoff (Task 6 Step 4) — the encyclopedia is a separate repo.
- **Deferred:** Lloyd_Engine_V4 audit (`lev4:` namespace); figure generation (identified in `audit/illustrations.md`, not produced); offline KaTeX vendoring; LaTeX/PDF build.
