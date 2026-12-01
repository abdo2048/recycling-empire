# Reader-facing pass — arbitration (owner decisions 1–8, session 23)

**Date:** 2026-12-01 · **Reviewed:** the external reviewer's reader-facing pass (the 7 files in this
folder, verbatim) · **Arbitrated by:** the implementing AI, on the owner's explicit answers.

The owner answered eight questions on 2026-12-01. This file records the verdicts, the corrections
that were applied before merging anything, and the deliberate deviations. The reviewer's files are
kept unmodified; every correction below was applied to the **implementation**, not to these files.

## 1. Owner decisions

1. **Status wording (change set D): YES** — visible status becomes "Reviewed — desk-verified; not
   yet run in a lab." (methods and reviewed documents) / "Proposed — invented, not tested."
   (inventions and proposals); the review-round provenance sentence moves into the collapsed
   metadata. The four-state vocabulary is adopted: proposed / working plan / reviewed / archived.
2. **Dashboard fold (change set A): YES** — the seven "Start here" cards fold into a collapsed
   "Browse every section" under the two routes.
3. **The 9 visible label words: CONFIRMED** — target is the embedded form (label word hidden, claim
   coloured), per the owner's original instruction.
4. **INV-01 §10 scores: one more pass, then what is best** — see §3 below.
5. **Method → family mapping: ADOPTED** — with the corrections in §2; the contested M-03 cell is
   recorded as the reviewer proposed (F5 material incorporation, mechanism F3, batch-01 alias B1-F5).
6. **"The gate" page: ADOPTED** — built this session from shelf sources only.
7. **Old worker:** stays up; the owner will decommission it later from their side. No action here.
8. **Missing diagram sources:** the reviewer delivered PNG renders only (the spec's
   `visual-language.md` and two `.html` diagram files were never delivered). Decision: the
   implementing AI rebuilt both diagrams as inline SVG in the site's own build, using the reviewer's
   renders as the pattern, and wrote the visual-language rules into `template/HOUSE-STYLE.md`
   (§9). No round-trip to the reviewer is needed; his PNGs remain in this folder's provenance
   record as the approved visual reference.

## 2. Corrections applied to the reviewer's package before merging

1. **Fabricated quote (page-rewrites §1.3, row 4) — DROPPED.** The gloss "patron examples are
   64.4 L/kg … computed" quotes text that does not exist in M-01 anywhere; M-01 §3 row 2 actually
   derives ~8.3 L/kg from the disclosed 1000 L / 120 kg cycle (verified). The other five M-01
   glosses were applied; this one was not.
2. **Dangling rubric reference (inv01-section-10 §2) — REPOINTED.** The drop-in cited
   `reviews/round-1-external-attack-review/red-team-rubric.md`, which does not exist. The rubric
   ships in this folder (`red-team-rubric.md`) and INV-01 §10 cites this path.
3. **Chip census (page-rewrites §3.1, spec §1.2) — CORRECTED.** Actual: 23 chips on batch-02, 14
   already embedded, 9 visible-text chips (5 batch-02 + 3 problem + 1 INV-01); the 9 are chips with
   visible text, not "never converted" bare words. The fix direction and the acceptance test were
   still right; the acceptance test reproduces 9 before the fix and must read 0 after.
4. **P2/P4 "no stated basis" (page-rewrites §3.6) — DROPPED as stale.** v0.10.0 already carries the
   file-level input-basis disclosure ("working assumptions with no source (ai_inference)", with the
   2.2–9.4× Cd comparison to the Dobaradaran anchor) in `scientist-inventor-batch-02-proposals.md`
   ("Input basis (round-1 F15b, file-level)"). Nothing to add.
5. **House-style stale claims — FIXED in the adopted copy.** The "current defect" note (metadata
   above content) described the pre-v0.10.0 state and contradicted the spec's own verification;
   §4 listed F3/S1 as already-tooltip'd when the regex did not cover them; §6/CSV row 25 listed
   three status states instead of the four the spec defines. The adopted copy at
   `template/HOUSE-STYLE.md` states the post-implementation reality.
6. **Card-family rule (method-family-mapping §3) — CORRECTED against the registry.** C-01
   (cnr-mask-filters) is wet-chemical and dissolution-based → F3; C-14 (Matteri) is wash-based → F0;
   C-09 (carbon fiber) is thermal/carbonization → F2. Verified not-assignable set: C-03, C-04 (TBD),
   C-08, C-10, C-12, C-18 (blank), M-06 (secret step). The reviewer's list put C-01 and C-09 in the
   wrong rows.
7. **Commit citation — corrected.** The spec and page-rewrites headers say "v0.10.0, commit
   `7a285a2`"; `7a285a2` is the v0.9.0 CI build commit. The v0.10.0 content commit is `14b758a`
   (the reviewer's own other three files cite it correctly).
8. **Small counts.** The CSV holds 57 term rows (58 including the header). INV-01 §7 has five
   numbered items, not six. The ng/g tooltip is reworded in the implemented tooltip table to
   "one part in a billion (1 ng/g = 1 µg/kg)".

## 3. The §10 one-more-pass (decision 4)

Every number and quote in the reviewer's §10 package was re-verified against INV-01 and the shelf
(650 °C, 35.4 g/L, 83 L Stage-B loop + ~17 L make-up, NaOAc ≈0–0.45 / NaOH ≈0–0.22 kg/cycle caps,
CO at 8% of product gas, HCN class unmeasured, 850 °C / 2 s envelope, 100-atm not replicated,
chitosan "up to 65%" vs 66.6% grid maximum, falsifier 1 fallback verbatim, falsifier 6 10 wt%,
§0's "built entirely from verified components", §7's title, closure 7.95 + 2.05 water). All check.

Decision, per the reviewer's own arbitration note ("both edits are worth making before the scores
are merged, so the merged numbers describe the document as it then stands"):

- The two wording swaps are applied to INV-01 first: §0 becomes "built entirely from individually
  verified components; the combination is not verified", and §7 is retitled "Bench checks
  (qualified facility)".
- The scores are merged **as scored** — Feasibility 6, Safety 7, Cleanliness 3, Honesty 9 — with an
  explicit note in §10 that re-scoring the amended text would read Safety 8 and Honesty 10. The
  arbitrator kept the as-scored values deliberately: the corpus does not award 10s to a document
  that still carries an unmeasured hazard class (HCN) and an untested central integration. Scores
  never average into a verdict; §Status stays `proposed`.
- The 14-row claim-by-claim table is merged verbatim (it is the most valuable part: verdict 8 marks
  the unified liquor loop as **new**, which is the honest reading of the M-03 precedent).
- The rubric ships as a real file in this folder and is referenced by future inventions
  (recommendation 2.5 adopted).

## 4. Deliberate deviations from the reviewer's spec (with reasons)

1. **Bare `stage` and `round` words are NOT auto-glossed.** "Stage B/C/D/E" in INV-01 means a
   process stage, while glossary "stage" means a step inside batch-01 — a tooltip would state the
   wrong meaning on the invention page. Same polysemy risk for bare "round". `batch-01`, `batch-02`,
   `round-1`, `round-2` ARE glossed. (Spec change set C listed stage/round.)
2. **A label standing alone in a table cell renders as a coloured dot with the tooltip** (word
   hidden for screen readers via aria-label, visible in print). The spec's "small coloured chip"
   would have kept the bare word visible and failed the acceptance test; an empty cell would have
   lost the signal entirely. One cell on INV-01 §3 (the S4 row) uses this form.
3. **Per-document versions stay `v0.1`** (consistent with rounds 1–2, which also kept them);
   recommendation 2.7's one-source-of-truth version stamping is recorded as future work in STATE.
4. **Pilot scope.** The three pilot rewrites (M-01, INV-01, batch-02) are applied; extending the
   lead template to M-02…M-08, the ranking and the reports (the reviewer's week-2) is queued in
   STATE as the next session, not done unreviewed here.
5. **Reviewer's week-3/4 items partially brought forward:** "The gate" page is built now (owner
   decision 6); the remaining seven method diagrams stay queued.
6. **Rubric and §10 filing location:** this folder (`reviews/reader-facing-pass-2026-12-01/`) rather
   than `reviews/round-1-external-attack-review/`, because the scoring happened in this pass; the
   round-1 folder keeps its own record untouched. INV-01 §10 cites this folder by full GitHub URL so
   the link resolves from the built site.
7. **Tooltip wording deltas from the CSV:** row 22's "round" tooltip is faithful to the glossary but
   the site also says "review rounds" in provenance lines; the implemented tooltip covers both
   senses. Row 25 implements the four states. Row 56 is reworded (see §2.8).

## 5. Verification gate for this merge

The acceptance checklist (spec §3) is the gate: one entry block; visible label words = 0 on every
built page outside the four vocabulary pages; tooltips on M/INV/C/P codes, F0–F6 families, S1–S5
streams and the term list; no "draft" in reader-visible text; the two pilot diagrams render at
1440 px and 390 px; and a numeric diff proving no evidence number changed except where the pilot
rewrites say so.
