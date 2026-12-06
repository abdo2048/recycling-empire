# Mermaid pilot — 2026-12-06 (session 42)

**Question.** Can Mermaid render a *utility* diagram — the ranking's test-sequencing tree — to the
house figure contract (measured, token-coloured, accessible), so it can share a page with the
hand-drawn process diagrams?

**Answer: no — not without changing the measuring tool, and that is the trade the pilot must not
make.** Nothing generated here is shipped on the site. The test-first list stays prose and the ten
figures stay hand-authored.

## What was tried

- Mermaid 11 (ESM from jsDelivr) in the site's own browser, `theme: 'base'` with the site tokens
  passed as `themeVariables` (paper `#FBFAF7`, card `#FFFFFF`, ink `#1F2A24`, ink-soft `#5C6B62`,
  line `#E5E2D9`, amber `#FDF3E7`, `fontFamily: Inter`).
- The diagram is the ranking's three ordered tests and their decision branches; its wording is the
  page's own decision rules. Source: `test-sequence.mmd`.
- Two outputs are kept, because the two label modes fail differently:
  - `test-sequence.mermaid.svg` — default (`htmlLabels: true`);
  - `test-sequence.postprocessed.svg` — `htmlLabels: false`, empty `<text>` stripped,
    `<title>`/`<desc>`/`aria-describedby` added, `width`/`max-width` removed.

## Findings, each one measured

1. **The default output cannot be gated.** With `htmlLabels: true` all ten node labels are
   `<foreignObject>` HTML. `measure_figures.py` reads `<text>` only, so the diagram gets no
   baseline and the gate reports "no baseline - measure it with measure_figures.py".
2. **`htmlLabels: false` breaks the labels it makes measurable.** Node text stops wrapping: a
   `<br/>` in a label renders as glued text, and the first label's lines sit *above and outside*
   their own box. Diamond decision nodes are too narrow for their text. This is visible in the
   pilot render, and it is the failure the figure gate exists to prevent.
3. **The measuring tool crashes on the output.** `ZeroDivisionError` at
   `measure_figures.py:152` (`overlap(t, r) / area`) on zero-area `<text>` elements — still true
   after the sixteen empty `<text>` nodes were stripped. Shipping Mermaid output would mean editing
   the tool that guards the other ten diagrams.
4. **Token substitution is partial.** Mermaid keeps its colours in an embedded 4.3 kB `<style>`, not
   in attributes. After the theme variables, three non-token colours survive (`#000000`, `#020c18`,
   `#040508`) along with 12 px and 18 px type, against the drawn figures' 21-unit body scale and six
   token colours.
5. **Accessibility has to be patched by hand.** No `<title>`/`<desc>`; `role="graphics-document
   document"` (two role tokens in one attribute) and `aria-roledescription="flowchart-v2"`.
6. **Box bookkeeping.** 36 `<rect>` elements for ten nodes (edge-label and cluster backgrounds); a
   baseline would freeze 36 boxes the author never drew.

## What would change the verdict

A converter that (a) renders with `htmlLabels: true` and converts each `<foreignObject>` to a
`<text>` with the same geometry, (b) folds the embedded `<style>` into token attributes, (c) writes
`<title>`/`<desc>` plus the aria wiring, and (d) drops the extra rects. At that point the converter
costs more than drawing the diagram by hand — the ten shipped figures were authored faster than this
pilot.

## Where Mermaid still earns its place

Sketching a sequence while drafting prose. `test-sequence.mmd` is kept for that; no Mermaid output is
served to readers.

## Reproducing

Serve the site root and open a page that imports the ESM build, renders
`test-sequence.mmd` with the `themeVariables` above, and POSTs the resulting SVG somewhere local;
then point the measuring tool at it:

    python3 tools/site-builder/gates/measure_figures.py --figures <dir> --baseline <tmp>.json
