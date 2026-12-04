# -*- coding: utf-8 -*-
"""Assemble Włoski/Przyimki/kurs-przyimki.html.
Usage:  python -X utf8 build.py [--upto=L29] [--stub] [--force] [--out=PATH]
  --upto=Lnn  only lessons up to Lnn (pilot / partial build); the trainer shows them as the whole course
  --stub      build with synthetic items for lessons that have no bank yet (engine tests); never a deliverable
  --force     build although bank checks report errors
Steps: inventory check -> bank checks -> DATA -> HTML. Fails on any error unless --force."""
import sys as _s
try: _s.stdout.reconfigure(encoding="utf-8")
except Exception: pass
import csv, datetime, glob, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, ".."))
arg = lambda k, d=None: next((a.split("=", 1)[1] for a in sys.argv if a.startswith("--" + k + "=")), d)
UPTO, FORCE, STUB = arg("upto"), "--force" in sys.argv, "--stub" in sys.argv
OUT = arg("out") or os.path.join(ROOT, "kurs-przyimki.html" if not STUB else "_build/kurs-stub.html")
if STUB and arg("out") is None: OUT = os.path.join(HERE, "kurs-stub.html")


def tsv(name):
    return list(csv.DictReader(open(os.path.join(HERE, "inventory", name), encoding="utf-8"), delimiter="\t"))


def load_jsonl(f):
    return [json.loads(l) for l in open(f, encoding="utf-8") if l.strip()]


def load_dir(sub, ext):
    out = {}
    for f in sorted(glob.glob(os.path.join(HERE, "banks", sub, "*" + ext))):
        out[os.path.splitext(os.path.basename(f))[0]] = f
    return out


KEEP = ("id", "type", "target", "prompt", "answer", "variants", "options", "ok", "expl", "hint", "mode", "confusion_set",
        "l1_contrast", "theme", "gloss", "unlock", "it", "pl", "ex", "congruent", "contrast", "forms", "tr")


def slim(it):
    return {k: it[k] for k in KEEP if k in it and it[k] not in (None, "", [], {})} | {"mode": it.get("mode", "prod")}


def main():
    errors = []
    P = json.load(open(os.path.join(HERE, "parts.json"), encoding="utf-8"))
    parts = P["parts"]
    if UPTO:
        ids = [p["id"] for p in parts]
        parts = parts[: ids.index(UPTO) + 1]
    keep_ids = {p["id"] for p in parts}
    cases = {c["case_id"]: c for c in tsv("cases.tsv")}
    pairs = {c["id"]: c for c in tsv("lexical_pairs.tsv")}
    targets = {}
    for cid, c in cases.items():
        if c["lesson"] in keep_ids:
            targets[cid] = {"k": "case", "lesson": c["lesson"], "label": c["label_pl"], "csets": [x for x in c["csets"].split(",") if x]}
    for pid, c in pairs.items():
        if c["lesson"] in keep_ids:
            targets[pid] = {"k": "pair", "lesson": c["lesson"], "label": c["construction"], "csets": [x for x in c["csets"].split(",") if x],
                            "congruent": c["congruent"], "node": c["node"], "pl": c["pl_gloss"]}
    files = []
    for sub, ext in (("grammar", ".jsonl"), ("lexical", ".jsonl"), ("drip", ".jsonl"), ("rules", ".json"), ("explain", ".json"), ("tests", ".jsonl"), ("writing", ".json")):
        files += list(load_dir(sub, ext).values())
    if files and not STUB:
        r = subprocess.run([sys.executable, "-X", "utf8", os.path.join(HERE, "check_bank.py")] + files, capture_output=True, text=True, encoding="utf-8")
        tail = (r.stdout.strip().splitlines() or [r.stderr[-300:]])[-1]
        print(tail)
        if r.returncode:
            errors.append("bank check failed:\n" + "\n".join(l for l in r.stdout.splitlines() if "error" in l.lower() or l.startswith("ERROR"))[:3000])
    rules, explain, items, drip, tests, writing = {}, {}, {}, {}, {}, {}
    drip_lesson = {}
    for p in parts:
        L = p["id"]
        if p.get("drip"): drip_lesson[p["drip"]] = L
        for sub, store in (("rules", rules), ("explain", explain)):
            f = os.path.join(HERE, "banks", sub, L + ".json")
            if os.path.exists(f): store[L] = json.load(open(f, encoding="utf-8"))
        its = []
        for sub in ("grammar", "lexical"):
            f = os.path.join(HERE, "banks", sub, L + ".jsonl")
            if os.path.exists(f): its += [slim(i) for i in load_jsonl(f)]
        if its: items[L] = its
        if p.get("drip"):
            f = os.path.join(HERE, "banks", "drip", p["drip"] + ".jsonl")
            if os.path.exists(f): drip[p["drip"]] = [slim(i) for i in load_jsonl(f)]
    for f in glob.glob(os.path.join(HERE, "banks", "tests", "*.jsonl")):
        tid = os.path.splitext(os.path.basename(f))[0]
        tests[tid] = [slim(i) for i in load_jsonl(f)]
        for i in tests[tid]: targets.setdefault(i["target"], {"k": "case", "lesson": "", "label": i["target"], "csets": []})
    for f in glob.glob(os.path.join(HERE, "banks", "writing", "*.json")):
        w = json.load(open(f, encoding="utf-8"))
        if not UPTO or w.get("lesson") in keep_ids: writing[w["id"]] = w
    missing = [p["id"] for p in parts if (p["cases"] or p["pairs"]) and p["id"] not in items]
    if missing and not STUB:
        errors.append("no bank for lessons: " + ", ".join(missing))
    if STUB:
        synth(parts, targets, items, drip, rules, explain, missing)
    DATA = {"version": datetime.date.today().isoformat(), "course": P.get("course"), "parts": parts, "rules": rules, "explain": explain,
            "items": items, "drip": drip, "dripLesson": drip_lesson, "tests": tests, "writing": writing, "targets": targets,
            "stub": STUB, "partial": bool(UPTO), "partners": P.get("partners", {})}
    if errors:
        print("\n".join("ERROR " + e for e in errors))
        if not FORCE and not STUB:
            print(f"{len(errors)} errors: build aborted (use --force for a test build)"); sys.exit(1)
    head = open(os.path.join(HERE, "engine_head.html"), encoding="utf-8").read()
    core = open(os.path.join(HERE, "engine_core.js"), encoding="utf-8").read()
    ui = open(os.path.join(HERE, "engine_ui.js"), encoding="utf-8").read()
    data = json.dumps(DATA, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    json.dump(DATA, open(os.path.join(HERE, "data.json"), "w", encoding="utf-8"), ensure_ascii=False)
    html = head + "<script>\nconst DATA = " + data + ";\n</script>\n<script>\n" + core + "\n</script>\n<script>\n" + ui + "\n</script>\n</body>\n</html>\n"
    open(OUT, "w", encoding="utf-8").write(html)
    n_items = sum(len(v) for v in items.values()) + sum(len(v) for v in drip.values())
    print(f"written {OUT} ({len(html)/1e6:.2f} MB): {len(parts)} lessons, {len(rules)} rule cards, {len(explain)} explanations, "
          f"{n_items} items, {len(tests)} tests, {len(writing)} writing tasks, stub={STUB}")


def synth(parts, targets, items, drip, rules, explain, missing):
    """Synthetic items so the engine can be tested before the banks exist (never shipped)."""
    types_rule = ["GF"] * 3 + ["MC", "SF", "PS", "CT", "SI"]
    for p in parts:
        L = p["id"]
        if L in items or not (p["cases"] or p["pairs"]): continue
        its = []
        for c in p["cases"]:
            for k in range(6):
                ty = types_rule[k % len(types_rule)]
                it = {"id": f"{L}-{c['case_id']}-{k}", "type": ty, "target": c["case_id"], "prompt": f"Zdanie ___ ({c['case_id']} {k})", "answer": "a", "variants": [],
                      "expl": "Powód.", "hint": "Podpowiedź.", "mode": "comp" if ty in ("MC", "SI") else "prod", "confusion_set": c.get("csets", []), "theme": "dom"}
                if ty in ("MC", "SI"): it["options"] = ["a", "di", "da"]
                if ty == "SF": it.update(ok=(k % 2 == 0), prompt="Vado a Roma.", answer="Vado a Roma.")
                if ty == "CT": it.update(prompt="Frase 1 ___\nFrase 2 ___", answer="a | di")
                its.append(it)
        for pid in p["pairs"]:
            its.append({"id": f"{L}-{pid}-ic", "type": "IC", "target": pid, "prompt": pid, "answer": pid, "mode": "none", "it": pid, "pl": "znaczenie", "ex": {"it": "Esempio.", "pl": "Przykład."}, "congruent": "y", "forms": [pid]})
            for k, ty in enumerate(["PI", "PC", "GF", "GF", "PF", "FX"]):
                it = {"id": f"{L}-{pid}-{k}", "type": ty, "target": pid, "prompt": f"{ty} {pid} ___", "answer": "x", "variants": [], "expl": "Powód.", "hint": "", "mode": "comp" if ty == "PI" else "prod", "confusion_set": [], "theme": "dom"}
                if ty in ("GF", "FX"): it["unlock"] = "ic" if ty == "GF" else "learned"
                if ty == "PI": it["options"] = ["x", "y"]
                its.append(it)
        items[L] = its
        rules[L] = {"part": L, "title": p["title"], "rule": ["Zasada testowa."], "examples": [{"it": "Esempio.", "pl": "Przykład."}], "contrast": "", "induction": None}
        explain[L] = {"part": L, "sections": [{"h": h, "p": ["Tekst testowy."]} for h in ["O co chodzi", "Jak to jest po polsku", "Zasada", "Pułapki", "Przykłady"]]}
    for p in parts:
        d = p.get("drip")
        if d and d not in drip:
            drip[d] = [{"id": f"D-{d}-ic", "type": "IC", "target": d, "prompt": d, "answer": d, "mode": "none", "it": d, "pl": "znaczenie", "ex": {"it": "Esempio.", "pl": "Przykład."}, "congruent": "y", "forms": [d]}] + \
                      [{"id": f"D-{d}-{k}", "type": ty, "target": d, "prompt": f"{ty} {d} ___", "answer": "x", "variants": [], "expl": "Powód.", "hint": "", "mode": "comp" if ty == "PI" else "prod", "confusion_set": [], "theme": "dom",
                        **({"options": ["x", "y"]} if ty == "PI" else {}), **({"unlock": "ic"} if ty == "GF" else {})} for k, ty in enumerate(["PI", "PC", "GF", "PF"])]
            if d not in targets: targets[d] = {"k": "pair", "lesson": p["id"], "label": d, "csets": [], "congruent": "y", "node": d}


if __name__ == "__main__":
    main()
