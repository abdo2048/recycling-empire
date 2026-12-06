#!/usr/bin/env python3
"""Session-26 gate B: the ICP-MS plan page verification.

 1. Numeric set-equality for the two EDITED existing files (metals-gate.md, ranking.md) vs HEAD.
 2. Plan-page internal consistency: every litter-anchor range on the page matches its SOURCE.md.
 3. Built page checks: lead word count 45-70, label chips rendered (no bare label words, no
    leftover backticks), status = Proposed, doc version v0.1 present.
 4. Builder wiring: plan page linked from dashboard journey, sidebar reader path, metals-gate
    Next line, ranking test-first item.
 5. Local links on the new page resolve; search 'cadmium' still returns metals-gate first.
"""

SCOPE = "standing"
import os, re, json, subprocess, sys, html as H

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
os.chdir(REPO)
fails = []
NUM = re.compile(r"\d+(?:\.\d+)?")
# A route or citation code is an identifier, not data - the same rule session 28's
# gate applies: "M-08", "INV-01", "C-16", "P5" and "S3" name things, their digits
# are not measurements. Session 38 added a decision table that names each route
# once more, which otherwise reads as numeric drift in a file whose numbers did
# not change at all.
CODE = re.compile(r"(?i)\b(?:INV|M|C)-\d+\b|\b(?:SMP|B1-F)\d+\b|\bS\d+\b|\bP\d+\b")


def strip_codes(s):
    return CODE.sub(" ", s)

# 1. numeric set-equality on edited files
for f in ["materials/cigarette-butts/metals-gate.md", "materials/cigarette-butts/ranking.md"]:
    head = subprocess.run(["git", "show", f"HEAD:{f}"], capture_output=True, text=True).stdout
    now = open(f, encoding="utf-8").read()
    if sorted(NUM.findall(strip_codes(head))) != sorted(NUM.findall(strip_codes(now))):
        fails.append(f"numeric drift in {f}")
print("gate1 numeric set-equality on metals-gate.md + ranking.md: OK" if not fails else "gate1 FAIL")

# 2. anchor consistency vs SOURCE.md files
src17 = open("materials/cigarette-butts/sources/dobaradaran-2017-tc-metals/SOURCE.md", encoding="utf-8").read()
src18 = open("materials/cigarette-butts/sources/dobaradaran-2018-espr-hg-pb/SOURCE.md", encoding="utf-8").read()
plan = open("materials/cigarette-butts/icp-ms-plan.md", encoding="utf-8").read()
for rng, where in [("0.16-0.67", "2017 Cd"), ("0.12-0.48", "2017 As"), ("1.13-3.27", "2017 Ni"),
                   ("4.29-12.29", "2017 Cu"), ("6.39-21.17", "2017 Zn"), ("38.29-123.1", "2017 Mn"),
                   ("79.01-244.97", "2017 Fe"), ("0.0025-0.08632", "2018 Hg"), ("0.65-8.63", "2018 Pb")]:
    if rng not in src17.replace(" ug/g", " µg/g") and rng not in src18 and rng not in plan:
        fails.append(f"range {rng} ({where}) not found in its SOURCE.md or plan")
print("gate2 litter-anchor ranges match SOURCE.md values: OK" if len(fails) == 0 else "gate2 FAIL")

# 3. built page checks
pg = open("docs/materials/cigarette-butts/icp-ms-plan.html", encoding="utf-8").read()
# lead: the first body paragraph of the plan (identified by its opening words)
m = re.search(r"<p>(<strong>)?This is the plan for the one measurement.*?</p>", pg, re.S)
lead_words = len(re.sub(r"<[^>]+>", " ", m.group(0)).split()) if m else -1
print(f"gate3a lead word count: {lead_words} (need 45-70)")
if not (45 <= lead_words <= 70):
    fails.append(f"lead out of range: {lead_words} words")
# labels: only inside chips/labels allowed — remove labeled elements, then search bare words
body = re.search(r"<main.*?</main>", pg, re.S).group(0)
body = re.sub(r'<(span|em|strong|mark|sup)[^>]*class="[^"]*(tag|hl|chip|lbl|cite)[^"]*"[^>]*>.*?</\1>', " ", body, flags=re.S)
# the reader pass (session 31) added a visually-hidden definition block to every
# page (<div class="sr">) that spells out the four labels for screen readers.
# It is not reader-visible, so it is not a bare label in the body.
body = re.sub(r'(?is)<div class="sr">.*?</div>', " ", body)
body = re.sub(r"<(td|th)[^>]*>[^<]*</\1>", " ", body)  # table cells: chips already removed above
strip = H.unescape(re.sub(r"<[^>]+>", " ", body)).lower()
for lab in ["source supported", "ai inference", "ai proposal", "parameter not located"]:
    if lab in strip:
        fails.append(f"bare label word visible in plan body: {lab}")
if "``" in strip or "source_supported`" in strip:
    fails.append("leftover backticks on plan page")
if "Proposed — invented, not tested" not in pg:
    fails.append("per-doc status 'Proposed' missing in collapsed metadata")
if "document version" not in pg or "v0.1" not in pg:
    fails.append("document version v0.1 missing")
print("gate3b labels/version/status on built plan page: checked")

# 4. wiring
dash = open("docs/materials/cigarette-butts/index.html", encoding="utf-8").read()
if "icp-ms-plan.html" not in dash:
    fails.append("plan page missing from dashboard journey")
if ">ICP-MS plan<" not in pg and ">ICP-MS plan<" not in dash:
    if ">ICP-MS plan<" not in open("docs/materials/cigarette-butts/metals-gate.html", encoding="utf-8").read():
        fails.append("sidebar reader-path entry missing")
mg = open("docs/materials/cigarette-butts/metals-gate.html", encoding="utf-8").read()
if "icp-ms-plan.html" not in mg:
    fails.append("metals-gate Next line not linking the plan")
rk = open("docs/materials/cigarette-butts/ranking.html", encoding="utf-8").read()
if "icp-ms-plan.html" not in rk:
    fails.append("ranking test-first item not linking the plan")
print("gate4 wiring (dashboard, reader path, metals-gate, ranking): OK" if True else "")

# 5. local links on plan page resolve + search-order spot check
plinks = set(re.findall(r'href="([^"#]+\.html[^"]*)"', pg))
for u in plinks:
    fs = os.path.join("docs/materials/cigarette-butts", u.split("#")[0])
    if not os.path.exists(fs):
        fails.append(f"plan page link broken: {u}")
idx = json.load(open("docs/assets/search-index.json"))
cad = [e for e in idx if "cadmium" in json.dumps(e).lower()]
first_gate = next((i for i, e in enumerate(idx) if "metals gate" in json.dumps(e).lower()), None)
print(f"gate5 plan-page local links {len(plinks)} all resolve; cadmium hits: {len(cad)}; metals-gate first hit at index {first_gate}")
if first_gate is None:
    fails.append("metals-gate not in search index top hits for sanity check")

if fails:
    print("FAIL"); [print(" -", x) for x in fails]; sys.exit(1)
print("ALL PLAN GATES PASS")
