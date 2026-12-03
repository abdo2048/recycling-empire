# AGENTS.md - orientation for any AI (or human) working on this repository

**Read this file first.** It is the only file you need before you start. Everything it points to is
authoritative; nothing here duplicates a rule, so nothing here can drift out of date.

**What this repository is.** One knowledge base per recyclable material. Each material is a folder
of markdown (the source of truth) that a dependency-free Python builder renders into a static site.
Right now: **one material** (cigarette butts) - 130 shelved sources, 146 markdown files, 140 built
pages, 8 action plans, 1 invention, 19 review files across 5 review rounds.

---

## 1. The map

| Path | What it is | Rule |
|---|---|---|
| `PLAYBOOK.md` | the reusable method: phases, labels, review protocol, endpoint rule | **read in full before your first session** |
| `START-A-NEW-MATERIAL.md` | how to open material #2 | read only when starting a material |
| `SITE-DESIGN.md` | the UI/UX contract the builder must satisfy | read before touching CSS or the builder |
| `materials/<slug>/` | the material: charter, sources, plans, ranking, state, log, reviews | **work only inside your material's folder** |
| `materials/<slug>/STATE.md` | the resume file: what phase, what is done, what is next | **read at the start of every session, update before you stop** |
| `materials/<slug>/llms.txt` | that material's machine map (published at `/llms.txt`) | one per material; see § 7 |
| `materials/<slug>/reviews/<round>/` | one folder per review round: brief, findings, accepted | reviewers never edit the material in place |
| `tools/site-builder/` | the builder (`build.py`), the assets, the gates | changes here affect every material |
| `tools/session_check.py` | the one-command session check | **run it before you push** |
| `template/` | the skeleton a new material is cloned from | a new material starts from here |
| `docs/` | the built site (GitHub Pages serves main:/docs) | **generated - never hand-edit; rebuild instead** |

## 2. Where to start, in order

1. `PLAYBOOK.md` (92 lines) - the method.
2. `materials/<slug>/STATE.md` - the resume file. The 2-minute test: can you answer *what phase,
   what task, what is next* from this file alone? If not, the previous session failed.
3. `materials/<slug>/charter.md` - the four evidence labels and the material's stop-condition.
4. The task itself.

## 3. Invariants - never break these

These are not restated here on purpose. Each one has one owner; follow the owner.

| Invariant | Owner (read this) |
|---|---|
| The four evidence labels and their meanings; no statement on a non-trivial claim without one | `materials/<slug>/charter.md` |
| The metals stop-condition (Cd/Pb/As/Hg uncharacterised = the route is on hold) | the material's `charter.md` and `STATE.md` |
| Desk research authorises no physical trial; qualified facilities, a named human actor, risk assessment | `PLAYBOOK.md` |
| The review protocol: reviewers propose, the owner arbitrates, accepted items merge, the version bumps | `PLAYBOOK.md` |
| Never publish the brigade tonnage bare: 118.4 t as reported AND ~52 t corrected, always together | `materials/cigarette-butts/reviews/round-1-external-attack-review/accepted.md` |
| The 2013 PE INTERNATIONAL deck names analytes, not concentrations - never read it as levels | same folder |
| Closed hunts: gamma dose/dwell (withheld by design), Belmont CA 2021 (unverifiable), the full PE report (withheld by design) | `STATE.md` "Next up" and the round-1 folder |

## 4. Traps in this corpus - the ones that will bite you

Every row here cost a real defect. They are not in the corpus docs; they are here so you do not
rediscover them.

| Trap | What happens | Where it bites |
|---|---|---|
| **Five code namespaces use an F-like code.** `F0`–`F6` = the glossary's method families; `B1-F0`–`B1-F5` = the batch-01 read record's own families (F4/F5 mean dense-fluid / pulping there, biological / material incorporation here); `round-1 finding F1`–`F15` = the adversarial review's findings; `Fr1`/`Fr2` = M-04's patent fractions; `SMP-1`–`SMP-8` = the ICP-MS plan's sample classes | you cite the wrong thing, or a reader does | `tools/site-builder/gates/family_code_gate.py` (fails the build on an ambiguous code); `reviews/reader-facing-pass-2026-12-01/method-family-mapping.md` states which enumeration the mapping uses |
| **`F1`/`F2` inside M-04** are Keenat's own material fractions (filters / tobacco+paper), not families | you "correct" a fraction into a family | `methods/M-04-keenat-dry-thermal.md` (now written Fr1/Fr2) |
| **`S1`-`S5` (INV-01 streams) vs `S1`, `S2` (source numbers)** | you link a stream to a source | glossary, "Codes on this site" |
| **A label written in square brackets renders as a bare word.** `[ai_inference]` is literal text; only the backtick form becomes a chip | the reader sees "[source_supported]" and thinks it is a broken link | any page; write the label as `ai_inference` |
| **A bare `&` in an SVG silently truncates the XML.** The browser stops parsing; the rest of the diagram simply is not there, with no error | m06 lost four lines, including its whole sources note | any figure in `materials/cigarette-butts/figures/` |
| **`overflow-wrap: anywhere` on a table cell** changes min-content sizing and lets a heading break per character | score-table columns collapse to one letter wide | `docs/assets/style.css` |
| **`.sr { left: -999px }`** is not visually hidden for long text - the box is shrink-to-fit and its tail wraps back into view | a full-width line of text across the page | `docs/assets/style.css` |
| **A wide table must never change the page grid** | one page becomes a different width and loses its rail | `SITE-DESIGN.md` 12c |
| **`docs/` is generated.** Hand-edits are overwritten by the next build | your fix disappears | `tools/site-builder/build.py` |
| **The local `markdown` version can differ from CI's** | one page renders slightly differently locally (m06's bold) | commit the sources; let CI build `docs/` |
| **A diagram is measured, not eyeballed.** The baseline freezes the labels AND the boxes; a box that is too small for unchanged text passes a label-only gate | text leaves its box, or a box paints over the one above it | after editing a diagram run `measure_figures.py` (it needs a browser) and commit the new baseline |
| **The CI trigger only covers `materials/`, `tools/` and itself** | a change to `PLAYBOOK.md`, `SITE-DESIGN.md` or `llms.txt` does not rebuild the site, so the live page keeps the old version | the patch is in `reviews/agent-runtime-pass-2026-12-02/ci-trigger-paths.patch`; the GitHub App cannot write `.github/workflows` |

## 5. Session protocol

1. **Read** `STATE.md` (your material) and this file.
2. **Do** the work inside `materials/<slug>/` (or `tools/` for builder work).
3. **Build:** `python3 tools/site-builder/build.py .`  (needs `markdown` + `pyyaml`).
4. **Check:** `python3 tools/session_check.py` - it builds the site, runs every gate, checks the
   version agreement, the records and the label rule, and lists what CI will rebuild. Fix anything
   it prints before you go further.
5. **Record, in this order** (the repo's own order, and the order the next agent needs):
   - `materials/<slug>/LOG.md` - one line, append-only.
   - `materials/<slug>/STATE.md` - in-flight entry, a Done entry, Next up updated.
   - `materials/<slug>/material.yaml` - the `version:` field, with a one-line reason.
   - `SITE-DESIGN.md` - if you changed the UI contract.
   - `materials/<slug>/reviews/<round>/` - if it was a review round.
6. **Commit and open a PR.** The CI workflow rebuilds `docs/` and commits it; a failing build
   leaves the live site untouched (the docs-commit step is skipped).
7. **Do not** commit `docs/` by hand. Do not push to `main` directly.

## 6. Commands

    python3 tools/site-builder/build.py .                 # build the site into docs/
    python3 tools/session_check.py                        # gates + version + records + labels
    python3 tools/site-builder/gates/figure_gate.py       # diagram text must fit its box
    python3 tools/site-builder/gates/measure_figures.py    # re-measure the diagrams after editing one
    python3 tools/site-builder/figures/redraw_type_scale.py # enlarge a diagram's type and reflow it

## 7. The agent layer - three files, each with one job

| File | Job | Who reads it |
|---|---|---|
| `AGENTS.md` (this file) | orientation, invariants-by-reference, traps, session protocol | an agent working **in** the repository |
| `llms.txt` (root) + `materials/<slug>/llms.txt` | the machine map of the site: the material index, the reading path, the reference pages | an agent reading the **deployed** site |
| `tools/session_check.py` | one command that says whether the session is shippable | an agent finishing a session |

The builder publishes `docs/llms.txt` as the root file followed by each material's map, with
`{{SITE_URL}}` replaced by the live base URL. Adding a material adds its map and changes nothing
else. Every material needs its own `llms.txt`; `session_check.py` fails if one is missing.

## 8. If you are an agent working on the **public site** rather than the repo

The deployed site publishes a machine map at `/llms.txt`, and every page carries its own
descriptions, a colour key for the evidence labels, and per-page definitions for screen readers.
Start at `/llms.txt`, then follow the reading path it lists. Quote the evidence label with any
claim you repeat: the corpus is careful about the difference between *a source states this*,
*the project reasoned to this*, *this is an estimate*, and *nobody has published this*.

## 9. House rules for this repository

- Markdown is the source of truth; the builder only presents it.
- Every non-trivial statement carries one of the four labels.
- Conflicting values are both kept, never averaged.
- "Unknown" is never "zero"; a number without its basis is worse than no number.
- Reviews propose; the owner arbitrates; only accepted items merge.
- No claim is added by summarising: the summary must not be stronger than its source.
