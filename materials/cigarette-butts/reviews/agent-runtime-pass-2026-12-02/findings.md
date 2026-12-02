# Agent-runtime pass - findings

**Session 32, 2026-12-02. Site v0.16.3. No research content changed.**

## What this session was

The owner asked two questions: *is there anything left?* and *would files in the repository that
act like an AI runtime help with the project in general?* The second question was answered by
building the runtime layer, and the first question was answered by running it: the layer found a
real defect on its first run that three previous review passes had missed.

## What was built (three files, one job each)

| File | Job | Why it cannot drift |
|---|---|---|
| `AGENTS.md` (repository root) | orientation for any agent working **in** the repo: the map, the invariants **by reference**, the traps, the session protocol | it restates no rule; every row points at the file that owns it |
| `llms.txt` (root) + `materials/<slug>/llms.txt` | the machine map of the **deployed** site, published at `/llms.txt` | it links to pages and restates no claim, number or label |
| `tools/session_check.py` | one command that says whether the session may ship | it reads the tree; it holds no state of its own |

Two design decisions worth recording:

- **The map points at the authority.** The evidence labels and the stop-conditions are defined in
  each material's charter. The map links to the charter instead of repeating the labels, because a
  repeated definition is a definition that will eventually contradict the original.
- **No per-material `CONTEXT.md`.** `STATE.md` already is the resume file; a second resume file
  would be a second thing to keep true.

## The builder change

`tools/site-builder/build.py` now publishes `docs/llms.txt`: the repository-level file first,
then each material's map, separated by a rule, with `{{SITE_URL}}` replaced by the live base URL
(taken from `material.yaml`). Opening material #2 adds its map and changes nothing else.

## What the first run of session_check.py found

### 1. A real defect: 23 bare labels on the health page

`materials/cigarette-butts/health.md` wrote its labels in square brackets:

    [source_supported] The same coastline's companion study: Hg 0.0025-0.086 mg/kg ...

Markdown leaves `[text]` alone (it is only a link if a destination follows), so the page rendered
the literal string `[source_supported]` 23 times. On the reading path, in the middle of the
health argument, a reader could take it for a broken link - and it carried no colour, no tooltip
and no definition, unlike every other label on the site.

Fixed by writing the labels in the backtick form the builder already converts into a chip
(`ai_inference` -> `<span class="tag tag-ai_inference">`). The diff is 23 tokens; no claim
text, no number and no label changed. Verified by rebuild (0 raw tokens left), by reading the
rendered HTML (the label is now a chip with a tooltip, and the builder's dot pass renders it as
the standing coloured dot), and by screenshot at 1440 px and 390 px (no horizontal overflow).

**The trap is now in `AGENTS.md`:** a label written in square brackets renders as a bare word.

### 2. Two gates were failing for reasons that were not defects

- `session26_plan_gate.py` flagged "bare label words" on the ICP-MS plan page. The labels it
  found were the ones in the **hidden definition block** the reader pass added to every page
  (`<div class="sr">`) - visible to the gate, invisible to the reader. The gate now strips that
  block before it scans.
- `session26_sweep_gate.py` failed on two counts, neither of them a content defect:
  - its search-index comparison normalised only the **old** side of the diff, while `degC`
    survives deliberately in the state/log records - so it failed against an unchanged file. Both
    sides are normalised now.
  - a link that **timed out** (courtlistener.com) was counted as broken. A timeout is not proof
    of a dead link; it now counts as unverifiable-from-here, like the archive.org cases.

The sweep gate's HEAD-anchored checks also gained an explicit premise: they compare the tree with
git HEAD, so they only assert something while the tree still matches session 26. Once a file has
moved on they report "premise expired" instead of failing. Every gate now declares a `SCOPE`, so
`session_check.py` reports a scoped gate instead of running it.

### 3. The CI trigger did not cover the root documents - patch prepared, not applied

The workflow built on `materials/**`, `tools/**` and itself. The site is also rendered from
`PLAYBOOK.md`, `SITE-DESIGN.md`, `START-A-NEW-MATERIAL.md` - and now from `llms.txt` - so a
change to any of them left the live site serving the old version with no rebuild.

The fix is **one line of YAML**, but it could not be applied here: the GitHub App this project is
pushed through is not allowed to write files under `.github/workflows` (GitHub answers 403
"Resource not accessible by integration" for that path). The exact patch is in this folder as
`ci-trigger-paths.patch` for the owner to apply.

Until it lands, the published `/llms.txt` is refreshed only when a material or a builder file
changes as well - which is what happened for this session, but it is not something to rely on.

## What the check does (and does not) flag

The label rule is deliberately narrow, because a broad one cries wolf:

- **A label used as a marker is a defect** - a bracketed token that closes a sentence or opens
  one, or a label that is the whole content of a block.
- **A label named inside a sentence is prose** - "row 4, ai_inference", "the ratios are labelled
  proposals (ai_proposal)" - and is left alone. Those are the corpus naming its own labels, which
  is correct usage.

Measured against the page as it was before the fix, the rule flags 19 of the 23 bracketed tokens
on the health page; the other four sit between clauses after a semicolon or comma, where the
markup cannot tell them apart from prose that names a label (there are exactly two such prose
cases in the whole built site). It is a smoke alarm, not a fire alarm: the fix was verified by
reading the rendered HTML, not by trusting the rule.

The check runs against a **fresh build** of the working tree, not the committed `docs/`, because
CI rebuilds `docs/` on merge and the committed copy is always one merge behind.

## Open owner decisions

1. **Apply the CI trigger patch** (`ci-trigger-paths.patch` in this folder) so that a change
   to a root document rebuilds the site.
2. **Should `session_check.py` run in CI?** It is not wired in. The link check needs network,
   and a gate failure in CI would block a merge that only touches prose. If it is wired in, the
   network-dependent check should be a warning there.
3. **The writing pass.** `reviews/reader-facing-pass-2026-12-01/` (house style, page rewrites,
   reader glossary) is still **unapplied** to the page prose. That is the next writing session, and
   it is the biggest single item left in the project.

## Verification

- `python3 tools/session_check.py`: all six gates PASS, version agreement OK, records OK, no
  label stands alone, machine maps present, artifacts present.
- A fresh build produces the same 140 pages and the same 887 search-index entries as the committed
  build, plus the new `docs/llms.txt`.
- Health page re-rendered at 1440 px and 390 px: no horizontal overflow, labels coloured, tooltip
  present, 0 raw bracket tokens.
