# Prompt: author the affected subject page(s) after a merge

After `update_corpus.py merge`, only the subject page(s) whose units changed need re-touching.
For each affected subject `<slug>`:
1. Read `subjects/<slug>.md` (the current prose article) and the new/changed units in
   `audit/merged_units.json` for that subject.
2. Update the TEACHING OVERVIEW only if a new SUBSTANTIVE result changes the current-state account
   (faithful relay — never invent; a superseded result drops from the prose, its corrected form
   takes its place). Add a full `E-` entry only for a genuinely substantive NEW result (compact
   entry: name → statement → status → evidence pointer). Minor items stay inventory-only.
3. Add any new open conjectures/forks to the "Open problems" section.
4. Do NOT hand-edit the inventory/index/ledgers — `update_corpus.py assemble` regenerates those
   from the data (new units appear automatically as inventory items).
Register: faithful relay, process-agnostic, tags verbatim, pointers backtick-wrapped, math in $...$.
