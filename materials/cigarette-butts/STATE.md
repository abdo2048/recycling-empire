# STATE — cigarette-butts (materials/cigarette-butts/ in recycling-empire; migrated from butt-lab 2026-11-26)
Updated: 2026-12-06 (session 43) | Phase: 6 complete + Phase 7 (site v0.23.0; desk hunt b Wayback re-run >=2026-12-16 pending) | Version: v0.23.0

## In flight right now

Session 43 (this session) - site v0.23.0 - the two redrawn result charts, and the owner's rights
decision recorded. (a) The queue's remaining visual route for the two sources that could not be
reproduced was always open and needed nobody's permission: redraw the FACTS, because the values in a
figure are not protected and its expression is. M-08 gained figures/m08-dose-results.svg at the end of
section 1: compressive strength at 0 / 1 / 2 wt% (48.6 / 30.8 / 27.2 MPa) against the 5-10 MPa
load-bearing minimum, the three measured deltas the page already quotes (conductivity 0.463 -> 0.393
W/mK, furnace energy 6.85 -> 6.30 kWh measured, dry density 2114 -> 1983 kg/m3), the 10 wt% Gen-1
collapse to 3 MPa, and the two safety gates in a strip. M-03 gained figures/m03-liquor-ladder.svg at
the same place: the COD ladder at each treatment step (29,986 -> 23,959 after HCl to pH 3 -> 10,015
after chitosan 0.80 g/L at pH 9), the 7-cycle reuse loop (whose card says 'declared', because the
no-effluent outcome is the paper's claim, not a measurement), and the gate that stays shut, the
pulp's unmeasured metals. Both plot only values their page already quotes: no new claim, no new
number, no new label. Both carry the audit's redrawn caption form verbatim in their sources lines
('Redrawn by this project from the values reported in ... - not the published figure', plus the
values used), and both are measured, not eyeballed: measure_figures.py reports every label inside
its box, clear of every connector and on the canvas, and the baseline gained exactly 2 entries with
the ten existing entries byte-identical (the session-41 trap - a bulk run on a machine without Inter
and Fraunces rewrites all of them with fallback-font metrics). figure_gate.py: 12 diagrams, ALL
FIGURE GATES PASS. (b) The owner stated the rights basis directly: internal working document, PDFs
obtained from public pages or through the owner's own EKB institutional account, so licence
clearance is not what gates a reproduction here. Recorded in
reviews/pdf-source-visuals-2026-12-06/audit.md (the Reproduced row now points at it, and the session
43 outcome records one caution: the built site is served publicly by GitHub Pages). It reproduced
nothing new this session, because no PDF is in the working tree - a reproduction still needs the
file placed in figures/source/ first. (c) Desktop + mobile review pass: 14 page types at 1440, 390
and 360 px - no page scrolls sideways at any width, the header keeps the Search control on screen
(51-54 px tall), the rail measures 230 px on desktop and 350 px at 390. What the pass discovered:
the M-02 raster reports naturalWidth 0 on a probe that never scrolled to it, which is the build's
loading='lazy' behaviour, not a broken path (the src resolves at the right depth and the file serves
200 image/jpeg, 135,553 bytes); the hidden label-definition spans overflow their scroll container
by design and never widen the page; and the two new charts put their first two value labels beyond
the 728 px column, so the standing 'scroll sideways' line is doing real work on them too. Verified:
build, session_check.py (all gates), figure_gate.py (12 diagrams), measure_figures.py output, and
1:1 plus in-page screenshots of both new charts. Not done: the INV-01 'wobbled' wording (owner /
reviewer), the desk hunt due 2026-12-16, and the owner-side butt-lab restore.

Session 42 (previous session) - site v0.22.1 - the first reproduced source figure, and the Mermaid
pilot's verdict. (a) M-02's Figure 1 (MDPI Materials 13(21):4710, CC BY 4.0) is reproduced on the
M-02 plan page at the end of section 1: optical and SEM micrographs of unused versus recovered CA,
taken from the open-access PMC record into figures/source/defenzo-2020-fig1.jpg, copied by the
build to assets/source/cigarette-butts/, with a reproduced caption (authors, article, licence,
"not adapted"). The licence sentence is now in that source's SOURCE.md under a Licence heading.
Build plumbing added: a figures/source/ -> assets/source/<slug>/ copy step and an <img src>
rewrite to the page's own depth; the figure gate is SVG-only and untouched. (b) Only M-02 may be
reproduced: M-08 (RMIT thesis) and M-03 (Elsevier) still need written permission, recorded in
reviews/pdf-source-visuals-2026-12-06/audit.md. (c) The Mermaid pilot was run and REJECTED on
measured evidence - default labels are foreignObject (10/10, invisible to the gate);
htmlLabels:false makes them <text> but breaks multi-line labels out of their boxes (a <br/> renders
glued; the first label sits above its own box); measure_figures.py CRASHES on its geometry
(ZeroDivisionError at line 152 on zero-area <text>, still after stripping 16 empty ones); theme
variables leave three non-token colours and 12/18 px type behind; no <title>/<desc> and a doubled
role. Artifacts + reasoning: tools/figures-pilot/mermaid-2026-12-06/. No Mermaid output ships and
the test-first list stays prose. TRAP for the next session: do not "fix" that ZeroDivisionError to
let Mermaid output through - the crash is the guardrail, and the pilot's brief was to test the tool,
not to change the contract that protects the ten drawn diagrams. Verified: build + session_check.py
(all gates), the shipped image served 200 image/jpeg through the local preview, and the M-02 page
looked at with the figure in place.

Session 41 (previous session) - site v0.22.0 - the ranking diagram and the PDF-visual permission audit,
no research content changed. (a) The queue's optional figure shipped as
figures/ranking-same-wall.svg, above "What was scored" on the ranking page: three cards for M-08
(27), M-03 (26) and M-02 (25) carrying each route's equipment line and evidence line as the page
already states them, three connectors into one gate band (Cd, Pb, As, Hg uncharacterised in the
product = the route is on hold), then the one published pass (M-08 fired bricks, leachate pH
2.5-9.2 + the 16-EPA PAH screen) beside the two that stay on hold, and a strip of the other six
totals with Table A's own one-line reasons. No claim and no number is introduced - every figure on
the diagram is already on the page and its sources line names them. Measured by
measure_figures.py (64 labels, 16 boxes, no label outside its box or the canvas, none within 6
units of a connector); the figure gate passes with 10 diagrams and the baseline gained exactly one
entry. TRAP FOUND: running measure_figures.py over the whole figures/ directory on this machine
rewrites all ten entries with fallback-font metrics and reports false "label leaves its box"
failures for the nine existing diagrams - so the new entry was merged alone and the committed
entries were left as they were; do not bulk-regenerate the baseline from a machine without Inter
and Fraunces installed. (b) Item 11 started and stopped at its permission check, recorded at
reviews/pdf-source-visuals-2026-12-06/audit.md: M-08 (RMIT thesis) and M-03 (Teixeira 2017,
Elsevier) may not be reproduced without written permission, M-02 (MDPI Materials, CC BY) may be
reproduced once its licence line and file are captured, and redrawing from reported values is open
for all three. Nothing was reproduced; the files live outside this repository. Verified: build +
session_check.py (all gates), the figure gate alone, and a rendered look at the new diagram.

Session 40 (previous session) - site v0.21.1 - the session-30 nav-polish residue closed, no research
content changed: a census of fragment-less self-anchors over the 140 built pages found the residue
wider than the session-30 note recorded - 46 links took the reader to the page they were already
on, 39 of them code chips (`class="cref"`) and 7 chrome links. Every page that cites its own code
(INV-01 9, the summary cards 24, batch-02 2, M-06 2) linked to itself; annotate_codes now emits
the dotted, tooltip-carrying `<span class="cref" tabindex="0">` the INV-01 streams already used
whenever the code's page is the current page, so the definition is still one hover away and only
the jump goes. The chrome had the same problem on three pages: the home brand, and the Playbook
(3) and Site design (3) entries with their footer twins. `drop_chrome_self_links` now converts a
self-link inside the `<header class="top">` and `<footer>` blocks into `<span class="navself"
aria-current="page">`, the treatment session 30 gave the sidebar's current entry; CSS keeps the
current entry's weight and drops only the link affordance, and the <=560px rule that hides the
Playbook/Site design entries hides the span too, so the header still fits a 390px phone. Census
after: 0. Verified: build + session_check.py (all seven gates, including the session-30 gate3
census), the census script before and after, and a 390px/1440px probe of the three chrome pages
(no sideways scroll, the top bar does not overflow, Search stays on screen). Not tested: a real
phone (Chromium emulation), and no visual review of the three chrome pages beyond those numbers.

Session 39 (previous session) - site v0.21.0 - the figure scroll affordance, plus a mobile pass, no
research content changed: session 38 left one accepted item open. The nine diagrams are drawn on a
1500-unit viewBox and the page renders them 1200 px wide, so the column always shows only part of
the width - 728 px at a 1440 px viewport, 333 px on a 390 px phone - and although the region
scrolled, was keyboard focusable and carried an aria-label, nothing visible said so: a reader could
scroll past a figure believing they had seen it. The fix is page CSS only (style.css,
figure.figwrap): a standing "Scroll sideways to see the whole diagram →" line above every figure
frame, and a scrollbar that does not hide itself (scrollbar-width/scrollbar-color plus the
::-webkit-scrollbar rules) instead of an overlay thumb that appears only after the first swipe. No
SVG was touched, so the figure gate, its frozen baseline and measure_figures.py are unaffected and
nothing was re-measured. There is deliberately no fade edge: a gradient would keep promising
content after the reader had reached the end, which is a cue that lies. The hint is hidden in
print, where the figure already scales to the paper. The mobile pass measured seven page types
(dashboard, ranking, M-08 plan page, sources index, glossary, playbook, state) at 390 px and
360 px in Chromium: no page scrolls sideways at either width (document width = client width), the
header keeps its Search control on screen, the collapsed mobile nav chips measure 34 px tall, and
the ranking decision table scrolls inside its own .tblwrap (498 px of table in a 375 px column)
exactly like the scored tables. Verified: build + session_check.py (every gate), the ::before
content and the thin scrollbar read back from the live page at 390 px and 1440 px, and a 390 px
screenshot of the M-08 figure frame. Not tested: a real phone (Chromium emulation only), and
Firefox/Safari rendering of the styled scrollbar.

Session 38 (previous session) - site v0.20.0 - the decision-first dashboard, no research content
changed: the 2026-12-04 design pass (an external design/visual critique of the deployed site,
recorded at reviews/design-pass-2026-12-04/) found that the dashboard answered "what is this
material" before "which route do we try first". The one-butt diagram (1500 x 2592.89 viewBox, the
tallest figure on the site) sat between the reading path and the ranking snapshot, so the top three
routes began ~3,400 px down the page and the three first tests ~3,800 px. The dashboard now leads
with the snapshot, then the test-first list, then the shelf stats, and the figure closes it; each
snapshot row links to its own route page instead of the methods index. The "Not a home experiment"
banner now lands before the figure on every plan page (add_safety_banner inserts at the first of
{first figure, first h2}) instead of after the summary card - R11's intent one step earlier, as an
owner arbitration recorded in the review folder. ranking.md gained a four-column decision table
above the scored one (route / what it takes to try / metals-gate status / verdict): no new claim,
no new number, Tables A-C and the test-first list untouched. The pass also closed a bookkeeping gap
it found: sources/INDEX.md was missing the row for infonet-2025-tchaomegot-200lh (folder and
SOURCE.md existed; the builder's INDEX-vs-folders union made the sources page print 130 while the
front card printed 129) - INDEX is now 130 rows and the two agree. Two of the pass's own headline
findings were withdrawn, with the record corrected in findings.md rather than implemented: "all
nine figures are clipped" (they are intentional, focusable, labelled .figscroll regions with
min-width 1200px per HOUSE-STYLE section 9 - the real defect is affordance) and the Mermaid
replacement recommendation (valid only for a NEW utility diagram). Queued: the figure affordance
CSS, the Mermaid pilot, permission-checked PDF source visuals. Verified: build + session_check.py
(every gate), and the dashboard order and INDEX count read back from docs/.

Session 37 (previous session) - site v0.19.0 - the type-scale redraw, every word unchanged: the nine
diagrams were drawn with 17-19 unit body text and the page rendered them at 900 px, so a diagram's
body reached the reader at 11-14 px - smaller than the 16 px prose around it. The body is now 21
units on the same 1500-unit viewBox and the page renders at 1200 px (scale 0.8), so it reaches the
reader at 16.8 px. Enlarging the type meant the same words no longer fit in the same boxes, so this
was a re-layout, and it is now a tool rather than a hand edit:
tools/site-builder/figures/redraw_type_scale.py measures a figure in Chromium, scales every font
size, re-wraps every label (measured, broken at word boundaries, with a number and its unit kept
together), grows every card, re-flows the bands and re-routes every connector. Verified: every
word in all nine diagrams is identical to before; every label is inside its box, clear of every
connector by 6 units, and on the canvas; the figure gate passes against the new baseline; 0 of 140
pages scroll sideways at 390 px or 1440 px. The first run of the redraw also caught six defects in
the tool itself, each fixed and re-verified. HOUSE-STYLE.md section 9 carries the arithmetic, the
gate and the redraw.

Session 36 (this session) - site v0.18.0 - the round-3 figure review's findings applied, no
claim, number or label changed: F1 M-04's metals-gate box moved and grew (y=1000 h=120 ->
y=1045 h=135), so it no longer paints over the company-status card and holds its own two lines;
F2 the figure gate now measures the BOXES as well as the labels - the baseline carries every
box's geometry and every label's measured ink box, a label must be inside its own box, a changed
box is caught, and the new maintenance tool tools/site-builder/gates/measure_figures.py
re-measures all nine diagrams in Chromium and reports a label that leaves its box, straddles a
box's edge, comes within 6 units of a connector, or leaves the canvas (proven against the
pre-fix figure, which it now fails on both symptoms); F3 the figures render at 1200px instead of
900px, so 17-19 units of body text reach the reader at 13.6-15.2px - level with the site's 16px
prose - instead of 11-14px (the type-scale redraw at 1:1 stays open: it is a re-layout of all
nine); F4 one-butt-four-parts.svg now carries the LEGEND row the other eight have, and its first
draft sat on a connector line, so the legend was moved below it; F5 the family-code gate now
reads the diagrams too - a code in a figure must name its namespace in the same label - and
M-06's figure says 'round-1 finding F3/F4' like the corpus does; F6 the reviewer's
visual-language.md rulebook is committed in the reader-facing review folder with its provenance,
and HOUSE-STYLE.md section 9 is the single authority. All nine diagrams re-measured: 495 labels,
106 boxes, 0 labels outside a box, 0 on a border, 0 within 6 units of a connector, 0 off the
canvas.

Session 35 (this session) - round-3 diagram review, no site content changed, the version stands
at v0.17.0: the open item was "the two pilot diagrams still need a round-3 reviewer before they
land", and its premise was out of date - both pilots have ALREADY landed, re-authored as the
house-style SVG figures (one-butt-four-parts in problem.md + the dashboard; inv01-five-streams in
INV-01), so the pilot prototypes must not land or they would duplicate the shipped diagrams. The
review therefore covered the nine figures that are actually on the site: 492 text nodes measured in
Chromium (every label's box, font, size and colour) against the house style § 9, the reviewer's own
rulebook, and the build gates. Eight of the nine are clean. One real defect: M-04's metals-gate box
is too small for its own text and overlaps the company-status card above it - the amber fill paints
over the card's last line and the gate box's two body lines hang across its bottom border. The fix
is prepared as a one-line patch (the box moves down and grows; no text moves, so the frozen label
geometry stays valid) and re-measured clean. It is NOT applied: the reviewer does not edit material
in place, so the patch waits for the owner's arbitration. Six findings are recorded in
reviews/round-3-figure-review-2026-12-03/ (brief.md + findings.md + m04-gate-box.patch).

Session 34 (this session) - CI portability fix, no site change, the version stands at v0.17.0:
the owner applied the CI trigger patch by hand, and the workflow file on main is byte-identical to
the patch target - the trigger paths cover the root documents the site is rendered from, and the
session-check step runs before docs/ is committed. The first CI run of that new step FAILED, and it
failed on something real: session26_sweep_gate.py shelled out to ripgrep, which a GitHub Actions
runner does not have, so the gate died with FileNotFoundError, the check failed, and the
docs-commit step was skipped - which is the safety property working as designed (the live site was
untouched by the failed run). The gate now walks docs/ in pure Python. Everything else in that run
passed: the build, the other six gates, the version agreement, the records, the label rule, the
artifacts, and the freshness comparison. The same exercise found two more CI-only defects: the
builder is imported as a module, so the check left a __pycache__ behind that CI's 'git add -A'
committed (now fixed three ways: a .gitignore, the tracked .pyc files untracked, and
sys.dont_write_bytecode in session_check.py); and a squash-merge to main does not trigger the
path-filtered workflow, while a direct push to main does - the check runs on every PR branch,
which is where the content is checked, so a merge is still checked, and the owner's own push to
main is the case that failed.

Session 33 (this session) - site v0.17.0 - the F-enumeration collision closed, no claim,
number or label changed: the collision was wider than the STATE item said. Five namespaces use an
F-like code, and only one of them may use a bare code. The glossary's F0-F6 are the method
families; the batch-01 read record's own families are now written B1-F0 ... B1-F5 everywhere in the
two final reports (prose, tables and link texts - 41 lines, every URL untouched), and the
validation report gained the alias note it never had; the ICP-MS plan's eight sample classes moved
from F1/F2, P1/P2, C1/C2, W1 and B1 to SMP-1 ... SMP-8, because every one of those codes already
meant something else on this site (F1-F6 families, P1-P5 proposals, C-01-C-22 registry cards, B1
the batch-01 prefix); 37 round-1 review findings now name their namespace ("round-1 finding F3",
not "round-1 finding F3"); M-06's dangling "registry F1 sink rule" pointer now names the charter rule it
meant. The glossary's code table gained three rows (B1-F0...B1-F5, round-1 finding F1-F15,
SMP-1...SMP-8) and its "one collision worth knowing" note now says the collision is closed. The
method-family mapping now states out loud which enumeration its columns use and marks its three
recommendations done. A new build gate, tools/site-builder/gates/family_code_gate.py, fails the
build on an ambiguous code. CI: the workflow's trigger paths now cover the root documents the site
is rendered from, and a session-check step runs before docs/ is committed; the sweep gate no
longer fails on a dead external URL, because a third-party outage must not block a merge.

Session 32 (this session) - site v0.16.3 - the agent layer, no research content changed:
the repository now carries three files for any AI that works on it. AGENTS.md (root) orients a
new agent: the map, the invariants by reference, the traps that cost real defects, and the
session protocol. llms.txt (root + one per material) is the machine map of the deployed site,
published at /llms.txt by the builder: the material index, the reading path, the reference
pages, and a pointer to the charter that defines the labels - no claim is restated, so the map
cannot drift. tools/session_check.py is one command that says whether a session may ship: it
builds the site, runs every gate, checks that material.yaml and STATE.md agree on the version,
that LOG.md records the session, that no evidence label stands alone in the built site, and that
the machine map exists for every material. The first run found a real defect: 23 bare
[source_supported] style tokens on the health page, which rendered as literal text; health.md
now writes the labels in the backtick form the builder turns into a chip, and the page renders
like the rest of the site (the claim is coloured, the label is a dot with a tooltip). Three
gates were also repaired: the plan gate now knows the hidden definition block the reader pass
added, the sweep gate declares its premise and stops failing once the tree has moved on, and
the CI trigger gap (the root documents the site is rendered from are not in the workflow's
path filter) is recorded as a one-line patch for the owner, because the GitHub App cannot
write .github/workflows.

Session 31 (this session) - site v0.16.2 - reader-implementation pass, no research content changed:
an external reviewer implemented the reader pass on the site itself (the pass specified in
reviews/reader-facing-pass-2026-12-01/). Titles now name their material; every page carries a
description, Open Graph/Twitter tags and a canonical URL; the builder writes sitemap.xml,
robots.txt and a favicon. The wide score table no longer changes the page layout, so every page
is the same width and the ranking keeps its On this page rail. A visible key explains the
highlight colours and the standing label dot; every evidence highlight points at a screen-reader
definition. The header fits a 390px phone. The diagrams were repaired (text that left its box, and
a bare ampersand in m06 that had silently truncated that diagram's XML and hidden its sources note),
every diagram gained a desc, and a new build gate fails the build when a label outgrows its measured
box. The operator's screenshots exposed two regressions from the same pass; both were fixed in it.

Session 30 (this session) — site v0.16.1 — you-are-here nav pass, no research content changed:
the owner-reported "Start here" self-link closed (the dashboard's own path stop rendered as an
anchor to the page it sits on). The path block's stop 1 is now bold text + a "you are here"
chip, the sidebar's current entry a `<span class="on" aria-current="page">` (19 sidebar
self-anchors removed site-wide); session28_gate gate3 parsers updated; session30_gate.py
added; SITE-DESIGN § 7 rewritten to the shipped one-path design. — Session 29 — site
v0.16.0 — merged the owner-relayed search-AI conversation on
TchaoMegot / SC-CO2 (verbatim at reviews/tchaomegot-prior-art-2026-12-02/conversation-2026-12-02.md;
claim-by-claim arbitration in the same folder). Verified against primary sources before merging:
the 1990s Hoechst Celanese patents the FR3102180A1 search report X-cites — US5328934A (granted
1994-07-12, "Expired — fee related"; CO2 at "about 1400 psia to about 10,000 psia" / "about
20 °C to about 80 °C" on cellulose ester polymer from filtered-cigarette MANUFACTURING waste,
not post-consumer butts) and EP0595184B1 (granted 1996-03-20, the X-cited document, "Expired —
lifetime", anticipated expiration 2013-10-21) — shelved as us5328934a + ep0595184b1; the De
Cesaris Sapienza pair (cesaris-2024-stoten, PMID 38663594 — its per-butt masses were already
used in butt_mass_triangulation.csv without a shelf row, gap now closed; cesaris-2025-phd-thesis,
open access 8.51 MB); infonet-2025-tchaomegot-200lh (200 L/h machine, snippet-verified) with
Les Échos 300 t/y + Choose France 2026/Alcome recorded on M-05 § 6 as [S8]/[S9]. M-05 gained
the § 1 prior-art + press blocks, row-10 capacity figures and [S5]-[S9] — additive-only edit
(numeric preservation gate: pre-existing multiset ⊆ new). Chat items NOT merged (no shelf
source, unverifiable): €5.3M/32 employees/collection tonnages, the Usine Nouvelle
"modified existing machine" quote, INERIS validation claim, REACH claim, the plant-price table,
the competitor names Code Effort/FiltraCycle, all advice tables. Ranking/registry/INV-01
untouched: the X-citation was already priced into M-05's scores at session 3 and expired prior
art does not change the active-family legal picture. INDEX 125 -> 130; session28 gate re-run
PASS after rebuild; search-index delta = the 5 new source pages only.

Open queue, in order: (1) desk hunt (b) rerun_task1.sh on/after 2026-12-16.
(2) DONE 2026-12-06 - session 41: the ranking diagram shipped as figures/ranking-same-wall.svg
(measured, gated, no new claim or number; SITE-DESIGN § 12h). (3) INV-01 falsifier-4 ledger row update — its settle action (the
desk calculation) now lives in icp-ms-plan § 3; the row's status word should move from "wobbled"
when the owner/reviewer pass next opens INV-01. (4) the 12 butt-lab text.md conversions exist
nowhere public — an owner-side restore into butt-lab would re-enable direct text.md links; the
folder links already cover provenance. (5) LOG ordering hygiene: session-26/27 entries sit at
the bottom of LOG.md out of chronological order (append-only record left verbatim; session 28's
entry restores top placement). (6) DONE 2026-12-06 - session 40: the self-anchors are closed, and the census found more than the
session-30 note recorded (46, not 11) - a page citing its own code now emits a tooltip span, and the
chrome renders the current entry as an aria-current span (home brand, playbook, site-design);
census 46 -> 0 across 140 pages. (7) DONE 2026-12-03 - session 36: the round-3
figure review's findings are applied - M-04's gate box fixed, the figure gate now measures the
boxes (with a shipped measurement tool), the figures render at 1200px so their type matches the
prose, one-butt gained its LEGEND row, the family-code gate reads the diagrams, and the
reviewer's rulebook is committed. (8) DONE 2026-12-03 - session 37: the type-scale redraw is done. The body text
now reaches the reader at 16.8px (21 units at the 1200px render), the redraw is a shipped tool,
and every word in the nine diagrams is unchanged. What it cost: the diagrams are 50-80% taller,
so they scroll further down the page. Queued by the 2026-12-04 design pass (see
reviews/design-pass-2026-12-04/accepted.md): (9) DONE 2026-12-06 - session 39: the figure scroll affordance shipped, CSS only - a standing
"Scroll sideways to see the whole diagram" line above every figure frame plus a scrollbar that does
not hide itself (no SVG edited, no re-measure); (10) DONE 2026-12-06 - session 42: the Mermaid utility-diagram pilot ran and was REJECTED on
measured evidence (foreignObject labels invisible to the gate; htmlLabels:false breaks multi-line
labels out of their boxes; the measuring tool crashes on its <text> geometry; partial token
substitution; no <title>/<desc>). Artifacts and reasoning:
tools/figures-pilot/mermaid-2026-12-06/. No Mermaid output ships. (11) DONE 2026-12-06 - sessions 42 + 43: the PDF source visuals went as far as the evidence allows.
The permission audit is at reviews/pdf-source-visuals-2026-12-06/audit.md; M-02's Figure 1 is
reproduced under CC BY 4.0 with a reproduced caption (licence sentence in its SOURCE.md); and the
two sources that could not be reproduced (M-08 RMIT thesis, M-03 Teixeira 2017 / Elsevier) now carry
REDRAWN charts of the values their pages already quote - figures/m08-dose-results.svg and
figures/m03-liquor-ladder.svg, measured and gated. The owner's internal-use rights basis is recorded
in the same audit, so a future session may reproduce from a shelf PDF without tracing a licence - but
the file must be placed in figures/source/ first, because no PDF is in this repository.

## Done

- 2026-12-06 (session 43): **The two redrawn result charts + the owner's rights decision - site
  v0.23.0 (no research content changed).** M-08 and M-03 each gained a chart redrawn from the values
  their page already quotes - strength against dose and the measured deltas for M-08, the COD ladder
  and the unmeasured-pulp gate for M-03 - with the audit's redrawn caption form in the sources line.
  Measured, gated, 2 new baseline entries; 12 diagrams pass. The owner's internal-use rights basis is
  recorded in the PDF-visual audit, which reproduced nothing new because no PDF is in the repo.

- 2026-12-06 (session 42): **The first licensed source figure + the Mermaid verdict - site v0.22.1.**
  M-02's Figure 1 reproduced under CC BY 4.0 with a reproduced caption (the one paper on the shelf
  whose licence allows it); the build gained a source-figure copy step and an <img> path rewrite.
  Mermaid piloted and rejected on measured evidence; nothing generated by it ships.

- 2026-12-06 (session 41): **The ranking diagram + the PDF-visual permission audit - site v0.22.0
  (no research content changed).** figures/ranking-same-wall.svg shows why M-08, M-03 and M-02 stop
  at the same metals gate and why the other six rank lower; measured, gated, no new claim or number.
  reviews/pdf-source-visuals-2026-12-06/audit.md records that two of the three sources may not be
  reproduced and one may, pending its licence line and file; nothing was reproduced.

- 2026-12-06 (session 40): **Chrome and code self-links closed - site v0.21.1 (no research content
  changed).** A census found 46 fragment-less self-anchors across the 140 built pages (39 code chips,
  7 chrome links); a page citing its own code now gets the tooltip span instead of an anchor, and
  the brand / Playbook / Site design entries render as `aria-current` spans on their own page, with
  the mobile header behaving exactly as before. Census after: 0.

- 2026-12-06 (session 39): **The figure scroll affordance shipped, plus a mobile pass - site
  v0.21.0 (no research content changed).** Every figure frame now says it scrolls: a standing
  "Scroll sideways to see the whole diagram" line above the diagram and a scrollbar that does not
  hide itself (CSS only; no SVG edited, no re-measure; no fade edge, because a gradient keeps
  promising content after the end). The 390 px / 360 px pass over seven page types found no page
  scrolling sideways and no layout defect.

- 2026-12-05 (session 38): **Decision-first dashboard - site v0.20.0 (no research content
  changed).** Dashboard order is reading path -> ranking snapshot -> test first -> shelf stats ->
  one-butt figure; snapshot rows link to their own route pages; the safety banner precedes the
  figure on every plan page; ranking.md gained a four-column decision table above the scored
  table; sources/INDEX.md regained its missing row (129 -> 130), and one gate's identifier rule now
  recognises a backticked shelf id. Reviewed at reviews/design-pass-2026-12-04/. Five gate repairs
  were forced by the change and are recorded in LOG.md: route/citation codes are stripped as
  identifiers before the plan gate's numeric comparison; the three search-index gates now fail on a
  LOST url and allow a new section; and the two link sweeps normalise the page path to posix before
  resolving a relative ref (on Windows 310 of 318 refs looked broken; 0 after the fix).

- 2026-12-03 (session 37): **The type-scale redraw - site v0.19.0 (no research content
  changed).** The diagrams' body text now reaches the reader at 16.8 px, level with the prose. The
  redraw is a shipped tool (tools/site-builder/figures/redraw_type_scale.py), the baseline is
  re-measured, and every word in the nine diagrams is unchanged.

- 2026-12-03 (session 36): **The round-3 figure review applied - site v0.18.0.** M-04's metals-gate
  box fixed; the figure gate now measures the boxes as well as the labels, with a shipped
  measurement tool that re-measures all nine diagrams; the figures render at 1200px so their
  type matches the prose; the one-butt figure gained its LEGEND row; the family-code gate reads
  the diagrams; the reviewer's rulebook is committed. No claim, number or label changed.

- 2026-12-03 (session 35): **Round-3 diagram review - nine figures measured, one real defect found
  (no site change).** F1: M-04's metals-gate box is too small and overlaps the card above it; the
  fix is prepared as a patch and awaits arbitration. F2: the figure gate freezes label geometry but
  never checks that a label is inside its box, which is why F1 passed it. F3: the figures render
  at 0.6 scale (900 px of a 1500-unit viewBox in a 730 px column), so a diagram's body text is
  13-14 px against the site's 16 px prose - a reading decision for the owner. F4: one-butt is the
  only figure without a LEGEND row. F5: the figures sit outside the family-code gate, and M-06's
  figure still uses the pre-session-33 wording "round-1 arbitration F3/F4". F6: the reviewer's
  visual rulebook is not in the repository. What passed: no label off the canvas, no number off the
  shelf in any of the nine, the aria wiring complete, the sources line everywhere, the worst
  contrast 4.58:1 (AA), orthogonal connectors, unique marker ids.

- 2026-12-03 (session 34): **CI portability fix (no site change).** The owner's hand-applied CI
  patch is byte-identical to the intended workflow file. The first CI run of the session-check step
  failed on a ripgrep dependency in one gate; the gate no longer shells out, so the gates run on a
  bare GitHub Actions runner. Also: the check no longer leaves a __pycache__ behind for CI to
  commit, and two tracked .pyc files were untracked.

- 2026-12-03 (session 33): **F-enumeration collision closed - site v0.17.0 (no claim, number or
  label changed).** The two batch-01 reports write B1-Fn throughout; the ICP-MS plan's sample
  classes are SMP-1 ... SMP-8; 37 round-1 finding references name their namespace; the glossary
  names all five namespaces; the method-family mapping states which enumeration it uses. New gate
  family_code_gate.py. CI: the trigger paths cover the root documents the site is built from, and
  the session check runs before docs/ is committed.

- 2026-12-02 (session 32): **Agent layer - site v0.16.3 (no research content changed).**
  AGENTS.md (root) written as the single entry point for a new agent; llms.txt published at the
  site root (composed by the builder from a site-level file plus one map per material);
  tools/session_check.py added as the one-command session check (build + gates + version +
  records + label rule + artifacts). Found and fixed on the way: 23 bare label tokens on the
  health page (now chips); a stale bare-label rule in the session-26 plan gate; a one-sided
  normalisation bug in the sweep gate search-index check; a link timeout counted as a broken
  link; a CI trigger gap (the root documents the site is built from are not in the workflow's path
  filter) left as a patch, because the GitHub App cannot write .github/workflows.

- 2026-12-02 (session 31): **Reader-implementation pass - site v0.16.2 (no research content
  changed).** The reader pass specified in reviews/reader-facing-pass-2026-12-01/ was implemented
  on the site: title suffix + meta description + Open Graph/Twitter + canonical URL on all 140 pages;
  sitemap.xml / robots.txt / favicon emitted; the wide score table no longer changes the page
  layout (ranking.html was the only page of a different width and the only one without its rail);
  a visible key explains the highlight colours and the standing label dot; every evidence highlight
  has an aria-describedby definition; the figure scroller is keyboard reachable; the codes chip
  resolves to the current material's glossary; the header fits a 390px phone. Diagram repairs: text
  that left its box in m04/m07/one-butt, three lines off the canvas in m04, and a bare ampersand in
  m06 that had silently truncated that diagram's XML - its sources note had never rendered; all nine
  diagrams gained a desc; new gate figure_gate.py + figure_baseline.json. Measured after: 0 of 140
  pages scroll sideways at 390px (was 65), the Search button is on-screen. Two regressions from this
  same pass (per-character table headers; the hidden definitions block rendering as visible text)
  were caught from the operator's screenshots and fixed in this session.
- 2026-12-02 (session 30): **You-are-here nav pass — site v0.16.1 (no research content
  changed).** The dashboard's own reading-path stop renders as bold text + a "you are here"
  chip instead of a self-referential "Start here" anchor; the sidebar's current entry renders
  as `<span class="on" aria-current="page">` (19 sidebar self-anchors removed site-wide);
  session28_gate gate3 parsers updated; session30_gate.py added; SITE-DESIGN § 7 rewritten to
  the shipped one-path design. Residual cosmetic self-anchors (own-code cref chips, root
  chrome) queued.
- 2026-12-02 (session 29): **TchaoMegot prior-art + press round — site v0.16.0.** 5 shelf
  sources added (INDEX 125 -> 130); M-05 prior-art/press blocks + row 10 + [S5]-[S9]
  (additive-only); arbitration with corrected imprecisions (filing date; manufacturing-vs-
  post-consumer feed; "triple point" misnomer) and the not-merged list (price table, advice,
  unverified company figures); De Cesaris provenance gap closed.
- 2026-12-02 (session 28): **One reading path + link repairs — site v0.15.0 (no research content
  changed).** READING_PATH single source of truth (sidebar + numbered start-here list + pager on
  9 stops); audience-split cards + journey cards retired; link rot closed (12 chips omitted per
  census, 3 INDEX raw-dir + 2 migration-note links repointed, rewrite_links double-escape fixed,
  13 bare archive URLs backticked, transcript renamed); session28_gate.py 7/7 PASS; search index
  855 = rename-only delta.
- 2026-12-02 (session 27): **Judge-correction pass on session 26 — site v0.14.1.** Independent
  re-verification of the sweep (229/229 per-file occurrence accounting; numeric set-equality all
  15 files; built pages pure unit swaps + 13 link heals; ties list verbatim) and of the ICP-MS
  plan's arithmetic (§ 3 ×10 kg table, 9.325-98.663 mg total, <0.001 wt%, digestion arithmetic,
  all MDL headroom ratios, mercury 60%/98.8% margins — all confirmed). Six defects fixed in
  icp-ms-plan.md: § 2 multiplier claim → computed anchors (Cu overlaps Pb; Fe 118-1,531× Cd);
  § 3 "grams-scale" → "milligram scale"; § 5 solid-equivalent ~1-5 → ~0.1-5 ng/g; § 8 "9 solid
  samples" → 8 classes (7 solid + 1 water); S5+S7 now cited in body (B1-precedent note;
  metals-mobility sentence); plus the 8-row record fix in STATE/LOG. Gates re-run after rebuild:
  plan gate ALL PASS; sweep gate checks 1-3 + 5 PASS (15 files numeric-clean, degC confined to
  state/log, links as recorded); its search-index sub-check flagged only the session's own
  re-edited pages — entry multiset unchanged 855 -> 855 with zero additions/removals (verified),
  only the re-edited pages' entry text updated: expected for a content session, not a unit-swap
  regression. Search-index entry set unchanged (855).
- 2026-12-02 (session 26): **degC -> °C sweep + the ICP-MS plan landed — site v0.14.0.** Sweep:
  229 conversions in 15 files (M-01..M-08, _cards, ranking, INV-01, 4 SOURCE.md notes); numeric
  set-equality per file vs HEAD; built diffs pure unit swaps (17 files, 137/137 lines);
  search-index entry set unchanged modulo serialization; local links 291/291. Plan: icp-ms-plan.md
  (protocol for ranking test-first #1 — analytes, sample table, MDL arithmetic vs litter anchors,
  QC, six decision rules, § 3 desk magnitudes per 10 kg feed, 4 falsifiers, standard methods named
  ai_inference) + builder wiring (page map, reader path, journey card, route card, explicit
  `status: proposed` honored) + metals-gate/ranking cross-links. External-link census: 29 butt-lab
  archive 404s found; 13 healed this session (builder resolve() now maps sibling .html links incl.
  #fragments through the page map, reports/final/ flattening, reports-index alias, two stale ../
  paths + the "etals gate" typo fixed in the validation report); 15 remain — artifacts that exist
  nowhere public (owner decision queued; see In flight). Gate scripts shelved at
  tools/site-builder/gates/ (session26_sweep_gate.py, session26_plan_gate.py). STATE/LOG session 26;
  material.yaml v0.13.0 -> v0.14.0.

- 2026-12-02 (session 25): **Reviewer week-4 landed — the seven M-diagrams, site v0.13.0.** One inline SVG per method page (m02-wash-train, m03-alkaline-cook, m04-dry-thermal, m05-sc-co2-loop, m06-collection-chain, m07-three-streams, m08-brick-gates), authored per template/HOUSE-STYLE.md § 9 and embedded via `<!--FIG:name-->` after each plan's lead. Content discipline: diagrams arrange claims already on the shelf, verbatim — M-02's measured QC (FTIR 1739 cm-1, Tg 192/193 °C, 367 °C) with the film gated; M-03's cook/split with the dark-liquor numbers (35.4 g/L nicotine, COD 29,986 mg/L), the pH-3 + chitosan treatment, the 7-cycle green reuse arrow and the pulp gated while liquor metals pass CONAMA; M-04's sort/heat/grind/extrude train with the temperature contradiction kept, the CSS fuel stream dark-bordered and the company-abandonment self-report box; M-05's closed CO2 loop (green recirculation arrow), the 0.03–0.1 wt% concentrate vs the not-in-patent 0.3% press figure and the granted-in-part status; M-06's collection chain (6,172 locations / 25,768,769 units, gamma-first partner disclosure) with the Bloomberg credibility record, the 118.4 t / ~52 t pair and ≥0.019% capture; M-07's three measured streams (Table 1 triplets, triacetin 31.23/33.26/42.99% area, Ca 2.15→31.85 wt%) with the staged frame and the 37-study field record; M-08's brick line with results above standard and the gates box green (leaching pH 2.5–9.2 + PAH 16-EPA) — the metals gate shown as CONDITIONALLY passed (fired only; local re-verify row 10). All seven carry LEGEND + sources lines; labeled proposals (ai_inference/ai_proposal rows) are named as such in the diagram or its sources line. Mechanics: builder FIG embedding is after-transforms, so figure names must avoid TERM_TIPS (m07-pyrolysis-split -> m07-three-streams; "pyrolysis" was glossed inside the placeholder). Gate: link check 4,698 refs 0 broken; search-index entry set unchanged (843, byte diff is re-serialization); md diffs = +2 lines/file; headless desktop (1440) renders of M-02/M-04/M-07 figures verified + mobile 390 scroll behavior (348 client / 900 scroll width, per § 9 min-width rule). Optional ranking diagram stays queued (§ 9 "if it earns its place").
- 2026-12-01 (session 24): **Week-2 of the reviewer's plan merged — site v0.12.0.** The house-style lead template extended to all eight M-plans plus the ranking (45-70 words, no code names, one number max, honest limit stated); M-02..M-08 summary cards restructured into the four reader questions with every fact, label and [S#] citation carried; '**Next:**' closing lines added to M-02..M-08, ranking and both reports (M-01 already had one); first-use glosses (M-02 FTIR; M-03 Jokro mill + Schopper-Riegler + deacetylation; M-04 PAHs + solid recovered fuel). Judge corrections to the session-23 pilots: M-01 lead 88 -> 65 words, INV-01 lead 79 -> 68 (both exceeded the house style's own 45-70 rule — the reviewer's drop-in blocks ran long; his house-style § 2 worked examples are <= 70); M-06's giant card (a v0.2-v0.5 session-history wall) restructured with all facts surviving in § 1/1b/1c/1d and the superseded 0.016% figure deliberately kept (round-1 finding F3 audit trail). No numeric literal added or lost anywhere (context-aware set-equality numeric gate per edited file vs HEAD; code tokens like M-07/INV-01/S15 excluded from the token set). Report leads kept as round-2 R4 artifacts (90-106 words, labeled ai_inference) — deliberate deviation, compression queued optional. Verification: verify_session24.py 41 PASS + verify_session23.py 37 PASS + link check 0 broken. STATE housekeeping: the session-23 Done bullet (which sat above the '## Done' heading as a stray paragraph) is folded into the list here.
- 2026-12-01 (session 22): **Round-2 reader-review merge landed — site v0.10.0.** All 14 findings merged in accepted.md order: quick set (R3+R2 builder/templates, R1, R11, R4, R8, R12+R14, R9, R7 step 1), R5 problem page + R6 health page (shelf sources only; labels carried; hazard != risk boundary; stop-condition quoted verbatim), R13 reading routes, R7 step 2 (per-section search index with anchors). New pages: problem.html, health.html. Glossary F0 build note moved here (R14): the note read "F0 ... is being added to the site" — F0 content is published; the note was stale, not the family. INV-01 § 10 numeric scores remain deferred.

- 2026-11-30 (session 21): **Round-1 merge landed — site v0.9.0.** All 15 findings merged (R1-G map): INV-01 closure 7.95/2.05 + Stage-E cap + Chemosphere scope + 83 L relabel + labels + §10 verdicts; M-06 10-yr window (≥0.019%, ~1 in ~5,200), archived denominator (Waste Dive AP 2012-11-15), mass-pair basis note ("floor" dropped), [S2] re-anchoring/labeled; build.py citation regex fixed (55 dead superscripts; M-02 18/18 linked in the local pre-push build); sources/README + INDEX-header statements corrected; kurmus mis-download annotated + SOURCE.md; 10 primary SOURCE.md authored (F12 phase 1); +5 Wayback-return rows (INDEX 120 -> 125); material.yaml v0.9.0 + ranking "22 of 30".

- 2026-11-30 (session 19): **UK CDX sweep closes the last optional round-1 lead — 3 UK sources shelved, INDEX 117 -> 120.** Operator ran the terracycle.co.uk sweep (10 rows: brigade/FAQs pages 2015-2016, two 2016 ZWB pages, one 404 variant, truncated/redirect rows; saved 3). Onboarded: (1) UK brigade FAQ 2016-01-10 — accepted waste incl. ash + inner foil + outer plastic packaging with paper boxes EXCLUDED; NO charity points in the UK (dedicated FAQ — motivation only; fourth locale policy divergence vs US/CA 100 pts/lb); sponsor JTI (third in the locale series after SFNTC US + Imperial Tobacco Canada); first named UK facility (freepost to the Preston warehouse; storage-buffer model); pellets process copy = v1-era wording (predates the v3 'powder' drift; no gamma word in the UK either); 20 kg max shipment; 18+ to participate; UK counter point 89 locations / 911 slots / 40,150 units — FOURTH national counter series, UK scale ~2.5 orders below CA at the same date. (2) Cigarette Waste ZWB — paid route £70.15/£106.54/£158.86, first ZWB pricing in the corpus (two-track UK model: free sponsored brigade vs paid box). (3) Electronic Cigarettes ZWB — FIRST e-cig stream document on the shelf: separate PAID stream (£85.33/£146.38; no large box), INV-01 device/butt split evidence; no captures after 2017-05 (stream end date parameter_not_located). REJECTED: Tassimo Hub & Spoke admin guide (2019 tools-and-resources Wayback find) — coffee stream, zero cigarette content; its operator-logistics facts recorded in LOG for INV-01 (hub-and-spoke bulk collection, £89 per ~150 kg pallet = ~8,875 pieces, Waste Transfer Note + Environment Agency compliance, hub siting rules). ZWB accepted-waste tabs JS-rendered — absent from static captures (parameter_not_located). CDX rows preserved verbatim in the LOG entries. (Round-1 finding F6 correction: the UK counter sits ≈3 orders below CA at the same date — 50,458,413/40,150 = 1,257× — not the ~2.5 orders first written here.)
- 2026-11-29 (session 18): **Round-1 desk hunt (a) returned + arbitrated; CA-locale TerraCycle set + metals-literature haul ingested — 20 sources, INDEX 97 -> 117 (13 originals landed the same day via the Git Data API).** (1) PE-report verdict ACCEPTED: withheld by design — absent from PE/thinkstep/Sphera libraries (round-1 finding F1), absent from every TerraCycle SEC filing (round-1 finding F2), TerraCycle's own 2015 deck lists the study as 'ITCAN (CA) - Cigarette Waste ... additional LCAs available upon request' (round-1 finding F3); client = Imperial Tobacco Canada (round-1 finding F10); Five Winds already inside PE (round-1 finding F9); current Reg A+ 71%/53% carbon claims = the 2024 rigid-plastics LCA (round-1 finding F14). Metals stop-condition STANDS; three misuse guards adopted. (2) CA LOCALE BROKEN OPEN: operator's CDX sweep + the 2024 UNSMOKE en-CA capture exposed 5 ca-locale resource keys, all fetched LIVE (14251 accepted-waste v5 / 17132 instructions / 17131 how-v3 / 17032 + 17033 posters — CA twins of the US current set); CA current copy drops 'sterilizes' exactly like the US; CA v5 poster ACCEPTS plastic+foil packaging vs US paperboard UNACCEPTED (locale divergence -> arbitration). (3) NEW CA COUNTER SERIES, distinct from the US series: 16,250.0 units / $16,258 (2012-08-13; pounds-basis counter, computed 1.0005 $/unit), 50,458,413 / $38,532.19 (2016-01-09), 76,576,700 / $56,013.53 (2017-04-04, one counter shared en/fr); CA rate 57,912/day over 451 d (computed) sits inside the US-era 57-77k/day band — first independent corroboration of the growth-curve rates. SIXTH process-order position: fr-CA 2017 'hachés... grâce à un tamis' (shred -> sieve -> filter/organic split; paper+tobacco+ash composted). (4) METALS LITERATURE ANCHORS (8 papers, verified before shelving): litter Cd 0.16-0.67 + As 0.12-0.48 ug/g (Dobaradaran 2017, eutils-verbatim), Hg 0.0025-0.0863 + Pb 0.65-8.63 mg/kg (Dobaradaran 2018, eutils-verbatim), leaching Pb 1.12-1.42 + Cd <d-0.149 ug/g/g (Moerman & Potts 2011, OA full text), smoked-filter Hg 0.0502 ug/g with all-leachate nondetects (Roselli 2021, PLOS PDF), smoked-vs-virgin enrichment up to 90x (Santos-Echeandía 2021), landfill leachate +4.8% total HM at 0.76 wt% butts (Torkashvand 2021), masses 0.20 g (Green 2014, Berlin) + 0.2669 g (Qamar 2020, Riyadh). All litter-matrix anchors with misuse guards; stop-condition unchanged. (5) OPERATOR FIND: Friuli 2025 Waste Management (Lamanna group) — acetic-acid CA recovery (Protocol 2 advantageous), RCA = commercial-grade, membranes 55.1%/92.0% MB removal; no metals data; second Lamanna source on the shelf. (6) 12699 CLOSED as permanent negative (not publicly indexed; school-resources hub empty); sci-bot.ru paywalled — metals question routed through Perplexity (source of the anchors).
- 2026-11-29 (session 17): **TerraCycle document haul ingested via S3 key-mining — 15 source folders shelved, INDEX 82 -> 97 (staged 2026-11-28; self-pushed 2026-11-29, heavy binaries included).** Bucket listing 403 / Wayback unreachable from sandbox / locale prefixes 403 — the working method was mining resource keys out of every capture held (operator's 2016-03-02 + 2017-10-23 brigade captures + the four shelf captures): 30 keys across `tc-us-prod` (2012-16), `tc-global-prod` singular (2016-17) and plural + CloudFront (current); 10 previously-unknown files fetched live (Collect/Store/Ship Guide 360, San Rafael + Camano Cottage spotlights 809/1591, Accepted Waste Poster 2873, and the CURRENT set: How-butts-recycled v3 17129, Program Instructions 17130, Receptacle Specs v4 20007, posters 17030/17031/18744). Operator's 7 uploaded PDFs verified byte-identical to live S3 (sha256 7/7; the Fact Sheet 3308 is the already-shelved terracycle-cigwaste-factsheet). Brigade PAGE-footer totals series extended by two points: 49,991,141 (2016-03-02) and 84,189,802 (2017-10-23). Heavy originals pushed to the butt-lab frozen archive in the same cycle (first sandbox landing of the binaries; 16 binary files incl. the 30.5 MB program-instructions scan and the 4.7 MB receptacle v4). Candidate corrections staged for Phase-7 arbitration (NOT merged — _apply/candidate-corrections.md in the staging zip): signed-3307 'sterilizes... then shreds and separates' (sanitize positions 5 -> 7), v1->v3 process-copy drift (pellets/extrusion + PE-PP blend -> powder), Chumash 28M butts since 2013, Pittsburgh 3.5M to date, receptacle v4 85% fill-rate servicing rule, 'average weights, not actual units' (360), San Rafael $1/oz bounty + 230k-vs-238k internal discrepancy.
- 2026-11-28 (session 16): **Site fix — 473 doubled-path cross-reference links + depth-proof 404 (v0.8.5).** No research content changed; builder + generated docs only. Operator reported ranking.html's M-07 cref resolving to materials/cigarette-butts/materials/cigarette-butts/methods/... — root cause: `annotate_codes()` emitted codemap paths docs-root-relative while markdown links were correctly converted by `rewrite_links`; every cref on a nested page doubled the path. Audit found 473 broken hrefs on 32 pages (ranking 129, state 100, INV-01 80, log 44, cards 38, glossary 20, sources 17, M-pages 19, arena shelf 21) plus the 404 page chrome broken at depth. Fixes: (1) builder converts codemap paths with url_for(from_doc, ...); (2) 404 writer emits root-absolute /recycling-empire/ links with matching doc-root/data-root (search overlay now works on 404 too); (3) asset refs normalized (${root}assets — double slash gone). Live docs/ repaired surgically first (every target verified present), then a full local rebuild reproduced the fixed tree byte-identically (search index content unchanged; CI rebuilds correct by construction). Link checker: 0 broken relative links across all 77 built pages; M-07 cref on ranking.html now resolves to the real action-plan page.
- 2026-11-28 (session 15): **Phase 7 opens — INV-01 feed-basis split + external attack-review round 1 (v0.8.4).** No research content changed. (1) INV-01 § 2 "Feed basis." — the paragraph carrying BOTH a `source_supported` and an `ai_inference` chip in one sentence (rendered as the site's merged dual-tag highlight) split into two colon-form labeled sentences: `source_supported: measured on the Keenat-style feed (M-07)` and `ai_inference: feedstock heterogeneity shifts decomposition windows ~40-50 degC and leachate COD up to 314% per Chemosphere 2026`, each with its own color + tooltip; the re-measure MUST and the publish-the-feed-boundary instruction stay plain sentences; all facts/numbers preserved verbatim; verified in a local rebuild (two separate .hl spans, no merge, no stray punctuation). (2) Phase 7 round 1 opened per the playbook reviews/ convention: reviews/round-1-external-attack-review/brief.md written for the operator's second AI — adversarial claim review + numeric recomputation + label audit + bounded site QA + the two standing desk hunts (full PE INTERNATIONAL report behind the 2013 deck via author pages Montalbo/Koffler/Ono/Simpson — only desk-level path to Cd/Pb/As/Hg concentrations; KAB CLPP grantee weight reports due 2026-12-15), with the closed-dead-end guardrails (no dose/dwell re-hunt, no Belmont re-attempt, deck analytes ≠ concentrations, 118.4 t reported vs ~52 t corrected). (3) Bookkeeping: the stale "remaining wishes Task D" line corrected — the 2026-11-25 remaining-wishes brief (Wish 1 mass, Wish 2 gamma) closed at M-06 v0.4/v0.5; nothing waits on the operator's download/capture list.
- 2026-11-28 (session 14): **Design review round 3 — polish pass (v0.8.3).** No research content changed; builder/CSS/JS/markdown only. (1) Tooltips — the JS bubble now opens BELOW the hovered target by default (flips above only when the viewport bottom would clip it); the bubble's arrow is now on the correct side (round 2's CSS put it opposite the bubble position). (2) 67 doubled tooltip labels (`"INV-01 — INV-01 — …"`) fixed at the codemap level (a name that already leads with its code is no longer prefixed again). (3) Ranking readability — "What was scored (36 items)" wall converted to a 4-item list in ranking.md; the 9 literal "- " sub-bullet lines inside the Test-first list re-indented to real markdown nesting (Ties / Expected measurement / Decision rule bullets). (4) Duplicate titles — the builder now consumes every document's own leading H1 for material pages too (not just root pages): identical duplicates are dropped with the anchor id moved onto the chrome H1, informative ones demoted to a muted `.doc-sub` subtitle (charter, state, log, migration note, sources index, 4 arena transcripts); filename-titled pages consume a near-leading H1 (line-based, guarded); source detail pages take their readable title from the document's own H1 instead of the INDEX slug (Belmont now reads "City of Belmont, CA 'City News' index — negative-result capture"). (5) Belmont — the raw "[S21]" (butt-lab M-06 v0.5 numbering, unresolvable on that page) rewritten in SOURCE.md to name its source list explicitly. (6) Codes — GLOSSARY.md gains "Codes on this site (quick reference)" (M-xx action plans / INV-xx inventions / C-xx registry cards / P1–P5 proposals / S1–S5 INV-01 streams / F0–F6 families / source slugs / superscript source numbers) and the batch-02 gap-code table is marked as archive numbering that collides with today's M-xx; every page footer now ends with a JS-injected "Codes: what M-01, INV-01, C-14, P2 mean" chip linking to the glossary section. (7) Arena transcripts — the single unrendered "**TerraCycle's SEC Regulation A+…" bold marker closed in all 4 transcript files (code-block asterisks stay verbatim by design). (8) Home title no longer doubles the brand; dashboard empty paragraph removed; builder's 404 page matches the new template signature. Verified in headless Chromium (tooltip placement above/below, footer chip, glossary table, h1 counts site-wide, no literal "- " or "**" outside code, full rebuild diffed against the hand-edited round).
- 2026-11-28 (session 13): **Design review round 2 — feedback fixes (v0.8.2).** No research content changed; builder/CSS/JS only. (1) Tables — pinned column transparency bug fixed (solid `background: var(--card)` replaced `inherit` on odd rows); `.tblwrap` is now the scroll container for BOTH axes (max-height 75vh) so the header row stays visible while scrolling vertically; JS pins the second (identity) column next to the first via measured width (drops under 700px viewport); sources index table wrapped in `.tblwrap`. (2) Layout — `main` gets a per-page class (`no-toc` / `side-rail` / `single`) so the TOC rail is a fixed 210px track and never eats the content width (playbook + site-design were broken by auto-placement into the flex column). (3) Evidence labels — `wrap_evidence` in build.py now highlights the claim text itself with the label color (chips hidden into tooltips + screen-reader suffix; colon form `parameter_not_located: desc` highlights the description); stack-safe token editing with element-identity contexts. (4) Citations — `citation_map` + `cite_superscripts` turn `[S# p.x]` (incl. nested `[S1 [0027]]` forms) into clickable superscripts linking to source pages, tooltips carry source title + page; map built from each page's own "## Sources" section (frontmatter `sources:` as fallback). (5) Codes — `annotate_codes` makes M-xx/INV-xx/C-xx/P-x hoverable dotted links with name+kind tooltips (data from method metas, _cards headings, ranking Table B, registry names) and S1-S5 stream tooltips on INV pages. (6) Dashboard "Test first" + ranking snapshot render inline markdown (`inline_md` — no literal `**`). (7) Root pages (playbook/site-design/start-a-new-material) no longer render their H1 twice. (8) JS tooltip: one dark bubble positioned by JS, clamped to viewport, shown on hover/focus/touch; replaces CSS pseudo-element tooltips; native `title` removed to avoid doubles. (9) SITE-DESIGN.md updated (design goals, writing system §5, components, a11y, §12a round-2 log); TEMPLATE.md label rule reworded. Verified in headless Chromium (layout, scrolled wide table, merged tooltip on INV-01, citation superscripts, h1 counts, full-site tag-balance scan). CI (site.yml) rebuilds docs/ on push; Pages serves the refreshed site.
- 2026-11-28 (session 12): **Design review + readability pass (v0.8.1).** Fixes: (1) tables — `enhance_tables` in build.py gives every generated table the .tbl style + wrap; score tables (Table A/B/C) get min-width 960px, sticky first column, guaranteed 250px note column; (2) lists — `normalize_lists` fixes sane_lists swallowing lists that follow a paragraph (ranking, M-01..M-08, arena transcripts, INV-01 mechanism); (3) labels — pills replaced by inline colored text + tooltip (`TAG_DEFS` from charter wording; footer legend same treatment); (4) INV-01 § 0 summary split into four answer-first blocks, § 1 "why different" wall converted to a 5-row comparison table + three-firsts block (all facts/numbers/labels preserved verbatim); (5) SITE-DESIGN.md § 3 "The writing system" (8 rules: answer first, one idea per paragraph, bold lead-ins, claim-then-evidence, labels ride with claims, units+anchors, one concept one name, explicit falsifiers) + TEMPLATE.md writing-system checklist; (6) minor CSS readability (li rhythm, text-wrap pretty/balance, code overflow-wrap). Verified in headless Chrome (desktop/tablet/mobile, tables scrolled, tooltips hovered, search overlay). CI (site.yml) rebuilds docs/ on push; Pages serves the refreshed site.
- 2026-11-26 (session 11): **Phase 6 — migration + unified site.** materials/cigarette-butts/ created in recycling-empire: material.yaml filled; charter, GLOSSARY, ranking, registry/methods.yaml (+methods-old backup), M-01..M-08 + _cards.md, INV-01 + candidate-hypotheses + batch-02 proposals + TEMPLATE, reports/final pair, arena research shelf (FINDINGS 1/2 + MANIFEST + README + 5 transcripts + 3 csv), sources/INDEX + README + links.json + all 32 SOURCE.md metadata files. INDEX defects fixed in passing (stale ese-2021 folder link; missing defenzo row; count 81 -> 82). SITE-DESIGN.md written (IA, navigation, reading journey, Inter + Fraunces typography, no-mono rule, label color system, accessibility). Site builder tools/site-builder/build.py renders all materials/ into docs/ (~110 pages, client-side search). Deploy = GitHub Pages from docs/ or Cloudflare Pages output dir docs/; old reader superseded (Worker decommission is an operator step).
- Phase 1 (2026-11-22): 50 sources shelved; Phase 2 (2026-11-23): registry 27 methods
- 2026-11-24: operator decisions locked; recycling-empire deployed (17 files); old reader live
- 2026-11-24 (session 2): M-01 + M-02 done (commit 198402f2); sources/defenzo-2020-materials/SOURCE.md added
- 2026-11-24 (session 3): M-03 done (commit c640ac19); M-04 + M-05 written
- 2026-11-25 (session 4): M-04 + M-05 verified complete; **M-06 done** (sub-agent web research); **M-07 done** (JAAP abstract-verified); **M-08 done** (Kurmus thesis read); **Phase 3b done** — 22 cards to methods/_cards.md (commit 954e29f); STATE/LOG updated (commits 13654ff3, c8b254a3, 60962e69, a4d98a8)
- 2026-11-25 (session 5): **5 operator-supplied sources ingested** — via butt-materials repo (now public): Bloomberg 2017 profile, Bloomberg 2022 investigation, PharmJ 2021 blister-scheme news + Scott letter, Yousef 2023 JAAP FULL TEXT (PDF + GLM conversion + 10 figures). New shelf folders: `sources/terracycle-bloomberg-2017-profile/`, `sources/terracycle-bloomberg-2022-investigation/`, `sources/pharmj-2021-blister-scaled-back/`, `sources/pharmj-2021-scott-letter/`, `sources/yousef-2023-jaap/` — each with SOURCE.md + text.md, and the FULL original (document.pdf / document.html; JAAP also has figures/ with 10 images). INDEX 50→55 rows; sources/README provenance updated. Delivered as the butt-lab-staging package pushed by the operator's own machine (sandbox has no GitHub auth this session).
- 2026-11-25 (session 5): **M-06 → v0.2** — Bloomberg 2022 READ IN FULL; credibility rows verified (third-party-only reprocessing, no independent recycling audit until 2021, Bureau Veritas thereafter, Jan Dell suit settled with language changes, tracker evidence: Gerber/apricot trackers → Bloomington warehouses → transfer station/landfill Pontiac IL; 20+ bales misrouted Bulgaria; Bloomington suit vs Bell International/Akshar; $71M revenue 2021; ~20% collections in storage months-years; downcycling to playground/outdoor furniture — Szaky's own words). Bloomberg 2017 read (financial arc; subcontractor pellets→lumber). PharmJ pieces = UK BLISTER-PACK scheme (Sanofi→Superdrug, overload-rescope May 2021) — NOT the cigarette brigade; closes the "which scheme was discontinued" question. Retrieval lead CLOSED; Wayback FAQ remains the only open cigarette-process lead.
- 2026-11-25 (session 5): **M-07 → v0.2** — JAAP full text read: protocol RESOLVED (650/700/750 degC, 25 degC/min, N2 60 ml/min, 5-10 min hold, 3 repetitions; 200 g fixed bed; 4 scrubbers + isopropanol/salt-water traps); **mass-balance gap row WITHDRAWN** (Table 1 exact triplets sum ~100: 39.52/27.45/33.03, 38.33/26.61/35.05, 37.92/25.68/36.40); triacetin = GC-MS area % 31.23/33.26/42.99; oil contains nicotine-derived alkaloids 7.95-11.17% area + phenols → fuel-additive claim needs purification (row 2 partially resolved); char EDX full (Ca 2.15→31.85 wt%, K, Fe, S, Cl, Si, Mg, P) + CaCO3 by FTIR; **feedstock supplied by Keenat Company (paper ack + ref 64) — cross-link M-04/M-05**; gas CV + char trace metals + economics remain open (TEA "under research" by authors).
- 2026-11-25 (session 6): **9 wave-2 sources ingested** (operator uploads + live fetches via butt-materials/new-25-11-2026): CSP Daily News 2012-11-15 (launch), nj.com 2012-12-13 (Simpson R&D interview), Plastics News 2012-11-16 (Wayback full text; live PDF paywalled to the lede — kept as companion), Surfrider SF Cigarette Litter FAQ 2017-03-15 (fetched live), TerraCycle brigade page Wayback 2015-04-23, current Cigarette Waste Free Recycling Program page, current "Discover our recycling process" page, current community FAQ, Zhang 2026 Chemosphere critical review (full PDF + GLM conversion + 11 figures via sparse checkout). New shelf folders: `sources/csp-2012-santa-fe-launch/`, `njcom-2012-trenton-butts/`, `plasticsnews-2012-butts/`, `surfrider-2017-litter-faq/`, `terracycle-brigade-2015/`, `terracycle-cigwaste-free-program/`, `terracycle-recycling-process/`, `terracycle-community-faq/`, `chemosphere-2026-145131/`. INDEX 55→64 rows, fully alphabetical (also fixed 4 session-5 misorderings: yousef, terracycle-bloomberg ×2, pharmj pair); README provenance updated (51 operator-supplied / 50 with text).
- 2026-11-25 (session 6): **M-06 → v0.3 — SANITIZE STEP CLOSED.** Surfrider partner FAQ (2017) discloses the first process step: "The collected cigarette waste is first sterilized using Gamma radiation, which removes toxins and bio-contaminants"; then shredded, tobacco+paper composted under tobacco-composting laws, filters blended and pelletized; ~150,000 butts per industrial pallet; LCAs by PE International & Five Winds (20-80% carbon savings). Simpson interview (2012): deconstruct → compost → blend cellulose acetate (~97% of filter) with other recyclables → pellets → lumber/pallets/bins/ashtrays; nicotine exposure → industrial-uses-only; ~6 months development (vs Plastics News "nearly two years" — discrepancy on record). Brigade capture 2015-04-23: 6,172 locations / 328 slots / 25,768,769 units; $1.00/lb → Keep America Beautiful. Program CONTINUES in 2026 as the all-brands Santa Fe-sponsored Cigarette Waste Free Recycling Program ("cleaned and separated by material type"; no sterilization in TerraCycle's own copy — trade secret narrows to dose/dwell/validation). Gap rows: 1 RESOLVED (mechanism), 6 SUPERSEDED (gamma, not UV), 8 RESOLVED (continuity), 5 PARTIAL (units not tonnes).
- 2026-11-25 (session 6): **M-07 → v0.3 — Chemosphere 2026 cross-check.** Zhang et al. (DOI 10.1016/j.chemosphere.2026.145131) confirms all Yousef 2023 numbers on our shelf; frames triacetin 42.99% at 750 degC as enrichment within mixed oil (not isolated purity); adds staged-decomposition frame (triacetin desorbs 100-300 degC, CA pyrolyzes 301-400 degC, H. Kim 2024 ~40% acetic-acid route → two-stage recovery is the literature-consistent scheme); adjacent-route catalog with numbers (Lee 2025 53.3% oil @500; Duanguppama 33.3% @400 + dolomite HHV 18.1 MJ/kg; Yousef 2025 gasification H2 30.27 vol%, tar 18.15→13.38 g/m3; Guo 2025 75% conversion @700; Premchand char BET ~272 m2/g; Herrera-Puerta Cr(VI) 55.8 mg/g); field verdicts anchor our open rows: in 37 screened studies NO complete nicotine/PAH/metals mass balance, no leaching/ecotox/oil-tox tests, no pilot (200 g = largest whole-butt reactor), no complete TEA, no butts-only LCA; conventional pyrolysis = near-term baseline route. New open rows: microfiber release before/after conversion; activation-wastewater burden; feedstock-boundary reporting.
- 2026-11-26 (session 7): **Four-agent arena research returned and ingested** (brief from 2026-11-25 given to 4 external AIs; transcripts + FINDINGS 1/2 on the research shelf at methods/research/2026-11-25-arena/). **Wish 1 CLOSED with a divisor caveat**: KAB 2024-02 release = 261,000 lb via TerraCycle since 2014 (= 118.4 t reported); SFNTC/Reynolds 2018 release states the official divisor 1 lb = 1,000 butts ("more than 100 million" pieces by 12/2018); Carnival 42.5M butts / $42,500 self-confirms the book divisor; three independent routes converge on 0.20 g/butt -> real cumulative mass ~52 t, not 118 t (2.3x accounting inflation; never publish 118 t bare). New growth curve: brigade FAQ totals footer on 14 captures 2012-11 -> 2016-01; 45,089,591 units by 2015-12-20 (+75% vs the 2015-04-23 figure). Participant densities: DYNA-MIG ~600k butts = ~500 lb (~1,200/lb); Marquette 14,583 = 6.43 lb (2,268/lb). **Wish 2 dose/dwell FIRM NEGATIVE**: Reg A+ circular = zero gamma/steriliz/tonnes hits; SEC filings zero "gamma"; no irradiation contractor named anywhere; TerraCycle holds ZERO patents (USPTO assignee search) -> trade secret by design, "withheld" not "unfound". Bioburden testing corroborated twice (TerraCycle fact sheet S3 PDF; Belmont CA 2021 — pending browser re-verify). Gamma process order: FIVE public positions (2012 pellets / 2013 leftover-butts / fact-sheet filters / 2016 conditional / 2016+2017 whole-stream-first) — model whole-stream-first per the R&D VP (Simpson, CityLab). Patent FTO: US 7,560,059 B2 (Burich 2009), US 2014/0287144 A1, US 10,980,272 B2 (MINIWIZ; 1.5 cm minimum butt length); no gamma patent. Capture rate computed: ~0.016% of US annual butt mass (mail-back = demonstration instrument; $261k donations vs $12.5M Reynolds spend). Suit corrected: Last Beach Cleanup v. TerraCycle 4:21-cv-06086 is PACKAGING-only (not cigarettes); its settlement record-keeping obligation is the most plausible route to a weighed tonnage. 2026 status: Canada program now UNSMOKE-branded (sponsor change); vape national service launched 2026-07-29. 16 new sources shelved (12 arena/fetch + 4 Addtional) + FAQ capture series + companion captures; INDEX 64->80; sources/README provenance updated; **M-06 -> v0.4**.
- 2026-11-26 (session 8): **Both remaining M-06 v0.4 retrieval items CLOSED** (operator uploads + direct checks; single API commit pushed from the sandbox — first fully self-pushed session). (a) The ResearchGate "Flick It or Ship It" deck verified byte-identical (sha256 976ae5f5b511346d…) to the already-shelved `sources/montalbo-lca-disposal-routes/document.pdf`, then read in full -> **M-06 -> v0.5**: PE INTERNATIONAL × TerraCycle 2013 toxicity LCA — 1 kg post-consumer butts (Canada), gate-to-grave, 4 routes (recycling / landfill / incineration / unmanaged), TRACI 2.1 + USEtox; recycling lowest across GWP / freshwater ETP / HTP-cancer; route burden dominated by transport + packaging (independently confirms the collection-constraint conclusion, row 11); toxicity driven by nicotine + mercury; the filter/tobacco toxin inventory lists Cd/Pb/As/Hg (+ Sb/Ba/Cr/Se/Cu) as "measured by TerraCycle" with NO concentrations — **metals stop-condition unchanged**; the deck itself warns USEtox is weak for heavy metals; compounding carrier confirmed = recycled PP; Chemosphere 2026's "no butts-only LCA" refined — none peer-reviewed, but one non-peer-reviewed industry deck exists (on ResearchGate all along). (b) Belmont CA 2021 re-verify closed UNVERIFIABLE: article URL now serves the City News index (removed from CMS), 403 bot wall stands, operator's multi-archive sweep found no old version, saved index page has zero cigarette content -> `sources/belmont-2026-city-news/` shelved as documented negative result (SOURCE.md + text.md + 2.3 MB original; INDEX 80->81). The 2021 "gamma + bioburden" quote stays single-source indexed text (medium confidence, formally unverifiable); the bioburden invariant rests on the company fact sheet alone.

- 2026-11-26 (session 9): **Phase 4 — first invention written: INV-01 "Split-loop butt refinery"** (`inventions/INV-01-split-loop-refinery.md`, v0.1, status: proposed, 10 sections per TEMPLATE.md). Design principle = the field's documented failure turned into the deliverable: Chemosphere 2026 found no complete toxicant mass balance in 37 studies and INERIS 2018 faulted the best-in-class route (UnB) for exactly that — INV-01 directs every input kg into FIVE weighed/assayable streams (S1 CA float product [M-01], S2 sink-stream pulp [M-03 cook variant, paper/tobacco-dominated — the route's TOP falsifier], S3 unified liquor loop [M-01 clarifloculation + M-03 dark-liquor reuse + Teixeira chitosan polish, one train for wash AND cook liquor], S4 toxin concentrate [all sludges + fines, 3-7 wt% ai_proposal], S5 two-stage pyrolytic end-of-life [150-200 degC condensate capture BEFORE nicotine decomposition at 247 degC per INERIS, then 650 degC conversion, afterburn 850 degC/2 s]). Computed mass balance embedded (scripts/inv01_massbalance.py: S1 4.5-6.0 kg, S2 1.4-3.0 kg, S4 0.3-0.7 kg, NaOAc 0.47-0.94 kg/cycle, midpoint closure 6.95/10 kg stated as balance statement not deficit). Benchmarks answered: Keenat LCA deaths (prohibitive costs + pollutant-fate uncertainty) addressed structurally; metals handled by ROUTING not removal (predicted sink S4/S5 char, ICP-MS gate binds); 6-row falsifier ledger; DIY substitution map; home-validation list; metals stop-condition unchanged. Red-team section left empty (Phase 7 fills it).

- 2026-11-26 (session 10): **Phase 5 complete — ranking.md + test-first list + registry corrections pass** (single self-pushed MCP commit). **ranking.md (v0.1, repo root)** scores 36 items on the six standard factors (template rubrics; no material.yaml exists, no extra columns): Table A routes — M-08 27 > M-03 26 > M-02 25 > M-01 19 > M-07 18 > INV-01 17 > M-04 15 > M-06 14 > M-05 11, every score with a one-line justification; Table B batch-02 proposals scored for comparison (P1 M01-Gate 20, P2 J-H-01-M 20, P5 F5-ED 18, P3 F3-SC 16, P4 F2-VSC 16 — components, not routes; P4's own simulation retains 98-99% of Cd/Pb in the composite); Table C all 22 cards (top: C-16 25 — flagged as a duplicate reference to M-02's source, never a separate route; C-02 Cerdia 14 = highest-value unextracted item + highest FTO risk). Convention fixed: all Product-usefulness scores are conditional on the metals ICP-MS gate (charter stop-condition); M-08 is the only route with published metals-gate data (fired bricks pass leaching + PAH gates) — hence rank 1. **Test-first list**: (1) metals ICP-MS gate on feed + streams (cheapest unlock; needs no processing line); (2) sink-pulp sheet trial — INV-01's top falsifier, opening with a 100 g float/sink run that doubles as the split-purity test; (3) M-08 0.5-2% replication matrix on LOCAL clay + local butts with per-metal leach margins. Next queue items 4-10 recorded (loop drift, M-02 QC + film, condensate GC-MS, S4 weigh, M-07 oil panel, M-04 stage-b, M-05 partner matrix). **Registry corrections pass** applied per the cards-ledger queue + M-plan resolutions: header counts line added (30 entries / 8 plans / 22 cards); tchaomegot (vessels 0.2-1500 L, not 5L->500L; residue ~0.03-0.1% B3 estimate; 99.7%/0.3% press figures marked not-in-patents; granted family FR3102075B1 + FR3102076B3 + FR3125946B1 added; status -> primary-source-read), keenat ('~200 C destroys nicotine/phenol/pesticides' removed as NOT-in-patent; claim-vs-description temperature contradiction kept; company abandonment recorded; status -> primary-source-read), terracycle (gamma disclosed-by-partner + withheld-by-design framing; UV + brand-name downgrades recorded; carrier = recycled PP; tonnage caveat; status -> primary-source-read), pyrolysis (Table 1 triplets + triacetin area-% framing + protocol + staged frame + Keenat feedstock; status -> experimentally-supported-in-source), rmit (8% measured / 10.2% calculated at 1%; leaching + PAH gates recorded; Gen-1 collapse context; status -> experimentally-supported-in-source), plus status syncs for mego / de-fenzo / unb (M-01/M-02/M-03 plan resolutions folded into disclosed/outputs/gaps/legal_status; unb patent number now BR0305004B1, expired-by-computation). Validator constraints respected: citations present for every verified status; all 30 entry IDs preserved (backup-preservation rule); evidence_notes untouched.

## Next up (in order)
0. DONE 2026-12-02 - session 31: the reader-implementation pass is live on the site (v0.16.2). The
   writing pass it specifies (house-style.md + page-rewrites.md + reader-glossary.csv) is still
   UNAPPLIED to the page prose - that is the next writing session, not a build task
0b. DONE 2026-12-03 - session 33: the F-enumerations are merged. The batch-01 set is cited as
   B1-F0 ... B1-F5 throughout both final reports; the reader-path mapping states which enumeration
   its columns use; the ICP-MS plan's sample codes are SMP-n; round-1 findings name their
   namespace; the glossary names all five namespaces; family_code_gate.py keeps it that way.
0c. DONE 2026-12-03 - session 33: the agent layer landed (AGENTS.md, published llms.txt,
   tools/session_check.py) and session_check.py now runs in CI before docs/ is committed, so a
   failed check leaves the live site untouched. The GitHub App could not write
   .github/workflows/** until the owner granted it the Workflows permission (2026-12-03).
1. DONE 2026-11-24 — GitHub Pages enabled; the site is live at https://abdo2048.github.io/recycling-empire/
2. Operator: decommission the old reader worker butt-lab.am6.workers.dev (superseded by the unified site)
3. DONE 2026-11-30 — round-1 brief handed over and round 1 returned in full; findings.md + arbitration recorded in reviews/round-1-external-attack-review/ (accepted.md R1-F, all 15 findings accepted, R1-D retracted); MERGE LANDED session 21 — all 15 findings' fixes applied, site v0.9.0; residual: rerun_task1.sh on/after 2026-12-16; Wayback/CDX half of desk hunt (b) returned and arbitrated (R1-W; re-run >=2026-12-16 + late January). Next: the accepted.md merge plan executes over 2-3 sessions, ending in the v0.9.0 bump
4. DONE 2026-12-01 — round-2 reader-side review (minimax) arbitrated (accepted.md, all 14 ACCEPT) and MERGED session 22 — site v0.10.0; R7 step 2 landed
5. DONE 2026-12-01 — reader-facing pass (minimax, third pass) arbitrated on the owner's eight decisions and MERGED session 23 — site v0.11.0; INV-01 § 10 scores landed as scored (6/7/3/9) with the verdict table; rubric committed
6. DONE 2026-12-02 — reviewer week-4: the seven M-diagrams (M-02..M-08) MERGED session 25 — site v0.13.0, per template/HOUSE-STYLE.md § 9 (tokens, legends, sources lines; no claim introduced; M-08's gate shown conditionally passed). Optional extra (the ranking's "why the top three stop at the same wall") stays queued pending owner/reviewer call — § 9 makes it conditional
7. ICP-MS plan (design, sampling, costs, qualified lab) — the headline measurement (rec 2.3; also closes INV-01 verdict-4's magnitude gap via the desk calculation: litter anchors × 10 kg feed)
8. Desk hunt (b): rerun_task1.sh on/after 2026-12-16 (KAB CLPP grantee weight reports) — unchanged
9. Recommendation 2.7 (one source of truth for versions: material.yaml stamped from STATE) + recommendation 2.4 (template the material-agnostic parts before a second material)
5. DONE 2026-11-29 — staging-session18 binary push: the 13 heavy originals landed the same day via the Git Data API (butt-lab commit bd3b451), sha256-verified against the live files; no operator action needed
6. Future materials start from START-A-NEW-MATERIAL.md in recycling-empire

## Key session-5 findings (do not lose)
- JAAP feedstock = Keenat-supplied butts (62 wt% filter / 20 wt% paper / 18 wt% tobacco; tobacco N 2.6 wt%) — M-04 company pivoting away from material recycling WHILE supplying pyrolysis research: consistent with its SRF/cement-kiln pivot.
- TerraCycle: NOTHING cigarette-specific found in Bloomberg 2017/2022 — the "magic show" quote (paper→recycling, tobacco→compost, plastic→pellets/flakes) is the only process description; still zero temperatures/tonnages; sanitize step remains trade-secret.
- PharmJ 2021 pair = blister-pack program documentation (polymer-type separation → pellets; 197 Superdrug pharmacies; petition 21,837) — corroboration pattern, not cigarette evidence.
- Abstract-vs-full-text lesson recorded: v0.1 M-07 flagged a mass-balance "inconsistency" that the full paper's Table 1 dissolves — abstract-level numbers must always carry the caveat.

## Key session-6 findings (do not lose)
- **The sanitize step is gamma radiation** — disclosed by Surfrider SF (a TerraCycle collection partner), NOT by TerraCycle itself; TerraCycle's own copy (2026 live pages) still says only "cleaned and separated by material type". Trade-secret framing narrows to dose/dwell/validation. The brigade FAQ page appears to have NO surviving capture anywhere; the disclosure came from the partner side instead.
- **Program continuity**: Cigarette Waste Brigade (2012, SFNTC-exclusive) → Cigarette Waste Free Recycling Program (2026, all-brands, still SFNTC-sponsored, free, FedEx/UPS). Nothing was discontinued for the cigarette stream — the PharmJ discontinuation was blister packs.
- **First cigarette-specific quantities**: 25,768,769 units + 6,172 locations (2015-04 capture); ~150,000 butts = one industrial pallet (Surfrider). Units ≠ tonnes; tonnage remains unpublished.
- **Chemosphere 2026 certifies the field's gaps** our M-07 rows already carried (no toxicant mass balance, no pilot, no TEA, no butts-only LCA) — use it as the citation-of-record for "field-wide gap" claims; and its staged frame (triacetin 100-300 degC / CA 301-400 degC) points the invention phase toward two-stage additive recovery rather than the JAAP one-stage design.
- **Plastics News live page is paywalled to the lede** — the Wayback 2014 capture is the complete original; the folder carries both (document.html + document-live-2026.pdf).

## Key session-7 findings (do not lose)
- **The divisor is an accounting convention**: 1 lb = 1,000 butts implies 0.454 g/butt; composition, field weighing and TerraCycle's own yield line all give 0.20 g. Quote ~52 t real vs 118.4 t reported, and state the discrepancy.
- **The sanitize step's ORDER is contested across five documents; the invariant is "gamma somewhere + bioburden/bacteria testing".** R&D VP (Simpson, whole-stream first) outranks comms quotes (pellet-stage 2012, leftover-butts 2013, conditional 2016, filters 2017 fact sheet).
- **Trade secret structurally confirmed**: zero patents + zero filing mentions -> STOP hunting dose/dwell in public documents. Only a browser re-verify of Belmont (2021) or settlement-grade records (Last Beach Cleanup tracking obligations) could surface real numbers.
- **Capture rate ~0.016%**: collection/consolidation is the binding constraint, not gamma or pelletizing; the mail-back model is a demonstration instrument (~$261k donations over 12 years vs $12.5M spent).
- **The brigade FAQ page is FOUND** (16 captures): logistics-only, no mass, no gamma — its value is the totals-footer growth series; the "FAQ may hold the parameters" hypothesis is dead and stays ruled out.
- **2012 processing location = Portland, PA** (Trentonian) — corroborates the Ultra Poly contractor hypothesis (name still unconfirmed).

## Key session-8 findings (do not lose)
- **The 2013 PE INTERNATIONAL deck is the only known cigarette-route-specific LCA** — presentation-level only (17 slides, no inventory tables, no concentration data). If the full PE report ever surfaces it would carry the LCIA tables; the deck names its authors (Montalbo, Koffler, Ono — PE INTERNATIONAL; Simpson — TerraCycle) — watch author/ResearchGate pages, not search engines.
- **Mercury is on record as a dominant toxicity driver of the butt stream (with nicotine)** — the strongest published signal yet that the M-08 metals gate (Cd/Pb/As/Hg) targets the right analytes; still no concentrations anywhere in the corpus.
- **The recycling route's own LCA says transport + packaging dominates its burden** — aligns with row 11 (~0.016% capture): collection/consolidation is the binding constraint environmentally AND operationally.
- **Belmont is a triple-verified dead end** (CMS removal + 403 bot wall + empty archive sweep) — do not re-attempt; only settlement-grade records can upgrade the bioburden corroboration.

## Key session-9 findings (do not lose)
- **INV-01's top falsifier is the sink-stream pulp**: Teixeira's demonstrated pulp came from CA deacetylation of WHOLE butts; INV-01 cooks the paper/tobacco-dominated sink instead — if its sheet test collapses the route falls back to M-01+M-02 + destructor tail (still coherent).
- **Metals are routed, not removed**: no wet stage in the base design chelates metals; the design PREDICTION is concentration in S4 sludges -> S5 char. ICP-MS on S4/char/S1/S2 is the gate; the stop-condition binds exactly as before.
- **The unified liquor train is new science**: cook-liquor reuse is demonstrated (7 cycles, Teixeira) and wash-water recycling is disclosed (M-01), but ONE train serving both is `ai_proposal` — the 5-cycle drift test at 20% bleed decides it.
- **INERIS 2018 line 372 is the founding citation** for mass-balance-first design: even UnB "ne réalise pas de bilan de masse des polluants"; the 850 degC/2 s afterburn + nicotine-decomposes-at-247 degC envelope (line 420) anchors Stage F.

## Key session-10 findings (do not lose)
- **One gate explains the whole ranking**: the top three (M-08/M-03/M-02) are the strongest-evidence, most-accessible routes AND all hit the same wall — product metals never measured. M-08 outranks them only because its FIRED product is the single published metals-gate pass. The test-first list therefore opens with the ICP-MS gate, not with a process run.
- **Product-usefulness scores are conditional**: every Product row below 4 carries the stop-condition; an ICP-MS pass would re-total the top of the table without touching the other factors.
- **INV-01 ranks mid by design**: an untested integration must not outscore its own components; its two kill tests (sink-pulp sheet, unified-loop drift) are test-first items 2 and next-queue item 4.
- **Registry is now sync-corrected**: the five queued corrections (tchaomegot vessels/residue, keenat disclosed-field, terracycle gamma/UV/brand downgrades, pyrolysis triplets, rmit energy split) + three status syncs (mego/de-fenzo/unb) are canonical in registry/methods.yaml; statuses now match the M-plan versions (v0.5 M-06, v0.3 M-07, v0.1 M-08, v0.1 M-01/M-02/M-03).
- **Validator contract for future registry edits**: verified statuses (primary-source-read / experimentally-supported-in-source) REQUIRE non-empty citations; `registry/methods-old.yaml` IDs must never disappear from methods.yaml; evidence_notes paths must exist under archive/dossier/evidence/ and are validated at push time — do not touch them unless the file exists.

## Key session-18 findings (do not lose)
- **The CA and US programs ran SEPARATE counters** — CA 50.46M @2016-01-09 vs US 49.99M @2016-03-02 (CA higher at the earlier date) proves it; never merge the two series. CA rate 57,912/day corroborates the US 57-77k/day band.
- **The 2012 CA counter counted pounds** (16,250.0 units = $16,258 at $1/lb, computed) — the units basis changed between 2012 and 2016; treat pre-2016 CA "units" as ambiguous, record verbatim.
- **A SIXTH process-order position exists** (fr-CA 2017): shred -> SIEVE -> filter/organic split; paper+tobacco+ash composted. CA current copy drops 'sterilizes' exactly like the US current copy.
- **CA-locale accepted-waste divergence**: CA v5 poster ACCEPTS plastic + foil packaging; the US current poster rejects box paperboard. The "same 7 items" invariant is US-side.
- **Metals magnitudes now anchored (LITTER matrix only)**: Cd 0.16-0.67 ug/g, As 0.12-0.48 ug/g, Pb 0.65-8.63 mg/kg, Hg 0.0025-0.0863 mg/kg (field); smoked-filter solid Hg 0.0502 mg/kg dw; leaching Pb ~1.1-1.4 ug/g per g starting material. The TerraCycle/PE inventory remains the only feed characterization; stop-condition unchanged.
- **The PE report is withheld by design** — request route: TerraCycle "additional LCAs available upon request" (their own 2015 slide); secondary holders: Imperial Tobacco Canada (client), Sphera/Koffler (consultant successor).
- **12699 is closed** (not publicly indexed; school-resources hub empty). sci-bot.ru is paywalled — the metals question went through Perplexity instead (the 8 anchors).

## Key session-20 findings (do not lose)
- Round-1 verdicts (accepted.md R1-F): all 15 findings accepted after re-verification. The ones that broke or wobbled load-bearing corpus claims: INV-01 midpoint closure is 7.95 kg / 2.05 kg remainder (NOT 6.95/3.05 — S2 mid is 2.2 inside the 1.4-3.0 band, and the 0.5 kg term is S4, S5's source, not additive); Stage E NaOAc band 0.47-0.94 kg is infeasible against the route's own feed basis (floor 0.47 kg needs 0.62 kg CA-in-sink; <=0.33 kg available at S1 mid) — re-derive from sink-CA = feed-CA - S1; capture-rate window is 10 yr (KAB release 2024-02-02 reads "Since 2014") -> 26,100 lb/yr -> >=0.0193% -> 1 lb in ~5,200 (not 21,750 lb/yr / 0.016% / 1-in-6,211).
- 118.4 t vs 52 t is NOT an independent pair: 52 t re-uses the 261M butts the book rule derives from 118.4 t. If 261,000 lb is a weighed SHIPPED weight (MRF logs weight per shipment; accepted waste carries outer plastic + inner foil packaging), 118.4 t is an UPPER bound on butt mass and 52 t a LOWER bound — the corpus's "floor" framing is inverted until the basis is established. M-06 must state which of the three readings 261,000 lb is.
- R1-D locale divergence RETRACTED: US poster 18744 explicitly accepts outer plastic + inner foil packaging; both posters exclude box paperboard; real differences = CA-only vape exclusion + US itemized Unaccepted section. Accepted-waste invariant unchanged.
- UK-vs-CA scale: 50,458,413 / 40,150 = 1,257 = 3.1 orders (session-19 "~2.5 orders" wrong).
- Builder bug F9 (verified live): build.py:497 regex matches only the folder-form backtick (`sources/<slug>/`); file-form citations (`sources/<slug>/text.md`, /SOURCE.md, /document.pdf) render as dead superscripts — 55 across M-01/M-02/M-07/M-08 (M-02: 16 of 18). One-line relax + CI assertion + rebuild queued.
- kurmus-2020-toxicity-valorisation text.md IS Shah et al. 2023 Heliyon (DOI 10.1016/j.heliyon.2023.e16642) under a Kurmus front-matter title — mis-download; rename + SOURCE.md + INDEX annotation queued.
- Desk hunt (b): no 2026-cycle grantee weight report public as of 2026-11-30 (reporting window not closed). Grand Teton 2026-06-15 candidate source: 3,400 lb multi-stream hard-to-recycle via the TerraCycle channel — NOT cigarette-only; divisor cross-check ~3.4M butts (book rule) / ~7.7M (0.20 g). Wayback/CDX half returned and arbitrated the same day (R1-W): grantee weights = documented negative pre-deadline (structural: the 2025+2026 CLPR guidelines require weighed totals, but reports sit behind the Salesforce affiliate-hub login and are not published; only grantee artifact = Greensboro Beautiful interim-report photo gallery, no figures); e-cig end-date claim CONFIRMED (4 captures, last 2017-05-17, still on sale £85.33/£146.38, no end date anywhere); 135M lb/yr denominator archived (5 archived reposts + new verified Waste Dive save 20261130140037; original URL confirmed never archived, live 503). Re-run >=2026-12-16 via rerun_task1.sh in butt-materials/arena/wayback (raw receipts + AGENT_BRIEF.md + calibration kit, commit 0032a18); second pass late January (2025's interim images were not archived until 2026-02-10).
- Stock-vs-flow guard (R1-W arbitration): litter-study butt counts ("3.8 billion ... at any given time", 2026 study; 9.7 billion in the 2020 study) are STOCKS on the landscape, never annual flows — do not convert them into a tonnage denominator; the 135M lb/yr AP figure stays the only flow denominator on record (unsourced, all discarded butts, ai_inference per round-1 finding F3).

## Where things live (post-migration)
Canonical home: this folder (materials/cigarette-butts/ of recycling-empire) — charter, GLOSSARY, ranking, registry/, methods/ (M-01..M-08 + _cards.md + research/), inventions/, reports/final/, sources/ (INDEX + README + links.json + per-source SOURCE.md metadata), STATE/LOG, MIGRATION-NOTE.
Frozen archive (originals): https://github.com/abdo2048/butt-lab holds the heavy shelf (82 x document.pdf/html, text.md, figures/, publication/, historical dirs). Site pages and migrated files link into it; butt-lab is read-only from now on.
Site: docs/ in recycling-empire, built by tools/site-builder/build.py, design spec in SITE-DESIGN.md.
Historical provenance — do NOT read to resume: butt-lab archive/, docs/, state/, tools/, mcp/, .superpowers/, operator/, reports/ (except final/), .github/workflows
