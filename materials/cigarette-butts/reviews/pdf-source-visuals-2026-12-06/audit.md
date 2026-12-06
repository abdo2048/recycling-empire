# PDF source visuals — the permission audit (session 41, 2026-12-06)

The queue item was: *"permission-checked PDF source visuals for M-08, M-03 and M-02 from the
butt-lab extracts, with adapted-versus-reproduced captions."* This is the check that has to come
first. **Nothing is reproduced on the site as a result of this audit, and that is a finding, not a
delay** — two of the three sources do not permit it on the evidence the shelf holds.

## The rule the site already follows

A diagram may not introduce a claim (`template/HOUSE-STYLE.md` § 9). A *reproduced* figure is
stronger than that: it is someone else's expression, so it needs a licence, and the caption has to
say which of two things the reader is looking at:

| Caption form | When it is used | What the caption must say |
|---|---|---|
| **Reproduced** | The rightsholder's licence permits it, or the owner's stated internal-use basis applies (see *Outcome — session 43*) | "Figure reproduced from <citation>, <licence>, <link>." — nothing else, no "adapted" |
| **Redrawn** | Always available: the *facts* in a figure are not protected, the expression is | "Redrawn by this project from the values reported in <citation>; not the published figure." + the values used |
| **Neither** | No licence, and no reported values that would support a redraw | No visual. The citation carries the claim. |

An image that is neither licensed nor a redraw is not "adapted" — calling it that would be a false
provenance statement, which this corpus treats as the worst kind of error.

## Per source

### M-08 — Kurmus PhD thesis, RMIT University

- **Holder:** the author (Hossam Kurmus); RMIT's repository deposit typically grants RMIT a
  non-exclusive right to make the thesis available and does **not** relicense the figures.
- **What the shelf records:** `sources/kurmus-thesis-fired-clay-bricks/SOURCE.md` — "RMIT research
  repository (thesis; operator-supplied)". No licence line, no CC statement, no permission letter.
- **Verdict: reproduction BLOCKED.** The repository page's own licence statement (or a written
  permission) would have to be captured before any figure is placed.
- **What is possible now:** a **redraw** from the thesis's reported values — compressive strength
  vs loading (1 wt% at 30.8 MPa), the thermal-conductivity drop, the furnace-energy drop, and the
  Ch.5 leachate margins at each pH. Those numbers are already in the corpus (Table A note, M-08
  § 3/§ 5), so a redraw needs no new extraction and no permission.

### M-03 — Teixeira et al. 2017, *Waste Management* 60:140–150 (Elsevier)

- **Holder:** Elsevier. The shelf records only the DOI
  (`sources/teixeira-cellulose-pulp/SOURCE.md`); the article is a subscription publication.
- **Verdict: reproduction BLOCKED.** Reuse of a figure in a third-party web page needs a RightsLink
  permission (or the publisher's written consent). A reader's own access does not carry that right.
- **What is possible now:** a **redraw** from the reported values — the 35-cook liquor
  characterization, the Table 8 COD-at-pH-3 figure (20.1%), the chitosan jar-test grid
  (21.5 → 66.6% COD), the Table 10 nicotine non-detect, the 7-cycle reuse — all of which the corpus
  already quotes (M-03 and INV-01 Stage E). Same rule as M-08.

### M-02 — De Fenzo, Giordano, Sansone 2020, *Materials* 13(21):4710 (MDPI)

- **Holder:** the authors, published by MDPI under an open licence. The paper is open access
  (PMC7659942), and MDPI's *Materials* publishes research articles under **CC BY 4.0**, which does
  permit reproduction with attribution.
- **What the shelf records:** `sources/defenzo-2020-materials/SOURCE.md` — "open access; no
  paywall", DOI 10.3390/ma13214710, PMID 33105718, PMC7659942. The licence *line itself* is not
  captured.
- **Verdict: reproduction PERMITTED IN PRINCIPLE, pending two captures:** (1) the article's own
  licence statement, quoted on the page it is taken from; (2) the file. The shelf holds no
  `document.pdf` for this source ("not yet shelved" in its SOURCE.md).
- **What is possible now:** the **redraw** route again (FTIR bands 1739/1371/1214 cm⁻¹, Tg 192 vs
  193 °C, the 367 °C degradation peak, ~10% residue), and — once the licence line and the file are
  in hand — the **reproduced** route with an attribution caption.

## What blocks the images themselves

The image files live in **butt-lab**, outside this repository, and neither this session nor the
corpus has them. Landing any picture needs, per figure:

1. the exact file (figure number noted from the PDF, not guessed);
2. the rightsholder's licence line or permission, quoted in the SOURCE.md of that source;
3. a caption in one of the two forms above;
4. `measure_figures.py` only if it is a *diagram this project drew* — a reproduced raster is an
   `<img>`, so no baseline entry and no figure-gate involvement.

## Outcome — session 42 (same day)

**M-02 landed, lawfully, and only M-02.** The capture was taken from the open-access record itself,
not from a shelf PDF: the PMC page carries the licence sentence verbatim — *"© 2020 by the authors.
Licensee MDPI, Basel, Switzerland. This article is an open access article distributed under the terms
and conditions of the Creative Commons Attribution (CC BY) license"* — and Figure 1 (optical + SEM
micrographs, unused vs recovered CA) was downloaded from the PMC record at 742x590. It ships as
`figures/source/defenzo-2020-fig1.jpg`, is copied to `assets/source/cigarette-butts/` at build time,
and is placed at the end of M-02's section 1 with a **reproduced** caption naming the authors, the
article, the licence and "not adapted".

The licence sentence is now recorded in that source's `SOURCE.md` under a **Licence** heading, so the
next session does not have to re-derive it.

**M-08 and M-03 remain blocked** exactly as above: no licence line exists to capture, and neither a
thesis nor a subscription article can be reproduced on a public page without written permission. The
redraw route from reported values is still open for both, and is the next honest visual for them.

## What this audit changes on the site

The M-02 page gained one reproduced figure and one caption. Nothing else changed: no claim, no
number, no label. The audit exists so the item cannot be quietly "done" with an unlicensed scan and
a caption that calls it adapted.

## Outcome — session 43 (same day): the rights basis, and the redraws that landed

**The owner has stated the rights basis directly:** this corpus is an internal working document, the
PDFs were obtained from public pages or through the owner's own institutional access (an EKB
account), and licence clearance is not a constraint on what is reproduced here. Recorded because it
changes the `Reproduced` row above — not argued with.

What that changes, and what it does not:

- **The permission gate comes off.** A figure may be reproduced from a shelf PDF without first
tracing a licence line. The caption is unaffected: it still states the citation, the licence *when
one is known*, and whether the image was adapted. The caption is a provenance statement, and a false
provenance statement — calling an unadapted scan "adapted", or a redraw "reproduced" — stays the one
error this corpus treats as worst.
- **It reproduced nothing this session, because no PDF is in this repository.** `**/*.pdf` under the
  working tree returns zero files: the shelf PDFs live in butt-lab, outside this repo. Reproduction
  needs the file placed in `materials/cigarette-butts/figures/source/` first. M-02's Figure 1 remains
  the one reproduced image on the site.
- **The redraw route never needed permission, and it landed.** The redraw is the route for a source
  whose figure cannot be shipped as-is: the facts in a figure are not protected, the expression is.
  Two charts now carry the reported values of the two blocked sources —
  `figures/m08-dose-results.svg` (M-08: strength 48.6 / 30.8 / 27.2 MPa at 0 / 1 / 2 wt% against the
  5–10 MPa minimum, conductivity 0.463 → 0.393 W/mK, furnace energy 6.85 → 6.30 kWh measured, density
  2114 → 1983 kg/m³, the 10 wt% Gen-1 collapse to 3 MPa, and the two gates) and
  `figures/m03-liquor-ladder.svg` (M-03: COD 29,986 → 23,959 after HCl to pH 3 → 10,015 after
  chitosan at 0.80 g/L and pH 9, the 7-cycle reuse plateau, nicotine not detected after coagulation,
  and the pulp-metals gate that stays shut). Both carry the **redrawn** caption form verbatim in
  their sources lines, plot only values their page already quotes, and were measured with
  `measure_figures.py` before shipping (2 new baseline entries; the ten existing entries untouched).
- **One caution, stated once.** The built site is served by GitHub Pages at
  `https://abdo2048.github.io/recycling-empire/`, which is publicly reachable even though the project
  is internal. If internal-only is the intent, that is a hosting/access decision (Cloudflare Access,
  or a private repository), not a caption decision — it is outside what this audit can settle.
