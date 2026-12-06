# Findings — design pass — external design/visual reviewer (+ session-38 verification)

Reviewed: the deployed site at v0.19.0, 2026-12-04. Findings F1–F4, F6 and F8 come from that pass;
F5 and F7 were verified against the repository at implementation time (2026-12-05), and F5 corrects
the pass's own headline. Measurements are pixel offsets at 1440 px width unless stated.

---

## F1 — Decision content is buried under the tallest figure on the site

**challenge | high | `tools/site-builder/build.py`, dashboard body**

The dashboard order rendered as: stop-condition banner, last-reviewed status, reading path, the
one-butt diagram, shelf stats, ranking snapshot, test first. The diagram's viewBox is
`1500 × 2592.89`, so at the 1200 px render width it occupies roughly 2,070 px of vertical space
before the shelf stats begin.

Measured on the live dashboard at 1440 px: "Ranking snapshot" started ≈3,362 px from the top and
"Test first" ≈3,772 px. On a phone the first real reading-path link fell below the initial screen.
The site's own argument is that the top three routes stop at the same wall and that one route has
passed the gate; that argument was below two screens of preamble.

**Proposed fix:** reorder the dashboard body to reading path → ranking snapshot → test first →
shelf stats → figure. No content removed; the figure keeps its place on the page.

## F2 — Every snapshot row links to the methods index, not to the route

**correction | low | `build.py`, dashboard snapshot rows**

Each of the three rows in "Ranking snapshot" rendered `<a href="methods/index.html">`, so the one
place on the dashboard that names the top three routes could not be used to open any of them. The
rows already carry the id (`M-08`, `M-03`, `M-02`) that the method cards use.

**Proposed fix:** link each row to its own page via the page map the cards read, keeping the id in
the cell text.

## F3 — The safety banner arrives after the lead, the figure and the summary card

**challenge | medium | `build.py` `add_safety_banner()`; all eight M-pages + INV-01**

`add_safety_banner()` inserted the "Not a home experiment. The steps below describe what a qualified
facility does…" banner before the page's **second** `<h2>` ("after the summary card", per round-2
R11). On M-08 the second `<h2>` follows the lead paragraph, the full-height figure and the summary
card, so the banner landed ≈3,217 px down the page — while the lead's opening sentence says the
route "has passed safety testing" (see F8).

**Proposed fix:** insert the banner at the first of {first figure, first `<h2>`}, i.e. between the
lead and the figure. This serves R11's stated intent ("framing before the procedure") one step
earlier, and is an owner arbitration because it revises R11's placement.

## F4 — The ranking's scored table needs two-axis scrolling

**challenge | low | `materials/cigarette-butts/ranking.md`, `docs/assets/style.css`**

Table A carries ten columns inside `.tblwrap` (`overflow: auto; max-height: min(75vh, 720px)`), so
the reader scrolls vertically inside the page and horizontally inside the table. At desktop the
table sits inside both; on a phone only rank, method, cost and feasibility are visible initially —
the total, the safety score and the verdict are off-screen.

Note for the record: the vertical cap is deliberate (session 13), added so the header row stays
visible; the horizontal one is the site-wide table policy. This is a trade-off, not a regression.

**Proposed fix (as arbitrated):** a four-column decision table above Table A — route · what it takes
to try · metals-gate status · verdict — carrying only wording already on the route's own page. The
scored table stays as the audit trail and keeps its scroller.

## F5 — CORRECTION: the nine figures are not clipped; the defect is affordance

**correction | high (it was the pass's headline) | `docs/assets/style.css` 422–434, `build.py` `embed_figures()`**

The pass reported "all nine method pages + dashboard have figures that are clipped horizontally
(1200 px SVG inside a 728 px container at desktop, 333 px at mobile)". The measurement is right; the
diagnosis is not. The figure is wrapped in a **scroll region by design**:

- `figure.figwrap .figscroll { overflow-x: auto }` with `svg { min-width: 1200px }` — HOUSE-STYLE
  § 9 states the policy and the arithmetic: the diagrams are drawn at 21 units of body type on a
  1500-unit viewBox, so rendering at 1200 px (scale 0.8) delivers 16.8 px on screen, level with the
  16 px prose. Shrinking the SVG to the container is what the 2026-12-03 redraw existed to undo
  (it delivered 11–14 px).
- The region is `tabindex="0" role="region"` with `aria-label="Process diagram — scroll sideways to
  read it all"`, and `:focus-visible` draws a 2 px outline.
- `@media print` removes the minimum and scales the figure to the paper.

So no figure is broken, and the "replace with a responsive/mermaid version" remedy was aimed at the
wrong target. The defect that survives is real but much smaller: **affordance** — nothing visible
says the region scrolls, so a reader sees a right edge that looks cut off.

**Withdrawn:** figure replacement / re-authoring as a fix for "clipping".
**Queued instead:** a CSS-only scroll hint (fade edge plus a visible caption) on the nine regions,
with no SVG edit and no re-measure.

## F6 — Mermaid is not a replacement medium for these nine diagrams

**challenge | medium | `figures/*.svg`, `template/HOUSE-STYLE.md` § 9**

The pass evaluated `imxv/pretty-mermaid-skills` (MIT, Node, Mermaid → static SVG, no browser) as an
alternative to the authored figures. The pipeline fit is genuinely good — the builder inlines any
`.svg` named by `<!--FIG:name-->`, so a Mermaid render drops in with zero builder changes, and
Mermaid sizes boxes from text, so the figure gate's core failure mode (a label leaving its box)
cannot occur. But the nine shipped figures are art-directed: Fraunces headlines, Inter body, the
site's own colour tokens, a 46 / 29 / 24 / 21 / 19-unit type hierarchy, letter-spaced kickers, and
per-diagram marker ids. Mermaid output is uniform single-font boxes — a visible downgrade for the
site's hero diagrams.

**Withdrawn:** replacement of the nine.
**Queued instead:** a pilot on a **new** utility diagram (the test-sequencing decision tree is the
best first candidate): author `.mmd` → render → substitute the site colour tokens → run
`measure_figures.py` → gates.

## F7 — The source count disagrees with itself: 129 rows, 130 claimed

**correction | medium | `materials/cigarette-butts/sources/INDEX.md`**

Found while implementing this pass, not by the audit. The canonical table had **129** data rows, but
`INDEX.md`'s own header, `AGENTS.md`, `STATE.md` and the sources page all said 130, and the front
card said 129.

Cause: `infonet-2025-tchaomegot-200lh` was shelved in session 29 with a folder and a `SOURCE.md` but
never got its INDEX row — and `build.py` builds the sources page from
`sorted(set(INDEX ids) | local dirs)`, so the page counted the folder anyway ("130 documents") while
the front card, which counts INDEX rows only, printed 129. The union silently absorbed the gap
instead of exposing it.

**Proposed fix:** add the missing row (snippet-verified form, like the other verified-only rows), so
INDEX is 130 rows and every count agrees. Applied in session 38.

## F8 — M-08's lead sentence is broader than the corpus's own qualification

**challenge | low | `materials/cigarette-butts/methods/M-08-rmit-brick.md` line 16**

The lead opens "The only route here that has passed safety testing". Later on the same page the
corpus qualifies that heavily — lab-scale bricks only, the metals gate conditionally passed for
fired bricks, plant-scale firing emissions unmeasured, local re-verification queued as test-first
item 3. Read at the top of the page with the banner 3,200 px away (F3), the sentence does more work
than the evidence does.

**Owner decision (recorded, not a change):** the sentence is source-supported — M-08 is the only
route with published leaching and PAH assays that pass — so the wording **stays**. The fix is F3's
placement, plus the decision table stating the qualification in its own column. Recorded here so the
next reviewer does not re-open it as an oversight.

---

## What the pass confirmed as sound

- Link integrity: 125 unique internal links crawled from six seed pages, zero broken.
- The five pages not in the first sweep (playbook, site design, glossary, sources, inventions) are
  structurally clean: no horizontal overflow, navigation present, no figure defects.
- Evidence labels, the four definitions and the metals stop-condition render correctly wherever
  sampled; no bare label tokens were seen in the built site.
- Two content-level notes only: the sources index is one long table with a filter box (acceptable —
  the filter is the navigation), and the inventions index is a short list page.
