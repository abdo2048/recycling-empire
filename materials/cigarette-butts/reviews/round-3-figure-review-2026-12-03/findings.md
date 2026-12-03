# Round 3 — the diagram review: findings

**2026-12-03. Nine figures, 492 text nodes, measured in Chromium. No corpus file was edited; the
one fix is prepared as a patch (`m04-gate-box.patch`) and waits for the owner's arbitration.**

---

## F0 — the two pilot diagrams must not land (they are superseded)

**Severity: low, but it stops the wrong thing from happening.**

`diagram-one-butt-four-parts.html` and `diagram-inv01-five-streams.html` (2026-12-01) were
prototypes. The site already carries their descendants as `figures/one-butt-four-parts.svg` and
`figures/inv01-five-streams.svg`, embedded with `<!--FIG:…-->` in `problem.md` and
`inventions/INV-01-split-loop-refinery.md`. The shipped versions carry more (43 text nodes vs 29;
54 vs 39), add the kicker rows and the `<title>`/`<desc>` prose the house style asks for, and
were re-measured for the build gate.

**Proposal: do not land the pilot files. Close the item as "landed, in a later form".**

---

## F1 — M-04's metals-gate box is too small, and it overlaps the card above it

**Severity: high — this is a reader-visible defect on a page in the reading path.**

Measured in `figures/m04-dry-thermal.svg`:

| Element | Geometry (viewBox units) |
|---|---|
| the amber dashed gate box | x 40, y 1000, w 1420, h 120 → bottom edge at 1120 |
| the white "COMPANY STATUS" card above | x 700, y 800, w 760, h 232 → bottom edge at 1032 |
| the card's last line ("…nicotine is NOT destroyed at these temperatures (row 2, ai_inference).") | y 995.7 → 1016.1 |
| the gate box's own body text, line 1 ("Cd/Pb/As/Hg uncharacterised…") | y 1111.7 → 1132.1 |
| the gate box's own body text, line 2 ("non-food, non-contact applications only.") | y 1137.7 → 1158.1 |

Two consequences, both visible in the render:

1. The gate box **starts 32 units above** the bottom of the white card, so the amber fill paints
   over the card's lower border and its last line is cut by the dashed edge. The reader sees a
   sentence sliced by a dashed line.
2. The gate box **ends before its own text**: the first body line straddles the bottom border and
   the second line sits entirely outside the box. The box holds its heading and nothing else.

**Proposal (prepared, not applied):** move the gate box down and make it tall enough —
`y="1000" height="120"` → `y="1045" height="135"`. No text moves, so the label geometry the build
gate has frozen stays valid, and no claim changes. Re-measured after the change: **0 labels
escaping their box, 0 labels on another box's border** (before: 1 and 1). The patch is
`m04-gate-box.patch` in this folder.

---

## F2 — the figure gate cannot see the defect class F1 is

**Severity: medium — this is why F1 survived two reviews.**

`figure_gate.py` freezes the *geometry of every label* (`figure_baseline.json`) and fails the
build when a label changes, when a diagram loses its `<title>`/`<desc>`, or when a FIG reference
dangles. It never checks that a label is **inside its box**, and it never records the boxes. So:

- a box that is too small for text that has not changed is invisible to the gate — F1 passed it;
- a box that grows or shrinks silently also passes, because only labels are compared.

**Proposal:** extend the gate with the containment check used in this review — for every label,
find the box it belongs to (the smallest rectangle that contains most of it) and require the label
to sit inside it; and record the boxes in the baseline so their geometry is frozen too. Then F1
could not have shipped.

*(This is the same lesson as the session-31 repairs, one level up: that pass measured labels and
found text leaving boxes; the gate it left behind measures labels but not the boxes.)*

---

## F3 — the figures render smaller than the prose they sit in

**Severity: medium — it is a reading decision, so it is the owner's.**

The figures are drawn on a **1500-unit viewBox** with body text at 17–19 units, exactly as the
house style prescribes. But the page renders them at **900 px** (`.figscroll svg { width: 100%;
min-width: 900px }`) inside a **730 px** content column — a scale of **0.6**.

Measured on the live M-02 page (1440 px viewport):

| Tier | In SVG units | As the reader sees it |
|---|---|---|
| title | 37 | 22 px |
| lead | 24 | 18 px |
| body | 19 | **14 px** |
| body | 17 | **13 px** |
| kicker | 15 | **11 px** |

The site's own reading prose is **16 px** (`.content p`). So the diagram's body text is *smaller
than the paragraphs around it*, and its kickers are smaller again. On a phone the reader gets 900 px
of figure in a 348 px window, so the first thing they meet is a diagram they must scroll.

Three ways out, none of them free:

1. **Type scale** — raise the figure body to ~26 units (19 × 1.35) so it renders at ~15.6 px. Costs:
   every box must grow, every line must be re-wrapped, and every label re-measured for the gate.
2. **Render width** — let the figure render at its natural 1500 px (`min-width: 1500px`). Costs: the
   reader scrolls 1500 px of figure inside a 730 px column on a desktop; on a phone, 1500 px.
3. **Leave it** — a diagram is a different object from prose, and 13–14 px is legible at arm's
   length on a desktop.

**Proposal: the owner's call.** If the decision is (1) or (2), it is a house-style change first
(§ 9's "body text 17–19 px at 1500 px viewBox width" implies a 1500 px rendering that the CSS
never gives it), and then a re-layout of all nine figures.

---

## F4 — one figure has no LEGEND row

**Severity: low.**

The house style asks for "a `LEGEND` row explaining every box style and every line style". Eight
of the nine figures carry one. **`one-butt-four-parts.svg` does not** — it explains its colour
language in the sources line instead: *"The ash box is shaded in the gate colour used across the
site for anything the gate blocks."* That is a legitimate alternative for a diagram with one
shaded box, but it breaks the letter of the rule.

**Proposal:** either add a LEGEND row to the one-butt figure, or amend § 9 to say that a diagram
with no box-style variation may carry its colour key in the sources line. The second is one line
and keeps the nine figures consistent.

---

## F5 — the figures are outside the family-code gate, and one figure uses the old wording

**Severity: low, but it is the same collision the last session closed.**

`family_code_gate.py` walks `materials/**/*.md` — it never opens an `.svg`. A code inside a
diagram is therefore unchecked, and the corpus now has five F-like namespaces (families, batch-01
families, round-1 findings, M-04's fractions, the ICP-MS sample classes). Today the figures are
clean, and the two places that print a finding number name their namespace in the same breath:

- `m04-dry-thermal.svg`: *"…numbered here so they are never confused with the method families F1/F2."*
- `m06-collection-chain.svg`: *"…with round-1 arbitration F3/F4."*

The second one is the wording the corpus no longer uses: after session 33 a finding is written
**"round-1 finding F3"**, not "round-1 arbitration F3". A reader who searches the corpus for
"finding F3" would not find the figure.

**Proposal:** (a) extend `family_code_gate.py` to the figure text — a bare F-code in a diagram
must have its namespace named in the same label; and (b) align the figure's wording with the
corpus ("round-1 finding F3/F4"). (b) is a two-word edit to one label.

---

## F6 — the reviewer's diagram rulebook is not in the repository

**Severity: low, but it is why two authorities disagree.**

The reviewer's `visual-language.md` (2026-12-01) — the eight rules for diagrams: one focal accent,
orthogonal connectors, traceable connectors, labels clear of their lines, text inside a node, a
sources line, no new claims, accessible by construction — is **not in the repository**. The repo
holds `house-style.md` § 9 instead, and the house style says the rulebook "was never delivered"
(it was, just after § 9 was written).

The two differ in one place: the rulebook asks for `aria-labelledby` pointing at a `<title>`; the
shipped figures use `aria-label` plus `aria-describedby` → `<desc>`. The outcome is equivalent
and arguably better (the accessible name is a sentence, not the title), but the authorities differ
and the repository only holds one of them.

**Proposal:** commit the rulebook into the review folder, or fold its rules into `HOUSE-STYLE.md`
§ 9, so there is one authority for how a diagram is made.

---

# What passed

The point of a round-3 review is also to record what is *not* broken, so a later session does not
re-open it. Measured across all nine figures:

- **0 labels off the canvas.** The session-31 repairs held.
- **8 of 9 figures are geometrically clean** — no label escapes its box, no label sits on another
  box's border. The ninth is F1.
- **No figure introduces a claim.** Every number in every diagram — 30 in the one-butt figure, 71
  in M-05, 78 in M-08 — was checked against the corpus, and **none is off the shelf**. This is the
  reviewer's rule 7, and it holds across all nine.
- **Accessibility wiring is complete**: `role="img"`, an `aria-label` that names the diagram, an
  `aria-describedby` pointing at a real `<desc>`, a `<title>`, and a focusable scroll region
  labelled "Process diagram — scroll sideways to read it all". One figure per page; marker ids
  unique across all nine (`arrD1`, `arrD2`, `arrM2`…`arrM8`).
- **All nine carry the sources line** ("Where these numbers come from"), with the evidence
  discipline the corpus requires.
- **Contrast passes AA everywhere**: the worst label-to-card pair in the nine is **4.58:1**
  (AA needs 4.5 for body text, 3.0 for large).
- **Typography follows the house style**: Fraunces for the title and the lead, Inter for everything
  else, no monospace anywhere; the kicker tier is letter-spaced caps at 15 units.
- **Connectors are orthogonal.** The only diagonal segments in the nine figures are the arrowheads
  (`M 0 0 L 10 5 L 0 10`) — the connectors themselves are horizontal-then-vertical.
- **The accent stays focal**: 2–5 green labels per figure, marking the reuse arrow or the starting
  material, and nothing else.
