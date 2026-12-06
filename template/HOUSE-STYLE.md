# House style — writing for readers who were not in the room

*A writing system for the Recycling Empire material pages. Authored 2026-12-01 by the external
reviewer (reader-facing pass), adopted by owner arbitration with corrections — this copy is the
repository's working version and states the post-implementation reality. It does not change any
evidence: every number, label and citation stays exactly as the source document has it.
Provenance: `materials/cigarette-butts/reviews/reader-facing-pass-2026-12-01/house-style.md`
(the reviewer's original) + `arbitration.md` §2 (the corrections).*

---

## 0. Who we are writing for

Two readers, and they are not the same person.

**The curious reader.** No lab background. Wants to know what a cigarette butt is made of, why
millions of them matter, whether any of this is real, and what anyone is actually doing about it.
Will read a page once, on a phone, probably at night. Leaves with either "that was interesting" or
"this was written for someone else."

**The student.** In medicine or a related field. Comfortable with chemistry and physiology, but
not with industrial process engineering or with this project's internal vocabulary. Wants to know
what is known, what is unknown, what is safe, and what they could measure. Will read carefully and
will ask the awkward question.

**Neither reader was in the room.** They did not make the corpus, do not know its history, and
have no idea that "M-01", "batch-02" or "S1" mean anything. Everything the reader needs must be on
the page.

**One sentence of intent:** a reader should be able to open any page and, within thirty seconds,
know what it says, how far to trust it, and what to read next.

---

## 1. Page anatomy — the same shape everywhere

Every page, in this order. Nothing above the fold except the title and the lead.

1. **Title** — what the page is, in the reader's vocabulary. Not the file's name, not the internal code.
2. **The lead** (see §2) — three or four sentences in plain language: what this is, what it found, what it does not cover.
3. **A "not a home experiment" banner**, on every method and invention page (the builder inserts it).
4. **The content** — the existing document, untouched in its claims.
5. **A closing line:** what to read next, one sentence.
6. **Document metadata** — in a collapsed disclosure at the *bottom* of the page, never at the top.

> **Fixed in v0.10.0.** The per-document metadata block used to sit *above* the content and fill
> the first screen on a phone; since the round-2 merge it is the collapsed disclosure at the end
> of `<main>`. The rule above keeps it that way — never reintroduce metadata above the content.

---

## 2. The lead — the one thing every page gets

The lead answers three questions in this order: **what is this**, **what did it establish**,
**what does it not cover**.

Template (three sentences, 45–70 words, no jargon, no code names):

> **<What this page is, in one plain sentence>.** <What it found, or what it proposes — with the
> single most useful number if there is one>. **It does not <the honest limit>: <what a reader
> might wrongly assume from this page>.**

Worked examples, merged in v0.11.0:

- **M-01** — "This is the best-documented method anyone has published for cigarette-butt
  recycling: a granted French patent that describes the whole process step by step, and no numbers
  anywhere for how well it actually works. We turned it into a plan a lab could follow, and marked
  every step the patent left out as an estimate rather than a fact. It does not tell you whether
  the recovered plastic is safe to use — the metals in it have never been measured."
- **INV-01** — "This is a method the AI invented, assembled from the best parts of the plans on
  this site. Its purpose is not a product but a measurement: to weigh and assay every stream that
  comes out, so that nobody has to guess where the nicotine and the metals went. Nothing in it has
  been run."
- **Ranking** — "Nine recycling methods scored on six factors, from cost to legal risk, with the
  reason for every score written out. The top three all fail at the same point, and that point is
  not cost."

Rules for the lead:

- **No code names.** "M-01" may appear in the title, never in the lead. Say "the Mego water-wash
  method" or "one water-wash method".
- **No process words.** "Desk research", "batch", "shelf", "artefact", "gap-fill", "corpus" are
  the vocabulary of the makers, not the readers.
- **One number, maximum** — the most useful one, with its basis in plain words.
- **Always the honest limit.** The corpus is careful about this everywhere else; the lead is where
  a reader decides whether to trust the page.

---

## 3. Writing rules

### 3.1 Introduce a hard word, don't avoid it

Use the technical word, and give it one plain clause the first time on the page:

> **Deacetylation** — stripping the plastic coating off the cellulose so it can be made into paper
> pulp — is the first step of this route.

Rules:

- The gloss goes **at first use on the page**, not only in the glossary.
- The gloss is a **clause, not a definition essay**: "— … —", or a parenthetical of at most 12 words.
- After the first use, the plain technical word is fine.
- **Codes** (M-01, F3, C-16, P2, S1) are never glossed inline — they get a **hover tooltip** that
  says what kind of thing they are (§4).

### 3.2 Shorten the sentences, keep the numbers

One idea per sentence; break sentences that carry a number *and* a condition *and* a citation.
Numbers keep their units and basis ("0.20 g/butt" never becomes "0.2"; "dry basis" never
disappears). Never round a number away: 118.4 t and ~52 t always travel together, with the note
that the first is as-reported and the second is corrected on the 0.20 g/butt basis.

### 3.3 Say who is speaking

The evidence labels do this work — but only when the label is visible. Where a label is missing,
add the voice in the sentence: "TerraCycle's own pages say the waste is 'cleaned and separated by
material type' (company wording, not an independent test)."

### 3.4 Write the reader's question into the page

Every method page answers four reader questions, in this order: **What does this method do? How
well is it proven? What could go wrong? What would we do next?** (The v0.11.0 M-01 summary card is
the model.)

---

## 4. The symbol and code system

**Every code, acronym and internal word gets a plain-language hover.** As of v0.11.0 the builder
implements this (change set C): `M-xx`, `INV-xx`, `C-xx`, `P1–P5` and the method families
`F0–F6` are dotted-underline **links** with kind-first tooltips ("Action plan M-01 — … a method
the project turned into a step-by-step plan you could test in a lab…"); `S1–S5` are glossed on
the invention's pages ("stream numbers are not source numbers"); the term list (ICP-MS, ABLP,
TCLP, PAH, COD, FTO, wt%, dry basis, deacetylation, clariflocculation, float/sink, pyrolysis,
SC-CO2, GAC, IDA, BMED, pervaporation, antisolvent, triacetin, mass balance, falsifier, ND,
mg/kg family units, batch-01/02, round-1/2, metals gate, stop-condition, gap-closing, Ties,
Expected measurement, Decision rule) gets a **tooltip-only** dotted underline, first use per page.

Deliberately absent: bare "CA", "stage" and "round" — each collides with an unrelated meaning in
the corpus (Belmont CA 2021 = California; INV-01's process stages vs batch-01's run stages;
retrieval rounds vs review rounds).

Rules:

- **The tooltip names the kind of thing first**, then explains it — never the code alone.
- **Every tooltip is one or two sentences.** No more.
- **No tooltip contains a code that is not itself explained.**
- **First-use rule:** a code that opens a page or a section gets its plain name in the heading or
  the lead as well — "M-01 — the Mego! water-wash method", not "M-01".
- **The reading-path rule:** every page answers "what next?" in one line at the foot, and every
  page is reachable from one of the two routes on the dashboard.

---

## 5. The evidence words — keep the discipline, add the translation

The four labels are the best thing about this corpus. Keep them, keep their colours, and keep the
rule that they ride on the claim they grade.

**The rule for every page:** a label is never shown as a bare word. It is either (a) a coloured
highlight on the claim it grades, with the label's meaning in the tooltip and a screen-reader
suffix, or (b) — where no claim rides on it, e.g. a label alone in a table cell — a small coloured
dot with the same tooltip. There is no third form. The builder enforces this since v0.11.0
(change set B); the vocabulary pages (glossary, charter, playbook, site-design) that *define* the
labels keep their visible words.

**The plain-language version**, in the glossary's "Evidence words" table and in each label's
tooltip:

| Label | Plain version |
|---|---|
| `source_supported` | "A published source states this, with its units and basis." |
| `ai_inference` | "Worked out from the sources, with the reasoning shown." |
| `ai_proposal` | "An estimate or a design made here, with a test that would show it wrong." |
| `parameter_not_located` | "Nobody has published this number; here is what your lab should measure instead." |

---

## 6. Status and metadata wording

Four states, no more: *proposed* (invented, untested) · *working plan* (an action plan under
revision) · *reviewed* (review rounds complete) · *archived* (superseded). Since v0.11.0 the
visible status slot on every page carries the reader-facing readiness string — "Reviewed —
desk-verified; not yet run in a lab." on reviewed documents, "Proposed — invented, not tested." on
inventions and proposals — and the review-round provenance lives in the collapsed metadata.
"Desk research only — no physical trials" stays in every page footer. Document versions (v0.1,
v0.5 …) stay in the collapsed metadata, labelled as *document* versions.

---

## 7. What must never change

- **Every evidence label keeps its meaning.** A claim's label may not be softened, upgraded, or
  removed for readability.
- **The metals gate keeps its wording and its force.** No product-facing recommendation while
  Cd/Pb/As/Hg are uncharacterised — in the pages, in the diagrams, or in this guide.
- **Both tonnages travel together:** 118.4 t as reported by KAB, and ~52 t corrected on the
  0.20 g/butt basis, always with the basis stated.
- **The 2013 PE INTERNATIONAL deck** names analytes, not concentrations. Nothing may be read as a
  concentration.
- **No closed hunt is re-opened:** gamma dose and dwell (withheld by design), the Belmont CA 2021
  article (unverifiable), the PE full report (withheld by design).
- **No new claim is introduced by simplification.** Shortening a sentence must not turn "the
  metals gate binds for product claims" into "the metals are a minor issue".
- **A plain-language lead may not overstate.** If the honest limit is "no product has ever been
  tested", the lead says so.

---

## 8. Pre-publication checklist for any page edit

- [ ] The lead exists, is 45–70 words, names no code, and states the honest limit.
- [ ] Every hard word has a first-use gloss on the page; every code has a tooltip.
- [ ] No evidence label appears as a bare word (builder enforces; check new shapes against the
      acceptance grep in the reader-pass spec §2, change set B).
- [ ] Numbers keep their units and basis; the tonnage pair travels together.
- [ ] The metals gate is stated wherever a product is mentioned.
- [ ] The page ends with one line naming what to read next.
- [ ] Document metadata sits at the bottom, collapsed.
- [ ] Nothing on the page says "draft" in reader-visible text.
- [ ] Read the page aloud: if a sentence needs a glossary to survive, split it.
- [ ] Someone outside the project reads it and can say what it says, how far to trust it, and
      what to read next.

---

## 9. The visual language (diagrams)

*Written by the implementing AI for session 23. The reviewer's own rulebook for diagrams -
`visual-language.md`, 2026-12-01 - is committed with the review that asked for it
(`reviews/reader-facing-pass-2026-12-01/visual-language.md`); where it and this section differ,
this section wins.*

**Constraint:** a diagram may not introduce a claim. It may only arrange claims already on the
shelf, each with its label, and it must carry a "Where these numbers come from" sources line.

**Form:** inline SVG read from `materials/<slug>/figures/<name>.svg` and embedded with a
`<!--FIG:name-->` placeholder in the page's markdown (the builder replaces it after all text
transforms, so diagram text is never re-glossed). Each diagram: Fraunces for titles, Inter for
everything else, the site's CSS variables for colour, a `<title>` + `aria-label`, and marker ids
suffixed per diagram (`arrD1`, `arrD2`) so two diagrams can sit on one page. The `.figwrap`
container scrolls horizontally (`min-width: 1200px`) instead of shrinking the type below the size
of the prose around it - see the arithmetic under **Tokens**. The frame says so out loud: since
v0.21.0 the figure CSS prints a standing "Scroll sideways to see the whole diagram →" line above
the diagram and a scrollbar that does not hide itself, so the horizontal scroll is visible before
the reader swipes. It is a page-CSS change only - no SVG is touched, so no re-measure.

**Tokens:**

- Gate amber for anything the metals gate blocks: fill `--gate-bg`, border `--gate-line` dashed,
  kicker text `#9A5B14`.
- Green (`--accent`) for the subject/flow accents and for "material reused" arrows.
- White cards with `--line` borders for neutral boxes; a dark border means *assay stream, not a
  product*.
- Left colour bars on part boxes; a `LEGEND` row explaining every box style and every line style.
- Kickers in letter-spaced caps; body text 21 units on a 1500-unit viewBox (the kickers are
  19, the card headings 24, the lead 29, the title 46); sources line under a hairline rule.
- **The arithmetic (round-3 figure review, 2026-12-03; the redraw, 2026-12-03).** The figures
  are drawn on a 1500-unit viewBox and the page renders them at 1200 px, a scale of 0.8. The body
  text is now 21 units, so it reaches the reader at **16.8 px** - the same size as the 16 px prose
  around it. It was 17-19 units at 900 px, which meant 11-14 px: smaller than the paragraphs the
  diagram sits in. Enlarging the type meant the same words no longer fit in the same boxes, so
  every line was re-wrapped, every card grew, the rows moved down and every connector was
  re-routed - that is the redraw, and it is a tool, not a hand edit (see below).

**The gate.** `tools/site-builder/gates/figure_gate.py` fails the build when a diagram has no
`<title>`/`<desc>`, when a label has changed or grown, when a label is **outside the box it
belongs to**, when a **box** has changed, or when a `<!--FIG:...-->` reference dangles. The
baseline it compares against is written by
`tools/site-builder/gates/measure_figures.py` (a maintenance tool: it needs a browser, so it runs
on a machine, not in CI). After changing a diagram, re-measure it:

    python3 tools/site-builder/gates/measure_figures.py

**The redraw.** `tools/site-builder/figures/redraw_type_scale.py` enlarges the type of a diagram
and reflows it: it measures the figure, scales every font size, re-wraps every label (measured
in the browser, broken at word boundaries, with a number and its unit kept together), grows every
card, re-flows the bands and re-routes every connector. It changes no words - the redraw of
2026-12-03 left every word in all nine diagrams identical and moved only the geometry. It needs a
browser, so it runs on a machine, not in CI:

    python3 tools/site-builder/figures/redraw_type_scale.py --scale 1.25
    python3 tools/site-builder/gates/measure_figures.py

**Diagrams shipped (twelve):** `one-butt-four-parts` (dashboard + problem page),
`inv01-five-streams` (INV-01), one per M-plan (M-02 ... M-08), `ranking-same-wall` on the
ranking page (session 41) - the queued "why the top three stop at the same wall", which arranges
Table A's totals around the shared metals gate and introduces no claim and no number the page does
not already carry - and two **redrawn result charts** (session 43): `m08-dose-results` on M-08 and
`m03-liquor-ladder` on M-03. The redrawn chart is the route for a source whose figure cannot be
reproduced: it plots only values the page already quotes, carries no connectors (axes and limit
bands are `<line>`, bars are `<rect>` with their labels outside), and its sources line reads
"Redrawn by this project from the values reported in <citation> - not the published figure". The
gate and the baseline apply to it exactly as to a flow diagram.
