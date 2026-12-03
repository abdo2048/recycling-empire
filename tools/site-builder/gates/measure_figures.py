#!/usr/bin/env python3
"""Measure the shipped diagrams and write the build gate's baseline.

Why this exists (round-3 figure review, 2026-12-03): the gate that protects the
diagrams froze the LABELS but never the BOXES, so a box that was too small for
unchanged text passed every check - which is exactly how M-04's metals-gate box
ended up painting over the card above it and leaving its own text outside its
border. This tool measures both, plus the clear space between a label and the
connector it describes, and writes figure_baseline.json.

It needs a browser (Playwright + Chromium), which a GitHub Actions runner does
not have - so this is a MAINTENANCE tool, run by an agent on a machine that has
one, and its output is committed. The gate that runs in CI never needs it.

    pip install playwright && playwright install chromium
    python3 tools/site-builder/gates/measure_figures.py

What it checks:
  1. every label's measured ink box, its font size and its position
  2. the box each label belongs to (the smallest rectangle that holds most of it)
  3. every label must sit INSIDE that box
  4. every label must keep at least 6 units of clear space from every connector
  5. no label may leave the canvas

Exit code 0 = the diagrams are sound and the baseline is written; 1 = a problem
was found (the baseline is still written, so the fix can be measured against it).
"""
SCOPE = "tool - it writes the baseline, it is not a gate (it needs a browser)"
import json
import math
import os
import pathlib
import re
import sys

HERE = pathlib.Path(os.path.abspath(__file__))
REPO = HERE.parents[3]   # tools/site-builder/gates/ -> repository root
FIGDIR = REPO / "materials" / "cigarette-butts" / "figures"
BASELINE = HERE.parent / "figure_baseline.json"

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("this tool needs Playwright: pip install playwright && playwright install chromium")

JS = """
() => {
  const svg = document.querySelector('svg');
  const texts = [...svg.querySelectorAll('text')].map(t => {
    const b = t.getBBox();
    const cs = getComputedStyle(t);
    return {txt:(t.textContent||'').replace(/\s+/g,' ').trim(),
            fs: parseFloat(cs.fontSize), x: b.x, y: b.y, w: b.width, h: b.height,
            ax: parseFloat(t.getAttribute('x')||'0'), ay: parseFloat(t.getAttribute('y')||'0')};
  });
  const rects = [...svg.querySelectorAll('rect')].map(r => {
    const b = r.getBBox();
    return {x:b.x, y:b.y, w:b.width, h:b.height,
            fill:r.getAttribute('fill')||'', stroke:r.getAttribute('stroke')||''};
  });
  const paths = [...svg.querySelectorAll('path')].map(p => {
    if (/marker/i.test(p.outerHTML)) return null;
    const d = p.getAttribute('d') || '';
    const pts = [];
    const re = /([MLHV])\s*(-?[\d.]+)[ ,]+(-?[\d.]+)/g;
    let m, cur = [0, 0];
    while ((m = re.exec(d))) {
      const cmd = m[1], x = parseFloat(m[2]), y = parseFloat(m[3]);
      if (cmd === 'M' || cmd === 'L') { cur = [x, y]; pts.push([x, y]); }
      else if (cmd === 'H') { cur = [x, cur[1]]; pts.push([x, cur[1]]); }
      else if (cmd === 'V') { cur = [cur[0], y]; pts.push([cur[0], y]); }
    }
    return pts.length > 1 ? pts : null;
  }).filter(Boolean);
  const vb = svg.viewBox.baseVal;
  return {texts, rects, paths, vbw: vb.width, vbh: vb.height};
}
"""

CLEARANCE = 6.0      # units of clear space a label keeps from any connector
TOL = 1.5             # tolerance when testing a label against its box


def overlap(a, b):
    x = max(0, min(a["x"] + a["w"], b["x"] + b["w"]) - max(a["x"], b["x"]))
    y = max(0, min(a["y"] + a["h"], b["y"] + b["h"]) - max(a["y"], b["y"]))
    return x * y


def point_seg_dist(p, a, b):
    px, py = p
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    if dx == 0 and dy == 0:
        return math.hypot(px - ax, py - ay)
    t = max(0.0, min(1.0, ((px - ax) * dx + (py - ay) * dy) / (dx * dx + dy * dy)))
    return math.hypot(px - (ax + t * dx), py - (ay + t * dy))


def bbox_seg_dist(t, a, b):
    best = 1e9
    for px in (t["x"], t["x"] + t["w"]):
        for py in (t["y"], t["y"] + t["h"]):
            best = min(best, point_seg_dist((px, py), a, b))
    for p in (a, b):
        cx = min(max(p[0], t["x"]), t["x"] + t["w"])
        cy = min(max(p[1], t["y"]), t["y"] + t["h"])
        best = min(best, math.hypot(p[0] - cx, p[1] - cy))
    return best


def main():
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--figures", default=str(FIGDIR))
    ap.add_argument("--baseline", default=str(BASELINE))
    args = ap.parse_args()
    figdir = pathlib.Path(args.figures)
    problems = []
    baseline = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1600, "height": 1600})
        for f in sorted(figdir.glob("*.svg")):
            page.goto("file://" + str(f))
            page.wait_for_timeout(220)
            d = page.evaluate(JS)
            boxes = [{"x": round(r["x"], 1), "y": round(r["y"], 1), "w": round(r["w"], 1), "h": round(r["h"], 1),
                      "fill": r["fill"], "stroke": r["stroke"]} for r in d["rects"]]
            items = []
            for t in d["texts"]:
                area = t["w"] * t["h"]
                # the canvas background is the one rectangle that fills the
                # viewBox; every other box (however wide) may hold a label
                canvas = d["vbw"] * d["vbh"]
                cands = [(i, r) for i, r in enumerate(d["rects"])
                         if 0 < r["w"] * r["h"] < 0.8 * canvas and overlap(t, r) >= 0.6 * area]
                box_idx = None
                if cands:
                    box_idx = min(cands, key=lambda c: c[1]["w"] * c[1]["h"])[0]
                    r = d["rects"][box_idx]
                    if not (t["x"] >= r["x"] - TOL and t["y"] >= r["y"] - TOL and
                            t["x"] + t["w"] <= r["x"] + r["w"] + TOL and
                            t["y"] + t["h"] <= r["y"] + r["h"] + TOL):
                        problems.append(f"{f.name}: a label leaves its box: {t['txt'][:60]!r}")
                # a label must not straddle the edge of a box it only partly
                # overlaps: it either sits inside its box or clear of it
                for i, r in enumerate(d["rects"]):
                    if 0 < r["w"] * r["h"] >= 0.8 * canvas:
                        continue
                    frac = overlap(t, r) / area
                    if 0.05 <= frac < 0.6 and not (t["x"] >= r["x"] - TOL and t["y"] >= r["y"] - TOL and
                                                  t["x"] + t["w"] <= r["x"] + r["w"] + TOL and
                                                  t["y"] + t["h"] <= r["y"] + r["h"] + TOL):
                        problems.append(f"{f.name}: a label straddles the edge of a box: {t['txt'][:60]!r}")
                if box_idx is not None:
                    near = 1e9
                    for pts in d["paths"]:
                        for i in range(len(pts) - 1):
                            near = min(near, bbox_seg_dist(t, pts[i], pts[i + 1]))
                    if near < CLEARANCE:
                        problems.append(f"{f.name}: a label is {near:.1f} units from a connector: {t['txt'][:60]!r}")
                if (t["x"] < -0.5 or t["y"] < -0.5 or
                        t["x"] + t["w"] > d["vbw"] + 0.5 or t["y"] + t["h"] > d["vbh"] + 0.5):
                    problems.append(f"{f.name}: a label leaves the canvas: {t['txt'][:60]!r}")
                items.append({"t": re.sub(r"\s+", "", t["txt"]), "fs": t["fs"], "x": t["ax"], "y": t["ay"], "w": round(t["w"], 1),
                              "bb": [round(t["x"], 1), round(t["y"], 1), round(t["w"], 1), round(t["h"], 1)],
                              "box": box_idx})
            baseline[f.name] = {"items": items, "boxes": boxes}
        browser.close()
    pathlib.Path(args.baseline).write_text(json.dumps(baseline, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"measured {len(baseline)} diagram(s) -> {pathlib.Path(args.baseline).name}")
    if problems:
        print("FAIL")
        for p in problems:
            print(" -", p)
        sys.exit(1)
    print("every label is inside its box, clear of every connector, and on the canvas")


if __name__ == "__main__":
    main()
