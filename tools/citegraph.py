#!/usr/bin/env python3
"""Export the article-to-article citation graph and render it as a chord diagram.

Edges are "source cites target": a reference such as "Articles 109 to 113" or
"Article 204, 206 and 207" in an article's body becomes a directed edge to each
article named, ranges expanded inclusively. Self-references are dropped. The
body is cut between the 264 body headers, as in tools/citemap.py, and the
chapter of each article comes from the CHAPTER heading that precedes it, read
from the same text. The Fifth and Sixth Schedules cite articles too, but they
are not articles, so their edges are out of this graph; the caption says so.

Writes three files under viz/:
  citation-graph.json   the nodes (id, chapter, title, in/out degree) and edges
  citation-graph.svg    a self-contained chord diagram, 2600x1700
  citation-graph.html   the SVG inlined with hover-to-highlight and a tooltip

The SVG is deterministic: same PDF, same strings, so a screenshot of the HTML
reproduces the committed image. Run `python tools/citegraph.py` after a change
to the PDF or the parser, then screenshot viz/citation-graph.html.

Usage: python tools/citegraph.py
"""

import html
import json
import math
import re
import sys
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "kenya_english_constitution_of_2010.pdf"
HERE = Path(__file__).resolve().parents[1]
VIZ = HERE / "viz"
JSON_OUT = VIZ / "citation-graph.json"
SVG_OUT = VIZ / "citation-graph.svg"
HTML_OUT = VIZ / "citation-graph.html"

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
    return arts, nodes, edges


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


def render_svg(arts, nodes, edges):
    W, H = 2600, 1700
    cx, cy, R = 880, 900, 690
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
        "</defs>",
        f'<rect width="{W}" height="{H}" fill="url(#bg)"/>',
    ]

    # rim chapter arcs
    d = math.pi / 264
    for k, (ch, lo, hi, name) in enumerate(CHAPTERS):
        a0, a1 = angle(lo) - d, angle(hi) + d
        x0, y0 = cx + R * math.cos(a0), cy + R * math.sin(a0)
        x1, y1 = cx + R * math.cos(a1), cy + R * math.sin(a1)
        large = 1 if (a1 - a0) > math.pi else 0
        out.append(
            f'<path d="M {x0:.2f} {y0:.2f} A {R} {R} 0 {large} 1 {x1:.2f} {y1:.2f}" '
            f'fill="none" stroke="{COLORS[k]}" stroke-width="13" '
            f'stroke-linecap="round" opacity="0.95"/>'
        )

    # chords
    for e in edges:
        s, t = e["source"], e["target"]
        x1, y1 = point(s, R, cx, cy)
        x2, y2 = point(t, R, cx, cy)
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        qx, qy = cx + 0.5 * (mx - cx), cy + 0.5 * (my - cy)
        out.append(
            f'<path class="edge e{s} e{t}" data-s="{s}" data-t="{t}" '
            f'd="M {x1:.2f} {y1:.2f} Q {qx:.2f} {qy:.2f} {x2:.2f} {y2:.2f}" '
            f'fill="none" stroke="{chapter_color(s)}" stroke-width="1.6" '
            f'opacity="0.38"/>'
        )

    # nodes
    for nd in nodes:
        n = nd["id"]
        x, y = point(n, R, cx, cy)
        r = 2.6 + 1.7 * math.sqrt(indeg[n])
        out.append(
            f'<circle class="node n{n}" data-n="{n}" cx="{x:.2f}" cy="{y:.2f}" '
            f'r="{r:.2f}" fill="{chapter_color(n)}" stroke="#0a0e14" '
            f'stroke-width="1"/>'
        )

    hubs = sorted((nd for nd in nodes if nd["in"] > 0),
                  key=lambda nd: (-nd["in"], nd["id"]))

    # title panel
    out += [
        f'<text x="1780" y="188" font-size="62" fill="#f2f5fa">The Constitution</text>',
        f'<text x="1780" y="258" font-size="62" fill="#f2f5fa">of Kenya, 2010</text>',
        f'<text x="1782" y="318" font-size="29" fill="#8fa2bc">'
        f'a graph of how its articles cite each other</text>',
        '<line x1="1780" y1="356" x2="2520" y2="356" stroke="#2a3648"/>',
    ]

    # at-a-glance numbers
    glance = [(f"{len(nodes)}", "articles in the model"),
              (f"{len(edges)}", "distinct references between them"),
              (f"{sources}", "articles that cite another"),
              (f"{cited}", "articles cited by another")]
    for i, (num, label) in enumerate(glance):
        y = 430 + i * 92
        out.append(f'<text x="1780" y="{y}" font-size="66" fill="#f2f5fa" '
                   f'font-family="Georgia, serif">{num}</text>')
        out.append(f'<text x="{1780 + 34 * len(num) + 24}" y="{y}" font-size="27" '
                   f'fill="#9fb0c8">{esc(label)}</text>')

    out.append('<line x1="1780" y1="790" x2="2520" y2="790" stroke="#2a3648"/>')
    out.append('<text x="1780" y="840" font-size="27" fill="#8fa2bc" '
               'letter-spacing="2">CHAPTERS</text>')
    for k, (ch, lo, hi, name) in enumerate(CHAPTERS):
        col, row = k // 9, k % 9
        x = 1780 + col * 380
        y = 892 + row * 42
        out.append(f'<rect x="{x}" y="{y - 17}" width="20" height="20" rx="4" '
                   f'fill="{COLORS[k]}"/>')
        out.append(f'<text x="{x + 30}" y="{y}" font-size="22" fill="#c8d4e6">'
                   f'{ch} {esc(name)}</text>')

    out.append('<line x1="1780" y1="1300" x2="2520" y2="1300" stroke="#2a3648"/>')
    out.append('<text x="1780" y="1350" font-size="27" fill="#8fa2bc" '
               'letter-spacing="2">MOST CITED</text>')
    top = hubs[:7]
    for i, nd in enumerate(top):
        y = 1402 + i * 42
        color = chapter_color(nd["id"])
        title = nd["title"]
        if len(title) > 52:
            title = title[:51].rstrip() + "\u2026"
        out.append(f'<circle cx="1793" cy="{y - 8}" r="7" fill="{color}"/>')
        out.append(f'<text x="1812" y="{y}" font-size="22" fill="#e6ecf5">'
                   f'{nd["id"]}</text>')
        out.append(f'<text x="1866" y="{y}" font-size="21" fill="#c0ccdd">'
                   f'{esc(title)}</text>')
        out.append(f'<text x="2520" y="{y}" font-size="22" text-anchor="end" '
                   f'fill="{color}">{nd["in"]}</text>')

    out.append(
        f'<text x="{cx}" y="1648" text-anchor="middle" font-size="21" '
        f'fill="#7d8ea6">each dot is an article, clockwise from 1; each thread '
        f'is a citation, coloured by the citing chapter \u00b7 schedule '
        f'references are not shown</text>'
    )

    out.append("</svg>")
    return "\n".join(out), {"nodes": nodes, "edges": edges,
                            "cited": cited, "isolated": isolated,
                            "sources": sources}


def build_html(svg):
    return f"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<title>Constitution of Kenya, 2010 - citation graph</title>
<style>
  html, body {{ margin: 0; background: #0a0e14; }}
  #wrap {{ position: relative; width: 2600px; height: 1700px; }}
  svg {{ display: block; }}
  #tip {{ position: absolute; pointer-events: none; padding: 8px 12px;
         background: #f2f5fa; color: #10161f; font: 15px/1.4 system-ui, sans-serif;
         border-radius: 6px; opacity: 0; transform: translate(-50%, -130%);
         transition: opacity .08s; white-space: nowrap; }}
  .node {{ cursor: pointer; }}
  svg.dim .edge {{ opacity: 0.05 !important; }}
  svg.dim .edge.hot {{ opacity: 0.95 !important; stroke-width: 2.4; }}
  svg.dim .node {{ opacity: 0.25; }}
  svg.dim .node.hot {{ opacity: 1; }}
</style>
<div id="wrap">
{svg}
<div id="tip"></div>
</div>
<script>
const svg = document.querySelector('svg');
const tip = document.getElementById('tip');
const nodes = [...svg.querySelectorAll('.node')];
const edges = [...svg.querySelectorAll('.edge')];
nodes.forEach(node => {{
  node.addEventListener('mousemove', ev => {{
    const n = node.dataset.n;
    svg.classList.add('dim');
    nodes.forEach(o => o.classList.toggle('hot', o === node));
    edges.forEach(e => e.classList.toggle('hot', e.classList.contains('e' + n)));
    tip.textContent = 'Article ' + n;
    tip.style.left = ev.clientX + 'px';
    tip.style.top = ev.clientY + 'px';
    tip.style.opacity = 1;
  }});
  node.addEventListener('mouseleave', () => {{
    svg.classList.remove('dim');
    nodes.forEach(o => o.classList.remove('hot'));
    edges.forEach(e => e.classList.remove('hot'));
    tip.style.opacity = 0;
  }});
}});
edges.forEach(edge => {{
  edge.addEventListener('mousemove', ev => {{
    tip.textContent = 'Article ' + edge.dataset.s + ' \\u2192 Article ' + edge.dataset.t;
    tip.style.left = ev.clientX + 'px';
    tip.style.top = ev.clientY + 'px';
    tip.style.opacity = 1;
  }});
  edge.addEventListener('mouseleave', () => {{ tip.style.opacity = 0; }});
}});
</script>
</html>
"""


def main():
    VIZ.mkdir(parents=True, exist_ok=True)
    arts, nodes, edges = build()
    svg, meta = render_svg(arts, nodes, edges)
    JSON_OUT.write_text(json.dumps(meta, indent=1), encoding="utf-8")
    SVG_OUT.write_text(svg + "\n", encoding="utf-8")
    HTML_OUT.write_text(build_html(svg), encoding="utf-8")
    print(f"{len(nodes)} articles, {len(edges)} directed references, "
          f"{meta['sources']} citing, {meta['cited']} cited, "
          f"{meta['isolated']} isolated")
    print(f"wrote {JSON_OUT.name}, {SVG_OUT.name}, {HTML_OUT.name} under viz/")


if __name__ == "__main__":
    main()
