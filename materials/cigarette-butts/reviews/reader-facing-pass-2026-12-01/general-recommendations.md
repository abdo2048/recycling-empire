# My recommendations, in general

**Written 2026-12-01** by the external reviewer, after three passes over this corpus (round-1 adversarial source review, round-2 reader-side review, and the INV-01 red-team + taxonomy work). No repository file was changed.

---

## 0. The diagnosis in one paragraph

**The evidence is stronger than the communication.** The cigarette-butt corpus is, as far as I have seen, the most carefully labelled piece of desk research on this subject anywhere: 125 sources, four evidence labels applied clause by clause, a metals gate that stops the work where the science stops, a falsifier ledger on the invention, and two independent adversarial review rounds that found real defects and got them fixed. What it does not yet have is a reader. Every problem I have found in three passes has been a **translation** problem — the makers' vocabulary, the makers' process, the makers' status strings — not an evidence problem. That is a much better problem to have, and it is also the one that a project can quietly keep postponing, because more sources feel like progress.

---

## 1. The three things that matter most

1. **Finish the translation layer** (the spec and pilot package now delivered). Every remaining reader complaint traces back to it.
2. **Make the metals gate the spine of the site, not a disclaimer.** It is the most interesting and most honest thing the corpus has, and right now it is a banner. It should be the site's argument: *here is the one measurement that unlocks everything, and here is exactly what to measure.*
3. **Close the units-vs-tonnes gap** (desk hunt (b), window opens 2026-12-16). After the reader work, this is the corpus's most embarrassing remaining hole: the headline civic number (261,000 lb, 118.4 t) and the physics (≈52 t at 0.20 g/butt) still describe the same tonnage in two incompatible ways, and the whole "collection binds" argument rests on which one is right.

---

## 2. Strategic recommendations

### 2.1 Spend on translation, not on more sources
The corpus grew from 50 to 125 sources in three days while readability problems persisted and were only found by reading it as a stranger would. That is the failure mode of a knowledge base without a reader: more sources, more labels, more pages, no more understanding. **Recommendation: freeze new source classes until the reader-facing layer is done**, then reopen. Exception: the KAB grantee weight reports, because they close a specific open question rather than adding breadth.

### 2.2 The metals gate should carry the site's argument
Right now the gate appears as a stop-condition banner and as a column in the ranking — both correct, both quiet. But the corpus's real story is: *the field's best methods all fail at the same point, and that point is a measurement nobody has made.* That is a strong, specific, honest thesis, and it is the sentence a medical student or a policy reader will remember. **Recommendation: a "The gate" page** that explains what has and has not been measured (with the corpus's own litter-matrix anchors and their limits), what would lift it, what it would cost, and why the top three routes are blocked at the same wall. The ranking's "How to read this ranking" already says this better than any other page on the site — give it a page.

### 2.3 One measurement unlocks more than any other work
**ICP-MS on the local feedstock and on first-run product streams** would (a) lift or confirm the metals gate, (b) convert the metals *prediction* into a magnitude (my red-team finding on INV-01 claim 4), (c) unblock two of the five INV-01 streams, (d) allow product-facing work for the first time, and (e) give the corpus its first measured mass balance in the field's history. Everything else on the shelf is desk work that ends in the same place. **Recommendation: make this the site's headline next step**, and consider the route's first run as the project's next milestone rather than another reading round.

### 2.4 The framework should be genuinely reusable — and it nearly is
The user's own ambition — the same system applied later to textiles and other recyclables — is already 80% built: `materials/<slug>/` with a charter, action plans, a ranking, an invention, a sources shelf, a state file and a log, plus a builder that renders it. The codes (`M-xx`, `C-xx`, `P-x`, `F-x`, `S1–S5`) are material-agnostic by design.

What is **not** reusable is the vocabulary that leaked into reader-facing text: *batch, stage, round, gap-closing, red-team panel, shelf, artefact, desk research, synthesis*. Those belong to the process, not to the material, and they should live only in the state/log pages — which already exist for exactly that audience.

**Recommendation: make the material-agnostic part explicit.** Four things are identical for every material and should be templated, not re-authored: the four evidence labels, the metals-style stop-condition mechanism, the ranking rubric (cost / small-scale feasibility / safety / evidence / product usefulness / legal), and the page anatomy (lead → banner → content → next → collapsed metadata). The only material-specific parts are the source shelf, the action plans and the invention. That is a two-day refactor of the builder and it turns "a website about cigarette butts" into "the Recycling Empire method", which is what the project wants to become.

### 2.5 Adopt the red-team rubric for every future invention
§10 existed with a blank score line and no rubric for three sessions. That is a small process hole with a disproportionate effect: an invention without a score line looks unscored rather than un-scored. The rubric delivered alongside the INV-01 verdicts (§1 of `inv01-section-10.md`) should become a template requirement, so the next invention — a new batch, a candidate hypothesis promoted to a route, or the textile equivalent — arrives with its four scores already filled by someone who did not write it.

### 2.6 Keep the honesty machinery — it is the asset
The four labels, the metals gate, the "no clean/safe/validated claims" footer, the falsifier ledger, the "this is a balance statement, not a mass deficit" discipline, and the recorded corrections to your own work — that is what makes this corpus worth more than the average literature review. Every round of review has made it more honest, and nothing in the reader pass should cost it a single label. **Recommendation: never let readability work delete or soften an evidence label, a safety note, or a "we do not know" sentence.** The pilot package obeys this rule and the acceptance checklist tests it.

### 2.7 Version discipline
The site's version label lagged its content twice (v0.8.1 shown while the content was v0.8.6; then v0.10.0 with per-document versions still reading v0.1 and "draft"). Small thing, disproportionate effect: the version string is the one number a reviewer checks first. **Recommendation: one source of truth** — `material.yaml` stamped by the build from `STATE.md` — and per-document versions labelled as *document* versions so they are never confused with corpus versions.

### 2.8 Do not decommission the old worker yet
The operator called it "easy to do later", and it is — but it should be *later*, after a reader who is not the author has navigated the new site without getting lost. The worker is the fallback if the new IA confuses people, and it still serves the butt-lab-era URLs. **Recommendation: keep it up for one release cycle after the reader pass lands, then decommission.**

---

## 3. A 90-day order of operations

| When | What | Why this order |
|---|---|---|
| **Week 1** | Apply the spec: merge the reading path, the label builder fix, the status wording, the code/tooltip layer | nothing else matters until a reader can follow a page |
| **Week 2** | Apply the three pilot rewrites, then run the same template over the remaining five M-plans, INV-01 and the ranking | the house style is proven on three pages before it is spread |
| **Week 3** | "The gate" page + link the health page from the home page and dashboard | the two highest-value pages for the two audiences exist now; they are just not visible |
| **Week 4** | The remaining seven method diagrams | the visual language is set by two pilots; the rest is production |
| **Ongoing** | ICP-MS plan (design, sampling, costs, qualified lab) and the KAB hunt from 2026-12-16 | the two measurement threads; neither waits on the site |
| **After** | Framework extraction: template the material-agnostic parts, then stand up the second material (textiles) as the proof | the reuse claim is only credible after a second material runs through it |

---

## 4. Where I would push back

- **On more registry cards.** The registry has 30 entries and 22 are scored; the ranking already shows that the 22 carry far less information than the 8 full plans. Adding cards adds rows, not knowledge. Score the 8 and deepen them before widening.
- **On the vocabulary reaching readers.** "Batch", "stage", "round" and "gap-closing" are process words. They are fine in the log and wrong on a method page. The glossary can keep them for the AI-reader section; the reader pages should not.
- **On the order of work.** The project's instinct has been to gather before communicating. For a corpus that will be judged by whether a student can act on it, communicating is the smaller risk — the evidence is not going to be re-argued by a reader.
- **On the "framework for other materials" claim.** It is true in the code and not yet true on the site: the reader-facing vocabulary is cigarette-butt-shaped in places ("megot" is a company name; "the four parts of a butt" is a cigarette-butt fact). The second material will expose every place the template has been quietly specialised. That is worth discovering on textiles deliberately rather than by accident.

---

## 5. Limits of this recommendation

- It is written by a reviewer who has read the corpus and the site but has never run any of the chemistry. Nothing here substitutes for the team's own judgement about what is safe and feasible to attempt.
- The Flesch readings and jargon counts are directional, not authoritative; they were used to locate problems, not to set targets.
- Every claim about what the corpus contains was checked against the tree at commit `14b758a` on 2026-12-01; the corpus moves fast, so re-check before acting on specifics.
- I have no GitHub access from this environment, so all of the above is a handover, not a merge.
