# Accepted — design pass — owner arbitration, 2026-12-05

Version: v0.19.0 → **v0.20.0** (site change; no claim, number or label changed).

The owner arbitrated the eight findings in one pass. Accepted items merged in session 38; deferred
items are queued in `STATE.md`; two of the reviewer's own recommendations were withdrawn by the
reviewer's evidence and are recorded as corrections so no later session re-implements them by
accident.

| # | Finding | Decision | What landed |
|---|---|---|---|
| F1 | Decision content buried under the tallest figure | **accepted** | Dashboard order is reading path → ranking snapshot → test first → shelf stats → one-butt figure (`build.py` dashboard body) |
| F2 | Snapshot rows link to the methods index | **accepted** | Each row links to its own `methods/M-0x-…html`, from the same page map the cards use |
| F3 | Safety banner lands after lead + figure + summary card | **accepted — supersedes round-2 R11's placement** | `add_safety_banner()` inserts at the first of {first figure, first `<h2>`}; banner now precedes the diagram on all eight M-pages and INV-01 |
| F4 | Ranking table needs two-axis scrolling | **accepted in part** | A four-column decision table (route · what it takes to try · metals-gate status · verdict) sits above Table A; the scored table and its `max-height` cap are unchanged |
| F5 | "All nine figures are clipped" | **accepted as a correction — not as a defect** | No figure touched. The `.figscroll` region with `min-width: 1200px` is HOUSE-STYLE § 9 policy; recorded as affordance, not clipping |
| F6 | Mermaid as the diagram medium | **accepted as a correction — replacement withdrawn** | The nine stay authored SVG; a Mermaid pilot is queued for a NEW utility diagram only |
| F7 | 129 rows vs 130 claimed | **accepted** | `infonet-2025-tchaomegot-200lh` row added; INDEX is 130 rows and the counts agree |
| F8 | M-08's lead sentence is broader than its qualification | **no change — owner decision** | Wording stays (source-supported: the only published leaching + PAH pass). The qualification is carried by F3's placement and by the decision table's metals-gate column |

## Deferred (queued in STATE.md)

1. **Figure scroll affordance** — a visible hint/fade on the nine `.figscroll` regions. CSS only: no
   SVG edit, so `figure_gate.py` and the baseline are untouched and no re-measure is needed.
2. **Mermaid utility-diagram pilot** — a new test-sequencing diagram: `.mmd` → render → site-token
   colour substitution → `measure_figures.py` → gates.
3. **Permission-checked PDF source visuals** for M-08, M-03 and M-02, with adapted-versus-reproduced
   captions.

## Why F3 overrules R11 (the arbitration itself)

Round-2's R11 required safety framing before the procedure and implemented it as "immediately after
the summary-card section". That rule was written before the plans carried full-height diagrams after
their lead: on M-08 the summary card is now preceded by a 2,592-unit figure, so "before the
procedure" had become "3,200 px down the page". Moving the banner to the first of {figure, `<h2>`}
serves R11's intent more strictly than R11's own wording did. No claim text moved; only the banner's
position.

## Note on the figure gate

No SVG was edited in this session, so `figure_baseline.json` was not re-measured and remains valid.
Any future figure edit still owes `measure_figures.py` plus a committed baseline (AGENTS.md: a
diagram is measured, not eyeballed).
