# Review brief — design pass — external design/visual reviewer

Material: cigarette-butts | Version under review: v0.19.0 | Date: 2026-12-04
Reviewer: an external AI agent running the `webapp-testing` and `design-critique` skills against the
deployed site, with read access to this repository. It did not edit the material: its findings were
returned to the owner and arbitrated in `accepted.md`.

## Scope — what was read

The deployed site (`https://abdo2048.github.io/recycling-empire/`, served from `docs/` at v0.19.0):

- the material dashboard, ranking, methods index, M-01 … M-08, INV-01, problem, health, the metals
  gate, the ICP-MS plan, glossary, sources index and inventions index
- all nine process diagrams (`materials/cigarette-butts/figures/*.svg`) as rendered at 1440 px and
  390 px, and the builder/CSS that embeds them
- the builder's figure embedding, the table wrapper, and the reading path

Explicitly out of scope, by owner decision (the site is shared with a small group of friends, not
published to the general public):

- SEO, Open Graph, canonical URLs, sitemaps
- accessibility work beyond what already ships: ARIA wiring, screen-reader definitions, keyboard
  paths
- research content: claims, labels, numbers and citations belong to the round-1/round-2 review
  protocol, not to this pass

## Questions (bounded; answer all)

1. Can a reader who arrives asking *which route do we try first* reach that answer without scrolling
   past everything else? Where exactly does the decision content sit, in pixels from the top?
2. Does any page's layout defeat its own content — nested scrolling, figures that cannot be read in
   place, ordering that delivers the qualification after the claim?
3. Are the nine diagrams deliverable as drawn? If not, is the fault in the drawing, in the
   container, or in the affordance (does the reader know the region scrolls)?
4. Is a Mermaid-based rendering pipeline a better medium for these diagrams than the authored SVGs?
5. What would add understanding that prose cannot — specifically, figures from the source PDFs in
   the `butt-lab` archive?

## Output format (findings.md)

Numbered items, each with: type (challenge | correction | addition), severity (high | medium |
low), the exact page/file/section affected, the measurement or evidence, and a proposed fix naming
the file it would change.

Rules: measure, do not eyeball; every finding needs a measurement or a citation from the repository;
no style-only notes; keep the findings to about three pages.

## After the review

The owner marks items accepted / rejected / deferred in `accepted.md`; accepted items merge into the
material; the version bumps in `STATE.md`; the evidence labels and the metals stop-condition bind
every recommendation, including layout ones that touch a claim's placement.
