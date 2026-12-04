# -*- coding: utf-8 -*-
"""Polish style checker (STYLE_PL.md §4–§5). Scans every learner-facing Polish string in bank files.
Run from _build/:  python -X utf8 check_style.py <files…> | --all      exit 1 on any hit."""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
B = os.path.join(HERE, "banks")
BANNED = [
    r"warto zauważyć", r"warto pamiętać", r"należy zauważyć", r"należy pamiętać", r"co istotne", r"istotne jest",
    r"kluczow\w*", r"w tym kontekście", r"w kontekście", r"w przypadku", r"pozwala na", r"umożliwia",
    r"dokona\w*", r"dokonyw\w*", r"stanowi\w*", r"posiada\w*", r"poprzez", r"w celu", r"\bcelem\b", r"w oparciu o",
    r"na bazie", r"bazowa\w*", r"realizowa\w*", r"adresowa\w*", r"dedykowan\w*", r"aplikowa\w*", r"implementowa\w*",
    r"^jest to\b", r"^to jest\b", r"\boto\b", r"zanurzmy", r"fascynując\w*", r"niesamowit\w*", r"kompleksow\w*",
    r"efektywn\w*", r"świetnie", r"brawo", r"\bsuper\b", r"dobra robota", r"gratulacje", r"niestety", r"\buwaga\b",
    r"przetłumacz", r"\brekcj\w*", r"stato in luogo", r"moto a luogo", r"moto da luogo",
    r"\bzrobiłeś\b", r"\bzrobiłaś\b", r"\bbyłeś\b", r"\bbyłaś\b", r"jesteś pewny", r"jesteś pewna", r"\bgotowy\?", r"\bgotowa\?",
    r"\w+łeś/\w*", r"\w+łaś/\w*",
]
NO_EXCL = {"expl", "hint", "rule", "p", "contrast", "l1_contrast", "why", "checklist"}
PL_KEYS = {"expl", "hint", "l1_contrast", "contrast", "pl", "title", "rule", "q", "rule_options", "h", "p",
           "prompt", "options", "checklist", "why", "situation"}
IT_ONLY = {"answer", "variants", "it", "model_text", "reviewer_text", "span", "fix", "forms"}

hits = []

def walk(obj, path, f, ln, key=None):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in IT_ONLY:
                continue
            walk(v, path + "." + k, f, ln, k)
    elif isinstance(obj, list):
        for i, v in enumerate(obj):
            walk(v, f"{path}[{i}]", f, ln, key)
    elif isinstance(obj, str) and key in PL_KEYS:
        s = obj
        if key == "prompt" or key == "options":
            # prompts mix Polish and Italian: check only lines/options that look Polish
            if not re.search(r"[ąćęłńóśźż]|\b(się|jest|nie|czy|ty|twój|powiedz|zamień|kto|kiedy)\b", s.lower()):
                return
        if s.startswith("Wariant bez wagi w nauce:"):
            s = s[len("Wariant bez wagi w nauce:"):]
        for pat in BANNED:
            for line in s.split("\n"):
                if re.search(pat, line.strip(), flags=re.I):
                    hits.append(f"{os.path.relpath(f, HERE)}:{ln}: {path}: banned pattern /{pat}/ in: {line.strip()[:80]}")
        if "—" in s:
            hits.append(f"{os.path.relpath(f, HERE)}:{ln}: {path}: em dash")
        if key in NO_EXCL and "!" in s:
            hits.append(f"{os.path.relpath(f, HERE)}:{ln}: {path}: exclamation mark")
        if "  " in s:
            hits.append(f"{os.path.relpath(f, HERE)}:{ln}: {path}: double space")
        if re.search(r'"[^"]+"', s) and key != "prompt":
            hits.append(f"{os.path.relpath(f, HERE)}:{ln}: {path}: straight quotes; use „…” or *italics*")

def main(args):
    files = []
    if "--all" in args:
        for sub in ("grammar", "lexical", "drip", "tests"):
            files += glob.glob(os.path.join(B, sub, "*.jsonl"))
        for sub in ("rules", "explain", "writing"):
            files += glob.glob(os.path.join(B, sub, "*.json"))
    files += [a for a in args if not a.startswith("--")]
    for f in files:
        if f.endswith(".jsonl"):
            for i, line in enumerate(open(f, encoding="utf-8"), 1):
                if line.strip():
                    try:
                        walk(json.loads(line), "", f, i)
                    except json.JSONDecodeError:
                        hits.append(f"{f}:{i}: invalid JSON")
        else:
            try:
                walk(json.load(open(f, encoding="utf-8")), "", f, 0)
            except json.JSONDecodeError:
                hits.append(f"{f}: invalid JSON")
    for h in hits:
        print(h)
    print(f"files={len(files)} style_hits={len(hits)}")
    return 1 if hits else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
