#!/usr/bin/env python3
"""update_corpus.py — incremental update harness for the Lloyd Mathematics
Encyclopedia. Folds NEW corpus material into the existing encyclopedia via the
same census→reconcile→consolidate→assemble pipeline, reconciling cleanly against
anything it clashes with or supersedes.

This script owns the DETERMINISTIC steps. The JUDGMENT steps (census extraction of
the new docs, adjudicating reconciliation candidates, authoring affected pages) are
run by a CLI agent following UPDATE.md, using the prompt templates in tools/prompts/.

Subcommands (run in order):
  status                              show current corpus state + next ids
  ingest  <path...> [--namespace cella]
                                      register new corpus files, open an update session
  scan-declared                       grep new docs for supersede/correct/absorb declarations
  collisions <new_findings.json>      object-collision scan: new units vs existing (dup/supersede/clash candidates)
  merge <new_findings.json> <adjudication.json>
                                      apply adjudication: assign ids, fold dups, mark superseded, add units
  assemble                            rebuild INDEX / evidence-index / manifest / nomenclature / glossary /
                                      branch-ledger / inventory + site
Reconciliation rules are enforced in UPDATE.md; this script surfaces candidates and
applies decisions — it never silently resolves a clash.
"""
from __future__ import annotations
import json, os, re, sys, hashlib, subprocess, urllib.parse, argparse, datetime, glob
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AUDIT = ROOT / "audit"
UPDATES = AUDIT / "updates"

def _norm(s): return re.sub(r"\s+", " ", (s or "").lower()).strip()
def _ck(s): return hashlib.sha256(_norm(s).encode()).hexdigest()[:12]
def _load(p, default=None):
    p = Path(p)
    return json.loads(p.read_text()) if p.exists() else default

def corpus_roots():
    """namespace -> local root, from CORPORA.md"""
    roots = {}
    txt = (ROOT / "CORPORA.md").read_text()
    for line in txt.splitlines():
        c = [x.strip() for x in line.split("|") if x.strip()]
        if len(c) >= 2 and c[0] not in ("namespace",) and not c[0].startswith("-") and c[1].startswith("/"):
            roots[c[0]] = c[1]
    return roots

def _units():   return _load(AUDIT / "merged_units.json", {"units": []})["units"]
def _synth():   return _load(AUDIT / "synthesis.json", {"entries": [], "nomenclature": [], "branches": [], "taxonomy": []})
def _next_id(items, prefix):
    n = max((int(re.sub(r"\D", "", i.get("id", "") or "0") or 0) for i in items), default=0)
    return n + 1

# ---------------------------------------------------------------- status
def cmd_status(args):
    U, S = _units(), _synth()
    print(f"units:        {len(U)}  (next U-{_next_id(U,'U'):04d})")
    print(f"entries:      {len(S['entries'])}  (next E-{_next_id(S['entries'],'E'):04d})")
    print(f"nomenclature: {len(S['nomenclature'])}   branches: {len(S['branches'])}   subjects: {len(S['taxonomy'])}")
    rel = _load(AUDIT / "relations.json", {"edges": []})
    print(f"relations:    {len(rel['edges'])} edges")
    print(f"corpus roots: {corpus_roots()}")
    ses = sorted(UPDATES.glob("*/pending.json")) if UPDATES.exists() else []
    print(f"update sessions: {len(ses)}  latest: {ses[-1].parent.name if ses else '(none)'}")

# ---------------------------------------------------------------- ingest
def cmd_ingest(args):
    roots = corpus_roots(); root = roots.get(args.namespace)
    if not root: sys.exit(f"unknown namespace {args.namespace}; known: {list(roots)}")
    stamp = args.session or datetime.datetime.utcfromtimestamp(0).strftime("update-%Y%m%d-%H%M%S")
    # stable session id from the file set (Date.now unavailable / deterministic)
    if not args.session:
        stamp = "update-" + hashlib.sha256("".join(sorted(args.paths)).encode()).hexdigest()[:8]
    sdir = UPDATES / stamp; sdir.mkdir(parents=True, exist_ok=True)
    rels = []
    for p in args.paths:
        ap = Path(p)
        # accept either a corpus-relative path or an absolute path already under root
        rel = os.path.relpath(str(ap.resolve()), root) if ap.is_absolute() else p
        full = Path(root) / rel
        if not full.exists(): sys.exit(f"file not found under {args.namespace}: {rel}")
        rels.append(f"{args.namespace}:{rel}")
    # git-add the new files in the corpus repo so pointers resolve
    try:
        subprocess.run(["git", "-C", root, "add", "--"] + [r.split(":",1)[1] for r in rels], check=False)
    except Exception as e:
        print(f"(warning) could not git add in corpus repo: {e}")
    (sdir / "pending.json").write_text(json.dumps({"namespace": args.namespace, "files": rels}, indent=1))
    print(f"session {stamp}: {len(rels)} files registered -> {sdir/'pending.json'}")
    print("NEXT: run census extraction on each file (tools/prompts/census.md) -> write new_findings.json,")
    print(f"      then: update_corpus.py scan-declared ; collisions {sdir}/new_findings.json")

# ---------------------------------------------------------------- scan-declared
_DECL = re.compile(r"^.{0,160}(supersede[sd]?|corrected|correction of|replaces|flawed|retired|void|absorbed|retired into|deprecat)\b.{0,160}", re.I | re.M)
def cmd_scan_declared(args):
    roots = corpus_roots()
    ses = sorted(UPDATES.glob("*/pending.json"))[-1] if not args.session else UPDATES / args.session / "pending.json"
    pend = json.loads(ses.read_text())
    out = []
    for f in pend["files"]:
        ns, rel = f.split(":", 1); root = roots[ns]
        p = Path(root) / rel
        if not p.exists() or p.suffix not in (".md", ".tex", ".txt"): continue
        for m in _DECL.finditer(p.read_text(errors="ignore")):
            line = m.group(0).strip()
            if re.search(r"v\d|\.md|\.tex|theorem|lemma|\d{4}", line, re.I):
                out.append({"in": f, "line": line[:220]})
    dst = ses.parent / "declared_candidates.json"
    dst.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"{len(out)} declared supersede/correct/absorb candidates -> {dst}")
    print("NEXT: an agent classifies these into typed edges (tools/prompts/reconcile.md).")

# ---------------------------------------------------------------- collisions
def cmd_collisions(args):
    new = json.loads(Path(args.new_findings).read_text())
    new_units = new.get("units", new if isinstance(new, list) else [])
    existing = _units()
    ex_by_term = {}
    for u in existing:
        for t in (u.get("internal_terms") or []):
            ex_by_term.setdefault(_norm(t), []).append(u["id"])
    ex_by_name = {}
    for u in existing:
        ex_by_name.setdefault(re.sub(r"\d+|[^a-z ]", "", _norm(u.get("name",""))).strip(), []).append(u["id"])
    def toks(s): return set(re.findall(r"[a-z]{4,}", _norm(s)[:400]))
    cands = []
    for nu in new_units:
        hits = set()
        for t in (nu.get("internal_terms") or []):
            hits.update(ex_by_term.get(_norm(t), []))
        nk = re.sub(r"\d+|[^a-z ]", "", _norm(nu.get("name",""))).strip()
        hits.update(ex_by_name.get(nk, []))
        nt = toks(nu.get("statement",""))
        scored = []
        for eid in hits:
            eu = next((e for e in existing if e["id"] == eid), None)
            if not eu: continue
            j = len(nt & toks(eu.get("statement",""))) / max(1, len(nt | toks(eu.get("statement",""))))
            scored.append({"existing": eid, "existing_name": eu.get("name"), "jaccard": round(j, 2),
                           "existing_source": eu.get("source"), "existing_status": eu.get("tag_from_source")})
        if scored:
            scored.sort(key=lambda x: -x["jaccard"])
            cands.append({"new_name": nu.get("name"), "new_kind": nu.get("kind"),
                          "new_statement": (nu.get("statement","")[:300]), "candidates": scored[:5]})
    dst = Path(args.new_findings).parent / "collision_candidates.json"
    dst.write_text(json.dumps({"note": "adjudicate each: duplicate|supersedes-existing|superseded-by-existing|clash|distinct",
                               "candidates": cands}, indent=1, ensure_ascii=False))
    print(f"{len(cands)} new units collide with existing material -> {dst}")
    print("NEXT: an agent adjudicates (tools/prompts/reconcile.md) -> adjudication.json.")
    print("      A 'clash' (contradiction) MUST be surfaced to the maintainer before merge.")

# ---------------------------------------------------------------- merge
def cmd_merge(args):
    new = json.loads(Path(args.new_findings).read_text())
    new_units = new.get("units", new if isinstance(new, list) else [])
    adj = json.loads(Path(args.adjudication).read_text())
    decisions = {d["new_name"]: d for d in adj.get("decisions", [])}
    data = _load(AUDIT / "merged_units.json", {"units": []})
    units = data["units"]
    nid = _next_id(units, "U")
    clashes = [d for d in adj.get("decisions", []) if d.get("relation") == "clash" and not d.get("ratified")]
    if clashes:
        sys.exit(f"REFUSING MERGE: {len(clashes)} un-ratified clash(es). Surface to maintainer (maintainer_rulings.md) "
                 f"and set ratified=true per decision before merging. Clashes: {[c['new_name'] for c in clashes]}")
    added = folded = superseded = 0
    byid = {u["id"]: u for u in units}
    for nu in new_units:
        d = decisions.get(nu.get("name"), {"relation": "distinct"})
        rel = d.get("relation", "distinct")
        if rel == "duplicate":
            tgt = byid.get(d.get("existing"))
            if tgt: tgt.setdefault("also_appears", []).append(nu.get("source")); folded += 1
            continue
        if rel == "superseded-by-existing":
            # the new material is older/weaker than what we have — record as also-appears on existing
            tgt = byid.get(d.get("existing"))
            if tgt: tgt.setdefault("also_appears", []).append(nu.get("source")); folded += 1
            continue
        u = dict(nu); u["id"] = f"U-{nid:04d}"; nid += 1
        u["claim_key"] = _ck(u.get("statement", u.get("name", "")))
        u["subject"] = d.get("subject") or nu.get("subject") or "general-results"
        if rel == "supersedes-existing":
            tgt = byid.get(d.get("existing"))
            if tgt:
                tgt["superseded_by"] = u["id"]; tgt["superseded_note"] = d.get("scope", "")
                u.setdefault("supersedes", []).append(d.get("existing")); superseded += 1
        units.append(u); byid[u["id"]] = u; added += 1
    data["units"] = units
    (AUDIT / "merged_units.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    print(f"merge: +{added} new units, {folded} folded (dup/older), {superseded} existing marked superseded.")
    print("NEXT: author the affected subject page(s) + inventory (tools/prompts/author.md), then: update_corpus.py assemble")

# ---------------------------------------------------------------- assemble (reference docs + site)
def _bt(s): s=(s or "").replace("cella:",""); return f"`cella:{s}`" if s else ""
def cmd_assemble(args):
    from build_reference import rebuild_all  # factored assembly
    rebuild_all(ROOT)
    subprocess.run([sys.executable, str(ROOT / "tools" / "build_site.py")], check=False)
    print("assembled: reference docs rebuilt + site rendered. Review site/index.html; commit both repos.")

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status").set_defaults(fn=cmd_status)
    pi = sub.add_parser("ingest"); pi.add_argument("paths", nargs="+"); pi.add_argument("--namespace", default="cella"); pi.add_argument("--session", default=None); pi.set_defaults(fn=cmd_ingest)
    ps = sub.add_parser("scan-declared"); ps.add_argument("--session", default=None); ps.set_defaults(fn=cmd_scan_declared)
    pc = sub.add_parser("collisions"); pc.add_argument("new_findings"); pc.set_defaults(fn=cmd_collisions)
    pm = sub.add_parser("merge"); pm.add_argument("new_findings"); pm.add_argument("adjudication"); pm.set_defaults(fn=cmd_merge)
    sub.add_parser("assemble").set_defaults(fn=cmd_assemble)
    args = ap.parse_args(); args.fn(args)

if __name__ == "__main__":
    main()
