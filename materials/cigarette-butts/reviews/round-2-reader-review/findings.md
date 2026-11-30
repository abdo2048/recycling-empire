# Reader-side review — Recycling Empire / cigarette butts

**Audience under review:** (a) medical students and other science-literate non-specialists, (b) general readers curious about cigarette waste.
**Site reviewed:** `https://abdo2048.github.io/recycling-empire/` — **live v0.9.0**, corpus at commit `7a285a2` (2026-11-30 18:55Z), 125 sources, 30 registry entries, 8 action plans, 1 invention.
**Date:** 2026-11-30. **Type:** read-only review; nothing was edited, no file pushed.
**Method:** walked the live site end-to-end (home → material dashboard → ranking → action plan → invention → final reports → glossary → sources) at 1440 px and 390 px in headless Chromium; extracted and measured every reader-facing page (Flesch reading ease, sentence length, jargon-type counts); exercised the search overlay with 14 reader-style queries; checked heading outlines, focus order, skip link and console errors.

> Note on scope: this is a **reader-comprehension** review, separate from the round-1 adversarial source review (already arbitrated and merged). Nothing here re-litigates the evidence. Two things changed since that round: the site is now v0.9.0 (not v0.8.1), and the round-1 findings have been merged — the stale `material.yaml` version label is fixed. This review therefore assesses **v0.9.0 as it stands**.

---

## A. What already works — protect these

1. **The dashboard's "Start here" path** with read-depth labels, plus a compact "Ranking snapshot" table (`# / Route / Total / Why`) that is the single most legible artefact on the site. A lay reader can get the verdict in one screen.
2. **"How to read this ranking"** on the ranking page — the best reader-oriented prose in the corpus: *"The top three win for the same reason — and are blocked at the same place… All three hit the SAME wall."* It is exactly what a non-specialist needs and it is currently buried under a 9-column table.
3. **Glossary → "What the project is" and "The seven method families"** (F0–F6, one plain line each). This is the best orientation writing in the corpus and the closest thing the site has to a lay-reader page.
4. **Footer legend on every page** — the four evidence words plus *"Desk research only — no physical trials, no clean/safe/validated claims. Stop-conditions bind all product-facing work."*
5. **Semantic structure**: clean `h1 → h2 → h3` outlines on every page checked, a working skip link, no console errors, and no broken assets.

---

## B. Findings

**R1 · The home page describes the project, not the subject — and it is 87 words long.** — *blocker · high* · audience: general readers
`/` — measured: 87 words, 3 sentences, Flesch **32.5**, 2 of 3 sentences over 35 words.
The only substantive sentence a reader meets is *"125 sourced documents, 30 registered methods, 8 action plans, 1 invented route(s) — under the Gap-fill labeling system and the metals stop-condition (Cd/Pb/As/Hg)."* That is a count of artefacts in three unexplained systems. Nothing states what a cigarette butt is made of, why the scale matters (the corpus's own figures: ~4.5 trillion butts littered a year per the Surfrider partner FAQ; ~5.5 trillion cigarettes produced annually per the JAAP paper), what this study found, or who it is for.
*Fix:* give the home page and the material card a 60–80 word plain-language standfirst — what a butt contains (cellulose-acetate filter + paper + tobacco + ash), why it matters (no biodegradation → persistent plastic; nicotine + Cd/Pb/As/Hg), what this desk study established (which routes are real, which are blocked, and why), and who the site is for. Keep the counts as secondary metadata, not as the headline.

**R2 · Developer metadata is the first content on every page, and it fills the first phone screen.** — *friction · high* · audience: both
Live pages: `/materials/cigarette-butts/`, `/ranking.html`, `/methods/M-01-mego-wash.html` — mobile screenshots (`shots/mobile-ranking-top.png`, `shots/mobile-m01-top.png`).
On mobile, the ranking page opens with a five-row block (`file: ranking.md`, `version v0.1`, `date 2026-11-26 (session 10, Phase 5)`, `status: draft — Phase 5 output; Phase 7 review rounds may revise`, `basis: shelf state after session 9…`) before a single word of content; M-01 opens with `id / name / family / priority / status / version / sources`, where `name` repeats the H1 verbatim. On desktop the dashboard's lead block is `VERSION v0.9.0`, `PHASE: 6 complete + Phase 7 round 1 COMPLETE — full return arbitrated AND merged (site v0.9.0; desk hunt b Wayback re-run >=2026-12-16 pending)`, `UPDATED 2026-11-30 (session 21)`, `STATUS: active`, followed by `Priority methods: M-01-mego-wash, M-02-defenzo-solvent, …` as raw slugs.
*Fix:* move the file-metadata block **below** the summary card, or into a collapsed "document metadata" disclosure; in the dashboard tiles replace project-process text ("Phase 7 round 1 COMPLETE — full return arbitrated AND merged") with reader-relevant state ("Last reviewed 30 Nov 2026; 3 rounds of adversarial review"), and render priority-method slugs as method names.

**R3 · Two contradictory status signals sit on adjacent pages.** — *clarity · high* · audience: both
`/materials/cigarette-butts/` (dashboard) vs `/materials/cigarette-butts/ranking.html`.
The dashboard says *"Phase 7 round 1 COMPLETE — full return arbitrated AND merged"*; the ranking page — the site's main verdict — says *"status: draft — Phase 5 output; Phase 7 review rounds may revise"*, while its body already carries the merged round-1 corrections (e.g. *"the registry now holds 30 entries; the 8 later cards are unscored — review F15c"*). A reader concludes the numbers are provisional; the corpus's own process says they were arbitrated.
*Fix:* one status string, derived from `STATE.md` / `accepted.md` at build time, and stamped on every page (with the page's own document version kept separately and labelled as such).

**R4 · The read-depth labels are inverted against measured difficulty.** — *clarity · high* · audience: general readers
Dashboard "Start here" vs measured Flesch (lower = harder):

| Card as labelled | Page | Flesch | Avg. sentence |
|---|---|---|---|
| "Final reports — **deep read**" | `reports/batch-01-synthesis.html` | **−13.1** | 28.2 w |
| "Final reports — deep read" | `reports/validation-and-open-questions.html` | **−12.3** | 29.3 w |
| "Ranking — the verdict — **short read**" | `ranking.html` | **13.5** | 30.0 w |
| (unlabelled) | material dashboard | **−7.9** | **61.0 w** |
| (unlabelled) | `methods/M-01-mego-wash.html` | 25.2 | 26.8 w |

The two hardest pages in the corpus are sold as the deep read; the page the dashboard calls a short read opens with a 9-column scoring table; the dashboard itself averages 61 words per sentence. A general reader who takes the "short read" advice gets a score table; one who takes the "deep read" advice gets graduate-level prose.
*Fix:* relabel by measured level and, more usefully, change what "short read" points to (glossary + dashboard snapshot), and give each final report a 100-word plain-language lead (what the desk study established / did not establish).

**R5 · Nothing on the site explains the problem the corpus is about.** — *gap · high* · audience: general readers
Site-wide. The glossary's "What the project is" describes *the research project*, not *cigarette-butt waste*. The topic-level facts (trillions of butts per year; cigarette butts ≈ 20% of US litter per the KAB study; the filter is ~98% plastic fibre and does not biodegrade; tobacco and paper compost while the filter does not; nicotine and heavy metals leach) are reachable only inside method documents and source records.
*Fix:* one plain-language page, "The problem in five paragraphs": what a butt is made of; the scale; what happens to each component; what the toxic load is (with the corpus's own litter-matrix anchors and their limits); why "recycling" is contested (recovery vs. moving a toxic load). Every number carries its existing evidence label.

**R6 · The health dimension is absent as a topic.** — *gap · high* · audience: medical students
Corpus-wide grep (`.md`, 2026-11-30 tree): **"health risk" 0 files, "inhalation" 0, "thyroid" 0**, "occupational" 1, "dermal" 4. Nicotine appears only as a *process hazard* (35.4 g/L in dark liquor, "dermally toxic", routed to S4) and cadmium/lead/mercury only as a *gate to be passed*. For a medical student the site reads as process engineering in which health appears as a constraint, not as a subject: there is no exposure picture (handling butts, dermal nicotine, leaching to water, microplastic ingestion), no statement of what is *not* known, and no link to the clinical literature on tobacco waste.
*Fix:* add "Health and exposure — what is known, what is not" to the material (or to the dashboard as a linked page): exposure routes, the leaching anchors with their matrices, the microplastic picture, the limits of the evidence, and the boundary between "hazard data from litter" and "risk to a person". Keep the charter's stop-condition intact and state that no product-facing claim is made.

**R7 · Search returns shelf records ahead of explanations, and misses terms the corpus is full of.** — *friction · medium* · audience: both
Live search overlay, 14 reader-style queries (`site.js:129 score()` — title/subtitle/excerpt only; `assets/search-index.json`, 125 entries, one per page).
- `"metals"` → 12 hits, **first = "SOURCE — Dobaradaran 2017, metals in Persian Gulf beach butts"** — a shelf metadata record, not the page that explains the metals gate.
- `"how do I recycle butts"` → first = "SOURCE — how butts recycled v3, Canada (resource 17131)", a company poster.
- `"cadmium"` → **0 results**, although Cd is discussed on many pages (the corpus writes "Cd"; the index matches "cadmium" as a literal).
- `"thyroid"`, `"microplastic"` → 0 results.
Search is the first thing a general reader tries; today it returns *bibliography* before *explanation*, and returns nothing for ordinary vocabulary.
*Fix:* index headings and body text per section so a term hit returns a section anchor; add a `kind` weight so explanation pages outrank source records; add synonyms (Cd ⇄ cadmium, CA ⇄ cellulose acetate, ZWB ⇄ Zero Waste Box, butts ⇄ cigarette filters).

**R8 · The "On this page" rail paints over the only readable column of the score table.** — *friction · medium* · audience: both
`/materials/cigarette-butts/ranking.html` at 1440 px (`shots/desktop-ranking-table.png`): Table A's NOTE column is clipped mid-word ("Only…", "Stro…", "Che…") and the right-hand TOC rail overlaps it. NOTE is the human-readable justification — the only part of the table a non-specialist can use.
*Fix:* give `.tbl` a right gutter equal to the rail width, or drop the rail below 1280 px, or (better for readability) split Table A into a scorable table (scores only) and a one-line "Why" list beneath it.

**R9 · On mobile the section navigation is a 14-chip cloud before any content, 4 chips of which are internal.** — *friction · medium* · audience: general readers
`shots/mobile-ranking-top.png`, `shots/mobile-m01-top.png`: five rows of chips (Overview, Ranking, Action plans, Summary cards, Registry, Inventions, Final reports, Sources, Research shelf, Charter, Glossary, **State, Log, Migration note**). A reader cannot tell "Research shelf", "State" and "Log" from the content pages.
*Fix:* on mobile collapse into a "Sections" control with the reader path first (Overview → Ranking → Action plans → Glossary → Final reports) and the rest under "Project internals".

**R10 · First-use vocabulary is unexplained where a reader meets it.** — *clarity · medium* · audience: both
Measured jargon-type counts (script `audit.py`, dictionary of ~50 domain terms): ranking page **30 distinct types in 3,455 words** (deacetylation, clarifloculation, ABLP/TCLP, BMED, pervaporation, traction index, USEtox, anti-solvent, gas CV, …); material dashboard **8 types in 366 words**; glossary ~40 terms defined but not linked from the term itself, so the reader must go looking.
*Fix:* the glossary's F0–F6 table already shows the right trick ("Wash the collected butts in stages (water, optionally ethanol), rinse, dry, mill"). Apply it inline for the ~15 terms that appear on the dashboard and ranking pages, and link each first use to its glossary entry.

**R11 · Safety framing arrives after the procedure.** — *clarity · medium* · audience: general readers, students
M-01 outline: §0 summary card → §1 "What the sources disclose — step by step" (1 kg/min mill, three decontamination tanks, ≤1000 L per 2 h clariflocculation cycle, 100–120 °C oven, optional 314 t press at 350 °C) → §2 Equipment → §3 gap-fill table → **§4 Safety notes**. A reader meets roughly 1,500 words of procedure before the first hazard statement; above the fold the only safety signal is the footer line. The same shape holds on the other M-pages and on INV-01 (whose safety block is §8 of 10).
*Fix:* a three-line "**Not a home experiment**" banner immediately after each summary card — *qualified facility only; a named human actor; product claims blocked until the metals gate passes* — pointing to the full safety section. Keep §4/§8 as-is.

**R12 · The evidence words are defined for reviewers, not readers.** — *clarity · medium* · audience: general readers
Footer/tooltip text: *"ai inference — reasoned from sources; the chain is shown and the claim is falsifiable"*; *"parameter not located — no number exists at the required basis; what to measure is stated instead"*. "Falsifiable" and "the required basis" are themselves jargon, and a reader sees these words on the home page before any claim exists.
*Fix:* one plain sentence per label in the glossary's "Evidence words" section (e.g. *"parameter not located — nobody has published this number; here is what your lab should measure instead"*), and keep the formal definition next to it.

**R13 · The site answers neither audience's actual question.** — *gap · medium* · audience: both
The corpus answers "can a lab do this, and what would it prove?" It does not answer "what should I know about cigarette waste?" (general reader) or "what should I study this week?" (medical student). There is no study path, no per-audience entry, no hour-by-hour route.
*Fix:* two explicit routes on the dashboard, above the existing "Start here":
- **"I'm curious (10 minutes)"** — The problem (R5) → what the desk study established (plain lead on the final reports) → why the top three routes are all blocked at the metals gate ("How to read this ranking") → the seven method families (glossary).
- **"I'm a student team (this week)"** — the test-first list (already written, already ranked by information value) → the three M-plans with the best published evidence → the safety rules → the charter. Each route should be 5 links, with a one-line "you'll finish knowing X".

**R14 · Residual work-in-progress text in reader-facing prose.** — *friction · low* · audience: general readers
Glossary, "The seven method families": *"F0 is the newest and sits at the simple end of F1. It exists in the research files and is being added to the site."* A reader-facing page describing an unfinished build task. Home card: *"1 invented route(s)"* — a pluralization artifact on the front page.
*Fix:* delete the build note from the glossary (or move it to the log) and fix the pluralization.

---

## C. Proposed two-minute change set (highest ratio of reader value to effort)

| # | Change | Effort | Fixes |
|---|---|---|---|
| 1 | Home page: plain-language standfirst + "who this is for" | ~1 h | R1, R5 |
| 2 | Move file-metadata blocks below the summary card; strip "Phase N" text from tiles | ~1 h | R2, R3 |
| 3 | "Not a home experiment" banner after every summary card | ~45 min | R11 |
| 4 | Re-label the dashboard's read-depth cards by measured level | ~20 min | R4 |
| 5 | Search: index headings/body, add synonym map, rank explanation pages first | ~2 h | R7 |
| 6 | Fix the table/rail overlap; give `.tbl` a right gutter | ~30 min | R8 |
| 7 | Mobile section nav → "Sections" control with reader path first | ~1 h | R9 |
| 8 | Plain-language evidence-word definitions | ~30 min | R12 |

---

## D. Appendix — measured readability (Flesch reading ease; higher = easier)

| Page | Words | Flesch | Avg sentence | % sentences > 35 w | Jargon types |
|---|---|---|---|---|---|
| Home `/` | 87 | 32.5 | 29.0 | 67% | 1 |
| Material dashboard | 366 | **−7.9** | **61.0** | 33% | 8 |
| Action plans index | 51 | 26.7 | 25.5 | 50% | 0 |
| M-01 action plan | 2,013 | 25.2 | 26.8 | 28% | 11 |
| Ranking | 3,455 | 13.5 | 30.0 | 22% | 30 |
| INV-01 | 3,025 | 27.3 | 27.8 | 25% | 12 |
| Final report (synthesis) | 2,703 | **−13.1** | 28.2 | 29% | 11 |
| Final report (validation) | 2,934 | **−12.3** | 29.3 | 28% | 9 |
| Charter | 387 | 32.8 | 13.8 | 7% | 4 |

Reference bands (US grade levels): 90–100 = 5th grade; 60–70 = 8th–9th; 50–60 = 10th–12th; 30–49 = college; 0–29 = graduate. **No page on the site reaches plain English for a general reader**; the two pages a general reader is steered to are the hardest.

---

## E. Not verified / limits

- Reviewed the **live** site at v0.9.0 in Chromium only (no Safari/Firefox, no screen-reader pass, no print view, no Lighthouse run).
- Readability figures use Flesch reading ease with a simple syllable heuristic; treat them as directional. Jargon counts use a ~50-term domain dictionary — the true count is higher.
- I did **not** re-check the evidence behind any claim (that was round 1) and did not modify any file.
- Search behaviour was measured in Chromium with the production `search-index.json`; results may differ if the index is rebuilt with different excerpts.
- Screenshots and the measurement script are in the working folder (`shots/`, `audit.py`) and can be re-run or handed over.
