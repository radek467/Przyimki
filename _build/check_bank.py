# -*- coding: utf-8 -*-
"""Validator for the prepositions course banks (FORMATS.md). Fork in spirit of Włoski/B1/_build/check_bank.py.
Run from _build/:  python -X utf8 check_bank.py <files…>      (or: --all)
Prints every error with file:line; exit 1 if any error. Never edits files."""
import csv, glob, json, os, re, sys
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "banks")
parts = json.load(open(os.path.join(HERE, "parts.json"), encoding="utf-8"))["parts"]
PART = {p["id"]: p for p in parts}
ORDER = [p["id"] for p in parts]
CASES = {c["case_id"]: c for c in csv.DictReader(open(os.path.join(HERE, "inventory", "cases.tsv"), encoding="utf-8"), delimiter="\t")}
PAIRS = {p["id"]: p for p in csv.DictReader(open(os.path.join(HERE, "inventory", "lexical_pairs.tsv"), encoding="utf-8"), delimiter="\t")}

TYPES_RULE = {"SI", "GF", "TF", "MC", "CT", "PS", "SF"}
TYPES_LEX = {"IC", "PI", "PC", "GF", "PF", "FX", "CT", "TR"}
TYPES_TEST = {"SI", "GF", "TF", "MC", "CT", "PS", "SF", "PI", "PC", "PF", "FX"}
COMP = {"SI", "MC", "PI"}
THEMES = {"dom", "praca", "zakupy", "podróże", "zdrowie", "biuro", "rodzina", "pogoda", "wiadomości", "szkoła",
          "kultura", "przyroda", "jedzenie", "technologia", "miasto", "czas wolny"}
REQ = ["id", "type", "target", "prompt", "answer", "variants", "options", "ok", "expl", "hint", "mode",
       "confusion_set", "l1_contrast", "theme", "gloss", "unlock"]
HEADS = ["O co chodzi", "Jak to jest po polsku", "Zasada", "Pułapki", "Przykłady"]
LONG_EXPLAIN = {"L21", "L26", "L27", "L36", "L48", "L49", "L50", "L51"}

errors = []
def err(f, ln, msg):
    errors.append(f"{os.path.relpath(f, HERE)}:{ln}: {msg}")

def sentences(s):
    s = re.sub(r"<[^>]+>", "", s)
    return [x for x in re.split(r"(?<=[.?;:])\s+(?=[A-ZĄĆĘŁŃÓŚŹŻ*„])", s.strip()) if x.strip()]

SINGLE_PREP_UPTO = 8  # L01–L08 teach one preposition each (S3b)

def lesson_index(lid):
    return ORDER.index(lid) if lid in ORDER else -1

def target_lesson(t):
    if t in CASES:
        return CASES[t]["lesson"]
    if t in PAIRS:
        return PAIRS[t]["lesson"]
    return None

def load_jsonl(f):
    out = []
    for i, line in enumerate(open(f, encoding="utf-8"), 1):
        if not line.strip():
            continue
        try:
            out.append((i, json.loads(line)))
        except json.JSONDecodeError as e:
            err(f, i, f"invalid JSON: {e}")
    return out

# index of intro-card phrases per lesson (for PI options, PHR-05)
def ic_index(root):
    idx = {}
    for f in glob.glob(os.path.join(root, "lexical", "*.jsonl")) + glob.glob(os.path.join(root, "drip", "*.jsonl")):
        for _, it in load_jsonl(f):
            if it.get("type") == "IC":
                lid = target_lesson(it.get("target", "")) or ""
                for ph in [it.get("answer", "")] + it.get("forms", []):
                    idx.setdefault(ph.strip().lower(), lid)
    return idx

def check_item(f, ln, it, kind, lid, ids, prompts):
    for k in REQ:
        if k not in it:
            err(f, ln, f"missing field '{k}'")
    if any(k not in it for k in REQ):
        return
    t = it["type"]
    allowed = TYPES_RULE if kind == "grammar" else TYPES_LEX if kind in ("lexical", "drip") else TYPES_TEST
    if t not in allowed:
        err(f, ln, f"type {t} not allowed in {kind} files" + (" (wrong-preposition MC is assessment-only, T1/PHR-05)" if t == "MC" and kind != "tests" else ""))
    if it["id"] in ids:
        err(f, ln, f"duplicate id {it['id']}")
    ids.add(it["id"])
    if not re.fullmatch(r"[A-Za-z0-9.\-]+-\d{3}", it["id"]):
        err(f, ln, f"bad id format {it['id']}")
    tg = it["target"]
    if tg not in CASES and tg not in PAIRS:
        err(f, ln, f"unknown target {tg}")
    if kind in ("grammar", "lexical") and tg in (CASES | PAIRS) and target_lesson(tg) != lid and t != "CT":
        tl = target_lesson(tg)
        if lesson_index(tl) > lesson_index(lid):
            err(f, ln, f"target {tg} belongs to later lesson {tl}")
    if t != "IC" and it["prompt"] in prompts:
        err(f, ln, "duplicate prompt")
    prompts.add(it["prompt"])
    # mode
    want = "none" if t == "IC" else "comp" if t in COMP else "prod"
    if it["mode"] != want:
        err(f, ln, f"mode must be '{want}' for {t} (GRM-04)")
    # strings
    for k in ("prompt", "answer", "expl"):
        if t != "IC" and (not isinstance(it[k], str) or not it[k].strip()):
            err(f, ln, f"empty {k}")
    if not isinstance(it["variants"], list):
        err(f, ln, "variants must be a list")
    if t != "IC":
        ex = re.sub(r"<[^>]+>", "", it["expl"])
        if len(ex) > 200:
            err(f, ln, f"expl {len(ex)} chars > 200 (P-FB-03)")
        if len(sentences(ex)) > 2:
            err(f, ln, "expl has more than 2 sentences (GRM-11)")
        if not it["confusion_set"]:
            err(f, ln, "empty confusion_set (GRM-08)")
    if it["theme"] not in THEMES:
        err(f, ln, f"theme '{it['theme']}' not in list")
    if not isinstance(it["gloss"], dict) or len(it["gloss"]) > 1:
        err(f, ln, "gloss must be an object with at most 1 entry")
    if it["unlock"] not in ("", "ic", "learned"):
        err(f, ln, f"unlock '{it['unlock']}'")
    gaps = it["prompt"].count("___")
    ans = it["answer"]
    # hint must not reveal the answer (only checkable for answers of 3+ chars)
    if t not in ("IC", "SF", "TF", "PS", "PF", "FX", "TR") and len(ans) >= 3 and it["hint"] and re.search(r"(?<!\w)" + re.escape(ans.lower()) + r"(?!\w)", it["hint"].lower()):
        err(f, ln, "hint contains the answer")
    if t in ("GF", "MC", "PI"):
        if gaps != 1:
            err(f, ln, f"{t} needs exactly one ___ (has {gaps})")
    if t == "CT":
        if gaps != 2:
            err(f, ln, "CT needs exactly two ___")
        if len(ans.split(" | ")) != 2:
            err(f, ln, "CT answer must be 'x | y'")
        for v in it["variants"]:
            if len(v.split(" | ")) != 2:
                err(f, ln, f"CT variant '{v}' must be 'x | y'")
    if t in ("SI", "MC", "PI"):
        o = it["options"]
        if not isinstance(o, list) or not 2 <= len(o) <= 4 or len(set(o)) != len(o):
            err(f, ln, "options: 2–4 distinct")
        elif ans not in o:
            err(f, ln, "answer not among options")
    elif it["options"] is not None:
        err(f, ln, "options must be null for this type")
    if t == "SF":
        if not isinstance(it["ok"], bool):
            err(f, ln, "SF needs ok true/false")
        elif it["ok"] and ans.strip() != it["prompt"].strip():
            err(f, ln, "SF ok=true: answer must equal prompt")
        elif not it["ok"] and ans.strip() == it["prompt"].strip():
            err(f, ln, "SF ok=false: answer must differ from prompt")
    elif it["ok"] is not None:
        err(f, ln, "ok must be null for this type")
    if t == "TF" and ": " not in it["prompt"]:
        err(f, ln, "TF prompt = Polish instruction + ': ' + sentence")
    if t == "PS" and not re.search(r"\(.+/.+\)", it["prompt"]):
        err(f, ln, "PS needs cue words in parentheses separated by ' / '")
    if re.search(r"(?i)przetłumacz|translate", it["prompt"]) and t != "TR":
        err(f, ln, "translation prompt outside TR (F-29)")
    if t == "IC":
        for k in ("it", "pl", "ex", "congruent", "contrast", "forms"):
            if k not in it:
                err(f, ln, f"IC missing '{k}'")
        if it.get("congruent") in ("n", "p") and not it.get("contrast", "").strip():
            err(f, ln, "IC of a non-congruent pair needs a Polish contrast note (PHR-08)")
        if it.get("ex") and not (isinstance(it["ex"], dict) and it["ex"].get("it") and it["ex"].get("pl")):
            err(f, ln, "IC ex must be {it, pl}")
    if t in ("GF", "PF", "PC", "PI") and kind in ("lexical", "drip") and t == "GF" and it["unlock"] != "ic":
        err(f, ln, "lexical GF must have unlock 'ic' (PHR-04)")
    if t == "FX":
        if it["unlock"] != "learned":
            err(f, ln, "FX must have unlock 'learned' (PHR-08)")
        if tg in PAIRS and PAIRS[tg]["congruent"] == "y":
            err(f, ln, "FX only for non-congruent pairs (n/p)")
    if t == "TR":
        if not it["prompt"].startswith("Wariant bez wagi w nauce:"):
            err(f, ln, "TR prompt must start with 'Wariant bez wagi w nauce:' (GRM-15, F-29)")
        if it["unlock"] != "learned":
            err(f, ln, "TR must have unlock 'learned'")
        if lid not in ("L55", "L56", "L57", "L58", "L59"):
            err(f, ln, "TR only in L55–L59 (T6)")
        if tg in PAIRS and PAIRS[tg]["congruent"] != "n":
            err(f, ln, "TR only for non-congruent pairs")
    return t

def check_items_file(f):
    kind = os.path.basename(os.path.dirname(f))
    base = os.path.splitext(os.path.basename(f))[0]
    lid = base if kind in ("grammar", "lexical") else (target_lesson(base) if kind == "drip" else base)
    if kind in ("grammar", "lexical") and lid not in PART:
        err(f, 0, f"file name {base} is not a lesson id")
        return
    if kind == "drip" and base not in PAIRS:
        err(f, 0, f"drip file {base} is not a pair id")
        return
    items = load_jsonl(f)
    ids, prompts = set(), set()
    per_t = defaultdict(list)
    types = Counter()
    for ln, it in items:
        t = check_item(f, ln, it, kind, lid, ids, prompts)
        if t:
            types[t] += 1
            per_t[it["target"]].append(it)
    prod = sum(1 for _, it in items if it.get("mode") == "prod")
    comp = sum(1 for _, it in items if it.get("mode") == "comp")
    if prod < comp:
        err(f, 0, f"production items {prod} < recognition items {comp} (GRM-04, P-GRM-05)")
    # PI options must be correct phrases already introduced (PHR-05)
    if kind in ("lexical", "drip"):
        idx = ic_index(os.path.dirname(os.path.dirname(f)))
        for ln, it in items:
            if it.get("type") == "PI" and isinstance(it.get("options"), list):
                for o in it["options"]:
                    li = idx.get(o.strip().lower())
                    if li is None:
                        err(f, ln, f"PI option '{o}' is not an intro-card phrase (PHR-05: options must be correct phrases)")
                    elif lesson_index(li) > lesson_index(lid):
                        err(f, ln, f"PI option '{o}' is introduced only in {li}")
    sf = [it for _, it in items if it.get("type") == "SF"]
    if sf:
        r = sum(1 for it in sf if it.get("ok") is True) / len(sf)
        if not 0.45 <= r <= 0.55:
            err(f, 0, f"SF ok=true share {r:.0%} outside 45–55% (P-GRM-04)")
    if kind == "grammar":
        P = PART[lid]
        cases = [c["case_id"] for c in P["cases"]]
        for c in cases:
            got = per_t.get(c, [])
            if len(got) < 4:
                err(f, 0, f"case {c}: {len(got)} items < 4")
            if sum(1 for it in got if it.get("mode") == "prod") < 2:
                err(f, 0, f"case {c}: fewer than 2 production items")
        # L01–L08 teach one preposition each: fewer gap-fills, more judging/producing (learner feedback 2026-11-20, DIFFICULTY.md Q11)
        need = {"GF": 6 if lesson_index(lid) < SINGLE_PREP_UPTO else 14, "MC": 8, "SF": 12 if lesson_index(lid) < SINGLE_PREP_UPTO else 8, "PS": 8 if lesson_index(lid) < SINGLE_PREP_UPTO else 6}
        if lesson_index(lid) >= 1:
            need["CT"] = 4
        if "si" in P["flags"]:
            need["SI"] = 4
            for c in P["cases"]:
                if c["si"] and not any(it["type"] == "SI" for it in per_t.get(c["case_id"], [])):
                    err(f, 0, f"case {c['case_id']} is flagged si but has no SI item (GRM-05)")
        if lid in ("L10", "L11", "L12", "L13"):
            need["TF"] = 4
        for k, v in need.items():
            if types[k] < v:
                err(f, 0, f"{k}: {types[k]} < {v}")
        if len(items) < max(48, 4 * len(cases)):
            err(f, 0, f"{len(items)} items < {max(48, 4 * len(cases))}")
    if kind in ("lexical", "drip"):
        targets = [base] if kind == "drip" else PART[lid]["pairs"]
        for tg in targets:
            got = Counter(it["type"] for it in per_t.get(tg, []))
            for k, v in {"IC": 1, "PI": 1, "PC": 1, "GF": 2 if kind == "lexical" else 1, "PF": 1}.items():
                if got[k] < v:
                    err(f, 0, f"target {tg}: {k} {got[k]} < {v}")
            if kind == "lexical" and tg in PAIRS and PAIRS[tg]["congruent"] in ("n", "p") and got["FX"] < 1:
                err(f, 0, f"target {tg}: non-congruent pair needs ≥1 FX (PHR-08)")
        if lid in ("L36", "L46") and types["CT"] < 4:
            err(f, 0, f"CT {types['CT']} < 4")
    if kind == "tests":
        n = len(items)
        if base.startswith("CP-M") and n != 24:
            err(f, 0, f"checkpoint has {n} items, want 24")
        if base.startswith("FINAL") and n != 35:
            err(f, 0, f"final test half has {n} items, want 35")
        if n and prod / n < 0.6:
            err(f, 0, f"production share {prod / n:.0%} < 60%")
        if base.startswith("CP-M"):
            mod = base[3:]
            earlier = sum(1 for _, it in items if (target_lesson(it.get("target", "")) or "") in PART and PART[target_lesson(it["target"])]["module"] != mod)
            if earlier < 6:
                err(f, 0, f"only {earlier} items from earlier modules (< 6)")

def check_rule(f):
    lid = os.path.splitext(os.path.basename(f))[0]
    try:
        r = json.load(open(f, encoding="utf-8"))
    except json.JSONDecodeError as e:
        err(f, 0, f"invalid JSON: {e}"); return
    if lid not in PART:
        err(f, 0, "not a lesson id"); return
    for k in ("part", "title", "rule", "examples", "contrast", "induction"):
        if k not in r:
            err(f, 0, f"missing {k}")
    if not 1 <= len(r.get("rule", [])) <= 3:
        err(f, 0, "rule: 1–3 sentences (P-GRM-01)")
    if not 2 <= len(r.get("examples", [])) <= 4:
        err(f, 0, "examples: 2–4 (P-GRM-01)")
    for e in r.get("examples", []):
        if not (e.get("it") and e.get("pl")):
            err(f, 0, "example needs it and pl")
    ind = r.get("induction")
    if "ind" in PART[lid]["flags"]:
        if not ind:
            err(f, 0, "lesson flagged ind needs an induction (GRM-03)")
        else:
            if not 3 <= len(ind.get("examples", [])) <= 6:
                err(f, 0, "induction examples: 3–6 (P-GRM-02)")
            qs = ind.get("questions", [])
            if not 1 <= len(qs) <= 3:
                err(f, 0, "induction questions: 1–3 (P-GRM-03)")
            for q in qs:
                if q.get("answer") not in q.get("options", []):
                    err(f, 0, "induction question answer not in options")
            if ind.get("answer") not in ind.get("rule_options", []):
                err(f, 0, "induction answer must be one of rule_options")
    for s in r.get("rule", []):
        if len(re.findall(r"<b>", s)) > 1:
            err(f, 0, "more than one <b> in a rule sentence (GRM-14)")

def check_explain(f):
    lid = os.path.splitext(os.path.basename(f))[0]
    try:
        r = json.load(open(f, encoding="utf-8"))
    except json.JSONDecodeError as e:
        err(f, 0, f"invalid JSON: {e}"); return
    hs = [s.get("h") for s in r.get("sections", [])]
    if hs != HEADS:
        err(f, 0, f"headings {hs} != {HEADS}")
    text = " ".join(p for s in r.get("sections", []) for p in s.get("p", []))
    words = len(re.findall(r"\w+", text))
    hi = 450 if lid in LONG_EXPLAIN else 350
    if not 180 <= words <= hi:
        err(f, 0, f"{words} words outside 180–{hi}")
    sec = {s.get("h"): s.get("p", []) for s in r.get("sections", [])}
    if not 3 <= len(sec.get("Pułapki", [])) <= 5:
        err(f, 0, "Pułapki: 3–5 paragraphs")
    if not 4 <= len(sec.get("Przykłady", [])) <= 8:
        err(f, 0, "Przykłady: 4–8 lines")
    for p in sec.get("Przykłady", []):
        if " – " not in p:
            err(f, 0, f"example line needs 'Italian – Polish': {p[:40]}")
    if "<b>" in text:
        err(f, 0, "no bold in Dlaczego? texts (GRM-14)")

def check_writing(f):
    try:
        w = json.load(open(f, encoding="utf-8"))
    except json.JSONDecodeError as e:
        err(f, 0, f"invalid JSON: {e}"); return
    for k in ("id", "lesson", "prompt", "words", "target_categories", "model_text", "checklist", "reviewer_text", "key", "recheck_of", "min_days_after"):
        if k not in w:
            err(f, 0, f"missing {k}")
    if w.get("lesson") not in PART:
        err(f, 0, "unknown lesson")
    if not set(w.get("target_categories", [])) <= set(range(1, 8)):
        err(f, 0, "categories 1–7")
    for k in ("model_text", "reviewer_text"):
        n = len(w.get(k, "").split())
        if not 60 <= n <= 120:
            err(f, 0, f"{k}: {n} words outside 60–120")
    if not 3 <= len(w.get("key", [])) <= 6:
        err(f, 0, "key: 3–6 planted errors (P-WRT-05)")
    for k in w.get("key", []):
        if k.get("span", "") not in w.get("reviewer_text", ""):
            err(f, 0, f"key span not in reviewer_text: {k.get('span')}")
        if k.get("category") not in range(1, 8):
            err(f, 0, "key category 1–7")
    if not 4 <= len(w.get("checklist", [])) <= 6:
        err(f, 0, "checklist 4–6 lines")
    if w.get("min_days_after", 0) < 7:
        err(f, 0, "min_days_after ≥ 7 (WRT-05)")

def main(args):
    files = []
    if "--all" in args:
        for sub in ("grammar", "lexical", "drip", "tests"):
            files += sorted(glob.glob(os.path.join(B, sub, "*.jsonl")))
        for sub in ("rules", "explain", "writing"):
            files += sorted(glob.glob(os.path.join(B, sub, "*.json")))
    files += [a for a in args if not a.startswith("--")]
    for f in files:
        f = os.path.abspath(f)
        sub = os.path.basename(os.path.dirname(f))
        if sub in ("grammar", "lexical", "drip", "tests"):
            check_items_file(f)
        elif sub == "rules":
            check_rule(f)
        elif sub == "explain":
            check_explain(f)
        elif sub == "writing":
            check_writing(f)
        else:
            err(f, 0, "unknown bank folder")
    for e in errors:
        print(e)
    print(f"files={len(files)} errors={len(errors)}")
    return 1 if errors else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
