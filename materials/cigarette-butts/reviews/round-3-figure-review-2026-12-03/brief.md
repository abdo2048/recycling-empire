# Round 3 — the diagram review

**Opened 2026-12-03. Reviewer: the agent. Status: findings written, awaiting the owner's
arbitration. Nothing in the corpus was edited.**

## What was asked

The open item was: *"the two pilot diagrams still need a round-3 reviewer before they land."*

## The premise was out of date

Both pilot diagrams have already landed — not as the pilot files, but re-authored as the
house-style SVG figures and embedded in the corpus:

| Pilot file (2026-12-01) | Shipped as | Embedded in |
|---|---|---|
| `diagram-one-butt-four-parts.html` | `figures/one-butt-four-parts.svg` (43 text nodes vs 29) | `problem.md` + the material dashboard |
| `diagram-inv01-five-streams.html` | `figures/inv01-five-streams.svg` (54 text nodes vs 39) | `inventions/INV-01-split-loop-refinery.md` |

The house style (`template/HOUSE-STYLE.md` § 9) says so in as many words: *"the two shipped
diagrams are the reference"*. The pilot HTML prototypes are **superseded**; landing them would put
two versions of the same diagram on the site. **Finding F0: the pilot files must not land.**

So the useful reading of the item is the one that protects the reader: **review the diagrams that
are actually on the site.** That is what this round did — all nine of them.

## The contract the figures are judged against

- `template/HOUSE-STYLE.md` § 9 — the visual language (in the repository, authoritative).
- The reviewer's own rulebook `visual-language.md` (8 rules, **not in the repository** — see F6).
- `SITE-DESIGN.md` — the components and accessibility contract.
- The build gates: `figure_gate.py` (labels, title/desc, FIG references) and
  `family_code_gate.py` (a code means one thing).

## What was checked, and how

Every figure was measured in headless Chromium with `getBBox()` — 492 text nodes across the nine
figures, each one's box, font, size and colour — and the results were read against the contract:

1. geometry: text inside the canvas, inside its own box, and not on another box's border;
2. claims: every number in every figure checked against the corpus (the shelf), so no diagram can
   introduce a claim;
3. accessibility: `role`, `aria-label`, `aria-describedby`, `<title>`/`<desc>`, the focusable
   scroll region, marker-id uniqueness;
4. house-style furniture: the LEGEND row, the sources line, the kicker tier, the fonts, the
   accent discipline;
5. contrast: every label against the card behind it, AA thresholds;
6. code namespaces: the five F-like namespaces, inside the figure text as well as the prose.

**Result: eight of the nine figures are clean. One has a real defect (F1), and it is the kind the
existing gate cannot see (F2).**
