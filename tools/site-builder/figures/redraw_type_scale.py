#!/usr/bin/env python3
"""Redraw the diagrams at a larger type scale.

What this is for (round-3 figure review, session 36): the figures were drawn
with 17-19 unit body text on a 1500-unit viewBox and the page renders them at
1200 px, so the body reached the reader at 15.2 px - a little under the size of
the prose around it. Enlarging the type to 19 px means the SAME text no longer
fits in the same boxes: every line has to be re-wrapped, every card has to
grow, the rows have to move down, and every connector has to be re-routed.

This tool does all of that mechanically, from the measured geometry, and it is
deterministic: the same input always produces the same output.

    python3 tools/site-builder/figures/redraw_type_scale.py [--scale 1.25] [--dry-run]

It needs a browser (Playwright + Chromium) to measure the text, so it runs on a
machine, not in CI. Afterwards:

    python3 tools/site-builder/gates/measure_figures.py   # re-measure and check

How it works:
  1. measure the figure in Chromium: every label (text, font size, position,
     rendered width), every card, every connector
  2. scale every font size by k (and the letter-spacing with it)
  3. re-wrap every label: a label that no longer fits its card becomes several
     lines, broken at word boundaries and measured exactly in the browser
  4. grow every card to hold its new text
  5. re-flow the bands (the header, the card rows, the gate box, the legend,
     the sources), keeping their original gaps, scaled
  6. re-route every connector between the cards it links
"""
import argparse
import html
import os
import pathlib
import re
import sys

HERE = pathlib.Path(os.path.abspath(__file__))
REPO = HERE.parents[3]   # tools/site-builder/figures/ -> repository root
FIGDIR = REPO / "materials" / "cigarette-butts" / "figures"

try:
    from playwright.sync_api import sync_playwright
except ImportError:
    sys.exit("this tool needs Playwright: pip install playwright && playwright install chromium")

RIGHT_PAD = 22      # the right margin inside a card, in units
COMPOSITION_W = 1500  # the figures are drawn on a 1500-unit viewBox

JS_MEASURE = """
() => {
  const svg = document.querySelector('svg');
  const texts = [...svg.querySelectorAll('text')].map(t => {
    const b = t.getBBox();
    const cs = getComputedStyle(t);
    return {txt: (t.textContent||'').replace(/\\s+/g,' ').trim(),
            fs: parseFloat(cs.fontSize), family: cs.fontFamily, weight: cs.fontWeight,
            x: b.x, y: b.y, w: b.width, h: b.height,
            ax: parseFloat(t.getAttribute('x')||'0'), ay: parseFloat(t.getAttribute('y')||'0')};
  });
  const rects = [...svg.querySelectorAll('rect')].map(r => {
    const b = r.getBBox();
    return {x:b.x, y:b.y, w:b.width, h:b.height, fill:r.getAttribute('fill')||''};
  });
  const paths = [...svg.querySelectorAll('path')].map(p => {
    const d = p.getAttribute('d') || '';
    if (/M 0 0 L 10 5/.test(d)) return null;
    const pts = [];
    const re = /([MLHV])\\s*(-?[\\d.]+)[ ,]+(-?[\\d.]+)/g;
    let m, cur = [0,0];
    while ((m = re.exec(d))) {
      const cmd = m[1], x = parseFloat(m[2]), y = parseFloat(m[3]);
      if (cmd === 'M' || cmd === 'L') { cur = [x,y]; pts.push([x,y]); }
      else if (cmd === 'H') { cur = [x, cur[1]]; pts.push([x, cur[1]]); }
      else if (cmd === 'V') { cur = [cur[0], y]; pts.push([cur[0], y]); }
    }
    return pts.length > 1 ? pts : null;
  }).filter(Boolean);
  return {texts, rects, paths, vbw: svg.viewBox.baseVal.width, vbh: svg.viewBox.baseVal.height};
}
"""

JS_WIDTHS = """
(widths) => {
  const svg = document.querySelector('svg');
  const g = document.createElementNS('http://www.w3.org/2000/svg','g');
  svg.appendChild(g);
  const out = [];
  for (const w of widths) {
    const t = document.createElementNS('http://www.w3.org/2000/svg','text');
    t.setAttribute('x','0'); t.setAttribute('y','0');
    t.setAttribute('font-size', w.fs);
    if (w.family) t.setAttribute('font-family', w.family);
    if (w.weight) t.setAttribute('font-weight', w.weight);
    if (w.ls) t.setAttribute('letter-spacing', w.ls);
    t.textContent = w.txt;
    g.appendChild(t);
    out.push(t.getComputedTextLength());
  }
  g.remove();
  return out;
}
"""


def measure(page, path):
    page.goto("file://" + str(path))
    page.wait_for_timeout(200)
    return page.evaluate(JS_MEASURE)


def widths(page, cands):
    return page.evaluate(JS_WIDTHS, cands)


def parse_model(src, m, k):
    text_spans = [(mm.start(), mm.end(), mm.group(0))
                  for mm in re.finditer(r'<text\b[^>]*>.*?</text>', src, re.S)]
    rect_spans = [(mm.start(), mm.end(), mm.group(0))
                  for mm in re.finditer(r'<rect\b[^>]*?/?>', src)]
    path_spans = [(mm.start(), mm.end(), mm.group(0))
                  for mm in re.finditer(r'<path\b[^>]*?/?>', src)]
    line_spans = [(mm.start(), mm.end(), mm.group(0))
                  for mm in re.finditer(r'<line\b[^>]*?/?>', src)]
    if len(m['texts']) != len(text_spans):
        raise SystemExit(f"text count mismatch: {len(m['texts'])} vs {len(text_spans)}")
    if len(m['rects']) != len(rect_spans):
        raise SystemExit(f"rect count mismatch: {len(m['rects'])} vs {len(rect_spans)}")

    T = []
    for i, (s, e, raw) in enumerate(text_spans):
        t = dict(m['texts'][i])
        t['raw'] = raw
        t['span'] = (s, e)
        t['fs0'] = t['fs']
        t['fs'] = max(8, int(round(t['fs'] * k)))
        ls = re.search(r'letter-spacing="([\d.]+)"', raw)
        t['ls0'] = float(ls.group(1)) if ls else 0.0
        t['ls'] = round(t['ls0'] * k, 2) if t['ls0'] else 0.0
        inner = raw.split('>', 1)[1][:-len('</text>')]
        t['bold_prefix'] = None
        tsp = re.search(r'<tspan[^>]*>(.*?)</tspan>', inner, re.S)
        if tsp:
            t['bold_prefix'] = ' '.join(re.sub(r'<[^>]+>', ' ', tsp.group(1)).split())
        t['plain'] = html.unescape(' '.join(re.sub(r'<[^>]+>', ' ', inner).split()))
        t['tokens'] = tokenize(t['plain'])
        anc = re.search(r'text-anchor="([^"]+)"', raw)
        t['anchor'] = anc.group(1) if anc else 'start'
        T.append(t)

    R = []
    for i, (s, e, raw) in enumerate(rect_spans):
        r = dict(m['rects'][i])
        r['raw'] = raw
        r['span'] = (s, e)
        r['card'] = r['w'] >= 60 and r['h'] >= 60
        R.append(r)

    P = []
    for (s, e, raw) in path_spans:
        d = re.search(r'\sd="([^"]+)"', raw)
        if not d or 'M 0 0 L 10 5' in d.group(1):
            continue
        pts, cur = [], [0, 0]
        for mm in re.finditer(r'([MLHV])\s*(-?[\d.]+)[ ,]+(-?[\d.]+)', d.group(1)):
            cmd, x, y = mm.group(1), float(mm.group(2)), float(mm.group(3))
            if cmd in ('M', 'L'):
                cur = [x, y]; pts.append([x, y])
            elif cmd == 'H':
                cur = [x, cur[1]]; pts.append([x, cur[1]])
            else:
                cur = [cur[0], y]; pts.append([cur[0], y])
        if len(pts) > 1:
            P.append({'raw': raw, 'span': (s, e), 'pts': pts})

    L = []
    for (s, e, raw) in line_spans:
        a = dict(re.findall(r'([a-zA-Z-]+)="([^"]*)"', raw))
        L.append({'raw': raw, 'span': (s, e), 'y1': float(a.get('y1', 0)),
                  'x1': float(a.get('x1', 0)), 'x2': float(a.get('x2', 0)), 'y2': float(a.get('y2', 0))})

    cards = [r for r in R if r['card']]
    for r in R:
        r['texts'] = []
    for t in T:
        owner = None
        for r in cards:
            if r['x'] <= t['x'] <= r['x'] + r['w'] and r['y'] <= t['y'] <= r['y'] + r['h']:
                owner = r
                break
        t['card'] = owner
        if owner is not None:
            owner['texts'].append(t)
    for c in cards:
        c['texts'].sort(key=lambda t: t['y'])
        c['left_pad'] = (min(t['x'] for t in c['texts']) - c['x']) if c['texts'] else 22
    return {'T': T, 'R': R, 'P': P, 'L': L, 'cards': cards, 'k': k, 'src': src}


UNITS = ("\u00b0C", "\u00b0", "cm-1", "wt%", "vol%", "%", "kg", "mg", "g", "L", "ml",
          "min", "h", "ppm", "kWh", "MPa", "kPa", "wt", "\u00d7", "\u2013")


def tokenize(text):
    """Words, with a number and its unit kept together.

    "1739 cm-1" must never break between the number and the unit, or the
    diagram grows a line that reads "Oven 60" / "\u00b0C \u00b760 min".
    """
    words = text.split(' ')
    out = []
    i = 0
    while i < len(words):
        w = words[i]
        if (i + 1 < len(words) and re.fullmatch(r'[\d.,]+\s*[\u00b0%]?', w)
                and words[i + 1].lower() in [u.lower() for u in UNITS]):
            out.append(w + '\u00a0' + words[i + 1])
            i += 2
            continue
        out.append(w)
        i += 1
    return out


def assign_pitches(items):
    """The gap to the next item, and the line pitch inside each item."""
    for i, t in enumerate(items):
        if i + 1 < len(items):
            t['gap'] = items[i + 1]['y'] - t['y']
        else:
            t['gap'] = t['fs'] * 1.3
        same = [o for o in items if o is not t and abs(o['fs'] - t['fs']) < 0.01]
        if same:
            t['pitch'] = min(abs(o['y'] - t['y']) for o in same)
        else:
            t['pitch'] = t['fs'] * 1.35

def wrap_all(page, T, avail_of, measure):
    """Give every text its new lines.

    The wrapping is measured, not estimated: for every round the browser is
    asked how wide each candidate prefix is at the new font size, and the
    longest prefix that fits becomes a line. A text that already fits is left
    alone.
    """
    for t in T:
        t['queue'] = [t['plain']]
        t['out'] = []
        if t.get('anchor') == 'middle':
            t['centred'] = True
    for _round in range(12):
        cands, index = [], []
        for t in T:
            if t.get('centred') or not t['queue']:
                continue
            ln = t['queue'][0]
            words = t['tokens'] if ln == t['plain'] else ln.split(' ')
            if len(words) < 2:
                continue
            for i in range(1, len(words) + 1):
                pre = ' '.join(words[:i])
                cands.append({'txt': pre, 'fs': t['fs'], 'family': t['family'],
                              'weight': t['weight'], 'ls': t['ls']})
                index.append((t, pre))
        if not cands:
            break
        widths = measure(page, cands)
        d = {}
        for (t, pre), w in zip(index, widths):
            d[(id(t), pre)] = w
        for t in T:
            if t.get('centred') or not t['queue']:
                continue
            ln = t['queue'][0]
            words = t['tokens'] if ln == t['plain'] else ln.split(' ')
            if len(words) < 2:
                t['out'].append(ln)
                t['queue'].pop(0)
                continue
            avail = avail_of(t)
            if d.get((id(t), ln), 1e9) <= avail:
                t['out'].append(ln)
                t['queue'].pop(0)
                continue
            fits = [i for i in range(1, len(words))
                    if d.get((id(t), ' '.join(words[:i])), 1e9) <= avail]
            if not fits:
                t['out'].append(ln)
                t['queue'].pop(0)
                continue
            # a break after a dash or a comma reads better than a break in the
            # middle of a phrase
            soft = [i for i in fits if words[i - 1].endswith(('\u2014', '\u2013', ','))]
            if soft:
                mid = len(words) / 2
                cut = min(soft, key=lambda i: abs(i - mid))
            else:
                cut = fits[-1]
            t['out'].append(' '.join(words[:cut]))
            t['queue'][0] = ' '.join(words[cut:])
    # a centred label keeps its centre, so it is never wrapped: it is shrunk
    # until it fits the space it was given
    centred = [t for t in T if t.get('centred')]
    if centred:
        cands, index = [], []
        for t in centred:
            for fs in range(int(t['fs']), max(8, int(t['fs'] * 0.6)), -1):
                cands.append({'txt': t['plain'], 'fs': fs, 'family': t['family'],
                              'weight': t['weight'],
                              'ls': round(t['ls'] * fs / t['fs'], 2) if t['ls'] else 0})
                index.append((t, fs))
        widths = measure(page, cands)
        for t in centred:
            avail = avail_of(t)
            chosen = int(t['fs'])
            for (tt, fs), w in zip(index, widths):
                if tt is t and w <= avail:
                    chosen = fs
                    break
            t['fs'] = float(chosen)
            t['lines'] = [t['plain']]
            t['out'] = [t['plain']]
    for t in T:
        # whatever is left over still belongs on the page
        while t['queue']:
            t['out'].append(t['queue'].pop(0))
        if not t['out']:
            t['out'] = [t['plain']]
        t['nlines'] = t['out']


def fmt(v):
    return ('%.2f' % v).rstrip('0').rstrip('.')


def num_x(t):
    m = re.search(r'\sx="([\d.]+)"', t['raw'])
    return float(m.group(1)) if m else 0.0


def escape(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def build_bands(model):
    """The vertical bands of a figure.

    A band is a horizontal slice: either a row of cards, or a run of free
    labels (the header, a flow label that sits between two rows, the legend,
    the sources). Free labels that fall BETWEEN two card rows are bands of
    their own - otherwise they would keep their old positions and collide
    with the rows that moved.
    """
    T, cards, L = model['T'], model['cards'], model['L']
    row_tops = sorted(set(round(r['y']) for r in cards))
    free = [t for t in T if t['card'] is None]
    bands = []

    def free_band(items, lines):
        items = sorted(items, key=lambda t: t['y'])
        ys = [t['y'] for t in items] + [l['y1'] for l in lines]
        return {'kind': 'free', 'items': items, 'lines': lines,
                'old_top': min(ys) if ys else 0,
                'old_bottom': (max(t['y'] for t in items) + items[-1]['fs'] * 0.25) if items else max(ys)}

    head = [t for t in free if t['y'] < row_tops[0]] if row_tops else []
    if head:
        bands.append(free_band(head, []))
    prev_bottom = None
    for top in row_tops:
        items = [r for r in cards if round(r['y']) == top]
        bottom = max(r['y'] + r['h'] for r in items)
        between = [t for t in free
                   if t['y'] < top and t not in head
                   and (prev_bottom is None or t['y'] >= prev_bottom)]
        if between:
            bands.append(free_band(between, []))
        bands.append({'kind': 'row', 'items': items, 'old_top': top, 'old_bottom': bottom})
        prev_bottom = bottom
    tail = [t for t in free if prev_bottom is None or t['y'] >= prev_bottom]
    tail_lines = [l for l in L if prev_bottom is None or l['y1'] >= prev_bottom]
    if tail or tail_lines:
        bands.append(free_band(tail, tail_lines))
    return bands


def layout(model, bands, k):
    # a centred label is one line, always: it keeps its centre, so it is
    # never wrapped - it is shrunk to fit instead (see wrap_all)
    for t in model['T']:
        if t.get('centred'):
            t['nlines'] = [t['plain']]
    """Place every card and every label; return the new geometry."""
    for band in bands:
        if band['kind'] == 'row':
            for card in band['items']:
                assign_pitches(card['texts'])
        else:
            assign_pitches(band['items'])
    y = 40.0
    prev_old_bottom = None
    for band in bands:
        if prev_old_bottom is not None:
            y += max(0.0, band['old_top'] - prev_old_bottom) * k
        band['new_top'] = y
        if band['kind'] == 'row':
            for card in band['items']:
                items = card['texts']
                top_pad = (items[0]['ay'] - card['y']) * k if items else 16 * k
                cy = y + top_pad
                for t in items:
                    n = len(t['nlines'])
                    for j in range(n):
                        t['new_lines'] = t.get('new_lines', []) + [(t['nlines'][j], cy + j * t['pitch'] * k)]
                    cy += (n - 1) * t['pitch'] * k + t['gap'] * k
                if items:
                    last = items[-1]
                    bottom_pad = (card['y'] + card['h']) - (last['ay'] + last['fs'] * 0.25)
                else:
                    bottom_pad = 16
                card['new_y'] = y
                card['new_h'] = (cy - y) + max(0.0, bottom_pad) * k
                card['new_bottom'] = y + card['new_h']
            band['new_bottom'] = max(c['new_bottom'] for c in band['items'])
        else:
            # a free band is a stack of rows; a row (the legend) holds several
            # items side by side, so it is laid out left to right
            rows = {}
            for t in band['items']:
                rows.setdefault(round(t['ay']), []).append(t)
            row_keys = sorted(rows)
            cy = y + (band['items'][0]['ay'] - band['old_top']) * k if band['items'] else y
            for ri, ry in enumerate(row_keys):
                row = sorted(rows[ry], key=lambda t: t['x'])
                assign_pitches(row)
                if len(row) == 1:
                    t = row[0]
                    if t.get('placed'):
                        continue
                    t['placed'] = True
                    n = len(t['nlines'])
                    for j in range(n):
                        t['new_lines'] = t.get('new_lines', []) + [(t['nlines'][j], cy + j * t['pitch'] * k)]
                else:
                    x = row[0]['x']
                    for i, t in enumerate(row):
                        if t.get('placed'):
                            continue
                        t['placed'] = True
                        if i:
                            gap = (t['x'] - row[i - 1]['x'] - row[i - 1]['w']) * k
                            x = row[i - 1]['new_x'] + row[i - 1]['w'] + gap
                        n = len(t['nlines'])
                        for j in range(n):
                            t['new_lines'] = t.get('new_lines', []) + [(t['nlines'][j], cy + j * t['pitch'] * k)]
                        t['new_x'] = x
                        t['new_w'] = t['w'] * (t['fs'] / t['fs0'])
                        x += t['new_w']
                    band.setdefault('rows', []).append(row)
                row_bottom = (cy + max((len(t['nlines']) - 1) * t['pitch'] * k for t in row)
                             + row[-1]['fs'] * 0.25)
                if ri + 1 < len(row_keys):
                    # the rows keep their scaled spacing, unless this one grew -
                    # and the next row must clear this one's descenders AND its
                    # own ascenders, or the two lines overlap
                    delta = (row_keys[ri + 1] - ry) * k
                    next_fs = rows[row_keys[ri + 1]][0]['fs']
                    cy = max(cy + delta, row_bottom + next_fs * 0.78 + 4)
                else:
                    cy = row_bottom
            band['new_bottom'] = cy + (band['items'][-1]['fs'] * 0.25 if band['items'] else 0)
            for l in band.get('lines', []):
                l['new_y'] = y + (l['y1'] - band['old_top']) * k
        prev_old_bottom = band['old_bottom']
        y = band['new_bottom']
    model['bands'] = bands
    return bands


def context_for(model, band, k):
    """The (old_y -> new_y) breakpoints of a band, for the connector mapping."""
    ctx = []
    if band['kind'] == 'row':
        for card in band['items']:
            ctx.append((card['y'], card['new_y']))
            for t in card['texts']:
                if t.get('new_lines'):
                    ctx.append((t['ay'], t['new_lines'][0][1]))
    else:
        ctx.append((band['old_top'], band['new_top']))
        for t in band['items']:
            if t.get('new_lines'):
                ctx.append((t['ay'], t['new_lines'][0][1]))
    ctx.sort()
    return ctx


def map_y(ctx, old_y, k):
    best = None
    for oy, ny in ctx:
        if oy <= old_y + 0.5:
            best = (oy, ny)
    if best is None:
        return ctx[0][1]
    oy, ny = best
    return ny + (old_y - oy) * k


def route_connectors(model, bands, k):
    cards = model['cards']
    band_ctx = {}
    for band in bands:
        band_ctx[id(band)] = context_for(model, band, k)

    def band_of(pt):
        for band in bands:
            if band['kind'] == 'row':
                for c in band['items']:
                    if (c['x'] - 2 <= pt[0] <= c['x'] + c['w'] + 2
                            and c['y'] - 2 <= pt[1] <= c['y'] + c['h'] + 2):
                        return band
            else:
                if band['old_top'] - 2 <= pt[1] <= band['old_bottom'] + 2:
                    return band
        return None

    model['band_ctx'] = band_ctx
    for path in model['P']:
        pts = path['pts']
        mapped = []
        for pt in pts:
            b = band_of(pt)
            mapped.append([pt[0], (map_y(band_ctx[id(b)], pt[1], k) if b is not None else None), b])
        if len(mapped) < 2 or mapped[0][1] is None or mapped[-1][1] is None:
            continue
        new_pts = [[mapped[0][0], mapped[0][1]], [mapped[-1][0], mapped[-1][1]]]
        mids = mapped[1:-1]
        src_y, tgt_y = mapped[0][1], mapped[-1][1]
        old_src_y, old_tgt_y = pts[0][1], pts[-1][1]
        span = (old_tgt_y - old_src_y) or 1
        if len(pts) == 4 and pts[1][1] == pts[0][1] and pts[2][1] == pts[3][1]:
            # a Z: out of the source, across, into the target
            new_pts = [[pts[0][0], src_y], [pts[1][0], src_y], [pts[2][0], tgt_y], [pts[3][0], tgt_y]]
        else:
            for mp, op in zip(mids, pts[1:-1]):
                if mp[1] is not None:
                    new_pts.insert(len(new_pts) - 1, [mp[0], mp[1]])
                else:
                    frac = (op[1] - old_src_y) / span
                    new_pts.insert(len(new_pts) - 1, [op[0], src_y + frac * (tgt_y - src_y)])
        path['new_d'] = "M " + " L ".join(f"{fmt(x)} {fmt(y)}" for x, y in new_pts)


def emit(model, bands, k):
    src = model['src']
    reps = []
    # the labels
    for t in model['T']:
        if not t.get('new_lines'):
            continue
        attrs = t['raw'].split('>', 1)[0]
        attrs = re.sub(r'\sfont-size="[\d.]+"', ' font-size="%d"' % t['fs'], attrs)
        if t['ls0']:
            attrs = re.sub(r'\sletter-spacing="[\d.]+"', ' letter-spacing="%s"' % fmt(t['ls']), attrs)
        if 'new_x' in t:
            shift = t['new_x'] - t['x']
            attrs = re.sub(r'\sx="[\d.]+"', ' x="%s"' % fmt(num_x(t) + shift), attrs)
        parts = []
        for i, (line, y) in enumerate(t['new_lines']):
            a = re.sub(r'\sy="[\d.]+"', ' y="%s"' % fmt(y), attrs)
            content = escape(line)
            if i == 0 and t['bold_prefix'] and line.startswith(t['bold_prefix']):
                rest = line[len(t['bold_prefix']):].lstrip()
                content = '<tspan font-weight="700">%s</tspan> %s' % (escape(t['bold_prefix']), escape(rest))
            parts.append(a + '>' + content + '</text>')
        reps.append((t['span'], '\n'.join(parts)))
    # the cards and the decorations
    band_of_card = {}
    for band in bands:
        if band['kind'] == 'row':
            for c in band['items']:
                band_of_card[id(c)] = band
    card_ctx = {}
    for band in bands:
        ctx = context_for(model, band, k)
        for c in band.get('items', []):
            card_ctx[id(c)] = ctx
    for r in model['R']:
        raw = r['raw']
        if r['card']:
            c = r
            new_y, new_h = c['new_y'], c['new_h']
        else:
            # a decoration: inside a card (a colour bar) or in the trailing band
            owner = None
            for c in model['cards']:
                if (c['x'] - 1 <= r['x'] <= c['x'] + c['w'] and c['y'] - 1 <= r['y'] <= c['y'] + c['h']
                        and r['w'] <= 12):
                    owner = c
            if owner is not None:
                new_y = owner['new_y']
                new_h = owner['new_h'] if abs(r['h'] - owner['h']) < 1 else r['h']
            else:
                b = None
                for band in bands:
                    if band['kind'] == 'free' and band['old_top'] - 2 <= r['y'] <= band['old_bottom'] + 2:
                        b = band
                if b is None:
                    continue
                new_y = map_y(model['band_ctx'][id(b)], r['y'], k)
                new_h = r['h']
                best = None
                for t in model['T']:
                    if 'new_x' not in t:
                        continue
                    d = t['x'] - r['x']
                    if 0 <= d <= 60 and (best is None or d < best[0]):
                        best = (d, t)
                if best is not None:
                    raw = re.sub(r'\sx="[\d.]+"',
                                 ' x="%s"' % fmt(best[1]['new_x'] - best[0]), raw)
        raw = re.sub(r'\sy="[\d.]+"', ' y="%s"' % fmt(new_y), raw)
        raw = re.sub(r'\sheight="[\d.]+"', ' height="%s"' % fmt(new_h), raw)
        reps.append((r['span'], raw))
    # the connectors
    for path in model['P']:
        if 'new_d' not in path:
            continue
        raw = re.sub(r'\sd="[^"]+"', ' d="%s"' % path['new_d'], path['raw'])
        reps.append((path['span'], raw))
    # the rules
    for l in model['L']:
        raw = l['raw']
        if 'new_y' not in l:
            continue
        raw = re.sub(r'\sy1="[\d.]+"', ' y1="%s"' % fmt(l['new_y']), raw)
        raw = re.sub(r'\sy2="[\d.]+"', ' y2="%s"' % fmt(l['new_y']), raw)
        if l['x2'] - l['x1'] <= 60:
            # a short line is a legend swatch: it keeps its place next to the
            # label it explains
            best = None
            for t in model['T']:
                if 'new_x' not in t:
                    continue
                d = t['x'] - l['x2']
                if 0 <= d <= 130 and (best is None or d < best[0]):
                    best = (d, t)
            if best is not None:
                nx = best[1]['new_x'] - best[0] - (l['x2'] - l['x1'])
                raw = re.sub(r'\sx1="[\d.]+"', ' x1="%s"' % fmt(nx), raw)
                raw = re.sub(r'\sx2="[\d.]+"', ' x2="%s"' % fmt(nx + (l['x2'] - l['x1'])), raw)
        reps.append((l['span'], raw))
    # apply, from the end backwards
    for (s, e), new in sorted(reps, key=lambda r: -r[0][0]):
        src = src[:s] + new + src[e:]
    # the canvas
    bottom = max((b['new_bottom'] for b in bands), default=0)
    old_bottom = max((b['old_bottom'] for b in bands), default=0)
    margin = 40 * k
    src = re.sub(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',
                 lambda mm: 'viewBox="0 0 %s %s"' % (mm.group(1), fmt(bottom + margin)),
                 src, count=1)
    return src


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scale", type=float, default=1.25)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--figures", default=str(FIGDIR))
    args = ap.parse_args()
    k = args.scale
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={"width": 1800, "height": 1800})
        for f in sorted(pathlib.Path(args.figures).glob("*.svg")):
            src = f.read_text(encoding="utf-8")
            m = measure(page, f)
            model = parse_model(src, m, k)

            def avail_of(t, model=model):
                if t['card'] is not None:
                    c = t['card']
                    if t.get('anchor') == 'middle':
                        # a centred label may not poke out of its card on
                        # either side, so it may be only as wide as the
                        # narrower side allows
                        left = t['x'] - c['x']
                        right = (c['x'] + c['w']) - (t['x'] + t['w'])
                        return 2 * min(left, right) - 6
                    return c['w'] - c['left_pad'] - RIGHT_PAD
                return COMPOSITION_W - t['x'] - RIGHT_PAD

            wrap_all(page, model['T'], avail_of, widths)
            bands = build_bands(model)
            layout(model, bands, k)
            route_connectors(model, bands, k)
            new_src = emit(model, bands, k)
            grew = len(new_src) - len(src)
            print(f"{f.name:28s} {len(model['T']):3d} labels -> {new_src.count('<text')} elements, "
                  f"viewBox height {m['vbh']:.0f} -> {bands[-1]['new_bottom'] + 40 * k:.0f}")
            if not args.dry_run:
                f.write_text(new_src, encoding="utf-8")
        browser.close()


if __name__ == "__main__":
    main()
