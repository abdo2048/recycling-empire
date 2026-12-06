#!/usr/bin/env python3
"""Session-30 gate: you-are-here nav pass (no self-referential reader-path anchors).

  1. Dashboard path block: stop 1 is a non-link (class="here" + "you are here"
     chip, zero anchors), stops 2-10 are anchors, no href="index.html" anywhere
     inside the block.
  2. Sidebar treatment site-wide: zero <a class="on"> anchors; exactly one
     <span class="on" aria-current="page"> per sidebar-bearing section member
     (24 such pages at session 30).
  3. Reader-path stop pages: no fragment-less self-anchor outside the recorded
     cref allowlist; prints the residual cosmetic census.
  4. Search index: no URL lost vs HEAD (new sections are allowed and reported).
  5. Regressions: degC confined to state/log; no template junk.
"""

SCOPE = "standing"
import os, re, json, html, posixpath, subprocess, sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
os.chdir(REPO)
fails = []

# ---- 1. dashboard path block ----------------------------------------------------
dash = open("docs/materials/cigarette-butts/index.html", encoding="utf-8").read()
m = re.search(r'id="reading-path"><h2>[^<]*</h2><ol class="path">(.*?)</ol>', dash, re.S)
ok1 = bool(m)
if not m:
    fails.append("index: reading-path block missing")
else:
    blk = m.group(1)
    items = re.findall(r'(<li[^>]*>)(.*?)</li>', blk, re.S)
    if len(items) != 10:
        fails.append(f"index path: {len(items)} stops (want 10)"); ok1 = False
    if not items or 'class="here"' not in items[0][0] or 'class="yuh"' not in items[0][1] or "<a " in items[0][1]:
        fails.append("index path: stop 1 must be a non-link with here + you-are-here chip"); ok1 = False
    if 'href="index.html"' in blk:
        fails.append("index path: self-referential Start here anchor remains"); ok1 = False
    if len(re.findall(r'<a href="', blk)) != 9:
        fails.append("index path: anchors != 9"); ok1 = False
print("gate1 dashboard path block (non-link stop 1 + chip, 9 anchors): " + ("OK" if ok1 else "FAIL"))

# ---- 2. sidebar current-entry treatment (chrome-scoped; ledger prose may quote
#      markup as backticked text, so the whole page is never scanned) -----------
import importlib.util
spec = importlib.util.spec_from_file_location("b30", "tools/site-builder/build.py")
b30 = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(b30)
except SystemExit:
    pass
MREL = "materials/cigarette-butts/"
member_pages = {MREL + u for u, _ in list(b30.READER_SECTIONS) + list(b30.INTERNALS_SECTIONS)}
NAV_RE = re.compile(r'<nav aria-label="Material sections">(.*?)</nav>', re.S)
a_on, span_bad = [], []
regions = 0
for root, _, fns in os.walk("docs"):
    for fn in fns:
        if not fn.endswith(".html"):
            continue
        p = os.path.join(root, fn)
        t = open(p, encoding="utf-8", errors="ignore").read()
        rel = os.path.relpath(p, "docs").replace(os.sep, "/")
        for nm in NAV_RE.finditer(t):
            regions += 1
            nav_html = nm.group(1)
            if '<a class="on"' in nav_html:
                a_on.append(rel)
            want = 1 if rel in member_pages else 0
            n = nav_html.count('<span class="on" aria-current="page">')
            if n != want:
                span_bad.append((rel, n, want))
ok2 = not a_on and not span_bad
if a_on:
    fails.append(f'<a class="on"> remains in {len(a_on)} sidebars: {a_on[:3]}')
if span_bad:
    fails.append(f"aria-current span count wrong on {span_bad[:4]}")
print(f'gate2 sidebar treatment: {regions} sidebar navs, 0 class="on" anchors, '
      f"current-entry span exactly on the {len(member_pages)} member pages: "
      + ("OK" if ok2 else "FAIL"))

# ---- 3. self-anchor census on the reader-path stops -------------------------------
A_RE = re.compile(r'<a\b[^>]*?href="([^"]+)"[^>]*>')
STOPS = ["index.html", "problem.html", "health.html", "metals-gate.html", "icp-ms-plan.html",
         "ranking.html", "methods/index.html", "inventions/INV-01-split-loop-refinery.html",
         "reports/index.html", "glossary.html"]
BASE, MREL = "docs/materials/cigarette-butts/", "materials/cigarette-butts/"
residual, allow = [], []
for u in STOPS:
    rel = MREL + u
    t = open(BASE + u, encoding="utf-8", errors="ignore").read()
    for mm in A_RE.finditer(t):
        h = html.unescape(mm.group(1))
        if "#" in h or h.startswith(("http", "mailto:", "data:")):
            continue
        tgt = (h.lstrip("/") if h.startswith("/")
               else posixpath.normpath(posixpath.join(posixpath.dirname(rel), h))).replace(os.sep, "/")
        if tgt == rel:
            (allow if 'class="cref"' in mm.group(0) else residual).append((u, mm.group(0)[:80]))
if residual:
    fails.append(f"stop pages carry non-cref self-anchors: {residual[:3]}")
print(f"gate3 stop-page self-anchors: {len(residual)} unexpected, {len(allow)} allowlisted crefs: "
      + ("OK" if not residual else "FAIL"))

# ---- 4. search index URL multiset vs HEAD -----------------------------------------
pre = json.loads(subprocess.run(["git", "show", "HEAD:docs/assets/search-index.json"],
                                capture_output=True, text=True).stdout)
post = json.load(open("docs/assets/search-index.json", encoding="utf-8"))
pu, qu = sorted(e["u"] for e in pre), sorted(e["u"] for e in post)
added, lost = sorted(set(qu) - set(pu)), sorted(set(pu) - set(qu))
# Session 38: a new section is allowed (a content session adds one); a LOST URL is
# not. Strict equality forbade any new heading anywhere on the site.
if added:
    print(f"gate4 search-index sections added: {len(added)} e.g. {added[:3]}")
if lost:
    fails.append(f"search-index URLs lost: -{lost[:3]}")
print(f"gate4 search index {len(pre)} -> {len(post)} entries, no URL lost: "
      + ("OK" if not lost else "FAIL"))

# ---- 5. regressions ----------------------------------------------------------------
deg = [os.path.join(r, fn) for r, _, fns in os.walk("docs") for fn in fns
       if fn.endswith(".html") and "degC" in open(os.path.join(r, fn), encoding="utf-8", errors="ignore").read()]
if sorted(os.path.basename(x) for x in deg) != ["log.html", "state.html"]:
    fails.append(f"degC residual outside state/log: {deg[:3]}")
junk = [(os.path.join(r, fn), bad) for r, _, fns in os.walk("docs") for fn in fns
        if fn.endswith(".html")
        for bad in ('data-tip="undefined"', ">NaN<", "【", "TODO:")
        if bad in open(os.path.join(r, fn), encoding="utf-8", errors="ignore").read()]
if junk:
    fails.append(f"template junk: {junk[:3]}")
print("gate5 regressions (degC residual, template junk): "
      + ("OK" if not [f for f in fails if "degC" in f or "junk" in f] else "FAIL"))

print()
if fails:
    print("FAIL"); [print(" -", f) for f in fails]; sys.exit(1)
print("ALL SESSION-30 GATES PASS")
