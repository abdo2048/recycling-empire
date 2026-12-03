# The F-enumeration collision - findings

**Session 33, 2026-12-03. Site v0.17.0. No claim, number or label changed.**

## What the STATE item said, and what was actually true

`STATE.md` item 0b (opened at session 31) asked for one thing: *merge the two F-enumerations
(batch-01 F4/F5 = dense-fluid / pulping vs glossary F4/F5 = biological / material incorporation);
cite the batch-01 set as B1-F4 / B1-F5 and state which enumeration the reader-path mapping uses.*

The enumeration was already half-merged: the glossary carried the family anchors and the B1- alias,
the synthesis report had an alias note and a B1-prefixed table, and M-04's fractions were already
Fr1/Fr2. What was left was worse than the item described.

## The census: five namespaces, one bare code each

Every F-like code in the corpus, counted and classified:

| Namespace | Codes | Where it lives | Status before this session |
|---|---|---|---|
| Method families | `F0`–`F6` | the glossary (staged washing → product routes) | the site's own numbering - correct, but competing with the rest |
| Batch-01 process families | `B1-F0`–`B1-F5` | the two final reports | the table was prefixed; **41 lines of prose and link texts were not** |
| Round-1 review findings | `F1`–`F15` | the adversarial review of 2026-11-30 | written bare all over the published corpus - "round-1 F3", "(F5)", "(F9)" |
| ICP-MS sample classes | `F1`, `F2`, `P1`, `P2`, `C1`, `C2`, `W1`, `B1` | the ICP-MS plan | **every one of the eight collided** with a family (F), a proposal (P), a registry card (C) or the batch-01 prefix (B) |
| M-04 patent fractions | `Fr1`, `Fr2` | M-04's page | already renamed at session 23 |

The worst pair was the one the item named (the glossary's F4/F5 vs the batch-01 record's F4/F5).
The worst *reader-visible* one was not: the ICP-MS plan is stop 4 of the reading path, and its
sample table printed "F1, F2, P1, P2, C1, C2, W1, B1" - codes a reader looks up in the glossary and
finds something else.

## What changed

1. **The two batch-01 reports write B1-Fn throughout** - prose, tables and link texts ("frozen
   B1-F4 reconstruction"). 41 lines; every URL untouched. The validation report gained the alias
   note it never had; the synthesis note now says the prefixing is complete.
2. **The ICP-MS plan's sample classes are SMP-1 … SMP-8** (feed, feed moisture split, two products,
   two concentrates, spent water, bricks), with a line on the page saying why they were renamed.
   The glossary's code table gained the row.
3. **37 round-1 finding references now name their namespace** - "round-1 finding F3", not "round-1
   F3" - across INV-01, M-06, STATE, LOG and nine SOURCE.md files. One dangling pointer was fixed
   too: M-06's "registry F1 sink rule" pointed at a rule list that no longer exists in the corpus;
   it now names the charter rule it meant.
4. **The glossary's code table gained three rows** (B1-F0…B1-F5, round-1 finding F1–F15,
   SMP-1…SMP-8) and its "one collision worth knowing" note now says the collision is closed.
5. **The method-family mapping states which enumeration it uses**: its Primary and Secondary
   columns are the glossary's F0–F6, a B1-code appears only where the batch-01 read record's own
   assignment is quoted, and M-04's fractions are Fr1/Fr2. Its three recommendations are marked
   done.

No claim, number, unit or label changed. The diff is codes and the sentences that explain them.

## The gate

`tools/site-builder/gates/family_code_gate.py` fails the build when:

- a batch-01 report prints a bare family code (the alias-note paragraph is exempt - it compares the
  two enumerations on purpose);
- the ICP-MS plan prints a bare sample code, or one of SMP-1 … SMP-8 is missing;
- a round-1 finding number is written without the word "finding";
- the glossary stops naming one of the namespaces a reader can meet.

The numeric-drift check in the session-28 gate was taught one thing as well: a code's digits are
identifiers, not data, so "round-1 finding F3", "B1-F4", "SMP-2" and "Fr1" are stripped before the
numbers are compared - exactly as link destinations are.

## CI (owner decision, session 33)

- The workflow's trigger paths now cover the root documents the site is rendered from:
  `llms.txt`, `PLAYBOOK.md`, `SITE-DESIGN.md`, `START-A-NEW-MATERIAL.md`. Until this, a change
  to any of them left the live site serving the old version.
- A **session-check step** runs before `docs/` is committed. A failed check means the docs-commit
  step is skipped, so the live site stays untouched - the same safety property the build already
  had.
- The sweep gate no longer fails on a dead **external** URL. A third-party outage must not block a
  merge, and in CI there is nobody to fix it; a broken **local** ref is a defect in this repository
  and still fails.
- The GitHub App could not write `.github/workflows/**` (403 on both the git-trees and the
  Contents API) until the owner granted it the Workflows permission on 2026-12-03.

## What is still open

- **The writing pass.** Unchanged and still the biggest item: ~125 pages still carry the old
  register, and the family codes are still codes rather than names. The mapping's recommendation 3
  ("show the family by name, never by bare number") is the writing pass's job.
- The **F-enumeration collision** itself is closed. What remains is the glossary's note that the
  reader site refers to families by name - which the next writing session should honour.
