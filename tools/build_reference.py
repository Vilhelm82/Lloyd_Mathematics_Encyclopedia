#!/usr/bin/env python3
"""build_reference.py — regenerate every reference surface (INDEX, INVENTORY +
per-subject inventories, evidence-index, manifest, NOMENCLATURE, GLOSSARY,
branch-ledger) from the current audit/ state. Idempotent; used by both a full
rebuild and the incremental update harness. New units not covered by a
consolidation map are rendered as singletons, so updates surface automatically.
"""
from __future__ import annotations
import json, os, re, glob, subprocess
from pathlib import Path

def _norm(s): return re.sub(r"\s+", " ", (s or "").lower()).strip()
_PATHFIX = {
    "archive/Reference_Material/archive/old_program_sources/Calc_logs/dbp_four_role_calc_log_v8.md":
        "archive/Reference_Material/reference_state/dbp_four_role_calc_log_v8.md",
}
def _bt(s):
    """Render a source (str or list, possibly multiple paths joined by , or ;) as one
    or more individual backtick-wrapped pointers. Never emits a combined pointer."""
    if isinstance(s, list): parts = s
    else: parts = re.split(r"[;,]\s*", str(s or ""))
    out = []
    for p in parts:
        p = p.strip().replace("cella:", "")
        if not p: continue
        p = _PATHFIX.get(p, p)
        out.append(f"`cella:{p}`")
    return " · ".join(out)
DEPREC = {"directive", "substrate", "product"}
KIND_ORDER = ["theorem","proposition","lemma","corollary","consequence","definition","notation","formula","construction","worked-result","result","example","prediction"]
def _krank(k): k=(k or "").lower(); return KIND_ORDER.index(k) if k in KIND_ORDER else 99

def rebuild_all(root: Path):
    root = Path(root); AUDIT = root / "audit"; CELLA_ROOTS = _corpus_roots(root)
    MU = json.loads((AUDIT / "merged_units.json").read_text())["units"]
    MUD = {u["id"]: u for u in MU}
    S = json.loads((AUDIT / "synthesis.json").read_text())
    subj_title = {t["slug"]: t.get("title", t["slug"]) for t in S["taxonomy"]}
    cella = CELLA_ROOTS.get("cella", "/home/wlloyd/Cella Framework")
    def exists(p): return os.path.exists(os.path.join(cella, p.replace("cella:", "")))

    # ----- inventory (per subject) from consolidation maps + new singletons -----
    (root / "inventory").mkdir(exist_ok=True)
    shown_total = folded_total = 0; master = []; shown_ids = set()
    for t in S["taxonomy"]:
        sl = t["slug"]
        cons = json.loads((AUDIT / "consolidated" / f"{sl}.json").read_text()) if (AUDIT / "consolidated" / f"{sl}.json").exists() else {"clusters": [], "singletons": []}
        merged_of = {cl["canonical"]: cl.get("members", []) for cl in cons.get("clusters", [])}
        # a member is only "covered" (shown as a cross-ref) if its canonical is itself SHOWN.
        # If a canonical was superseded by an update, its non-superseded members resurface as items.
        covered = set(cons.get("singletons", []))
        for c, members in merged_of.items():
            if MUD.get(c, {}).get("superseded_by"): continue
            covered.add(c); covered.update(m["id"] for m in members)
        subj_units = [u["id"] for u in MU if u.get("subject") == sl]
        items = [c for c in merged_of if not MUD.get(c, {}).get("superseded_by")] + list(cons.get("singletons", [])) + [i for i in subj_units if i not in covered]
        items = [i for i in items if i in MUD and not MUD[i].get("superseded_by")]
        items.sort(key=lambda i: (_krank(MUD[i].get("kind")), _norm(MUD[i].get("name", ""))))
        shown_ids.update(items)
        folded = sum(len(v) for v in merged_of.values())
        shown_total += len(items); folded_total += folded
        L = [f"# Inventory — {subj_title.get(sl, sl)}", "",
             f"_{len(items)} consolidated items ({folded} duplicate/restated units folded in as cross-references). Companion to the [subject article](../subjects/{sl}.md)._", "",
             f"[← master inventory](../INVENTORY.md) · [subject article →](../subjects/{sl}.md)", ""]
        cur = None
        for i in items:
            u = MUD[i]; k = (u.get("kind") or "result")
            if k != cur: L.append(f"\n## {k.title()}s\n"); cur = k
            shelf = " · 🔧 shelf" if u.get("reuse_shelf") else ""
            tag = f" — *{u['tag_from_source']}*" if u.get("tag_from_source") else ""
            L.append(f"### {i} · {u.get('name','(unnamed)')}{shelf}")
            L.append(f"{u.get('statement','')}{tag}")
            if u.get("supersedes"): L.append(f"\n> ⬆ supersedes {', '.join(u['supersedes'])}")
            L.append(f"\nSource: {_bt(u.get('source',''))}")
            for m in merged_of.get(i, []):
                mu = MUD.get(m["id"], {})
                L.append(f"- *{m.get('relation','restatement')}*: {mu.get('name','?')} ({m['id']}, {_bt(mu.get('source',''))})")
            L.append("")
        (root / "inventory" / f"{sl}.md").write_text("\n".join(L))
        master.append((sl, subj_title.get(sl, sl), len(items), folded))

    M = ["# Master Inventory", "", "The complete itemised catalogue — every distinct result, definition, notation, and reusable formula, semantically consolidated. Companion to the prose [encyclopedia](README.md).", "",
         f"**{shown_total} consolidated items** across {len(master)} subjects ({folded_total} duplicate/restated units folded). 🔧 marks reusable-shelf items.", "",
         "| Subject | Items | Folded | |", "|---|--:|--:|---|"]
    for sl, title, n, fold in master:
        M.append(f"| {title} | {n} | {fold} | [inventory](inventory/{sl}.md) · [article](subjects/{sl}.md) |")
    (root / "INVENTORY.md").write_text("\n".join(M))

    # ----- A-Z index -----
    idx = []
    for e in S["entries"]:
        idx.append((re.sub(r"^E-\d+ · ", "", e.get("claim", "")[:70]).strip() or e["id"], e["id"], e.get("subject", ""), "subject"))
    for u in MU:
        if u["id"] not in shown_ids: continue  # only consolidated (shown) items, not folded duplicates
        idx.append(((u.get("name") or u["id"]).strip(), u["id"], u.get("subject", ""), "inventory"))
    idx.sort(key=lambda x: x[0].lower())
    L = ["# A–Z Index", "", f"_{len(idx)} entries and inventory items. Entries link to the prose encyclopedia; items to the inventory._", ""]
    cur = ""
    for name, iid, sub, kind in idx:
        first = name[0].upper() if name and name[0].isalpha() else "#"
        if first != cur: L.append(f"\n### {first}\n"); cur = first
        d = "subjects" if kind == "subject" else "inventory"
        L.append(f"- **{name}** — {iid} · [{subj_title.get(sub, sub)}]({d}/{sub}.md)")
    (root / "INDEX.md").write_text("\n".join(L))

    # ----- evidence index -----
    from collections import defaultdict
    ev = defaultdict(set)
    for e in S["entries"]:
        for a in e.get("evidence_artifacts", []): ev[a.replace("cella:", "")].add(e["id"])
    for u in MU:
        if u.get("source"): ev[u["source"].replace("cella:", "")].add(u["id"])
    resolved = sum(1 for a in ev if exists(a))
    L = ["# Evidence Index", "", f"_Every cited artifact → the entries/items resting on it. {resolved}/{len(ev)} resolve on disk._", "", "| Artifact | Cited by |", "|---|---|"]
    for a in sorted(ev):
        mark = "" if exists(a) else " ⚠MISSING"
        ids = sorted(ev[a]); L.append(f"| `cella:{a}`{mark} | {', '.join(ids[:12])}{' …+'+str(len(ids)-12) if len(ids)>12 else ''} |")
    (root / "evidence-index.md").write_text("\n".join(L))

    # ----- manifest -----
    file_units = defaultdict(list)
    for u in MU: file_units[u["source"].replace("cella:", "")].append(u["id"])
    inscope = set()
    if (AUDIT / "chunks.md").exists():
        for line in (AUDIT / "chunks.md").read_text().splitlines():
            m = re.search(r"`cella:([^`]+)`", line)
            if m: inscope.add(m.group(1))
    for pending_path in glob.glob(str(AUDIT / "updates" / "*" / "pending.json")):
        pending = json.loads(Path(pending_path).read_text())
        for reference in pending.get("files", []):
            namespace, separator, relative = reference.partition(":")
            if separator and namespace == "cella":
                inscope.add(relative)
    for u in MU: inscope.add(u["source"].replace("cella:", ""))  # include update-added sources
    L = ["# Manifest — completeness proof", "", f"_Every in-scope corpus file and its disposition. {len(inscope)} files._", "", "| File | Fed | Disposition |", "|---|--:|---|"]
    for f in sorted(inscope):
        ids = file_units.get(f, [])
        L.append(f"| `cella:{f}` | {len(ids)} | {'→ '+str(len(ids))+' items' if ids else 'registered and censused; no distinct elevated content'} |")
    (AUDIT / "manifest.md").write_text("\n".join(L))

    # ----- nomenclature + glossary (synthesis rows + enrichment, deduped) -----
    rows = {}
    for n in S["nomenclature"]:
        k = _norm(n.get("internal"))
        if k: rows[k] = {"internal": n.get("internal"), "standard": n.get("standard"), "relationship": n.get("relationship", ""), "dep": any(d in k for d in DEPREC)}
    for f in glob.glob(str(AUDIT / "enrich" / "*.json")) + glob.glob(str(AUDIT / "updates" / "*" / "enrich.json")):
        if os.path.basename(f).startswith("_in_"): continue
        for n in json.loads(Path(f).read_text()).get("nomenclature", []):
            k = _norm(n.get("internal"))
            if k and k not in rows:
                rows[k] = {"internal": n.get("internal"), "standard": n.get("standard"), "relationship": n.get("relationship", ""), "dep": n.get("deprecated") or any(d in k for d in DEPREC)}
    allrows = sorted(rows.values(), key=lambda x: _norm(x["internal"]))
    L = ["# Nomenclature", "", f"_{len(allrows)} internal terms → externally-recognised terminology. Deprecated jargon marked; historical alias only._", "", "| Internal term | Standard term / description | Relationship | |", "|---|---|---|---|"]
    for r in allrows: L.append(f"| {r['internal']} | {r['standard']} | {r['relationship']}{' **deprecated-alias**' if r['dep'] else ''} | |")
    (root / "NOMENCLATURE.md").write_text("\n".join(L))
    G = ["# Glossary", "", "_Any term and its counterpart._", "", "## Internal → standard", ""] + [f"- **{r['internal']}** — {r['standard']}" for r in allrows]
    (root / "GLOSSARY.md").write_text("\n".join(G))

    # ----- branch/open-problems ledger (synthesis branches + enrichment directions) -----
    def s2(x): return ", ".join(map(str, x)) if isinstance(x, list) else str(x or "")
    by_conj = {}; new_forks = []
    for f in glob.glob(str(AUDIT / "enrich" / "*.json")) + glob.glob(str(AUDIT / "updates" / "*" / "enrich.json")):
        if os.path.basename(f).startswith("_in_"): continue
        E = json.loads(Path(f).read_text()); sl = E.get("subject", "")
        for od in E.get("open_directions", []):
            od["source"] = s2(od.get("source")); od["statement"] = s2(od.get("statement")); od["tag"] = s2(od.get("tag"))
            (new_forks.append((sl, od)) if od.get("type") == "branch" else by_conj.setdefault(sl, []).append(od))
    L = ["# Open Problems & Live Directions", "", "_Forks where a valuable route was left untaken, plus open conjectures/directions. Ratifiable into the STATE gap ledger._", "", "## Forks", ""]
    for b in S["branches"]: L.append(f"- **{b.get('id','B-?')}** — {s2(b.get('context'))[:100]} · *still-live:* {s2(b.get('still_live'))}")
    for sl, od in new_forks: L.append(f"- **[{subj_title.get(sl, sl)}]** {od['statement'][:120]}" + (f" · {_bt(od['source'])}" if od['source'] else ""))
    L.append("\n## Open conjectures & directions (by subject)\n")
    for sl in sorted(by_conj):
        L.append(f"### {subj_title.get(sl, sl)}")
        for od in by_conj[sl]:
            L.append(f"- {od['statement'][:160]}" + (f" — *{od['tag']}*" if od['tag'] else "") + (f" · {_bt(od['source'])}" if od['source'] else ""))
        L.append("")
    (root / "branch-ledger.md").write_text("\n".join(L))
    return {"inventory_items": shown_total, "folded": folded_total, "index": len(idx), "nomenclature": len(allrows)}

def _corpus_roots(root: Path):
    roots = {}
    for line in (root / "CORPORA.md").read_text().splitlines():
        c = [x.strip() for x in line.split("|") if x.strip()]
        if len(c) >= 2 and c[0] not in ("namespace",) and not c[0].startswith("-") and c[1].startswith("/"):
            roots[c[0]] = c[1]
    return roots

if __name__ == "__main__":
    import sys
    r = rebuild_all(Path(__file__).resolve().parent.parent)
    print("rebuilt:", r)
