#!/usr/bin/env python3
"""Check every pinned quotation against a second, independent extractor.

extract.py cuts the passages out of PyMuPDF's text layer. This tool re-extracts
the same PDF with pdftotext (a different library, its own layout heuristics)
and checks that, after the same fold, every start anchor, end anchor and
quotation in Source.lean is still present. A quotation that two independent
extractors both see is not an artefact of one library's line breaking.

What it proves: the words the Lean kernel pins exist in both extractions.
What it does not prove: the byte offsets. Extractors order lines and space
words differently, and an article can repeat its end anchor in more than one
clause, so a re-derived "passage" would not agree across libraries even when
every word does. The offsets in Source.lean therefore stay PyMuPDF's; this
tool re-runs the presence test, not the same arithmetic. It says nothing about
meaning, only that the characters are there.

One exception is spelled out rather than hidden: the First Schedule is a
two-column table, and pdftotext reads it in a different column order than
PyMuPDF. The model pins the 47 counties in PyMuPDF's reading order, so the
joined quotation is not a substring of the pdftotext text even though every
name is. The tool checks the names one by one for that article.

Exits non-zero if pdftotext is missing, the two extractions differ in length by
more than a tolerance (a sign the tool read a different document or dropped
pages), or any anchor or quotation is absent from the pdftotext text.

Usage: python tools/difftest.py [--verbose]
"""

import re
import shutil
import subprocess
import sys

import fitz

import extract

PDF = extract.PDF

# pdftotext prints the page number before the running header, so a lone number
# line is a page number; the header itself is removed as a substring because
# pdftotext can put it mid-sentence when a paragraph runs over a page break.
HEADER = re.compile(r"Constitution\s+of\s+Kenya,\s*2010")
PAGE_NUMBER = re.compile(r"^\s*\d{1,3}\s*$")
COUNTY_MARKER = re.compile(r"\d{1,2}\.\s*")


def pdftotext():
    tool = shutil.which("pdftotext")
    if not tool:
        sys.exit("pdftotext is not on PATH; install poppler or xpdf's pdftotext")
    run = subprocess.run([tool, "-enc", "UTF-8", str(PDF), "-"],
                         capture_output=True)
    if run.returncode != 0:
        sys.exit(f"pdftotext failed ({run.returncode}): "
                 f"{run.stderr.decode('utf-8', 'replace').strip()}")
    text = run.stdout.decode("utf-8", "replace")
    text = HEADER.sub(" ", text).replace("\x0c", "\n")
    lines = [l for l in text.splitlines() if not PAGE_NUMBER.match(l)]
    return " ".join(" ".join(lines).split())


def pymupdf_raw():
    """The PyMuPDF text, multi-line, header-stripped. The Fifth Schedule is a
    table that parse_schedule reads line by line, so it needs the raw lines.
    PyMuPDF puts the page number after the header, so extract.HEADER (which
    swallows the trailing number) is the right strip here, not the pdftotext
    one."""
    return extract.HEADER.sub(" ", "\n".join(p.get_text() for p in fitz.open(PDF)))


def county_names(quote):
    return [part.strip() for part in COUNTY_MARKER.split(quote) if part.strip()]


def main():
    verbose = "--verbose" in sys.argv
    try:
        sys.stdout.reconfigure(errors="replace")  # the PDF's dashes and quotes
    except AttributeError:
        pass

    other = pdftotext()
    folded = extract.fold(other)
    raw = pymupdf_raw()
    base_folded = extract.fold(" ".join(raw.replace("\ufffd", " ").split()))
    if not base_folded:
        sys.exit("PyMuPDF extraction is empty")
    ratio = len(folded) / len(base_folded)
    print(f"pymupdf {len(base_folded)} folded chars, "
          f"pdftotext {len(folded)} folded chars, ratio {ratio:.4f}")
    if not 0.95 <= ratio <= 1.05:
        sys.exit(f"the two extractions differ in size by {abs(1 - ratio):.1%}; "
                 "a page or a whole passage is missing")

    misses = []
    starts = ends = 0
    for art in extract.ARTICLES:
        if extract.fold(art["start"]) in folded:
            starts += 1
        else:
            misses.append((art["id"], "start", art["start"]))
        if extract.fold(art["end"]) in folded:
            ends += 1
        else:
            misses.append((art["id"], "end", art["end"]))
        for name, quote in art["quotes"]:
            if art["id"] == "first_schedule":
                bad = [n for n in county_names(quote)
                       if extract.fold(n) not in folded]
                if bad:
                    misses.append((art["id"], name,
                                   "missing county names: " + ", ".join(bad)))
            elif extract.fold(quote) not in folded:
                misses.append((art["id"], name, quote))

    s = raw.rfind(extract.SCHEDULE_START)
    e = raw.find(extract.SCHEDULE_END, s) if s >= 0 else -1
    if s < 0 or e < 0:
        sys.exit("Fifth Schedule slice not found in the PyMuPDF text")
    rows = extract.parse_schedule(raw[s:e])
    # pdftotext reflows this two-column table: several titles share a line and
    # the period words sit on the next one, and for a few rows the period is
    # dropped into the middle of the title ("...privileges and Three years
    # immunities..."). Check every row title is present after the period words
    # are removed from the folded stream, and that each period phrase occurs at
    # least as often as the model uses it. The title-to-period pairing is
    # PyMuPDF's reading order and is not re-checked here.
    periods = {}
    for row in rows:
        periods[row[2]] = periods.get(row[2], 0) + 1
    stripped = folded
    for period in sorted(periods, key=len, reverse=True):
        stripped = stripped.replace(extract.fold(period), "")
    for title, _months, _period, _raw_title in rows:
        if extract.fold(title) not in stripped:
            misses.append(("Fifth Schedule", title, title))
    for period, need in periods.items():
        have = folded.count(extract.fold(period))
        if have < need:
            misses.append(("Fifth Schedule", period, f"{have} < {need}"))

    quotes = sum(len(a["quotes"]) for a in extract.ARTICLES)
    print(f"anchors: {starts} start and {ends} end, of {len(extract.ARTICLES)} "
          f"passages")
    print(f"quotations: {quotes} article plus {len(rows)} schedule row")
    if misses:
        print(f"\n{len(misses)} absent from the pdftotext extraction:")
        for ident, name, text in misses:
            print(f"  {ident}/{name}: {text[:96]}")
        sys.exit(1)

    print("\nevery anchor and quotation is in both extractions")
    if verbose:
        first = next(a for a in extract.ARTICLES if a["id"] == "first_schedule")
        print(f"\nfirst_schedule: {len(county_names(first['quotes'][0][1]))} "
              "county names checked individually")
        print(f"fifth schedule: {len(rows)} rows checked")


if __name__ == "__main__":
    main()
