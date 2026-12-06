#!/usr/bin/env python3
"""Recycling Empire site builder — renders materials/ into docs/ (PLAYBOOK Phase 6).

Plain markdown stays the source of truth; this script only presents it.
- One home page with a card per material (from material.yaml)
- Per-material dashboard, ranking, methods, registry, inventions, reports,
  research shelf, sources index + per-source pages, charter, glossary, state, log
- Link rewriting: migrated .md links become site pages; heavy originals become
  links into the butt-lab archive
- Evidence-label chips, status badges, client-side search index
- No frameworks: Python stdlib + markdown + PyYAML

Usage: python3 tools/site-builder/build.py [repo_root]   (default: repo of this file)
"""
import json
import os
import posixpath
import re
import shutil
import sys
from string import Template

try:
    import markdown
except ImportError:
    sys.exit("pip install markdown")
try:
    import yaml
except ImportError:
    yaml = None

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.abspath(os.path.join(HERE, "..", ".."))
DOCS = os.path.join(REPO, "docs")
DOCS_SRC = REPO

# 2026-12-02 live census of butt-lab@main (GitHub contents API): these source
# folders hold SOURCE.md only — the extracted text.md conversions were never
# uploaded and exist nowhere public. Their source pages omit the text.md chip;
# the folder link beside it is the honest pointer (owner-approved repoint).
# Re-verify against the archive before editing this set.
TEXT_MD_MISSING = {
    "defenzo-2020-materials", "dobaradaran-2017-tc-metals", "dobaradaran-2018-espr-hg-pb",
    "green-2014-nicotine-urban-waters", "kab-clpr-grant-guidelines-2025", "kab-clpr-grant-guidelines-2026",
    "kab-grand-teton-pilot-2026", "kab-greensboro-2025-interim-gallery", "qamar-2020-riyadh-mass",
    "santos-echeandia-2021-jhazmat", "torkashvand-2021-leachate", "wastedive-2012-ap-butt-stream",
}

ARCHIVE_RAW = "https://raw.githubusercontent.com/abdo2048/butt-lab/main/"
ARCHIVE_BLOB = "https://github.com/abdo2048/butt-lab/blob/main/"
ARCHIVE_TREE = "https://github.com/abdo2048/butt-lab/tree/main/"

MD = markdown.Markdown(
    extensions=["tables", "fenced_code", "toc", "sane_lists"],
    extension_configs={"toc": {"permalink": False}},
)
MD2 = markdown.Markdown(extensions=["tables", "fenced_code"])

# ---------------------------------------------------------------- utilities

def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def strip_angle_links(text):
    """[label](<path>) -> [label](path)  (angle-bracket destinations)."""
    return re.sub(r"\]\(<([^)>]+)>\)", r"](\1)", text)


def strip_tags(html):
    html = re.sub(r"<[^>]+>", " ", html)
    return re.sub(r"\s+", " ", html).strip()


def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def parse_meta_block(text):
    """Parse a YAML frontmatter block or the fenced metadata block that follows
    the H1 (butt-lab convention: 'the site builder reads it')."""
    m = re.search(r"^---\n(.*?)\n---\n", text, re.S)
    if m and yaml:
        try:
            meta = yaml.safe_load(m.group(1)) or {}
            return meta, text[m.end():]
        except Exception:
            pass
    m = re.search(r"^# .+?\n+```[^\n]*\n(.*?)\n```\n", text, re.S)
    if m:
        meta = {}
        for line in m.group(1).splitlines():
            line = line.strip()
            if not line or line.startswith("#") or ":" not in line:
                continue
            k, v = line.split(":", 1)
            k, v = k.strip(), v.strip().strip('"')
            if v.startswith("[") and v.endswith("]"):
                meta[k] = [x.strip().strip('"') for x in v[1:-1].split(",") if x.strip()]
            else:
                meta[k] = v
        body = text[:m.start()] + text[m.end():]
        body = re.sub(r"^\(Keep the block above[^)]*\)\s*\n", "", body)
        return meta, body
    return {}, text


def h1_of(text, fallback):
    m = re.match(r"^# (.+?)\s*$", text, re.M)
    return m.group(1) if m else fallback


# Gap-fill evidence labels: canonical charter wording, shown in a hover tooltip.
TAG_DEFS = {
    "source_supported": ("source supported",
        "source supported — stated by a cited primary source (URL/section, units, mass basis)"),
    "ai_inference": ("ai inference",
        "ai inference — reasoned from sources; the chain is shown and the claim is falsifiable"),
    "ai_proposal": ("ai proposal",
        "ai proposal — invented or estimated by the AI; testable assumption; needs reasoning + falsifier"),
    "parameter_not_located": ("parameter not located",
        "parameter not located — no number exists at the required basis; what to measure is stated instead"),
}


def chip(m):
    lab = m.group(1)
    disp, tip = TAG_DEFS[lab]
    tip_attr = esc(tip)
    return (f'<span class="tag tag-{lab}" tabindex="0" data-tip="{tip_attr}" '
            f'title="{tip_attr}">{disp}</span>')


# ---------------------------------------------------------------- html tokens

VOID_TAGS = {"br", "hr", "img", "input", "source", "wbr"}
BLOCK_TAGS = {"p", "li", "td", "th", "dt", "dd", "h1", "h2", "h3", "h4", "h5", "h6",
              "figcaption", "summary", "blockquote"}
SKIP_ANN_TAGS = {"a", "code", "sup", "script", "style"}


def tokenize_html(html):
    """Split html into ["t", text] and ["o"|"c"|"s", tagname, raw] tokens."""
    toks, pos = [], 0
    for m in re.finditer(r"<[^>]+>", html):
        if m.start() > pos:
            toks.append(["t", html[pos:m.start()]])
        raw = m.group(0)
        nm = re.match(r"<\s*(/?)\s*([a-zA-Z0-9]+)", raw)
        if nm is None:
            toks.append(["t", raw])
        else:
            kind = "c" if nm.group(1) else ("s" if raw.rstrip().endswith("/>") else "o")
            toks.append([kind, nm.group(2).lower(), raw])
        pos = m.end()
    if pos < len(html):
        toks.append(["t", html[pos:]])
    return toks


def detokenize(toks):
    return "".join(t[2] if t[0] in ("o", "c", "s") else t[1] for t in toks)


def _hl_span(label, desc):
    disp, tip = TAG_DEFS[label]
    return (f'<span class="hl hl-{label}" tabindex="0" data-tip="{esc(tip)}">'
            f'{desc.strip()}<span class="sr"> (evidence: {disp})</span></span>')


def _block_text_map(toks, b0, b1):
    """Text with one space per tag token; per-char map to (token idx, offset)
    (None for tag placeholders); token idx -> inline stack before/after, as
    tuples of OPEN-TOKEN INDICES (element identity, not just tag name)."""
    parts, cmap, ctxb, ctxa, stack = [], [], {}, {}, []
    for idx in range(b0, b1):
        t = toks[idx]
        ctxb[idx] = tuple(stack)
        if t[0] == "o" and t[1] not in VOID_TAGS:
            stack.append(idx)
        elif t[0] == "c":
            while stack and toks[stack[-1]][1] != t[1]:
                stack.pop()
            if stack:
                stack.pop()
        ctxa[idx] = tuple(stack)
        if t[0] == "t":
            for o in range(len(t[1])):
                cmap.append((idx, o))
            parts.append(t[1])
        else:
            cmap.append(None)
            parts.append(" ")
    return "".join(parts), cmap, ctxb, ctxa


CHIP_RE = r'class="tag tag-(source_supported|ai_inference|ai_proposal|parameter_not_located)'


# Change set C: the symbol and terminology layer — tooltip-only glosses for the
# terms, concepts and column headers a reader meets (from the reader-facing
# pass's reader-glossary.csv, with the arbitration's wording deltas). Codes
# (M/INV/C/P/F/S) get LINKS via the codemap; these get a dotted underline.
# Bare "CA", "stage" and "round" are deliberately absent: each collides with an
# unrelated meaning in the corpus (Belmont CA 2021 = California; INV-01's
# process stages vs batch-01's run stages; retrieval rounds vs review rounds).
TERM_TIPS = {
    "Ties": "Ties — which open question this test would settle, named by its row in the method's gap-fill table.",
    "Expected measurement": "Expected measurement — what the team should write down when the experiment runs, with its units and basis.",
    "Decision rule": "Decision rule — the result that would change what the project does next: the pass mark, and what happens if it is not met.",
    "ICP-MS": "ICP-MS — inductively coupled plasma mass spectrometry, the machine that measures metals at the parts-per-billion level. Every metals claim on this site depends on it.",
    "ABLP": "ABLP — one of the two standard leach tests that mimic acidic rainwater and landfill leachate, used to check whether a material would release metals. Used alongside TCLP.",
    "TCLP": "TCLP — the Toxicity Characteristic Leaching Procedure, a standard test that mimics landfill leachate. Used alongside ABLP to check whether a material would release metals.",
    "PAHs": "PAHs — polycyclic aromatic hydrocarbons, the ring-shaped molecules in smoke and tar that cause cancer. The 16-EPA-PAH list is the usual screen.",
    "PAH": "PAH — polycyclic aromatic hydrocarbon, one of the ring-shaped molecules in smoke and tar that cause cancer.",
    "COD": "COD — chemical oxygen demand, a measure of how much oxidisable organic material a liquid holds. Higher means dirtier water.",
    "FTO": "FTO — freedom to operate: whether using a method commercially would infringe a live patent. One patent's status is not clearance to build.",
    "wt%": "wt% — weight percent: grams of a substance per 100 grams of the material, water included unless stated otherwise.",
    "dry basis": "Dry basis — the weight after all water has been removed, so two samples can be compared fairly.",
    "deacetylation": "Deacetylation — the chemical step that takes the acetate coating off cellulose, so the cellulose can be made into paper pulp.",
    "clariflocculation": "Clariflocculation — coagulating fine particles into clumps so they settle out of wash water and can be collected as hazardous waste instead of going down the drain.",
    "clarifloculation": "Clarifloculation — the patent's spelling of clariflocculation: coagulating fine particles so they settle out of the wash water.",
    "float/sink": "Float and sink — the plastic filter is lighter than water and floats; the paper sinks. One physical difference, the cheapest separation in the field.",
    "float-sink": "Float and sink — the plastic filter is lighter than water and floats; the paper sinks. One physical difference, the cheapest separation in the field.",
    "pyrolysis": "Pyrolysis — heating waste in the absence of oxygen, which breaks it into oil, gas and char instead of burning it.",
    "SC-CO2": "SC-CO2 — supercritical carbon dioxide: CO2 held above its critical point so it behaves like a solvent and then leaves without residue. Needs certified pressure equipment.",
    "GAC": "GAC — granular activated carbon, a porous charcoal that adsorbs dissolved chemicals; used to polish wash water.",
    "IDA": "IDA — iminodiacetic-acid resin, a material that binds metal ions in solution; used to pull metals out of wash water.",
    "BMED": "BMED — bipolar membrane electrodialysis, a cell that uses electricity to split a salt solution back into its acid and base, so the alkali can be reused.",
    "pervaporation": "Pervaporation — a membrane process that drives solvent vapour from one side of a membrane to the other so it can be recovered and reused.",
    "anti-solvent": "Anti-solvent — a liquid added to a solution so the dissolved solid falls out as crystals; the classic way to recover a polymer.",
    "antisolvent": "Antisolvent — a liquid added to a solution so the dissolved solid falls out as crystals; the classic way to recover a polymer.",
    "triacetin": "Triacetin — the oily plasticiser in a cigarette filter that makes it pliable; also what makes M-07's recovered oil worth recovering.",
    "mass balance": "Mass balance — an account of where all the input mass ended up. No published method in this field has published a complete one for toxins; that gap is what the invented route exists to fill.",
    "falsifiers": "Falsifiers — the tests whose results would prove an idea wrong. Every invented proposal here carries them, because an idea that cannot be proved wrong cannot be tested.",
    "falsifier": "Falsifier — the test whose result would prove the idea wrong. Every invented proposal here carries one, because an idea that cannot be proved wrong cannot be tested.",
    "ND": "ND — not detected: the measurement found nothing above the limit the lab can see. It is not the same as zero.",
    "mg/kg": "mg/kg — milligrams per kilogram, the usual units for metal concentrations in solid material (equal to \u00b5g/g).",
    "\u00b5g/g": "\u00b5g/g — micrograms per gram, units for metal concentrations in solid material (equal to mg/kg).",
    "ng/g": "ng/g — nanograms per gram: one part in a billion (equal to \u00b5g/kg). The scale metals appear at in litter.",
    "mg/L": "mg/L — milligrams per litre, the usual units for concentrations in water.",
    "g/kg": "g/kg — grams per kilogram; 1.5 g/kg means 1,500 mg/kg.",
    "batch-01": "batch-01 — the project's first research run (harvest, deepen, red-team, invent, synthesise). It produced the registry, the batch-01 method files and the final synthesis report.",
    "batch-02": "batch-02 — the second research run, which re-organised the knowledge by process type and produced the pages of this site, including the five component proposals (P1\u2013P5).",
    "round-1": "round-1 — a numbered pass. As a retrieval round: the receipted sweep around the French patent FR3066128B1. As a review round: the adversarial source review of 2026-11-30 that found and fixed 15 defects. Check which file you are in.",
    "round-2": "round-2 — a numbered pass. As a retrieval round: the public-documents sweep over three companies. As a review round: the reader-side review of 2026-12-01 whose 14 findings are merged into this site.",
    "gap-closing": "Gap-closing — the retrieval pass that fetched documents the first batch had cited but not held.",
    "metals gate": "The metals gate — cadmium, lead, arsenic and mercury have never been measured in the product of any method on this site except M-08's fired bricks. Until a qualified lab measures them, that route cannot make any product claim.",
    "stop-condition": "Stop-condition — a rule set by the project charter that stops a line of work until it is satisfied; here, the metals gate.",
}
TERM_RE = re.compile(
    "(?<![A-Za-z0-9])(?:" + "|".join(re.escape(t) for t in
                                     sorted(TERM_TIPS, key=len, reverse=True)) + ")(?![A-Za-z0-9])")


def wrap_evidence(html, dot_pass=True):
    """Evidence labels ride ON the claim they grade: the claim text gets the
    label's background color and the hover tooltip; the bare label word is
    hidden (its meaning lives in the tooltip and a screen-reader suffix).

    Colon form (`parameter_not_located: what to measure`) becomes a highlight
    carrying the description itself. Bare chips extend over the sentence or
    cell they grade - backward to the sentence start, or forward to the
    sentence end when the chip opens the sentence; parenthetical labels extend
    over their parentheses. Build-time, so it works without JS.

    Change set B (reader-facing pass): a label is never a bare word.
    - `(label): claim` inside a bold lead-in or blockquote label highlights the
      claim after the colon and hides the word.
    - a trailing chip with no claim after it (`... annually. `ai_inference``)
      highlights the sentence BEFORE it.
    - with dot_pass, any chip that would still render its word becomes a small
      coloured dot carrying tooltip + aria-label (label alone in a table cell);
      vocabulary pages (glossary/charter/playbook/site-design) keep their words."""
    html = re.sub(
        r"<code>(source_supported|ai_inference|ai_proposal|parameter_not_located):\s*(.*?)</code>",
        lambda m: _hl_span(m.group(1), m.group(2)), html, flags=re.S)
    toks = tokenize_html(html)
    chip_opens = [i for i, t in enumerate(toks) if t[0] == "o" and re.search(CHIP_RE, t[2])]
    if not chip_opens:
        return html

    def block_region(i_open):
        j = i_open - 1
        while j >= 0 and not (toks[j][0] in ("o", "c") and toks[j][1] in BLOCK_TAGS):
            j -= 1
        b0 = j + 1
        k = i_open + 1
        while k < len(toks) and not (toks[k][0] == "c" and toks[k][1] == "span"):
            k += 1
        chip_close = min(k, len(toks) - 1)
        j = chip_close + 1
        while j < len(toks) and not (toks[j][0] in ("o", "c") and toks[j][1] in BLOCK_TAGS):
            j += 1
        return b0, j, chip_close

    edits, consumed = [], set()
    blocks = {}
    for i_open in chip_opens:
        b0, b1, chip_close = block_region(i_open)
        blocks.setdefault((b0, b1), []).append((i_open, chip_close))

    for (b0, b1), chips in blocks.items():
        text, cmap, ctxb, ctxa = _block_text_map(toks, b0, b1)

        def pos_back(i):
            while i >= 0 and cmap[i] is None:
                i -= 1
            return i

        ranges = []
        force_embed = set()
        for i_open, chip_close in chips:
            lab = re.search(CHIP_RE, toks[i_open][2]).group(1)
            disp, tip = TAG_DEFS[lab]
            chip_start = next((i for i, e in enumerate(cmap)
                               if e and i_open < e[0] < chip_close), None)
            chip_end = next((i + 1 for i, e in reversed(list(enumerate(cmap)))
                             if e and i_open < e[0] < chip_close), None)
            if chip_start is None or chip_end is None:
                continue
            after_txt = text[chip_end:]
            # change set B, bolded-lead-in shape: `(label):` - the paren closes
            # right after the chip and a colon follows; the claim after the
            # colon is the graded text, the label word itself is hidden
            if chip_start > 0 and text[chip_start - 1] == "(" and after_txt.startswith("):"):
                claim = after_txt[2:].lstrip()
                if claim[:1] and claim[:1] not in ".;!?":
                    end, e = len(text), chip_end + 2
                    while e < len(text) and text[e] in " \t\n":
                        e += 1
                    start = e
                    while e < len(text):
                        c = text[e]
                        if c in ".?!" and (e + 1 >= len(text) or text[e + 1] in " \t\n"):
                            end = e + 1
                            break
                        e += 1
                    if end - start >= 3:
                        ranges.append([start, end, lab, tip])
                        force_embed.add(i_open)
                        continue
            # sentence start: walk back to the nearest sentence terminator
            start, k = 0, chip_start - 1
            while k >= 0:
                c = text[k]
                if c in ".;?:" and (k + 1 >= len(text) or text[k + 1] in " \t\n"):
                    start = k + 1
                    break
                k -= 1
            while start < chip_start and text[start] in " \t\n":
                start += 1
            chip_at_start = text[start:chip_start].strip() == ""
            follows_colon = after_txt.lstrip().startswith(":")
            if chip_at_start or follows_colon:
                # chip labels what FOLLOWS: extend to the sentence end
                end, e = len(text), chip_end
                while e < len(text):
                    c = text[e]
                    if c in ".?!" and (e + 1 >= len(text) or text[e + 1] in " \t\n"):
                        end = e + 1
                        break
                    e += 1
                inner = after_txt if follows_colon else text[chip_end:end]
                if len(inner.strip()) >= 3 and end > chip_end:
                    ranges.append([chip_end if follows_colon else start, end, lab, tip])
                    if follows_colon:
                        force_embed.add(i_open)
                    continue
                # change set B, trailing shape: nothing to grade after the chip
                # ("... annually. `ai_inference`") - the graded claim is the
                # sentence BEFORE the chip
                if chip_at_start and not follows_colon:
                    start2, k = 0, start - 2
                    while k >= 0:
                        c = text[k]
                        if c in ".;?!" and (k + 1 >= len(text) or text[k + 1] in " \t\n"):
                            start2 = k + 1
                            break
                        k -= 1
                    while start2 < chip_start and text[start2] in " \t\n":
                        start2 += 1
                    if chip_start - start2 >= 3:
                        ranges.append([start2, chip_end, lab, tip])
                        continue
                continue
            end = chip_end
            # parenthetical label: extend over its parentheses
            depth, k, opened = 0, chip_start - 1, None
            while k >= 0:
                c = text[k]
                if c == ")":
                    depth += 1
                elif c == "(":
                    if depth == 0:
                        opened = k
                        break
                    depth -= 1
                k -= 1
            if opened is not None:
                d, e = 0, opened
                while e < len(text):
                    if text[e] == "(":
                        d += 1
                    elif text[e] == ")":
                        d -= 1
                        if d == 0:
                            end = e + 1
                            break
                    e += 1
            while end > chip_end and text[end - 1] in " \t\n":
                end -= 1
            # sanity: the highlight must carry claim text, not just the label
            inner = (text[start:chip_start] + text[chip_end:end]).strip()
            if len(inner) >= 3 and end > start:
                ranges.append([start, end, lab, tip])
            # else: no claim on either side (a label alone in a cell) - the dot
            # pass below turns it into a coloured marker, never a bare word
        if not ranges:
            continue
        ranges.sort()
        merged = []
        for r in ranges:
            if merged and r[0] <= merged[-1][1]:
                m = merged[-1]
                m[1] = max(m[1], r[1])
                if r[2] not in m[2]:
                    m[2] = m[2] + "+" + r[2]
                    m[3] = m[3] + " \u00b7 " + r[3]
            else:
                merged.append(list(r))

        def emit(start, end, labs, tip, chip_lo, chip_hi):
            """Queue open/close token edits for one merged range; False when
            no balanced insertion point exists (chip then stays visible)."""
            open_tag = (f'<span class="hl hl-{labs.split("+")[0]}" tabindex="0" '
                        f'data-tip="{esc(tip)}" aria-label="{esc("evidence: " + labs.replace("+", " + ").replace("_", " "))}">')

            def snap_open(i_open, chip_close):
                """Nearest text char at/after i_open+1 inside the chip -> its
                (token, offset); None when the char is not inside a chip."""
                e = next((cmap[i] for i in range(max(i_open + 1, 0), min(chip_close, len(cmap)))
                          if cmap[i] and cmap[i][0] > i_open), None)
                return e

            so = pos_back(start)
            # if the open position fell inside a chip span, open before the chip
            open_at = None
            if so is not None:
                for io, cc in chips:
                    if io < cmap[so][0] < cc:
                        open_at = (io, None)
                        break
                if open_at is None:
                    open_at = (cmap[so][0], cmap[so][1])
            else:
                open_at = (b0, None)
            open_ctx = ctxb[open_at[0]] if open_at[1] is None else ctxb[open_at[0]]

            # close: first text char at/after end (never inside a chip)
            eo = None
            i = end
            while i < len(cmap) and cmap[i] is None:
                i += 1
            if i < len(cmap):
                for io, cc in chips:
                    if io < cmap[i][0] < cc:
                        eo = (cc + 1, None) if cc + 1 < b1 else (b1, None)
                        break
                if eo is None:
                    eo = (cmap[i][0], cmap[i][1])
            else:
                eo = (b1, None)
            close_ctx = ctxb[eo[0]] if eo[0] < b1 else ()

            if open_ctx == close_ctx:
                edits.append((open_at[0], open_at[1], open_tag))
                edits.append((eo[0], eo[1], "</span>"))
                return True
            # open the span at an earlier token boundary with the close context
            for t in range(open_at[0] - 1, b0 - 1, -1):
                if ctxb[t] == close_ctx:
                    edits.append((t, None, open_tag))
                    edits.append((eo[0], eo[1], "</span>"))
                    return True
            # else close the span at a later token boundary with the open context
            for t in range(eo[0] + 1, b1 + 1):
                if t == b1:
                    if () == open_ctx:
                        edits.append((open_at[0], open_at[1], open_tag))
                        edits.append((b1, None, "</span>"))
                        return True
                    break
                if ctxb[t] == open_ctx:
                    edits.append((open_at[0], open_at[1], open_tag))
                    edits.append((t, None, "</span>"))
                    return True
            return False

        for start, end, labs, tip in merged:
            ok = emit(start, end, labs, tip, 0, len(text))
            if ok:
                for i_open, chip_close in chips:
                    cs = next((i for i, e in enumerate(cmap)
                               if e and i_open < e[0] < chip_close), None)
                    ce = next((i + 1 for i, e in reversed(list(enumerate(cmap)))
                               if e and i_open < e[0] < chip_close), None)
                    if cs is not None and ce is not None and start <= cs and ce <= end:
                        consumed.add(i_open)
        consumed.update(force_embed)

    out = []
    by_tok = {}
    for tok_idx, off, payload in edits:
        by_tok.setdefault(tok_idx, []).append((off, payload))
    for idx, t in enumerate(toks):
        ed = by_tok.get(idx)
        if not ed:
            if t[0] == "o" and idx in consumed and re.search(CHIP_RE, t[2]):
                t = ["o", t[1], t[2].replace('" tabindex="0"', ' tag-embedded" tabindex="0"', 1)]
            out.append(t)
            continue
        ed = sorted(ed, key=lambda x: x[0] if x[0] is not None else -1)
        marked = t[0] == "o" and idx in consumed and re.search(CHIP_RE, t[2])
        if marked:
            t = ["o", t[1], t[2].replace('" tabindex="0"', ' tag-embedded" tabindex="0"', 1)]
        if t[0] == "t":
            txt, last = t[1], 0
            for off, payload in ed:
                o = 0 if off is None else min(off, len(txt))
                out.append(["t", txt[last:o]])
                out.append(["t", payload])
                last = o
            out.append(["t", txt[last:]])
        else:
            for off, payload in ed:
                out.append(["t", payload])
            out.append(t)
    html = detokenize(out)
    if dot_pass:
        # change set B: a label is never a bare word - any chip that would still
        # print its text becomes a coloured dot carrying tooltip + aria-label
        # (CSS keeps it visible despite the embedded class; print shows the word)
        html = re.sub(
            r'<span class="tag tag-(source_supported|ai_inference|ai_proposal|parameter_not_located)"'
            r'((?:(?!tag-embedded)[^>])*)>'
            r'(source supported|ai inference|ai proposal|parameter not located)</span>',
            lambda m: (f'<span class="tag tag-{m.group(1)} tag-embedded tag-dot"{m.group(2)} '
                       f'aria-label="{m.group(3)}"></span>'),
            html)
    return html


def _walk_annotated(toks):
    """Yield (index, token) pairs, tracking skip-context (a/code/sup)."""
    skip = []
    for idx, t in enumerate(toks):
        if t[0] == "o" and t[1] in SKIP_ANN_TAGS:
            skip.append(t[1])
        elif t[0] == "c" and skip and skip[-1] == t[1]:
            skip.pop()
        yield idx, t, bool(skip)


def annotate_codes(html, mat, from_doc, streams=None):
    """Make the site's internal vocabulary self-explanatory (change set C).

    Codes M-xx / INV-xx / C-xx / P1..P5 / F0..F6 become dotted-underline links
    with a kind-first tooltip ("Action plan M-01 - Mego! ... - a method the
    project turned into a step-by-step plan..."); INV-xx output streams (S1..S5)
    get tooltips on their own page; hard terms and column headers (ICP-MS, wt%,
    dry basis, Ties, Decision rule, ...) get a tooltip-only dotted underline,
    glossed once per page. Skips links, code chips and citations."""
    cmap = getattr(mat, "codemap", None)
    if not cmap and not streams:
        return html
    toks = tokenize_html(html)
    pat = re.compile(
        r"\b(M-\d{2}|INV-\d{2}|C-\d{2}|P[1-5])\b"
        r"|(?<![A-Za-z-])(F[0-6])\b"
        + (r"|\bS([1-5])\b" if streams else "")
        + r"|" + TERM_RE.pattern)
    seen = set()
    out = []
    for idx, t, skipped in _walk_annotated(toks):
        if t[0] != "t" or skipped:
            out.append(t)
            continue
        pieces = []
        last = 0
        for m in pat.finditer(t[1]):
            code = m.group(0)
            payload = None
            if streams and code.startswith("S") and len(code) == 2 and m.groups()[-1]:
                info = streams.get(int(m.groups()[-1]))
                if info:
                    payload = (f'<span class="cref" tabindex="0" data-tip="{esc(info)}">'
                               f'{code}</span>')
            elif code in cmap:
                info = cmap[code]
                cname = info[0]
                if cname.startswith(code + " \u2014 "):
                    cname = cname[len(code) + 3:]  # doc H1 already leads with the code
                kind = info[1]
                if " \u2014 " in kind:
                    klabel, ktip = kind.split(" \u2014 ", 1)
                    tip = f"{klabel} {code} \u2014 {cname}. {ktip}"
                else:
                    tip = f"{code} \u2014 {cname}. {kind}"
                # codemap page paths are docs-root-relative; cref links may be
                # emitted from ANY page depth, so convert to page-relative here
                # (same conversion rewrite_links applies to markdown links).
                # Session 40 (session-30 census residue): a page that cites its
                # OWN code no longer links to itself - the same treatment session
                # 30 gave the sidebar's current entry. The dotted underline and
                # the tooltip stay; only the pointless anchor goes.
                if posixpath.normpath(info[2]) == posixpath.normpath(from_doc):
                    payload = (f'<span class="cref" tabindex="0" data-tip="{esc(tip)}">'
                               f'{code}</span>')
                else:
                    payload = (f'<a class="cref" href="{esc(url_for(from_doc, info[2]))}" '
                               f'data-tip="{esc(tip)}">{code}</a>')
            elif code in TERM_TIPS and code not in seen:
                seen.add(code)
                payload = (f'<span class="gloss" tabindex="0" data-tip="{esc(TERM_TIPS[code])}">'
                           f'{code}</span>')
            if payload:
                pieces.append(t[1][last:m.start()])
                pieces.append(payload)
                last = m.end()
        if pieces:
            pieces.append(t[1][last:])
            for p in pieces:
                out.append(["t", p] if not p.startswith("<") else ["s", "raw", p])
        else:
            out.append(t)
    return detokenize(out)


def citation_map(body_md, meta_sources, mat):
    """n -> (shelf id or None, tooltip title) for [S#] citations. The page's
    own "## ... Sources" section is authoritative (it lists every S-number the
    page uses, with shelf folder or registry entry); the metadata `sources:`
    list fills any remaining numbers."""
    out = {}
    m = re.search(r"^## [^\n]*(Sources|References)[^\n]*\n(.*?)(?=^## |\Z)",
                  body_md, re.S | re.M)
    if m:
        for line in m.group(2).splitlines():
            mm = re.match(r"-\s*\[S(\d+)\]\s*(.+)$", line.strip())
            if not mm:
                continue
            n, rest = int(mm.group(1)), mm.group(2)
            sid = None
            sm = re.search(r"`sources/([a-z0-9\-]+)(?:/[^`]*)?`", rest)
            if sm:
                sid = sm.group(1)
            else:
                rm = re.search(r"Registry entry `([a-z0-9\-]+)`", rest)
                if rm:
                    sid = "registry/" + rm.group(1)
            t = re.split(r"\s+\u2014\s+", rest)[0]
            t = re.sub(r"`[^`]*`", "", t).strip(" .;")
            if sid and mat:
                st = mat.source_title(sid)
                if st != sid.replace("-", " "):
                    t = st
            if not t or len(t) < 5 or t.lower().startswith("shelf"):
                t = (sid or f"source {n}").replace("-", " ")
            out[n] = (sid, t[:70])
    for i, sid in enumerate(meta_sources or []):
        out.setdefault(i + 1, (str(sid), mat.source_title(str(sid))[:70] if mat else str(sid)))
    return out


def cite_superscripts(html, srcmap, mat, from_doc):
    """[S1 p.6] -> a clickable superscript number linking to the source page,
    tooltip "S1 - <source title> - p.6"; bare patent-paragraph refs [0027]
    become tooltip-only superscripts. Nothing changes where a page has no
    resolvable source map."""
    if not srcmap:
        return html
    toks = tokenize_html(html)
    pat = re.compile(r"\[S(\d+)((?:[^\[\]]|\[(?:[^\[\]])*\])*)\]|\[(\d{3,4})\]")
    out = []
    for idx, t, skipped in _walk_annotated(toks):
        if t[0] != "t" or skipped:
            out.append(t)
            continue
        pieces = []
        last = 0
        for m in pat.finditer(t[1]):
            if m.group(1):
                n = int(m.group(1))
                if n not in srcmap:
                    continue
                sid, title = srcmap[n]
                rest = m.group(2).strip()
                tip = f"S{n} \u2014 {title}" + (f" \u00b7 {rest}" if rest else "")
                pieces.append(t[1][last:m.start()])
                if sid:
                    url = mat.cite_url(sid, from_doc)
                    pieces.append(f'<sup class="cite"><a href="{esc(url)}" data-tip="{esc(tip)}" '
                                  f'aria-label="source {n}: {esc(title)}">{n}</a></sup>')
                else:
                    pieces.append(f'<sup class="cite" tabindex="0" data-tip="{esc(tip)}" '
                                  f'aria-label="source {n}: {esc(title)}">{n}</sup>')
                last = m.end()
            else:
                num = m.group(3)
                pieces.append(t[1][last:m.start()])
                pieces.append(f'<sup class="cite cite-p" tabindex="0" '
                              f'data-tip="patent paragraph {num}">\u00b6{num}</sup>')
                last = m.end()
        if pieces:
            pieces.append(t[1][last:])
            for p in pieces:
                out.append(["s", "raw", p] if p.startswith("<") else ["t", p])
        else:
            out.append(t)
    return detokenize(out)


def inline_md(text):
    """Render a short builder-generated snippet (dashboard test-first items,
    ranking notes) with inline markdown (bold/code) instead of escaping it."""
    MD2.reset()
    h = MD2.convert(text).strip()
    h = re.sub(r"^<p[^>]*>", "", h)
    h = re.sub(r"</p>$", "", h.strip())
    h = re.sub(r"<code>(source_supported|ai_inference|ai_proposal|parameter_not_located)</code>",
               chip, h)
    if h.count("**") % 2:
        h = h.replace("**", "")
    if h.count("`") % 2:
        h = h.replace("`", "")
    return h

LIST_START = re.compile(r"^\s*(?:- |\* |\d+\. |\d+\) )")


def normalize_lists(text):
    """sane_lists needs a blank line before a list that follows a paragraph line;
    source files don't always have one, and the list then renders as one dense
    paragraph with literal dashes. Insert the missing blank line (outside code
    fences; never between list items; never directly after tables/quotes/headings)."""
    lines = text.splitlines()
    out = []
    in_code = False
    for ln in lines:
        if ln.lstrip().startswith("```"):
            in_code = not in_code
            out.append(ln)
            continue
        if (not in_code and LIST_START.match(ln) and out and out[-1].strip()
                and not LIST_START.match(out[-1])
                and not out[-1].lstrip().startswith(("#", "|", ">", "```"))):
            out.append("")
        out.append(ln)
    return "\n".join(out) + "\n"


BARE_NUM = re.compile(r"^(?:\d+(?:[.,]\d+)?(?:\s?[KkMmG]?(?:B|g|L|t|wt%|vol%|mg|kg|min|s|h))?)$")
NUM_CLASS = re.compile(r"class=\"([^\"]*)\"")


def enhance_tables(html):
    """Markdown tables leave the converter without classes: give every generated
    table the .tbl style, wrap it for horizontal scroll, and center bare-number
    cells (score columns) so wide note columns keep their reading width."""
    def fix_cell(m):
        attrs, content = m.group(1), m.group(2)
        if BARE_NUM.match(strip_tags(content)):
            if "class=" in attrs:
                attrs = NUM_CLASS.sub(lambda c: f'class="{c.group(1)} n"', attrs, count=1)
            else:
                attrs += ' class="n"'
        return f"<td{attrs}>{content}</td>"

    def fix_table(m):
        t = m.group(0)
        if t.startswith("<table>"):
            t = '<table class="tbl">' + t[len("<table>"):]
        if t.count("<th") >= 8:
            t = t.replace('<table class="tbl">', '<table class="tbl wide">', 1)
        t = re.sub(r"<td([^>]*)>(.*?)</td>", fix_cell, t, flags=re.S)
        return '<div class="tblwrap">' + t + "</div>"

    return re.sub(r"<table[^>]*>.*?</table>", fix_table, html, flags=re.S)


def render_md(text):
    MD.reset()
    html = MD.convert(normalize_lists(text))
    html = re.sub(r"<code>(source_supported|ai_inference|ai_proposal|parameter_not_located)</code>", chip, html)
    html = enhance_tables(html)
    return html, MD.toc_tokens


def toc_html(tokens):
    items = []
    for t in tokens:
        items.append(f'<a href="#{t["id"]}">{esc(t["name"])}</a>')
        for c in t.get("children", []):
            items.append(f'<a class="lvl3" href="#{c["id"]}">{esc(c["name"])}</a>')
    if not items:
        return ""
    return '<nav class="toc" aria-label="On this page"><h2>On this page</h2>' + "\n".join(items) + "</nav>"


def md_table_rows(text):
    rows = []
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("|") and not re.match(r"^\|[\s\-|]+\|$", line):
            rows.append([c.strip() for c in line.strip("|").split("|")])
    return rows


def section(text, title_prefix):
    m = re.search(r"^## " + re.escape(title_prefix) + r"[^\n]*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return m.group(1) if m else ""


def url_for(from_doc, to_doc):
    return posixpath.relpath(to_doc, posixpath.dirname(from_doc))


def badge(status):
    s = str(status or "").strip()
    if not s:
        return ""
    tone = {"proposed": "b-blue", "draft": "b-amber", "pending_deep_dive": "b-slate",
            "primary-source-read": "b-green", "experimentally-supported-in-source": "b-green",
            # change set D's four states: proposed / working plan / reviewed / archived
            "reviewed": "b-green", "working plan": "b-amber", "working_plan": "b-amber",
            "archived": "b-slate"}.get(s, "b-slate")
    return f'<span class="badge {tone}">{esc(s.replace("_", " "))}</span>'


def spec_sheet(meta):
    rows = []
    for k, v in (meta or {}).items():
        if isinstance(v, list):
            v = ", ".join(str(x) for x in v)
        rows.append(f'<div class="spec"><span>{esc(str(k).replace("_", " "))}</span><b>{esc(str(v))}</b></div>')
    return f'<section class="specsheet">{"".join(rows)}</section>' if rows else ""


def pager_html(prev, nxt):
    p = f'<a class="pg prev" href="{prev[1]}"><span>Previous</span><b>{esc(prev[0])}</b></a>' if prev else '<span></span>'
    n = f'<a class="pg next" href="{nxt[1]}"><span>Next</span><b>{esc(nxt[0])}</b></a>' if nxt else '<span></span>'
    return f'<nav class="pager">{p}{n}</nav>'


def reader_pager(from_doc, url_rel):
    """Session 28: docs-style previous/next trail along READING_PATH.

    Non-path pages (charter, migration note, ...) return '' — PATH_POS misses.
    """
    i = PATH_POS.get(url_rel)
    if not i:
        return ""
    total = len(READING_PATH)
    title = READING_PATH[i - 1][1]
    # from_doc ends with url_rel; strip it to get the material root, then join
    # material-relative targets into full built paths for url_for
    base_dir = from_doc[: -(len(url_rel))].rstrip("/") if from_doc.endswith(url_rel) else posixpath.dirname(from_doc)
    tgt = lambda u: posixpath.join(base_dir, u)
    p = n = '<span></span>'
    if i > 1:
        pu, pt, _ = READING_PATH[i - 2]
        p = f'<a class="pg prev" href="{url_for(from_doc, tgt(pu))}"><span>Previous</span><b>{esc(pt)}</b></a>'
    if i < total:
        nu, nt, _ = READING_PATH[i]
        n = f'<a class="pg next" href="{url_for(from_doc, tgt(nu))}"><span>Next</span><b>{esc(nt)}</b></a>'
    mid = f'<span class="pgmid">Reading path {i} of {total} · {esc(title)}</span>'
    return f'<nav class="pager">{p}{mid}{n}</nav>'


SEARCH = []
PAGES = []
MATS = []


def section_index(out_rel, title, sub, body_html, kind="explanation"):
    """Append the page-level search entry PLUS one entry per h2/h3 section
    (R7 step 2): a term hit can land on the section that explains it, not
    just the page. Section entries reuse the page URL + its heading anchor."""
    SEARCH.append({"u": out_rel, "t": title, "s": sub or "", "k": kind,
                   "x": strip_tags(body_html)[:1200]})
    for m in re.finditer(r'<h([23]) id="([^"]+)"[^>]*>(.*?)</h\1>(.*?)(?=<h[23][ >]|\Z)',
                         body_html, re.S):
        text = strip_tags(m.group(4))
        if len(text) < 40:
            continue
        SEARCH.append({"u": out_rel + "#" + m.group(2),
                       "t": title, "s": strip_tags(m.group(3))[:120], "k": kind,
                       "x": text[:320]})


class Material:
    def __init__(self, folder):
        self.folder = folder
        self.abs = os.path.join(DOCS_SRC, folder.replace("/", os.sep))
        self.slug = posixpath.basename(folder)
        cfg = {}
        p = os.path.join(self.abs, "material.yaml")
        if os.path.exists(p) and yaml:
            try:
                cfg = yaml.safe_load(read(p)) or {}
            except Exception:
                cfg = {}
        self.cfg = cfg
        self.name = cfg.get("name") or self.slug.replace("-", " ").title()
        # Change set D (reader-facing pass): reader-facing READINESS in the visible status
        # slot — "Reviewed — desk-verified; not yet run in a lab." on reviewed documents,
        # "Proposed — invented, not tested." on inventions/proposals. The review-process
        # provenance moves into the collapsed metadata; it is no longer the visible string.
        self.status_reviewed = str(cfg.get("status_reviewed") or "Reviewed \u2014 desk-verified; not yet run in a lab.")
        self.status_proposed = str(cfg.get("status_proposed") or "Proposed \u2014 invented, not tested.")
        self.review_provenance = str(cfg.get("review_provenance") or cfg.get("status_line") or "")
        self.pages = {}

    def has(self, rel):
        return os.path.exists(os.path.join(self.abs, rel.replace("/", os.sep)))

    def page_by_html(self, html_rel):
        """Map a BUILT-page path relative to the material dir ('ranking.html',
        'methods/M-01-mego-wash.html') to its full built URL. Session 26 fix:
        sibling links written as .html in md sources were falling through to
        the butt-lab archive rewrite (13 of the 29 archive 404s in the session
        census) because resolve() only knew source .md paths."""
        cache = getattr(self, "_html_map", None)
        if cache is None:
            cache = {}
            base_prefix = self.folder + "/"
            for md_rel, full_out in self.pages.items():
                if full_out.startswith(base_prefix):
                    cache[full_out[len(base_prefix):]] = md_rel
            self._html_map = cache
        # session 26: the build flattens reports/final/ -> reports/; try the
        # flattened key when a source link still carries the old dir name
        candidates = [html_rel]
        if html_rel.startswith("reports/final/"):
            candidates.append("reports/" + html_rel[len("reports/final/"):])
        for cand in candidates:
            md_rel = cache.get(cand)
            if md_rel:
                return self.pages.get(md_rel)
        # generated pages with no source md (session 26): the reports index
        if html_rel == "reports/index.html":
            return self.folder + "/" + html_rel
        return None

    def source_title(self, sid):
        return self.source_titles.get(sid, sid.replace("-", " "))

    def cite_url(self, sid, from_doc):
        if sid.startswith("registry/"):
            return url_for(from_doc, self.folder + "/registry.html")
        det = self.pages.get(f"sources/{sid}/SOURCE.md")
        if det:
            return url_for(from_doc, det)
        return ARCHIVE_TREE + f"sources/{sid}/"

    def build_codemap(self):
        """id -> (name, kind, page) for M-xx / INV-xx / C-xx / P1..P5, the
        numbered-source titles for citation tooltips, and per-invention output
        stream names (S1..S5). Feeds annotate_codes / cite_superscripts."""
        self.source_titles = {}
        sdir = os.path.join(self.abs, "sources")
        if os.path.isdir(sdir):
            for d in os.listdir(sdir):
                smd = os.path.join(sdir, d, "SOURCE.md")
                if os.path.isfile(smd):
                    m = re.search(r"^## Exact title\s*\n(.+?)$", read(smd), re.M)
                    if m:
                        self.source_titles[d] = m.group(1).strip()
        reg_names = {}
        if yaml and self.has("registry/methods.yaml"):
            try:
                for e in (yaml.safe_load(read(os.path.join(self.abs, "registry",
                                                           "methods.yaml"))) or {}).get("entries", []):
                    reg_names[str(e.get("id", ""))] = str(e.get("name") or e.get("id", ""))
            except Exception:
                reg_names = {}
            for k, v in reg_names.items():
                self.source_titles["registry/" + k] = v
        cm = {}
        mdir = os.path.join(self.abs, "methods")
        if os.path.isdir(mdir):
            for f in os.listdir(mdir):
                if re.match(r"M-\d.*\.md$", f):
                    meta, _ = parse_meta_block(read(os.path.join(mdir, f)))
                    mid = str(meta.get("id") or f[:4])
                    cm[mid] = (str(meta.get("name") or mid)[:70],
                               "action plan \u2014 a method the project turned into a step-by-step plan you could test in a lab: what is disclosed, what is an estimate, and how to check it. M-01 to M-08 are the eight priority methods.",
                               self.pages.get("methods/" + f,
                                              f"{self.folder}/methods/{f[:-3]}.html"))
            cardsf = os.path.join(mdir, "_cards.md")
            cards_page = self.pages.get("methods/_cards.md", f"{self.folder}/methods/cards.html")
            if os.path.isfile(cardsf):
                for m in re.finditer(r"^## (C-\d{2})\s+(\S+)\s*$", read(cardsf), re.M):
                    slug = m.group(2)
                    cm[m.group(1)] = (reg_names.get(slug, slug.replace("-", " "))[:70],
                                      "registry summary card \u2014 a shorter record of a method found in a patent or paper but not written up as a full plan; 22 of the 30 cards are scored in the ranking.", cards_page)
        self.streams = {}
        idir = os.path.join(self.abs, "inventions")
        batch_page = self.pages.get("inventions/scientist-inventor-batch-02-proposals.md",
                                    f"{self.folder}/inventions/scientist-inventor-batch-02-proposals.html")
        if os.path.isdir(idir):
            for f in sorted(os.listdir(idir)):
                if not (f.startswith("INV-") and f.endswith(".md")):
                    continue
                txt = read(os.path.join(idir, f))
                meta, _ = parse_meta_block(txt)
                iid = str(meta.get("id") or f[:6])
                cm[iid] = (h1_of(txt, f[:-3])[:70],
                           "invented route \u2014 a method the AI designed from parts of the other methods; a proposal, not a tested process.",
                           self.pages.get("inventions/" + f,
                                          f"{self.folder}/inventions/{f[:-3]}.html"))
                smap = {}
                for line in txt.splitlines():
                    line = line.strip()
                    if not line.startswith("|"):
                        continue
                    cells = [c.strip() for c in line.strip("|").split("|")]
                    if not cells:
                        continue
                    m = re.match(r"^S([1-5])\s+(.+)$", cells[0])
                    if m and not re.match(r"^[\s\-|:]+$", m.group(2)):
                        smap[int(m.group(1))] = (f"{iid} output stream \u2014 {m.group(2)[:60]}. Stream numbers are not source numbers.")
                if smap:
                    self.streams["inventions/" + f] = smap
        if self.has("ranking.md"):
            rtext = read(os.path.join(self.abs, "ranking.md"))
            mB = re.search(r"^## Table B[^\n]*\n(.*?)(?=^## |\Z)", rtext, re.S | re.M)
            if mB:
                for line in mB.group(1).splitlines():
                    line = line.strip()
                    if not line.startswith("|"):
                        continue
                    cells = [c.strip() for c in line.strip("|").split("|")]
                    if not cells:
                        continue
                    m = re.match(r"^(P[1-5])\s+(.+)$", cells[0])
                    if m and not re.match(r"^[\s\-|:]+$", m.group(2)):
                        cm[m.group(1)] = (m.group(2).split(" \u2014 ")[0][:70],
                                          "batch-02 proposal \u2014 one of five component ideas the AI produced in the inventing round; parts, not complete routes.", batch_page)
        # change set C: the seven method families, linking to the glossary's
        # family table (the glossary is the family taxonomy's canonical page)
        gloss_page = self.pages.get("GLOSSARY.md", f"{self.folder}/glossary.html")
        gloss_fam = gloss_page + "#the-seven-method-families"
        for fid, fname in (("F0", "staged washing"), ("F1", "mechanical / physical"),
                           ("F2", "thermal"), ("F3", "chemical"), ("F4", "biological"),
                           ("F5", "material incorporation"), ("F6", "product routes")):
            cm.setdefault(fid, (fname, "method family \u2014 what physically happens to the butt; the glossary's family table holds the one-line definitions and the method anchors.", gloss_fam))
        self.codemap = cm

    def resolve(self, href, src_rel):
        if re.match(r"^(https?:|mailto:|#)", href):
            return None
        # session 26: split the #fragment so sibling built-page links with
        # anchors ('ranking.html#test-first-for-the-team') resolve as pages
        path, frag = href, ""
        if "#" in href:
            path, frag = href.split("#", 1)
            frag = "#" + frag
        if path.startswith("/"):
            rel = posixpath.normpath(path[1:])
        else:
            rel = posixpath.normpath(posixpath.join(posixpath.dirname(src_rel), path))
        if rel.startswith(".."):
            return None
        if self.has(rel):
            page = self.pages.get(rel)
            if page:
                return ("page", page + frag)
            return ("url", ARCHIVE_RAW + rel + frag)
        if rel.endswith(".html"):
            page = self.page_by_html(rel)
            if page:
                return ("page", page + frag)
        ext = posixpath.splitext(rel)[1].lower()
        if ext == ".md":
            return ("url", ARCHIVE_RAW + rel + frag)
        if ext:
            return ("url", ARCHIVE_BLOB + rel + frag)
        return ("url", ARCHIVE_TREE + rel + frag)

    def rewrite_links(self, html, src_rel, from_doc):
        def sub(m):
            attrs, href = m.group(1), m.group(2)
            r = self.resolve(href, src_rel)
            if r is None:
                # session 28 fix: markdown already escaped the rendered href once
                # (& -> &amp;); esc() here produced &amp;amp; and corrupted every
                # external query URL (the research transcripts' archive.org CDX
                # links). Pass the rendered href through byte-identical.
                return m.group(0)
            elif r[0] == "page":
                href2 = url_for(from_doc, r[1])
            else:
                href2 = r[1]
            return f'<a{attrs}href="{esc(href2)}"'
        html = re.sub(r'<a([^>]*)href="([^"]+)"', sub, html)

        # a reproduced source figure (a raster under figures/source/, shipped to
        # assets/source/<material>/) is written docs-relative in the markdown and
        # has to be relative to the page that shows it (session 42)
        def sub_img(m):
            attrs, src = m.group(1), m.group(2)
            if re.match(r"^(?:[a-z][a-z0-9+.-]*:|/|#)", src):
                return m.group(0)
            return f'<img{attrs}src="{esc(posixpath.relpath(src, posixpath.dirname(from_doc)))}"'
        return re.sub(r'<img([^>]*?)src="([^"]+)"', sub_img, html)


def article(out_rel, mat, src_rel, title=None, kicker=None, pager=None, sub=None, kind="explanation"):
    body_md = read(os.path.join((mat.abs if mat else DOCS_SRC), src_rel.replace("/", os.sep)))
    meta = {}
    if mat:
        meta, body_md = parse_meta_block(body_md)
    doc_sub = None
    norm = lambda s: re.sub(r"\s+", " ", s).strip().lower()
    m_h1 = re.match(r"^# (.+?)\s*\n+", body_md)
    emb_h1 = m_h1.group(1).strip() if m_h1 else None
    if m_h1:
        body_md = body_md[m_h1.end():]
    title = title or (emb_h1 or posixpath.basename(src_rel))
    if mat is None and emb_h1 is not None:
        # root pages have no meta block to consume the leading H1; drop it so
        # the template's h1 block doesn't render the title twice
        pass  # already consumed above
    if mat is not None and emb_h1 is not None:
        # material pages: the template renders the chrome h1; if the document's
        # own H1 says something different, keep it as a muted subtitle
        if norm(emb_h1) != norm(title):
            doc_sub = emb_h1
    elif mat is not None and emb_h1 is None and str(title).endswith(".md"):
        # filename-titled page (e.g. arena transcripts that open with a chat
        # marker line) whose real document H1 sits within the first few lines:
        # consume it so the title never renders twice, keep it as a subtitle
        lines = body_md.split("\n")
        idx = next((i for i, ln in enumerate(lines[:6]) if ln.startswith("# ")), None)
        if idx is not None:
            emb2 = lines[idx][2:].strip()
            lines[idx] = None
            body_md = "\n".join(l for l in lines if l is not None)
            if norm(emb2) != norm(title):
                doc_sub = emb2
    body_html, toks = render_md(strip_angle_links(body_md))
    if mat:
        body_html = mat.rewrite_links(body_html, src_rel, out_rel)
        body_html = cite_superscripts(body_html, citation_map(body_md, meta.get("sources") or [], mat), mat, out_rel)
    # vocabulary pages define the four labels, so their words stay visible;
    # everywhere else wrap_evidence's dot pass guarantees no bare label word
    vocab_page = src_rel in ("GLOSSARY.md", "charter.md") or mat is None
    body_html = wrap_evidence(body_html, dot_pass=not vocab_page)
    if mat:
        streams = mat.streams.get(src_rel) if src_rel.startswith("inventions/") else None
        body_html = annotate_codes(body_html, mat, out_rel, streams=streams)
        body_html = embed_figures(body_html, mat)
    section_index(out_rel, title, sub, body_html, kind=kind)
    # R2: the file-metadata block moves BELOW the body into a collapsed
    # disclosure (move, not delete — provenance stays reachable). R3: the
    # per-document `status:` is relabelled to the material's one review-status
    # string; the document's own version stays, labelled as the document's.
    meta_html = ""
    if meta:
        disp = {}
        for k, v in meta.items():
            if mat is not None and k == "status":
                # change set D: inventions/proposals read "Proposed", everything
                # else "Reviewed"; session 26: a document may also declare itself
                # proposed explicitly (meta `status: proposed`) — the ICP-MS plan
                # is a desk-authored protocol, not a reviewed artifact
                disp["status"] = (mat.status_proposed
                                  if (src_rel.startswith("inventions/")
                                      or str(v).strip().lower() == "proposed")
                                  else mat.status_reviewed)
                if mat.review_provenance:
                    disp["review provenance"] = mat.review_provenance
            elif mat is not None and k == "version":
                disp["document version"] = v
            else:
                disp[k] = v
        meta_html = ('<details class="metadisc"><summary>Document metadata</summary>'
                     + spec_sheet(disp) + "</details>")
    return out_rel, {"title": title, "doc_sub": doc_sub, "kicker": kicker, "body": body_html,
                     "toc": toc_html(toks), "pager": pager or "", "meta_html": meta_html}


# ---------------------------------------------------------------- figures (change set F)

def embed_figures(html, mat):
    """Replace <!--FIG:name--> placeholders with the inline SVG from the
    material's figures/ folder. Runs AFTER the text transforms (wrap_evidence,
    annotate_codes, cite_superscripts) so the diagram text is never re-glossed
    and the SVG's own labels stay exactly as drawn."""
    if mat is None or "<!--FIG:" not in html:
        return html

    def repl(m):
        p = os.path.join(mat.abs, "figures", m.group(1) + ".svg")
        if not os.path.exists(p):
            return ""
        return ('<figure class="figwrap"><div class="figscroll" tabindex="0" role="region" '
                'aria-label="Process diagram — scroll sideways to read it all">'
                + read(p) + "</div></figure>")

    return re.sub(r"<!--FIG:([a-z0-9\-]+)-->", repl, html)


# ---------------------------------------------------------------- safety banner (R11)

SAFETY_BANNER = (
    '<div class="safetybanner" id="not-a-home-experiment">'
    '<b>Not a home experiment.</b> The steps below describe what a <b>qualified facility</b> does — '
    'with a <b>named human actor</b>, risk assessment and lawful disposal; no home procedure is '
    'described or implied. Product claims stay blocked until the <b>metals gate</b> '
    '(Cd/Pb/As/Hg) passes. {safetyref}</div>')


def add_safety_banner(d):
    """R11 (revised session 38): safety framing must arrive before the procedure -
    and before the diagram that depicts it. Insert the three-line banner at the
    FIRST of {the first figure, the first h2}. On a plan page that lands between
    the lead paragraph and the figure; R11 originally said "after the summary
    card", which on M-08 put the banner after the lead, the full-height figure
    and the summary card - about 3,200 px down the page. The full safety section
    itself stays as-is. Owner arbitration:
    reviews/design-pass-2026-12-04/accepted.md."""
    body = d.get("body", "")
    anchors = [m.start() for m in re.finditer(r"<h2[ >]", body)]
    anchors += [m.start() for m in re.finditer(r'<figure class="figwrap">', body)]
    if not anchors:
        return d
    anchor = None
    for m in re.finditer(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', body):
        if re.search(r"safety", strip_tags(m.group(2)), re.I):
            anchor = m.group(1)
            break
    if anchor:
        safetyref = f'The full safety notes: <a href="#{anchor}">§ safety notes ↓</a>'
    else:
        safetyref = "The full safety notes appear in a section below."
    banner = SAFETY_BANNER.format(safetyref=safetyref)
    cut = min(anchors)
    d["body"] = body[:cut] + banner + body[cut:]
    return d


# ---------------------------------------------------------------- material build

def build_material(mat):
    A = mat.abs
    base = mat.folder
    pages = []

    # ---- page map (register before rendering so links resolve)
    for f in sorted(os.listdir(A)):
        if os.path.isfile(os.path.join(A, f)) and f.endswith(".md") and f not in ("STATE.md", "LOG.md", "README.md", "MIGRATION-NOTE.md"):
            # output names come from the render list below; GLOSSARY renders as
            # glossary.html (lowercase) — keep the page map in step so codemap
            # family links and [glossary](GLOSSARY.md) links resolve
            out_name = "glossary.html" if f == "GLOSSARY.md" else f[:-3] + ".html"
            mat.pages[f] = f"{base}/{out_name}"
    for d, outd in (("methods", "methods"), ("inventions", "inventions"), ("reports/final", "reports"), ("sources", "sources"), ("registry", "registry")):
        dp = os.path.join(A, d.replace("/", os.sep))
        if not os.path.isdir(dp):
            continue
        for f in sorted(os.listdir(dp)):
            rel = f"{d}/{f}"
            if f.endswith(".md") and f != "_cards.md" and f != "README.md":
                mat.pages[rel] = f"{base}/{outd}/{f[:-3]}.html"
            if f == "_cards.md":
                mat.pages[rel] = f"{base}/methods/cards.html"
    rp = os.path.join(A, "methods", "research")
    if os.path.isdir(rp):
        for root, dirs, files in os.walk(rp):
            dirs.sort()  # deterministic traversal across filesystems/CI runners
            for f in sorted(files):
                rel = os.path.relpath(os.path.join(root, f), A).replace(os.sep, "/")
                if f.endswith(".md"):
                    mat.pages[rel] = f"{base}/{rel[:-3]}.html"
                elif f.endswith(".csv"):
                    mat.pages[rel] = f"{base}/{rel[:-4]}.html"
    if os.path.isdir(os.path.join(A, "sources")):
        for root, dirs, files in os.walk(os.path.join(A, "sources")):
            dirs.sort()  # deterministic traversal across filesystems/CI runners
            for f in sorted(files):
                rel = os.path.relpath(os.path.join(root, f), A).replace(os.sep, "/")
                if f == "SOURCE.md":
                    sid = posixpath.dirname(rel).split("/")[1]
                    mat.pages[rel] = f"{base}/sources/{sid}.html"
                if f == "INDEX.md":
                    mat.pages["sources/INDEX.md"] = f"{base}/sources/index.html"
                if f == "README.md" and rel.count("/") == 1:
                    mat.pages[rel] = f"{base}/sources/readme.html"
    if mat.has("MIGRATION-NOTE.md"):
        mat.pages["MIGRATION-NOTE.md"] = f"{base}/migration-note.html"

    mat.build_codemap()

    # ---- data
    counts = {}
    mdir = os.path.join(A, "methods")
    counts["methods"] = len([f for f in os.listdir(mdir) if re.match(r"M-\d", f)]) if os.path.isdir(mdir) else 0
    idir = os.path.join(A, "inventions")
    counts["inventions"] = len([f for f in os.listdir(idir) if f.startswith("INV-")]) if os.path.isdir(idir) else 0
    sdir = os.path.join(A, "sources")
    idx_ids = []
    if mat.has("sources/INDEX.md"):
        idx_ids = re.findall(r"^\| `([^`]+)`", read(os.path.join(A, "sources", "INDEX.md")), re.M)
    counts["sources"] = len(idx_ids) if idx_ids else (len([d for d in os.listdir(sdir) if os.path.isdir(os.path.join(sdir, d))]) if os.path.isdir(sdir) else 0)
    cards_meta = parse_meta_block(read(os.path.join(mdir, "_cards.md")))[0] if os.path.exists(os.path.join(mdir, "_cards.md")) else {}
    counts["cards"] = cards_meta.get("count", "")
    reg_entries = []
    if yaml and mat.has("registry/methods.yaml"):
        try:
            reg_entries = (yaml.safe_load(read(os.path.join(A, "registry", "methods.yaml"))) or {}).get("entries", [])
        except Exception:
            reg_entries = []
    counts["registry"] = len(reg_entries)
    mat.counts = dict(counts)

    ranking_md = read(os.path.join(A, "ranking.md")) if mat.has("ranking.md") else ""
    tableA = []
    if ranking_md:
        rows = md_table_rows(section(ranking_md, "Table A"))[1:]
        for r in rows:
            if len(r) >= 10:
                tableA.append({"rank": r[0], "name": r[1], "total": r[8], "note": r[9]})
    test_first = []
    if ranking_md:
        for line in section(ranking_md, "Test first").splitlines():
            m = re.match(r"^\s*(\d+)\.\s+(.+)$", line)
            if m:
                test_first.append(m.group(2))

    state_md = read(os.path.join(A, "STATE.md")) if mat.has("STATE.md") else ""
    inflight = ""
    hdr = {}
    if state_md:
        m = re.search(r"^## In flight right now\n(.+?)(?=\n## |\Z)", state_md, re.S)
        if m:
            inflight = m.group(1).strip().splitlines()[0]
        m = re.search(r"^Updated: (.+?) \| Phase: (.+?) \| Version: (.+?)$", state_md, re.M)
        if m:
            hdr = {"updated": m.group(1), "phase": m.group(2), "version": m.group(3)}
    version = mat.cfg.get("version") or hdr.get("version", "")

    # reader-relevant "last reviewed" date (the date part of STATE's header,
    # without the session bookkeeping) — R2
    last_reviewed = str(hdr.get("updated", "")).split("(")[0].strip() or "not recorded"

    # ================= dashboard =================
    stop = mat.cfg.get("stop_conditions") or []
    banner = f'<div class="gate"><b>Stop-condition</b> {esc(str(stop[0]))}</div>' if stop else ""

    # session 28: the journey cards and the collapsed "Browse every section"
    # block are retired — the numbered reading path below (and the sidebar, and
    # the prev/next pager) now carry all of it in one order.

    stat = ('<section class="shelfrow"><h2>What is on the shelf</h2><div class="stats">' +
            f'<div class="stat"><b>{counts["sources"]}</b><span>sources</span></div>'
            f'<div class="stat"><b>{counts["registry"]}</b><span>registry entries</span></div>'
            f'<div class="stat"><b>{counts["methods"]}</b><span>action plans</span></div>'
            f'<div class="stat"><b>{counts["inventions"]}</b><span>{"invention" if counts["inventions"] == 1 else "inventions"}</span></div>'
            f'<div class="stat"><b>{counts["cards"]}</b><span>summary cards</span></div></div></section>')

    # session 38: each snapshot row links to its own route page, not the index.
    # The map is derived from the page map, so it cannot drift from the method
    # cards (both read the same source of truth).
    route_href = {}
    for _doc, _out in mat.pages.items():
        _m = re.match(r"methods/(M-\d+)", _doc) or re.match(r"inventions/(INV-\d+)", _doc)
        if _m:
            route_href[_m.group(1)] = url_for(base + "/index.html", _out)

    snap = ""
    if tableA:
        def snap_row(t):
            name = inline_md(t["name"])
            href = route_href.get(str(t["name"]).split(" ")[0])
            cell = f'<a href="{href}">{name}</a>' if href else f'<a href="methods/index.html">{name}</a>'
            return (f'<tr><td class="rk">{esc(t["rank"])}</td><td>{cell}</td>'
                    f'<td class="tot">{esc(t["total"])}</td>'
                    f'<td class="note">{inline_md(t["note"][:150])}</td></tr>')
        rows = "".join(snap_row(t) for t in tableA[:3])
        snap = (f'<section class="panel"><h2>Ranking snapshot</h2><table class="tbl"><thead><tr><th>#</th><th>Route</th><th>Total</th><th>Why</th></tr></thead>'
                f'<tbody>{rows}</tbody></table><p class="more"><a href="ranking.html">Full six-factor table, all 36 items, rubrics and the test-first list →</a></p></section>')

    tprev = ""
    if test_first:
        items = "".join(f"<li>{inline_md(t[:220])}</li>" for t in test_first[:3])
        tprev = f'<section class="panel"><h2>Test first</h2><ol>{items}</ol><p class="more"><a href="ranking.html">The complete ordered test list →</a></p></section>'

    phases = ["0 Setup", "1 Sources", "2 Registry", "3 Plans", "4 Invention", "5 Ranking", "6 Site", "7 Review"]
    phase_no = 7 if (tableA and counts["methods"]) else 6
    pstrip = '<ol class="phases">' + "".join(f'<li class="{"done" if i < phase_no else ("now" if i == phase_no else "")}">{p}</li>' for i, p in enumerate(phases)) + "</ol>"

    mig = ""
    if mat.has("MIGRATION-NOTE.md"):
        mig = '<p class="more"><a href="migration-note.html">Migration note — what moved here, what stayed in the butt-lab archive →</a></p>'

    # R2: priority-method slugs render as their real names, linked
    prio = mat.cfg.get("priority_methods") or []
    if prio:
        named = []
        for p in prio:
            slug = str(p)
            page = mat.pages.get(f"methods/{slug}.md")
            name = slug
            mp = os.path.join(A, "methods", slug + ".md")
            if os.path.exists(mp):
                meta_m, _ = parse_meta_block(read(mp))
                mid = str(meta_m.get("id") or slug[:4])
                nm = str(meta_m.get("name") or "")
                name = f"{mid} — {nm}" if nm else slug
            href = url_for(base + "/index.html", page) if page else None
            named.append(f'<a href="{href}"><code>{esc(name)}</code></a>' if href else f"<code>{esc(name)}</code>")
        prio_html = '<p class="prio"><b>Priority methods:</b> ' + ", ".join(named) + "</p>"
    else:
        prio_html = ""

    # R13: two audience routes above "Start here", 5 links each with a payoff
    # session 28: one numbered reading path replaces the two audience-split
    # route cards (owner decision). The path stops link onward; each carries
    # its one-line plain description.
    _path_ok = {
        "index.html": True,
        "problem.html": mat.has("problem.md"),
        "health.html": mat.has("health.md"),
        "metals-gate.html": mat.has("metals-gate.md"),
        "icp-ms-plan.html": mat.has("icp-ms-plan.md"),
        "ranking.html": bool(ranking_md),
        "methods/index.html": os.path.isdir(os.path.join(A, "methods")),
        "inventions/INV-01-split-loop-refinery.html": bool(mat.pages.get("inventions/INV-01-split-loop-refinery.md")),
        "reports/index.html": os.path.isdir(os.path.join(A, "reports", "final")),
        "glossary.html": mat.has("GLOSSARY.md"),
    }
    stops = [(u, t, d) for (u, t, d) in READING_PATH if _path_ok.get(u)]
    lis = ""
    for i, (u, t, d) in enumerate(stops, 1):
        if u == "index.html":
            # Session 30: the dashboard's own stop is NOT a link — a "Start here"
            # anchor to the page it sits on read as a bug (owner report). The
            # you-are-here chip carries the state instead.
            lis += (f'<li class="here"><span class="pnum">{i}</span>'
                    f'<span class="pname">{esc(t)}</span><span class="yuh">you are here</span>'
                    f'<span class="pdesc"> — {esc(d)}</span></li>')
        else:
            lis += (f'<li><span class="pnum">{i}</span><a href="{u}">{esc(t)}</a>'
                    f'<span class="pdesc"> — {esc(d)}</span></li>')
    routes = ""
    if len(stops) > 2:
        routes = ('<section class="panel" id="reading-path"><h2>Where should I start?</h2>'
                  + f'<ol class="path">{lis}</ol>'
                  + '<p class="payoff">You\'ll finish knowing what a butt contains, why every '
                  'easy-sounding route stops at the metals gate, what the invented route would '
                  'measure, and where the desk study\'s evidence stops. The previous/next trail '
                  'at the foot of each page follows this same order.</p></section>')

    # session 38 (owner decision, reviews/design-pass-2026-12-04/accepted.md):
    # the four-parts diagram used to sit between the reading path and the shelf
    # stats, which pushed the ranking snapshot and the test-first list about
    # 3.3k px down the page. It now closes the dashboard, after the decision
    # content (snapshot, test-first), so a reader meets the top three routes
    # before the tallest figure on the site.
    fig1 = ""
    _f1 = os.path.join(A, "figures", "one-butt-four-parts.svg")
    if os.path.exists(_f1):
        fig1 = ('<figure class="figwrap"><div class="figscroll" tabindex="0" role="region" '
                    'aria-label="Process diagram — scroll sideways to read it all">'
                    + read(_f1) + "</div></figure>")

    # R2: reader-relevant status strip first; the project-process record
    # (version/phase/updated tiles, inflight text, phase strip, migration
    # note) moves into a collapsed disclosure BELOW the summary content.
    dash_body = f"""{banner}
<div class="readstatus"><span><b>Last reviewed</b> {esc(last_reviewed)}</span><span><b>Status</b> {esc(mat.status_reviewed)}</span></div>
{routes}
{snap}
{tprev}
{stat}
{fig1}
<details class="metadisc dashdisc"><summary>Project record &amp; document metadata</summary>
<div class="idcard">
  <div class="idrow"><span>Site version</span><b>{esc(str(version))}</b></div>
  <div class="idrow"><span>Phase</span><b>{esc(str(hdr.get('phase', '')))}</b></div>
  <div class="idrow"><span>Updated</span><b>{esc(str(hdr.get('updated', '')))}</b></div>
  <div class="idrow"><span>Status</span><b>{esc(str(mat.cfg.get('status', 'active')))}</b></div>
  <div class="idrow"><span>Review provenance</span><b>{esc(mat.review_provenance)}</b></div>
</div>
{prio_html}
<section class="panel"><h2>Where the project stands</h2><p>{esc(inflight)}</p>{pstrip}</section>
{mig}
</details>"""
    dash_body = wrap_evidence(dash_body)
    section_index(f"{base}/index.html", f"{mat.name} — material dashboard", "", dash_body)
    pages.append((f"{base}/index.html", {"title": f"{mat.name} — material dashboard", "kicker": "Material", "body": dash_body}))

    # ================= ranking =================
    if ranking_md:
        pages.append(article(f"{base}/ranking.html", mat, "ranking.md",
                             title="Ranking — six factors, 36 items", kicker="The verdict", sub="ranking",
                             pager=reader_pager(f"{base}/ranking.html", "ranking.html")))

    # ================= registry =================
    if reg_entries:
        cards = []
        yhref = ("https://github.com/abdo2048/recycling-empire/blob/main/" + base + "/registry/methods.yaml") \
            if mat.has("registry/methods.yaml") else (ARCHIVE_RAW + "registry/methods.yaml")
        for e in reg_entries:
            rows = []
            for k in ("source_type", "assignee", "mechanism_class", "disclosed", "equipment", "outputs", "gaps", "legal_status", "citations"):
                v = e.get(k)
                if not v:
                    continue
                if isinstance(v, list):
                    v = "; ".join(str(x) for x in v)
                rows.append(f'<div class="spec"><span>{esc(k.replace("_", " "))}</span><b>{esc(str(v))}</b></div>')
            pat = e.get("patents")
            pat_html = '<div class="pats">' + "".join(f"<code>{esc(str(x))}</code>" for x in pat) + "</div>" if pat else ""
            cards.append(f'<article class="regcard"><header><h3><code>{esc(str(e.get("id","")))}</code> {esc(str(e.get("name","")))}</h3>{badge(e.get("status"))}</header>{pat_html}<div class="specsheet">{"".join(rows)}</div></article>')
        pages.append((f"{base}/registry.html", {"title": "Method registry", "kicker": "Reference", "body":
            f'<p class="lede">{len(reg_entries)} registered methods — one append-only entry per known method (patented, published, hypothesized, failed). Canonical machine-readable file: <a href="{yhref}">registry/methods.yaml</a>.</p>' + "".join(cards)}))

    # ================= methods =================
    mfiles = sorted([f for f in os.listdir(mdir) if re.match(r"M-\d.*\.md$", f)]) if os.path.isdir(mdir) else []
    mets = []
    for f in mfiles:
        meta, _ = parse_meta_block(read(os.path.join(mdir, f)))
        mets.append({"f": f, "id": meta.get("id", f[:-3]), "name": meta.get("name", ""),
                     "family": meta.get("family", ""), "status": meta.get("status", ""),
                     "version": meta.get("version", ""), "page": mat.pages["methods/" + f]})
    if mets:
        cards = []
        for m in mets:
            rank = next((t["rank"] for t in tableA if str(t["name"]).startswith(str(m["id"]))), "")
            rk = f'<span class="rank">#{esc(rank)}</span>' if rank else ""
            cards.append(f'<a class="mcard" href="{url_for(base + "/methods/index.html", m["page"])}">{rk}<header><h3><code>{esc(str(m["id"]))}</code> {esc(str(m["name"]))}</h3>{badge(m["status"])}</header><span class="mfam">{esc(str(m["family"]))} · {esc(str(m["version"]))}</span></a>')
        cardspage = mat.pages.get("methods/_cards.md", f"{base}/methods/cards.html")
        pages.append((f"{base}/methods/index.html", {"title": "Action plans", "kicker": "Reference", "body":
            f'<p class="lede">{len(mets)} priority methods with full action plans; everything else is a summary card in <a href="{url_for(base + "/methods/index.html", cardspage)}">_cards.md</a>. Registry order below; the ranking says which to test first.</p>' + "".join(cards)
            + reader_pager(f"{base}/methods/index.html", "methods/index.html")}))
        for i, m in enumerate(mets):
            prev = (mets[i - 1]["id"], url_for(m["page"], mets[i - 1]["page"])) if i else None
            nxt = (mets[i + 1]["id"], url_for(m["page"], mets[i + 1]["page"])) if i < len(mets) - 1 else None
            pg, d = article(m["page"], mat, "methods/" + m["f"], title=f'{m["id"]} — {m["name"]}',
                            kicker="Action plan", pager=pager_html(prev, nxt), sub="methods")
            d = add_safety_banner(d)  # R11: safety framing before the procedure
            pages.append((pg, d))
        pages.append(article(cardspage, mat, "methods/_cards.md", title="Registry summary cards", kicker="Reference", sub="methods"))

    # ================= inventions =================
    idir = os.path.join(A, "inventions")
    if os.path.isdir(idir):
        invs = sorted([f for f in os.listdir(idir) if f.endswith(".md") and f != "TEMPLATE.md"])
        cards = []
        for f in invs:
            meta, _ = parse_meta_block(read(os.path.join(idir, f)))
            t = h1_of(read(os.path.join(idir, f)), f[:-3])
            href = url_for(base + "/inventions/index.html", mat.pages["inventions/" + f])
            hero = ' <span class="badge b-green">the invention</span>' if f.startswith("INV-") else ""
            cards.append(f'<a class="mcard" href="{href}"><header><h3>{esc(t)}</h3>{badge(meta.get("status"))}{hero}</header></a>')
        pages.append((f"{base}/inventions/index.html", {"title": "Inventions", "kicker": "Reference", "body":
            '<p class="lede">The AI\'s own method designs — built from the gathered knowledge, every assumption labeled, falsifiers attached. An invention is not a claim of novelty or patentability.</p>' + "".join(cards)}))
        for f in invs:
            t = h1_of(read(os.path.join(idir, f)), f[:-3])
            inv_pg = reader_pager(mat.pages["inventions/" + f], "inventions/INV-01-split-loop-refinery.html") \
                if f == "INV-01-split-loop-refinery.md" else ""
            pg, d = article(mat.pages["inventions/" + f], mat, "inventions/" + f, title=t, kicker="Invention",
                            sub="inventions", pager=inv_pg)
            if f.startswith("INV-"):
                d = add_safety_banner(d)  # R11: same banner as the action plans
            pages.append((pg, d))

    # ================= reports =================
    rf = os.path.join(A, "reports", "final")
    if os.path.isdir(rf):
        reps = sorted(f for f in os.listdir(rf) if f.endswith(".md"))
        cards = "".join(f'<a class="mcard" href="{url_for(base + "/reports/index.html", mat.pages["reports/final/" + f])}"><header><h3>{esc(h1_of(read(os.path.join(rf, f)), f))}</h3></header></a>' for f in reps)
        pages.append((f"{base}/reports/index.html", {"title": "Final reports", "kicker": "Desk synthesis", "body":
            '<p class="lede">The batch-01 desk synthesis and its validation record — the evidence boundary in full prose.</p>' + cards
            + reader_pager(f"{base}/reports/index.html", "reports/index.html")}))
        for f in reps:
            t = h1_of(read(os.path.join(rf, f)), f)
            pages.append(article(mat.pages["reports/final/" + f], mat, "reports/final/" + f, title=t, kicker="Report", sub="reports"))

    # ================= research shelf =================
    rp = os.path.join(A, "methods", "research")
    if os.path.isdir(rp):
        entries = []
        for root, dirs, files in os.walk(rp):
            dirs.sort()  # deterministic traversal across filesystems/CI runners
            for f in sorted(files):
                rel = os.path.relpath(os.path.join(root, f), A).replace(os.sep, "/")
                if not f.endswith((".md", ".csv")):
                    continue
                page = mat.pages[rel]
                t = h1_of(read(os.path.join(root, f)), f) if f.endswith(".md") else f[:-4] + " (data table)"
                kind = "Findings" if "FINDINGS" in f else ("Transcript" if "transcripts/" in rel else ("Data" if f.endswith(".csv") else "Note"))
                entries.append((rel, t, kind, page))
        cards = "".join(f'<a class="mcard" href="{url_for(base + "/research/index.html", pg)}"><header><h3>{esc(t)}</h3><span class="mfam">{k}</span></header></a>' for _, t, k, pg in entries)
        pages.append((f"{base}/research/index.html", {"title": "Research shelf", "kicker": "Arena + data", "body":
            '<p class="lede">Multi-agent arena research on the remaining wishes (mass figures, trade-secret search): findings, transcripts and data tables. Raw fetch artifacts (attempts/, cdx/) stay in the butt-lab archive.</p>' + cards}))
        for rel, t, kind, pg in entries:
            if rel.endswith(".csv"):
                lines = [line.split(",") for line in read(os.path.join(A, rel.replace("/", os.sep))).strip().splitlines()]
                head, rows = lines[0], lines[1:]
                trs = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in rows)
                body = ('<div class="tblwrap"><table class="tbl"><thead><tr>'
                        + "".join(f"<th>{esc(c)}</th>" for c in head)
                        + f"</tr></thead><tbody>{trs}</tbody></table></div>")
                SEARCH.append({"u": pg, "t": t, "s": "research", "k": "data", "x": strip_tags(body)[:800]})
                pages.append((pg, {"title": t, "kicker": "Research data", "body": body}))
            else:
                pages.append(article(pg, mat, rel, kicker=kind, sub="research"))

    # ================= sources =================
    if os.path.isdir(sdir):
        idx_rows = {}
        if mat.has("sources/INDEX.md"):
            for r in md_table_rows(read(os.path.join(A, "sources", "INDEX.md")))[1:]:
                if len(r) < 4:
                    continue
                idm = re.match(r"`([^`]+)`", r[0])
                if not idm:
                    continue
                om = re.search(r"\[\s*([\d.]+\s*[KMG]B)\s*\]", r[1])
                idx_rows[idm.group(1)] = {"fig": r[3].strip(), "size": om.group(1) if om else "", "text": r[2].strip() != "—"}
        srows = []
        local_dirs = [d for d in os.listdir(sdir) if os.path.isdir(os.path.join(sdir, d))]
        for sid in sorted(set(list(idx_rows.keys()) + local_dirs)):
            info = idx_rows.get(sid, {})
            title, stype = sid, ""
            smd = os.path.join(sdir, sid, "SOURCE.md")
            has_src = os.path.exists(smd)
            if has_src:
                txt = read(smd)
                m = re.search(r"^## Exact title\s*\n(.+?)$", txt, re.M)
                if m:
                    title = m.group(1).strip()
                m = re.search(r"^## Type\s*\n(.+?)$", txt, re.M)
                if m:
                    stype = m.group(1).strip()[:60]
            srows.append({"id": sid, "title": title, "type": stype, "fig": info.get("fig", ""),
                          "size": info.get("size", ""), "text": info.get("text", False), "src": has_src})
        trs = ""
        for r in srows:
            sid = r["id"]
            det = mat.pages.get(f"sources/{sid}/SOURCE.md")
            if det:
                idcell = f'<a href="{url_for(base + "/sources/index.html", det)}">{esc(sid)}</a>'
                meta_cell = '<span class="badge b-green">metadata</span>'
            else:
                idcell = f'<a href="{ARCHIVE_TREE}sources/{sid}/" rel="noopener">{esc(sid)} ↗</a>'
                meta_cell = '<span class="badge b-slate">index only</span>'
            trs += (f'<tr><td>{idcell}</td><td>{esc(r["title"][:90])}</td><td>{meta_cell}</td>'
                    f'<td class="num">{esc(r["fig"] or "—")}</td><td class="num">{esc(r["size"] or "—")}</td>'
                    f'<td>{("yes" if r["text"] else "—")}</td></tr>')
        srcs_grid = (f'<p class="lede">{len(srows)} documents, one folder each. Heavy originals and the AI-readable text.md conversions '
                     f'live in the frozen <a href="{ARCHIVE_TREE}sources/" rel="noopener">butt-lab archive ↗</a>. '
                     f'Rows with a metadata page link to it; the rest link straight to their archive folder. '
                     f'Filter below, or scroll the canonical <code>sources/INDEX.md</code> table.</p>'
                     f'<input id="srcfilter" type="search" placeholder="Filter sources…" autocomplete="off">'
                     f'<div class="tblwrap"><table class="tbl" id="srctable"><thead><tr><th>Source</th><th>Title</th><th>Metadata</th><th>Figs</th><th>Size</th><th>AI text</th></tr></thead><tbody>{trs}</tbody></table></div>')
        idx_out = f"{base}/sources/index.html"
        idx_out, idx_out_d = article(idx_out, mat, "sources/INDEX.md", title="Sources — the document shelf", kicker="Reference", sub="sources", kind="source")
        idx_out_d["body"] = srcs_grid + '<section class="panel"><h2>Canonical index (sources/INDEX.md)</h2>' + idx_out_d["body"] + "</section>"
        pages.append((idx_out, idx_out_d))
        if mat.has("sources/README.md"):
            pages.append(article(f"{base}/sources/readme.html", mat, "sources/README.md",
                                 title="The two-reader rule (sources/README.md)", kicker="How the shelf works", sub="sources", kind="source"))
        for r in srows:
            sid = r["id"]
            det = mat.pages.get(f"sources/{sid}/SOURCE.md")
            orig = f"{ARCHIVE_TREE}sources/{sid}/"
            if det:
                d = article(det, mat, f"sources/{sid}/SOURCE.md", title=None, kicker="Source", sub="sources", kind="source")[1]
                # session 28: the text.md chip only renders when the conversion
                # actually exists in the archive (TEXT_MD_MISSING census).
                text_link = (f' · <a href="{ARCHIVE_RAW}sources/{sid}/text.md" rel="noopener">text.md ↗</a>'
                             if sid not in TEXT_MD_MISSING else "")
                note = (f'<div class="callout">Full document in the butt-lab archive: '
                        f'<a href="{orig}" rel="noopener">sources/{esc(sid)}/ ↗</a>{text_link}</div>')
                d["body"] = note + d["body"]
                pages.append((det, d))

    # ================= charter / glossary / problem / health / state / log / migration =================
    for rel, out, t, k in [("charter.md", "charter.html", "Research charter", "Rules"),
                           ("GLOSSARY.md", "glossary.html", "Glossary", "Vocabulary"),
                           ("problem.md", "problem.html", "The problem in five paragraphs", "The subject"),
                           ("metals-gate.md", "metals-gate.html", "The metals gate", "The gate"),
                           ("icp-ms-plan.md", "icp-ms-plan.html", "The ICP-MS plan", "The measurement plan"),
                           ("health.md", "health.html", "Health and exposure — what is known, what is not", "Health & exposure"),
                           ("MIGRATION-NOTE.md", "migration-note.html", "Migration note", "History")]:
        if mat.has(rel):
            pages.append(article(f"{base}/{out}", mat, rel, title=t, kicker=k,
                                 pager=reader_pager(f"{base}/{out}", out)))
    if state_md:
        state_sub = None
        m1 = re.match(r"^# (.+?)\s*\n+", state_md)
        if m1:
            emb = m1.group(1).strip()
            state_md = state_md[m1.end():]
            if not emb.lower().startswith("state.md"):
                state_sub = emb
        html, toks = render_md(strip_angle_links(state_md))
        html = mat.rewrite_links(html, "STATE.md", f"{base}/state.html")
        html = wrap_evidence(html)
        html = annotate_codes(html, mat, f"{base}/state.html")
        section_index(f"{base}/state.html", "STATE.md — resume file", "", html)
        pages.append((f"{base}/state.html", {"title": "STATE.md", "doc_sub": state_sub, "kicker": "Resume file", "body": html, "toc": toc_html(toks)}))
    if mat.has("LOG.md"):
        pages.append(article(f"{base}/log.html", mat, "LOG.md", title="LOG.md — session log", kicker="Append-only record"))
    return pages


# ---------------------------------------------------------------- shell

BASE_T = Template("""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$titletag</title>
<meta name="description" content="$metadesc">
<meta property="og:type" content="website">
<meta property="og:title" content="$titletag">
<meta property="og:description" content="$metadesc">
<meta property="og:url" content="$pageurl">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="$titletag">
<meta name="twitter:description" content="$metadesc">
<meta name="doc-root" content="$root">
<link rel="icon" href="${root}assets/icon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="${root}assets/style.css">
</head>
<body data-root="$root">
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <nav class="topnav" aria-label="Primary">
    <a class="brand" href="${root}index.html">Recycling<em>Empire</em></a>
    <a href="${root}index.html#materials">Materials</a>
    <a href="${root}playbook.html">Playbook</a>
    <a href="${root}site-design.html">Site design</a>
    <button id="searchbtn" type="button" aria-label="Search">Search <kbd>Ctrl K</kbd></button>
  </nav>
</header>
$crumbs
<main id="main" class="$maincls">
$sidebar
<article class="content">
  $h1block
  $docsub
  $body
  $meta_html
  $pager
</article>
$toc
</main>
<footer>
  <div class="legend">
    <span class="tag tag-source_supported" tabindex="0" data-tip="source supported — stated by a cited primary source (URL/section, units, mass basis)">source supported</span>
    <span class="tag tag-ai_inference" tabindex="0" data-tip="ai inference — reasoned from sources; the chain is shown and the claim is falsifiable">ai inference</span>
    <span class="tag tag-ai_proposal" tabindex="0" data-tip="ai proposal — invented or estimated by the AI; testable assumption; needs reasoning + falsifier">ai proposal</span>
    <span class="tag tag-parameter_not_located" tabindex="0" data-tip="parameter not located — no number exists at the required basis; what to measure is stated instead">parameter not located</span>
  </div>
  <p>Desk research only — no physical trials, no clean/safe/validated claims. Stop-conditions bind all product-facing work. Built by the <a href="${root}playbook.html">Recycling Empire playbook</a>; markdown is the source of truth.</p>
  <p class="footnav"><a href="${root}index.html#materials">Materials</a> · <a href="${root}playbook.html">Playbook</a> · <a href="${root}site-design.html">Site design</a></p>
  <p><a href="https://github.com/abdo2048/recycling-empire" rel="noopener">GitHub</a> · <a href="https://github.com/abdo2048/butt-lab" rel="noopener">butt-lab archive</a> · <a href="${root}site-design.html">Design</a></p>
</footer>
<div class="soverlay" id="soverlay" hidden>
  <div class="sbox">
    <input id="sinput" type="search" placeholder="Search the knowledge base…" autocomplete="off">
    <div id="sresults" class="sresults"></div>
    <p class="shint">Esc to close · results come from the built index</p>
  </div>
</div>
<script src="${root}assets/site.js" defer></script>
</body>
</html>
""")

# R9: the sidebar splits into a reader path (first) and project internals —
# on mobile this collapses behind a "Sections" control (site.js + CSS).
# Session 28: ONE reading path — the single source of truth for the sidebar,
# the dashboard's "Where should I start?" list and the prev/next pager
# (owner decision: no audience split; one path, plain language, docs-style
# previous/next). Order = how a curious reader should walk the material.
READING_PATH = [
    ("index.html", "Start here",
     "What this project is, and how to read it."),
    ("problem.html", "The problem in five paragraphs",
     "What a cigarette butt is made of, and why the scale matters."),
    ("health.html", "Health & exposure",
     "What the smoke residues mean for people — and what nobody has measured."),
    ("metals-gate.html", "The metals gate",
     "Why every recycling route stops at the same wall."),
    ("icp-ms-plan.html", "The ICP-MS plan",
     "The one measurement that would lift the gate."),
    ("ranking.html", "Ranking — the verdict",
     "All 36 items scored with their reasons; opens with the test-first list."),
    ("methods/index.html", "The eight action plans",
     "Executable protocols, every estimate labeled — the fired-clay brick route is the only one with a published metals result."),
    ("inventions/INV-01-split-loop-refinery.html", "The invented route",
     "Assembled from the site's best parts to weigh every stream — nothing in it has been run."),
    ("reports/index.html", "Final reports",
     "What the desk study established, and where its evidence stops."),
    ("glossary.html", "Glossary",
     "Every hard word, plainly defined. A reference stop."),
]
READER_SECTIONS = [(u, t) for u, t, _ in READING_PATH]
PATH_POS = {u: i for i, (u, t, d) in enumerate(READING_PATH, 1)}
INTERNALS_SECTIONS = [("methods/cards.html", "Summary cards"), ("registry.html", "Registry"),
                      ("inventions/index.html", "Inventions"), ("sources/index.html", "Sources"),
                      ("research/index.html", "Research shelf"), ("charter.html", "Charter"),
                      ("state.html", "State"), ("log.html", "Log"),
                      ("migration-note.html", "Migration note")]


LABEL_DEFS = {
    "source_supported": "source supported — stated by a cited primary source (URL/section, units, mass basis)",
    "ai_inference": "ai inference — reasoned from sources; the chain is shown and the claim is falsifiable",
    "ai_proposal": "ai proposal — invented or estimated by the AI; testable assumption; needs reasoning + falsifier",
    "parameter_not_located": "parameter not located — no number exists at the required basis; what to measure is stated instead",
}


def label_defs(body):
    """Give every evidence highlight a screen-reader definition. The bare word
    on screen is hidden by CSS; without aria-describedby a screen reader gets
    the label name but never its meaning."""
    used = [k for k in LABEL_DEFS if ("hl-" + k) in body or ("tag-" + k) in body]
    if not used:
        return body
    for k in used:
        def fix(m, _k=k):
            if "aria-describedby" in m.group(2):
                return m.group(0)
            return "<" + m.group(1) + m.group(2) + ' aria-describedby="evdef-' + _k + '">'
        pat = re.compile(r'<(span|sup|a)\b([^>]*\bclass="[^"]*\b(?:hl|tag)-' + k + r'\b[^"]*"[^>]*)>', re.S)
        body = pat.sub(fix, body)
    defs = "".join('<span id="evdef-' + k + '">' + esc(LABEL_DEFS[k]) + "</span>" for k in used)
    return body + '<div class="sr">' + defs + "</div>"


# ---------------------------------------------------- chrome self-links (session 40)

CHROME_A_RE = re.compile(r'<a\b([^>]*?)href="([^"]+)"([^>]*)>(.*?)</a>', re.S)


def _href_target(href, docpath):
    """Resolve a chrome href to a docs-relative path, or None when it is not
    resolvable (external, fragment-only, mailto)."""
    if href.startswith(("http", "mailto:", "data:", "#")) or "#" in href:
        return None
    return (href.lstrip("/") if href.startswith("/")
            else posixpath.normpath(posixpath.join(posixpath.dirname(docpath), href)))


def drop_chrome_self_links(html, docpath):
    """Session 40 (session-30 census residue): the site chrome never links to the
    page it is on. The brand, the Playbook/Site design entries and their footer
    twins pointed at themselves on their own page; they now render as a span with
    aria-current="page", exactly like the sidebar's current entry (session 30).
    Only the <header class="top"> and <footer> blocks are touched - the article
    body's own links are the corpus's business."""
    def fix_block(block):
        def repl(m):
            pre, href, post, text = m.group(1), m.group(2), m.group(3), m.group(4)
            # chrome hrefs carry no entities, so no unescape is needed here
            if _href_target(href, docpath) != docpath:
                return m.group(0)
            attrs = pre + post
            cm = re.search(r'class="([^"]*)"', attrs)
            klass = (cm.group(1).strip() + " navself") if cm else "navself"
            attrs = re.sub(r'\s*class="[^"]*"', "", attrs).strip()
            tail = (" " + attrs) if attrs else ""
            return f'<span class="{klass}"{tail} aria-current="page">{text}</span>'
        return CHROME_A_RE.sub(repl, block)

    html = re.sub(r'(<header class="top">)(.*?)(</header>)',
                  lambda m: m.group(1) + fix_block(m.group(2)) + m.group(3), html, flags=re.S)
    html = re.sub(r'(<footer\b[^>]*>)(.*?)(</footer>)',
                  lambda m: m.group(1) + fix_block(m.group(2)) + m.group(3), html, flags=re.S)
    return html


def write_page(docpath, data, mat):
    full = os.path.join(DOCS, docpath.replace("/", os.sep))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    depth = docpath.count("/")
    root = "./" if depth == 0 else "../" * depth
    if docpath == "index.html":
        cb = '<nav class="crumbs" aria-label="Breadcrumb"><ol><li aria-current="page">Recycling Empire</li></ol></nav>'
    else:
        items = [('<a href="' + root + 'index.html">Home</a>', )]
        parts = []
        items = [f'<li><a href="{root}index.html">Home</a></li>']
        if mat:
            items.append(f'<li><a href="{root}index.html#materials">Materials</a></li>')
            if not docpath.endswith("index.html") or docpath.count("/") > 1:
                pass
            items.append(f'<li aria-current="page">{esc(data["title"])}</li>')
        else:
            items.append(f'<li aria-current="page">{esc(data["title"])}</li>')
        cb = '<nav class="crumbs" aria-label="Breadcrumb"><ol>' + "".join(items) + '</ol></nav>'
    all_paths = {p for p, _ in PAGES}
    if mat:
        def nav_links(rel_label_pairs):
            out = []
            for rel, label in rel_label_pairs:
                pg = f"{mat.folder}/{rel}"
                if pg in all_paths:
                    if docpath == pg:
                        # Session 30: the current page is not a link either —
                        # aria-current carries the state, no self-referential anchor.
                        out.append(f'<span class="on" aria-current="page">{label}</span>')
                    else:
                        out.append(f'<a href="{url_for(docpath, pg)}">{label}</a>')
            return out
        nav = ('<p class="sgroup">Reader path</p>' + "".join(nav_links(READER_SECTIONS)) +
               '<p class="sgroup">Project internals</p>' + "".join(nav_links(INTERNALS_SECTIONS)))
        sidebar = (f'<aside class="side" aria-label="Material sections"><h2>{esc(mat.name)}</h2>'
                   f'<details class="secdisc" open><summary>Sections</summary>'
                   f'<nav aria-label="Material sections">{nav}</nav></details></aside>')
    else:
        sidebar = ""
    mat_name = mat and docpath or None
    h1block = ""
    if not data.get("notitle"):
        h1block = (f'<p class="kicker">{esc(data["kicker"])}</p>' if data.get("kicker") else "") + f"<h1>{esc(data['title'])}</h1>"
    # layout variant: 3 columns (side + content + toc rail), 2 columns, or a
    # single centered column — never let the toc rail eat the content width.
    # R8: a page carrying a wide score table drops the toc rail entirely and
    # widens the grid, so the table's NOTE column is never clipped by the rail.
    # R8 (review 2026-12-02): a wide score table no longer changes the page
    # layout. The old behaviour dropped the toc rail and widened the grid, which
    # made ranking.html the only page wider than every other one and cost the
    # longest page its "On this page" rail. The wide table now scrolls inside
    # its own .tblwrap (overflow:auto), so every page keeps one width and its rail.
    has_side = bool(sidebar)
    has_toc = bool(data.get("toc"))
    if has_side and has_toc:
        maincls = ""
    elif has_side:
        maincls = "no-toc"
    elif has_toc:
        maincls = "side-rail"
    else:
        maincls = "single"
    titletag = esc(data["title"])
    if titletag == "Recycling Empire":
        titletag = "Recycling Empire"  # brand alone, never "Recycling Empire — Recycling Empire"
    elif mat is not None and getattr(mat, "name", None):
        # every page names its material: fixes browser history, bookmarks and
        # search results in one change
        titletag = titletag + " — " + esc(mat.name) + " — Recycling Empire"
    else:
        titletag = titletag + " — Recycling Empire"
    _desc_body = re.sub(r'<span class="tag[^"]*tag-embedded[^"]*"[^>]*>.*?</span>', " ",
                       data.get("body", ""), flags=re.S)
    plain = " ".join(strip_tags(_desc_body).split())
    metadesc = esc(plain[:155].rsplit(" ", 1)[0].rstrip(" ,;:.—-") + ("…" if len(plain) > 155 else ""))
    site_url = "https://abdo2048.github.io/recycling-empire/"
    for _m in MATS:
        _u = str(_m.cfg.get("site_url") or "")
        if _u:
            site_url = _u if _u.endswith("/") else _u + "/"
    pageurl = esc(site_url + docpath)
    # reader key: what the colours on this page mean (review 2026-12-02)
    if 'class="hl ' in data.get("body", ""):
        key = (chr(60) + "p class=" + chr(34) + "label-key" + chr(34) + ">" + chr(60) + "b>Reading the highlights:" + chr(60) + "/b> "
               + chr(60) + "span class=" + chr(34) + "lk lk-source_supported" + chr(34) + ">" + chr(60) + "span>green" + chr(60) + "/span> a published source states this · "
               + chr(60) + "span class=" + chr(34) + "lk lk-ai_inference" + chr(34) + ">" + chr(60) + "span>blue" + chr(60) + "/span> the project’s own reasoning · "
               + chr(60) + "span class=" + chr(34) + "lk lk-ai_proposal" + chr(34) + ">" + chr(60) + "span>amber" + chr(60) + "/span> an estimate still to be tested · "
               + chr(60) + "span class=" + chr(34) + "lk lk-parameter_not_located" + chr(34) + ">" + chr(60) + "span>grey" + chr(60) + "/span> nobody has published it. "
               + "A blue dot at the end of a paragraph marks that paragraph as the project’s own reasoning; "
               + "hover any highlight or code for the full definition." + chr(60) + "/p>")
        data["body"] = key + data["body"]
    docsub = ('<p class="doc-sub">' + esc(data["doc_sub"]) + "</p>") if data.get("doc_sub") else ""
    data["body"] = label_defs(data.get("body", ""))
    body = BASE_T.substitute(
        title=esc(data["title"]), titletag=titletag, metadesc=metadesc, pageurl=pageurl,
        docsub=docsub, root=root, crumbs=cb,
        sidebar=sidebar, maincls=maincls, h1block=h1block,
        meta_html=data.get("meta_html", ""), body=data["body"], toc=data.get("toc", ""), pager=data.get("pager", ""))
    body = drop_chrome_self_links(body, docpath)
    with open(full, "w", encoding="utf-8") as f:
        f.write(body)


def build_home():
    cards = ""
    subject_block = ""
    for m in MATS:
        c = getattr(m, "counts", {})
        inv = c.get("inventions", "—")
        inv_word = "invented route" if str(inv) == "1" else "invented routes"
        counts_line = (f"{c.get('sources', '—')} sourced documents · {c.get('registry', '—')} registered methods · "
                       f"{c.get('methods', '—')} action plans · {inv} {inv_word}")
        # R1: the material card leads with the subject, counts stay secondary
        subj = str(m.cfg.get("standfirst") or "").strip()
        blurb_html = f"<p>{inline_md(subj)}</p>" if subj else f"<p>{esc(counts_line)}</p>"
        counts_html = f'<span class="mcounts">{esc(counts_line)}</span>' if subj else ""
        cards += (f'<a class="matcard" href="{m.folder}/index.html"><h3>{esc(m.name)}</h3>{blurb_html}'
                  f'{counts_html}<span class="mv">{esc(str(m.cfg.get("version", "")))}</span></a>')
        # R1: a plain-language standfirst for the subject itself (with the
        # evidence chips carried on its numbers, same claim-riding treatment)
        sb = str(m.cfg.get("home_standfirst") or "").strip()
        if sb and not subject_block:
            subject_block = (f'<section class="subject"><h2 class="sr">The subject: {esc(m.name)}</h2>'
                             f"{wrap_evidence(inline_md(sb))}"
                             f'<p class="homesrc">Sources for this paragraph: '

                             f'<a href="{m.folder}/sources/yousef-2023-jaap.html">Yousef et al. 2023 (JAAP)</a> · '

                             f'<a href="{m.folder}/sources/surfrider-2017-litter-faq.html">Surfrider FAQ 2017</a> · '

                             f'<a href="{m.folder}/sources/index.html">the full shelf</a></p>'

                             f'<p class="more"><a href="{m.folder}/index.html">Open the {esc(m.name)} knowledge base →</a></p></section>')
    hero = f"""<section class="hero">
<h1>Waste materials, turned into <em>verifiable</em> knowledge bases.</h1>
<p>Every material gets sources, method action plans, invented routes, and a six-factor ranking —
built by an AI under strict labeling rules, reviewed by humans and other AIs, and written so a
real team can test it in qualified labs.</p>
{subject_block}
<p class="cta"><a class="btn" href="#materials">Browse materials</a>
<a class="btn ghost" href="playbook.html">Read the playbook</a></p>
</section>
<section id="materials"><h2 class="sr">Materials</h2><div class="mgrid">{cards}</div></section>"""
    SEARCH.append({"u": "index.html", "t": "Recycling Empire — home", "s": "", "k": "explanation", "x": strip_tags(hero)[:600]})
    write_page("index.html", {"title": "Recycling Empire", "kicker": "", "body": hero, "notitle": True}, None)


def main():
    global DOCS_SRC
    if os.path.exists(DOCS):
        shutil.rmtree(DOCS)
    os.makedirs(DOCS)
    DOCS_SRC = REPO

    for src, out in [("PLAYBOOK.md", "playbook.html"), ("SITE-DESIGN.md", "site-design.html"),
                     ("START-A-NEW-MATERIAL.md", "start-a-new-material.html")]:
        d = article(out, None, src, kicker="System")[1]
        root_pages = {p for p, _ in PAGES} | {"start-a-new-material.html"}

        def sub_root(m, _src=src):
            attrs, href = m.group(1), m.group(2)
            if href.startswith(("http", "#", "mailto:")):
                return m.group(0)
            if href in ("PLAYBOOK.md",):
                href2 = "playbook.html"
            elif href in ("SITE-DESIGN.md",):
                href2 = "site-design.html"
            elif href in ("START-A-NEW-MATERIAL.md",):
                href2 = "start-a-new-material.html"
            elif os.path.exists(os.path.join(REPO, href.replace("/", os.sep))):
                href2 = "https://github.com/abdo2048/recycling-empire/blob/main/" + href
            else:
                return m.group(0)
            return f'<a{attrs}href="{esc(href2)}"'

        d["body"] = re.sub(r'<a([^>]*)href="([^"]+)"', sub_root, d["body"])
        PAGES.append((out, d))

    mroot = os.path.join(REPO, "materials")
    if os.path.isdir(mroot):
        for slug in sorted(os.listdir(mroot)):
            if os.path.exists(os.path.join(mroot, slug, "material.yaml")):
                mat = Material(f"materials/{slug}")
                MATS.append(mat)
                PAGES.extend(build_material(mat))

    for docpath, data in PAGES:
        if docpath == "index.html":
            continue
        mat = next((m for m in MATS if docpath.startswith(m.folder + "/")), None)
        write_page(docpath, data, mat)
    build_home()

    # The 404 document is served at the URL of the MISSING path (the browser
    # never sees /404.html), so document-relative links resolve against the
    # wrong directory at any depth. Root-absolute links with the project Pages
    # base are the only depth-proof form; update SITE_BASE if the site moves.
    site_base = "/recycling-empire"

    # ---- sitemap.xml, robots.txt, favicon (review 2026-12-02) ----
    # A shared knowledge base with no sitemap has no discovery layer for a
    # search engine or for a research agent: it can only crawl navigation.
    site_base_url = "https://abdo2048.github.io/recycling-empire/"
    for _m in MATS:
        _u = str(_m.cfg.get("site_url") or "")
        if _u:
            site_base_url = _u if _u.endswith("/") else _u + "/"
    all_pages = sorted({p for p, _ in PAGES} | {"404.html"})
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in all_pages:
        if p == "404.html":
            continue
        sm.append("  <url><loc>" + esc(site_base_url + p) + "</loc></url>")
    sm.append("</urlset>")
    with open(os.path.join(DOCS, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(chr(10).join(sm) + chr(10))
    # ---- llms.txt: the machine map for any agent that reads the deployed site ----
    # Two levels: the site-level map at the repository root, then one map per
    # material. The published file is their concatenation, so opening material #2
    # adds its map and changes nothing else. {{SITE_URL}} is replaced with the
    # live base URL, so the file never hard-codes a stale host.
    _llms_parts = []
    _site_llms = os.path.join(REPO, "llms.txt")
    if os.path.exists(_site_llms):
        _llms_parts.append(read(_site_llms))
    for _m in MATS:
        _llms = os.path.join(_m.abs, "llms.txt")
        if os.path.exists(_llms):
            _llms_parts.append(read(_llms))
    if _llms_parts:
        _txt = ("\n\n---\n\n").join(p.strip() for p in _llms_parts)
        _txt = _txt.replace("{{SITE_URL}}", site_base_url)
        with open(os.path.join(DOCS, "llms.txt"), "w", encoding="utf-8") as f:
            f.write(_txt + chr(10))
    with open(os.path.join(DOCS, "robots.txt"), "w", encoding="utf-8") as f:
        f.write("User-agent: *" + chr(10) + "Allow: /" + chr(10) + "Sitemap: " + site_base_url + "sitemap.xml" + chr(10))

    with open(os.path.join(DOCS, "404.html"), "w", encoding="utf-8") as f:
        f.write(BASE_T.substitute(title="Page not found", titletag="Page not found — Recycling Empire",
                                   metadesc="Page not found on the Recycling Empire knowledge base.",
                                   pageurl=esc(site_base_url + "404.html"), docsub="",
                                  root=site_base + "/", crumbs="", sidebar="", maincls="single", kicker="",
                                  h1block="<h1>Page not found</h1>", meta_html="",
                                  body='<p>That page is not on the site. The material map:</p>' +
                                       "".join(f'<p><a href="{site_base}/{m.folder}/index.html">{esc(m.name)}</a></p>' for m in MATS),
                                  toc="", pager=""))

    adir = os.path.join(DOCS, "assets")
    os.makedirs(adir, exist_ok=True)
    a_src = os.path.join(HERE, "assets")
    for f in os.listdir(a_src):
        if f != "search-index.json":
            shutil.copy2(os.path.join(a_src, f), os.path.join(adir, f))
    # reproduced source figures (session 42): a material's figures/source/ holds
    # rasters that are reproduced under their own licence, not drawn here; they
    # ship per material and are never touched by the figure gate (SVG only)
    for _m in MATS:
        _srcdir = os.path.join(_m.abs, "figures", "source")
        if not os.path.isdir(_srcdir):
            continue
        _dstdir = os.path.join(adir, "source", _m.slug)
        os.makedirs(_dstdir, exist_ok=True)
        for f in os.listdir(_srcdir):
            shutil.copy2(os.path.join(_srcdir, f), os.path.join(_dstdir, f))
    open(os.path.join(DOCS, ".nojekyll"), "w").close()

    icon = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" role="img" aria-label="Recycling Empire">'
            '<rect width="64" height="64" rx="12" fill="#FBFAF7"/>'
            '<rect x="6" y="6" width="52" height="52" rx="9" fill="none" stroke="#0E7C4A" stroke-width="3"/>'
            '<path d="M20 38a12 12 0 0 1 3-8l-5-3h10l3 5 3-5h10l-5 3a12 12 0 0 1-11 21z" fill="#0E7C4A"/>'
            "</svg>" + chr(10))
    with open(os.path.join(DOCS, "assets", "icon.svg"), "w", encoding="utf-8") as f:
        f.write(icon)
    with open(os.path.join(adir, "search-index.json"), "w", encoding="utf-8") as f:
        json.dump(SEARCH, f, ensure_ascii=False)

    print(f"built {len(PAGES) + 2} pages + assets into docs/ (search index: {len(SEARCH)} entries)")


if __name__ == "__main__":
    main()
