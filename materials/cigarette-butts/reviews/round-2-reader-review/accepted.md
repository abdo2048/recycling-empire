# Round 2 — reader-side review — arbitration (accepted)

**Reviewer:** minimax AI (reader-comprehension pass, read-only), commissioned by the operator 2026-11-30. Input file stored verbatim in this folder as `findings.md` (operator's upload name: `findings-reader-review.md`).
**Reviewed:** live site v0.9.0, corpus commit `7a285a2` (2026-11-30). **Arbiter:** project AI (GLM). **Date:** 2026-12-01.
**Scope check:** the review is presentation/UX only — it re-litigates no evidence and reopens no round-1 verdict. Desk hunt (b) Wayback re-run (≥ 2026-12-16) untouched; no gamma-dose or Belmont re-attempts implied. In scope for merge.

## Verdicts (14 findings)

| # | Finding | Verdict | Arbitration note |
|---|---|---|---|
| R1 | Home page describes the project, not the subject (87 words) | **ACCEPT** | Add a 60–80-word plain standfirst; counts become secondary metadata. |
| R2 | Developer metadata is the first content on every page | **ACCEPT (amended)** | Move, do not delete: metadata/status lines stay available below the summary card or in a collapsed disclosure — the provenance ethos stays intact. Phase-N process text moves out of the lead tiles. |
| R3 | Contradictory status signals (dashboard vs ranking) | **ACCEPT — CONFIRMED** | Verified at commit `7a285a2`: `ranking.md` header still reads "status: draft — Phase 5 output; Phase 7 review rounds may revise" while `material.yaml` is v0.9.0 and the dashboard says round 1 complete and merged. Unify the status string at build time. |
| R4 | Read-depth labels inverted against measured difficulty | **ACCEPT** | Relabel; repoint "short read" at glossary + ranking snapshot; add plain-language leads to the final reports. |
| R5 | No plain-language problem page | **ACCEPT** | Build "The problem in five paragraphs" from shelf sources only; every number keeps its evidence label. No new hunting needed — the scale/bioplastics/litter figures are already anchored (Surfrider FAQ, JAAP 2023, KAB 2026 study). |
| R6 | Health dimension absent as a topic | **ACCEPT with boundary** | Buildable entirely from sources already on the shelf: Moroz toxicity review, toxicants-released-tobacco-waste, Zheng 2025 healthcare microplastics, microplastic-fibers-leachates-2026, Belzagui 2020, Green 2014 (nicotine in urban waters), Torkashvand 2021 (leachate), Moerman & Potts 2011, Roselli 2021, Santos-Echeandía 2021, Dobaradaran 2017/2018. Must state the hazard ≠ risk boundary and keep the metals stop-condition wording unchanged; no product-facing claim (charter). |
| R7 | Search returns shelf records first; misses ordinary vocabulary | **ACCEPT, staged** | Step 1 (cheap): synonym map (Cd ⇄ cadmium, CA ⇄ cellulose acetate, ZWB ⇄ Zero Waste Box, butts ⇄ cigarette filters) + kind-weight so explanation pages outrank source records. Step 2 (bigger builder change, later): index headings/body per section with anchors. |
| R8 | TOC rail paints over Table A NOTE column | **ACCEPT** | Right gutter on `.tbl` equal to the rail width (or drop the rail below 1280 px). |
| R9 | Mobile 14-chip nav cloud before content | **ACCEPT** | Collapse to a "Sections" control; reader path first; State/Log/Migration under "Project internals". |
| R10 | Jargon unexplained at first use | **ACCEPT** | Inline plain-language gloss on dashboard/ranking first uses + links to glossary entries. |
| R11 | Safety framing arrives after the procedure | **ACCEPT — CONFIRMED** | Verified: INV-01's safety block is §8 of 10 sections. Add the three-line "Not a home experiment" banner after every summary card; §4/§8 stay as-is. |
| R12 | Evidence words defined for reviewers, not readers | **ACCEPT** | Plain one-liners next to the formal definitions in the glossary; formal definitions kept. |
| R13 | No audience reading routes | **ACCEPT** | "I'm curious (10 minutes)" + "I'm a student team (this week)" above "Start here"; 5 links each, one-line payoff per route. |
| R14 | WIP text in reader-facing prose | **ACCEPT** | Glossary build note moves to LOG; "1 invented route(s)" pluralization fixed. |

## Corrections to the reviewer (minor)

1. **Flesch figures are directional** (the reviewer's own caveat): the syllable heuristic is approximate — treat the numbers as ordering evidence (which page is harder), not as exact grades.
2. **"No page on the site reaches plain English" is slightly overstated:** the glossary F0–F6 lines and "How to read this ranking" ARE plain English — the review itself lists them as the best reader prose. The accurate statement, which the review's own evidence supports, is that the plain material is **buried**, not absent.
3. **R2 fix amended** as noted above (move, don't delete — metadata remains reachable).

## What this review does NOT do

- It does not challenge any number, verdict or evidence label from round 1; the ranking scores, the mass-balance corrections and the metals stop-condition all stand.
- It does not require any new source, hunt or Wayback run.
- It does not close the INV-01 §10 numeric scores (Feasibility/Safety/Cleanliness/Honesty — currently "—/10"): those belong to a round-2 scoring pass whose rubric the owner sets.

## Implementation order (on operator go)

1. **Quick set** (the reviewer's two-minute table): R3+R2 (builder/templates), R1 (home standfirst), R11 (banner), R4 (relabel), R8 (gutter), R12+R14 (glossary), R9 (mobile nav), R7 step 1 (synonyms).
2. **Content pages:** R5 problem page, then R6 health page (shelf sources only, labels carried, boundary stated).
3. **R13** reading routes on the dashboard.
4. **R7 step 2** search rework.

STATE/LOG version bump rides with the merge commit (session 22).
