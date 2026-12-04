# -*- coding: utf-8 -*-
# Generator for banks/grammar/L08.jsonl (S3b rewrite). Run: python -X utf8 scratchpad/s3b_L08/gen.py
import json, os, re, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "..", "banks", "grammar", "L08.jsonl")
CS = {"tra.pos": ["BETWEEN"], "tra.fut": ["TIME-DUR"], "tra.group": ["BETWEEN"], "tra.range": ["BETWEEN", "RANGE"],
      "tra.pron": ["BETWEEN"], "tra.choice": ["BETWEEN"], "q.fra": ["Q-PREP", "TIME-DUR"]}
SWAP = {"tra": "fra", "fra": "tra", "Tra": "Fra", "Fra": "Tra"}


def swaps(s):
    toks = re.split(r"(\b(?:[Tt]ra|[Ff]ra)\b)", s)
    idx = [i for i, t in enumerate(toks) if t in SWAP]
    out = set()
    for combo in itertools.product([0, 1], repeat=len(idx)):
        t2 = list(toks)
        for b, i in zip(combo, idx):
            if b: t2[i] = SWAP[t2[i]]
        out.add("".join(t2))
    return out


def I(t, tg, p, a, ex, tr, hint="", v=(), opts=None, ok=None, l1="", th="dom", gl=None):
    return dict(type=t, target=tg, prompt=p, answer=a, variants=list(v), options=opts, ok=ok, expl=ex, hint=hint,
                l1_contrast=l1, theme=th, gloss=gl or {}, tr=tr)


ITEMS = []
exec(open(os.path.join(HERE, "items.py"), encoding="utf-8").read())

rows = []
for n, it in enumerate(ITEMS, 1):
    t = it["type"]
    a = it["answer"]
    vs = []
    if not (t == "SF" and it["ok"]):
        for base in [a] + it["variants"]:
            for s in sorted(swaps(base)):
                if s != a and s not in vs: vs.append(s)
    else:
        vs = []
    mode = "comp" if t in ("SI", "MC") else "prod"
    rows.append({"id": f"L08-{n:03d}", "type": t, "target": it["target"], "prompt": it["prompt"], "answer": a,
                 "variants": vs, "options": it["options"], "ok": it["ok"] if t == "SF" else None, "expl": it["expl"].replace(": *", " – *"),
                 "hint": it["hint"], "mode": mode, "confusion_set": CS[it["target"]], "l1_contrast": it["l1_contrast"],
                 "theme": it["theme"], "gloss": it["gloss"], "tr": it["tr"], "unlock": ""})
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    for r in rows: f.write(json.dumps(r, ensure_ascii=False) + "\n")
from collections import Counter
print(len(rows), Counter(r["type"] for r in rows))
print(Counter(r["target"] for r in rows))
print("prod", sum(r["mode"] == "prod" for r in rows), "comp", sum(r["mode"] == "comp" for r in rows))
sf = [r for r in rows if r["type"] == "SF"]; print("SF ok", sum(r["ok"] for r in sf), "/", len(sf))
g = [r for r in rows if r["type"] in ("GF", "MC")]
print("GF/MC non-tra", sum(r["answer"].lower() not in ("tra", "fra") for r in g), "/", len(g))
for tg in CS: print(tg, sum(1 for r in rows if r["target"] == tg and r["mode"] == "prod"), "prod")
