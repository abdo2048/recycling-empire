# Reader-facing pass — implementation spec

**Material:** cigarette butts · **Site:** `https://abdo2048.github.io/recycling-empire/`
**Written:** 2026-12-01 · **Against:** site **v0.10.0**, repo commit `7a285a2` (session 22, "reader-side review R1–R14 merged"), live tree confirmed 2026-12-01.
**Status:** spec only — **no repository file was changed by this author.** Everything below is written to be implemented by the other AI or by the operator.

---

## 0. What this document is, and what it is not

Round 2 (the reader-side review) was accepted and merged in session 22. This document does **not** re-open any of it. It is the *next* pass, and it exists because of what the operator said after seeing v0.10.0:

> the formulation and structure of written text should be easy to understand and easy to follow and
> easy to know where to start and what next and where to end reading, and hard words/terminologies
> could have some short explanation, like a tooltip; the symbols/words used on the website should be
> understandable to the reader — what is this, what is that, what is M or batch — because the readers
> are not involved in the creating process.

Three things are therefore in scope here:

1. **Structure of the written text** — how a page opens, how a reader moves through it, where a page ends.
2. **The symbol and terminology layer** — every code, acronym and internal word explained on sight.
3. **The visual layer** — the site currently shows no process at all.

Two further items the operator raised are handled here: the **"where should I start?" split** and the **"ai proposal" raw-word rendering** on the batch-02 page. And one question is answered directly: **why the methods said "draft"** (Change set D).

### The pilot package (this directory)

| File | What it is | Status |
|---|---|---|
| `house-style.md` | the writing system: page anatomy, the lead template, sentence rules, the symbol system, the label policy, the pre-publication checklist | new — apply to all pages |
| `reader-glossary.csv` | 58 terms/codes with the plain-language tooltip each should carry | new — the source for Change set C |
| `page-rewrites.md` | three pages rewritten in full: M-01, INV-01, and the batch-02 proposals page (leads, summary cards, glosses, closing lines) | drop-in blocks |
| `visual-language.md` | the diagram rulebook + the plan for the remaining seven | new |
| `diagram-one-butt-four-parts.html` | diagram 1 — what a butt is made of, and why each part is hard | built, rendered, checked |
| `diagram-inv01-five-streams.html` | diagram 2 — INV-01's five streams and the metals gate | built, rendered, checked |

Nothing in the pilot package changes evidence. Every number, label and citation in the rewrites is carried over from the source document unchanged.

---

## 1. Diagnosis — the five things that are actually wrong

### 1.1 The dashboard has two entry systems, not one

**Evidence (live, 2026-12-01).** `/materials/cigarette-butts/` renders, in order: the stop-condition banner → **"Where should I start?"** (two routes: "I'm curious — 10 minutes", "I'm a student team — this week") → **"Start here"** (seven numbered cards: New here? / Ranking / Final reports / Action plans / The invention / Sources shelf / Charter-state-&-log) → the counts strip → Ranking snapshot → Test first → Project record & document metadata.

Both blocks answer "where do I begin", and they were added in the same session (R13 added the routes, R4 relabelled the cards). A reader meets two answers to one question. The seven cards also include four items that are not reading routes for a general reader (Sources shelf, Charter/state/log, Research shelf).

**Fix → Change set A.**

### 1.2 Nine evidence labels across three pages still render as raw words

**Evidence (measured on the v0.10.0 build, counting only what a reader actually sees — i.e. excluding the chips the stylesheet hides with `display:none`).** **9 occurrences in 3 pages** remain as literal words in body text:

| Page | Occurrences | The shape that fails |
|---|---|---|
| `inventions/scientist-inventor-batch-02-proposals.html` | 5 | `**Concept (`ai_proposal`):**` — a label inside a bolded lead-in inside a blockquote |
| `problem.html` | 3 | a label used as a sentence-final token: *"More than 6 trillion cigarettes are produced annually. `ai_inference`"* |
| `inventions/INV-01-split-loop-refinery.html` | 1 | a label standing alone in a table cell (`… (3-7 wt%) | `ai_proposal` | size of sludge streams`) |

Everything else is correct: the other ~200 label chips on the site render as the intended treatment — the label word hidden by `.tag-embedded { display: none }`, the **claim** highlighted in the label's colour, and the meaning carried by the hover tooltip and a screen-reader suffix. The visible words that remain are **not** in the label-legending tables (glossary, charter, playbook, site-design), where showing the words is correct.

**Cause (verified in the builder).** `wrap_evidence` (`tools/site-builder/build.py:189`) recognises exactly two shapes: `<code>label: description</code>` (colon form) and a chip that is already `<span class="tag tag-…">` in the HTML. A label token inside a `<strong>`, inside a blockquote label, standing alone in a table cell, or trailing a sentence matches neither — so it is never converted into a chip, and it stays a bare word in the prose.

**Fix → Change set B.** One builder change, not a page patch — and a mechanical acceptance test is included.

### 1.3 "Draft" is gone, but it was replaced by the wrong kind of status

**Evidence.** The operator asked *"i don't know why he is saying draft on methods"*. As of v0.10.0 the live method pages **no longer say draft** — session 22 replaced the document-state field with:

> **status** · two review rounds arbitrated and merged (round-1 adversarial source review 2026-11-30; round-2 reader-side review 2026-12-01) — desk research only, no physical trials

So the original question is answered: *"draft" was the corpus's own document-state field — this is a working document, not a published result. It never meant "the evidence is unreliable."* But the replacement is still process language in a field a reader reads as *readiness*, and it is now printed on every method page, the invention, and every other document.

**Fix → Change set D.** Reader-facing readiness in the visible slot; the full review provenance moves into the collapsed metadata.

### 1.4 The site shows no process at all

**Evidence.** Across all 133 built pages: **0 `<img>`, 0 `<svg>`**. The corpus is a set of *processes* — mills, tanks, centrifuges, a furnace — and every one of them is described only in prose.

**Fix → Change set F.** Two pilot diagrams built; a rulebook and a seven-diagram extension plan provided.

### 1.5 The reader still meets the makers' vocabulary unglossed

**Evidence.** The site has the machinery to do this — `annotate_codes` (`build.py:431`) already turns `M-01`, `INV-01`, `C-14`, `P2` into hoverable dotted links with a tooltip, and the glossary has a "Codes on this site" section. But:

- The tooltip format is `M-01 — Mego! water-wash recovery · action plan` — a **name plus a category**, not an explanation. A reader still does not know what an "action plan" is, or why the project has eight of them.
- The regex covers `M-\d{2}|INV-\d{2}|C-\d{2}|P[1-5]` (+ `S1–S5` on the invention page) and **nothing else**: not `F0–F6`, not `batch-01/02`, not `stage`, not `round`, not `Ties / Expected measurement / Decision rule`, not `ICP-MS`, `COD`, `PAH`, `FTO`, `wt%`, `dry basis`, `deacetylation`, `clariflocculation`, `float/sink`, `mass balance`, `falsifier`.
- The "codes" that *do* work say what a thing is called, not what it is.

**Fix → Change set C.** One table (`reader-glossary.csv`) → one builder extension → every code, acronym and hard word explained on sight.

---

## 2. Change sets

### Change set A — one entry block on the dashboard

**Target:** `materials/cigarette-butts/index.html` (the material dashboard).

**Keep** the two routes as the single answer to "where should I start?" — they are the best thing the reader-side pass produced. **Fold** the seven "Start here" cards into a collapsed disclosure immediately after the routes, retitled to say what it is:

```markdown
<details>
<summary><strong>Browse every section</strong> — the ranking, the eight action plans, the invented
route, the reports, the source shelf and the project record</summary>

… the existing seven cards, unchanged …
</details>
```

Resulting order: **stop-condition banner → Where should I start? (two routes) → Browse every section
(collapsed) → counts strip → Ranking snapshot → Test first → Project record (collapsed)**.

Notes:
- The routes keep their "You'll finish knowing…" payoff lines — they are the best orientation prose on the site.
- The counts strip (125 sources / 30 registry entries / 8 action plans / 1 invention / 22 summary cards) stays, but it is metadata: give it a small heading ("What is on the shelf") rather than letting it float.
- Do **not** delete "Start here" as a concept — it is the page's second-best orientation device. It becomes a disclosure, not a second answer.

### Change set B — a label is never a bare word

**Target:** `tools/site-builder/build.py`, `wrap_evidence` (line 189) and the chip-generation step that precedes it.

Required behaviour, in all four shapes:

| Shape | Example | Result |
|---|---|---|
| colon form | `` `ai_proposal`: wet separation `` | unchanged (already correct) |
| bolded lead-in | `**Concept (`ai_proposal`):** …` | label word hidden; the clause after it highlighted in the label colour; tooltip carries the meaning |
| blockquote label | `> **Concept (`ai_proposal`)**` | same treatment; where no claim follows, a small coloured chip with the tooltip |
| standalone token | `… annually. `ai_inference`` and the table-cell case | a coloured chip with the tooltip (no claim to highlight) |

Implementation sketch:

1. In the chip-generation step, recognise a label token **in text** (not only inside a `<code>` element) and always emit the standard chip markup (`class="tag tag-<label> tag-embedded"` + `data-tip` + screen-reader suffix).
2. In `wrap_evidence`, extend the chip over the claim that follows it. The existing extension logic already handles a chip that opens a sentence or a cell; it needs to look one step further for a chip that sits inside a `<strong>`/`<b>` or a blockquote label, and colour the heading's clause instead of the sentence.
3. Where no claim follows (the status line, a trailing token, a table cell), keep the chip visible — but style it like the other chips (colour, dashed underline, tooltip), never as a bare word.

**Acceptance test (mechanical, run after the build):** count what a reader actually sees — the hidden `.tag-embedded` chips and the legend tables must be excluded, or the test can never reach zero.

```bash
python3 - <<'PY'
import re, pathlib
from collections import Counter
EXCL = {"glossary.html", "charter.html", "playbook.html", "site-design.html"}
per = Counter()
for p in pathlib.Path("docs").rglob("*.html"):
    if p.name in EXCL:            # these pages DEFINE the vocabulary — the words belong there
        continue
    h = p.read_text(encoding="utf-8", errors="replace")
    h = re.sub(r'(?is)<footer.*?</footer>', ' ', h)
    h = re.sub(r'(?is)<span class="tag[^"]*tag-embedded[^"]*"[^>]*>.*?</span>', ' ', h)  # hidden on screen
    h = re.sub(r'(?is)<span class="hl[^"]*"[^>]*>.*?</span>', ' ', h)                   # the highlighted claim
    h = re.sub(r'data-tip="[^"]*"', ' ', h)
    h = re.sub(r'aria-label="[^"]*"', ' ', h)
    h = re.sub(r'(?is)<(script|style).*?</\1>', ' ', h)
    h = re.sub(r'<[^>]+>', ' ', h)
    for m in re.finditer(r'(?i)\b(ai proposal|ai inference|source supported|parameter not located)\b', h):
        per[str(p)] += 1
print(sum(per.values()), "visible label words remain")
for f, c in per.most_common(): print(f"   {c:>3}  {f}")
PY
```

**Baseline measured on the v0.10.0 build today: 9** (batch-02 ×5, problem ×3, INV-01 ×1). **Target after the fix: 0.**

### Change set C — the symbol and terminology layer

**Target:** `build_codemap()` (`build.py:750`) and `annotate_codes()` (`build.py:431`).

**Data.** `reader-glossary.csv` — 58 rows: token, kind, short gloss, tooltip text, where it appears, and the corpus document the definition comes from.

**Implementation.**

1. Extend the codemap entry from `(name, kind)` to `(name, kind, reader_tip)`. Keep the current tooltip for reviewer pages; use `reader_tip` where present.
2. Extend `annotate_codes`'s regex to cover the code families that are currently invisible:
   - `F0–F6` (method families), `batch-01`, `batch-02`, `stage`, `round` — these are *words*, not codes; give them a dotted-underline tooltip without a link (like the existing `.cref` styling, minus the link).
   - The **column headers** that carry the reader's questions: *Ties*, *Expected measurement*, *Decision rule*. These are not currently links at all; they are the three questions a student asks of every test, and each should say what it means.
3. Extend it to the **term list**: ICP-MS, ABLP, TCLP, PAH, COD, FTO, wt%, dry basis, deacetylation, clariflocculation, float/sink, pyrolysis, SC-CO2, GAC, IDA, BMED, pervaporation, anti-solvent, triacetin, cellulose acetate, mass balance, falsifier, ND, metals gate.
   - Terms get a **tooltip only** (no link), styled with the existing dotted-underline class.
   - **Do not** auto-link every term — the site would turn into a sea of dotted underlines. Link the codes; gloss the terms; gloss a term only on its first occurrence per page.
4. The tooltip text is the **plain-language sentence from the CSV**, not a name-plus-category. Example: *"Action plan M-01. Each M is a method the project turned into a step-by-step plan you could test in a lab…"*
5. **First-use rule (the part a tooltip cannot do alone):** when a term is used for the first time on a page, give it an inline clause as well — *deacetylation — stripping the plastic coating off the cellulose so it can be made into paper pulp —*. The `page-rewrites.md` file lists the exact replacements for the three pilot pages; apply the same rule to the remaining five M-plans, INV-01, the ranking and the reports.

**Where the CSV rows come from.** Each row names the corpus document that defines the term. Nothing in it is new knowledge; it is the corpus's own vocabulary restated for a reader.

### Change set D — status and metadata wording

**Target:** `build.py` (the page-status stamping and the metadata disclosure) and the eight M-plans' front-matter `status:` fields.

| Field | Now | Change to |
|---|---|---|
| visible status on a method page | "two review rounds arbitrated and merged (round-1 adversarial source review 2026-11-30; round-2 reader-side review 2026-12-01) — desk research only, no physical trials" | **"Reviewed — desk-verified; not yet run in a lab."** |
| visible status on INV-01 | (same string) | **"Proposed — invented, not tested."** |
| visible status on the invention / proposals pages | (same string) | **"Proposed — invented, not tested."** |
| document version | `v0.1`, `v0.5` … | keep, in the collapsed metadata only |
| review provenance | visible | move into the collapsed metadata |

Four states, no more: *proposed* (invented, untested) · *working plan* (an action plan under revision) · *reviewed* (rounds complete) · *archived* (superseded).

**Keep in the visible slot, always:** "desk research only — no physical trials". That sentence is the site's most important one-liner for a general reader and it is currently being carried by a long process string.

**Do not** invent a new status vocabulary beyond those four, and do not change what the review rounds actually did — the provenance moves, it does not shrink.

### Change set E — the lead, and the three pilot pages

**Target:** every material page; pilot text supplied for three.

**The rule** (full version in `house-style.md` §2): every page opens with a **lead** of 45–70 words that answers *what this is*, *what it established*, and *what it does not cover* — with no code names, no process vocabulary, at most one number, and the honest limit stated in the same breath.

**Pilot pages, ready to apply** (`page-rewrites.md`):
- `methods/M-01-mego-wash.md` — lead + full §0 rewrite + 6 first-use glosses + closing line.
- `inventions/INV-01-split-loop-refinery.md` — lead + "not a home experiment" banner + §0 rewrite + 7 glosses + a plain-language line under the mass-balance table + closing line.
- `inventions/scientist-inventor-batch-02-proposals.md` — lead + banner + 6 glosses + a stated basis for each simulation's inputs.

**Then extend to:** M-02…M-08, the ranking, both final reports, the registry, the sources index, the charter, the glossary, the problem and health pages.

### Change set F — the visual layer

**Target:** `docs/materials/cigarette-butts/figures/`.

Two diagrams are built and checked (`diagram-one-butt-four-parts.html`, `diagram-inv01-five-streams.html`). `visual-language.md` holds the tokens (taken from the site's own `style.css`), the seven connector rules, the accessible-SVG contract and the plan for the remaining seven method diagrams.

Placement: the four-parts diagram on the material dashboard and the problem page; the five-streams diagram on INV-01 under the summary card. Both are standalone HTML with inline SVG — no build step, no external assets.

**Constraint:** a diagram may not introduce a claim. It may only arrange claims already on the shelf, each with its label, and it must carry a sources line.

### Change set G — layout and CSS

Carried over from the round-2 review, still open in v0.10.0:

| Item | Status in v0.10.0 | Action |
|---|---|---|
| Score table's NOTE column hidden under the "On this page" rail at 1440 px | the rail now hides ≤1280 px — **re-check at 1281–1440 px** | give `.tbl` a right gutter equal to the rail, or drop the rail below 1440 px |
| metadata block above the content | **verified fixed** — the disclosure now sits at the end of `<main>` (measured: "not a home experiment" banner at char 2,575, "Document metadata" at char 37,194 on the M-01 page) | nothing to do |
| mobile section nav = 14 chips | split into reader-path / project-internals ✓ | confirm the collapsed "Sections" control exists on mobile and that the two groups are labelled |
| long tables on a phone | — | one screen of the table should show route + total + why, not 9 columns |
| search: "cadmium" → 0 results | **verified fixed** — re-tested live on v0.10.0: `cadmium` → 10 hits (first hit: the new Health-and-exposure page), `Cd` → 10, `zero waste box` → 10, `falsifier` → 10, `float sink` → 8. `thyroid` and `microplastic` still return 0 — correct, those words are not in the corpus | nothing to do; keep the synonym map growing |

---

## 3. Acceptance checklist for this pass

Run against the built site (not the markdown):

- [ ] The dashboard shows **one** entry block; the seven cards are inside a collapsed "Browse every section".
- [ ] The visible label-word grep returns **0** on every built page.
- [ ] Every code a reader meets (`M-xx`, `INV-xx`, `C-xx`, `P1–P5`, `F0–F6`, `batch-01/02`, `S1–S5`) has a tooltip that explains the *kind of thing*, not just its name.
- [ ] The three column headers in the test-first list explain themselves on hover.
- [ ] No page says "draft" in reader-visible text; no page shows the review-round sentence in reader-visible text.
- [ ] Every page opens with a lead of 45–70 words containing no code names.
- [ ] Every M-page and INV-01 carries the "not a home experiment" banner immediately after the lead.
- [ ] Every page ends with one line naming what to read next.
- [ ] The two pilot diagrams render at 1440 px and 390 px without clipping, and their sources lines are present.
- [ ] Readability spot-check: the material dashboard and the ranking page's lead paragraphs should sit at Flesch ≈ 50+ (plain-ish English). Measure before and after; the round-2 baseline is in `findings-reader-review.md` §D.
- [ ] No evidence, number, label or citation changed anywhere except where a lead re-words an existing claim. **Diff the numbers**: every numeric literal in the material must be unchanged except where a pilot rewrite says otherwise.

---

## 4. Out of scope here (and offered)

**Deferred by the operator, deliberately not touched:**
- The old worker at `butt-lab.am6.workers.dev/` — decommissioning it is an operator step, and it was explicitly called "easy to do later".
- Desk hunt (b), the KAB CLPP grantee weight reports — the window opens **2026-12-16**. Nothing to do until then; the previous round's baseline is in `reviews/round-1-external-attack-review/findings-deskhunt-pe-report.md`.

**Available if wanted, not assumed:**
- **INV-01 §10 red-team scores.** Still empty; still waiting on a rubric. A rubric can be proposed and the four scores (Feasibility / Safety / Cleanliness / Honesty) filled with reasons, but the rubric is the operator's call, so it is not filled here.
- **The method→family mapping.** The corpus defines seven families (F0–F6) but never assigns the eight methods to them. A mapping is a judgement, not a finding, so it is left out of the pilot diagram; a proposed mapping can be prepared for confirmation.
- **A full-corpus rewrite.** The three pilot pages plus the house style are the intended pattern; rewriting all 125 pages is a separate, larger piece of work.

---

## 5. One-paragraph summary for the operator

v0.10.0 is in good shape and the round-2 fixes are real. What remains is not a content problem but a **translation** problem: the corpus is written by the people who built it, and the reader is not one of them. This pass supplies the translation layer — one entry point on the dashboard, a plain-language lead on every page, a tooltip on every code and hard word, a builder fix so no evidence label ever shows as a bare word, a readiness-style status instead of project-process status, and the first two diagrams of the process the whole site describes. Three pages are rewritten end to end as the pattern; the house style and the 58-term glossary table are what the other AI applies to the rest.
