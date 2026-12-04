# -*- coding: utf-8 -*-
"""S1 acceptance test for the validators (BUILD_PLAN §12 stage 2: good sample passes, bad samples fail on every rule).
Builds synthetic fixture banks in a temp folder (structure only; the Italian is simple but correct), runs
check_bank.py / check_style.py on them and asserts the expected outcome. Fixtures are never copied to banks/.
Run from _build/:  python -X utf8 tests/test_validators.py"""
import copy, json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PY = [sys.executable, "-X", "utf8"]

def base(i, t, target, prompt, answer, mode, **kw):
    it = dict(id=f"{kw.pop('pref')}-{i:03d}", type=t, target=target, prompt=prompt, answer=answer, variants=[],
              options=None, ok=None, expl="Miasto → *a*: *a Roma*.", hint="Miasto czy kraj?", mode=mode,
              confusion_set=["PLACE-GEO"], l1_contrast="", theme="podróże", gloss={}, unlock="")
    it.update(kw)
    return it

CITIES = ["Roma", "Milano", "Napoli", "Torino", "Bari", "Genova", "Verona", "Pisa", "Siena", "Parma", "Lecce",
          "Trento", "Padova", "Bologna", "Firenze", "Venezia", "Palermo", "Catania", "Cagliari", "Ancona"]
NAMES = ["Marta", "Luca", "Giulia", "Paolo", "Anna", "Marco", "Sara", "Ahmed", "Elena", "Tomasz", "Chiara", "Pietro"]

def good_grammar():
    """L02 (a): 9 cases, flag si. Quotas: GF14 MC8 SF8 PS6 CT4 SI4, ≥4 per case, ≥2 prod per case, total ≥48."""
    import csv
    cases = [r["case_id"] for r in csv.DictReader(open(os.path.join(HERE, "inventory", "cases.tsv"), encoding="utf-8"), delimiter="\t") if r["lesson"] == "L02"]
    si_cases = [r["case_id"] for r in csv.DictReader(open(os.path.join(HERE, "inventory", "cases.tsv"), encoding="utf-8"), delimiter="\t") if r["lesson"] == "L02" and "si" in r["flags"]]
    items, n = [], 0
    def add(t, c, prompt, answer, mode, **kw):
        nonlocal n
        n += 1
        items.append(base(n, t, c, prompt, answer, mode, pref="L02", **kw))
    k = 0
    for c in cases:                                    # per case: 2 GF + 1 MC + 1 PS (+ SF pair later)
        for _ in range(2):
            add("GF", c, f"{NAMES[k % 12]} va ___ {CITIES[k % 20]} con {NAMES[(k + 3) % 12]} (n. {k}).", "a", "prod"); k += 1
        add("MC", c, f"Oggi {NAMES[k % 12]} resta ___ {CITIES[k % 20]} (n. {k}).", "a", "comp", options=["a", "in"]); k += 1
        add("PS", c, f"Powiedz, że jutro jedziesz do miasta {CITIES[k % 20]} (n. {k}).\n(domani / andare / {CITIES[k % 20]})",
            f"Domani vado a {CITIES[k % 20]}.", "prod"); k += 1
    for j in range(8):                                 # SF 4 ok + 4 not ok
        c = cases[j % len(cases)]
        s = f"{NAMES[j % 12]} abita a {CITIES[(j + 5) % 20]}."
        if j % 2 == 0:
            add("SF", c, s, s, "prod", ok=True)
        else:
            add("SF", c, s.replace(" a ", " in "), s, "prod", ok=False)
    for j in range(4):
        c = cases[j]
        add("CT", c, f"Vivo ___ {CITIES[j]}.\nVivo ___ Italia.", "a | in", "prod")
    for j in range(max(4, len(si_cases))):
        c = (si_cases or cases)[j % max(1, len(si_cases or cases))]
        add("SI", c, f"Scrivo a {NAMES[j]}.\nKto dostaje list?", NAMES[j], "comp", options=[NAMES[j], "ja"])
    while len(items) < 48:
        add("GF", cases[0], f"{NAMES[n % 12]} torna ___ {CITIES[n % 20]} stasera, dice {NAMES[(n + 1) % 12]}.", "a", "prod")
    return items

def good_lexical():
    """L31 (verbs + a, person): every target IC, PI, PC, 2×GF, PF; FX for n/p pairs."""
    import csv
    pairs = [r for r in csv.DictReader(open(os.path.join(HERE, "inventory", "lexical_pairs.tsv"), encoding="utf-8"), delimiter="\t") if r["lesson"] == "L31" and r["drip"] != "yes"]
    items, n = [], 0
    def add(t, tg, prompt, answer, mode, **kw):
        nonlocal n
        n += 1
        kw.setdefault("confusion_set", ["IO"])
        items.append(base(n, t, tg, prompt, answer, mode, pref="L31", **kw))
    forms = {}
    for p in pairs:
        verb = p["construction"].split()[0]
        form = verb + " a"
        forms[p["id"]] = form
        add("IC", p["id"], p["construction"], p["construction"], "none", it=p["construction"], pl=p["pl_gloss"],
            ex={"it": f"Devo {verb} a Marta.", "pl": "Muszę … Marcie."}, congruent=p["congruent"],
            contrast="Po polsku inaczej." if p["congruent"] != "y" else "", forms=[form], hint="", confusion_set=[])
    allf = list(forms.values())
    for j, p in enumerate(pairs):
        tg, form = p["id"], forms[p["id"]]
        opts = [form] + [f for f in allf if f != form][:2]
        add("PI", tg, f"Domani devo ___ {NAMES[j % 12]}. ({p['pl_gloss']})", form, "comp", options=opts)
        add("PC", tg, f"{p['pl_gloss']} (Marta)", f"{form} Marta", "prod")
        for k in range(2):
            add("GF", tg, f"Oggi {NAMES[(j + k) % 12]} deve {form.split()[0]} ___ {NAMES[(j + k + 4) % 12]} ({k}).", "a", "prod", unlock="ic")
        add("PF", tg, f"Sytuacja {j}: powiedz, co robisz dla koleżanki.", f"{form} Anna", "prod")
        if p["congruent"] in ("n", "p"):
            add("FX", tg, f"Pamiętaj: {form}.\n{form.split()[0]} per Anna ({j})", f"{form} Anna", "prod", unlock="learned")
    return items

def good_rule():
    return {"part": "L02", "title": "a", "rule": ["Przed nazwą miasta stawiamy *a*.", "Mówimy *vado a Roma* i *abito a Roma*."],
            "examples": [{"it": "Vado a Roma.", "pl": "Jadę do Rzymu."}, {"it": "Abito a Torino.", "pl": "Mieszkam w Turynie."}],
            "contrast": "Po polsku „do” albo „w”, po włosku *a*.", "induction": None}

def good_explain():
    p = "Przyimek *a* mówi, dokąd idziesz albo gdzie jesteś w mieście, i komu coś dajesz. " * 4
    return {"part": "L02", "sections": [
        {"h": "O co chodzi", "p": [p]}, {"h": "Jak to jest po polsku", "p": [p]}, {"h": "Zasada", "p": [p]},
        {"h": "Pułapki", "p": ["Pułapka pierwsza z miastem.", "Pułapka druga z krajem.", "Pułapka trzecia z osobą."]},
        {"h": "Przykłady", "p": ["Vado a Roma. – Jadę do Rzymu.", "Abito a Bari. – Mieszkam w Bari.",
                                "Scrivo a Marta. – Piszę do Marty.", "Alle otto. – O ósmej."]}]}

def good_writing():
    model = " ".join(["Domani vado a Roma con Marta e poi torno a casa alle otto."] * 6)
    rev = " ".join(["Domani vado in Roma con Marta e poi torno a casa alle otto."] * 6)
    return {"id": "W01", "lesson": "L08", "prompt": "Napisz e-mail do koleżanki o planach na weekend.", "words": [60, 120],
            "target_categories": [1, 2], "model_text": model, "checklist": ["Miasto → *a*.", "Kraj → *in*.", "Godzina → *alle*.", "Osoba → *da*."],
            "reviewer_text": rev, "key": [{"span": "vado in Roma", "category": 1, "fix": "vado a Roma", "why": "Miasto → *a*."}] * 3,
            "recheck_of": None, "min_days_after": 7}

def write(root, sub, name, obj):
    d = os.path.join(root, sub); os.makedirs(d, exist_ok=True)
    p = os.path.join(d, name)
    with open(p, "w", encoding="utf-8") as f:
        if name.endswith(".jsonl"):
            f.write("\n".join(json.dumps(x, ensure_ascii=False) for x in obj) + "\n")
        else:
            json.dump(obj, f, ensure_ascii=False)
    return p

def run(tool, files):
    r = subprocess.run(PY + [os.path.join(HERE, tool)] + files, capture_output=True, text=True, encoding="utf-8", cwd=HERE)
    return r.returncode, r.stdout

def main():
    tmp = tempfile.mkdtemp(prefix="przyimki_fixtures_")
    fails = 0
    try:
        G, L = good_grammar(), good_lexical()
        good = os.path.join(tmp, "good")
        files = [write(good, "grammar", "L02.jsonl", G), write(good, "lexical", "L31.jsonl", L),
                 write(good, "rules", "L02.json", good_rule()), write(good, "explain", "L02.json", good_explain()),
                 write(good, "writing", "W01.json", good_writing())]
        rc, out = run("check_bank.py", files)
        print("GOOD check_bank:", "pass" if rc == 0 else "FAIL\n" + out[-2500:]); fails += rc != 0
        rc, out = run("check_style.py", files)
        print("GOOD check_style:", "pass" if rc == 0 else "FAIL\n" + out[-1500:]); fails += rc != 0

        def mut_g(fn):
            x = copy.deepcopy(G); fn(x); return x
        def mut_l(fn):
            x = copy.deepcopy(L); fn(x); return x
        def first(x, t):
            return next(i for i in x if i["type"] == t)
        bad = [
            ("lexical MC forbidden (T1)", "lexical", "L31.jsonl", mut_l(lambda x: x.append(dict(first(x, "PI"), id="L31-900", type="MC", prompt="Rispondo ___ Marta.", options=["a", "di"], answer="a"))), "not allowed in lexical"),
            ("PI calque option (PHR-05)", "lexical", "L31.jsonl", mut_l(lambda x: first(x, "PI").update(options=[first(x, "PI")["answer"], "telefonare da"])), "not an intro-card phrase"),
            ("lexical GF without unlock ic (PHR-04)", "lexical", "L31.jsonl", mut_l(lambda x: first(x, "GF").update(unlock="")), "unlock 'ic'"),
            ("FX not locked (PHR-08)", "lexical", "L31.jsonl", mut_l(lambda x: [i.update(unlock="") for i in x if i["type"] == "FX"][:1] or x.append(dict(first(x, "GF"), id="L31-901", type="FX", unlock="", prompt="x\ny"))), "unlock 'learned'"),
            ("missing PF for a target", "lexical", "L31.jsonl", mut_l(lambda x: x.remove(first(x, "PF"))), "PF 0 < 1"),
            ("TR outside L55-L59 (T6)", "lexical", "L31.jsonl", mut_l(lambda x: x.append(dict(first(x, "PC"), id="L31-902", type="TR", prompt="Wariant bez wagi w nauce: Dzwonię do Marty.", unlock="learned"))), "TR only in L55"),
            ("SF ratio (P-GRM-04)", "grammar", "L02.jsonl", mut_g(lambda x: [i.update(ok=True, answer=i["prompt"]) for i in x if i["type"] == "SF"]), "SF ok=true share"),
            ("expl too long (P-FB-03)", "grammar", "L02.jsonl", mut_g(lambda x: x[0].update(expl="Miasto. " * 40)), "chars > 200"),
            ("GF two gaps", "grammar", "L02.jsonl", mut_g(lambda x: x[0].update(prompt="Vado ___ Roma ___ Marta.")), "exactly one ___"),
            ("case under quota", "grammar", "L02.jsonl", mut_g(lambda x: [x.remove(i) for i in [i for i in x if i["target"] == x[-9]["target"]][:3]]), "items < 4"),
            ("hint reveals answer", "grammar", "L02.jsonl", mut_g(lambda x: first(x, "SI").update(hint=f"To {first(x, 'SI')['answer']}.")), "hint contains the answer"),
            ("recognition > production (GRM-04)", "grammar", "L02.jsonl", mut_g(lambda x: x.extend(dict(first(x, "MC"), id=f"L02-{700 + j}", prompt=f"Torno ___ casa {j}.") for j in range(60))), "production items"),
            ("translation prompt (F-29)", "grammar", "L02.jsonl", mut_g(lambda x: first(x, "PS").update(prompt="Przetłumacz: Jadę do Rzymu.\n(andare / Roma)")), "translation prompt"),
            ("induction missing (GRM-03)", "rules", "L01.json", dict(good_rule(), part="L01"), "needs an induction"),
            ("explain headings", "explain", "L02.json", dict(good_explain(), sections=good_explain()["sections"][:4]), "headings"),
            ("writing key span", "writing", "W01.json", dict(good_writing(), key=[{"span": "nie ma", "category": 1, "fix": "x", "why": "y"}] * 3), "key span not in reviewer_text"),
        ]
        for i, (name, sub, fname, obj, expect) in enumerate(bad):
            root = os.path.join(tmp, f"bad{i}")
            f = write(root, sub, fname, obj)
            if sub == "lexical":       # PI index needs the lexical file only
                pass
            rc, out = run("check_bank.py", [f])
            ok = rc != 0 and expect in out
            print(f"BAD  {name}: {'pass' if ok else 'FAIL (expected ' + repr(expect) + ')'}")
            if not ok:
                print(out[-1200:]); fails += 1
        root = os.path.join(tmp, "badstyle")
        g2 = copy.deepcopy(G); g2[0]["expl"] = "Brawo — dobrze!"
        rc, out = run("check_style.py", [write(root, "grammar", "L02.jsonl", g2)])
        ok = rc != 0 and "banned pattern" in out and "em dash" in out
        print(f"BAD  style praise + em dash: {'pass' if ok else 'FAIL'}"); fails += not ok
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"validator tests: {'ALL PASS' if fails == 0 else str(fails) + ' FAILED'}")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
