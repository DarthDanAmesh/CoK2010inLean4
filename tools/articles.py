#!/usr/bin/env python3
"""List all 264 articles and which of them the Lean model covers.

The PDF's table of contents prints Article 154 ("Secretary to the Cabinet") as
"153", a second row numbered 153. The body header is correct. This script
follows the TOC, renumbers a row that repeats its predecessor, and fails unless
the TOC and the body headers both yield exactly Articles 1 to 264.
"""

import re
import sys
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "kenya_english_constitution_of_2010.pdf"
EXTRACT = Path(__file__).resolve().parent / "extract.py"

TOC_ROW = re.compile(r"^(\d{1,3})\W+(.*?)\s*$")
BODY_HEADER = re.compile(r"^\s*(\d{1,3})\.\s")


def toc_articles(lines, start, end):
    rows, expected, corrected = [], 1, []
    for line in lines[start:end]:
        m = TOC_ROW.match(line)
        if not m:
            continue
        n, title = int(m.group(1)), m.group(2).strip()
        if n == expected:
            pass
        elif n == expected - 1 and n > 0:
            corrected.append((n, expected, title))
            n = expected
        elif n != expected:
            sys.exit(f"TOC: Article {n} {title!r} where {expected} was due")
        rows.append((n, title))
        expected = n + 1
    return rows, corrected


def body_articles(lines, start, end):
    found, last, expected = {}, start, 1
    for i in range(start, end):
        m = BODY_HEADER.match(lines[i])
        if not m:
            continue
        n = int(m.group(1))
        if n != expected:
            continue
        title = lines[i - 1].strip().rstrip(".") if i > 0 else ""
        found[n] = title
        last, expected = i, n + 1
    return found


def main():
    doc = fitz.open(PDF)
    text = "\n".join(p.get_text() for p in doc)
    text = re.sub(r"Constitution of Kenya, 2010\s*\d+\s*\n", "\n", text)
    lines = text.splitlines()

    toc_start = next(i for i, l in enumerate(lines) if l.strip() == "ARRANGEMENT OF ARTICLES")
    toc_end = max(i for i, l in enumerate(lines) if l.strip() == "PREAMBLE")
    preamble = next(i for i, l in enumerate(lines) if l.strip().startswith("We, the people of Kenya"))
    body_end = next(i for i, l in enumerate(lines) if i > preamble and l.strip().startswith("FIRST SCHEDULE"))

    rows, corrected = toc_articles(lines, toc_start, toc_end)
    body = body_articles(lines, preamble, body_end)

    want = set(range(1, 265))
    if {n for n, _ in rows} != want:
        sys.exit(f"TOC covers {len(rows)} articles, not 1-264")
    if set(body) != want:
        sys.exit(f"body headers cover {len(body)} articles, not 1-264")

    modelled = {int(x) for x in re.findall(r'"id": "art(\d+)"', EXTRACT.read_text(encoding="utf-8"))}
    modelled |= {144, 145}

    for n, replaced, title in corrected:
        print(f"TOC misprint: row {n} {title!r} read as Article {replaced}")
    print(f"{len(rows)} articles in the TOC, {len(body)} headers in the body; "
          f"{len(modelled)} modelled, {264 - len(modelled)} not")
    for n, title in rows:
        mark = "modelled" if n in modelled else "       "
        print(f"{n:3d} {mark}  {title}")


if __name__ == "__main__":
    main()
