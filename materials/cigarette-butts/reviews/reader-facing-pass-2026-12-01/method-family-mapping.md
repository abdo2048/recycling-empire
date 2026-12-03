# Method → family mapping

**Status: arbitrated and merged.** The owner arbitrated this mapping on 2026-12-01 (session 23):
recommendation 1 (the B1- prefix in the reader-facing layer) and recommendation 3 (M-04's fractions
renamed Fr1/Fr2) landed then, and recommendation 2 (the glossary's family anchors) landed with them.
The remaining part landed on 2026-12-03 (session 33): every family code inside the two batch-01
reports now carries the prefix, and this document states out loud which enumeration its own columns
use.
Written 2026-12-01 against `materials/cigarette-butts/` at commit `14b758a` (site v0.10.0).

**Label: `ai_inference`.** A family assignment is a judgement about *what physically happens to the butt* — it is not stated by any source, and where it is marked **corpus-anchored** below, the corpus itself already makes the assignment. Nothing here may be merged as `source_supported`.

**Which enumeration this mapping uses (stated 2026-12-03, session 33).** In the §2 table below, the
**Primary** and **Secondary** columns use the **reader glossary's F0–F6** — enumeration (B) — because
that is the numbering the published site uses. Where a route's family comes from the batch-01 read
record itself, the cell carries the **B1-** prefix instead (M-05's B1-F4, M-03's B1-F5), because
that is how the corpus now cites it. A **bare F-code anywhere in this document therefore means the
glossary's family**, and a B1-code means the batch-01 read record's. The one exception is named
explicitly below: M-04's material fractions, which are `Fr1`/`Fr2`.

---

## 1. First, a problem that has to be solved before any mapping

The corpus contains **two different F-number enumerations**, and they agree on F0–F3 and disagree completely on F4 and F5.

**(A) The batch-01 read record** — `reports/final/batch-01-synthesis.md`, §"Family disclosures, limits, and conflicts", each row with a frozen source reconstruction behind it:

| Code | Family (A) | Method anchored to it in the corpus |
|---|---|---|
| B1-F0 | staged water/ethanol washing | De Fenzo |
| B1-F1 | mechanical separation and aqueous washing | MéGo! |
| B1-F2 | dry treatment and extrusion composite | Keenat |
| B1-F3 | solvent dissolution/recovery | CN106928486, CNR, Cerdia |
| B1-F4 | **dense / pressurised-fluid extraction** | the SC-CO₂ patent |
| B1-F5 | **pulping / deacetylation to cellulose** | UnB |

(The codes in this table are written with the **B1-** prefix, which is how the corpus cites them from
2026-12-03; the frozen read record itself writes them bare.)

**(B) The reader-facing glossary** — `GLOSSARY.md`, §"The seven method families":

| Code | Family (B) |
|---|---|
| F0 | staged washing ✓ same |
| F1 | mechanical / physical ✓ same |
| F2 | thermal ✓ same |
| F3 | chemical ✓ same |
| F4 | **biological** ✗ — (A) says pressurised-fluid extraction |
| F5 | **material incorporation** ✗ — (A) says pulping/deacetylation |
| F6 | **product routes** — did not exist in (A) |

**So the same code names two different things in two documents that are both on the shelf.** A reader who met "F5" in the final report and "F5" in the glossary was being told two incompatible things. The glossary noticed a *third* collision and wrote it down:

> **One collision worth knowing.** In the batch-01 files, `F3` means a minority-dissent recycling position argued by one panel worker. In the batch-02 method files, `F3` is the chemical family. Both uses are real and neither has been rewritten, so when you meet a bare `F3`, check which file you are in. The reader site refers to families by name, not by number.
>
> **Closed 2026-12-03.** The two batch-01 reports now write their family codes with the **B1-**
> prefix throughout, so a bare `F3` on the site means the chemical family and nothing else.

And a fourth, found while preparing this mapping: **M-04 (Keenat) used "F1" and "F2" for its own material fractions** — F1 = the filter fraction, F2 = the tobacco-and-paper fraction (`methods/M-04-keenat-dry-thermal.md:22, 31, 50, 60`). Nothing to do with families at all. **Done (2026-12-01):** they are now written **Fr1/Fr2**, with a line on that page saying they are the patent's own fractions.

**Recommendation (three small changes, no rewrite of frozen material) — all three are now done:**
1. **Freeze the batch-01 enumeration with a prefix** in the *reader-facing* layer only: families from the frozen read record are cited as **"B1-F4"**, **"B1-F5"** in the synthesis report, with one line at the top of that report saying so. The butt-lab archives stay byte-identical. *Done 2026-12-01 for the glossary and the report's own table; completed 2026-12-03 — every family code inside both batch-01 reports now carries the prefix, in the prose and in the link texts, and the validation report gained the same alias note.*
2. **Extend the glossary table with the anchors** — family name, then the methods that sit in it — which is the mapping in §2 below. That single addition dissolves most of the collision for readers, because a reader looking at "F5" in the glossary sees "material incorporation — M-08 fired bricks" and one looking at the synthesis sees "B1-F5 — UnB alkaline pulping". *Done 2026-12-01.*
3. **Rename M-04's fractions** to "fraction 1 (filters)" and "fraction 2 (tobacco + paper)" on first use, or prefix them "Fr1/Fr2". Low risk, four mentions. *Done 2026-12-01 — they are Fr1/Fr2.*

---

## 2. The mapping

**Primary family** = the family that determines what the route *produces*. **Secondary** = a further stage the route genuinely performs. Both are stated because a family is defined by what happens to the butt, and most routes do more than one thing.

| Route | Primary | Secondary | Why | Basis |
|---|---|---|---|---|
| **M-01** MéGo! water wash | **F1** Mechanical / physical | F0 staged washing | Mill at 1 kg/min → three-level sieve → density separation floats the filter off the paper. The product *is* the separated filter. The three decontamination tanks in series are also staged washing. | **corpus-anchored (A): "F1: mechanical separation and aqueous washing … MéGo!'s abstract describes mechanical separation, staged water washing, water recycling, drying and milling"** |
| **M-02** De Fenzo water/ethanol + acetone film | **F0** Staged washing | F3 chemical | Hot water 50 °C/60 min → three cold rinses → two ethanol 99% washes → dry; the acetone step then dissolves the CA to cast a film. The purification is the staged wash; the film step is the chemical one. | **corpus-anchored (A): "F0: staged water/ethanol washing … De Fenzo reports filter washing, recovery of CA-containing material … and a later acetone film-casting demonstration; the film is described as brittle"** |
| **M-03** UnB alkaline pulping | **F5** *(B) material incorporation* — but see note 1 | F3 chemical / **B1-F5** pulping | The product is pulp sold into cardboard (material incorporation); the mechanism is alkaline deacetylation of the acetate (chemical), which is what the batch-01 record calls pulping/deacetylation. | **corpus-anchored (A): "F5: pulping/deacetylation to cellulose … conversion of CA toward cellulose, pulp, dark liquor and acid precipitation/recycle"** — but (A) F5 ≠ (B) F5. Under (B) it is F5 by product and F3 by mechanism. |
| **M-04** Keenat dry thermal + extrusion | **F2** Thermal | F6 product routes | Drying/depollution at 180–240 °C then thermoplastic compounding; the output is a composite (street furniture), not a purified CA. | **corpus-anchored (A): "F2: dry treatment and extrusion composite … the output is a composite, not a purified CA isolate"** |
| **M-05** TchaoMegot supercritical CO₂ | **B1-F4** dense/pressurised-fluid extraction | F3 chemical | Prepared fibre contacted with a dense fluid (preferably CO₂) at 280–320 bar, with co-solvents and chelants; the retained fibre and the concentrate are the outputs. | **corpus-anchored (A): "F4: dense/pressurized-fluid extraction … prepared fibre contacted with dense fluid, preferably CO2 … the company separately names retained fibre, concentrate and fluid recycle"** — under (B) this is F3, because SC-CO₂ is a solvent. |
| **M-06** TerraCycle route | **F1** Mechanical / physical | F4 biological + F6 product routes | Shred → sort → compost the tobacco and paper → pelletise the filter fraction → compound into pallets and furniture. The registry's own `mechanism_class` is `unknown (sanitize step secret)`, so the sanitation step cannot be assigned to any family. | **proposed** (`ai_inference`) from the disclosed chain; **corpus-anchored (A)** for the shredding half ("F1: mechanical separation … with company variants") |
| **M-07** whole-butt pyrolysis | **F2** Thermal | F6 product routes | Pyrolysis at 650–750 °C with N₂: oil, char, gas. | **corpus-anchored (A):** F2 covers "dry treatment … includes pyrolysis and energy recovery" under (B) |
| **M-08** RMIT fired-clay bricks | **F5** Material incorporation | — | The butt is an additive (0.5–2 wt%) inside a brick body; the 1,050 °C firing is a manufacturing step, not a conversion of the butt. | **proposed** (`ai_inference`) — (A) has no family for it; (B) F5 fits exactly |
| **INV-01** split-loop refinery | **hybrid** — no single family | F1 + F0 + F3 + F2 + F5 | Its own metadata says so: "hybrid (wet-mechanical split + solvent polish + alkaline cook + unified liquor loop + pyrolytic end-of-life)". Assigning it one family would hide the invention's actual claim. | **proposed** (`ai_inference`), from the document's own family field |

**Note 1 — the one genuinely contested cell.** M-03 (UnB) sits in the collision zone: under the batch-01 read record it is B1-F5 (pulping); under the glossary's reader-facing taxonomy, pulp sold into a cardboard factory is F5 (material incorporation) by product, and alkaline deacetylation is F3 (chemical) by mechanism. **Both readings are defensible; the corpus does not decide it.** My proposal: record it as **F5 (material incorporation), mechanism F3**, and note the batch-01 alias **B1-F5**. If the owner prefers the batch-01 reading, the glossary's F5 description needs "pulping to cellulose" moved in, and "material incorporation" pushed to a new code. That is a one-line change either way — but it must be made deliberately, not by accident.

### The five batch-02 proposals — already self-declared

The proposals carry their family in their own heading, and under the **batch-02** usage F3 = the chemical family:

| Proposal | Declared family | Check |
|---|---|---|
| P1 M01-Gate — dry pneumatic + triboelectric pre-fractionation | (none — it is a **gate** on M-01) | consistent: it diverts ash and fines before M-01's wet stages |
| P2 J-H-01-M — counter-current wash + GAC/IDA polish | F1 | consistent: it extends M-01's mechanical/aqueous wash |
| P3 F3-SC — microfiltration + staged EtOH/CO₂ anti-solvent | F3 | consistent: solvent dissolution and recovery |
| P4 F2-VSC — vacuum-vented extrusion + acid/S-GAC capture | F2 | consistent: thermal processing with off-gas capture |
| P5 F5-ED — alkaline deacetylation + BMED NaOH/acetic-acid recovery | F5 | **tension** — under (B), F5 is material incorporation, and P5 produces recovered NaOH and acetic acid rather than a filler. Its F5 may come from the batch-01 five-family set, where B1-F5 meant pulping/deacetylation — which *would* fit P5's alkaline deacetylation. Another instance of the same collision. |

---

## 3. The other 22 cards — a mechanical rule from the registry's own field

The registry already carries a `mechanism_class` on all 30 entries, which maps onto the families without judgement for most cards. Proposed rule:

| `mechanism_class` | Family | Cards |
|---|---|---|
| `wet-chemical` (staged water/ethanol) | F0 staged washing | C-16 (Green staged water/ethanol CA extraction — the De Fenzo duplicate), C-01, C-14 |
| `solid-liquid extraction`, `solvent`, `solvent (green)`, `solvent_extraction` | F3 chemical | C-07, C-17, C-02, C-04, C-12, C-22, C-13 |
| `thermal/carbonization`, `thermal/energy-recovery`, `dry-thermal` | F2 thermal | C-09, C-10, C-11, M-04, M-07 |
| `biological/enzymatic` | F4 biological | C-15 (KR microbial composting) |
| `construction-material`, `thermal/construction-material`, `polymer-processing` | F5 material incorporation | C-19 asphalt, C-20 concrete, C-21 3D printing filament, M-08 |
| `supercritical-fluid` | F3 chemical (primary), B1-F4 (alias) | M-05 |
| `unknown (sanitize step secret)`, `TBD`, blank | **not assignable** — leave the family empty rather than guess | M-06, C-03, C-08, C-09, C-01 |

**A card with no family is more honest than a guessed one.** Six entries would carry no family; that is the correct outcome for two of them (M-06's mechanism is secret, C-08 is a filter-rod regeneration that does not process litter).

---

## 4. What to implement

1. **Add a `families:` field to each method's front-matter** (`families: [F1, F0]` for M-01; `families: []` for M-06), beside the existing `family:` field, which means something different (the registry's `mechanism_class`-style grouping: wet-chemical, solvent, thermal). **Rename the existing field to `family_class`** at the same time, or the two will be confused.
2. ~~**Extend the glossary's family table** with an anchors column (the mapping in §2) and a line naming the batch-01 alias~~ — **DONE 2026-12-01**: the anchors column is in the glossary's family table, and the alias note is in place there and in the two batch-01 reports.
3. **Show the family by name, never by bare number**, wherever a reader meets it — the glossary already says the site refers to families by name. `Mechanical separation` beats `F1`. *Still open: the pages still print the code, so the name is the reader's next click. This is part of the unapplied writing pass.*
4. ~~**Prefix M-04's material fractions** (Fr1 = filters, Fr2 = tobacco + paper) at their four mentions~~ — **DONE 2026-12-01**.
5. ~~**In the batch-01 synthesis report**, add the one-line alias note at the top of §"Family disclosures, limits, and conflicts" so the two enumerations cannot be confused again. No frozen file needs to change~~ — **DONE 2026-12-01**, and **completed 2026-12-03**: every family code in both batch-01 reports now carries the prefix, and the validation report gained the same note.
6. **Add the mapping to the reader glossary CSV** (`reader-glossary.csv` in the pilot package) so the family rows carry the same plain-language tooltip as everything else — e.g. *"F1 — mechanical separation. Grinding, sieving and washing to pull the filter away from the paper, tobacco and ash. Six of the eight methods on this site sit in this family."*

---

## 5. Verification and limits

- Every assignment marked **corpus-anchored** is quoted from `reports/final/batch-01-synthesis.md`, §"Family disclosures, limits, and conflicts", with the frozen reconstruction links the report itself carries.
- Every assignment marked **proposed** is my judgement and is labelled as such. Six of the ten route rows are corpus-anchored; the contested one (M-03) is flagged rather than resolved.
- I did not open the frozen `specs/*-source-reconstruction.md` files in butt-lab; the anchors are taken from the synthesis report's own summary of them. If the owner wants the mapping to rest on the reconstructions directly, that is one more reading pass.
- The card-level rule in §3 is mechanical from `registry/methods.yaml` and needs a pass over the six blank/`TBD` entries.
