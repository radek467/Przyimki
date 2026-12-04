# -*- coding: utf-8 -*-
"""Vocabulary control (BUILD_PLAN §9): Italian sentences use Profilo A2/B1 words plus cognates; at most one other
word per sentence, and it must be glossed in the item's `gloss`. Heuristic lemma matching (prefix of 5 letters, or the
whole word if shorter, after removing elision): errors only for 2+ unknown unglossed words in one sentence.
Run from _build/:  python -X utf8 check_lexicon.py <files…> | --all"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
WL = os.path.join(HERE, "..", "..", "italian_B1_wordlist_Profilo.md")
EXTRA = os.path.join(HERE, "lexicon_extra.txt")   # cognates, names, function words, numbers (one per line)

def stems():
    txt = open(WL, encoding="utf-8").read()
    words = set()
    for m in re.finditer(r"†?([a-zàèéìòù' ]+?)\s+_\(", txt):
        w = m.group(1).strip()
        for part in re.split(r"[ /]", w):
            if part:
                words.add(part)
    if os.path.exists(EXTRA):
        for l in open(EXTRA, encoding="utf-8"):
            l = l.strip().lower()
            if l and not l.startswith("#"):
                words.add(l)
    st = set()
    for w in words:
        st.add(w[:5] if len(w) > 5 else w)
    return words, st

WORDS, STEMS = stems()

BUCKET = {}
for _w in WORDS:
    BUCKET.setdefault(_w[:3], []).append(_w)

def known(tok):
    """known if the word, or a list word sharing a long enough prefix (conjugation, plural, clitics), exists."""
    t = tok.lower()
    if t in WORDS or t.isdigit() or len(t) <= 3:
        return True
    for w in BUCKET.get(t[:3], []):
        cp = len(os.path.commonprefix([t, w]))
        if cp >= max(3, min(len(t), len(w)) - 3):
            return True
    return False

def it_strings(it):
    out = []
    for k in ("answer", "it"):
        if isinstance(it.get(k), str):
            out.append(it[k])
    if isinstance(it.get("ex"), dict):
        out.append(it["ex"].get("it", ""))
    if it.get("type") in ("GF", "MC", "SF", "CT", "PI", "TF", "SI", "FX"):
        out.append(it.get("prompt", "").split("\n")[0])
    return out

def main(args):
    files = []
    if "--all" in args:
        for sub in ("grammar", "lexical", "drip", "tests"):
            files += glob.glob(os.path.join(HERE, "banks", sub, "*.jsonl"))
    files += [a for a in args if not a.startswith("--")]
    errs, warns = 0, 0
    for f in files:
        for i, line in enumerate(open(f, encoding="utf-8"), 1):
            if not line.strip():
                continue
            it = json.loads(line)
            glossed = {k.lower() for k in it.get("gloss", {})}
            for s in it_strings(it):
                toks = re.findall(r"[A-Za-zÀ-ÿ]+", s.replace("’", "'"))
                unk = [t for j, t in enumerate(toks)
                       if not known(t) and t.lower() not in glossed and not t[0].isupper()]
                unk = sorted(set(unk))
                if len(unk) >= 2:
                    errs += 1
                    print(f"{os.path.relpath(f, HERE)}:{i}: ERROR {len(unk)} words outside the list, unglossed: {', '.join(unk)}")
                elif len(unk) == 1:
                    warns += 1
                    print(f"{os.path.relpath(f, HERE)}:{i}: warn  '{unk[0]}' outside the list: gloss it or add to lexicon_extra.txt if a cognate")
    print(f"files={len(files)} errors={errs} warnings={warns}")
    return 1 if errs else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
