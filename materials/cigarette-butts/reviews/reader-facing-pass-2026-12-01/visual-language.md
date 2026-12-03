<!-- Provenance: the reviewer's own rulebook for diagrams, written 2026-12-01, committed
     verbatim in session 36 so the repository holds ONE authority for how a diagram
     is made. Where it differs from HOUSE-STYLE.md section 9, section 9 wins (the
     house style is the later authority and the round-3 figure review merged its
     rules into it). The two pilot diagrams this file describes have since landed
     as figures/one-butt-four-parts.svg and figures/inv01-five-streams.svg, and
     seven more were added after them - see HOUSE-STYLE.md section 9. -->

# Visual language — diagrams for the material pages

*Written 2026-12-01. Two diagrams are built as pilots; this file is the rulebook the other AI follows to extend them.*

---

## 1. Why diagrams at all

The site currently has **zero images across 133 pages**. For a field whose methods are *processes*, that is the single biggest gap between the corpus and a reader: the words describe a sequence of tanks and temperatures, and nothing shows the sequence.

The pilot is two diagrams, deliberately chosen because they answer the two questions a reader asks first:

| Pilot file | Question it answers | Where it belongs |
|---|---|---|
| `diagram-one-butt-four-parts.html` | "What is a cigarette butt made of, and why is it hard?" | the material dashboard (Overview) and the new problem page |
| `diagram-inv01-five-streams.html` | "Where does everything go, and what is blocked?" | the INV-01 page, under the summary card |

Both are **standalone HTML with inline SVG** (no external assets, no build step) — they can be dropped into the site's `docs/` tree and linked from the markdown like any other page.

---

## 2. Tokens — taken from the site, not invented

Extracted from `docs/assets/style.css` so a diagram can never drift from the page it sits on.

| Role | Value | Use |
|---|---|---|
| paper | `#FBFAF7` | page background |
| card | `#FFFFFF` | node fill |
| ink | `#1F2A24` | primary text, node strokes |
| ink-soft | `#5C6B62` | secondary text, connectors, arrowheads |
| line | `#E5E2D9` | hairline borders, legend rule |
| accent | `#0E7C4A` | the one focal element per diagram; the reuse arrow |
| accent-ink | `#0A5D38` | accent text |
| gate-bg / gate-line / gate-ink | `#FDF3E7` / `#E4B85C` / `#9A5B14` | anything the metals gate blocks |
| type | Fraunces (display), Inter (everything else) | **no monospace anywhere** — the site's no-mono rule applies to diagrams too |

The gate colours are already the site's language for "blocked". A diagram that uses amber for anything else breaks that.

---

## 3. The rules a diagram must obey

1. **One focal accent per diagram.** In the five-streams diagram the accent is the reuse arrow; the gated streams are amber because they are blocked, not because they are focal.
2. **Orthogonal connectors only.** Every connector is horizontal-then-vertical with rounded corners. No diagonal lines between boxes.
3. **Every connector is traceable.** No connector crosses another connector; no connector passes behind a box that is not its endpoint; two connectors leaving one box leave from different points.
4. **Labels never touch their line** — 6–10 px of clear space between a label and the arrow it describes.
5. **Text inside a node, never outside.** If a label does not fit, the node gets bigger — it does not get a callout.
6. **Every diagram carries its sources.** A short line under the SVG naming the document, section or table each number came from. A diagram is an evidence display; it inherits the corpus's evidence rules.
7. **A diagram may not introduce a claim.** It may only arrange claims that are already on the shelf, each with its label.
8. **Accessible by construction:** `role="img"`, `aria-labelledby` pointing at a `<title>` and a `<desc>` that describes the content in words, `<title>` as the first child of the `<svg>`, and ids prefixed per diagram.

---

## 4. Extension plan — the remaining seven

One process diagram per method, plus the two already built. Each follows the same grammar: **input → the stages as boxes → the outputs as boxes**, with the gate shown wherever a product is blocked.

| Page | Diagram to build | Nodes | The one thing it must show |
|---|---|---|---|
| M-01 | water wash | mill/sieve → float-sink → 3 wash tanks → clariflocculation → dry → mill | that the filter floats and the paper sinks, and that the water is recycled in a loop |
| M-02 | solvent polish | water → ethanol ×2 → acetone film | which stage is solvent, which is water, and where the spent solvent goes |
| M-03 | alkaline cook | butt → NaOH cook 3 h → filter → pulp + dark liquor → acid → chitosan → reuse | the closed liquor loop, with the COD plateau marked |
| M-04 | dry thermal | mill → extrude 180–240 °C → pellet | that the off-gas is the unresolved hazard |
| M-05 | supercritical CO₂ | 300 bar autoclave → separator → fibre + concentrate | the pressure class, marked as the reason it is partner-facility-only |
| M-06 | TerraCycle route | collect → ship → sort → compost + pelletise → product | where the material actually goes today, including the storage backlog |
| M-07 | pyrolysis | 200 g fixed bed → oil / char / gas → scrubbing | the three product fractions and where the nicotine goes |
| M-08 | fired bricks | butts + clay → dry → 1050 °C → brick → leach + PAH tests | the only route that passes a metals gate — show the tests as boxes |

**Order of work:** M-03 and M-08 first (the two routes a student is most likely to try, and the one with a gate), then M-01, then the rest.

**Do not build a diagram for a page that has no process to show** (registry, sources index, log, state). A diagram is for a process, not for a list.

---

## 5. Two ideas that were rejected, and why

- **A single mega-diagram of all nine routes.** It would need nine process chains at once and would be unreadable at any size. One diagram per route, linked from the route's own page.
- **Illustrated "photos" of the process** (generated images of a lab). They would look authoritative and prove nothing, and the corpus's whole discipline is that no experiment was performed. If an illustration is wanted later, it must be a diagram of a *documented* process, labelled as such.

---

## 6. Where the diagrams live and how they are linked

Proposed placement (the other AI implements):

```
docs/materials/cigarette-butts/figures/one-butt-four-parts.html
docs/materials/cigarette-butts/figures/inv01-five-streams.html
```

- Each carries a `<title>` and a `<h1>` so it can be opened on its own.
- Linked from the markdown as a normal page link: `[What a cigarette butt is made of](figures/one-butt-four-parts.html)`.
- The build script's `rewrite_links` already converts relative `.md` links to site pages; a link to a
  `.html` file inside the material folder should be left as a relative path to the built figure.
- A print stylesheet should keep the SVG at full width with `overflow-x: auto` on the container —
  the SVG has a `min-width` so it scrolls rather than squashing on a phone.
