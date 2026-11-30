# Round 1 — desk hunt (b): Wayback/CDX half — return record + arbitration (2026-11-30)

**Executors:** Arena agent (primary run; workspace with raw CDX receipts committed by the operator at `abdo2048/butt-materials` -> `arena/wayback`, commit `0032a18`) and Qwen (independent second run, convergence check). **Delegated by:** accepted.md "Desk hunt (b) after the reviewer's pass". **Arbitrated by the owner:** 2026-11-30 (section R1-W in accepted.md). **Basis:** existing archive captures only; no live kab.org pages fetched (per the delegation — the reviewer had checked those the same day).

**Verification method.** web.archive.org is unreachable from the corpus sandbox (curl timeout — same network limit as session 17 and the reviewer's sandbox), so the return was verified two ways instead of re-running the queries: (1) internal consistency — every count and row quoted in Arena's report matches his committed raw CDX JSON (T1Q1 77 data rows = 66x200/1x301/10x404; T1Q2 169; T1Q3 135; T1Q3b 2; T2Q1 the 4 e-cig captures; S1_kab_clpr 54; T3_wastedive empty `[]` pre-save; T3_reynolds_domain lists the 5 archived reposts); (2) cross-agent convergence — Qwen's independent pass reproduced the same key captures and figures and self-corrected its first-pass errors (29 -> 77 partial read; affiliate "0" -> 135 all gated; guidelines PDF "never captured" -> 3 captures). No figure below rests on a single uncorroborated source.

## Task 1 — KAB grantee weight reports, 2024-2026 cycles: DOCUMENTED NEGATIVE

No archived page reports collected cigarette weights by grantee, affiliate, or community for the 2024-2026 cycles. This is the pre-deadline checkpoint result (run 2026-11-30, 15 days before the 2026-12-15 final-report deadline).

- 1.1 program-page prefix sweep -> 77 captures: sub-pages, ordinance tool, forms, blog pagination; no grantee data. National count on the page: "3.8 billion cigarette butts are present across the nation's roadways, waterways, and coastal areas at any given time" (2026 Litter Study; **counted**, and a stock — see the guard below). One scheme line "$1.00 is donated ... for every pound of cigarette waste collected" (no total). "350,000 cigarette butts since 2021" (Keep the Tennessee River Beautiful; counted; pre-2024 cycle).
- 1.2 domain sweep, urlkey `.*cigarette.*` -> 169 unique URLs: grantee stories 2019-2023, counts only. The 261,000 lb figure confirmed verbatim on the 2024-02-02 grant-call capture ("more than 261,000 pounds (the weight of an adult blue whale) of cigarette butts") — national cumulative 2014 -> early 2024, measurement basis unstated on the page (F4's three readings stay open). 2024-2026 grantee weights: absent.
- 1.3 affiliate hub `keepamericabeautiful.my.site.com` -> 135 captures, all Salesforce assets/login scaffolding; report-like filter -> 2 rows (reporting-guide article whose capture is only a redirect to the login; CLPP implementation group 301 -> login). **The hub is a dark archive:** grantee reports live behind the login and never enter the Wayback index.
- Supplementary (Arena, beyond spec; Qwen independently): the grantee artifacts that DO exist are image galleries — 2025 + 2026 **CLPR grant guidelines PDFs** (20250310212626; 20260209080708) require each final report to include **"Weight of cigarette butts collected and recycled"** (2026: "Final Report Due: 5pm ET, December 15, 2026"), i.e. a **weighed** basis is required but the guidelines do not specify the weighing chain; TerraCycle "donating $1 per pound of cigarette waste collected from CLPR grantees". The **Greensboro Beautiful 2025 interim-report gallery** (25 images under `wp-content/uploads/2025/12/`, captured 2026-02-10) was viewed in full — activity photos, no weight figures. Newest CLPP post on kab.org = 2024-10-29. `hs.terracycle.com/kab` shipping-label page: 28 captures to 2026-08-22, no pounds counter. Qwen adds: filename filters — `cigarette` returns 0 in uploads/2024-2026 while `clpr|clpp` returns 57 in 2025 — the nomenclature shift is real and the re-run script covers both.

**Structural conclusion:** KAB requires grantee weights but receives them behind a login and publishes nothing; the archive cannot contain what was never public. The hunt's answer is not "not found yet" but "not published" — only KAB itself (or a grantee republishing) can change this.

## Task 2 — UK e-cig Zero Waste Box end date: corpus claim CONFIRMED

`terracycle.co.uk/en-UK/zero_waste_boxes/electronic-cigarettes` has exactly **4 captures** (2016-03-27, 2017-04-20, 2017-05-16, 2017-05-17, all 200). Nothing after 2017-05-17 (claim verified). The last capture still shows the box on sale ("Small box £85.33 / Medium box £146.38") with no discontinuation notice. Domain-wide `electronic-cigarette` -> 1 URL (the same page); `e-cig|ecig|vape|vaping` -> 0. **No capture shows an end date** — `parameter_not_located` stands. This closes reviewer Q1 item 10, which had been marked "not verifiable here" because the reviewer's sandbox could not reach the CDX API.

## Task 3 — the ~135M lb/yr denominator (F3): archived anchor secured

- Live URL `social.terracycle.com/posts/reynolds-subsidiary-funds-cigarette-litter-recycling-program`: **0 captures — "never archived" is now confirmed, not assumed** — and the whole domain has served HTTP 503 "Offline for Maintenance" since ~2025-03 (last 200 capture 2025-02-19). A save was deliberately NOT triggered: it would only have archived the error page.
- Exact sentence confirmed: "It aims to snuff out one of the most littered items in the U.S. that yields about 135 million pounds of cigarette butts annually and get tossed on roadways, thrown in the trash or put in public ashtrays." (AP wire story; byline "RICHMOND, Va. (AP)").
- **Five pre-existing archived reposts** of the same article on the same site carry the identical sentence (2024-11-07 / 2024-11-13 captures; rows in `T3_reynolds_domain.json`), e.g. `web.archive.org/web/20241107203453/https://social.terracycle.com/posts/reynolds-subsidiary-funding-cigarette-recycling?page=7`.
- **New verified save:** `https://web.archive.org/web/20261130140037/https://www.wastedive.com/news/tobacco-company-encourages-cigarette-butt-recycling/72886/` — Waste Dive's copy (live page dated 2012-11-15, previously 0 captures per `T3_wastedive.json`); Arena fetched the capture back and confirmed the sentence.
- Reported but not independently verifiable from here: Qwen's save of TerraCycle's own news copy `terracycle.com/en-US/about-terracycle/news/60006` (capture 20261130133424, dated 2012-12-04, "Richmond Times-Dispatch via TerraCycle news"), quote variant "About 135 million pounds of cigarette butts annually are tossed on roadways, thrown in the trash or put in public ashtrays."
- Basis caveats for the M-06 merge (F3): the figure is an **unsourced AP estimate**; it covers **all discarded butts** (roadways + trash + public ashtrays), not litter only; the same article states "$1 per pound of litter, which equals about 1,000 cigarette butts" — corroborating the book divisor analysis (F4). Merge action: cite the archived copy (Waste Dive save + reposts), publish the window, keep the `ai_inference` label.

## Arbitration of Qwen's recommendations

- ADOPTED: (1) Salesforce Experience Cloud hubs are dark archives — future CDX sweeps of `my.site.com` domains are expected negatives; stop spending queries there. (2) CLPP/CLPR dual nomenclature in every sweep (already implemented in `rerun_task1.sh` query S1).
- REJECTED: "convert the 2020 National Litter Study's 9.7B butts into an annual tonnage denominator" (and the same for the 2026 study's 3.8B) — those are **stock** figures ("present ... at any given time"), not annual flows; converting stock to flow needs a residence-time assumption the corpus does not have. The staleness of the 2012 flow denominator is already handled by F3's accepted fix (publish the window + `ai_inference` label); a fresher flow denominator must come from a new sourced estimate, not a stock conversion.
- PARKED (no evidence, cheap to revisit): a TerraCycle grantee-level leaderboard/impact-dashboard "backdoor" — the corpus holds no evidence that public grantee-level poundages exist there today; look only if the re-run surfaces a leaderboard capture.

## Re-run protocol (operator action on/after 2026-12-16)

Tooling is ready and verified in `butt-materials/arena/wayback`:

1. `bash rerun_task1.sh` — re-runs T1Q1-T1Q3b verbatim AND windowed copies restricted to captures since 20261216 (collapse=urlkey hides new captures of known URLs), plus S1 CLPR, CLPP category/tag listings, uploads/2026 Q4, uploads/2027, and a domain-wide HTML safety net; then `triage.py` diffs everything against the 2026-11-30 baseline and writes `worklist_<date>.{md,json}`.
2. If the worklist says "Nothing to open" — the negative stands; report it back. Otherwise give `AGENT_BRIEF.md` + `worklist_<date>.json` to any agent (Arena, opencode, etc.) and let it follow AGENT_BRIEF.md (shell-first via snap.py; browser only for images/empty text; quotes verbatim with basis labels; calibration_kit tests the agent first — calibration answers stay out of the agent's folder).
3. Second pass in late January 2027: last year's grantee images (uploads/2025/12) were not archived until 2026-02-10, so December captures may lag.
4. Optional manual save watch 2026-12-16..20: check the live kab.org CLPP page and blog feed for a new grantee-results post and trigger `web.archive.org/save/<URL>` if one appears (dynamic carousels evade crawlers). Watch `kab.org/wp-content/uploads/2026/12/`.

**Rule for any hit:** record the figure with its exact sentence, the archive URL + timestamp, and the basis (`weighed` / `counted` / `converted` / `estimate` / `unclear`), and whether the stream is cigarette-only or mixed. A stock ("present at any given time") is never a flow.

## Receipts

- `abdo2048/butt-materials` -> `arena/wayback` @ `0032a18`: `REPORT_2026-11-30.md` (primary return), `raw/*.json` (CDX receipts, row-for-row checked), `rerun_task1.sh`, `triage.py`, `snap.py`, `cdx.py`, `AGENT_BRIEF.md`, `calibration_kit/`, `snaps/` (capture text extracts).
- Qwen chat exports (operator Dropbox): convergence check only; raw CDX JSON not committed from that run.
- This record: `reviews/round-1-external-attack-review/wayback-return-2026-11-30.md`; arbitration: accepted.md R1-W.
