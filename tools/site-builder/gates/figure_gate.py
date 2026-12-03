#!/usr/bin/env python3
"""Figure gate: no diagram may ship with text that leaves its box or the canvas.

Why (review 2026-12-02): three of the nine process diagrams had text running
past the edge of its box, and two had whole lines running off the canvas -
invisible to the reader and invisible to the build.

Why the boxes joined (round-3 figure review, 2026-12-03): freezing the labels
was not enough. M-04's metals-gate box was too small for its own text AND
painted over the card above it - and every label in it was unchanged, so the
gate passed it. The baseline now holds the BOXES as well, and a label has to
be inside its own box.

How it works: figure_baseline.json holds the geometry of every label and every
box in the shipped diagrams, measured with Chromium getBBox() by
measure_figures.py. A label that is unchanged is known to fit. A label that
changed is refused until it has been re-measured, because a longer label in the
same box is exactly how the text got clipped.

  1. every diagram has a <title> AND a <desc>, with aria-describedby wired up
  2. every label is the one that was measured, and has not grown
  3. every label is INSIDE the box it belongs to
  4. every box is the one that was measured - a box that shrank is caught too
  5. every <!--FIG:slug--> reference resolves to a file on disk

Run from the repo root:  python3 tools/site-builder/gates/figure_gate.py
"""

SCOPE = "standing"
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
os.chdir(REPO)
base = json.load(open(os.path.join(HERE, "figure_baseline.json"), encoding="utf-8"))
fails = []
checked = 0

TOL = 1.5      # units of slack when a label is tested against its box


def attrs(tag):
    return dict(re.findall(r'([a-zA-Z-]+)="([^"]*)"', tag))


def num(v, d=0.0):
    try:
        return float(v)
    except (TypeError, ValueError):
        return d


def norm(t):
    return re.sub(r"\s+", "", html.unescape(re.sub(r"<[^>]+>", " ", t)))


def inside(bb, box, tol=TOL):
    """Is a label's measured ink box inside the box it belongs to?"""
    x, y, w, h = bb
    return (x >= box["x"] - tol and y >= box["y"] - tol and
            x + w <= box["x"] + box["w"] + tol and y + h <= box["y"] + box["h"] + tol)


for root, _dirs, files in os.walk("materials"):
    for fn in sorted(files):
        if not fn.endswith(".svg"):
            continue
        path = os.path.join(root, fn)
        s = open(path, encoding="utf-8").read()
        checked += 1
        if fn not in base:
            fails.append(f"{path}: no baseline - measure it with measure_figures.py")
            continue
        b = base[fn]

        # 1. title + desc + aria wiring
        if "<title" not in s:
            fails.append(f"{path}: no <title>")
        if "<desc" not in s:
            fails.append(f"{path}: no <desc> (a screen reader gets a title and nothing else)")
        did = re.search(r'<desc id="([^"]+)"', s)
        if did and ('aria-describedby="' + did.group(1) + '"') not in s:
            fails.append(f"{path}: <desc id={did.group(1)}> is not referenced by aria-describedby")

        # 2. every label must be the measured one, and must not have grown
        measured = {}
        for i in b["items"]:
            measured.setdefault((i["t"][:40], i["fs"]), []).append(i)
        for m2 in re.finditer(r"<text[^>]*>(.*?)</text>", s, re.S):
            a = attrs(m2.group(0))
            txt = norm(m2.group(1))
            if not txt:
                continue
            fs = num(a.get("font-size"), 16)
            refs = measured.get((txt[:40], fs))
            if not refs:
                # a <text> whose lines are <tspan> children measures as one
                # string in the browser but as several here: accept a line that
                # is part of a measured multi-line label
                if any(txt and txt in whole for whole, _fs in measured):
                    continue
                fails.append(f"{path}: label changed or added - re-measure it before shipping: {txt[:56]!r}")
                continue
            ref = refs.pop(0)
            if len(txt) > len(ref["t"]) + 1:
                fails.append(f"{path}: label grew - it may now overflow its box: {txt[:56]!r}")
            if a.get("x") is not None and abs(num(a.get("x")) - ref["x"]) > 0.5:
                fails.append(f"{path}: label moved - re-measure it before shipping: {txt[:56]!r}")

        # 3. every label must sit inside the box it belongs to
        boxes = b.get("boxes", [])
        for i in b["items"]:
            idx = i.get("box")
            if idx is None or not i.get("bb"):
                continue
            if idx >= len(boxes):
                fails.append(f"{path}: label refers to a box that is not in the baseline: {i['t'][:40]!r}")
                continue
            if not inside(i["bb"], boxes[idx]):
                bb = i["bb"]
                fails.append(f"{path}: a label is outside its box - the box is too small, "
                             f"or the label moved: {i['t'][:56]!r}")

        # 4. the boxes themselves must be the measured ones
        src_rects = [attrs(m.group(0)) for m in re.finditer(r"<rect[^>]*>", s)]
        if len(src_rects) != len(boxes):
            fails.append(f"{path}: {len(src_rects)} boxes in the file, {len(boxes)} in the baseline "
                         f"- re-measure it")
        else:
            for k, (r, m) in enumerate(zip(src_rects, boxes)):
                for attr, key in (("x", "x"), ("y", "y"), ("width", "w"), ("height", "h")):
                    if attr in r and abs(num(r[attr]) - m[key]) > 0.5:
                        fails.append(f"{path}: box {k} changed ({attr} {r[attr]} vs {m[key]}) "
                                     f"- re-measure it before shipping")
                        break

# 5. every <!--FIG:slug--> reference resolves
for root, _dirs, files in os.walk("materials"):
    for fn in files:
        if not fn.endswith(".md"):
            continue
        p = os.path.join(root, fn)
        s = open(p, encoding="utf-8").read()
        for slug in re.findall(r"<!--FIG:([a-z0-9\-]+)-->", s):
            if slug == "name":
                continue        # the literal placeholder used in LOG/STATE
            here = os.path.dirname(p)
            cands = [os.path.join(here, "figures", slug + ".svg"),
                     os.path.join(here, os.pardir, "figures", slug + ".svg"),
                     os.path.join(here, os.pardir, os.pardir, "figures", slug + ".svg")]
            if not any(os.path.exists(c) for c in cands):
                fails.append(f"{p}: <!--FIG:{slug}--> has no file")

print(f"figure gate: {checked} diagram(s) checked against the measured baseline")
if fails:
    print("FAIL")
    for f in fails:
        print(" -", f)
    sys.exit(1)
print("ALL FIGURE GATES PASS")
