# -*- coding: utf-8 -*-
"""Stage S1 acceptance check for the inventory (BUILD_PLAN.md §12, §8.3, §16).
Run from _build/:  python -X utf8 check_inventory.py [--no-gt]
Exit code 0 = pass. Prints every error; never edits files."""
import csv, json, os, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
INV = os.path.join(HERE, "inventory")
errs, warns = [], []
E = errs.append
W = warns.append

parts = json.load(open(os.path.join(HERE, "parts.json"), encoding="utf-8"))
P = parts["parts"]
ids = [p["id"] for p in P]
byid = {p["id"]: p for p in P}
pairs = list(csv.DictReader(open(os.path.join(INV, "lexical_pairs.tsv"), encoding="utf-8"), delimiter="\t"))
cases = list(csv.DictReader(open(os.path.join(INV, "cases.tsv"), encoding="utf-8"), delimiter="\t"))

# 1 lesson count (O2: 57-64)
if not 57 <= len(P) <= 64:
    E(f"lesson count {len(P)} outside 57-64")
if len(set(ids)) != len(ids):
    E("duplicate lesson ids")

# 2 needs acyclic and backward-only
for p in P:
    for n in p["needs"]:
        if n not in byid:
            E(f"{p['id']} needs unknown {n}")
        elif ids.index(n) >= ids.index(p["id"]):
            E(f"{p['id']} needs later or same lesson {n}")

# 3 every case exactly once, unique ids
cc = Counter(c["case_id"] for c in cases)
for k, v in cc.items():
    if v > 1:
        E(f"case {k} appears {v} times")
pc = Counter(p["id"] for p in pairs)
for k, v in pc.items():
    if v > 1:
        E(f"pair {k} appears {v} times")
for c in cases:
    if c["lesson"] not in byid:
        E(f"case {c['case_id']} in unknown lesson {c['lesson']}")
    if not c["example_it"].strip():
        E(f"case {c['case_id']} has no example")

# 4 competitors: every case has >=1 confusion set and every set has >=2 members course-wide (GRM-08, CORE-14)
members = defaultdict(set)
for c in cases:
    cs = [x for x in c["csets"].split(",") if x]
    if not cs:
        E(f"case {c['case_id']} has no confusion set")
    for x in cs:
        members[x].add(c["case_id"])
for p in pairs:
    for x in [x for x in p["csets"].split(",") if x]:
        members[x].add(p["id"])
for c in cases:
    cs = [x for x in c["csets"].split(",") if x]
    if cs and not any(len(members[x]) >= 2 for x in cs):
        E(f"case {c['case_id']} has no competitor: none of its sets {cs} has a second member")

# 5 rule lessons that teach (not review/test) have cases; lexical lessons have pairs
for p in P:
    review = any(f in p["flags"] for f in ("CP", "FINAL")) or p["title"].startswith("Powtórka") or p["title"].startswith("Całość")
    if p["kind"] == "rule" and not p["cases"] and not review:
        E(f"{p['id']} rule lesson without cases")
    if p["kind"] == "lexical" and not p["pairs"] and not review:
        E(f"{p['id']} lexical lesson without pairs")

# 6 congruency tags (PHR-08)
for p in pairs:
    if p["congruent"] not in ("y", "n", "p"):
        E(f"pair {p['id']} congruent='{p['congruent']}' not y/n/p")

# 7 node sets: <= 6 new targets per node per lesson (PHR-06); no two members of one synonym group in one lesson (PHR-06, CORE-15)
for p in P:
    ps = [q for q in pairs if q["lesson"] == p["id"] and q["drip"] != "yes"]
    nodes = Counter(q["node"] for q in ps)
    for n, k in nodes.items():
        if k > 6:
            E(f"{p['id']} node {n} has {k} new targets (> 6)")
    syn = Counter(q["syn_group"] for q in pairs if q["lesson"] == p["id"] and q["syn_group"])
    for g, k in syn.items():
        if k > 1:
            E(f"{p['id']} has {k} new members of synonym/tight set {g} (CORE-15, PHR-06)")

# 8 drip: <= 1 per lesson, never in CP/FINAL lessons, antonym partners never in one lesson
dl = Counter(q["lesson"] for q in pairs if q["drip"] == "yes")
for l, k in dl.items():
    if k > 1:
        E(f"{l} has {k} micro-cards")
    if any(f in byid[l]["flags"] for f in ("CP", "FINAL")):
        E(f"{l} is a checkpoint/test lesson with a micro-card")
partners = parts["partners"]
cons_lesson = {q["construction"]: q["lesson"] for q in pairs}
for a, b in partners.items():
    if a in cons_lesson and b in cons_lesson and cons_lesson[a] == cons_lesson[b]:
        E(f"antonym partners {a} / {b} in one lesson {cons_lesson[a]}")

# 9 ground truth (BUILD_PLAN §10): every case and pair has a row with status confirmed|variant
if "--no-gt" not in sys.argv:
    gp = os.path.join(INV, "GROUND_TRUTH.tsv")
    if not os.path.exists(gp):
        E("inventory/GROUND_TRUTH.tsv missing")
    else:
        gt = list(csv.DictReader(open(gp, encoding="utf-8"), delimiter="\t"))
        need = {"key", "kind", "item", "rule", "status", "accepted_variants", "source_name", "source_url", "date_checked", "note"}
        if gt and set(gt[0].keys()) != need:
            E(f"GROUND_TRUTH.tsv header {sorted(gt[0].keys())} != {sorted(need)}")
        g = {r["key"]: r for r in gt}
        for k in list(cc) + list(pc):
            r = g.get(k)
            if not r:
                E(f"no ground-truth row for {k}")
            elif r["status"] not in ("confirmed", "variant"):
                E(f"{k}: ground-truth status '{r['status']}' (only confirmed/variant may be taught)")
            elif not r["source_url"].startswith("http"):
                E(f"{k}: ground-truth row without source URL")
        for k in g:
            if k not in cc and k not in pc:
                W(f"ground-truth row {k} matches no case/pair")

for w in warns:
    print("WARN ", w)
for e in errs:
    print("ERROR", e)
print(f"lessons={len(P)} cases={len(cases)} pairs={len(pairs)} errors={len(errs)} warnings={len(warns)}")
sys.exit(1 if errs else 0)
