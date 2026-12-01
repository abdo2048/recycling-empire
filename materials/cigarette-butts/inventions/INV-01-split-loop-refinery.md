# INV-01 — Split-loop butt refinery (mass-balance-first pilot route)

```
id: INV-01
name: "Split-loop butt refinery"
family: hybrid (wet-mechanical split + solvent polish + alkaline cook + unified liquor loop + pyrolytic end-of-life)
status: proposed
version: v0.1
builds_on: [M-01-mego-wash, M-02-defenzo-solvent, M-03-unb-alkaline-pulping, M-07-pyrolysis-triacetin,
  M-08-rmit-brick (fired-immobilization precedent, Ch.5), M-06-terracycle-trade-secret (sanitize-step record),
  sources/chemosphere-2026-145131, sources/ineris-2018-megots, sources/teixeira-2016-thesis]
prior_project_hypotheses_inherited: [inventions/candidate-hypotheses-01.md H1/H2, retired-workflow GAC/IDA polish idea]
```
(Keep the block above as the file's metadata; the site builder reads it.)

This is a method the AI invented, assembled from the best parts of the plans on this site. Its
purpose is not a product but a measurement: to weigh and assay every stream that comes out, so
that nobody has to guess where the nicotine and the metals went. No published method in this field
has ever produced that balance — that is the gap this one is built to close. Nothing in it has
been run, and two of its five output streams are blocked until a lab measures the metals in them.

<!--FIG:inv01-five-streams-->

## 0. Summary card

**The route in plain terms.** A pilot-scale route that turns 10 kg of dried whole cigarette butts
into five weighed, testable streams — and weighs and tests all five, every run. It is built from
four methods already on this site: the water wash that floats the filter off the paper (M-01), the
solvent polish that purifies it (M-02), the alkaline cook that turns the leftover paper into pulp
(M-03), and the pyrolysis step that destroys what is left (M-07). Every component is individually
verified on its own page; the combination — this route — is not verified, and that is exactly what
the falsifier ledger below is for.

**Why that is the deliverable.** The field's biggest documented failure is the missing mass
balance: a 2026 critical review (Chemosphere) screened 37 candidate studies of thermal-conversion
routes and found no complete toxicant mass balance in any of them, and INERIS (2018) faulted even
the best-in-class route (UnB) for exactly that — "ne réalise pas de bilan de masse des polluants
et ne présente aucun résultat d'analyse chimique portant sur le flux de pâte cellulosique". This
route turns that failure into the method's core output.

**How the metals are handled — routed, not hidden.** No wet stage removes bound metals, so they
are expected to concentrate in the two waste streams (the collected solids S4 — the toxin
concentrate — and the furnace char in S5). The ICP-MS test decides whether anything may leave the
lab as a product.

**What this document is not.** An invention is not a claim of novelty, patentability, safety or
deployability. Every assumption below is `ai_proposal` or `ai_inference` with a falsifier, and
desk research authorizes no physical trial.

## 1. Mechanism and why it is different from existing registry entries

Mechanism, per toxin class (`ai_inference` from shelf sources; show-your-chain):
- **Nicotine and water-soluble alkaloids** — removed by DISSOLUTION, not destruction: nicotine is freely water-soluble, so the 40-50 degC first wash (M-01 row 1) and the NaOH cook liquor (M-03: 35.4 g/L measured in dark liquor) carry it into S3; the chitosan coagulation step — a natural polymer that pulls particles out of water — then removes it to ND, not detected (Teixeira 2017, coagulation table) and the bleed keeps the loop gradient alive (M-01 row 7 proposal).
- **Tar, PAHs and other semi-polars** (PAHs: the cancer-causing ring molecules in smoke) — polarity-graded extraction: water stages miss them (M-01 admits "another type of solvent"), ethanol 99% stages take them (M-02 wash sequence); whatever survives goes to S4 and is THERMALLY DESTROYED in S5 (nicotine decomposes from 247 degC per INERIS 2018; afterburn envelope 850 degC / 2 s adopted from the same source).
- **Metals (cadmium, lead, arsenic, mercury)** — NOT REMOVED by any wet stage (no chelation in the base design). They are ROUTED: the design predicts they concentrate in S4 (clarifloculation + lignin + chitosan sludges) and then in S5 char. This prediction is the route's metals falsifier, and the charter stop-condition still binds all product-facing work until ICP-MS passes.
- **Cellulose acetate** — preserved as polymer in S1 (float; water is a non-solvent for CA), intentionally converted to cellulose pulp ONLY where the sink stream enters the cook (M-03 deacetylation: acetate IR bands gone in 10 min at 80 degC / 1% NaOH).

Why it is different from every registry entry:

| Registry entry | What it leaves unanswered | What INV-01 does instead |
| --- | --- | --- |
| M-01 water wash | No answer for tar (its own admission), for its recycler sludge, or for metals | Adds the ethanol polish, the bleed-with-cap rule, and makes the sludge a NAMED stream (S4) |
| M-03 UnB pulping | Cooks the WHOLE butt and thereby destroys the CA polymer (60.1% mass kept as cellulose — computed) to make low-grade pulp, while running the strongest liquor loop | Keeps CA polymer intact by splitting the feed before the cook |
| M-02 De Fenzo wash | Proves product quality but is grams-scale with batch solvents and no waste story | Keeps the polish as a stage, not a route, and pays the solvent cost only on the S1 stream |
| M-07 pyrolysis | Converts everything thermally with no mass balance of toxins and a 200 g ceiling | Uses pyrolysis only where it is strong — destroying a small, concentrated, pre-characterized tail — and imports the two-stage frame |
| TerraCycle-style routes | Keep the decontamination step a trade secret; Bloomberg 2022 documents the storage/disposal problem that a closed loop avoids | Closes the loop: every extracted pollutant has a named destination (S4 -> S5) |

**Three things no existing entry does.** No existing entry (1) splits the feed BEFORE cooking, (2) reuses one liquor train across BOTH the wash and the cook, or (3) gives the concentrated hazardous tail a designed destructor stage.

**Relation to the prior project hypotheses.** The prior project hypotheses (candidate-hypotheses-01 H1/H2) proposed staged washing and contaminant-rejecting recovery symbolically; INV-01 is the concrete instantiation with numbers and a falsifier ledger.

## 2. Full process spec (10 kg dried whole-butt pilot cycle; every number labeled)

**Feed basis.** Composition 62/20/18 wt% filter/paper/tobacco — `source_supported: stated verbatim in Yousef et al. 2023 (JAAP) §2 — "20 wt% paper, 62 wt% filter and 18 wt% tobacco" (`sources/yousef-2023-jaap/`); carried through M-07. (Round-1 F14c: citation re-anchored from "(M-07)" to the primary.) The team's local feed MUST be re-measured before any yield band is trusted — `ai_inference: feedstock heterogeneity shifts decomposition windows ~40-50 degC and leachate COD up to 314% per Chemosphere 2026`. Publish the feed boundary with every run.

- **Stage A — dry prep** (M-01 steps 3-4): manual triage, mill ~1 kg/min-class (bench equivalent fine at 10 kg/day), three-level sieve. `ai_proposal`: collect the fines (<500 um) sub-stream separately — ash-heavy, predicted metals-rich, direct to S4. Optional variant (prior project proposal, inherited): dry air-classification of fines before wetting, falsified if >25% of any metal stays on the CA tow (ICP-MS).
- **Stage B — float/sink split** (M-01 step 5): water, density separation, >=20-30 min, first tank at 40-50 degC (`ai_proposal`, M-01 row 1), paper sinks, CA floats. Water 8.3 L/kg first pass = 83 L for 10 kg (`ai_inference`, computed from M-01's disclosed 1000 L / 120 kg cycle). **Scope note (round-1 F8): the 83 L is the Stage-B first-pass loop inventory only — NOT the route's total fresh-water demand**; the Stage D cook liquor and pulp rinses take additional fresh water (`parameter_not_located` until totaled on the pilot). Paper-wet sink drained (not dried) straight into Stage D.
- **Stage C — CA polish** (M-01 step 6 + M-02 stages 4-7): two more wash tanks 30 min ambient, then ethanol 99% x2 ambient (`ai_proposal`: M-02 ratio 1:10 w/v), dry 60 degC to <=5% moisture (`ai_proposal`, M-01 row 8). Product S1: CA fine particles (<1500 um target, M-01 step 9). Optional acetone film/plate trial only after the metals gate (M-02 casting, 20 wt% triacetin plasticizer proposal).
- **Stage D — alkaline cook of the SINK** (M-03 rows 1-3): the drained sink (paper + tobacco + CA fines + ash) cooked in NaOH 1% w/v, 10 L/kg, 80 degC, 3 h, electric heating, atmospheric (never the patent's 100-atm envelope). Output: washed pulp (S2, vacuum-filter + 3x10 L/kg water rinses to pH<9, M-03 row 5 proposal) + dark liquor into Stage E. THE UNTESTED VARIANT: Teixeira cooked whole butts, where CA dominated the pulp; the sink stream is paper/tobacco-dominated, so pulp yield/quality is the route's top falsifier (see 9.3).
- **Stage E — unified liquor loop (S3)**: ONE train for wash water AND dark liquor, the invention's central integration. Sequence per cycle: (1) acidify pH 3 with HCl — lignin precipitation, 20.1% COD removal (`source_supported`, Teixeira Table 8); (2) chitosan (a shellfish-derived polymer that pulls particles out of water) 0.80 g/L at pH 9, jar-test regime — COD removal "up to 65%" at this condition, with 66.6% the study's grid maximum across dose × pH ("from 21.5 to 66.6%"), nicotine ND (`source_supported`, Teixeira + Table 10; round-1 F14b); (3) neutralize pH 7 and reuse as cook liquor + first-stage wash water — 7 reuse cycles demonstrated for the cook-liquor role (`source_supported`, Teixeira Table 11), the wash role is new (`ai_proposal`); (4) bleed 20%/cycle at the 50 mg/L recycled-nicotine cap (M-01 row 7 proposal), make-up ~17 L/cycle (computed). Sodium acetate accumulates at 0.76 kg NaOAc per kg CA hydrolyzed (M-03 row 7) × the CA-in-sink share. **Feasibility cap (round-1 F2): the route's own feed basis limits sink-CA to ≈0-0.6 kg per 10-kg cycle** (feed CA 4.96-5.58 kg = 80-90% of the 6.2 kg filter share, minus S1's 4.5-6.0 kg band), so the working band is **≈0-0.45 kg NaOAc/cycle** (`ai_proposal`, re-derive after the first pilot weighing; NaOH scales at the 40/82 stoichiometry, ≈0-0.22 kg). The earlier 0.47-0.94 kg NaOAc (NaOH 0.23-0.46 kg) band assumed a sink share the feed cannot supply — retained only as the upper-envelope falsifier (M-03 row 7 falsifier) — tracked, not assumed away.
- **Stage F — pyrolytic end-of-life (S5)**: S4 = ALL concentrated hazardous solids — clarifloculation sludge (M-01 step 7), lignin precipitate + chitosan sludge (Stage E), Stage A fines, spent ethanol/extract residues, dewatered. `ai_proposal` 3-7 wt% of feed = 0.3-0.7 kg dry per cycle. Processed in a QUALIFIED furnace (no DIY thermal equipment), two stages per the Chemosphere 2026 frame and M-07 numbers: (1) desorption ramp 150-200 degC, N2, ~30 min hold — condensate captured BEFORE nicotine decomposition (247 degC, INERIS) — predicted to carry most recoverable triacetin (desorption band 100-300 degC, `source_supported` Chemosphere; capture-yield UNTESTED — falsifier 9.5); (2) conversion at 650 degC (char-maximizing choice, M-07 row 5; 25 degC/min-class ramp, N2, 5-10 min hold) producing Ca-rich char; off-gas afterburned 850 degC / 2 s (INERIS incineration envelope). Char and condensate are assay streams, not products: char faces the ICP-MS gate before any adsorbent or additive claim; condensate goes to calibrated GC-MS assay then licensed disposal unless the team's lab proves otherwise.

## 3. Expected five-stream mass balance (computed; script `scripts/inv01_massbalance.py`)

| Stream | Expected per 10 kg feed | Label | Anchored to |
| --- | --- | --- | --- |
| S1 CA product (dried) | 4.5-6.0 kg (45-60 wt%) | `ai_inference` (M-01 row 4 band) | M-01 row 4 + De Fenzo TGA residue ~10% |
| S2 pulp (washed dry) | 1.4-3.0 kg (35-55% of the 4.0-5.5 kg sink) | `ai_proposal` (sink variant untested) | M-03 row 4 derivation, re-based |
| S3 liquor loop | 83 L first-pass Stage-B loop inventory (total fresh-water higher, `parameter_not_located`); ~17 L/cycle make-up at 20% bleed; NaOAc ≈0-0.45 kg/cycle (F2-capped; 0.47-0.94 kept as envelope falsifier); NaOH ≈0-0.22 kg/cycle | `ai_inference`/computed + round-1 F2 cap | M-01 rows 2,7; M-03 row 7 |
| S4 toxin concentrate (dry) | 0.3-0.7 kg (3-7 wt%) | `ai_proposal` | size of sludge streams |
| S5 char / condensate / gas (from mid 0.5 kg S4) | 0.10-0.20 / 0.03-0.07 / 0.23-0.38 kg | `ai_proposal` (anchored to M-07 whole-butt yields; sludge split differs) | M-07 Table 1 |
Midpoint closure: 5.25 (S1) + 2.2 (S2, midpoint of the 1.4-3.0 kg band) + 0.5 (S4 midpoint — S5 is S4's products, not an additive stream) = **7.95 kg** of the 10 kg feed; the 2.05 kg remainder is evaporated water (83 L enters the loop, 17 L bleeds) — a balance statement, not a mass deficit. (Round-1 F1 correction: the previous 6.95/3.05 closure used an S2 value below its own band floor and double-counted S4 as "S5 total".) In plain terms: of the 10 kg that went in, about 7.95 kg is accounted for as product, pulp or collected solids; the rest is water and the liquor still circulating in the loop. The numbers are what this route predicts, not measurements — each one carries its label in the table above. The deliverable this table exists for: EVERY stream gets weighed every run and assayed (nicotine HPLC, 16-EPA PAH screen, ICP-MS metals, COD) — the complete toxicant balance no route in the field publishes.

## 4. What existing methods fail at, and how this addresses it

- **M-01 alone**: no tar answer (its own text), closed-loop drift unmanaged, recycler sludge undefined, metals untouched. INV-01 adds the ethanol polish, the bleed-with-cap rule, and makes the sludge a NAMED stream (S4).
- **M-03 alone**: cooks the CA polymer into low-grade pulp (60.1% mass retention, computed) and its saturated-liquor disposal is `parameter_not_located` in the sources. INV-01 keeps CA polymer intact by splitting first, and routes the liquor's own concentrates to a destructor instead of an undefined disposal.
- **M-02 alone**: grams-scale, batch solvents, no waste accounting. INV-01 keeps its polish as a stage, not a route, and pays the solvent cost only on the S1 stream.
- **M-07 alone**: whole-butt pyrolysis has no toxicant mass balance, 200 g ceiling, oil not blend-ready. INV-01 uses pyrolysis only where it is strong — destroying a small, concentrated, pre-characterized tail — and imports the two-stage frame so triacetin recovery is attempted BEFORE destruction.
- **Field-level** (Chemosphere 2026 verdicts, scoped to the review's own screen — 37 candidate thermal-conversion studies from 66 references; the review states the screen "was limited to references already cited in this review and did not constitute a systematic search of the entire field" — round-1 F7): no complete toxicant balance, no pilot, no leaching tests, no butts-only LCA within that screened set. INV-01 is pilot-shaped (10 kg), mass-balance-first, and generates the exact assay dataset a future LCA would need. It does not claim to BE an LCA, a TEA, or a validated process — it produces the inputs they require.
- **Keenat's operational death** (see benchmark 2) is answered structurally: the two failure causes Keenat named each get a designed response, not an assurance.

## 5. Mandatory benchmark answers

- **Korean paving-stone test (toxin removal mechanism):** answered by the per-class mechanism table in section 1 — dissolution+coagulation for nicotine/alkaloids, polarity-graded solvation for tar/PAHs, thermal destruction for the surviving tail, ROUTING (not removal) for metals. Provenance honesty: the benchmark's name is inherited from `inventions/TEMPLATE.md`; the live registry's Korean entries are C-12 (KR20160005298A, extraction of useful compounds) and C-15 (KR microbial composting) — no Korean paving-stone card exists in the current tree, so the name is treated as retired-workflow legacy and answered by its stated function (name the removal mechanism).
- **Keenat LCA benchmark (energy/inputs/waste accounting):** Keenat's own LCA killed their route on "prohibitive operating costs" and "persistent uncertainty on long-term management of extracted pollutants" (M-04, company self-report). INV-01's answers, labeled as proposals not claims: (a) accounting — the route's dominant inputs are water (83 L Stage-B first pass; ~17 L/cycle steady-state make-up; total fresh-water `parameter_not_located`), NaOH 1% cook, ethanol polish on S1 only, and the S5 furnace; the highest-cost unknown is the S5 destructor, which is sized to the SMALL concentrate (0.3-0.7 kg per 10 kg feed, 3-7 wt%) rather than the whole stream — the structural cost answer Keenat never had; (b) long-term fate — every extracted pollutant has a named destination (S4 -> S5 -> char-for-assay or licensed disposal; condensate -> assay -> licensed disposal), replacing "persistent uncertainty" with assayable streams. Energy per kg is `parameter_not_located` until the team logs kWh (M-07 row 7 falsifier method); no cost or cleanliness claim is made.
- **INERIS waste-handling benchmark:** INERIS 2018's critique of the field's best route is the invention's founding document — no pollutant mass balance, no chemical analysis of the pulp. INV-01's core deliverable IS that balance (section 3) plus per-stream assays, with the pulp explicitly in the assay list. INERIS's own envelope for thermal disposal (850 degC / 2 s; nicotine decomposes from 247 degC) is adopted verbatim for S5's off-gas; all liquors stay in the loop or go to licensed disposal, never to drain (INERIS hazardous-waste framing; charter safety rule).

## 6. Component-level DIY substitution map

| Component | Source spec | DIY/bench substitution | Boundary |
| --- | --- | --- | --- |
| Mill + sieve | M-01 1 kg/min line | bench knife mill + lab sieve shaker | enclosed, LEV, FFP3 (dust) |
| Wash/decontamination tanks x3 | M-01 3 tanks in series | 20-50 L HDPE tanks + aquarium-transfer pump | nicotine gloves; no drain |
| Clarifloculation | M-01 recycler <=1000 L/2 h/1 kW | jar-test rig + settling barrel (batch) | sludge = S4, hazardous |
| Ethanol polish | M-02 2x ethanol 99% | bench vessels, fume hood | flammable, no ignition |
| Cook reactor | M-03 50 L LPG-heated | 2-5 L stainless pot + electric hotplate + reflux | NEVER pressure; headspace >=50% |
| Sheet QC | M-03 Jokro + TAPPI | blender 2 min + hand sheet mold | partner lab for tensile |
| Drying oven | M-01 100-120 degC pre-cook | forced-air oven 60 degC (M-02's number) | ventilated |
| Press | M-01 314 t / 350 degC | 10-30 t lab hot press ONLY if S1 passes gates | two-person rule |
| Pyrolysis S5 | M-07 200 g fixed bed | NO DIY equivalent — partner furnace only | qualified facility, CO/HCN monitoring |
| Assays | all methods | partner lab (HPLC, GC-MS, ICP-MS, COD) | not substitutable, not optional |

## 7. Bench checks (what a qualified facility's bench can test, pass/fail criteria)

1. **Float/sink efficiency** (100 g batch): weigh sunken paper, count paper residual in floated CA at 30x. PASS: <10% residual paper after pass 1 (M-01 row 3 criterion). Kills Stage B sizing if failed.
2. **Mass-balance diary**: every stream weighed every run, S3 inventory logged. PASS: closure statement reconciles within weighing error. This is the invention's habit-forming core.
3. **Sink-pulp sheet trial** (Stage D on 200 g sink): blender-refine, hand mold. PASS: sheet holds together, tensile same order as Teixeira Table 4 band (traction index 5-12 kNm/kg at partner lab). FALSIFIES 9.3 if it collapses.
4. **Moisture** gravimetric (105 degC to constant mass). PASS: <=5%.
5. **Loop drift, bench version**: 5 reuse cycles of the wash liquor with COD strips + nicotine assays at a partner lab. PASS: plateau below the 50 mg/L cap (M-01 row 7 rule).
NOT home-testable by design: any toxin clearance (no odor/appearance judgment — charter rule), pyrolysis, metals — all partner-lab with named human actor.

## 8. Safety notes

- Dark liquor / spent washes carry nicotine up to 35.4 g/L measured (M-03) — dermally acutely toxic; closed transfer, nitrile gloves, eye protection; NEVER to drain; all to S3 loop or licensed disposal.
- NaOH 1% cook + pH-11 wash chemistry corrosive; HCl 6 N acidification fumes/exotherm — add acid slowly, ventilated.
- Ethanol 99% (flash ~13 degC) and acetone (flash ~-20 degC, film variant): fume hood, grounded, no ignition sources.
- Dry organic dust (<1500 um CA particles, Stage A fines) is an explosible dust class: enclosed mill, LEV, no fines accumulation.
- Stage F runs at 650 degC on toxic waste: CO measured at 8% of product gas in M-07, HCN class unmeasured; qualified facility, afterburn 850/2s, CO + HCN monitoring mandatory; condenser tars are S4.
- No pressure vessels anywhere (the 100-atm claim envelope is NOT replicated); no DIY thermal equipment.
- Hazardous waste streams, all named: S4 solids, S5 char (pre-gate), S5 condensate, lignin/chitosan/clarifloculation sludges, spent ethanol extracts. Characterize before disposal route selection.
- **Metals stop-condition binds the whole route**: Cd/Pb/As/Hg uncharacterised in S1/S2 products = on hold for product-facing work, regardless of wash/polish results (ICP-MS gate, M-01 row 11 / M-02 row 9 / M-03 row 8 precedent).
- Desk research authorizes no physical trial: qualified facility, risk assessment, lawful waste handling, named human actor before any step runs.

## 9. Falsifier ledger (load-bearing claims, ranked)

1. **Sink-pulp quality** — Teixeira's pulp was CA-derived; the sink stream is paper/tobacco-dominated. FALSIFIED if Stage D pulp fails the Table-4-band sheet test after ratio adjustment (10 -> 32 L/kg). Fallback: drop Stage D, route sink to S4/S5 — the route survives as M-01+M-02 with a destructor tail.
2. **Unified-loop compatibility** — cook liquor and wash water have different COD/nicotine loads; sharing one train is new. FALSIFIED if the 5-cycle drift test shows monotonic rise past the 50 mg/L cap at 20% bleed, or sodium/conductivity runaway (M-03 row 7) — then split trains or raise the bleed.
3. **Split purity** — FALSIFIED if float CA carries >10% paper after one pass or visible fines after two (M-01 row 3 test).
4. **Metals partition prediction** — the design CLAIMS metals concentrate in S4/S5. FALSIFIED if ICP-MS shows metals above gate in S1 or S2 — which also trips the charter stop-condition; the route then produces characterization data, not products.
5. **Two-stage condensate value** — FALSIFIED if calibrated GC-MS finds triacetin mostly NOT in the 150-200 degC condensate; recovery is then abandoned and Stage F remains destruction-only (the route does not depend on the recovery).
6. **S4 mass band** — FALSIFIED if concentrates exceed 10 wt% of feed (3-7% proposed): the destructor sizing and the whole cost argument weaken; re-size before any scale claim.

## 10. Red-team verdicts (appended by red-team agents — inventors do not fill this)

- **Scored 2026-12-01** by the external reviewer (red-team pass), owner-arbitrated and merged the same day, against the version carrying the merged round-1 corrections. **Rubric:** the four-axis, 0–10 rubric at [reviews/reader-facing-pass-2026-12-01/red-team-rubric.md](https://github.com/abdo2048/recycling-empire/blob/main/materials/cigarette-butts/reviews/reader-facing-pass-2026-12-01/red-team-rubric.md) (Feasibility / Safety / Cleanliness / Honesty; bands and scoring rules in the file). **Scores as scored: Feasibility 6/10 · Safety 7/10 · Cleanliness 3/10 · Honesty 9/10.** Arbitration note: the two wording deductions named below (§0's "built entirely from verified components", §7's "Home-validation" title) were fixed in the same session that merged these scores; re-scoring the amended text would read Safety 8 and Honesty 10, and the arbitrator kept the as-scored values — the corpus does not award 10s to a document with an unmeasured hazard class (HCN) and an untested central integration. Scores never average into a verdict; `## Status` stays `proposed`.

  - **Feasibility 6/10** — every unit operation is a published one (M-01 mill, sieve and float-sink; M-02 ethanol polish; M-03 alkaline cook; M-07 pyrolysis at 200 g), so the route is bench-achievable at 10 kg and the integration risk is honest rather than hidden. Held back by two numbers that do not yet reproduce: the fresh-water demand is `parameter_not_located` (the 83 L is the Stage-B loop inventory, not the route's water use), and the CA-in-sink share that sets the sodium band is measured nowhere — it is exactly what the first run would settle. Both are cheap to close and both sit upstream of any cost estimate.
  - **Safety 7/10** — the strongest part of the design after honesty: every hazard class is named with a control (nicotine at 35.4 g/L → closed transfer, nitrile, eye protection, never to drain; NaOH and HCl → corrosive, add acid slowly, ventilated; ethanol and acetone → fume hood, no ignition; mill fines → explosible dust, enclosed and levitated; 650 °C with CO measured at 8% of product gas and HCN class unmeasured → qualified facility, 850 °C / 2 s afterburn, CO and HCN monitoring; all hazardous streams named). No pressure vessel and no DIY thermal equipment, and the patent's 100-atm envelope is explicitly not replicated. Deductions: HCN remains unmeasured rather than controlled by measurement; the 20% bleed's effluent burden is not quantified anywhere; and §7's title invited the DIY reading the charter forbids (retitled in the same session — the deduction is recorded, then addressed).
  - **Cleanliness 3/10** — the route does not remove the hazard, it moves it. The two product streams are gated because cadmium, lead, arsenic and mercury have never been measured in them; S4 is a concentrated hazardous solid; S5 char and condensate are assay streams, not products. What the design genuinely buys is routing rather than spreading — metals concentrated into a 0.3–0.7 kg stream instead of dispersed through the product, and the closed liquor loop that produces no liquid effluent — plus destruction of the nicotine at 650 °C, which is measured by analogy from M-07 rather than in this route. Nothing is demonstrated, and under the charter nothing may be called clean.
  - **Honesty 9/10** — the document states its own limits with unusual precision: it does not claim to be an LCA, a TEA or a validated process; every assumption carries a label; the six falsifiers name the observation that would kill each claim and falsifier 1 even names a fallback in which the route degrades to "M-01 + M-02 with a destructor tail"; the metals claim is framed as a prediction with a named test; the round-1 corrections are recorded in the document itself. One wording deduction: §0 said the route was "built entirely from verified components", which is true component by component and untrue of the combination — reworded in the same session ("individually verified components; the combination is not verified"), and the deduction is recorded, then addressed.

- **Claim-by-claim verdicts (2026-12-01 red team).** Verdicts are **held** (accurate as stated and checkable), **wobbled** (stated more strongly than the evidence supports), **broke** (false as stated) or **new** (the invention's own central claim, which no source can hold up — it needs a test).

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

- **Status after red team: `proposed`** — unchanged, and correctly so: nothing in this route has been run. The red team's verdict is that the *document* is trustworthy (honesty 9/10) and the *design* is testable (feasibility 6/10), while its output quality is entirely open (cleanliness 3/10). The next move is the metals gate and the two numbers above it, not a re-reading of this document.
- Round-1 verdicts (external attack review returned 2026-11-30; findings.md + accepted.md R1-F; corrections MERGED in this version):
  - Mass balance: "wobbled" → CORRECTED (F1: closure now 7.95/2.05; S4/S5 relabeled).
  - Stage E sodium band: "wobbled" → CORRECTED (F2: band capped to ≈0-0.45 kg NaOAc; envelope kept as falsifier).
  - Brigade mass pair + capture rate: "wobbled" → CORRECTED on M-06 (F3: 10-yr window, archived denominator; F4: basis-of-figure stated, "floor" dropped; both figures still carried together).
  - Accepted-waste invariant: the CA-vs-US "divergence" BROKE on re-arbitration and was RETRACTED (R1-D retracted in R1-F; real differences = CA-only vape exclusion + US itemized Unaccepted section).
  - Counter series (UK values), metals ranges, fr-CA process order, ZWB pricing, INERIS envelope (247 °C / 850 °C-2 s), 62/20/18 feed basis, M-08 30.8 MPa band, M-07 yields, patent expiries (M-01 2037-05-15; M-03 both readings), charter stop-condition: HELD (verbatim-verified by the reviewer).
  - Labels: F14a-d applied (ai_inference normalization on M-08; 66.6% dual-carried; JAAP §2 anchor; Table 8/10 pointers).
  - Scoping: Chemosphere field-level claim narrowed to the 37-study screened set (F7); 83 L relabeled Stage-B loop inventory (F8).

## Status: proposed

**Next:** the [test-first list](../ranking.html#test-first-for-the-team) is the ordered version of
what this route is for — the metals gate first, then the two kill tests, then the replication
matrix.
