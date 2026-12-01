# Red-team rubric — four axes for scoring an invention's §10

**Authored:** 2026-12-01, by the external reviewer, for the INV-01 §10 scoring delivered in this
pass (`inv01-section-10.md`). Adopted by owner arbitration the same day (see `arbitration.md` §3).
**Applies to:** every invention's "Red-team verdicts" section, from INV-01 on — recommendation 2.5:
the next invention arrives with its four scores already filled by someone who did not write it.

**Who scores:** a reviewer who did not write the invention, using the document as published.
Scores are a proposal; the owner arbitrates and merges.

**Four axes, each 0–10, higher is better.** (The four axes are the ones INV-01's §10 score line
already names — Feasibility / Safety / Cleanliness / Honesty.)

| Axis | The question it answers | A high score looks like |
|---|---|---|
| **Feasibility** | Could a qualified lab do this, as written, with the equipment and effort implied? | every unit operation is published, the integration is either demonstrated or has a cheap first test, and the numbers a cost estimate needs are present or labelled |
| **Safety** | Does the design control the hazards it creates? | every hazard named, a control for each, no step that needs equipment the team must not operate, and the residual unknowns stated rather than assumed away |
| **Cleanliness** | How much headroom is there toward a usable, non-hazardous output? *(the charter forbids the word "clean" as a claim; this scores the design's headroom, not a product claim)* | the output stream is demonstrably low in the things that matter, and the route destroys or concentrates rather than merely transferring the hazard |
| **Honesty** | Does the document represent the strength of its own evidence accurately? | every claim carries the label it deserves, limits are stated in the document rather than inferred, and a reader who checked would not be surprised |

**Bands.**

| Score | Meaning |
|---|---|
| 9–10 | nothing outstanding; would survive external review unchanged |
| 7–8 | minor gaps, each with a named test that would close it |
| 5–6 | workable in principle, with material open questions |
| 3–4 | significant unknowns or internal tensions |
| 1–2 | not actionable as written |
| 0 | not a route |

**Scoring rules.**

1. Score the **document**, not the idea. A good idea badly specified scores badly on feasibility.
2. Every deduction must name the sentence, table row or gap that caused it.
3. A claim that is correctly labelled as a prediction is **not** penalised for being unproven —
   only for being presented as more than it is.
4. No score may be improved by removing a safety note or an evidence label.
5. The four scores never average into a verdict. The invention's `## Status` stays `proposed`
   until something has been run.
6. If wording deductions are fixed before the scores are merged, say so explicitly in the merged
   §10 block: record the as-scored values **and** what a re-score of the amended text would read
   (this is what INV-01 §10 does — scores 6/7/3/9 as scored; 8 and 10 on the amended text).
