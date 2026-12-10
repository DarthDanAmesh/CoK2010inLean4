#!/usr/bin/env python3
"""Map the references among the articles the Lean model does not cover.

Edges are "source cites target" for any Article reference in the source's body.
A reference to a modelled article is already resolved; a reference to an
unmodelled one is a dependency. A cycle is collapsed to one component, since
articles that cite each other have to be written together.

The body is cut between the 264 body headers, not at extract.py's anchors, so a
truncated anchor cannot lose an edge. Fails unless all 264 headers are found.

Usage: python tools/citemap.py [--edges]   (--edges prints every unresolved edge)
"""

import re
import sys
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "kenya_english_constitution_of_2010.pdf"
EXTRACT = Path(__file__).resolve().parent / "extract.py"

HEADER = re.compile(r"Constitution\s+of\s+Kenya,\s*2010\s+\d+")
BODY_HEADER = re.compile(r"^\s*(\d{1,3})\.\s")
ARTICLE = re.compile(r"\bArticles?\s+(\d{1,3})")


def body():
    raw = "\n".join(p.get_text() for p in fitz.open(PDF))
    raw = HEADER.sub(" ", raw)
    lines = raw.splitlines()
    start = next(i for i, l in enumerate(lines) if l.strip().startswith("We, the people of Kenya"))
    end = next(i for i, l in enumerate(lines) if i > start and l.strip().startswith("FIRST SCHEDULE"))
    found, expected = {}, 1
    for i in range(start, end):
        m = BODY_HEADER.match(lines[i])
        if m and int(m.group(1)) == expected:
            found[expected] = i
            expected += 1
    if expected != 265:
        sys.exit(f"body headers stop at {expected - 1}, not 264")
    return {
        n: " ".join(" ".join(lines[found[n]: found.get(n + 1, end)]).split())
        for n in range(1, 265)
    }


def refs(article, text):
    """(target, snippet) for each Article reference in one article's body."""
    out = []
    for m in ARTICLE.finditer(text):
        seg = text[m.end(): m.end() + 90]
        seg = re.split(r"\.\s", seg)[0]
        a, b = m.start(), m.end() + len(seg)
        snippet = text[a:b]
        targets = []
        for mm in re.finditer(r"(?<!\()(?<![\d])\b(\d{1,3})\b", seg):
            n = int(mm.group(1))
            if 1 <= n <= 264:
                targets.append(n)
        targets.append(int(m.group(1)))
        for t in targets:
            out.append((t, snippet))
    return out


def main():
    print_edges = "--edges" in sys.argv
    text = body()
    modelled = {int(x) for x in re.findall(r'"id": "art(\d+)"', EXTRACT.read_text(encoding="utf-8"))}
    modelled |= {144, 145}
    missing = [n for n in range(1, 265) if n not in modelled]

    edges = {}
    for n in missing:
        seen = {}
        for t, snippet in refs(n, text[n]):
            if not 1 <= t <= 264:
                sys.exit(f"Article {n} references {t}, outside 1-264")
            if t not in seen:
                seen[t] = snippet
        edges[n] = seen

    into_modelled = sum(1 for n in missing for t in edges[n] if t in modelled)
    into_missing = sum(1 for n in missing for t in edges[n] if t not in modelled)
    sources = sum(1 for n in missing if edges[n])
    leaves = sum(1 for n in missing if not edges[n])
    print(f"modelled {len(modelled)}, unmodelled {len(missing)}")
    print(f"references: {sources} sources, {leaves} without any Article reference")
    print(f"edges into modelled text {into_modelled}, into unmodelled text {into_missing}")
    print()
    print(f"the {into_missing} unresolved edges:")
    for n in missing:
        for t in sorted(edges[n]):
            if t not in modelled:
                print(f"  {n:3d} -> {t:3d}  {edges[n][t][:96]}")
    if print_edges:
        print()
        print("every reference from an unmodelled article:")
        for n in missing:
            for t in sorted(edges[n]):
                tag = "modelled" if t in modelled else "open"
                print(f"  {n:3d} -> {t:3d} {tag:8s}  {edges[n][t][:96]}")

    # Strongly connected components among the unmodelled, Tarjan.
    index, low, on, stack, comps = {}, {}, set(), [], []
    counter = [0]

    def strong(v):
        index[v] = low[v] = counter[0]
        counter[0] += 1
        stack.append(v)
        on.add(v)
        for w in sorted(edges[v]):
            if w not in edges:
                continue
            if w not in index:
                strong(w)
                low[v] = min(low[v], low[w])
            elif w in on:
                low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            comp = []
            while True:
                w = stack.pop()
                on.discard(w)
                comp.append(w)
                if w == v:
                    break
            comps.append(sorted(comp))

    for n in missing:
        if n not in index:
            strong(n)
    comp_of = {n: i for i, c in enumerate(comps) for n in c}
    print()
    print("components that must be written together:")
    for c in comps:
        if len(c) > 1:
            print("  " + ", ".join(str(x) for x in c))
    if all(len(c) == 1 for c in comps):
        print("  none")

    # Level: 0 means free of unresolved dependencies.
    level = {}

    def depth(v):
        if v in level:
            return level[v]
        level[v] = 0
        best = 0
        for w in sorted(edges[v]):
            if w in edges:
                if comp_of[w] == comp_of[v]:
                    continue
                best = max(best, depth(w) + 1)
        level[v] = best
        return best

    for n in missing:
        depth(n)
    layers = {}
    for n in missing:
        layers.setdefault(level[n], []).append(n)
    print()
    print("write order, dependencies first:")
    for k in sorted(layers):
        print(f"  level {k} ({len(layers[k])}): " + ", ".join(str(x) for x in sorted(layers[k])))


if __name__ == "__main__":
    main()
