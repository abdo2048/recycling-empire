# Site design — the unified Recycling Empire site (Phase 6)

This document is the UI/UX contract for the static site that
[`tools/site-builder/build.py`](tools/site-builder/build.py) renders from `materials/` into
`docs/`. It is system-level (shared by every material) and follows the PLAYBOOK rules: plain
markdown stays the source of truth; the builder only presents it.

---

## 1. Design goals

1. **Read first.** The content is long-form, citation-heavy research. The UI exists to make a
   non-expert (the team, a reviewer, a funder) *finish* reading a method page — calm colors,
   one readable measure, no visual noise.
2. **Trust through labeling.** The four evidence labels are the project's identity. They get a
   permanent color system, a legend in the footer, and the claim text itself carries the label
   color as a highlight (hover/focus shows the canonical charter definition).
3. **The stop-condition is never hidden.** The metals gate (Cd/Pb/As/Hg) banner appears on the
   home page, every material dashboard, and the ranking page. It is part of the design, not a
   footnote.
4. **Zero-JavaScript-by-default.** The only JS is the search overlay, the tooltip bubble, the
   wide-table column pinning, and the table-of-contents highlight; every page works without it
   (labels, citations and code tooltips degrade to visible chips / title attributes). No
   frameworks, no build dependencies beyond Python `markdown` + `PyYAML`.
5. **No monospace anywhere.** The user's explicit rule: mono fonts read as "developer tool",
   not research. Code spans, IDs, temperatures and numbers are set in Inter (tabular figures
   where alignment matters).

---

## 2. Typography

| Role | Font | Notes |
| --- | --- | --- |
| Display + headings (H1/H2, card titles, hero) | **Fraunces** (Google Fonts, variable, opsz 9-144) | Serif with warm, editorial character; pairs naturally with Inter; gives the knowledge base a "publication" voice |
| Body, UI, navigation, tables, chips | **Inter** (Google Fonts, 400/500/600/700) | The workhorse; `font-feature-settings: "cv11"` for a readable lowercase l; `"tnum"` (tabular numerals) on tables and metadata |
| Everything else (code, IDs, timestamps) | **Inter** — mono is banned | Code spans get a subtle paper-shade background instead of a font change |

- Load: one `display=swap` stylesheet, weights 400/500/600/700 only (fast).
- Fallbacks: `Inter, system-ui, -apple-system, "Segoe UI", sans-serif` and
  `"Fraunces", Georgia, "Times New Roman", serif`.
- Scale: H1 clamp(1.9rem→2.4rem) in Fraunces 600; H2 1.35rem Fraunces 600; body 1rem/1.7;
  long-form measure max 68ch; table text 0.85-0.9rem.

## 3. The writing system (readability contract)

The prose framework every page follows, so a reader with no or moderate domain expertise can
scan a page before committing to reading it. It is plain-language writing with BLUF ("bottom
line up front"), applied to research pages:

1. **Answer first.** Every section opens with its conclusion — a bolded lead ("**The route in
   one paragraph.** …") or a short lede. Background never comes before the answer.
2. **One idea per paragraph.** At most ~3 sentences; a paragraph carrying two ideas is split,
   and a paragraph longer than ~5 sentences becomes a list or a table.
3. **Parallel facts become bullet lists**, each bullet opened by a **bold lead-in**
   ("**Tar/PAH/semi-polars — polarity-graded extraction.** …"); **sequences become numbered
   lists**; **comparisons become tables** (e.g. INV-01 § 1: registry entries vs. what the
   invention does instead).
4. **Claim, then evidence, in the same block.** The first sentence carries the claim; the
   numbers, source anchors and caveats follow immediately — never a paragraph later.
5. **Labels ride with the claim they qualify.** An evidence tag sits directly after the
   sentence it grades; the builder turns the tag word into a background highlight ON the claim
   text itself (label color = tag color; hover/focus shows the canonical charter definition),
   so the floating label word disappears and the colored sentence carries the meaning. Never
   clustered at the end of a paragraph.
6. **Units and anchors every time.** Every number carries its unit and its source anchor
   ("35.4 g/L measured in dark liquor (M-03)").
7. **One concept, one name.** Terms are used consistently and point to the glossary on first
   use; synonyms are avoided.
8. **Falsifiers are explicit.** Where a claim could be killed, the page names the test that
   would kill it.

The builder enforces the structural half mechanically: lists that directly follow a paragraph
line are re-spaced so they render as lists (`normalize_lists`), generated tables get the
data-table style with bare-number cells centered (`enhance_tables`), evidence tags become
sentence-level highlights (`wrap_evidence`), `[S# p.x]` citations become clickable superscripts
with the source title in a tooltip (`cite_superscripts` + `citation_map`), internal codes
(M-xx / INV-xx / C-xx / P-x, INV-01 streams S1-S5) become dotted-underline links with
explanatory tooltips (`annotate_codes`), and long measures stay capped at 68ch.

## 4. Color system

| Token | Value | Use |
| --- | --- | --- |
| `--paper` | `#FBFAF7` | page background (warm off-white) |
| `--card` | `#FFFFFF` | cards, tables, sidebar |
| `--ink` | `#1F2A24` | body text (deep green-black) |
| `--ink-soft` | `#5C6B62` | secondary text, captions, breadcrumbs |
| `--line` | `#E5E2D9` | hairlines, table borders |
| `--accent` | `#0E7C4A` | links, primary buttons, active nav (recycling green) |
| `--accent-ink` | `#0A5D38` | hover / active states |
| `--gate-bg` / `--gate-line` | `#FDF3E7` / `#E4B85C` | stop-condition banner (calm amber, not alarm red) |

### Evidence labels (the identity colors)

| Label | Color |
| --- | --- |
| `source_supported` | green text `#0E7C4A` |
| `ai_inference` | blue text `#1D5FBF` |
| `ai_proposal` | amber text `#9A5B14` |
| `parameter_not_located` | slate text `#546E7A` |

In body text labels render as **inline colored text with a dashed underline** — not pill
chips — applied automatically by the builder wherever the backticked label token appears.
Hovering (or keyboard-focusing) a label shows a tooltip with the canonical charter wording
for that label; a `title` attribute carries the same text natively. The footer legend uses
the same treatment, so the legend doubles as an explainer. The tinted backgrounds stay in
the system for status badges and the phase strip.

### Status badges

Method status (`draft`, `proposed`, `pending_deep_dive`, `primary-source-read`,
`experimentally-supported-in-source`) render as small bordered badges tinted from neutral to
green as evidence strength rises.

## 5. Information architecture

```
docs/
  index.html                          home: hero + material cards
  materials/cigarette-butts/
    index.html                        material dashboard (start here)
    ranking.html  registry.html  charter.html  glossary.html
    methods/index.html  methods/M-01…M-08.html  methods/cards.html
    inventions/index.html + 3 content pages
    reports/index.html + 2 report pages
    research/index.html + FINDINGS/manifest/transcripts (7 pages) + csv tables (3)
    sources/index.html (81-row table) + sources/<id>.html ×81
    state.html  log.html
    404.html
  assets/style.css  assets/site.js  assets/search-index.json  .nojekyll
```

URLs are stable and derived from file paths — a GitHub page and a site page share their slug,
so cross-links never rot.

## 6. Navigation model (easy navigation)

Three persistent layers + one overlay:

1. **Top bar** (sticky, every page): wordmark "Recycling Empire" → home; links **Materials**,
   **Charter & Playbook**, **About**; search button (`Ctrl/⌘-K`, also plain `/`).
2. **Material sidebar** (left, sticky on all `materials/<slug>/` pages, collapsed to a
   horizontal chip-row under the top bar on mobile):
   *Overview · Ranking · Methods (8) · Registry · Invention · Reports · Sources (81) ·
   Research · Charter · Glossary · State & log* — the full map is always one click away.
3. **"On this page"** (right rail on wide screens, only on long pages): H2-level TOC from the
   markdown, with scroll-spy highlighting; collapses under the content on narrow screens.
4. **Search overlay**: client-side, index prebuilt at generation time (`search-index.json`,
   page titles + headings + text, sources included). Scores title > heading > body; results
   grouped by section; Esc closes; fully keyboard-navigable.

Every page also carries: **breadcrumbs** (Home › Cigarette butts › Methods › M-01), and
**prev/next pagers** inside sequential groups (methods in registry order, sources alphabetical).

## 7. The reading journey (designed path)

One path, ten stops — READING_PATH in tools/site-builder/build.py is the single source of
truth (session 28; owner decision: no audience split). It drives the dashboard's numbered
"Where should I start?" list, the sidebar's Reader path block, and a docs-style prev/next
pager ("Reading path i of 10") on the nine non-dashboard stops:

1. **Start here** (dashboard) — what this project is and how to read it.
2. **The problem in five paragraphs** — what a butt is made of; why scale matters.
3. **Health & exposure** — smoke residues, and what nobody has measured.
4. **The metals gate** — why every route stops at the same wall.
5. **The ICP-MS plan** — the one measurement that would lift the gate.
6. **Ranking — the verdict** — all 36 items scored; opens with the test-first list.
7. **The eight action plans** — executable protocols, every estimate labeled.
8. **The invented route (INV-01)** — assembled to weigh every stream; nothing run yet.
9. **Final reports** — what the desk study established; where the evidence stops.
10. **Glossary** — every hard word, plainly defined (reference stop).

The stop you are on is never a link (session 30): the dashboard renders its own stop as bold
text plus a "you are here" chip, the sidebar marks the current page with aria-current="page",
and the pager never points back at the page carrying it. Each list item states in one line
what it answers, so the reader can enter anywhere without losing the thread.

## 8. Page templates

- **Home**: hero (one sentence + two buttons: *Browse materials*, *Read the playbook*), material
  cards (name, one-line blurb, version/phase badge, counts), footer legend.
- **Material dashboard**: identity card (name, version, status, site URL, priority methods),
  stop-condition banner, "Start here" journey cards, shelf counters (sources / methods /
  inventions / cards), ranking snapshot (top 3 rows of Table A), test-first preview,
  phase-progress strip, migration note link.
- **Method page**: spec-sheet grid rendered from the fenced metadata block (id, name, family,
  status, version, sources), body with H2 sections + right-rail TOC, prev/next among methods,
  evidence labels inline (colored text + tooltip), archive links rewritten automatically.
- **Ranking page**: the three tables verbatim with the data-table style (borders, zebra rows,
  tinted header, tabular numerals, centered score columns); the 8+-column score tables get a
  960px minimum width, scroll horizontally inside a rounded frame with the identity column
  pinned and a guaranteed 250px note column; gates explained above the tables; test-first
  list as numbered cards.
- **Sources index**: 81-row table (id, figures, original → archive, AI text → archive raw,
  detail page) with a filter box and type-filter chips, client-side only.
- **Source detail**: SOURCE.md content (or, for the 49 sources without SOURCE.md, an honest
  auto-stub: id, figures count, links to the archive folder and text.md) + callout
  "Full document lives in the butt-lab archive".
- **Reports / research / charter / glossary / state / log**: plain article template with TOC.

## 9. Components inventory

cards (material, journey, stat), evidence highlights (claim text with the label's background
color + hover tooltip; bare chips only in the footer legend), code refs (dotted underline,
tooltip, click-through for M-xx / INV-xx / C-xx / P-x), citation superscripts (numbered,
clickable, source title + page in the tooltip), badges (status), banners (stop-condition),
spec-sheet grid, data tables (bordered frame, zebra, tinted header; header row sticky while
the wrapper scrolls vertically; identity columns pinned with solid backgrounds while it
scrolls horizontally), callouts (archive links, caveat notes), breadcrumbs, TOC rail (fixed
210px track), pagers, search overlay, single clamped tooltip bubble, footer legend, 404 page
with the material map. Layout variants picked at build time: 3-column (side + content + toc),
no-toc, side-rail, single — a rail is always a fixed-width track, never a flex-sized column
that can eat the content width.

## 10. Accessibility & responsiveness

- WCAG AA contrast on every token pair (paper/ink 13.9:1; label and badge colors ≥ 4.5:1).
- Keyboard: visible focus rings (2px accent offset), search fully operable, skip-to-content link;
  highlights, code refs and citation superscripts are tabbable and show the tooltip on focus.
- Breakpoints: ≥1200px full three-column; 800-1200px two-column (TOC hides); <800px single
  column (sidebar → horizontal chips; tables scroll with sticky header + pinned identity
  columns; the second pinned column drops below 700px to keep room to scroll).
- `prefers-reduced-motion` disables all transitions; no animation elsewhere.
- Semantic HTML throughout (`nav`, `main`, `article`, `aside`); one H1 per page; descriptive
  link text (never "here").

## 11. Performance

Single CSS file (~15 KB), single JS file (~8 KB), fonts via Google Fonts with `display=swap`
and system fallbacks, search index ≤ 500 KB, no framework, no images required for pages (the
archive holds the figures). Every page renders instantly from the CDN.

## 12a. Review round 2 (2026-11-28, v0.8.2) — feedback fixes

Operator feedback after the first review round, all fixed at builder level (no research content
changed): (1) wide-table pinned column showed the content behind it while scrolling
horizontally — pinned cells now carry solid backgrounds and the wrapper scrolls vertically too
with the header row pinned; the second (identity) column joins the pin via JS measurement
below 700px viewport width it drops; (2) playbook / site-design pages: the TOC rail was
auto-placed into the flex-sized column and swallowed the page — layout is now chosen per page
(fixed 210px rail tracks); (3) literal `**` markdown leaked into the dashboard "Test first"
panel — builder snippets render inline markdown (`inline_md`); (4) tags: the label word is no
longer shown next to the sentence — the sentence itself is highlighted in the label's color
and the label lives in the tooltip (colon form `parameter_not_located: what to measure`
highlights the description); (5) `[S1 p.6]`-style citations became clickable superscript
numbers with the source title + page in the tooltip (map built from each page's own Sources
section, metadata `sources:` list as fallback); (6) internal codes became hoverable/clickable
refs with "what this code means" tooltips; (7) root pages no longer render their title twice;
(8) the CSS pseudo-element tooltip was replaced by one JS-positioned bubble clamped to the
viewport (same dark style), also shown on focus and touch.

## 12b. Review round 3 (2026-11-28, v0.8.3) — reading pass

Second feedback round, focused on how the site reads (no research content changed; every fix landed at
builder or markdown-source level so CI rebuilds keep it): (1) the JS tooltip bubble now opens **below** the
hovered target by default and flips above only when the viewport bottom would clip it — and the arrow sits
on the side that actually points at the target (round 2 had it inverted); (2) 67 tooltips carried a doubled
code (`"INV-01 — INV-01 — …"`) — fixed in the codemap (a name already leading with its code is not prefixed
again); (3) dense enumerating paragraphs restructured in the sources — the ranking's "What was scored" is a
list, and Test-first items carry real nested Ties / Expected measurement / Decision rule bullets; (4) the
builder consumes every document's own leading H1 (material pages included, not just root pages) — identical
titles are dropped with the anchor id preserved, informative ones become a muted `.doc-sub` subtitle, and
source detail pages take the readable title from the document itself; (5) the Belmont capture's raw
"[S21]" names its source list explicitly instead of showing an unresolvable number; (6) the Glossary gained
"Codes on this site (quick reference)" — the numbering systems M-xx / INV-xx / C-xx / P-x / S1–S5 streams /
F0–F6 families / source slugs / superscript source numbers — and every page footer links to it via a codes
chip, while the stale batch-02 gap-code table is marked as archive numbering; (7) the four arena transcripts'
one unrendered `**bold**` marker closed in the markdown; (8) the home page title no longer doubles the brand.

## 12c. Reader-implementation pass (2026-12-02, v0.16.2)

- **Every page identifies itself.** The title reads "Page - Material - Recycling Empire"; the head
  carries a description, Open Graph and Twitter tags and a canonical URL, and the build writes
  sitemap.xml, robots.txt and assets/icon.svg.
- **The layout is uniform.** A wide table scrolls inside its own .tblwrap; it never changes the
  page grid, so every page is the same width and every page keeps its rail.
- **The highlight colours are explained where they are used.** A key line under the lead says what
  green, blue, amber and grey mean, and that a blue dot marks a paragraph as the project's own
  reasoning. The footer legend stays as the system reference.
- **Every label has a definition for a screen reader.** Highlights carry aria-describedby pointing
  at a visually-hidden block holding the charter definitions. Visually hidden means the standard
  1x1 px clipped pattern - an off-screen offset alone lets long text wrap back into view.
- **Long words break; table headers do not.** Prose wraps with overflow-wrap: break-word;
  "anywhere" is never used on table cells, because it also changes min-content sizing and lets a
  heading collapse to one character per line.
- **Diagrams are gated.** tools/site-builder/gates/figure_gate.py fails the build when a label
  outgrows its measured width, when a diagram loses its desc, or when a FIG reference dangles.

## 12d. The agent layer (2026-12-02, v0.16.3)

The site is read by three audiences: a person, a search engine, and an AI agent. The third one
had no entry point, so it had to crawl the navigation - which is exactly the part a reader needs
least.

- **`/llms.txt` is published.** The builder composes it from the repository-level `llms.txt`
  (the site index: the materials, the method, the machine-readable URLs) followed by each
  material's own `llms.txt` (the reading path, the verdict, the eight method pages, the
  reference pages). `{{SITE_URL}}` is replaced with the live base URL, so the file never
  hard-codes a stale host. Adding a material adds its map and changes nothing else.
- **The file is a map, not a summary.** It links to pages; it does not restate their claims. A
  label or a number that lives in a page is not copied into the map, so the map cannot drift away
  from the corpus.
- **Every material needs a map.** `tools/session_check.py` fails when a material folder has a
  `material.yaml` but no `llms.txt`.
- **The map points at the authority for the rules.** The evidence labels and the stop-conditions
  are defined in each material's charter; the map links to it rather than repeating it.

## 12e. Decision-first dashboard (2026-12-05, v0.20.0)

The dashboard answered "what is this material" before "which route do we try first": the
one-butt diagram (a 1500 x 2592.89 viewBox, the tallest figure on the site) sat between the
reading path and the ranking snapshot, so the top three routes began about 3,400 px down the page
and the three first tests about 3,800 px. That was a priority inversion, not a layout bug, and the
fix is order.

- **The dashboard order is fixed:** stop-condition banner, last-reviewed status, reading path,
  **ranking snapshot**, **test first**, shelf stats, the one-butt diagram, collapsed project
  record. A reader meets the decision content before the longest figure.
- **A snapshot row links to its route.** Each row's name links to that method's own page
  (`methods/M-08-...html`), never to the methods index. The page comes from the same page map the
  method cards read, so the two cannot drift apart.
- **The safety banner precedes the diagram.** `add_safety_banner()` inserts the "Not a home
  experiment" banner at the first of {first figure, first `<h2>`} - between the lead paragraph and
  the figure - instead of after the summary card. This revises round-2's R11 placement; the intent
  R11 served, framing before the procedure, is strictly better met.
- **The ranking opens with a decision table.** Four columns (route / what it takes to try /
  metals-gate status / verdict) precede the scored Table A. No new claim and no new number: every
  cell is wording already on that route's own page, and Tables A-C, the rubrics and the test-first
  list are unchanged. The scored table stays as the audit trail inside its `.tblwrap` - the
  vertical cap stays because the sticky header is why it exists.
- **A figure's scroll region keeps its contract.** `.figscroll` with `min-width: 1200px` is still
  the policy (HOUSE-STYLE § 9): the diagram's type must not fall below the prose around it. The
  open item was *affordance* - a visible hint that the region scrolls - not the medium; it shipped
  in § 12f.

Source: `materials/cigarette-butts/reviews/design-pass-2026-12-04/`.

## 12f. Figure scroll affordance (2026-12-06, v0.21.0)

The last open item from the 2026-12-04 design pass. A diagram is drawn on a 1500-unit viewBox and
rendered 1200 px wide, so the column shows only part of it - 728 px at a 1440 px viewport, 333 px
on a 390 px phone. The region already scrolled, was keyboard focusable and carried an aria-label;
nothing *visible* said so, and a reader could scroll past a figure believing they had seen it.

- **The frame says it scrolls.** `figure.figwrap::before` prints a standing "Scroll sideways to
  see the whole diagram →" line above the diagram. It is true at every width on the site, because
  no content column is 1200 px wide.
- **The scrollbar does not hide itself.** `scrollbar-width: thin` plus `scrollbar-color`, with the
  `::-webkit-scrollbar` rules for Chromium and Safari, so the thumb shows the position in the
  figure instead of appearing only after the first swipe (where the platform hides overlay
  scrollbars).
- **No fade edge.** A gradient at the right edge would keep showing "more to the right" after the
  reader has reached the end - a cue that lies. The hint and the scrollbar are both the scroller's
  own state, so neither can.
- **No SVG is touched.** This is page CSS only: the figure gate, the frozen baseline and
  `measure_figures.py` are unaffected, and no diagram needs re-measuring.
- **Print still scales the figure to the paper.** The hint is `display: none` under `@media print`
  and the 1200 px minimum is dropped there, as before.
- **Mobile, measured.** Seven page types (dashboard, ranking, an M-08 plan page, sources, glossary,
  playbook, state) at 390 px and 360 px in Chromium: no page scrolls sideways, the header keeps its
  Search control on screen, the mobile nav chips measure 34 px tall, and the ranking decision table
  scrolls inside its own `.tblwrap` (498 px of table in a 375 px column) like the scored tables.

## 12g. No link to the page you are on (2026-12-06, v0.21.1)

The last cosmetic residue of the session-30 you-are-here pass, closed after a census found it wider
than recorded (46 fragment-less self-anchors across the 140 built pages).

- **A code that lives on this page is not a link.** `annotate_codes` used to link a code to its own
  page even from that page (INV-01, the summary cards, batch-02, M-06). It now emits the same
  dotted, tooltip-carrying `<span class="cref" tabindex="0">` the INV-01 output streams already
  used: the definition stays one hover away, the pointless jump goes.
- **The chrome never links to itself.** The brand, the Playbook and Site design entries and their
  footer twins render as `<span class="navself" aria-current="page">` on their own page - the same
  treatment session 30 gave the sidebar's current entry. The current entry keeps its weight and
  loses only the link affordance, and the ≤560 px rule that hides the Playbook/Site design entries
  hides the span too, so the header still fits a 390 px phone with Search on screen.
- **Measured.** Self-anchor census over the built site: 46 before (39 code chips, 7 chrome links),
  **0 after**; no page gained horizontal overflow at 390 px or 1440 px and the top bar does not
  overflow at either width.

## 12h. The ranking diagram (2026-12-06, v0.22.0)

The queued figure - "why the top three stop at the same wall" - shipped, and it earned its place:
the ranking's headline is a *shape* (three routes converging on one unmeasured thing), which prose
states and a diagram shows in one look.

- **It adds no claim and no number.** Every figure on it is already on the page: Table A's totals
  (27, 26, 25, 19, 18, 17, 15, 14, 11), M-08's 30.8 MPa at 1 wt%, the leaching band pH 2.5-9.2, the
  16-EPA PAH screen, and the charter's stop-condition. Its sources line names exactly those, and
  the six lower chips repeat Table A's own one-line reasons (active FR patent, furnace-lab class,
  integration untested, operator abandoned, trade secret, pressure plant).
- **It is measured like the other nine.** 1500-unit viewBox, 21-unit body text, the site tokens, a
  LEGEND row, `<title>`/`<desc>` with aria wiring; `measure_figures.py` reports no label outside
  its box, none within 6 units of a connector, none off the canvas, and `figure_gate.py` passes
  against the baseline entry it wrote (one entry added; no other diagram's entry changed).
- **Placement:** above "What was scored", after the lead - the lead states the conclusion, the
  diagram shows it, and the tables below carry the audit trail.

## 12i. Source figures, and the Mermaid verdict (2026-12-06, v0.22.1)

Two firsts this session: the site carries a **reproduced** image from a published paper, and a
diagram generator was tested and **rejected** on evidence.

- **A reproduced raster is not a drawn figure.** The ten diagrams are ours; an image from a paper
  is someone else's expression and travels with its licence. Reproduced images live in
  `materials/<slug>/figures/source/`, the build copies them to `assets/source/<slug>/`, and they
  are placed with a raw `<figure class="figsrc">` block whose caption states the citation, the
  licence and "not adapted". They are never measured against the figure baseline: that gate is
  SVG-only, and "no label outside its box" means nothing for a photograph.
- **Only licensed sources are reproduced.** M-02 (MDPI, CC BY 4.0) was the one paper on the shelf
  whose licence allowed it at the time; M-08 (thesis) and M-03 (Elsevier) were not reproduced. The
  audit that decided it: `materials/cigarette-butts/reviews/pdf-source-visuals-2026-12-06/audit.md`.
  Since session 43 that audit also records the owner's stated rights basis (internal use) - see
  § 12j. Reproduction still needs the file in `figures/source/`, and no PDF is in this repository.
- **Mermaid is not adopted.** The pilot (`tools/figures-pilot/mermaid-2026-12-06/`) found: default
  labels are `foreignObject` and invisible to the gate; `htmlLabels:false` breaks multi-line labels
  out of their boxes; the measuring tool crashes on its `<text>` geometry; its colours sit in an
  embedded stylesheet the token pass cannot fully reach (three non-token colours survive); and it
  ships no `<title>`/`<desc>`. Sketching only - readers never see Mermaid output.
- **The one build addition** is a copy step (`figures/source/` -> `assets/source/<slug>/`) and an
  `<img src>` rewrite to the page's own depth; markdown image paths are written docs-relative.

## 12j. Redrawn result charts (2026-12-06, v0.23.0)

The audit allows three ways to put a source's figure on a page: reproduce it, **redraw it from its
reported values**, or cite it with no visual. The first needs the file and a rights basis; the second
needs neither, because the *facts* in a figure are not protected - the expression is. Session 43 used
the second route for the two sources whose figures could not be reproduced.

- **`m08-dose-results.svg`** (M-08 § 1): compressive strength at 0 / 1 / 2 wt% against the 5-10 MPa
  load-bearing minimum, the three measured deltas at 1 wt%, and the two safety gates. Every number is
  on the page already. The dashed band is drawn as a standard and labelled "a limit, not a result".
- **`m03-liquor-ladder.svg`** (M-03 § 1): the COD ladder at each treatment step, the reuse loop, and
  the gate that stays shut (the pulp's metals). The reuse card says "declared", because the source's
  no-effluent outcome is the paper's own claim, not a measurement.
- **Chart rules, not flow rules.** These are the first diagrams on the site that are not process
  flows: no connectors (so no clearance distances to keep), `<line>` for the axis and the limit band
  rather than `<path>`, bars as `<rect>` with their value labels outside the bar. The gate applies
  unchanged - every label inside a box it belongs to, every box frozen in the baseline - and both
  were measured with `measure_figures.py` before shipping: 2 new entries, the ten existing entries
  untouched.
- **The caption form is fixed:** "Redrawn by this project from the values reported in <citation> -
  not the published figure", plus the values used, in the diagram's sources line. A redraw is never
  captioned as adapted, and never as reproduced.

## 12. Build & deploy

```
python3 tools/site-builder/build.py        # renders materials/ → docs/ (deterministic; safe to re-run)
```

- **GitHub Pages (chosen default)**: Settings → Pages → Source: *Deploy from a branch*, branch
  `main`, folder `/docs`. Site: `https://abdo2048.github.io/recycling-empire/`.
- **Cloudflare Pages (equivalent alternative)**: connect the repo, build command none, output
  dir `docs`. Private access later: Cloudflare Access in front of the domain (PLAYBOOK Phase 6).
- After the build, commit both `materials/` (source of truth) and `docs/` (rendered output);
  MATERIALS.md and the material's `material.yaml` hold the live URL.
