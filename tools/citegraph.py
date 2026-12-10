#!/usr/bin/env python3
"""Export the article-to-article citation graph and render it as a chord diagram.

Edges are "source cites target": a reference such as "Articles 109 to 113" or
"Article 204, 206 and 207" in an article's body becomes a directed edge to each
article named, ranges expanded inclusively. Self-references are dropped. The
body is cut between the 264 body headers, as in tools/citemap.py, and the
chapter of each article comes from the CHAPTER heading that precedes it, read
from the same text. The Fifth and Sixth Schedules cite articles too, but they
are not articles, so their edges are out of this graph; the caption says so.

Writes two files under viz/ and the page GitHub Pages serves:
  viz/citation-graph.json   the nodes (id, chapter, title, in/out degree) and edges
  viz/citation-graph.svg    a self-contained chord diagram, 1840x1700
  index.html                the same diagram in a page with a glass panel: hover
                            to trace an article's references, click to pin it,
                            filter by chapter, or jump to an article by number

The SVG is deterministic: same PDF, same strings, so a screenshot of the HTML
reproduces the committed image. Run `python tools/citegraph.py` after a change
to the PDF or the parser, then screenshot index.html.

Usage: python tools/citegraph.py
"""

import html
import json
import math
import re
import sys
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "kenya_english_constitution_of_2010.pdf"
HERE = Path(__file__).resolve().parents[1]
VIZ = HERE / "viz"
JSON_OUT = VIZ / "citation-graph.json"
SVG_OUT = VIZ / "citation-graph.svg"
HTML_OUT = ROOT / "index.html"

HEADER = re.compile(r"Constitution\s+of\s+Kenya,\s*2010\s+\d+")
BODY_HEADER = re.compile(r"^\s*(\d{1,3})\.\s")
CHAPTER = re.compile(r"^\s*CHAPTER\s+[A-Z]+")
REF = re.compile(r"\bArticles?\s+")
GROUP = re.compile(r"(\d{1,3})\s*(,|and|or|to|[-\u2013])?\s*")

# (number, first article, last article, short name). Verified against the
# CHAPTER headings in the body: 1 begins 1, 4 begins 2, 12 begins 3, and so on.
CHAPTERS = [
    (1, 1, 3, "Sovereignty"),
    (2, 4, 11, "Republic"),
    (3, 12, 18, "Citizenship"),
    (4, 19, 59, "Rights"),
    (5, 60, 72, "Land & Env."),
    (6, 73, 80, "Leadership"),
    (7, 81, 92, "Representation"),
    (8, 93, 128, "Legislature"),
    (9, 129, 158, "Executive"),
    (10, 159, 173, "Judiciary"),
    (11, 174, 200, "Devolution"),
    (12, 201, 231, "Public Finance"),
    (13, 232, 237, "Public Service"),
    (14, 238, 247, "Security"),
    (15, 248, 254, "Commissions"),
    (16, 255, 257, "Amendment"),
    (17, 258, 260, "General"),
    (18, 261, 264, "Transitional"),
]

COLORS = [
    "#e06060", "#e08a46", "#d9b23e", "#a8c24a", "#5fbf74", "#3fc2a6",
    "#3fa9d9", "#4f7ce0", "#7a6fe0", "#a865d6", "#d05cae", "#e05c80",
    "#c47a52", "#8a94a8", "#5fbf8f", "#c2b23a", "#7f8fd6", "#b08c8c",
]


def article_text():
    """Article number -> its title and body, sliced between the 264 headers.

    A body header line is "N. ...", preceded by the article's title. Headers
    are matched in sequence from 1, so a stray number in the preamble or a
    table cannot renumber the run; the count must reach 264.
    """
    raw = HEADER.sub(" ", "\n".join(p.get_text() for p in fitz.open(PDF)))
    lines = raw.splitlines()
    start = next(i for i, l in enumerate(lines)
                 if l.strip().startswith("We, the people of Kenya"))
    end = next(i for i, l in enumerate(lines)
               if i > start and l.strip().startswith("FIRST SCHEDULE"))
    found, expected = {}, 1
    for i in range(start, end):
        m = BODY_HEADER.match(lines[i])
        if m and int(m.group(1)) == expected:
            found[expected] = i
            expected += 1
    if expected != 265:
        sys.exit(f"body headers stop at {expected - 1}, not 264")

    chapters = {a: CH for n, lo, hi, CH in CHAPTERS for a in range(lo, hi + 1)}
    out = {}
    for n in range(1, 265):
        i = found[n]
        title = ""
        for j in range(i - 1, start, -1):
            if lines[j].strip() and not CHAPTER.match(lines[j]):
                title = lines[j].strip().rstrip(".")
                break
        body = " ".join(" ".join(lines[i + 1:found.get(n + 1, end)]).split())
        out[n] = {"title": title, "text": body, "chapter": chapters[n]}
    return out


def targets(text, selfn):
    """Article numbers a body cites. Ranges ("109 to 113") expand inclusively."""
    out = set()
    for m in REF.finditer(text):
        prev = conn = None
        rest = text[m.end(): m.end() + 100]
        while True:
            g = GROUP.match(rest)
            if not g:
                break
            num, conn_next = int(g.group(1)), g.group(2)
            if not 1 <= num <= 264:
                break
            if conn in ("to", "-", "\u2013") and prev is not None and 0 < abs(num - prev) < 80:
                for x in range(min(prev, num), max(prev, num) + 1):
                    out.add(x)
            else:
                out.add(num)
            prev = num
            if conn_next is None:
                break
            conn = conn_next
            rest = rest[g.end():]
            if not re.match(r"\s*\d{1,3}", rest):
                break
    out.discard(selfn)
    return out


def build():
    arts = article_text()
    indeg = {n: 0 for n in range(1, 265)}
    outdeg = {n: 0 for n in range(1, 265)}
    edges = []
    for s in range(1, 265):
        ts = targets(arts[s]["text"], s)
        outdeg[s] = len(ts)
        for t in sorted(ts):
            indeg[t] += 1
            edges.append({"source": s, "target": t})
    nodes = [
        {"id": n, "chapter": arts[n]["chapter"], "title": arts[n]["title"],
         "in": indeg[n], "out": outdeg[n]}
        for n in range(1, 265)
    ]
    return nodes, edges


def esc(s):
    return html.escape(s, quote=True)


def chapter_color(art):
    for k, (ch, _lo, _hi, _name) in enumerate(CHAPTERS):
        if art in range(_lo, _hi + 1):
            return COLORS[k]
    return "#888888"


def angle(n):
    return -math.pi / 2 + (n - 0.5) / 264 * 2 * math.pi


def point(n, r, cx, cy):
    a = angle(n)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def render_svg(nodes, edges):
    W, H = 1840, 1700
    cx, cy, R = 920, 850, 690
    indeg = {nd["id"]: nd["in"] for nd in nodes}
    cited = sum(1 for nd in nodes if nd["in"] > 0)
    isolated = sum(1 for nd in nodes if nd["in"] == 0 and nd["out"] == 0)
    sources = sum(1 for nd in nodes if nd["out"] > 0)

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" '
        f'viewBox="0 0 {W} {H}" font-family="Georgia, \'Times New Roman\', serif">',
        "<defs>",
        '<radialGradient id="bg" cx="34%" cy="50%" r="75%">',
        '<stop offset="0%" stop-color="#16202e"/>',
        '<stop offset="100%" stop-color="#0a0e14"/>',
        "</radialGradient>",
        '<filter id="glow" x="-80%" y="-80%" width="260%" height="260%">',
        '<feGaussianBlur stdDeviation="4.5" result="b"/>',
        '<feMerge><feMergeNode in="b"/><feMergeNode in="b"/>'
        '<feMergeNode in="SourceGraphic"/></feMerge>',
        "</filter>",
        "</defs>",
        f'<rect id="bg" width="{W}" height="{H}" fill="url(#bg)"/>',
    ]

    # rim chapter arcs
    d = math.pi / 264
    for k, (ch, lo, hi, name) in enumerate(CHAPTERS):
        a0, a1 = angle(lo) - d, angle(hi) + d
        x0, y0 = cx + R * math.cos(a0), cy + R * math.sin(a0)
        x1, y1 = cx + R * math.cos(a1), cy + R * math.sin(a1)
        large = 1 if (a1 - a0) > math.pi else 0
        out.append(
            f'<path class="rim" data-ch="{k}" '
            f'd="M {x0:.2f} {y0:.2f} A {R} {R} 0 {large} 1 {x1:.2f} {y1:.2f}" '
            f'fill="none" stroke="{COLORS[k]}" stroke-width="13" '
            f'stroke-linecap="round" opacity="0.95"/>'
        )

    # chords: a visible hairline plus a wide invisible target over the same path
    chords = []
    for s, t in ((e["source"], e["target"]) for e in edges):
        x1, y1 = point(s, R, cx, cy)
        x2, y2 = point(t, R, cx, cy)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        qx, qy = cx + 0.5 * (mx - cx), cy + 0.5 * (my - cy)
        chords.append(
            f'M {x1:.2f} {y1:.2f} Q {qx:.2f} {qy:.2f} {x2:.2f} {y2:.2f}'
        )
    for i, (e, dpath) in enumerate(zip(edges, chords)):
        s, t = e["source"], e["target"]
        out.append(
            f'<path class="edge e{s} e{t}" data-s="{s}" data-t="{t}" data-i="{i}" '
            f'd="{dpath}" fill="none" stroke="{chapter_color(s)}" '
            f'stroke-width="1.6" opacity="0.38"/>'
        )
    for i, dpath in enumerate(chords):
        out.append(f'<path class="ehit" data-i="{i}" d="{dpath}" fill="none"/>')

    # nodes, then larger invisible targets so a 3px dot is still clickable
    for nd in nodes:
        n = nd["id"]
        x, y = point(n, R, cx, cy)
        r = 2.6 + 1.7 * math.sqrt(indeg[n])
        out.append(
            f'<circle class="node n{n}" data-n="{n}" cx="{x:.2f}" cy="{y:.2f}" '
            f'r="{r:.2f}" fill="{chapter_color(n)}" stroke="#0a0e14" '
            f'stroke-width="1"/>'
        )
    for nd in nodes:
        n = nd["id"]
        x, y = point(n, R, cx, cy)
        out.append(f'<circle class="hit" data-n="{n}" cx="{x:.2f}" cy="{y:.2f}" '
                   f'r="8" fill="none"/>')

    out.append(
        f'<text x="{cx}" y="1642" text-anchor="middle" font-size="20" '
        f'fill="#7d8ea6">each dot is an article, clockwise from 1; each thread '
        f'is a citation, coloured by the citing chapter \u00b7 schedule '
        f'references are not shown</text>'
    )

    out.append("</svg>")
    return "\n".join(out), {"nodes": nodes, "edges": edges,
                            "cited": cited, "isolated": isolated,
                            "sources": sources}


CSS = """
:root{
  --ink:#e9eff9; --muted:#94a6bf; --line:rgba(140,170,210,.16);
}
*{box-sizing:border-box}
html,body{height:100%}
body{
  margin:0; overflow:hidden; color:var(--ink);
  background:
    radial-gradient(1100px 820px at 30% 44%, #17222f 0%, #0a0e14 62%),
    #0a0e14;
  font:15px/1.5 "Segoe UI", system-ui, -apple-system, sans-serif;
  -webkit-font-smoothing:antialiased;
}
#app{display:flex; height:100vh}
#stage{position:relative; flex:1 1 auto; min-width:0}
#stage svg{display:block; width:100%; height:100%}

#panel{
  flex:0 0 clamp(340px, 26vw, 720px);
  align-self:flex-start;
  max-height:calc(100vh - 88px);
  margin:clamp(16px,2.4vh,44px) clamp(16px,2vw,44px);
  padding:clamp(22px,2.8vh,48px) clamp(24px,2.4vw,48px) clamp(18px,2vh,34px);
  display:flex; flex-direction:column; gap:clamp(16px,2.2vh,32px);
  overflow:auto;
  border:1px solid var(--line); border-radius:30px;
  background:linear-gradient(165deg, rgba(35,50,70,.72), rgba(14,20,30,.9));
  box-shadow:0 40px 90px rgba(0,0,0,.5), inset 0 1px 0 rgba(255,255,255,.07);
  backdrop-filter:blur(20px) saturate(120%);
  scrollbar-width:thin; scrollbar-color:#33445c transparent;
}
.kicker{margin:0;font:600 11.5px/1 "Segoe UI",system-ui;letter-spacing:.18em;
  text-transform:uppercase;color:var(--muted)}
h1{margin:10px 0 0;font:400 44px/1.06 Georgia,"Times New Roman",serif;
  letter-spacing:-.01em}
.sub{margin:14px 0 0;font-size:14.5px;line-height:1.55;color:#aebdd2}
.stats{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.stat{border:1px solid var(--line);border-radius:16px;padding:12px 15px 13px;
  background:rgba(255,255,255,.035)}
.stat b{display:block;font:400 46px/1 Georgia,"Times New Roman",serif;
  letter-spacing:-.01em;font-variant-numeric:tabular-nums}
.stat span{display:block;margin-top:6px;font-size:12.5px;color:var(--muted)}
h2{display:flex;justify-content:space-between;align-items:baseline;gap:12px;
  margin:0 0 12px;font:600 11.5px/1 "Segoe UI",system-ui;letter-spacing:.16em;
  text-transform:uppercase;color:var(--muted)}
h2 span{font-weight:400;letter-spacing:.02em;text-transform:none;color:#6f8099;
  font-size:11.5px;white-space:nowrap}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{display:inline-flex;align-items:center;gap:8px;padding:7px 12px;
  border-radius:999px;border:1px solid var(--line);
  background:rgba(255,255,255,.04);color:var(--ink);
  font:500 14px/1 "Segoe UI",system-ui;cursor:pointer;
  transition:background .15s,border-color .15s}
.chip:hover{background:rgba(255,255,255,.11);border-color:rgba(170,200,240,.35)}
.chip .dot{width:8px;height:8px;border-radius:50%;flex:0 0 auto}
.chip-v{color:var(--muted);font-variant-numeric:tabular-nums}
form{display:flex;gap:8px}
#q{flex:1;min-width:0;padding:11px 14px;border-radius:12px;
  border:1px solid var(--line);background:rgba(255,255,255,.04);
  color:var(--ink);font:500 14px "Segoe UI",system-ui;outline:none;
  transition:border-color .15s,background .15s}
#q::placeholder{color:#6f8099}
#q:focus{border-color:rgba(170,200,240,.5);background:rgba(255,255,255,.07)}
#q.bad{border-color:#e06060}
form button{padding:0 18px;border-radius:12px;border:1px solid var(--line);
  background:rgba(255,255,255,.08);color:var(--ink);cursor:pointer;
  font:600 14px "Segoe UI",system-ui}
form button:hover{background:rgba(255,255,255,.14)}
.legend{display:grid;grid-template-columns:1fr 1fr;gap:3px 10px}
.leg{display:flex;align-items:center;gap:9px;min-width:0;padding:6px 8px;
  border-radius:9px;border:1px solid transparent;background:none;
  color:#c9d5e6;font:500 13.5px/1 "Segoe UI",system-ui;cursor:pointer;
  text-align:left}
.leg:hover{background:rgba(255,255,255,.06)}
.leg.on{background:rgba(255,255,255,.1);border-color:var(--line)}
.leg .dot{width:10px;height:10px;border-radius:3px;flex:0 0 auto}
.leg-num{color:var(--muted);font-variant-numeric:tabular-nums;width:16px;
  flex:0 0 auto}
.leg-name{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#detail{border:1px solid var(--line);border-radius:18px;
  background:rgba(255,255,255,.045);padding:16px 18px 18px}
#detail[hidden]{display:none}
.det-head{display:flex;justify-content:space-between;gap:12px;
  align-items:flex-start}
.det-kicker{margin:0;font:600 11.5px/1 "Segoe UI",system-ui;
  letter-spacing:.14em;text-transform:uppercase}
.det-num{margin:8px 0 0;font:400 34px/1 Georgia,"Times New Roman",serif}
.det-title{margin:6px 0 0;font-size:14px;color:#c6d3e6}
.det-close{width:30px;height:30px;border-radius:50%;border:1px solid var(--line);
  background:rgba(255,255,255,.05);color:var(--muted);font-size:18px;
  line-height:1;cursor:pointer;flex:0 0 auto}
.det-close:hover{background:rgba(255,255,255,.12);color:#fff}
.det-rows{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:16px}
.det-rows h3{margin:0 0 8px;font:600 11px/1 "Segoe UI",system-ui;
  letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.det-rows .chip{padding:4px 9px;font-size:12.5px}
.none{font-size:12.5px;color:#6f8099}
.foot{margin:14px 0 0;padding-top:8px;color:#7e8fa8;font-size:12.5px;
  line-height:1.55}
.chip:focus-visible,.leg:focus-visible,.det-close:focus-visible,
#q:focus-visible,form button:focus-visible{outline:2px solid #6ea8ff;
  outline-offset:2px}

#tip{position:fixed;left:0;top:0;z-index:5;pointer-events:none;
  padding:9px 12px;max-width:360px;white-space:pre-line;
  background:rgba(240,245,252,.97);color:#0d141d;border-radius:9px;
  font:13.5px/1.4 "Segoe UI",system-ui;
  box-shadow:0 10px 30px rgba(0,0,0,.35);
  opacity:0;transform:translate(-50%,-135%);transition:opacity .1s}
#tip.on{opacity:1}

.edge{pointer-events:none}
.ehit{fill:none;stroke:transparent;stroke-width:10;pointer-events:stroke;
  cursor:pointer}
.node{pointer-events:none}
.hit{fill:transparent;pointer-events:all;cursor:pointer}
svg.focus .edge{opacity:.06}
svg.focus .edge.hot{opacity:.95;stroke-width:2.2;filter:url(#glow)}
svg.focus .node{opacity:.1}
svg.focus .node.hot{opacity:1;filter:url(#glow)}
svg.focus .rim{opacity:.35}
svg.focus .rim.hot{opacity:1;filter:url(#glow)}
.node.pinned{stroke:#fff;stroke-width:1.4}

@media (max-width:1100px){
  body{overflow:auto}
  #app{display:block;height:auto}
  #stage{height:64vh}
  #panel{flex:none;margin:0 16px 16px}
}
"""

JS = r"""
const G = JSON.parse(document.getElementById('graph-data').textContent);
const svg = document.querySelector('#stage svg');
const tip = document.getElementById('tip');
const panel = document.getElementById('panel');
const detail = document.getElementById('detail');
const nodeEls = new Map(
  [...svg.querySelectorAll('.node')].map(el => [Number(el.dataset.n), el]));
const edgeEls = [...svg.querySelectorAll('.edge')];
const rimEls = [...svg.querySelectorAll('.rim')];
const out = {}, inc = {};
G.edges.forEach(([s, t], i) => {
  (out[s] = out[s] || []).push([t, i]);
  (inc[t] = inc[t] || []).push([s, i]);
});

let hoverNode = null, hoverEdge = null, previewChapter = null,
    filterChapter = null, pinned = null;

function incident(n) {
  const nodes = new Set([n]), edges = new Set();
  (out[n] || []).forEach(([t, i]) => { nodes.add(t); edges.add(i); });
  (inc[n] || []).forEach(([s, i]) => { nodes.add(s); edges.add(i); });
  return {nodes, edges, chapter: G.nodes[n].c};
}

function focusSet() {
  if (hoverNode !== null) return incident(hoverNode);
  if (hoverEdge !== null) {
    const [s, t] = G.edges[hoverEdge];
    return {nodes: new Set([s, t]), edges: new Set([hoverEdge]),
            chapter: G.nodes[s].c};
  }
  const ch = previewChapter !== null ? previewChapter : filterChapter;
  if (ch !== null) {
    const nodes = new Set(), edges = new Set();
    for (const id in G.nodes) if (G.nodes[id].c === ch) nodes.add(Number(id));
    G.edges.forEach(([s], i) => { if (G.nodes[s].c === ch) edges.add(i); });
    return {nodes, edges, chapter: ch};
  }
  if (pinned !== null) return incident(pinned);
  return null;
}

function render() {
  const f = focusSet();
  svg.classList.toggle('focus', f !== null);
  nodeEls.forEach((el, n) => {
    el.classList.toggle('hot', f !== null && f.nodes.has(n));
    el.classList.toggle('pinned', n === pinned);
  });
  edgeEls.forEach((el, i) =>
    el.classList.toggle('hot', f !== null && f.edges.has(i)));
  rimEls.forEach((el, k) =>
    el.classList.toggle('hot', f !== null && f.chapter === k));
}

function showTip(ev, text) {
  tip.textContent = text;
  tip.style.left = ev.clientX + 'px';
  tip.style.top = ev.clientY + 'px';
  tip.classList.add('on');
}
function hideTip() { tip.classList.remove('on'); }
function label(n) {
  const t = G.nodes[n].t;
  return t ? 'Article ' + n + '\n' + t : 'Article ' + n;
}

svg.querySelectorAll('.hit').forEach(el => {
  const n = Number(el.dataset.n);
  el.addEventListener('mouseenter', () => { hoverNode = n; render(); });
  el.addEventListener('mousemove', ev => showTip(ev, label(n)));
  el.addEventListener('mouseleave', () => {
    hoverNode = null; hideTip(); render();
  });
  el.addEventListener('click', () => pin(n));
});

svg.querySelectorAll('.ehit').forEach(el => {
  const i = Number(el.dataset.i);
  el.addEventListener('mouseenter', () => { hoverEdge = i; render(); });
  el.addEventListener('mousemove', ev => {
    const [s, t] = G.edges[i];
    showTip(ev, 'Article ' + s + ' \u2192 Article ' + t);
  });
  el.addEventListener('mouseleave', () => {
    hoverEdge = null; hideTip(); render();
  });
});

document.getElementById('bg').addEventListener('click', clearPin);

function chip(n) {
  const color = G.chapters[G.nodes[n].c][4];
  return '<button type="button" class="chip" data-n="' + n + '">' +
         '<span class="dot" style="background:' + color + '"></span>' + n +
         '</button>';
}

function openDetail(n) {
  const d = G.nodes[n], ch = G.chapters[d.c];
  document.getElementById('det-num').textContent = 'Article ' + n;
  document.getElementById('det-title').textContent = d.t;
  const badge = document.getElementById('det-ch');
  badge.textContent = 'Chapter ' + ch[0] + ' \u00b7 ' + ch[3];
  badge.style.color = ch[4];
  const cites = (out[n] || []).map(([t]) => t).sort((a, b) => a - b);
  const cited = (inc[n] || []).map(([s]) => s).sort((a, b) => a - b);
  document.getElementById('det-out').innerHTML =
    cites.length ? cites.map(chip).join('') : '<span class="none">none</span>';
  document.getElementById('det-in').innerHTML =
    cited.length ? cited.map(chip).join('') : '<span class="none">none</span>';
  document.getElementById('det-out-h').textContent =
    'Cites (' + cites.length + ')';
  document.getElementById('det-in-h').textContent =
    'Cited by (' + cited.length + ')';
  detail.hidden = false;
}

function closeDetail() { detail.hidden = true; }

function pin(n) {
  pinned = n;
  filterChapter = null;
  previewChapter = null;
  syncLegend();
  openDetail(n);
  render();
}

function syncLegend() {
  panel.querySelectorAll('.leg').forEach(el =>
    el.classList.toggle('on', Number(el.dataset.ch) === filterChapter));
}

function clearPin() {
  pinned = null;
  filterChapter = null;
  previewChapter = null;
  closeDetail();
  syncLegend();
  render();
}

panel.addEventListener('click', ev => {
  if (ev.target.closest('.det-close')) {
    pinned = null; closeDetail(); render(); return;
  }
  const leg = ev.target.closest('.leg');
  if (leg) {
    const k = Number(leg.dataset.ch);
    filterChapter = filterChapter === k ? null : k;
    previewChapter = null;
    syncLegend();
    render();
    return;
  }
  const chipEl = ev.target.closest('.chip[data-n]');
  if (chipEl) pin(Number(chipEl.dataset.n));
});

panel.querySelectorAll('.leg').forEach(el => {
  const k = Number(el.dataset.ch);
  el.addEventListener('mouseenter', () => { previewChapter = k; render(); });
  el.addEventListener('mouseleave', () => { previewChapter = null; render(); });
});

document.getElementById('jump').addEventListener('submit', ev => {
  ev.preventDefault();
  const q = document.getElementById('q');
  const n = parseInt(q.value, 10);
  if (n >= 1 && n <= 264) {
    pin(n);
    q.blur();
  } else {
    q.classList.add('bad');
    setTimeout(() => q.classList.remove('bad'), 700);
  }
});

addEventListener('keydown', ev => {
  if (ev.key === 'Escape') clearPin();
});
"""


def build_html(svg, nodes, edges, meta):
    total = len(nodes)
    top = sorted((nd for nd in nodes if nd["in"] > 0),
                 key=lambda nd: (-nd["in"], nd["id"]))[:8]
    hub_chips = "".join(
        f'<button type="button" class="chip" data-n="{nd["id"]}">'
        f'<span class="dot" style="background:{chapter_color(nd["id"])}"></span>'
        f'<span>Art {nd["id"]}</span>'
        f'<span class="chip-v">{nd["in"]}</span></button>'
        for nd in top
    )
    legend = "".join(
        f'<button type="button" class="leg" data-ch="{k}" '
        f'title="Chapter {ch}: {esc(name)}">'
        f'<span class="dot" style="background:{COLORS[k]}"></span>'
        f'<span class="leg-num">{ch}</span>'
        f'<span class="leg-name">{esc(name)}</span></button>'
        for k, (ch, _lo, _hi, name) in enumerate(CHAPTERS)
    )
    chapter_index = {name: k for k, (_ch, _lo, _hi, name) in enumerate(CHAPTERS)}
    data = {
        "nodes": {str(nd["id"]): {"t": nd["title"],
                                  "c": chapter_index[nd["chapter"]],
                                  "i": nd["in"], "o": nd["out"]}
                  for nd in nodes},
        "edges": [[e["source"], e["target"]] for e in edges],
        "chapters": [[ch, lo, hi, name, COLORS[k]]
                     for k, (ch, lo, hi, name) in enumerate(CHAPTERS)],
    }
    blob = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    blob = blob.replace("</", "<\\/")

    panel = f"""
  <p class="kicker">The citation graph</p>
  <h1>The Constitution<br>of Kenya, 2010</h1>
  <p class="sub">Every thread is one article citing another. Hover to trace
  an article's references, click to pin it, or filter the wheel by chapter.</p>
  <div class="stats">
    <div class="stat"><b>{total}</b><span>articles</span></div>
    <div class="stat"><b>{len(edges)}</b><span>references between them</span></div>
    <div class="stat"><b>{meta["sources"]}</b><span>articles that cite another</span></div>
    <div class="stat"><b>{meta["cited"]}</b><span>articles cited by another</span></div>
  </div>
  <section>
    <h2>Most cited</h2>
    <div class="chips">{hub_chips}</div>
  </section>
  <section>
    <h2>Jump to an article<span>1&ndash;264</span></h2>
    <form id="jump"><input id="q" type="text" inputmode="numeric"
      pattern="[0-9]*" autocomplete="off" placeholder="Article number"
      aria-label="Article number"><button type="submit">Show</button></form>
  </section>
  <section id="detail" hidden>
    <div class="det-head">
      <div>
        <p class="det-kicker" id="det-ch">Chapter</p>
        <p class="det-num" id="det-num">Article</p>
        <p class="det-title" id="det-title"></p>
      </div>
      <button type="button" class="det-close" aria-label="Close">&times;</button>
    </div>
    <div class="det-rows">
      <div><h3 id="det-out-h">Cites</h3><div class="chips" id="det-out"></div></div>
      <div><h3 id="det-in-h">Cited by</h3><div class="chips" id="det-in"></div></div>
    </div>
  </section>
  <section>
    <h2>Chapters<span>hover to preview &middot; click to filter</span></h2>
    <div class="legend">{legend}</div>
  </section>
  <p class="foot">Each thread is a reference written in the body of the text,
  read from the PDF rather than checked by Lean.</p>
"""

    doc = (
        '<!doctype html>\n<html lang="en">\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<title>The Constitution of Kenya, 2010 \u2014 citation graph</title>\n'
        '<style>\n' + CSS + '\n</style>\n<body>\n<div id="app">\n'
        '<div id="stage">\n' + svg + '\n</div>\n'
        '<aside id="panel">\n' + panel + '\n</aside>\n</div>\n'
        '<div id="tip"></div>\n'
        '<script type="application/json" id="graph-data">' + blob
        + '</script>\n<script>\n' + JS + '\n</script>\n</html>\n'
    )
    return doc


def main():
    VIZ.mkdir(parents=True, exist_ok=True)
    nodes, edges = build()
    svg, meta = render_svg(nodes, edges)
    JSON_OUT.write_text(json.dumps(meta, indent=1), encoding="utf-8")
    SVG_OUT.write_text(svg + "\n", encoding="utf-8")
    HTML_OUT.write_text(build_html(svg, nodes, edges, meta), encoding="utf-8")
    print(f"{len(nodes)} articles, {len(edges)} directed references, "
          f"{meta['sources']} citing, {meta['cited']} cited, "
          f"{meta['isolated']} isolated")
    print(f"wrote viz/{JSON_OUT.name}, viz/{SVG_OUT.name} and {HTML_OUT.name}")


if __name__ == "__main__":
    main()
