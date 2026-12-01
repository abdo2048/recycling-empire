# INV-01 §10 — red-team verdicts

**Status: a proposal for the owner's arbitration. Nothing was pushed; the repository was not edited.**
Written by the external reviewer, 2026-12-01, against INV-01 v0.1 at commit `14b758a` (site v0.10.0), which already contains the merged round-1 corrections (F1 closure, F2 sodium cap, F7 Chemosphere scoping, F8 water relabel, F14 label fixes).

Two artefacts here:
1. **The rubric** (§1) — reusable, so the next invention can be scored the same way. This answers the note left in §10: *"numeric scores deferred — the owner sets the rubric in round 2"*.
2. **The filled §10** (§2) — a drop-in markdown block for `materials/cigarette-butts/inventions/INV-01-split-loop-refinery.md`.

---

## 1. The rubric

**Who scores:** a reviewer who did not write the invention, using the document as published. Scores are a proposal; the owner arbitrates and merges.

**Four axes, each 0–10, higher is better.** The axes are the ones the invention template already names, so nothing new is introduced.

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
3. A claim that is correctly labelled as a prediction is **not** penalised for being unproven — only for being presented as more than it is.
4. No score may be improved by removing a safety note or an evidence label.
5. The four scores never average into a verdict. `## Status` stays `proposed` until something has been run.

---

## 2. The drop-in §10 block

Replace the current `## 10. Red-team verdicts` section with the following. The round-1 record already in the document is kept verbatim; the scores and the claim-by-claim table are appended.

```markdown
## 10. Red-team verdicts (appended by red-team agents — inventors do not fill this)

**Scored by:** external reviewer, 2026-12-01, against this version (site v0.10.0), which already carries
the merged round-1 corrections. **Rubric:** `reviews/round-1-external-attack-review/red-team-rubric.md`
— four axes, 0–10, bands and scoring rules. **These scores are a proposal for the owner's arbitration,
not a merge.**

- **Feasibility 6/10** — every unit operation is a published one (M-01 mill, sieve and float-sink;
  M-02 ethanol polish; M-03 alkaline cook; M-07 pyrolysis at 200 g), so the route is bench-achievable
  at 10 kg and the integration risk is honest rather than hidden. Held back by two numbers that do not
  yet reproduce: the fresh-water demand is `parameter_not_located` (the 83 L is the Stage-B loop
  inventory, not the route's water use), and the CA-in-sink share that sets the sodium band is
  measured nowhere — it is exactly what the first run would settle. Both are cheap to close and both
  sit upstream of any cost estimate.
- **Safety 7/10** — the strongest part of the design after honesty: every hazard class is named with
  a control (nicotine at 35.4 g/L → closed transfer, nitrile, eye protection, never to drain; NaOH and
  HCl → corrosive, add acid slowly, ventilated; ethanol and acetone → fume hood, no ignition; mill
  fines → explosible dust, enclosed and levitated; 650 °C with CO measured at 8% of product gas and
  HCN class unmeasured → qualified facility, 850 °C / 2 s afterburn, CO and HCN monitoring; all
  hazardous streams named). No pressure vessel and no DIY thermal equipment, and the patent's
  100-atm envelope is explicitly not replicated. Deductions: HCN remains unmeasured rather than
  controlled by measurement; the 20% bleed's effluent burden is not quantified anywhere; and §7's
  title, "Home-validation experiments", invites exactly the DIY reading the charter forbids, even
  though five of its six items are bench steps a student could attempt without a partner lab. Retitle
  to "Bench checks (qualified facility)" and the deduction goes with it.
- **Cleanliness 3/10** — the route does not remove the hazard, it moves it. The two product streams
  are gated because cadmium, lead, arsenic and mercury have never been measured in them; S4 is a
  concentrated hazardous solid; S5 char and condensate are assay streams, not products. What the design
  genuinely buys is routing rather than spreading — metals concentrated into a 0.3–0.7 kg stream
  instead of dispersed through the product, and the closed liquor loop that produces no liquid
  effluent — plus destruction of the nicotine at 650 °C, which is measured by analogy from M-07 rather
  than in this route. Nothing is demonstrated, and under the charter nothing may be called clean.
- **Honesty 9/10** — the document states its own limits with unusual precision: it does not claim to be
  an LCA, a TEA or a validated process; every assumption carries a label; the six falsifiers name the
  observation that would kill each claim and falsifier 1 even names a fallback in which the route
  degrades to "M-01 + M-02 with a destructor tail"; the metals claim is framed as a prediction with a
  named test; the round-1 corrections are recorded in the document itself. One wording deduction:
  §0 says the route is "built entirely from verified components", which is true component by component
  and untrue of the combination — the same paragraph concedes the integration is untested. Change it to
  "built entirely from individually verified components; the combination is not verified" and the
  deduction disappears.

### Claim-by-claim verdicts

Verdicts are **held** (accurate as stated and checkable), **wobbled** (stated more strongly than the
evidence supports), **broke** (false as stated) or **new** (the invention's own central claim, which
no source can hold up — it needs a test).

| # | Load-bearing claim | Verdict | Basis | What would settle it |
|---|---|---|---|---|
| 1 | "Every input kilogram is directed into five weighed, assayable streams" | held | The stream table and the weighing plan make it true by construction; the mass-balance diary is item 2 of §7 | one 10 kg cycle with the diary closed |
| 2 | The five-stream mass balance closes at 7.95 kg of the 10 kg feed | held (after round-1 F1/F2) | Recomputed: 5.25 + 2.2 + 0.5 = 7.95, remainder 2.05 kg water. The S2 value now sits at its own band midpoint and S4 is no longer double-counted as "S5 total" | a measured closure within weighing error — the prediction itself is `ai_inference`/`ai_proposal` |
| 3 | "The wet stages do not remove bound metals, so they concentrate in S4 and S5" | held as a prediction | Directionally consistent with the corpus's litter-matrix anchors, and falsifier 4 names the test that would overturn it | ICP-MS on S1, S2 and S4 from the first run |
| 4 | The expected **size** of the concentrated metals | wobbled | No calculation connects the corpus's own litter-matrix anchors (Cd 0.16–0.67 µg/g, Pb 0.65–8.63 mg/kg) to the predicted 0.3–0.7 kg of S4 — so the metals claim has no magnitude, only a direction | a desk calculation: litter metals × 10 kg feed → expected grams of Cd/Pb/As/Hg in S4. Cheap, and it would turn a direction into a number |
| 5 | "Chemosphere 2026 found no complete toxicant mass balance" | held | 37 candidate studies of thermal-conversion routes, scoped after round-1 F7; the review's own "not a systematic search of the entire field" caveat is respected | nothing to settle; the scope is now correct |
| 6 | INERIS (2018) faulted even the best-in-class route for having no pollutant mass balance | held | Verbatim quote from the shelf copy | — |
| 7 | The INERIS incineration envelope (850 °C / 2 s; nicotine decomposes from 247 °C) is adopted for S5 | held, with a limit now stated | Verbatim from the INERIS source. It is a **regulatory minimum for incinerators**, not a validation of this route's furnace, and it speaks to combustion, not to the condensate | HCN and CO measurement at a partner furnace during the first campaign |
| 8 | **One liquor train can serve both the wash water and the cook liquor** | new | The most novel element and the weakest support. M-03's published 7-cycle reuse was of *clarified effluent*; here the train also receives raw wash water, whose COD and nicotine load differ by orders of magnitude. Falsifier 2 is a single 5-cycle drift test | the 5-cycle drift test with COD and nicotine tracked in both feeds (falsifier 2) |
| 9 | The route degrades gracefully: if the sink-pulp test fails, it survives as M-01 + M-02 with a destructor tail | held | Falsifier 1 states the fallback, and it is the most defensible version of the invention | the sink-pulp sheet trial (falsifier 1) — and note that the fallback is a *known* route, so a failure here is not a failure of the project |
| 10 | "Chitosan 0.80 g/L at pH 9 gives 66.6% COD removal" | wobbled | Round-1 F14b: 66.6% is the maximum across the source's chitosan grid; the source's own figure for that exact condition is "up to 65%" | the jar test at the stated condition |
| 11 | Stage B needs 8.3 L/kg, i.e. 83 L per cycle | held, relabelled | Derived from M-01 row 2 (1000 L per 2 h clariflocculation cycle at 60 kg/h) and correctly relabelled after round-1 F8 as a loop inventory. The route's **total** fresh-water demand remains `parameter_not_located` | a water balance across Stages B, D and E — the single cheapest missing number in the document |
| 12 | S4 is 3–7 wt% of the feed | wobbled | An `ai_proposal` with no source behind it, and falsifier 6 admits that above 10 wt% the destructor sizing and the cost argument weaken. It also sets the size of the furnace charge | one weighing run on the collected sludges |
| 13 | The sodium band (NaOAc ≈ 0–0.45 kg/cycle; NaOH ≈ 0–0.22 kg/cycle) | held after round-1 F2 | The band is now capped to what the feed can supply, with the earlier envelope kept as the falsifier | measuring the CA-in-sink share — the one number that closes the whole sodium account |
| 14 | "Stage B/C replicate the ACTIVE Mego disclosure — commercial use needs an FTO check" | held | Correctly hedged; the M-01 patent runs to 2037-05-15 | a legal opinion, not a lab measurement |

### Status after red team

**proposed** — unchanged, and correctly so: nothing in this route has been run. The red team's verdict is
that the *document* is trustworthy (honesty 9/10) and the *design* is testable (feasibility 6/10), while
its output quality is entirely open (cleanliness 3/10). The next move is the metals gate and the two
numbers above it, not a re-reading of this document.
```

---

## 3. Notes for the arbitration

- **Scores are a proposal.** If the owner prefers different axes (for example splitting "cleanliness" into "product quality" and "environmental burden"), the rubric in §1 is written to be adjusted — the reasoning under each score carries independently of the number.
- **The round-1 record in §10 stays.** The bullet list of round-1 verdicts is the audit trail; the new table is the current standing. Do not replace one with the other.
- **Two deductions are wording, not physics.** The §0 "built entirely from verified components" phrase (honesty 9 → 10) and the §7 section title (safety 7 → 8) would change two scores without any new evidence. Both edits are one line each and are worth making before the scores are merged, so the merged numbers describe the document as it then stands.
- **If the owner prefers, this file can be filed as** `reviews/round-1-external-attack-review/inv01-red-team-verdicts.md` and the §10 block merged into the invention by the same session that merges the rubric.
