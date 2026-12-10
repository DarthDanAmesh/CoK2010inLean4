#!/usr/bin/env python3
"""Audit the article bodies for figures the Lean model might have missed.

Four word/pattern scans, plus two structural checks:

  threshold     per cent, percent, half, quarter, two-thirds, majority
  supplemental  quorum, limit, minimum, maximum, quota, ratio, proportion,
                generations
  numeral       a line that begins with a numeral list marker ("12." or "12)")
  digit+unit    a digit next to a unit or percent sign ("7 days", "15%")

These are curated lists, not proofs: a figure phrased in words not listed will
be missed, and the scans read body slices, not tools/extract.py's anchors. A
hit is a prompt to read the clause, not a failure.

The default run scans the articles the model does not cover, found by reading
the article ids out of tools/extract.py. At completion that set is empty, so
the default run is the check that closed the corpus: an unmodelled article
holding a threshold, or a slice holding a second article header, would show up
here. `--all` runs the same scans over every article for a later audit;
`--article N` prints every hit in one slice with context.

The body is cut between the 264 body headers, as in tools/citemap.py, so a
truncated extractor anchor cannot hide a figure. Fails unless all 264 headers
are found.

Usage:
  python tools/scans.py              scan the unmodelled remainder (none today)
  python tools/scans.py --all        scan all 264 article slices
  python tools/scans.py --article 27 print Article 27's hits with context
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
CHAPTER = re.compile(r"^\s*CHAPTER\b")
LIST_MARKER = re.compile(r"^\s*\d{1,3}[.)]\s")

SCANS = {
    "threshold": re.compile(
        r"\b(?:per\s*cent|percent|half|quarter|two[\s-]*thirds?|majorit(?:y|ies))\b",
        re.I,
    ),
    "supplemental": re.compile(
        r"\b(?:quorums?|limits?|minimum|maximum|quota|ratios?|proportions?|generations?)\b",
        re.I,
    ),
    "digit+unit": re.compile(
        r"\b\d+\s*(?:%|per\s*cent\b|days?\b|weeks?\b|months?\b|years?\b)", re.I
    ),
}


def slices():
    """Article number -> (lines after the header, joined slice with header)."""
    raw = HEADER.sub(" ", "\n".join(p.get_text() for p in fitz.open(PDF)))
    lines = raw.splitlines()
    start = next(
        i for i, l in enumerate(lines) if l.strip().startswith("We, the people of Kenya")
    )
    end = next(
        i
        for i, l in enumerate(lines)
        if i > start and l.strip().startswith("FIRST SCHEDULE")
    )
    found, expected = {}, 1
    for i in range(start, end):
        m = BODY_HEADER.match(lines[i])
        if m and int(m.group(1)) == expected:
            found[expected] = i
            expected += 1
    if expected != 265:
        sys.exit(f"body headers stop at {expected - 1}, not 264")
    out = {}
    for n in range(1, 265):
        a = found[n]
        b = found.get(n + 1, end)
        body = lines[a + 1: b]
        out[n] = (body, " ".join(" ".join(lines[a: b]).split()))
    return out


def modelled_articles():
    ids = {int(x) for x in re.findall(r'"id": "art(\d+)"', EXTRACT.read_text(encoding="utf-8"))}
    return ids | {144, 145}  # quoted together from the "removal" passage


def article_hits(body_lines, text):
    """Scan name -> matched strings; `numeral` reads lines, not joined text."""
    found = {name: rx.findall(text) for name, rx in SCANS.items()}
    found["numeral"] = [l.strip() for l in body_lines if LIST_MARKER.match(l)]
    return found


def context(text, pattern, width=34):
    for m in pattern.finditer(text):
        a = max(0, m.start() - width)
        b = min(len(text), m.end() + width)
        yield m.group(0), " ".join(text[a:b].split())


def default_report(data):
    modelled = modelled_articles()
    missing = [n for n in range(1, 265) if n not in modelled]
    print(f"modelled {len(modelled)}, unmodelled {len(missing)}")
    for name in ("threshold", "supplemental", "numeral", "digit+unit"):
        total = articles = 0
        for n in missing:
            body, text = data[n]
            c = len(article_hits(body, text)[name])
            total += c
            articles += 1 if c else 0
        print(f"{name}: {total} hits in {articles} articles")

    doubled = []
    spilled = []
    for n in range(1, 265):
        body, _ = data[n]
        for line in body:
            m = BODY_HEADER.match(line)
            if m and 1 <= int(m.group(1)) <= 264:
                doubled.append(n)
                break
        if any(CHAPTER.match(l) for l in body):
            spilled.append(n)
    print(f"header doubling: {len(doubled)} slices hold a second article header")
    print(f"chapter spill: {len(spilled)} slices run into the next chapter heading"
          f" ({', '.join(str(n) for n in spilled)})")


def all_report(data):
    print("all 264 articles")
    for name in ("threshold", "supplemental", "numeral", "digit+unit"):
        per = {}
        for n in range(1, 265):
            body, text = data[n]
            c = len(article_hits(body, text)[name])
            if c:
                per[n] = c
        print(f"{name}: {sum(per.values())} hits in {len(per)} articles"
              + (": " + ", ".join(f"{n}({c})" for n, c in per.items()) if per else ""))


def one_report(data, n):
    body, text = data[n]
    print(f"Article {n}")
    for name, values in article_hits(body, text).items():
        print(f"{name}: {len(values)} hits")
        if name == "numeral":
            for v in values:
                print(f"  {v}")
        else:
            for value, snippet in context(text, SCANS[name]):
                print(f"  {value!r}: {snippet}")


def main():
    try:
        sys.stdout.reconfigure(errors="replace")  # the PDF's dashes and quotes
    except AttributeError:
        pass
    data = slices()
    if "--all" in sys.argv:
        all_report(data)
    elif "--article" in sys.argv:
        i = sys.argv.index("--article")
        if i + 1 == len(sys.argv) or not sys.argv[i + 1].isdigit():
            sys.exit("--article needs a number from 1 to 264")
        n = int(sys.argv[i + 1])
        if not 1 <= n <= 264:
            sys.exit(f"Article {n} is outside 1-264")
        one_report(data, n)
    else:
        default_report(data)


if __name__ == "__main__":
    main()
