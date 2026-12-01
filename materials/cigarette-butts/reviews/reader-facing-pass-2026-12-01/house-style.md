# House style — writing for readers who were not in the room

*A writing system for the Recycling Empire material pages. Written 2026-12-01 for site v0.10.0, to be applied by whoever edits the material next. It does not change any evidence: every number, label and citation stays exactly as the source document has it.*

---

## 0. Who we are writing for

Two readers, and they are not the same person.

**The curious reader.** No lab background. Wants to know what a cigarette butt is made of, why millions of them matter, whether any of this is real, and what anyone is actually doing about it. Will read a page once, on a phone, probably at night. Leaves with either "that was interesting" or "this was written for someone else."

**The student.** In medicine or a related field. Comfortable with chemistry and physiology, but not with industrial process engineering or with this project's internal vocabulary. Wants to know what is known, what is unknown, what is safe, and what they could measure. Will read carefully and will ask the awkward question in the comments.

**Neither reader was in the room.** They did not make the corpus, do not know its history, and have no idea that "M-01", "batch-02" or "S1" mean anything. Everything the reader needs must be on the page.

**One sentence of intent:** a reader should be able to open any page and, within thirty seconds, know what it says, how far to trust it, and what to read next.

---

## 1. Page anatomy — the same shape everywhere

Every page, in this order. Nothing above the fold except the title and the lead.

1. **Title** — what the page is, in the reader's vocabulary. Not the file's name, not the internal code.
2. **The lead** (see §2) — three or four sentences in plain language: what this is, what it found, what it does not cover.
3. **A "not a home experiment" banner**, on every method and invention page.
4. **The content** — the existing document, untouched in its claims.
5. **A closing line:** what to read next, one sentence.
6. **Document metadata** — in a collapsed disclosure at the *bottom* of the page, never at the top.

> **Current defect this fixes.** The per-document metadata block (`file:`, `version:`, `date:`, `status:`, `basis:`) currently sits *above* the content on every page and fills the entire first screen on a phone. It is builder output, not writing, and a reader should never meet it before the page's own lead.

---

## 2. The lead — the one thing every page gets

The lead answers three questions in this order: **what is this**, **what did it establish**, **what does it not cover**.

Template (three sentences, 45–70 words, no jargon, no code names):

> **<What this page is, in one plain sentence>.** <What it found, or what it proposes — with the single most useful number if there is one>.**It does not <the honest limit>: <what a reader might wrongly assume from this page>.**

Worked examples, already written for the pilot pages (see `page-rewrites.md`):

- **M-01** — "This is the best-documented water-wash method anyone has published: a French patent that describes every step, and no numbers for how well it works. We turned it into a plan you could test in a lab, and marked every step the patent left out. It does not tell you whether the recovered plastic is safe: the metals in it have never been measured."
- **INV-01** — "This is a method the AI invented, built from the best parts of the methods above. Its purpose is not a product but a measurement: to weigh and assay every stream so that no one has to guess where the nicotine and the metals went. Nothing in it has been run."
- **Ranking** — "Nine recycling methods scored on six factors, from cost to legal risk, with the reason for every score written out. The top three all fail at the same point, and that point is not cost."

Rules for the lead:

- **No code names.** "M-01" may appear in the title, never in the lead. Say "the Mego water-wash method" or "one water-wash method".
- **No process words.** "Desk research", "batch", "shelf", "artefact", "gap-fill", "corpus" are the vocabulary of the makers, not the readers.
- **One number, maximum** — the most useful one, with its basis in plain words.
- **Always the honest limit.** The corpus is careful about this everywhere else; the lead is where a reader decides whether to trust the page.

---

## 3. Writing rules

### 3.1 Introduce a hard word, don't avoid it

A reader who needs "deacetylation" will meet it again in the lab. So: **use the technical word, and give it one plain clause the first time on the page.**

> **Deacetylation** — stripping the plastic coating off the cellulose so it can be made into paper pulp — is the first step of this route.

Rules:
- The gloss goes **at first use on the page**, not only in the glossary.
- The gloss is a **clause, not a definition essay**: "— … —", or a parenthetical of at most 12 words.
- After the first use, the plain technical word is fine.
- **Codes** (M-01, F3, C-16, P2, S1) are never glossed inline — they get a **hover tooltip** that says what kind of thing they are (§4).

### 3.2 Shorten the sentences, keep the numbers

The corpus's sentences average 28–30 words and a fifth run past 35. The technical content does not need that; the *syntax* does.

| Instead of | Write |
|---|---|
| "Composition 62/20/18 wt% filter/paper/tobacco — `source_supported: measured on the Keenat-style feed (M-07)`." | "The feed used here was 62% filter, 20% paper and 18% tobacco (`source_supported`, from the JAAP study M-07 measured)." |
| "The starting mixture contained cigarette butts from different blends and with different amounts of remaining tobacco and paper." | "The butts came from several blends, with different amounts of tobacco and paper left in them." |
| "Nc moiety is not located at the required basis" | "Nobody has published this number at the basis we need — here is what to measure instead" |

- **One idea per sentence.** The corpus already says this; the practice is to break sentences that carry a number *and* a condition *and* a citation.
- **Numbers keep their units and basis.** "0.20 g/butt" never becomes "0.2"; "dry basis" never disappears.
- **Never round a number away.** 118.4 t and ~52 t always travel together, with the note that the first is as-reported and the second is corrected.

### 3.3 Say who is speaking

The corpus mixes three voices without marking them: a source, the AI's reasoning, and the AI's proposal. The evidence labels do that work — but only when the label is *visible*. Where the label is missing, add the voice in the sentence:

> "TerraCycle's own pages say the waste is 'cleaned and separated by material type' (company wording, not an independent test)."

### 3.4 Write the reader's question into the page

Every method page answers four reader questions, in this order, whether or not the source asks them:

1. **What does this method do?** One sentence, no jargon.
2. **How well is it proven?** The evidence strength, with the honest caveat.
3. **What could go wrong?** The safety notes, moved forward (§1.3).
4. **What would we do next?** The gap-fill rows and their falsifiers.

---

## 4. The symbol and code system

**Every code, acronym and internal word gets a plain-language hover.** The site already has this machinery: the builder's `annotate_codes` turns `M-01`, `INV-01`, `C-14`, `P2`, `F3`, `S1` into hoverable dotted-underline links with a tooltip, and the glossary's "Codes on this site" section holds the definitions.

**What to change:** extend that map so it covers *every* code a reader meets, and use the table in `reader-glossary.csv` as the source of the tooltip text.

Rules:
- **The tooltip names the kind of thing first**, then explains it: *"Action plan M-01. Each M is a method the project turned into a step-by-step plan…"* — never *"M-01"* alone.
- **Every tooltip is one or two sentences.** No more.
- **No tooltip contains a code that is not itself explained.** If a tooltip mentions "INV-01", that word is also hoverable.
- **First-use rule:** a code that opens a page or a section gets its plain name in the heading or the lead as well — "M-01 — the Mego! water-wash method", not "M-01".
- **Terms that are not codes** (ICP-MS, COD, PAH, FTO, wt%, dry basis, float/sink, deacetylation) get a **hover gloss** from the same table, plus the inline clause rule in §3.1.
- **The four evidence words stay as they are** — they are the corpus's core discipline. They just need the plain-language version next to them (§5).

### The reading-path rule

Every page answers "what next?" in one line at the foot of the page, and every page is reachable from one of the two routes on the dashboard. A reader should never have to guess where to go next, and never have to leave via the site-wide nav to find "the next useful thing".

---

## 5. The evidence words — keep the discipline, add the translation

The four labels are the best thing about this corpus. Keep them, keep their colours, and keep the rule that they ride on the claim they grade.

**Fix the inconsistency.** On some pages a label appears as coloured text on the claim (correct); on others — most visibly `inventions/scientist-inventor-batch-02-proposals.html` — the same labels appear as raw words in the prose (`ai proposal`, `ai inference`), because the builder's label-extension does not fire inside headings and blockquote labels. The rule for every page:

> A label is never shown as a bare word. It is either (a) a coloured highlight on the claim it grades, with the label's meaning in the tooltip and a screen-reader suffix, or (b) a small coloured chip with the same tooltip. There is no third form.

**And add the plain-language version**, in the glossary's "Evidence words" table and in each label's tooltip:

| Label | Plain version |
|---|---|
| `source_supported` | "A published source states this, with its units and basis." |
| `ai_inference` | "Worked out from the sources, with the reasoning shown." |
| `ai_proposal` | "An estimate or a design made here, with a test that would show it wrong." |
| `parameter_not_located` | "Nobody has published this number; here is what your lab should measure instead." |

---

## 6. Status and metadata wording

**The question the operator asked: why do the methods say "draft"?**

The answer: "draft" was the corpus's own document-state field, meaning *this is a working document, not a published result*. It was never a claim about evidence quality — but a general reader reads "draft" as "unreliable, do not use", which is exactly the wrong signal for a page whose evidence was arbitrated and merged.

**Recommendation:**
- Replace the word "draft" in reader-visible text with the reader-facing state: **"Reviewed — desk-verified; not yet run in a lab."**
- Keep the document's own version number (`v0.1`, `v0.5`) as a separate, collapsed metadata field.
- Move the review-process sentence ("two review rounds arbitrated and merged…") into the collapsed metadata too. A reader does not need the arbitration history to use the page; a reviewer does, and it stays one click away.
- Do not invent a new status vocabulary. Four states are enough: *proposed* (invented, untested), *working plan* (an action plan under revision), *reviewed* (rounds complete), *archived* (superseded).

---

## 7. What must never change

This style guide edits prose, not evidence. The following are fixed by the charter and by the project's review rounds:

- **Every evidence label keeps its meaning.** A claim's label may not be softened, upgraded, or removed for readability.
- **The metals gate keeps its wording and its force.** No product-facing recommendation while cadmium, lead, arsenic and mercury are uncharacterised — in the pages, in the diagrams, or in this guide.
- **Both tonnages travel together:** 118.4 t as reported by KAB, and ~52 t corrected on the 0.20 g/butt basis, always with the basis stated.
- **The 2013 PE INTERNATIONAL deck** names analytes, not concentrations. Nothing here may be read as a concentration.
- **No closed hunt is re-opened:** gamma dose and dwell (withheld by design), the Belmont CA 2021 article (unverifiable), the PE full report (withheld by design).
- **No new claim is introduced by simplification.** Shortening a sentence must not turn "the metals gate binds for product claims" into "the metals are a minor issue".
- **A plain-language lead may not overstate.** If the honest limit is "no product has ever been tested", the lead says so.

---

## 8. Pre-publication checklist for any page edit

- [ ] The lead exists, is 45–70 words, names no code, and states the honest limit.
- [ ] Every hard word has a first-use gloss on the page; every code has a tooltip.
- [ ] No evidence label appears as a bare word.
- [ ] Numbers keep their units and basis; the tonnage pair travels together.
- [ ] The metals gate is stated wherever a product is mentioned.
- [ ] The page ends with one line naming what to read next.
- [ ] Document metadata sits at the bottom, collapsed.
- [ ] Nothing on the page says "draft" in reader-visible text.
- [ ] Read the page aloud: if a sentence needs a glossary to survive, split it.
- [ ] Someone outside the project reads it and can say what it says, how far to trust it, and what to read next.
