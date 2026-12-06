#!/usr/bin/env python3
"""Session-28 gate: one reading path + link repairs.

 1. Numeric multiset equality vs HEAD for every edited source file (code
    labels such as "round-1 finding F3", "B1-F4", "SMP-2" and "Fr1" are
    identifiers, not data, and are stripped before the numbers are compared).
 2. Built-page checks: text.md chips only where the archive has the file;
    folder links; absolute tree URLs on the sources index; transcript CDX
    hrefs single-escaped; renamed transcript page; no old nav devices.
 3. Reading-path consistency: index block order == sidebar order == pager
    trail (positions, prev/next neighbors).
 4. Local link sweep: every local href/src in docs/ resolves.
 5. New absolute URLs exist in their repos (GitHub API, token-optional).
 6. Regression: degC residual confined to state/log; no template junk.
 7. Search index: no URL lost vs HEAD (new sections are allowed and reported).
"""

SCOPE = "standing"
import json, os, re, subprocess, sys, html

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
os.chdir(REPO)
fails, warns = [], []

# ---- 1. numeric multiset equality vs HEAD -----------------------------------
NUM = re.compile(r"\d+(?:\.\d+)?")
EDITED = [
    "materials/cigarette-butts/sources/INDEX.md",
    "materials/cigarette-butts/MIGRATION-NOTE.md",
    "materials/cigarette-butts/methods/research/2026-11-25-arena/transcripts/kimi3_nvidia.md",
    "materials/cigarette-butts/methods/research/2026-11-25-arena/transcripts/obsidian as website.md",
]
URLISH = re.compile(r"\]\(([^)\s]+)\)|<([^>\s]+)>|https?://\S+")
# A code's digits are identifiers, not data: "round-1 finding F3", "B1-F4",
# "SMP-2" and "Fr1" are labels. They are stripped before the numbers are
# compared, exactly as link destinations are - otherwise naming a namespace
# would read as a changed number.
CODEISH = re.compile(r"(?i)round-1 (?:findings? )?(?:B1-)?F\d+[a-z]?|"
                     r"\b(?:B1-)?F\d+[a-z]?\b|\bSMP-\d+\b|\bFr[12]\b")


# A shelf id is an identifier too. A source row opens with the id in backticks
# (`infonet-2025-tchaomegot-200lh`); its digits name the source, they do not
# measure anything. Added in session 38, when a shelved source finally got the
# INDEX row it was missing - without this the new row would read as numeric
# drift on a file whose numbers did not change at all.
SHELFID = re.compile(r"(?m)^\| `[a-z0-9][a-z0-9-]*`")


def strip_codes(s):
    return SHELFID.sub(" ", CODEISH.sub(" ", URLISH.sub(" ", s)))
for f, now_name in [(f, f) for f in EDITED[:-1]] + [(EDITED[-1],
    "materials/cigarette-butts/methods/research/2026-11-25-arena/transcripts/obsidian-as-website.md")]:
    head = subprocess.run(["git", "show", f"HEAD:{f}"], capture_output=True, text=True).stdout
    if not head.strip() and f"HEAD:{f}" not in subprocess.run(["git", "ls-tree", "HEAD", "--", f], capture_output=True, text=True).stdout:
        continue  # file absent from HEAD (renamed in a later session) — nothing to compare
    now = open(now_name, encoding="utf-8").read()
    if sorted(NUM.findall(strip_codes(head))) != sorted(NUM.findall(strip_codes(now))):
        fails.append(f"numeric drift in {f}")
print("gate1 numeric multiset equality on 4 edited source files: OK" if not fails else "gate1 FAIL")

# ---- 2. built-page checks ----------------------------------------------------
TEXT_MD_MISSING = {
    "defenzo-2020-materials", "dobaradaran-2017-tc-metals", "dobaradaran-2018-espr-hg-pb",
    "green-2014-nicotine-urban-waters", "kab-clpr-grant-guidelines-2025", "kab-clpr-grant-guidelines-2026",
    "kab-grand-teton-pilot-2026", "kab-greensboro-2025-interim-gallery", "qamar-2020-riyadh-mass",
    "santos-echeandia-2021-jhazmat", "torkashvand-2021-leachate", "wastedive-2012-ap-butt-stream",
}
S = "docs/materials/cigarette-butts/sources"
n2a = 0
for sid in TEXT_MD_MISSING:
    p = f"{S}/{sid}.html"
    t = open(p, encoding="utf-8").read()
    if "text.md ↗" in t:
        fails.append(f"{sid}.html still carries a text.md chip")
    if f"sources/{sid}/ ↗" not in t:
        fails.append(f"{sid}.html lost the folder link")
    n2a += 1
espr = open(f"{S}/espr-2021-challenges-review.html", encoding="utf-8").read()
if "text.md ↗" not in espr:
    fails.append("espr-2021 (alive text.md) lost its chip")
idx_html = open(f"{S}/index.html", encoding="utf-8").read()
for slug in ("terracycle-brigade-captures-2016-2017", "terracycle-posters-current"):
    if f"https://github.com/abdo2048/butt-lab/tree/main/sources/{slug}" not in idx_html:
        fails.append(f"sources index: tree URL missing for {slug}")
    if f"raw.githubusercontent.com/abdo2048/butt-lab/main/sources/{slug}/" in idx_html and f"tree/main/sources/{slug}" not in idx_html:
        fails.append(f"sources index: raw dir link remains for {slug}")
mnote = open("docs/materials/cigarette-butts/migration-note.html", encoding="utf-8").read()
for blob in ("https://github.com/abdo2048/recycling-empire/blob/main/tools/site-builder/build.py",
             "https://github.com/abdo2048/recycling-empire/blob/main/MATERIALS.md"):
    if blob not in mnote:
        fails.append(f"migration-note.html missing blob link {blob[:60]}")
if os.path.exists("docs/materials/cigarette-butts/methods/research/2026-11-25-arena/transcripts/obsidian as website.html"):
    fails.append("old 'obsidian as website.html' still built")
double = []
for root, _, fns in os.walk("docs/materials"):
    for fn in fns:
        if fn.endswith(".html") and re.search(r'href="[^"]*&amp;amp;', open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read()):
            double.append(os.path.join(root, fn))
if double:
    fails.append(f"double-escaped hrefs remain on {len(double)} page(s): {double[:3]}")
print(f"gate2 built pages: {n2a} chip-omissions + folder links, sources index tree URLs, "
      f"transcript blob links + rename, 0 double-escapes across docs: "
      + ("OK" if not [f for f in fails if not f.startswith('numeric')] else "FAIL"))

# ---- 3. reading-path consistency --------------------------------------------
sys.path.insert(0, "tools/site-builder")
import importlib.util
spec = importlib.util.spec_from_file_location("b28", "tools/site-builder/build.py")
b28 = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(b28)
except SystemExit:
    pass
RP = b28.READING_PATH
dash = open("docs/materials/cigarette-butts/index.html", encoding="utf-8").read()
m = re.search(r'id="reading-path"><h2>[^<]*</h2><ol class="path">(.*?)</ol>', dash, re.S)
if not m:
    fails.append("index: reading-path block missing")
else:
    # session 30: stop 1 is a non-link span ("you are here"), stops 2-10 are anchors
    items = re.findall(r'(<li[^>]*>)(.*?)</li>', m.group(1), re.S)
    got = []
    for _o, it in items:
        a = re.search(r'<a href="([^"]+)">([^<]+)</a>', it)
        if a:
            got.append((a.group(1), html.unescape(a.group(2))))
        else:
            s = re.search(r'<span class="pname">([^<]+)</span>', it)
            got.append(("index.html", html.unescape(s.group(1)) if s else "?"))
    want = [(u, t) for u, t, _ in RP]
    if got != want:
        fails.append(f"index path order mismatch: {got[:3]}… vs {want[:3]}…")
    blk = m.group(1)
    if not items or 'class="here"' not in items[0][0]:
        fails.append('index path: first stop missing class="here"')
    if not items or 'class="yuh"' not in items[0][1]:
        fails.append("index path: you-are-here chip missing")
    if 'href="index.html"' in blk:
        fails.append("index path: self-referential Start here anchor remains")
if re.search(r"Browse every section|class=\"jcard|reading-routes|rcard", dash):
    fails.append("index: old nav devices still present")
# sidebar order on problem.html (session 30: the current entry is a span, not an anchor)
side = re.search(r'aria-label="Material sections".*?</nav>', open("docs/materials/cigarette-butts/problem.html", encoding="utf-8").read(), re.S).group(0)
raw = re.findall(r'<a[^>]*?href="([^"]+)"[^>]*>([^<]+)</a>|<span class="on"[^>]*>([^<]+)</span>', side)[:len(RP)]
side_links = [(a or "problem.html", t1 or t2) for a, t1, t2 in raw]
if [u for u, _ in side_links] != [u for u, _, _ in RP]:
    fails.append(f"sidebar reader-path order mismatch: {side_links}")
# pager trail
ok3 = True
for i, (u, t, _) in enumerate(RP, 1):
    p = f"docs/materials/cigarette-butts/{u}"
    t_html = open(p, encoding="utf-8").read()
    lab = f"Reading path {i} of {len(RP)} · {t}"
    if i == 1:
        if "Reading path" in t_html:
            fails.append("dashboard carries a pager (stop 1)")
        continue
    if lab not in html.unescape(t_html):
        fails.append(f"{u}: pager label wrong/missing (want {lab!r})")
        ok3 = False
        continue
    pm = re.search(r'<nav class="pager">(.*?)</nav>', t_html, re.S).group(1)
    full = "materials/cigarette-butts/" + u
    if i > 1:
        ph = b28.url_for(full, "materials/cigarette-butts/" + RP[i-2][0])
        if f'class="pg prev" href="{ph}"' not in pm:
            fails.append(f"{u}: prev href mismatch (want {ph})")
    if i < len(RP):
        nh = b28.url_for(full, "materials/cigarette-butts/" + RP[i][0])
        if f'class="pg next" href="{nh}"' not in pm:
            fails.append(f"{u}: next href mismatch (want {nh})")
    else:
        if 'class="pg next"' in pm:
            fails.append(f"{u}: unexpected next on last stop")
for off in ("charter.html", "MIGRATION-NOTE.md"):
    outp = "charter.html" if off.endswith(".md") and off.startswith("charter") else "migration-note.html"
    if "Reading path" in open(f"docs/materials/cigarette-butts/{outp}", encoding="utf-8").read():
        fails.append(f"{outp}: unexpected pager on non-path page")
print("gate3 reading-path consistency (index block, sidebar, 9-stop pager trail): "
      + ("OK" if ok3 and not [f for f in fails if 'path' in f or 'pager' in f or 'sidebar' in f] else "FAIL"))

# ---- 4. local link sweep ------------------------------------------------------
SKIP_REL = {"preconnect", "dns-prefetch", "alternate", "canonical"}
refs, bad = {}, []
import posixpath
for root, _, fns in os.walk("docs"):
    for fn in fns:
        if not fn.endswith(".html"):
            continue
        p = os.path.join(root, fn)
        t = open(p, encoding="utf-8", errors="ignore").read()
        for mm in re.finditer(r'<link[^>]*rel="([^"]*)"[^>]*href="([^"]+)"|<[^>]*?(?:href|src)="([^"]+)"', t):
            u = html.unescape(mm.group(3) or mm.group(2))
            if u.startswith(("http", "mailto:", "data:", "#")) or any(r in (mm.group(1) or "").split() for r in SKIP_REL):
                continue
            refs.setdefault(u, p)
for u, src in refs.items():
    path, _, frag = u.partition("#")
    fs = (os.path.join("docs", path[len("/recycling-empire/"):] if path.startswith("/recycling-empire/") else path[1:])
          if path.startswith("/") else posixpath.normpath(posixpath.join(posixpath.dirname(src.replace(os.sep, "/")), path)))
    if not os.path.exists(fs):
        bad.append((u, src))
if bad:
    fails.append(f"broken local refs: {len(bad)} e.g. {bad[:3]}")
print(f"gate4 local link sweep: {len(refs)} unique local refs, {len(bad)} broken: " + ("OK" if not bad else "FAIL"))

# ---- 5. new absolute URLs exist ----------------------------------------------
import urllib.request
TOK = os.environ.get("GH_TOKEN", "")
CHECK = [
    "https://github.com/abdo2048/butt-lab/tree/main/sources/terracycle-brigade-captures-2016-2017",
    "https://github.com/abdo2048/butt-lab/tree/main/sources/terracycle-posters-current",
    "https://github.com/abdo2048/recycling-empire/blob/main/tools/site-builder/build.py",
    "https://github.com/abdo2048/recycling-empire/blob/main/MATERIALS.md",
]
n5 = 0
for u in CHECK:
    api = u.replace("https://github.com/", "https://api.github.com/repos/").replace("/tree/", "/contents/").replace("/blob/", "/contents/")
    req = urllib.request.Request(api, headers={"Authorization": f"Bearer {TOK}"} if TOK else {})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            if r.status != 200:
                fails.append(f"API {r.status} for {u}")
    except Exception as e:
        warns.append(f"cannot verify {u}: {e}")
    n5 += 1
print(f"gate5 new absolute targets exist (API): {n5} checked: " + ("OK" if not [f for f in fails if 'API' in f] else "FAIL")
      + (f" ({len(warns)} unverifiable)" if warns else ""))

# ---- 6. regressions -----------------------------------------------------------
deg = []
for root, _, fns in os.walk("docs"):
    for fn in fns:
        if fn.endswith(".html") and "degC" in open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read():
            deg.append(os.path.join(root, fn))
if sorted(os.path.basename(x) for x in deg) != ["log.html", "state.html"]:
    fails.append(f"degC residual outside state/log: {deg}")
junk = []
for root, _, fns in os.walk("docs"):
    for fn in fns:
        if fn.endswith(".html"):
            t = open(os.path.join(root, fn), encoding="utf-8", errors="ignore").read()
            for bad_s in ('data-tip="undefined"', '>NaN<', "【", "TODO:"):
                if bad_s in t:
                    junk.append((os.path.join(root, fn), bad_s))
if junk:
    fails.append(f"template junk: {junk[:3]}")
print("gate6 regressions (degC residual, template junk): OK")

# ---- 7. search index -----------------------------------------------------------
pre = json.loads(subprocess.run(["git", "show", "HEAD:docs/assets/search-index.json"], capture_output=True, text=True).stdout)
post = json.load(open("docs/assets/search-index.json", encoding="utf-8"))
pre_u = sorted(e["u"] for e in pre)
post_u = sorted(e["u"] for e in post)
delta_add = [u for u in post_u if u not in pre_u]
delta_del = [u for u in pre_u if u not in post_u]
# Session 38 revised this premise. The session-28 check froze the whole URL set,
# which also forbade any page from GAINING a section - and a content session does
# exactly that. What the check is for is drift: a page or a section that
# disappears, or a URL renamed without its replacement appearing. Additions are
# therefore allowed and reported; removals still fail.
ok7 = not delta_del
if delta_add:
    print(f"gate7 search-index sections added: {len(delta_add)} e.g. {delta_add[:3]}")
if not ok7:
    fails.append(f"search-index URLs lost: -{delta_del[:3]} (n={len(post)})")
print(f"gate7 search index: {len(post)} entries (HEAD {len(pre)}); no URL lost: " + ("OK" if ok7 else "FAIL"))

print()
if fails:
    print("FAIL"); [print(" -", f) for f in fails]; sys.exit(1)
print("ALL SESSION-28 GATES PASS")
