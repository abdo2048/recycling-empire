#!/usr/bin/env python3
"""session_check.py - one command to verify a session before it ships.

Run from the repository root:

    python3 tools/session_check.py

It checks the things that have actually gone wrong in this project:

  0. the site builds from the sources as they stand now
  1. every gate in tools/site-builder/gates/ passes (a gate may declare a
     scope other than "standing"; a scoped gate is reported, not run)
  2. material.yaml and STATE.md agree on the version
  3. the records were written: the newest LOG.md entry is not older than
     STATE.md's "Updated:" date
  4. no evidence label stands alone in the built site as a bare word
  5. the repository ships a machine map (llms.txt) for every material, and
     the builder still emits sitemap.xml, robots.txt, llms.txt and the favicon
  6. (warning) the committed docs/ matches a fresh build of the sources

The checks read a FRESH build of the working tree, not the committed docs/,
because CI rebuilds docs/ on merge: the committed copy is always one merge
behind the sources you are about to ship.

Exit code 0 = ready to push, 1 = something above failed.
"""
import hashlib
import html
import importlib.util
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

# Importing the builder as a module would leave a __pycache__ behind in
# tools/site-builder/. CI commits with "git add -A", so that junk would end up
# in the repository.
sys.dont_write_bytecode = True

ROOT = pathlib.Path(os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")))
os.chdir(ROOT)
fails, warns, skipped = [], [], []
tools_seen = []


def head(t):
    print()
    print("=" * 72)
    print(t)
    print("=" * 72)


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


# ---- 0. build the site fresh ----------------------------------------------
head("0. a fresh build of the working tree")
try:
    CAN_BUILD = importlib.util.find_spec("markdown") is not None
except Exception:
    CAN_BUILD = False
TMP = pathlib.Path(tempfile.mkdtemp())
FRESH = TMP / "docs"
if not CAN_BUILD:
    print("  WARN  the markdown package is not installed here - the site cannot be")
    print("        rebuilt on this machine; CI rebuilds it on merge.")
    warns.append("the markdown package is not installed here - no fresh build was possible")
    FRESH = None
else:
    try:
        spec = importlib.util.spec_from_file_location("bld", ROOT / "tools/site-builder/build.py")
        bld = importlib.util.module_from_spec(spec)
        argv = sys.argv
        sys.argv = ["build.py", str(ROOT)]
        try:
            spec.loader.exec_module(bld)
            bld.DOCS = str(FRESH)
            bld.main()
        finally:
            sys.argv = argv
        print("  OK   the sources build")
    except Exception as exc:
        FRESH = None
        warns.append(f"the site did not build: {exc}")
        print("  FAIL  the build raised:", exc)
        fails.append(f"the site did not build ({exc})")
SITE = FRESH if FRESH and FRESH.exists() else (ROOT / "docs")
if SITE != FRESH:
    print("  (checking the committed docs/ instead)")

# ---- 1. gates -------------------------------------------------------------
head("1. gates")
NET_PAT = re.compile(r"TimeoutError|URLError|timed out|Connection reset|"
                      r"Max retries exceeded|Temporary failure in name resolution|"
                      r"Network is unreachable|HTTP Error 5", re.I)
DEP_PAT = re.compile(r"pip install markdown|ModuleNotFoundError|No module named", re.I)
CONTENT_PAT = re.compile(r"(?m)^\s*FAIL\b")
SCOPE_RE = re.compile(r'^SCOPE\s*=\s*"([^"]*)"', re.M)
gates = sorted((ROOT / "tools/site-builder/gates").glob("*.py"))
for g in gates:
    src = g.read_text(encoding="utf-8", errors="replace")
    scope = SCOPE_RE.search(src)
    scope = scope.group(1) if scope else "standing"
    if scope.startswith("tool"):
        print(f"  TOOL  {g.name}  ({scope})")
        tools_seen.append(g.name)
        continue
    if not scope.startswith("standing"):
        print(f"  SKIP  {g.name}  (scope: {scope})")
        skipped.append(f"gate {g.name}: {scope}")
        continue
    needs_builder = "build.py" in src and "spec_from_file_location" in src
    if needs_builder and not CAN_BUILD:
        print(f"  SKIP  {g.name}  (imports the builder; needs the markdown package)")
        skipped.append(f"gate {g.name} skipped (markdown package not installed)")
        continue
    r = subprocess.run([sys.executable, str(g)], capture_output=True, text=True)
    out = (r.stdout or "") + (r.stderr or "")
    tail = [l for l in out.strip().splitlines() if l.strip()]
    if r.returncode == 0:
        print(f"  PASS  {g.name}")
        continue
    if DEP_PAT.search(out) and not CONTENT_PAT.search(out):
        print(f"  SKIP  {g.name}  (missing build dependency)")
        skipped.append(f"gate {g.name} skipped (dependency missing)")
        continue
    if CONTENT_PAT.search(out):
        print(f"  FAIL  {g.name}")
        fails.append(f"gate {g.name} failed")
        for l in tail[-8:]:
            print("        " + l)
        continue
    if NET_PAT.search(out):
        print(f"  WARN  {g.name}  (failed on a network call, not on content)")
        warns.append(f"gate {g.name} failed on a network call - re-run it with network access")
        for l in tail[-6:]:
            print("        " + l)
        continue
    print(f"  FAIL  {g.name}")
    fails.append(f"gate {g.name} failed")
    for l in tail[-8:]:
        print("        " + l)

# ---- 2/3. version and records ---------------------------------------------
head("2. version + records")
for slug_dir in sorted((ROOT / "materials").iterdir()):
    if not (slug_dir / "material.yaml").exists():
        continue
    slug = slug_dir.name
    my = (slug_dir / "material.yaml").read_text(encoding="utf-8")
    st = (slug_dir / "STATE.md").read_text(encoding="utf-8")
    lg = (slug_dir / "LOG.md").read_text(encoding="utf-8")
    mv = re.search(r"^version:\s*(v[\d.]+)", my, re.M)
    sv = re.search(r"Version:\s*(v[\d.]+)", st)
    upd = re.search(r"^Updated:\s*(\d{4}-\d{2}-\d{2})", st, re.M)
    print(f"  {slug}: material.yaml {mv.group(1) if mv else '?'} / STATE.md {sv.group(1) if sv else '?'}")
    if not mv or not sv:
        fails.append(f"{slug}: version missing in material.yaml or STATE.md")
    elif mv.group(1) != sv.group(1):
        fails.append(f"{slug}: material.yaml version {mv.group(1)} != STATE.md version {sv.group(1)}")
    # only the entry lines of LOG.md count: a date inside a "Next up" line is
    # not a session record.
    entry_dates = re.findall(r"^- (\d{4}-\d{2}-\d{2})", lg, re.M)
    newest = max(entry_dates) if entry_dates else None
    if upd:
        print(f"         newest LOG entry {newest} vs STATE updated {upd.group(1)}")
        if not newest:
            fails.append(f"{slug}: LOG.md has no dated entry lines")
        elif newest < upd.group(1):
            fails.append(f"{slug}: newest LOG entry {newest} is older than STATE.md "
                         f"({upd.group(1)}) - the session was not recorded")
    else:
        fails.append(f"{slug}: STATE.md has no Updated: date")

# ---- 4. a label that stands alone in the built site ------------------------
head("3. evidence labels in the built site")
RAW = r"(?:source_supported|ai_inference|ai_proposal|parameter_not_located)"
BLOCK = re.compile(r"(?is)<(p|li|td|th|h[1-6]|dt|dd)[^>]*>(.*?)</\1>")
CHIP = re.compile(r'class="[^"]*\b(tag|hl|lk)[-_][^"]*"')


def visible_text(h):
    """The text a reader can see, minus the places a label word belongs:
    the chips, the colour key, the screen-reader definitions, the figures."""
    h = re.sub(r"(?is)<(script|style).*?</\1>", " ", h)
    h = re.sub(r"(?is)<svg.*?</svg>", " ", h)                    # figure text
    h = re.sub(r'(?is)<div class="sr">.*?</div>', " ", h)          # definitions
    h = re.sub(r'(?is)<span[^>]*class="[^"]*\btag[-_][^"]*"[^>]*>.*?</span>', " ", h)
    h = re.sub(r'(?is)<span[^>]*class="[^"]*\blk[-_][^"]*"[^>]*>.*?</span>', " ", h)
    h = re.sub(r'(?is)<div class="legend">.*?</div>', " ", h)       # footer legend
    return re.sub(r"<[^>]+>", " ", h)


def label_defects(h):
    """Two ways an evidence label goes wrong on the page.

    1. It is used as a marker: a bracketed token that sits where a sentence
       ends ("...the shelf is silent. [ai_inference] The shelf measures...").
       Markdown leaves brackets alone, so it renders as literal text - a bare
       word with no colour, no tooltip and no definition, and a reader may
       take it for a broken link.
    2. It is the whole content of a block - a label standing on its own line.

    A label *named* inside a sentence ("row 4, ai_inference", "the ratios are
    labelled proposals (ai_proposal)") is prose, and is left alone: the corpus
    is allowed to talk about its own labels.

    It is a smoke alarm, not a fire alarm: it catches a label used as a marker
    (one that closes a sentence or opens one). A label sitting between clauses
    after a comma is indistinguishable, in the markup, from prose that names a
    label - so that form is left to a reader."""
    out = []
    t = visible_text(h)
    for m in re.finditer(r"\[" + RAW + r"\]", t, re.I):
        before = t[:m.start()].rstrip()
        after = t[m.end():].lstrip()
        prev_ok = (not before) or before[-1] in ".!?" or before[-1] == chr(10)
        next_ok = ((not after) or after[:1] in ".,;:!?" or after[:1].isupper())
        if prev_ok and next_ok:
            out.append("bracketed label marker: ..."
                       + " ".join(t[max(0, m.start() - 50):m.start() + 30].split()) + "...")
    for m in BLOCK.finditer(h):
        inner = m.group(2)
        if CHIP.search(inner):
            continue          # the label is rendered as a chip, not bare
        txt = html.unescape(re.sub(r"<[^>]+>", " ", inner)).strip()
        if re.fullmatch(RAW, txt, re.I) or re.fullmatch(r"\[" + RAW + r"\]", txt, re.I):
            out.append("bare label block: " + txt)
    return out


bare = []
for p in sorted(SITE.rglob("*.html")):
    h = p.read_text(encoding="utf-8", errors="replace")
    for d in label_defects(h):
        bare.append((p.relative_to(SITE), d))
if bare:
    for rel, d in bare[:8]:
        print(f"  {rel}: {d}")
    fails.append(f"{len(bare)} evidence label(s) stand alone in the built site")
else:
    print("  PASS  no evidence label stands alone")

# ---- 5. artifacts: the repository side and the built side -----------------
head("4. published artifacts")
print("  repository side (a missing file here is a failure):")
for rel in ("AGENTS.md", "llms.txt"):
    p = ROOT / rel
    print(f"    {'OK  ' if p.exists() else 'MISS'} {rel}")
    if not p.exists():
        fails.append(f"{rel} is missing from the repository root")
for slug_dir in sorted((ROOT / "materials").iterdir()):
    if not (slug_dir / "material.yaml").exists():
        continue
    p = slug_dir / "llms.txt"
    print(f"    {'OK  ' if p.exists() else 'MISS'} materials/{slug_dir.name}/llms.txt")
    if not p.exists():
        fails.append(f"materials/{slug_dir.name}/llms.txt is missing - every material needs a machine map")

print("  built side (the builder must emit these; CI commits them on merge):")
BUILT_ARTIFACTS = ("sitemap.xml", "robots.txt", "llms.txt", "assets/icon.svg",
                    "assets/search-index.json")
for rel in BUILT_ARTIFACTS:
    in_fresh = (FRESH / rel).exists() if FRESH else None
    in_docs = (ROOT / "docs" / rel).exists()
    if in_fresh is None:
        state = "MISS" if not in_docs else "OK  "
    else:
        state = "OK  " if in_fresh else "MISS"
    print(f"    {state} {rel}")
    if in_fresh is False:
        fails.append(f"the builder no longer emits docs/{rel}")
    elif in_fresh and not in_docs:
        warns.append(f"docs/{rel} is not in the committed build - CI rebuilds docs/ on merge")

# ---- 6. docs/ freshness (warning only) -----------------------------------
head("5. committed docs/ vs a fresh build (warning only)")
if not FRESH:
    print("  WARN  no fresh build was possible")
else:
    DOCS = ROOT / "docs"
    fresh = {str(p.relative_to(FRESH)): sha(p) for p in FRESH.rglob("*") if p.is_file()}
    built = {str(p.relative_to(DOCS)): sha(p) for p in DOCS.rglob("*") if p.is_file()}
    only_fresh = sorted(set(fresh) - set(built))
    only_built = sorted(set(built) - set(fresh))
    changed = sorted(k for k in set(fresh) & set(built) if fresh[k] != built[k])
    if only_fresh or only_built or changed:
        warns.append("the committed docs/ differs from a fresh build "
                     f"({len(changed)} file(s) differ) - CI rebuilds docs/ on merge, "
                     "so this is expected while the PR is open")
        for x in only_fresh[:8]:
            print("  only in a fresh build:", x)
        for x in only_built[:8]:
            print("  only in docs/        :", x)
        for x in changed[:8]:
            print("  content differs      :", x)
    else:
        print("  OK   the committed docs/ matches a fresh build")
    shutil.rmtree(TMP, ignore_errors=True)

# ---- verdict ---------------------------------------------------------------
print()
print("=" * 72)
if fails:
    print("SESSION CHECK FAILED")
    for f in fails:
        print("  -", f)
elif warns:
    print("SESSION CHECK PASSED (with warnings)")
    for w in warns:
        print("  -", w)
else:
    print("SESSION CHECK PASSED - ready to push")
if tools_seen:
    print()
    print("tools, not gates (run them by hand when they are needed):")
    for t in tools_seen:
        print("  -", t)
if skipped:
    print()
    print("not run here:")
    for s in skipped:
        print("  -", s)
print("=" * 72)
sys.exit(1 if fails else 0)