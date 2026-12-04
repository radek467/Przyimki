# -*- coding: utf-8 -*-
"""Mechanical part of DIFFICULTY.md (the rest needs a human/agent reviewer).
Usage: python -X utf8 check_difficulty.py banks/grammar/L01.jsonl [...]  |  --all
Errors (exit 1):
  D-CUE   PS cue words contain the answer's preposition (Q2)
  D-LABEL a parenthesised cue after a gap that names a case or translates the gap (Q2)
  D-DUP   a repeated word in the answer or a variant (generator glitch)
  D-COPY  the item's correct sentence is copied from the lesson's rule card or explanation (a free point)
  D-SAME  more than 50 % of GF/MC answers in a file are one and the same answer (Q1)
Warnings:
  D-HINT  hint names the case label that maps to the answer (heuristic word list)
  D-MC2   MC with only 2 options
  D-TR    scored items without a Polish translation 'tr' (Q12; error for lessons in TR_REQUIRED)
"""
import glob, json, os, re, sys
try: sys.stdout.reconfigure(encoding="utf-8")
except Exception: pass
HERE = os.path.dirname(os.path.abspath(__file__))
PREPS = {"di", "d'", "a", "ad", "da", "in", "con", "su", "per", "tra", "fra"}
ART = r"(?:al|allo|alla|ai|agli|alle|all'|del|dello|della|dei|degli|delle|dell'|dal|dallo|dalla|dai|dagli|dalle|dall'|nel|nello|nella|nei|negli|nelle|nell'|sul|sullo|sulla|sui|sugli|sulle|sull'|col|coi)"
LABELS = ["właściciel", "słuchacz", "adresat", "pochodzenie", "przyjazd", "ile to trwa", "od ", "w maju", "do domu",
          "razem z", "sposób", "dodatek", "zawartość", "język", "autor", "kierunek", "miasto)", "kraj)", "osoba)", "komu", "z kim", "czyja", "portret"]
HINT_BAD = ["właściciel", "materiał", "zawartość", "pochodzenie", "komu", "z kim", "od kiedy", "od jak dawna",
            "stan czy zdarzenie", "chwila czy trwa", "okres życia", "pora roku", "środek transportu", "to kraj", "to miasto"]
TR_REQUIRED = {f"L{n:02d}" for n in range(1, 30)}  # S3b: all lessons L01-L29 and all drip cards (loc.*) need tr
MAIN = {"L01": "di", "L02": "a", "L03": "da", "L04": "in", "L05": "con", "L06": "su", "L07": "per", "L08": "tra"}


def prep_of(ans):
    a = ans.strip().lower()
    if a in PREPS or re.fullmatch(ART, a): return a
    m = re.match(r"(d')", a)
    return m.group(1) if m else None


def _norm(x):
    x = re.sub(r"<[^>]+>|[*_]", "", str(x)).lower()
    x = re.sub(r"[.,!?;:–—\-\"„”]", " ", x)
    return re.sub(r"\s+", " ", x).strip()


def card_sentences(L):
    out = set()
    for sub in ("rules", "explain"):
        f = os.path.join(HERE, "banks", sub, L + ".json")
        if not os.path.exists(f): continue
        txt = json.dumps(json.load(open(f, encoding="utf-8")), ensure_ascii=False)
        for m in re.finditer(r'"it": "([^"]+)"', txt): out.add(_norm(m.group(1)))
        for m in re.finditer(r"\*([^*]{12,})\*", txt): out.add(_norm(m.group(1)))
    return {x for x in out if len(x.split()) >= 4}


def full_sentence(i):
    t, p, a = i["type"], i.get("prompt", ""), i.get("answer", "")
    if t in ("GF", "MC", "PI"): return p.split(chr(10))[0].replace("___", a)
    if t in ("SF", "PS", "PF", "TF", "FX"): return a
    return ""


def check(f):
    errs, warns = [], []
    its = [json.loads(l) for l in open(f, encoding="utf-8") if l.strip()]
    L = os.path.splitext(os.path.basename(f))[0]
    gaps, same = 0, 0
    from collections import Counter
    cnt = Counter()
    notr = 0
    cards = card_sentences(L)
    for i in its:
        t, p, a, iid = i["type"], i.get("prompt", ""), i.get("answer", ""), i["id"]
        if t == "PS" and "\n" in p:
            cue = p.split("\n", 1)[1]
            words = re.findall(r"[\w']+", cue.lower())
            ans_preps = {w for w in re.findall(r"[\w']+", a.lower()) if w in PREPS or re.fullmatch(ART, w)}
            hit = sorted(set(words) & ans_preps)
            if hit: errs.append(f"{iid} D-CUE PS cue contains {hit}")
        if t in ("GF", "CT", "MC"):
            for m in re.finditer(r"___\s*\(([^)]*)\)", p):
                c = m.group(1).lower()
                if any(lb in c for lb in LABELS): errs.append(f"{iid} D-LABEL cue '({m.group(1)})'")
        if t in ("GF", "MC") and i.get("mode") != "none":
            gaps += 1
            cnt[a.strip().lower()] += 1
        if i.get("mode") != "none" and not i.get("tr"): notr += 1
        for v in [a] + list(i.get("variants") or []):
            m = re.search(r"\b(\w+) \1\b", v, re.I)
            if m and m.group(1).lower() not in ("che", "ma"): errs.append(f"{iid} D-DUP repeated word '{m.group(0)}' in answer/variant")
        fs = _norm(full_sentence(i))
        if fs and fs in cards: errs.append(f"{iid} D-COPY the correct sentence is a rule-card/explanation example")
        h = (i.get("hint") or "").lower()
        if any(w in h for w in HINT_BAD): warns.append(f"{iid} D-HINT '{i.get('hint')}'")
        elif re.search(r"\bkusi\b|\bczy (ma|przyjmuje) .{0,20}rodzajnik", h): warns.append(f"{iid} D-HINT3 hint names the trap or asks the answer as yes/no: '{i.get('hint')}'")
        elif re.search(r"\b\w+( \w+)? czy \w+( \w+)?\?", h): warns.append(f"{iid} D-HINT2 either/or hint, check that the halves do not map onto the options: '{i.get('hint')}'")
        if t == "MC" and len(i.get("options") or []) < 3: warns.append(f"{iid} D-MC2 only 2 options")
    if notr:
        msg = f"{L} D-TR {notr} scored items without 'tr' (Q12)"
        (errs if (L in TR_REQUIRED or L.startswith("loc.")) else warns).append(msg)
    top, same = (cnt.most_common(1)[0] if cnt else ("", 0))
    if gaps and same / gaps > 0.5:
        errs.append(f"{L} D-SAME {same}/{gaps} GF/MC answers are '{top}' (> 50 %)")
    return errs, warns, (f"{top} {same}", gaps)


def main():
    files = sys.argv[1:]
    if "--all" in files: files = sorted(glob.glob(os.path.join(HERE, "banks", "grammar", "*.jsonl")))
    tot_e = 0
    for f in files:
        if not f.endswith(".jsonl"): continue
        e, w, (s, g) = check(f)
        tot_e += len(e)
        print(f"{os.path.basename(f)}: {len(e)} errors, {len(w)} warnings, most frequent answer {s}/{g}")
        for x in e: print("  ERROR " + x)
        for x in w: print("  warn  " + x)
    print(f"total {tot_e} errors")
    sys.exit(1 if tot_e else 0)


if __name__ == "__main__":
    main()
