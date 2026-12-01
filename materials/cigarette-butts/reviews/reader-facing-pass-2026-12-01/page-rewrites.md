# Pilot rewrites — three pages, fully worked

*Written 2026-12-01 against site v0.10.0 (`7a285a2`) and the v0.10.0 material tree. These are **drop-in replacement blocks**: each names the block it replaces, and each keeps every number, label, citation and claim of the original. Where a block is new, it is new writing only — no new evidence. The other AI (or the operator) applies them; nothing here has been pushed.*

**The three pages:** `methods/M-01-mego-wash.md` (the most-read plan), `inventions/INV-01-split-loop-refinery.md` (the invention), `inventions/scientist-inventor-batch-02-proposals.md` (the page where the labels still show as raw words).

---

# 1 · M-01 — Mego! water-wash cellulose acetate recovery

## 1.1 New block: the lead — insert directly after the H1, before the metadata disclosure

```markdown
This is the best-documented method anyone has published for cigarette-butt recycling: a granted
French patent that describes the whole process step by step, and no numbers anywhere for how well
it actually works. We turned it into a plan a lab could follow, and marked every step the patent
left out as an estimate rather than a fact. It does not tell you whether the recovered plastic is
safe to use — the metals in it have never been measured, and that is the reason it sits on hold.
```

## 1.2 Replace the current §0 summary card with this one

> The current card is one dense paragraph (~130 words, no line breaks, "Priority because it is the
> only butt-recycling patent on our registry…" three clauses deep). The rewrite below keeps every
> fact in it, and adds the four questions a reader arrives with.

```markdown
## 0. Summary card

**What it does.** Mego! (a French company) washes collected cigarette butts to recover the plastic
filter — cellulose acetate — as a fine powder, and can then press that powder into plates for
pallets and street furniture.

**How it works, step by step.**
- **Mill and sieve.** Butts are ground at about 1 kg per minute and passed through a three-level
  vibrating sieve. The filter fraction is kept; the paper, tobacco and ash go another way.
- **Float and sink.** In a water tank the plastic filter floats and the paper sinks — one physical
  difference, no solvent needed. The filter needs at least 20 minutes in the water (30 preferred).
- **Three wash tanks.** The filter moves through three tanks in series to wash out the
  water-soluble toxins, especially nicotine. The patent admits its own limit: some residues, "such
  as tar", need a different solvent that water cannot supply.
- **Water recycling.** A clariflocculation unit (coagulating fine particles so they settle) treats
  up to 1,000 litres of wash water per two-hour cycle, using about 1 kW.
- **Dry, then mill again.** Drying at 100–120 °C, then milling to below 1,500 µm — around 1,000 µm
  preferred.
- **Optional: plates.** The powder can be pressed into plates at 350 °C with a 314-tonne press, for
  pallets, benches and ashtrays.

**How well it is proven.** The patent is the most complete numeric protocol in this field — and it
contains no yield, no purity and no removal-efficiency figures at all. Its only statement about
performance is that harmful pollutants "decrease drastically" [S1 p.3, p.7]. A bench team would
have to measure that for itself.

**What could go wrong.** Spent washes carry nicotine and are hazardous wastewater. Dry milled
powder is an explosible dust. Ethanol, if used to polish, is flammable. Nothing here is a home
experiment — see the safety section.

**What a team would do next.** Measure the things the patent does not: how much plastic comes out,
how clean it is, how much nicotine survives the three tanks, and — the one that blocks everything
else — whether cadmium, lead, arsenic and mercury are in it (row 11).

**Legal.** Granted French patent FR3066128B1, active, expiring 2037-05-15. Commercial operation
in France is blocked until then. Lab verification and non-commercial research sit outside the
patent's prohibition only to the extent French law allows — verify before any use. [S1]
```

## 1.3 First-use glosses to add in §1 and §3

| Where | Currently | Change to |
|---|---|---|
| §1.3 (clariflocculation recycler) | "a clariflocculation recycler treats up to 1000 L of wash water per 2-hour cycle" | "a clariflocculation recycler — coagulating fine particles so they settle out — treats up to 1000 L of wash water per 2-hour cycle" |
| §1.1 | "filter is separated from the organic material" | "filter is separated from the organic material (paper, tobacco, ash)" |
| §2 | "clariflocculation water recycler" | "clariflocculation water recycler (settles the fine particles out of the wash water)" |
| §3 row 2 | "patron examples are 64.4 L/kg … computed" | "the patent's own examples are 64.4 L/kg … computed" |
| §3 row 11 | "ICP-MS on dried product" | "ICP-MS (the trace-metal test) on dried product" |
| §5 item 2 | "HPLC nicotine + ICP-MS metals + leach test" | "HPLC nicotine + ICP-MS (trace metals) + leach test" |

## 1.4 Closing line — add at the foot of the page, after §6

```markdown
**Next:** the [ranking](../ranking.html) shows where this plan sits against the other eight, and
[INV-01](../inventions/INV-01-split-loop-refinery.html) shows what happens when this method's
washing steps are joined to the others.
```

---

# 2 · INV-01 — Split-loop butt refinery

## 2.1 New block: the lead — insert directly after the H1

```markdown
This is a method the AI invented, assembled from the best parts of the plans above. Its purpose is
not a product but a measurement: to weigh and assay every stream that comes out, so that nobody
has to guess where the nicotine and the metals went. No published method in this field has ever
published that balance — that is the gap this one is built to close. Nothing in it has been run,
and two of its five output streams are blocked until a lab measures the metals in them.
```

## 2.2 New block: the "not a home experiment" banner — immediately after the lead

```markdown
> **Not a home experiment.** This is a plan for a qualified laboratory: it involves nicotine-bearing
> liquor, caustic cook chemistry, flammable solvent and a 650 °C furnace. Every step needs a named
> human actor, a risk assessment, lawful waste handling and a partner facility. Desk research
> authorises no physical trial.
```

## 2.3 Replace §0 "The route in one paragraph" with this version

> The original paragraph is 4 sentences of 45–70 words each. The rewrite below keeps every
> component and every stream, and names them in the reader's order.

```markdown
## 0. Summary card

**The route in plain terms.** A pilot-scale route that turns 10 kg of dried whole cigarette butts
into five weighed, testable streams — and weighs and tests all five, every run. It is built from
four methods already on this site: the water wash that floats the filter off the paper (M-01), the
solvent polish that purifies it (M-02), the alkaline cook that turns the leftover paper into pulp
(M-03), and the pyrolysis step that destroys what is left (M-07).

**Why that is the deliverable.** The field's biggest documented failure is the missing mass
balance. A 2026 critical review (Chemosphere) screened 37 candidate studies of thermal-conversion
routes and found no complete toxicant mass balance in any of them, and
INERIS (2018) faulted even the best-in-class route (UnB) for exactly that — "ne réalise pas de
bilan de masse des polluants et ne présente aucun résultat d'analyse chimique portant sur le flux
de pâte cellulosique". This route turns that failure into the method's core output.

**How the metals are handled — routed, not hidden.** No wet stage removes bound metals, so they
are expected to concentrate in the two waste streams (the collected solids and the furnace char).
The ICP-MS test decides whether anything may leave the lab as a product.

**What this document is not.** An invention is not a claim of novelty, patentability, safety or
deployability. Every assumption below is `ai_proposal` or `ai_inference` with a falsifier, and
desk research authorises no physical trial.
```

## 2.4 First-use glosses to add

| Where | Currently | Change to |
|---|---|---|
| §0 | "S1 CA product, S2 pulp, S3 liquor loop, S4 toxin concentrate, S5 pyrolysis outputs" | "S1 the recovered filter, S2 the pulp, S3 the liquor loop, S4 the collected solids, S5 what the furnace makes of them" |
| §1 | "Metals (Cd/Pb/As/Hg) — NOT REMOVED by any wet stage" | "**Metals (cadmium, lead, arsenic, mercury)** — not removed by any wet stage" |
| §1 | "the chitosan coagulation step then removes it to ND" | "the chitosan coagulation step — a natural polymer that pulls particles out of water — then removes it below the detection limit" |
| §1 | "tar/PAH/semi-polars" | "tar, PAHs (the cancer-causing ring molecules in smoke) and other semi-polar compounds" |
| §2 Stage E | "chitosan 0.80 g/L at pH 9" | "chitosan (a shellfish-derived polymer) 0.80 g/L at pH 9" |
| §3 | "Midpoint closure" | "Midpoint closure" — keep, but add one plain line beneath it: *"In plain terms: of the 10 kg that went in, about 7 kg is accounted for as product, pulp or collected solids; the rest is water and the liquor still circulating in the loop."* |
| §3 | "5.25 + 1.2 + 0.5 = 6.95 kg of the 10 kg feed" | keep the arithmetic, and add *"The numbers are what this route predicts, not measurements — each one carries a label below."* |

## 2.5 Closing line — add at the foot of the page, after §10

```markdown
**Next:** the [test-first list](../ranking.html#test-first-for-the-team) is the ordered version of
what this route is for — the metals gate first, then the two kill tests, then the replication
matrix.
```

---

# 3 · Batch-02 proposals — the label fix

## 3.1 What is wrong, exactly

The page shows **23 evidence chips**. Thirteen of them render correctly: the label word is hidden,
the claim is highlighted in the label's colour, the tooltip carries the meaning. **Ten render as
raw words in the prose** — `ai proposal`, `ai inference`, `source supported`, `parameter not
located` — because the builder's label-extension (`wrap_evidence`, `tools/site-builder/build.py`)
only fires for two shapes: a `<code>label: description</code>` colon form, and a bare chip it can
find in the HTML. Inside a bolded lead-in such as `**Concept (`ai_proposal`):**` or a blockquote
label, neither shape matches, so the word is left in the text.

The operator's instruction — *change the direct wording and colour the text like the ai inference
on the same page* — is the right call, and the fix belongs in the builder, not in this one file.

## 3.2 Builder fix (for the other AI) — one shape, not per-page patches

**Do not hand-edit the 52 label words on this page.** Fix the builder so that a label token is
recognised in all three shapes:

| Shape | Example | Current | Required |
|---|---|---|---|
| colon form | `` `ai_proposal`: wet separation `` | works | keep |
| chip in prose | `**Concept (`ai_proposal`):**` | raw word | extend the highlight over the following clause |
| chip in a heading or blockquote label | `> **Concept (`ai_proposal`)**` | raw word | same treatment; if no claim follows, render as a small coloured chip with the tooltip |

Implementation note: `wrap_evidence` already knows how to extend a chip over its sentence. What
it lacks is a rule for chips that sit **inside** a `<strong>`/`<b>` or a blockquote label. The
minimum viable fix is to detect a label token in text (not only in a `<code>` element), replace it
with the standard chip markup, and let the existing extension logic colour the sentence that
follows it; where the following text is inside a heading, colour the heading's clause instead.

**Acceptance test (mechanical):** on every built page, the strings `ai proposal`, `ai inference`,
`source supported`, `parameter not located` appear **only** inside `data-tip` attributes and
`aria-label` attributes — never as visible body text. A grep of the built `docs/` tree is enough:

```bash
grep -rn 'aria-label="[^"]*ai proposal' docs/ >/dev/null && \
python3 - <<'PY'
import re, pathlib, sys
bad = []
for p in pathlib.Path("docs").rglob("*.html"):
    h = p.read_text(encoding="utf-8", errors="replace")
    h = re.sub(r'data-tip="[^"]*"', ' ', h)
    h = re.sub(r'aria-label="[^"]*"', ' ', h)
    h = re.sub(r'(?is)<(script|style).*?</\1>', ' ', h)
    h = re.sub(r'<[^>]+>', ' ', h)
    for m in re.finditer(r'(?i)\b(ai proposal|ai inference|source supported|parameter not located)\b', h):
        bad.append((str(p), h[max(0,m.start()-60):m.start()+40].strip()))
print(len(bad), "visible label words remain")
for b in bad[:10]: print("  ", b)
PY
```

## 3.3 New block: the lead — insert directly after the H1

```markdown
These are five ideas the AI produced when asked what could be added to the methods on this site.
None of them is a complete route — each is a component that could make an existing method better.
Every one carries the test that would show it wrong, and no number on this page has been measured.
```

## 3.4 New block: the "not a home experiment" banner — immediately after the lead

```markdown
> **Not a home experiment.** Two of these ideas use industrial solvents or a 200 °C vacuum
> extruder, and one involves an electrodialysis cell. Any bench work needs a qualified facility, a
> named human actor and lawful waste handling — and the metals gate binds all of them.
```

## 3.5 First-use glosses to add

| Where | Currently | Change to |
|---|---|---|
| §1 | "air-classification (cyclonic winnowing) + triboelectric/electrostatic belt separation" | "air-classification (cyclonic winnowing) + a triboelectric belt — a belt that sorts materials by how much charge they pick up when they rub together" |
| §2 | "granular activated carbon (GAC) + iminodiacetic-acid (IDA) chelating resin polishing" | "granular activated carbon (a charcoal that adsorbs dissolved chemicals) and an iminodiacetic-acid (IDA) resin — a material that binds metal ions — used to polish the wash water" |
| §3 | "microfiltration" | "microfiltration (filtering out particles finer than the filter's pores)" |
| §3 | "anti-solvent precipitation" | "anti-solvent precipitation — adding a liquid that makes the dissolved plastic fall out as solid" |
| §4 | "vacuum-vented twin-screw devolatilization" | "vacuum-vented twin-screw devolatilization — a heated screw press under low pressure that drives off what would evaporate" |
| §5 | "bipolar-membrane electrodialysis (BMED)" | "bipolar-membrane electrodialysis (BMED) — a cell that uses electricity to split a salt solution back into its acid and base" |

## 3.6 The numbers on this page need a stated basis

Not a wording problem — an evidence problem the reader will hit immediately, because the page
opens with simulation outputs that have no source.

| Simulation | Numbers shown | Problem |
|---|---|---|
| P2 J-H-01-M | cycle-20 wash water 517.6 mg/L nicotine, 0.139 mg/L Cd, 0.166 mg/L Pb | no stated basis for the input concentrations |
| P4 F2-VSC | Cd 1.50 → 0.294 mg/kg, Pb 3.00 → 0.594 mg/kg, Hg 0.05 mg/kg, nicotine 1.5 g/kg | no stated basis; the cadmium input sits 2.2–9.4× above the corpus's own litter-matrix anchor (0.16–0.67 mg/kg, Dobaradaran 2017), while Hg and Pb fall inside theirs |
| P5 F5-ED | 61.2 kg pulp, 37.0 kg NaOH, 75.8 kg NaOAc per 100 kg CA | reproduces exactly from DS 2.45 (162/264.9 = 61.2%) ✓ and needs no change |

**Recommendation:** add one line under each simulation — "Inputs: <source and basis>; computed by
<rule>". If the input was chosen by the AI, say so and keep the `ai_inference` label. The arithmetic
in P5 and in the P4 dilution step is correct and should be left alone.

---

# 4 · What stays exactly as it is

- Every number, unit, basis and label in all three source documents.
- Every `[S#]` citation and its target.
- The metals gate wording and force.
- The falsifier ledgers (INV-01 §9, and each proposal's falsification test) — these are the most
  valuable part of the corpus for a student, and they need no rewriting.
- The gap-fill tables' structure. Only the cell *prose* is smoothed; the label, the reasoning and
  the falsifier stay in their columns.
