#!/usr/bin/env python3
"""Family-code gate: a code on this site must mean exactly one thing.

Five namespaces on this site use an F-like code. Only one of them may use a
bare code:

  F0 - F6          the glossary's seven method families (the site's own)
  B1-F0 - B1-F5    the batch-01 read record's own family enumeration
  round-1 F1-F15   the 15 findings of the adversarial review of 2026-11-30
  Fr1 / Fr2        M-04's patent material fractions
  SMP-1 - SMP-8    the ICP-MS plan's eight sample classes

The collision that cost real reader confusion: the glossary's F4/F5 (biological
/ material incorporation) and the batch-01 record's F4/F5 (dense-fluid
extraction / pulping) are the same code for two different things.

Rules this gate enforces, on the corpus (materials/<slug>/*.md, excluding the
internal reviews/ folders):

  1. the two batch-01 reports: every family code carries the B1- prefix
  2. the ICP-MS plan: its sample codes are SMP-n, never a bare F/P/C/W/B code
  3. a round-1 finding number is written "round-1 finding F<n>" - a bare
     "round-1 F<n>" is a code that collides with a family
  4. the glossary names every namespace a reader can meet, so every code on
     the site resolves to one thing

Run from the repo root:  python3 tools/site-builder/gates/family_code_gate.py
"""
import os
import re
import sys

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
os.chdir(REPO)

SCOPE = "standing"

MAT = os.path.join("materials", "cigarette-butts")
BATCH01_REPORTS = [
    os.path.join(MAT, "reports/final/batch-01-synthesis.md"),
    os.path.join(MAT, "reports/final/validation-and-open-questions.md"),
]
PLAN = os.path.join(MAT, "icp-ms-plan.md")
GLOSSARY = os.path.join(MAT, "GLOSSARY.md")

BARE_FAMILY = re.compile(r"(?<![A-Za-z0-9-])(F[0-6])(?![A-Za-z0-9-])")
SAMPLE_CODE = re.compile(r"(?<![A-Za-z0-9-])(F1|F2|P1|P2|C1|C2|W1|B1)(?![A-Za-z0-9-])")
FINDING = re.compile(r"round-1 (F\d+[a-z]?)", re.I)

fails = []


def blocks(text):
    """Paragraph blocks, so a blockquote that explains the alias is one unit."""
    out, cur = [], []
    for line in text.splitlines():
        if line.startswith(">"):
            cur.append(line)
            continue
        if cur:
            out.append(("quote", "\n".join(cur)))
            cur = []
        if line.strip():
            out.append(("text", line))
    if cur:
        out.append(("quote", "\n".join(cur)))
    return out


def published_files():
    for base, dirs, names in os.walk(MAT):
        dirs[:] = [d for d in dirs if d != "reviews"]
        for n in names:
            if n.endswith(".md"):
                yield os.path.join(base, n)


# ---- 1. the two batch-01 reports carry the prefix ---------------------------
for rel in BATCH01_REPORTS:
    text = open(rel, encoding="utf-8").read()
    for kind, block in blocks(text):
        if kind == "quote" and "Alias note" in block:
            continue          # the note compares the two enumerations on purpose
        for m in BARE_FAMILY.finditer(block):
            ctx = " ".join(block[max(0, m.start() - 45):m.start() + 35].split())
            fails.append(f"{rel}: bare family code {m.group(0)} (wants the B1- prefix): ...{ctx}...")

# ---- 2. the ICP-MS plan uses SMP-n ------------------------------------------
plan = open(PLAN, encoding="utf-8").read()
for m in SAMPLE_CODE.finditer(plan):
    ctx = " ".join(plan[max(0, m.start() - 45):m.start() + 35].split())
    fails.append(f"{PLAN}: sample code {m.group(0)} (wants SMP-n): ...{ctx}...")
for n in range(1, 9):
    if f"SMP-{n}" not in plan:
        fails.append(f"{PLAN}: sample class SMP-{n} is missing")

# ---- 3. round-1 findings name their namespace ------------------------------
for rel in published_files():
    text = open(rel, encoding="utf-8").read()
    for m in FINDING.finditer(text):
        ctx = " ".join(text[max(0, m.start() - 45):m.start() + 45].split())
        fails.append(f"{rel}: {m.group(0)} (wants \"round-1 finding {m.group(1)}\"): ...{ctx}...")

# ---- 4. the glossary resolves every namespace --------------------------------
glo = open(GLOSSARY, encoding="utf-8").read()
for marker, what in (("B1-F0", "the batch-01 family enumeration"),
                      ("round-1 finding F1", "the round-1 finding numbers"),
                      ("SMP-1", "the ICP-MS sample classes"),
                      ("F0 … F6", "the method families")):
    if marker not in glo:
        fails.append(f"{GLOSSARY}: the code table does not name {what} (missing '{marker}')")

# ---- 5. a code inside a diagram names its namespace -------------------------
# The diagrams are read by the same reader as the prose, and they carry codes
# of their own (M-04's fractions, the round-1 findings). A code in a diagram
# is only readable if the label it sits in says which namespace it belongs to.
NAMESPACE_WORDS = ("family", "families", "finding", "findings", "arbitration",
                   "fraction", "fractions", "sample", "samples", "proposal",
                   "proposals", "stream", "streams", "batch")
for base, _dirs, names in os.walk(os.path.join(MAT, "figures")):
    for fn in sorted(names):
        if not fn.endswith(".svg"):
            continue
        p = os.path.join(base, fn)
        s = open(p, encoding="utf-8").read()
        for m in re.finditer(r"<text[^>]*>(.*?)</text>", s, re.S):
            txt = re.sub(r"<[^>]+>", " ", m.group(1))
            txt = " ".join(txt.split())
            if not BARE_FAMILY.search(txt):
                continue
            if not any(w in txt.lower() for w in NAMESPACE_WORDS):
                fails.append(f"{p}: a code in a diagram does not say which namespace it "
                             f"belongs to: {txt[:70]!r}")

if fails:
    print("FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("family-code gate: 5 namespaces, 0 ambiguous codes - OK")
