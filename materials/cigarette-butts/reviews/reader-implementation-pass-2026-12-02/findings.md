# Reader-implementation pass (2026-12-02) - findings and record

**Who:** external reviewer (second AI), implementing the reader pass specified in
reviews/reader-facing-pass-2026-12-01/ and closing the defects listed in
site-review-2026-12-02.md and site-review-2026-12-02-addendum.md.
**Base:** site v0.16.1, commit e29d1d1 (session 30). **Result:** site v0.16.2.
**Nature of the pass:** site and builder only. **No research content changed** - no number,
label, citation, safety note or source file was altered, added or removed.

---

## 1. What was implemented (all measured before and after)

| # | Defect (measured) | Fix | Evidence |
|---|---|---|---|
| 1 | The header overflowed on **140/140 pages at 390 px**: the nav was 519 px wide in a 390 px bar and the **Search button sat 115 px past the right edge**, with the scrollbar hidden - so search looked absent on a phone | at 560 px and below the header keeps brand + Materials + Search; Playbook and Site design move to a footer nav line | nav 390/390, button right edge 376 |
| 2 | **ranking.html was the only page of a different width** (1440 px vs 1280 px on 137 pages) and the **only page with no On this page rail**, because a wide score table carried a wide-main class | the wide table scrolls inside its own .tblwrap (sticky header kept); the class and the rail-dropping rule are gone | main width 1280 px, rail present |
| 3 | **140/140 pages had no meta description, no Open Graph/Twitter tags, no favicon** - a pasted link rendered as a bare URL | the builder emits description + og/twitter + a canonical URL, and writes sitemap.xml, robots.txt and assets/icon.svg | all three routes return 200 on the live site |
| 4 | **136/140 page titles had no site or material suffix** | titles are now "Page - Cigarette butts - Recycling Empire" | verified on the live ranking page |
| 5 | The highlight colours were unexplained and the standing label dot had no legend (0 legends found on the page) | a visible key line sits under the lead of every page that uses labels, and the dot gets a ring | live problem.html shows the key |
| 6 | **No tooltip trigger pointed at its definition** - a screen reader got the label name and never its meaning | every evidence highlight carries aria-describedby to a per-page definition block | 29 aria-describedby on M-01, 17 on the ranking |
| 7 | Diagrams were not keyboard-scrollable and did not scale for print | tabindex 0 + role region + a label on the scroller; print scales the SVG to the paper | 10 scrollers, all with the attributes |
| 8 | The footer Codes chip was hardcoded to the cigarette-butt glossary | it resolves to the glossary of the material you are in | site.js |
| 9 | MATERIALS.md still said "Phase 6 / v0.8-migration" | now matches STATE (v0.16.2) | - |

## 2. Diagram repairs

Measured with Chromium getBBox() on all nine diagrams (487 label elements).

- **m04-dry-thermal.svg** - three whole lines ran off the canvas, including the company's own
  "prohibitive operating costs" quote, and three more sat on their box borders. The boxes were
  re-wrapped and resized.
- **m07-three-streams.svg** - the staged-frame box overflowed by 20 px; re-wrapped.
- **one-butt-four-parts.svg** - the orange gate box's eyebrow wrapped to two lines and pushed the
  last line onto the bottom border; the box was grown.
- **m08-brick-gates.svg** - the final sources line ran off the canvas; the viewBox was extended.
- **m06-collection-chain.svg** - a bare ampersand in "VP R&D" is invalid XML, so the browser
  **silently stopped parsing that file**: the last four lines of the diagram, including its whole
  "Where these numbers come from" sources note, had never rendered on the site. Escaped to &amp;;
  the diagram now renders 65 text elements instead of 61.
- **All nine** now carry a desc element and an aria-describedby pointing at it.

## 3. New build gate

tools/site-builder/gates/figure_gate.py with figure_baseline.json (geometry measured with
Chromium getBBox() on the shipped diagrams). It fails the build when a label outgrows its
measured width, when a diagram loses its desc, or when a FIG reference has no file.
**Result: ALL FIGURE GATES PASS.**

## 4. Two regressions from this same pass, caught from the operator's screenshots and fixed in it

Recorded because they were shipped and then repaired, not because they were caught before shipping.

1. **Per-character table headers.** The rule ".content td, .content th { overflow-wrap: anywhere }"
   let a header break inside the word, so the score-table columns collapsed to one character per
   line ("C O S T & E Q U I P M E N T"). "anywhere" also changes min-content sizing, which is why
   the columns were squeezed in the first place. Fixed by scoping the rule to break-word (which
   does not affect min-content sizing). Measured: the Table C header widths went from
   [105, 29, 29, 28, 28, 28, 28, 37, 649] to [133, 89, 90, 65, 82, 95, 64, 56, 287].
2. **The hidden definitions block rendered as visible text.** It used the site's .sr class, which
   was "position: absolute; left: -999px". With long text the box is shrink-to-fit, so its tail
   wrapped back onto the page and printed a full-width line of label definitions across the
   content, over the On this page rail. .sr is now the standard visually-hidden pattern
   (1x1 px, clipped). Measured: the block is now 1x1 px and invisible.

## 5. Build failure, and why the live site was never affected

The first CI run of this pass **failed**: the 404 writer used site_url, a name that exists only
inside write_page() - in main() it is site_base_url - and the favicon was written before the
builder created docs/assets. Both were fixed and the whole build was re-run locally before the
second push. The live site was never touched by the broken build: the workflow's docs-commit step
is skipped when the build step fails, so the served site stayed on the last good tree.

## 6. Verified after the merge, on the live site

- pages scrolling sideways at 390 px: **0 of 140** (was 65)
- the Search button is on-screen at 390 px (x=376; it was 505)
- sitemap.xml, robots.txt and the favicon return 200
- titles carry the material; the label key renders; aria-describedby is present
- the ranking page is 1280 px like every other page and keeps its rail
- the M-06 diagram's sources note renders (65 text elements, was 61)

## 7. Not done in this pass

- **The writing pass itself is still unapplied.** house-style.md, page-rewrites.md and
  reader-glossary.csv (in reviews/reader-facing-pass-2026-12-01/) specify how the page prose should
  read; rewriting 125 pages of evidence-bearing prose is a writing task, not a build task.
- The F-enumeration collision (batch-01 F4/F5 vs glossary F4/F5) is still open - see
  method-family-mapping.md and STATE "Next up".
- Desk hunt (b) re-run stays deferred to 2026-12-16; the old worker decommission stays with
  the operator.
