# TchaoMegot prior-art + press round — arbitration (session 29)

**Date:** 2026-12-02 · **Reviewed:** the operator-relayed search-AI conversation "SC-CO2
extraction plant price" (Brave Search ask, exported 2026-12-02 01:46), kept verbatim as
`conversation-2026-12-02.md` in this folder · **Owner instruction:** "see it and verify it
might have new info for you — especially [the 1990s-patents claim]" · **Arbitrated by:** the
implementing AI; every load-bearing claim re-verified against primary sources before anything
entered the corpus.

## 1. Verified against primary sources — MERGED

| Claim (conversation) | Verdict | Evidence | Where it landed |
| --- | --- | --- | --- |
| "Patents from the 1990s (US5328934, EP0595184B1) already described SC-CO2 extraction from cellulose acetate cigarette filters at 1400-10,000 psia / 20-80 °C" | CONFIRMED, numbers verbatim | Google Patents full texts: US5328934A (Hoechst Celanese Corporation; inventor David A. Schiraldi; filed 1992-10-27, granted 1994-07-12; CO2 "within the pressure ranges of about 1400 psia to about 10,000 psia and within the temperature range of about 20° C. to about 80° C."; status "Expired — fee related") and EP0595184B1 (granted 1996-03-20; "about 9655 kPa to about 68,9.104kPa (1400 psia to about 10,000 psia)" and "about 20°C to about 80°C"; "Expired — lifetime", anticipated expiration 2013-10-21, lapsed in most designated states from 1996) | New shelf sources `us5328934a` + `ep0595184b1`; M-05 § 1 prior-art block [S5][S6] |
| The FR3102180A1 search report X-cites EP0595184A1 (corpus recorded this at session 3 without reading the document) | CONFIRMED — and now READ | The X-cited document is this family's EP member, granted as B1 | `ep0595184b1` shelved; M-05 § 6 [S1] entry corrected ("EP counterpart not on shelf" removed) |
| New TchaoMegot machine: 200 L/h | 200 L/h CONFIRMED (press); the derived "~144,000 butts/h" NOT merged (no source) | Infonet 2025-05-13: the machine "est capable de dépolluer jusqu'à 200 litres de mégots par heure" | `infonet-2025-tchaomegot-200lh` shelved; M-05 gap row 10 + § 6 [S7] |
| A 300 t/year machine is in service | CONFIRMED (press) | Les Échos: "vient de mettre en service une machine capable de recycler 300 tonnes de mégots par an" | M-05 § 6 [S8] (headline-verified; full text paywalled) |
| Choose France 2026, third year running; regulatory push via Alcome | CONFIRMED (company + regional press) | tchaomegot.com news post "pourquoi TchaoMegot appelle à faire évoluer la réglementation après Choose France 2026"; Courrier Picard profile 2026-11-26 (title verified) | M-05 § 6 [S9] |
| De Cesaris / Sapienza CA-recovery work exists and is relevant | CONFIRMED and SHELVED — provenance gap closed | PubMed 38663594 abstract verbatim (Sci Total Environ 2024;929:172677, doi 10.1016/j.scitotenv.2024.172677; 90 °C hot-water + 58-68 °C hot-ethanol wash; CA cryogels with 15% w/w activated carbon; adsorption yields >79.6%); IRIS handle 11573/1740328 ("tesi completa", CC licence, 8.51 MB, 2025) | `cesaris-2024-stoten` + `cesaris-2025-phd-thesis`; the 2024 paper's per-butt masses were ALREADY used in `methods/research/2026-11-25-arena/csv/butt_mass_triangulation.csv` without a shelf row — the gap is now closed |

## 2. CORRECTED on merge (the conversation's imprecisions)

1. "FR3102180A1 (filed April 2021)" — wrong: filed 28.01.2020, priority 22.10.2019; 23.04.2021
   is the A1 publication date. The corpus's existing record stands and was not repeated.
2. "SC-CO2 extraction from cellulose acetate cigarette filters" — the 1990s feed is
   filtered-cigarette MANUFACTURING waste (factory rejects that never reached market; the
   patent's own words). Applying the process to POST-CONSUMER smoked butts is the TchaoMegot
   step, and the contaminant-load difference (no smoke residues in factory rejects) is exactly
   what this corpus cares about. Stated explicitly in M-05's prior-art block.
3. The 1990s patents call CO2's 30 °C / 72.9 atm point the "triple point" — that is the
   critical point misnamed; quoted as written and flagged in the SOURCE.md.
4. "The chemistry is old; what TchaoMegot did is the engineering" — adopted, with the corpus
   refinement that the active family's granted core also carries the USE claims (insulation /
   filters / biodegradable plastics, FR3102075B1) and the widest parameter windows
   (FR3102076B3), per [S2]/[S3].

## 3. Plausible but NOT merged (no shelf source; unverifiable from this sandbox)

- €5.3M invested; 32 employees; 10,000+ collection ashtrays; 60 t collected in 2025; "120 t in
  2027" (which also conflicts with Le Parisien's "300 tonnes, d'ici à 2027" — the press itself
  is not settled on the collection-vs-capacity framing); "10 t in 2024"; the original 10 L/h
  machine; "~12 months of adjustments" (Courrier Picard 2026-11-26 — article exists, full text
  not fetched); "repose sur une machine existante qu'il a modifiée" (Usine Nouvelle 2021 —
  paywalled); INERIS validation of the process; REACH-compliant fiber (BipiZ); "99.7%/0.3%" as
  machine yields (already held as press figures, not in the patents — M-05 row 5 unchanged).
- None of these change a decision rule; all are company/press self-reports. A Courrier Picard +
  Usine Nouvelle full-text fetch is queued as an optional desk hunt.

## 4. NOT corpus material (chat opinion — rejected)

- The plant-price table ($5k-$4.3M+ bands; US-vs-China landed costs; HS-code tariffs) — vendor
  marketing and aggregator pages, none independently verifiable from this sandbox, and the
  corpus holds no TEA to anchor them against. If the team ever prices a pilot plant, that is a
  labeled desk hunt with verifiable vendor quotes, not a merged chat table.
- The "who could help" table (Matignon, Rellex, SCF Technologies, "Julien Paque himself") and
  the reverse-engineering effort estimate ("P&ID in 2-4 weeks") — advice, not evidence. Its one
  actionable item (the Rome thesis) is verified and shelved above.
- The competitor table (TerraCycle / Code Effort / FiltraCycle) — TerraCycle is deeply covered
  (M-06); Code Effort and FiltraCycle are UNVERIFIED names from the chat. Possible future hunt;
  not merged.
- The US regulatory notes (RCRA / OSHA / EPA) — the corpus makes no jurisdictional legal
  claims; out of scope by charter.

## 5. Merge record (session 29)

- New shelf sources (5): `us5328934a`, `ep0595184b1`, `cesaris-2024-stoten`,
  `cesaris-2025-phd-thesis`, `infonet-2025-tchaomegot-200lh` (INDEX 125 -> 130).
- M-05: sources meta extended; § 1 prior-art + press blocks added; gap row 10 gains the
  press-verified capacity figures; § 6 [S5]-[S9] added; "EP counterpart not on shelf" quote
  corrected. The edit is additive-only (numeric preservation gate: every pre-existing numeric
  literal survives).
- No other M-plan, ranking, registry or INV-01 row touched — the ranking scores do not move
  because the family's X-citation was already priced into M-05's Evidence/Legal rows at
  session 3, and expired prior art does not change the active-family legal picture.
- material.yaml v0.15.0 -> v0.16.0.
