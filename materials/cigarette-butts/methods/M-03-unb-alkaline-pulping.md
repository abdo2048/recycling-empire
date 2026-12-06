# M-03 — UnB alkaline pulping of cigarette butts to cellulose pulp (BR0305004B1) — Action plan

```
id: M-03
name: "UnB alkaline pulping of cigarette butts to cellulose pulp (BR0305004B1 / Teixeira 2017)"
family: wet-chemical
priority: true
status: reviewed
version: v0.1
sources: [br0305004b1, teixeira-cellulose-pulp, teixeira-2016-thesis]
```
(Keep the block above as the file's metadata; the site builder reads it.)

The most completely published route here: a Brazilian university cooked whole, unsorted
cigarette butts in dilute caustic soda, turned them into paper pulp, and licensed the process
to a company whose pilot plant has sold the pulp to a cardboard factory since 2016. It does
not close the safety loop: the pulp's metals have never been measured, and the dark cooking
liquor is intensely nicotine-laden waste.

<!--FIG:m03-alkaline-cook-->

## 0. Summary card
**What it does.** A Brazilian university's patented, peer-reviewed route cooks whole collected
butts — filter, paper, tobacco and ash together, no pre-sorting — in dilute NaOH at boiling
temperature for 3 h, and turns them into cellulose pulp usable pure or blended into recycled
paper.

**How it works, step by step.**
- **The alkali does the chemistry:** it hydrolyzes cellulose acetate into cellulose
  (deacetylation — the chemical step that takes the acetate coating off cellulose so it can be
  made into paper pulp), dissolves ash and smoke residues, liberates tobacco cellulose from
  lignin, and disaggregates paper.
- **After filtering**, the solid is the pulp; the liquid is a "dark liquor" with extreme
  nicotine content, which the authors manage by acid-precipitating the lignin and reusing the
  clarified effluent in later cooks.
- **Industrial footing:** licensed to Poiato Recicla (Sao Paulo), whose pilot plant started
  March 2016 and sells pulp to a cardboard factory (company operation per the paper). [S1][S2]

**How well it is proven.** The only peer-reviewed route that handles unsorted whole butts at
pilot scale with published paper-quality results; its chemicals are commodity NaOH/HCl; and the
Brazilian patent has expired by either term interpretation (computed) — free to use.

**What could go wrong.** The dark liquor is the hazard center of this route (nicotine 35.4 g/L —
see the safety notes); the pulp's metals have never been measured (row 8); and the reuse loop's
salt build-up is unquantified (row 7).

## 1. What the sources disclose — step by step
[S1] = BR 0305004 B1 granted spec; [S2] = Teixeira et al. 2017 Waste Management 60:140-150. The patent defines the legal envelope (claim ranges); the paper is the operating protocol with numbers.

1. **Feedstock** — unsorted butts from campus collectors (mixed brands, variable tobacco/paper, lipstick and saliva residues included); filter-production scraps used as a clean variant. [S2 sec. 2.1; S1 examples]
2. **Cooking / pulping** — pilot: 50 L stainless steel reactor, heated by LPG flame, digital thermocouple; NaOH 1% in water "to catalyze the reaction"; **3 h at boiling temperature**. [S2 sec. 2.1] Patent examples: **233 g used filters in 15 L of NaOH 1% at 75-85 °C for 3 h**; **467 g CA scraps in 15 L at 75-85 °C, 3 h**. [S1 examples 1-2] Claim envelope: 10 min-24 h; 20-140 °C; catalyst 0-50% by mass (acids OR bases: mineral/organic acids, amines, ammonia, hydroxides/carbonates/oxides of NH4, Na, K, Ca, Mg, Li); pressure 0-100 atm. Preferred per spec: **80-100 °C, most preferably ~80 °C; catalyst 1-5% relative to water mass**. [S1 claims 1-6, description] Conflicting temperatures (boiling vs 75-85 vs 80) are all kept — see row 3.
3. **Alkaline hydrolysis kinetics (FT-IR, 80 °C)** — distilled water 6 h: acetate C=O bands (1760/1730 cm-1) unchanged; NaOH 0.5%: bands partially decrease at 10 min, **gone by 20 min** (150 min identical); NaOH 1%: **gone in 10 min**. Conclusion of source: deacetylation is fast and rate depends on NaOH concentration. [S2 sec. 3.1, fig. 4]
4. **Filtration** — mixture filtered after cooking; solid = cellulose pulp; liquid = dark liquor. [S2 sec. 1, fig. 1] `parameter_not_located: filter medium, pore size, washing steps, number of washes`
5. **Refining and sheet making (product QC in source)** — Jokro mill (a standard pulp-refining
   machine) **25 min**; Schopper-Riegler fineness number **46 degSR** (pulped butts) vs **14 degSR** per paper Table 4 for untreated CA filter — the paper's running text says 15 degSR and the patent's Example 2 says 15 degSR; **14 vs 15 is a source inconsistency, both kept**. TAPPI sheet former; pulped-butt sheet: grammage **71.14 (1.98) g/m2**, thickness **0.173 (0.004) mm**, whiteness **54.16 (0.20)%**, tensile strength **0.80 (0.08) kN/m**, traction index **11.22 (1.83) kNm/kg**, stretch **1.91 (0.23)%**; untreated-CA sheet: 67.2 g/m2, 0.147 mm, 84.8% whiteness, 0.07 kN/m, 1.09 kNm/kg, 0.67% stretch — i.e., untreated CA makes mechanically worthless paper; alkaline cooking is what makes it paper. CA-scrap pulp sheet: 77.3 g/m2, 0.239 mm, **84.61% whiteness**, 0.40 kN/m, 4.95 kNm/kg, 1.42%. [S2 Table 4; S1 Tables 1-2]
6. **Dark liquor characterization (35 cooks)** — COD **29,986 (7,037) mg/L**; BOD **9,548 (2,739) mg/L**; BOD/COD **0.3** (chemical, not biological, treatment indicated); pH **8.5 (0.4)**; temperature **33.1 (3.1) °C**; settleable solids **0.8 mL/L**. Nicotine **35,400,000 ng/mL = 35.4 g/L**; NNK **3,057 ng/mL**; NNN **1,635 ng/mL**. Metals by ICP-OES: **As 0.04 mg/L, Cr 0.01 mg/L; Cd, Ni, Pb, Se not detected** — all below CONAMA 430/2011 discharge limits. No carbonyls detected (volatility). [S2 Tables 5-7, sec. 3.2]
7. **Dark liquor treatment** — acidification pH 1-9 with HCl 6 N (H2SO4 avoided: Brazilian sales controls); best COD removal at **pH 3: 20.1%**; FT-IR confirms lignin precipitation; clarified effluent COD ~**23,959 mg/L**. Coagulation of clarified effluent (jar test 180 rpm 2 min -> 60 rpm 15 min -> settle 20 min): Al2(SO4)3 0.10-0.30 g/L or **chitosan 0.05-0.80 g/L; best chitosan 0.80 g/L at pH 9 -> 66.6% COD removal**, residual **10,015 mg/L**. Ozonation (4 h, 0.5 L/min, 1 mg O3/min, pH 9-12): ineffective, COD often rose. Nicotine: **not detected after coagulation**; NNN not detected after 2 h ozone; NNK 0.8 ng/mL after 4 h ozone. [S2 sec. 3.2, Tables 8-10]
8. **Effluent reuse loop (the source's answer to disposal)** — clarified effluent (pH 3) is re-neutralized to pH 7 and reused as cook liquor; **7 cycles demonstrated**; COD rises then **stabilizes from the 5th reuse at ~60,000-60,713 mg/L**; pH stable 8.5-9.2. Declared outcome: no liquid effluent leaves the process. [S2 sec. 3.3, Table 11, fig. 10-11]
9. **Legal / industrial status** — patent PI 0305004-1 A filed 2003-10-06, granted as BR 0305004 B1 on 2014-11-11, holder UnB; licensed to Poiato Recicla, pilot since March 2016, "some tons" processed, pulp sold to a cardboard factory. [S1 front page; S2 sec. 3.3]

<!--FIG:m03-liquor-ladder-->

`parameter_not_located` overall: pulp yield per kg butts; pulp washing parameters; bleaching; eventual disposal of saturated reuse liquor; sodium balance of the loop.

## 2. Equipment
- Pilot (as used): 50 L stainless steel reactor, LPG flame heating, digital thermocouple [S2 sec. 2.1]. Lab replication: 2-5 L glass reactor or stainless pot with reflux condenser and electric hotplate (electric heating replaces LPG — this plan's substitution, safety note 4).
- Jokro mill (25 min refine) and TAPPI sheet former for paper QC [S2 sec. 2.1] — any standard pulp lab has equivalents; substitutions are a gap to declare (row 10).
- Vacuum filtration setup, pH meter, COD photometer (closed reflux, SMWW 5220D as used) for liquor tracking.
- FTIR (or partner lab access) to verify deacetylation (1760 cm-1 band) — the source's own monitoring tool.
- No pressure equipment: every source run is atmospheric; the patent's 100-atm envelope must NOT be replicated (safety note 6).

## 3. Gap-fill table — labeled expert estimates

| # | Gap | Estimate (labeled) | Reasoning | Falsifier — how the team tests it |
| --- | --- | --- | --- | --- |
| 1 | NaOH 1% — basis (w/w vs w/v) | `parameter_not_located` in [S1][S2]; working assumption `ai_proposal`: w/v (10 g/L) | Both sources say "1%" without basis; w/v is the common lab convention for cooking liquors. | Titrate the prepared liquor; if the team standardizes on w/w the difference is 1% vs 1% of water density — negligible for 1%, note in log and proceed. |
| 2 | Liquor-to-fiber ratio at production scale | Source examples are **64.4 L/kg** (233 g in 15 L) and **32.1 L/kg** (467 g in 15 L) — computed; `ai_proposal` for lab replication: **10 L/kg with NaOH 1%** | The patent examples are analysis-scale dilutions; 64 L/kg is not economical at production. 10:1 is the conventional cooking-liquor range; the source's own kinetics say 1% NaOH fully deacetylates in 10 min at 80 °C, so ratio, not alkali dose, is the variable to test. | Cook 100 g butts at 10 L/kg, 1% NaOH, 3 h boil; FT-IR: 1760 cm-1 band must disappear; then sheet properties vs [S2] Table 4. If paper quality collapses, raise ratio toward 32-64 L/kg and retest. |
| 3 | Cooking temperature | Conflict kept: **boiling** [S2 protocol] vs **75-85 °C** [S1 examples] vs **80 °C** [S2 kinetics]; `ai_inference`: all three work for full deacetylation | Kinetics show complete hydrolysis in 10 min at 80 °C/1%; 3 h gives >18x margin; atmospheric boiling (~100 °C at sea level) only accelerates it. | FT-IR before/after at 80 °C vs boiling on identical feed; acceptance: identical disappearance of acetate bands. |
| 4 | Pulp yield per kg butts | `parameter_not_located` in sources; `ai_inference` estimate: **31-41% cellulose-equivalent before losses -> 25-40% realistic washed-dry pulp** | Chain: deacetylation keeps only the cellulose backbone (162/(162+2.5x43) = **60.1% of CA mass** at DS 2.5 — computed); filter ~65-75% of butt mass and CA ~80-90% of filter (composition estimates, not measured); cross-check: press figure "25 butts per A4 70 g/m2 sheet" implies 4.37 g sheet from 10 g butts = **43.7% overall** — same band. | Weigh washed dry pulp per kg feed across 3 cooks. Acceptance 25-45%; if far below, weigh the filter/organic split first and re-derive. |
| 5 | Pulp washing | `parameter_not_located` (no wash parameters in sources); `ai_proposal`: vacuum-filter then wash 3x at 10 L water/kg pulp, rinse pH < 9 | Alkali, sodium acetate and dissolved toxins ride on the wet cake; pH<9 rinse is standard pulp practice and protects downstream handling. | Rinse pH + conductivity per wash; nicotine assay of final rinse (row 9). |
| 6 | Bleaching | `parameter_not_located` — [S2] states whiteness 54.16% "not sufficient" and a further bleaching process is required, without parameters; `ai_proposal`: H2O2 3% w/v, pH 10.5 (NaOH), 60 °C, 60 min, MgSO4 0.05% stabilizer | Conventional alkaline-peroxide bleaching for recycled pulps; targets ISO brightness >=70% from the source's 54.16%. | Brightness (ISO 2470) before/after. Acceptance: >=70%; else the product stays in brown/grey grades (cardboard) where the source already sells it. |
| 7 | Reuse-loop salt build-up | `ai_inference`: deacetylation converts acetyl groups to sodium acetate in the liquor — **~0.76 kg sodium acetate per kg CA hydrolyzed** (computed: acetyl 39.9% of CA mass x 82/43); **~0.45 kg per kg butts** at the row-4 CA estimate; NaOH consumed stoichiometrically **~0.37 kg per kg CA** | Explains why [S2] COD keeps rising until the 5th reuse (~60 g/L plateau — source): organic load stabilizes but sodium acetate accumulates monotonically; the paper does not track sodium. | Track conductivity/sodium of the reuse liquor per cycle; acceptance: plateau analogous to the COD plateau; monotonic rise past cycle 7 = the loop needs a purge fraction, quantify it. |
| 8 | Metals in the PULP product | `parameter_not_located` — [S2] measures 6 metals in LIQUOR only (As 0.04, Cr 0.01 mg/L, rest ND); **stop-condition binds for product-facing work until the washed pulp is characterized** | Liquor levels below Brazilian limits reduce uncertainty for effluent handling, but say nothing about the solid that a customer would touch. | ICP-MS (Cd, Pb, As, Hg, Cr, Ni, Se) on washed dry pulp. Until passed: no product distribution, no contact-product claims. |
| 9 | Nicotine in washed pulp | `parameter_not_located`; `ai_proposal`: 3 washes at 10 L/kg remove >=95% of liquor nicotine (liquor holds 35.4 g/L — the majority is in the liquid, not bound to fiber) | Nicotine is highly water-soluble; the reuse-loop data shows chitosan coagulation already drops it to ND in effluent. | LC-MS nicotine on pulp methanol extract before/after washing. Acceptance >=95% removal; else add wash or hot-water pre-wash (M-02 style). |
| 10 | Refining/sheet equipment substitutions | `parameter_not_located` (Jokro and TAPPI are specific instruments); `ai_proposal`: lab refiner or kitchen blender 2 min as refining substitute; hand sheet mold for sheets | The team will not own a Jokro mill; °SR 46 indicates high refinement — blender trials must show bonded sheets. | Sheet tensile vs [S2] Table 4 (target same order: traction index 5-12 kNm/kg); if far below, refinement is the suspect. |

## 4. Safety notes
- **Caustic liquor:** NaOH 1% cook and pH-11 bleach are corrosive; face shield, nitrile gloves, add alkali to water. Boiling NaOH liquor foams — headspace >=50% of vessel volume. [S2 protocol]
- **Dark liquor is the hazard center of this route:** nicotine **35.4 g/L** (dermally toxic), NNK 3.1 mg/L (carcinogen), COD ~30 g/L. All transfers in closed or hooded containers; nitrile gloves; no skin contact; every drop to the reuse loop or licensed disposal, never to drain. [S2 Tables 5-6]
- **Acidification:** HCl 6 N — fumes and exotherm; add acid slowly, ventilated area. [S2 sec. 3.2]
- **Heating:** source used LPG flame; replace with electric hotplate (flammable-gas substitution is this plan's choice, not the source's).
- **Ozone step: do not replicate** — the source itself shows it ineffective (COD often rose); the hazard (oxidant gas) buys nothing.
- **Pressure:** patent claims run to 100 atm [S1 claim 6]; every demonstrated run is atmospheric. No pressure vessels — the charter's standing ban applies.
- **Lignin precipitate and coagulation sludge:** concentrate nicotine/metals; hazardous waste stream, licensed disposal.
- **Material stop-condition:** metals are characterized in liquor (favorable) but NOT in pulp (row 8) — route on hold for product-facing work until ICP-MS passes.
- Desk research authorizes no physical trial: qualified facility, risk assessment, lawful waste handling, named human actor.

## 5. What the team must verify in lab
Ordered by information value:
1. **Lab cook + mass balance** (100 g butts, 10 L/kg, 1% NaOH, 3 h boil): FT-IR deacetylation check, washed-dry pulp mass. Confirms/kills rows 2, 3, 4. Acceptance: acetate bands gone; pulp 25-45% of feed.
2. **Hand sheet vs source Table 4:** grammage, thickness, whiteness, tensile. Acceptance: same order as source values (traction index 5-12 kNm/kg). Confirms the paper-quality premise end-to-end (rows 10, and row 5 if pH<9 rinse used).
3. **Liquor triangle:** COD + nicotine + 6-metal ICP on raw liquor; acidify pH 3 -> COD removal ~20% (source value); reuse x3 with COD tracking. Confirms/kills rows 7, 9. Decision rule: COD trend parallel to [S2] Table 11 -> loop works; sodium/conductivity runaway -> size a purge.
4. **Metals gate:** ICP-MS on washed pulp (row 8). Gate for any product-facing claim.
5. **Bleach trial** (row 6) only if a lighter grade than cardboard is the goal.

## 6. Sources
- [S1] BR 0305004 B1 (PI 0305004-1 A) — "Reaproveitamento de fibras de acetato de celulose e filtros de cigarro para obtencao de celulose e papel", Fundacao Universidade de Brasilia; inventors Duarte M.A.B., Suarez P.A.Z., Costa T.H.G.R.; filed 2003-10-06, granted 2014-11-11 (RPI 2288); IPC D21C 5/02. Shelf: `sources/br0305004b1/`. Legal: 20y-from-filing term ends 2023-10-06; Art. 40 sole-paragraph 10y-from-grant extension ends 2024-11-11; **expired under either interpretation (computed from disclosed dates; INPI RPI record check still pending as formal confirmation)**.
- [S2] Teixeira M.B. d'Heni, Duarte M.A.B., Garcez L.R., Rubim J.C., Gatti T.H., Suarez P.A.Z. (2017). "Process development for cigarette butts recycling into cellulose pulp." Waste Management 60:140-150. doi:10.1016/j.wasman.2016.10.013. Shelf: `sources/teixeira-cellulose-pulp/` (text.md + document.pdf). Company status (Poiato pilot, tons processed) is the paper's own statement — company self-report, not measurement.
- [S3] Teixeira M.B. d'Heni (2016). PhD thesis, Universidade de Brasilia — "Caracterizacao do efluente da producao de polpa celulosica por bitucas de cigarro e proposta de tratamento." Shelf: `sources/teixeira-2016-thesis/`. Yield figures not located in the thesis text as of this session (marked `parameter_not_located`); re-check when the full text is re-indexed.
- [S4] Moroz et al., toxicity review — shelf: `sources/moroz-toxicity-review/` (contaminant classes only).
- Registry: entry `unb-alkaline-pulping` (this plan resolves its gaps: patent number = BR0305004B1; legal status = expired by computation; reagent = NaOH 1%; the thesis cross-link).

**Next:** the [ranking](../ranking.html) shows where this plan sits, and
[INV-01](../inventions/INV-01-split-loop-refinery.html) borrows this route's alkaline cook for
its pulp stream.
