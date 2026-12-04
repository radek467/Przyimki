# -*- coding: utf-8 -*-
"""Generate inventory/*.tsv, parts.json and ../SPIS-LEKCJI.md from inventory_src.py.
Run: python -X utf8 make_inventory.py   (from _build/). Never edit generated files by hand."""
import json, os, sys
from collections import OrderedDict, defaultdict
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import inventory_src as S

HERE = os.path.dirname(os.path.abspath(__file__))
INV = os.path.join(HERE, "inventory")
os.makedirs(INV, exist_ok=True)

# node refinement: node = shared preposition + verb class, <= 6 targets per node per lesson (PHR-06, eng reading of "node")
NODE = {
 # L29
 "v.aspettare": "Ø#attention", "v.guardare": "Ø#attention",
 "v.pagare": "Ø#exchange", "v.chiedere.qc": "Ø#exchange", "v.ringraziare": "Ø#exchange",
 "v.sposare": "Ø#target", "v.frequentare": "Ø#target", "v.raggiungere": "Ø#target",
 # L30
 "v.telefonare": "a#comm", "v.rispondere": "a#comm", "v.scrivere": "a#comm",
 "v.dire": "a#give", "v.dare": "a#give", "v.regalare": "a#give",
 "v.piacere": "a#stative", "v.assomigliare": "a#stative",
 # L31
 "v.pensare.a": "a#mental", "v.credere.a": "a#mental", "v.abituarsi": "a#mental",
 "v.partecipare": "a#event", "v.assistere": "a#event", "v.giocare": "a#event",
 "v.rinunciare": "a#use", "v.servire": "a#use",
 # L32
 "v.parlare.di": "di#mind", "v.ricordarsi": "di#mind", "v.dimenticarsi": "di#mind",
 "v.accorgersi": "di#other", "v.occuparsi": "di#other", "v.fidarsi": "di#other", "v.trattarsi": "di#other",
 # L33
 "v.innamorarsi": "di#verb", "v.preoccuparsi": "di#verb", "v.ridere": "di#verb", "v.soffrire": "di#verb", "v.vivere.di": "di#verb",
 "v.avere.bisogno": "di#avere", "v.avere.paura": "di#avere", "v.avere.voglia": "di#avere",
 # L38
 "adj.contento": "di#emotion", "adj.orgoglioso": "di#emotion", "adj.geloso": "di#emotion", "adj.stanco": "di#emotion", "adj.curioso": "di#emotion",
 "adj.pieno": "di#state", "adj.capace": "di#state", "adj.sicuro": "di#state",
 # L39
 "adj.interessato": "a", "adj.abituato": "a", "adj.simile": "a", "adj.contrario": "a", "adj.allergico": "a",
 # L40
 "n.motivo": "di", "n.idea": "di", "n.possibilita": "di", "n.occasione": "di", "n.richiesta": "di",
 "n.risposta": "a", "n.soluzione": "a",
 # L42
 "v.volere": "Ø#modal", "v.potere": "Ø#modal", "v.dovere": "Ø#modal", "v.sapere.inf": "Ø#modal",
 "v.preferire": "Ø#other", "v.desiderare": "Ø#other", "v.lasciare": "Ø#other", "v.fare.caus": "Ø#other",
 # L43
 "v.cominciare": "a#start", "v.continuare": "a#start", "v.provare": "a#start", "v.riuscire": "a#start",
 "v.imparare": "a#help", "v.andare.a": "a#help", "v.aiutare": "a#help", "v.invitare": "a#help",
 # L44
 "v.finire.di": "di#end", "v.smettere": "di#end", "v.dimenticare.di": "di#end", "v.cercare.di": "di#end",
 "v.decidere": "di#decide", "v.sperare": "di#decide", "v.permettere": "di#decide", "v.promettere": "di#decide",
 # L47-49 locuzioni: set members vs misc
 "loc.in.caso.di": "Ø#misc", "loc.a.seconda.di": "Ø#misc", "loc.rispetto.a": "Ø#misc", "loc.a.differenza.di": "Ø#misc",
 "loc.oltre.a": "Ø#misc", "loc.nonostante": "Ø#misc", "loc.tramite": "Ø#misc", "loc.presso": "Ø#misc",
}
for k in ("loc.grazie.a", "loc.a.proposito.di", "loc.secondo", "loc.tranne", "loc.per.via.di", "loc.riguardo.a",
          "loc.in.base.a", "loc.eccetto", "loc.invece.di", "loc.in.seguito.a", "loc.a.parte", "loc.al.posto.di"):
    NODE[k] = "Ø#set"
for k, n in (("v.entrare.in", "in#move"), ("v.salire.su", "su#move"), ("v.tornare.a", "a#move"),
             ("v.uscire.da", "da#move"), ("v.scendere.da", "da#move"), ("v.passare.da", "da#move"), ("v.tornare.da", "da#move")):
    NODE[k] = n

def split(line, n):
    parts = [p.strip() for p in line.split("|")]
    if len(parts) != n:
        raise SystemExit(f"bad field count {len(parts)} (want {n}): {line[:80]}")
    return parts

lessons = OrderedDict()
for ln in S.LESSONS:
    i, mod, title, kind, level, flags, needs = split(ln, 7)
    lessons[i] = dict(id=i, module=mod, module_title=S.MODULES[mod], title=title, kind=kind, level=level,
                      flags=[f for f in flags.split(",") if f], needs=[n for n in needs.split(",") if n],
                      cases=[], pairs=[], drip=None)

cases = []
for ln in S.CASES:
    cid, les, label, ex, csets, flags, gt = split(ln, 7)
    cases.append(dict(case_id=cid, lesson=les, label=label, example=ex,
                      csets=[c for c in csets.split(",") if c], flags=[f for f in flags.split(",") if f],
                      gt=[g for g in gt.split(",") if g]))
pairs = []
for ln in S.PAIRS:
    pid, les, cons, typ, slug, plg, plgov, cong, node, syn, cs = split(ln, 11)
    node = NODE.get(pid, node)
    pairs.append(dict(id=pid, lesson=les, construction=cons, type=typ, slug=slug, pl_gloss=plg, pl_government=plgov,
                      congruent=cong, node=node, syn_group=syn, csets=[c for c in cs.split(",") if c]))

SPACE_TIME = ("TS-SPACE", "TS-TIME")
for p in pairs:
    L = lessons[p["lesson"]]
    is_drip = p["type"] == "loc" and L["module"] != "M10" and L["id"] != "L25"
    p["drip"] = is_drip
    if is_drip:
        if L["drip"] is not None:
            raise SystemExit(f"two drip cards in {L['id']}")
        L["drip"] = p["id"]
    L["pairs"].append(p["id"])
for c in cases:
    lessons[c["lesson"]]["cases"].append(c["case_id"])

def tsv(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(header) + "\n")
        for r in rows:
            f.write("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in r) + "\n")

tsv(os.path.join(INV, "cases.tsv"),
    ["case_id", "lesson", "label_pl", "example_it", "csets", "flags", "gt_rules"],
    [[c["case_id"], c["lesson"], c["label"], c["example"], ",".join(c["csets"]), ",".join(c["flags"]), ",".join(c["gt"])] for c in cases])
tsv(os.path.join(INV, "lexical_pairs.tsv"),
    ["id", "lesson", "construction", "type", "treccani_slug", "pl_gloss", "pl_government", "congruent", "node", "syn_group", "csets", "drip"],
    [[p["id"], p["lesson"], p["construction"], p["type"], p["slug"], p["pl_gloss"], p["pl_government"], p["congruent"], p["node"], p["syn_group"], ",".join(p["csets"]), "yes" if p["drip"] else ""] for p in pairs])
tsv(os.path.join(INV, "pl_contrast.tsv"),
    ["polish", "italian_options", "examples", "typical_error", "lesson"],
    [split(l, 5) for l in S.PL_CONTRAST])
# tight sets + partners
PARTNERS = {"sopra": "sotto", "sotto": "sopra", "davanti a": "dietro", "dietro": "davanti a", "vicino a": "lontano da", "lontano da": "vicino a",
            "dentro": "fuori", "fuori": "dentro", "in cima a": "in fondo a", "in fondo a": "in cima a",
            "a destra di": "a sinistra di", "a sinistra di": "a destra di", "prima di": "dopo", "dopo": "prima di",
            "invece di": "al posto di", "al posto di": "invece di"}
rows = []
for p in pairs:
    if p["type"] == "loc" and (p["syn_group"] or p["drip"]):
        rows.append([p["syn_group"] or "(drip)", p["construction"], PARTNERS.get(p["construction"], ""), p["lesson"], "drip" if p["drip"] else "content"])
rows.sort(key=lambda r: (r[0], r[3]))
tsv(os.path.join(INV, "tight_sets.tsv"), ["set", "member", "antonym_partner", "lesson", "mode"], rows)

parts = []
for L in lessons.values():
    parts.append(dict(id=L["id"], module=L["module"], module_title=L["module_title"], title=L["title"], kind=L["kind"],
                      level=L["level"], flags=L["flags"], needs=L["needs"],
                      cases=[dict(case_id=c["case_id"], label=c["label"], example=c["example"], csets=c["csets"],
                                  l1_contrast=("pl" in c["flags"]), si=("si" in c["flags"]), gt=c["gt"])
                             for c in cases if c["lesson"] == L["id"]],
                      pairs=[p["id"] for p in pairs if p["lesson"] == L["id"] and not p["drip"]],
                      drip=L["drip"]))
with open(os.path.join(HERE, "parts.json"), "w", encoding="utf-8") as f:
    json.dump(dict(course="Przyimki włoskie, od zera do B1", partners=PARTNERS, parts=parts), f, ensure_ascii=False, indent=1)

# SPIS-LEKCJI.md
out = ["# Spis lekcji: kurs przyimków włoskich (od zera do B1)", "",
       "Lekcja trwa około 30 minut. Możesz zrobić jedną albo dwie dziennie. Druga lekcja tego samego dnia zawsze dotyczy innego tematu.",
       "Oznaczenia: **W** = zadanie pisemne, **Test** = test na koniec modułu (tylko pokazuje wynik, nie blokuje), **L** = lekcja o połączeniach wyrazowych (czasownik, przymiotnik, rzeczownik + przyimek), ",
       "**kartka dnia** = krótka karta z jednym nowym wyrażeniem (np. *sopra*), dodawana do lekcji. Poziom to orientacja, nie bramka.", ""]
cur = None
pl = {p["id"]: p for p in pairs}
for L in lessons.values():
    if L["module"] != cur:
        cur = L["module"]
        out += [f"## {cur}. {L['module_title']}", ""]
    tags = []
    if "W" in L["flags"]: tags.append("W")
    if "CP" in L["flags"]: tags.append("Test modułu")
    if "FINAL" in L["flags"]: tags.append("Test końcowy")
    if L["kind"] in ("lexical", "mixed"): tags.append("L")
    out.append(f"### {L['id']}. {L['title']} ({L['level']})" + (f" · {', '.join(tags)}" if tags else ""))
    cs = [c for c in cases if c["lesson"] == L["id"]]
    if cs:
        out.append("Przypadki użycia:")
        for c in cs:
            out.append(f"- {c['label']} (np. *{c['example']}*)")
    ps = [p for p in pairs if p["lesson"] == L["id"] and not p["drip"]]
    if ps:
        out.append("Wyrażenia:")
        for p in ps:
            out.append(f"- *{p['construction']}* = {p['pl_gloss']}" + ("" if p["congruent"] == "y" else "  (po polsku inaczej)"))
    if L["drip"]:
        d = pl[L["drip"]]
        out.append(f"Kartka dnia: *{d['construction']}* = {d['pl_gloss']}")
    out.append("")
n_cases = len(cases); n_pairs = len([p for p in pairs])
out += ["---", f"Razem: {len(lessons)} lekcji, {n_cases} przypadków użycia, {n_pairs} wyrażeń (w tym {sum(1 for p in pairs if p['drip'])} kartek dnia).", ""]
with open(os.path.join(HERE, "..", "SPIS-LEKCJI.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(out))
print(f"lessons={len(lessons)} cases={n_cases} pairs={n_pairs} drip={sum(1 for p in pairs if p['drip'])}")
