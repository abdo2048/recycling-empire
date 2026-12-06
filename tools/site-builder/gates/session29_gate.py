#!/usr/bin/env python3
"""Session-29 gate: TchaoMegot prior-art merge verification.

 1. M-05 additive-only: HEAD numeric multiset is a subset of the new one.
 2. Built pages: 5 new source pages render; M-05 carries the prior-art block;
    sources index shows the new rows + count; no template junk.
 3. Search-index delta: no URL lost; new PAGES confined to the 5 new pages
    (new sections on existing pages are allowed and reported).
 4. Session-28 gate still passes (regression).
"""

SCOPE = "standing"
import json, os, re, subprocess, sys, html, posixpath

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
os.chdir(REPO)
fails = []

NUM = re.compile(r"\d+(?:\.\d+)?")
LINKDEST = re.compile(r"\]\(([^)\s]+)\)|<([^>\s]+)>|https?://\S+")
strip = lambda s: LINKDEST.sub(" ", s)

# ---- 1. M-05 additive numerics ------------------------------------------------
f = "materials/cigarette-butts/methods/M-05-tchaomegot-sc-co2.md"
head = subprocess.run(["git", "show", f"HEAD:{f}"], capture_output=True, text=True).stdout
now = open(f, encoding="utf-8").read()
from collections import Counter
h, n = Counter(NUM.findall(strip(head))), Counter(NUM.findall(strip(now)))
lost = list((h - n).elements())
if lost:
    fails.append(f"M-05 lost numeric literals: {lost[:8]}")
print(f"gate1 M-05 additive-only (HEAD {sum(h.values())} tokens ⊆ new {sum(n.values())}): "
      + ("OK" if not lost else "FAIL"))

# ---- 2. built pages ------------------------------------------------------------
NEW = ["us5328934a", "ep0595184b1", "cesaris-2024-stoten", "cesaris-2025-phd-thesis",
       "infonet-2025-tchaomegot-200lh"]
for sid in NEW:
    p = f"docs/materials/cigarette-butts/sources/{sid}.html"
    if not os.path.exists(p):
        fails.append(f"missing built page {p}")
        continue
    t = open(p, encoding="utf-8").read()
    if f"sources/{sid}/ ↗" not in t:
        fails.append(f"{sid}.html missing archive folder callout")
m05 = open("docs/materials/cigarette-butts/methods/M-05-tchaomegot-sc-co2.html", encoding="utf-8").read()
m05t = html.unescape(re.sub(r"<[^>]+>", " ", m05))
for probe in ("Prior art: the chemistry is three decades old", "1400 psia to about 10,000 psia",
              "Expired — fee related", "Expired — lifetime", "jusqu", "200 L/h",
              "MANUFACTURING waste", "triple point"):
    if probe not in m05t:
        fails.append(f"M-05 page missing {probe!r}")
idx = open("docs/materials/cigarette-butts/sources/index.html", encoding="utf-8").read()
for probe in ("cesaris-2024-stoten", "ep0595184b1", "us5328934a", "130 documents"):
    if probe not in idx:
        fails.append(f"sources index missing {probe!r}")
junk = []
DUBLESC = re.compile(r'href="[^"]*&amp;amp;')
for root, _, fns in os.walk("docs/materials"):
    for fn in fns:
        if fn.endswith(".html"):
            t = open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read()
            for bad in ('data-tip="undefined"', ">NaN<", "【"):
                if bad in t:
                    junk.append((os.path.join(root, fn), bad))
            if DUBLESC.search(t):
                junk.append((os.path.join(root, fn), "double-escaped href"))
if junk:
    fails.append(f"template junk/double-escape: {junk[:3]}")
print("gate2 built pages (5 new sources, M-05 probes, index rows, junk): "
      + ("OK" if not [x for x in fails if 'gate1' not in x] else "FAIL"))

# ---- 3. search-index delta ------------------------------------------------------
pre = json.loads(subprocess.run(["git", "show", "HEAD:docs/assets/search-index.json"],
                                capture_output=True, text=True).stdout)
post = json.load(open("docs/assets/search-index.json", encoding="utf-8"))
pre_u, post_u = set(e["u"] for e in pre), set(e["u"] for e in post)
gone = pre_u - post_u
new = post_u - pre_u
allowed_new = {f"materials/cigarette-butts/sources/{s}.html" for s in NEW}
if gone:
    fails.append(f"search index lost URLs: {sorted(gone)[:4]}")
# Session 38: a new SECTION on an existing page is allowed (a content session adds
# one); a new PAGE outside the five verified source pages is not.
new_pages = {x for x in new if "#" not in x}
if not new_pages <= allowed_new:
    fails.append(f"search index new pages outside the 5 sources: {sorted(new_pages - allowed_new)[:6]}")
if new - new_pages:
    print(f"gate3 new sections on existing pages (allowed): {sorted(new - new_pages)[:4]}")
print(f"gate3 search index {len(pre)} -> {len(post)} entries; no URL lost, new pages confined to the 5 sources: "
      + ("OK" if not [x for x in fails if "search index" in x] else "FAIL"))

# ---- 4. session-28 gate regression ---------------------------------------------
r = subprocess.run([sys.executable, "tools/site-builder/gates/session28_gate.py"],
                   capture_output=True, text=True, env={**os.environ})
if "ALL SESSION-28 GATES PASS" not in r.stdout:
    fails.append("session28 gate regression: " + r.stdout.strip().splitlines()[-1][:120])
print("gate4 session-28 gate regression: " + ("OK" if "ALL SESSION-28 GATES PASS" in r.stdout else "FAIL"))

print()
if fails:
    print("FAIL"); [print(" -", x) for x in fails]; sys.exit(1)
print("ALL SESSION-29 GATES PASS")
