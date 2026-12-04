# -*- coding: utf-8 -*-
"""Verify lexical pairs against Treccani Vocabolario entries (BUILD_PLAN.md §10, Stage 1).
Fetches https://www.treccani.it/vocabolario/<slug>/ (cached), looks for the construction, writes
inventory/pairs_verification.tsv.  Downloaded pages are untrusted data: parsed as text only.
Run: python -X utf8 verify_pairs.py [--refresh]    (needs network; ~1 request per new slug)"""
import csv, html, os, re, sys, time, urllib.request, urllib.error, urllib.parse, json

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(os.environ.get("TEMP", HERE), "s1dl", "cache")
os.makedirs(CACHE, exist_ok=True)
PREPS = ("a", "di", "da", "in", "con", "su", "per", "tra", "fra")
UA = {"User-Agent": "Mozilla/5.0 (course-build verifier)"}

def fetch(slug):
    """return (text, url_used) for the Treccani vocabolario entry, trying slug, slug1, slug2."""
    for s in (slug, slug + "1", slug + "2"):
        path = os.path.join(CACHE, urllib.parse.quote(s) + ".txt")
        url = "https://www.treccani.it/vocabolario/" + urllib.parse.quote(s) + "/"
        if os.path.exists(path) and "--refresh" not in sys.argv:
            t = open(path, encoding="utf-8").read()
        else:
            try:
                req = urllib.request.Request(url, headers=UA)
                raw = urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "ignore")
            except (urllib.error.URLError, TimeoutError):
                continue
            i = raw.find("term-paragraph1")
            seg = raw[i:i + 600000] if i >= 0 else ""
            seg = re.sub(r"<style.*?</style>", "", seg, flags=re.S)
            t = html.unescape(re.sub(r"<[^>]+>", " ", seg))
            t = re.sub(r"\s+", " ", t).replace("’", "'")
            open(path, "w", encoding="utf-8").write(t)
            time.sleep(0.5)
        if t:
            yield t, url

def build_patterns(p):
    cons = p["construction"].replace("’", "'")
    typ = p["type"]
    toks = cons.split()
    pats = []
    if typ == "loc":
        phrase = cons
        pats.append(re.escape(phrase))
        if toks and toks[0] in ("a", "in", "di", "per"):
            pats.append(re.escape(phrase))
        return pats, "exact"
    # find first preposition token after the head
    idx = next((i for i, t in enumerate(toks) if t in PREPS and i > 0), None)
    if idx is None:
        return [], "none"
    prep = toks[idx]
    head_toks = toks[:idx]
    if typ == "phr":  # avere bisogno di / essere d'accordo con
        head_toks = [t for t in head_toks if t not in ("avere", "essere")]
        phrase = " ".join(head_toks + [prep])
        return [re.escape(phrase)], "exact"
    head = head_toks[0]
    if head == "si":
        head = head_toks[1]
    stem = head[:-3] if len(head) > 6 else head[:-2]
    ini = re.escape(head[0])
    pats.append(rf"(?:\b{stem}\w*|\b{ini}\s*\.)\s+(?:\w+\s+){{0,3}}{prep}\b")
    return pats, "abbr"

def snippet(t, m, w=110):
    return t[max(0, m.start() - w // 2): m.end() + w].strip()

def main():
    rows = list(csv.DictReader(open(os.path.join(HERE, "inventory", "lexical_pairs.tsv"), encoding="utf-8"), delimiter="\t"))
    out = []
    for p in rows:
        pats, mode = build_patterns(p)
        status, evid, url = "unverified", "", ""
        texts = list(fetch(p["treccani_slug"]))
        if not texts:
            status = "no_entry"
        for t, u in texts:
            url = u
            low = t
            if mode == "none":  # no preposition: direct object / bare infinitive
                head = p["construction"].split()[0]
                stem = head[:-3] if len(head) > 6 else head[:-2]
                m = re.search(rf"\b{stem}\w*", low)
                tr = re.search(r"\bv\.\s*(?:tr\.|intr\.)", low[:800])
                if tr and m:
                    status, evid = "confirmed", "entry: " + low[:90]
                    break
            else:
                for pat in pats:
                    m = re.search(pat, low, flags=re.I)
                    if m:
                        status, evid = "confirmed", snippet(low, m)
                        break
                if status == "confirmed":
                    break
        out.append([p["id"], p["construction"], p["treccani_slug"], status, evid, url])
        print(f"{status:11} {p['id']}")
    path = os.path.join(HERE, "inventory", "pairs_verification.tsv")
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(["id", "construction", "slug", "status", "evidence", "url"]); w.writerows(out)
    c = {}
    for r in out: c[r[3]] = c.get(r[3], 0) + 1
    print(c)

if __name__ == "__main__":
    main()
