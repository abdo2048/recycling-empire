# The ICP-MS plan — the test that lifts the metals gate

```
id: icp-ms-plan
name: "ICP-MS metals characterization — feed, first-run products and concentrates"
family: measurement
priority: true
status: proposed
version: v0.1
sources: []
```
(Keep the block above as the file's metadata; the site builder reads it.)

This is the plan for the one measurement every recycling route here is waiting on: a trace-metal
test that tells us how much cadmium, lead, arsenic and mercury ends up in a recovered product. It
fixes the samples, the equipment and the pass rules before any lab work. It does not report
results — nothing has been run; the predicted numbers come from litter studies, not local
material.

## 0. Summary card

**What it does.** One test — run on feed and on a route's first-run output streams — decides
whether the metals stop-condition can lift for that route, and delivers the field's first
measured metals mass balance for a cigarette-butt recycling process.

**How it works, step by step.**
- **Dry, mill and homogenize** the feedstock and every stream to be assayed, with a moisture
  split so results can be reported on a dry basis.
- **Digest** each solid in hot concentrated acids inside a sealed microwave vessel; preserve the
  water streams acidified.
- **Read** the four gate metals — plus chromium, nickel and selenium — on an ICP-MS (the routine
  trace-metal test that reads amounts down to parts per billion); run mercury on a separate
  aliquot by thermal decomposition, because mercury evaporates out of acid digests.
- **Close the mass balance**: each stream's weighed mass × its measured concentration, summed
  against the feed.

**How well it is proven.** The instrument and the standard methods are routine, accredited
commercial practice — nothing invented. The sample masses, quality-control windows and decision
rules in this plan are proposals authored at a desk; the lab's own accredited procedures govern
wherever they differ.

**What could go wrong.** Sampling contamination or a bad digestion invalidates results quietly —
blanks, spikes and certified reference materials are in the plan to catch exactly that. Mercury's
documented litter levels sit close to what routine instruments can see, so its margins are the
thinnest in this plan (§5).

**What a team would do next.** Take the sample table (§4) to an accredited commercial lab, get
quotes, and run the feed first — it needs no processing line at all.

## 1. Why this test comes first

The charter's metals stop-condition binds every page on this site: Cd/Pb/As/Hg uncharacterised
means the route is on hold for product-facing work. [S1] It is the wall every route shares — the
ranking's test-first list opens with this exact assay, with the analyte list and sample classes
already fixed there. [S8] The gate page records what is known (metals in **litter**) and what is
not (metals in any **product**): the litter anchors come from two peer-reviewed studies of butts
collected from beaches, and no published recycling study includes a metals assay of its own
product. [S3] [S4] [S2]

Measuring is the cheapest experiment that changes the most. The gate page lists the five
consequences — lift or confirm the gate for the assayed route, turn the concentration prediction
into a magnitude, unblock the invention's gated streams if they pass, deliver the corpus's first
measured mass balance, and set the disposal plan for the waste streams. [S6] This plan is the
protocol for all five.

Ties, verbatim from the ranking's test-first item 1: the charter stop-condition; M-01 row 11,
M-02 row 9, M-03 row 8, M-04 row 10, M-05 row 6, M-06 row 10, M-07 row 4; INV-01 falsifier 4.
[S8] Each of those rows names ICP-MS as the test that closes its gap; this page makes one
protocol out of the nine.

## 2. What is measured, and why these analytes

**The four gate metals — mandatory.** Cadmium (Cd), lead (Pb), arsenic (As), mercury (Hg). The
stop-condition names exactly these four. [S1]

**Three riders — nickel (Ni), chromium (Cr), selenium (Se).** The ranking's test-first item
already fixes this set: "ICP-MS (Cd, Pb, As, Hg + Cr, Ni, Se)". [S8] The 2017 litter study also
anchors Ni in beach butts; Cr and Se have no litter anchor in the corpus at all — the feed run in
§4 would give the project its first numbers for them. [S3]

**Five enrichers — free with the same run.** The 2017 study also reports iron (Fe), copper (Cu),
zinc (Zn) and manganese (Mn) in the same butts — copper's 4.29–12.29 µg/g overlaps lead's
0.65–8.63 mg/kg, while iron's 79.01–244.97 µg/g runs 118–1,531× cadmium's 0.16–0.67 µg/g
(computed from [S3]); measuring them costs nothing extra once the instrument runs, and their
higher masses make the mass balance (§7) easier to close. [S3]

**Standard methods, named so the team and the lab speak the same language.** The selections below
are `ai_inference` — mainstream, accredited choices, not the only ones; the lab's own
accreditation governs:

- **Digestion of solids:** microwave-assisted acid digestion in sealed vessels
  (HNO3 + H2O2 chemistry) — the class of method standardised as EPA 3052. [S9]
- **Determination by ICP-MS** (inductively coupled plasma mass spectrometry — a plasma rips the
  sample's atoms apart and the instrument weighs the individual ions): EPA 6020B / ISO 17294-2.
  [S9]
- **Mercury, separate aliquot:** direct thermal decomposition with gold amalgamation and atomic
  absorption readout (EPA 7473, "direct mercury analyzer" instruments), chosen over acid-digestion
  ICP-MS because mercury volatilises during digestion and remembers its way back through the
  instrument. An ICP-MS lab that stabilises digests with gold and proves a low mercury reading can
  substitute. [S9]

Two instrument notes that matter for this matrix, both `ai_inference`:

- **Arsenic reads at the same mass as a chlorine artefact** (mass 75; the plasma's argon pairs
  with chlorine to imitate arsenic). The instrument must run a collision/reaction cell mode
  (helium is the common one) to separate them — a standard capability, but it must be specified,
  or arsenic results come back inflated.
- **Mercury carries over between samples** (it adsorbs to tubing and elutes slowly). A gold
  rinse solution between samples is the standard countermeasure.

## 3. Expected magnitude — the desk calculation before the lab runs

The corpus's concentration prediction currently has a direction but no size (INV-01 falsifier 4
asks exactly for this calculation). [S6] Here it is, computed: multiply the documented litter
concentrations by a 10 kg feed — the bench scale of the invention. Every number inherits the
litter studies' wet-basis caveat (they published as-collected material; moisture unstated). [S3]
[S4]

| Metal | Documented in beach litter | Expected in 10 kg of feed | Basis |
| --- | --- | --- | --- |
| Cd | 0.16–0.67 µg/g | 1.6–6.7 mg | `source_supported` range [S3] × feed mass |
| As | 0.12–0.48 µg/g | 1.2–4.8 mg | `source_supported` range [S3] × feed mass |
| Pb | 0.65–8.63 mg/kg | 6.5–86.3 mg | `source_supported` range [S4] × feed mass |
| Hg | 0.0025–0.08632 mg/kg | 0.025–0.863 mg | `source_supported` range [S4] × feed mass |
| Ni | 1.13–3.27 µg/g | 11–33 mg | `source_supported` [S3] |
| Cu | 4.29–12.29 µg/g | 43–123 mg | `source_supported` [S3] |
| Zn | 6.39–21.17 µg/g | 64–212 mg | `source_supported` [S3] |
| Mn | 38.29–123.1 µg/g | 383–1,231 mg | `source_supported` [S3] |
| Fe | 79.01–244.97 µg/g | 790–2,450 mg | `source_supported` [S3] |
| Cr | not anchored | — | `parameter_not_located` (first measured here) |
| Se | not anchored | — | `parameter_not_located` (first measured here) |

The multiplication itself and every range column are `ai_inference`: arithmetic on the shelf
numbers (computed, shown), under one explicit transferability assumption — `ai_proposal`: **beach
litter from the Persian Gulf approximates local feedstock within roughly an order of magnitude.**
It may not: local smoking mixtures, climates and collection streams differ. That assumption is
precisely what the feed measurement in §4 tests, which is why the plan measures the feed first and
lets its numbers supersede this table. [S3] [S4]

What the table already says, before any lab runs: the gate metals ride at milligram scale against
a 10 kg batch — small enough to miss, large enough to matter for a product claim — and the four
gate metals together are predicted at roughly 9–98 mg per 10 kg feed, i.e. under 0.001 wt% of the
feed even at the ceiling. [S6]

## 4. Samples — what to collect, how much, how kept

Order matters: **the feed first** (it needs no processing line), then the first-run streams of
whichever route the team runs. The classes below are the ranking's list, made concrete. [S8]
Every mass, container and preservation step is `ai_proposal` — standard trace-metal practice, not
lab law; the lab's sampling handbook governs.

| # | Sample | What it is | Amount | Container / keeping | Replicates |
| --- | --- | --- | --- | --- | --- |
| SMP-1 | Raw feedstock | dried, milled whole butts, homogenized | ≥200 g | HDPE jar, ambient | 3 independent digests |
| SMP-2 | Moisture split | same homogenate, separate aliquot | ≥10 g | sealed vial | 2 (oven 105 °C to constant mass) |
| SMP-3 | Product — recovered cellulose acetate | the washed filter powder (water-wash route) or polish output | ≥50 g | HDPE jar | 2 |
| SMP-4 | Product — paper pulp | the sink-stream pulp, as drained | ≥100 g as-received | HDPE jar, ambient | 2 (+ moisture split) |
| SMP-5 | Concentrate — clarifier/recycler sludge | the solids the wastewater stream leaves behind | ≥50 g | glass jar, ambient | 2 |
| SMP-6 | Concentrate — pyrolysis char | only if a thermal route runs | ≥50 g | HDPE jar | 2 |
| SMP-7 | Spent process water | composite of wash tanks over one run | ≥500 mL | HDPE bottle, acidified to pH < 2 with HNO3 | 2 |
| SMP-8 | Fired and unfired brick specimens | only if the brick matrix runs on local feed | per leach protocol | per leach protocol | per leach protocol |

The sample codes are **SMP-1 … SMP-8** ("sample"). Until 2026-12-03 they were single-letter
codes — feed, product, concentrate, water, brick — and every one of them already meant something
else on this site: the F-codes are the [method families](glossary.html#the-seven-method-families),
the P-codes are the batch-02 proposals, the C-codes are the registry cards, and the B-code is the
batch-01 family prefix. A sample code that can be read as a method family is a code that will be
misread.

Notes, each `ai_proposal`:

- **Mill to under 0.5 mm and mix thoroughly** before sub-sampling — trace metals hide in the fines
  (the ash fraction), and a non-homogenized jar gives two different answers from the same batch.
- **Do not grind in metal equipment that sheds the analytes** (hardened-steel blades carry iron,
  and chromium steel carries its namesake); ceramic or tungsten-carbide milling surfaces are the
  clean choice for the gate metals.
- **The invention's five streams** map onto this table as: its recovered-filter stream → SMP-3, its
  pulp stream → SMP-4, its concentrated-hazardous-solids stream → SMP-5, its char stream → SMP-6, its
  process liquor → SMP-7. Sampling those five on the invention's first run is what lets §7 close a
  mass balance around the whole route. [S6]
- **SMP-8 extends the one published precedent**: M-08's fired bricks are the corpus's only
  ICP-MS-assayed fired product; the plan's brick row repeats that assay on the team's local feed.
  [S7]
- **Blind duplicates**: the lab should receive the replicate aliquots unlabelled as replicates,
  coded by the team, so the lab cannot unconsciously match them.

## 5. How sensitive must the test be — the detection-limit arithmetic

Routine solution-phase detection limits for these elements on a modern ICP-MS in collision mode
are around 0.001–0.05 µg/L of digest `ai_inference` (instrument- and lab-specific; the lab's own
verified MDL governs). With 0.5 g digested into 50.0 mL, every 1 µg/g in the solid becomes
10 µg/L in the solution — arithmetic, shown: (0.5 g × 1 µg/g) / 0.050 L = 10 µg/L. So the solid
equivalent of a routine solution limit is ~0.1–5 ng/g. The requirement this plan sets, and the room
it leaves against the documented litter levels:

| Metal | Required solid-basis MDL | Documented litter floor–ceiling | Headroom below floor | Detect 10% of floor? |
| --- | --- | --- | --- | --- |
| Cd | ≤ 5 ng/g | 160–670 ng/g | 32–134× | yes |
| As | ≤ 5 ng/g | 120–480 ng/g | 24–96× | yes |
| Pb | ≤ 5 ng/g | 650–8,630 ng/g | 130–1,726× | yes |
| Hg | ≤ 1 ng/g | 2.5–86 ng/g | 2.5–86× | not at MDL 1 — needs ≤ 0.25 ng/g |
| Ni/Cu/Zn/Mn/Fe | ≤ 5 ng/g | 1,130–244,970 ng/g | ≥ 226× | yes |
| Cr, Se | ≤ 5 ng/g | no anchor (§3) | — | first anchors come from the feed run |

Computed from the litter anchors [S3] [S4] and the 1 µg/g → 10 µg/L digestion arithmetic —
`ai_inference`. The honest catch is mercury: the plan's MDL 1 ng/g sees the documented litter
floor 2.5× over, but seeing one tenth of that floor needs a direct-mercury-analyzer-class
instrument (§2). If the lab's mercury MDL sits above 0.25 ng/g, the mercury result for a clean
product may legitimately read "< MDL" — and that is still a decisive answer, with the mass
balance as its partner: "< 1 ng/g" on every product stream means the product holds under ~10 µg
of mercury per 10 kg feed even if every gram of feed became product, so the non-product streams
must hold at least 60% of the feed's mercury at the litter floor and at least 98.8% at the litter
ceiling (computed; §7 rule 5 then verifies where it went). [S3] [S4]

## 6. Quality control — how the numbers earn trust

Every window below is `ai_proposal` (standard trace-metal practice); the lab's accredited QA plan
governs and supersedes:

- **Method blank** through the full digestion: every analyte below MDL. A contaminated blank
  invalidates the batch — no subtraction fudge.
- **Certified reference material** (a plant-tissue standard with certified metal values — for
  example NIST SRM 1573a, tomato leaves, or SRM 1575a, pine needles; the lab selects per its
  accreditation), carried through digestion with every batch: recovery 80–120% per analyte.
- **Matrix spike** on one sample per batch (a known spike of the analytes added to a real sample
  before digestion): recovery 70–130%.
- **Duplicates** as per the sample table (§4), reported as relative percent difference: ≤ 20%
  between independent digests of the same homogenate.
- **Calibration**: at least five points spanning the expected range, correlation ≥ 0.995, with
  internal standards (rhodium, indium, bismuth are the usual trio) corrected per reading.
- **Moisture split** (SMP-2) so every result reports twice: as-received and dry-basis — this is what
  finally removes the litter studies' wet-basis caveat when the feed numbers arrive. [S3]

## 7. The decision rules — what the results do

1. **The gate, lifted or held.** The stop-condition's word is "uncharacterised". [S1] A completed,
   QC-valid assay of a route's product streams makes that route "characterised" — the
   stop-condition's hold on product-facing work can then be reconsidered against whatever limit
   set applies. A route with no assay stays on hold. This is binary and doesn't wait for good or
   bad numbers: measurement itself is what lifts the procedural gate.
2. **Product claims still wait for a limit set — which is not in this corpus.**
   `parameter_not_located`: which regulatory limits apply (food-contact, toy-safety, building
   material — each a different regime with its own tables and migration tests) depends on what the
   team claims the product is, and on jurisdiction. This plan deliberately does not import limit
   numbers; the measured concentrations are the input that mapping needs.
3. **The concentration prediction, sized.** If the product streams read low and the concentrate
   streams (SMP-5, SMP-6) read high, the corpus's routing prediction — wet stages don't remove bound
   metals, so they concentrate in the waste streams — is confirmed with magnitudes. [S6] If a
   product stream reads high, that route's product rows re-total in the ranking under a worse
   metals expectation. [S8] The shelf's metals-mobility set (smoked-vs-virgin enrichment,
   leaching, landfill leachate) is the surrounding literature for this routing. [S5]
4. **The first measured metals mass balance.** For each metal: feed mass × feed concentration =
   Σ (each stream's mass × its concentration) + residual. Report the closure ratio.
   `ai_proposal`: closure ≥ 70% accepted, < 70% triggers a sampling/preservation review before any
   conclusion is drawn. This is the artifact the 2026 critical review could not find in 37 studies
   — produced as a by-product of the gate test. [S6]
5. **Mercury's thin-margin rule** (§5): a product mercury result below MDL is decisive only
   together with the mass balance; mercury in the concentrates is what confirms the product's
   "< MDL" wasn't a lost measurement.
6. **The litter anchors, superseded or reinforced.** If the feed (SMP-1) reads more than an order of
   magnitude away from the litter ranges, the §3 transferability assumption fails — the desk
   calculation re-bases to the measured feed, and the beach studies stay what they are: literature
   anchors for a different matrix. [S3] [S4]

## 8. Who runs it, and what it costs

An accredited commercial analytical laboratory runs this — a qualified facility with a named
human actor, a risk assessment and lawful waste handling for the spent acids (hot concentrated
acids in sealed vessels; mercury-bearing standards; spent digests are hazardous waste). Desk
research authorizes none of it — the charter binds this page like every other. [S1]

**Cost and turnaround:** `parameter_not_located` — the corpus has no verified pricing. The metals
gate describes the test as "a routine commercial assay", and §2's analyte list is one standard
multi-element scan plus one mercury run per sample. [S9] What to ask the lab for: a quote for the
§4 sample list (8 samples — 7 solid classes + 1 water composite — at the stated replicates, plus
duplicates and QC materials) with the §5 MDL
requirements and §6 QC block stated in the purchase order, so quotes are comparable and the MDL
promises are contractual.

## 9. Falsifiers — what would prove this plan wrong

1. **The feed reads far below the litter anchors** (order-of-magnitude or more, all metals): the
   §3 transferability assumption failed; the desk magnitudes re-base to measured feed; the beach
   studies remain shelf-only anchors. [S3] [S4]
2. **QC fails persistently** (blanks contaminated, reference-material recovery outside windows on
   re-run): the digestion/preservation protocol is inadequate for this matrix — the plan revises
   (smaller charge masses, different acid mix, gold-stabilized digests) before any result is
   recorded as evidence.
3. **Mass-balance closure stays below 70%** after the §7 review: the stream map itself is missing
   a metals-bearing stream — which would be a finding about the route design, not a failed
   measurement.
4. **A product stream reads above the feed's own range**: either the sampling mixed streams
   (re-sample) or a concentration step genuinely enriches that product — either way the route's
   product expectation drops in the ranking and the concentrate-routing prediction is falsified
   for that route. [S6] [S8]

**Next:** the [ranking's test-first list](ranking.html#test-first-for-the-team) this protocol
serves — and after the run, [the metals gate](metals-gate.html) is the page that changes.

## Sources

- [S1] The project's charter, §Safety (the stop-condition binds all product-facing work) — site page: `charter.html`
- [S2] M-01 gap-fill row 11 (`methods/M-01-mego-wash.md`): metals in product — `parameter_not_located`, ICP-MS named as the closing test
- [S3] Dobaradaran et al. 2017, Tobacco Control (Cd 0.16–0.67 µg/g; As 0.12–0.48 µg/g; Ni 1.13–3.27, Cu 4.29–12.29, Zn 6.39–21.17, Mn 38.29–123.1, Fe 79.01–244.97 µg/g; wet basis as published) — shelf: `sources/dobaradaran-2017-tc-metals/`
- [S4] Dobaradaran et al. 2018, ESPR (Hg 0.0025–0.08632 mg/kg; Pb 0.65–8.63 mg/kg) — shelf: `sources/dobaradaran-2018-espr-hg-pb/`
- [S5] Shelf metals-literature set: Santos-Echeandía 2021 (smoked-vs-virgin enrichment), Moerman & Potts 2011 (leaching), Torkashvand 2021 (landfill leachate) — see `sources/INDEX.md` session-18 block
- [S6] INV-01 — split-loop butt refinery (five-stream map, falsifier 4's desk calculation, mass-balance purpose) — site page: `inventions/INV-01-split-loop-refinery.html`
- [S7] M-08 — RMIT fired-clay bricks (Kurmus thesis; the published ABLP + ICP-MS precedent this plan's SMP-8 row extends) — shelf: `sources/kurmus-thesis-fired-clay-bricks/`
- [S8] Ranking — test-first list item 1 (analyte set, sample classes, decision rule, ties) — site page: `ranking.html`
- [S9] Standard-method anchors, named for lab communication, selection `ai_inference`: EPA 3052 (microwave-assisted acid digestion), EPA 6020B and ISO 17294-2 (ICP-MS determination), EPA 7473 (mercury by thermal decomposition with gold amalgamation)
