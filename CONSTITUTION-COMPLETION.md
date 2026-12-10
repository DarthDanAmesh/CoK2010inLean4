# Constitution of Kenya, 2010 — formalisation complete

**Status:** complete, 2026-12-10.

This repository is a Lean 4 library (`Kenya`) that turns the figures the
Constitution of Kenya, 2010 states in words into definitions whose arithmetic
the kernel checks, each number tied to a quotation that Lean proves stands in
the enacted text, letter for letter. The source is
`kenya_english_constitution_of_2010.pdf` (211 pages, 55,372 words), pinned by
SHA-256
`b6ae15e0ee1f6f8b727df0aa28a4d128d2d305b5921bd6d9e42e07322c5c5c69`.

The design follows [Leanvidhan](https://github.com/Kuberwastaken/leanvidhan)
(India's Constitution in Lean, Apache-2.0).

## What is complete

- **All 264 articles are in the model.** Every article has at least one
  quotation checked in the kernel. The articles that state a figure or a closed
  lettered list also have the arithmetic or the count proved: seats, quorums,
  two-thirds caps and floors, assent and publication clocks, by-election
  deadlines, constituency margins, revenue floors, transitional periods.
- **1100 quotation theorems** in the generated `Kenya/Source.lean`: 1016 for
  the body articles, 49 for the Fifth Schedule's rows, 17 for the Sixth
  Schedule, 17 for Articles 144-145, and 1 for the First Schedule's 47 county
  names.
- **526 model theorems** across the thematic modules, including the
  stated-versus-delegated framework in `Kenya/Structure.lean`.
- **1626 theorems in all**, built by `lake build` in 54 jobs with Lean 4.36, no
  Mathlib and no `sorry`.

The image at the top of `README.md` is the 264 articles as a
citation graph: 130 distinct references among them, 75 articles that cite
another and 83 that are cited. `tools/citegraph.py` regenerates it from the
PDF; the reference parsing is Python, not Lean, and it draws article-to-article
edges only.

## Verification, re-run at completion

```
lake build                     # Build completed successfully (54 jobs).
python tools/articles.py       # modelled 264, unmodelled 0
python tools/citemap.py        # 0 unmodelled sources, 0 unresolved edges
python tools/scans.py          # 0 unmodelled; 0 hits; 0 doubled headers
python tools/difftest.py       # 265 passages and 1100 quotations in both extractors
```

`tools/difftest.py` re-extracts the PDF with `pdftotext`, an independent text
library, and finds every start anchor, end anchor and quotation that the Lean
model pins present there too, so no quotation depends on PyMuPDF's layout
heuristics alone. It compares presence, not offsets: an article can repeat its
end anchor, and the First and Fifth Schedules are two-column tables that the two
libraries reflow in different orders, so those are checked row by row. The
offsets in `Source.lean` remain PyMuPDF's.

The citation map and the word-list scans were aimed at the articles still
unmodelled at each stage; with none left the four scans return nothing.
`tools/scans.py` is kept so that claim can be re-run: its default mode scans the
unmodelled remainder, `--all` applies the same scans to every article, and
`--article N` prints one slice's hits with context. That is a consistency
check, not a proof that no figure was missed — the scans are curated lists and
read body slices, not the extractor's anchors.

Axiom hygiene: the quotation theorems and almost all `by decide` counting
theorems depend on no axioms (`#print axioms` confirms). The handful of
exceptions — `no_county_is_listed_twice` via `Classical.choice`, and the `omega`
lemmas via `propext` and `Quot.sound`, some also `Classical.choice` — are named
in `README.md`.

## Layout

| Module | Subject | Theorems |
|---|---|---|
| `Kenya/Text.lean` | base-256 `Text`, `law!`, `fold`, `has` | 0 |
| `Kenya/Structure.lean` | stated versus delegated figures | 2 |
| `Kenya/Source.lean` | generated quotation theorems | 1100 |
| `Kenya/Constitution.lean` | members, caps, quorum, clocks, revenue floors, opening chapters | 44 |
| `Kenya/Boundaries.lean` | Article 89: seats, review gaps, margins, quota | 16 |
| `Kenya/Election.lean` | presidential vote, spread, runoff and clocks | 18 |
| `Kenya/Representation.lean` | candidacy, majorities, Senate, party leaders, Bill routing | 24 |
| `Kenya/Parliament.lean` | elections law, parties, the two Houses, officers | 19 |
| `Kenya/Removal.lean` | Articles 144-145: thresholds, tribunal, clocks | 25 |
| `Kenya/Executive.lean` | Articles 129-158: President, Cabinet, DPP | 41 |
| `Kenya/Judiciary.lean` | Articles 159-173: courts, judges, the JSC | 41 |
| `Kenya/Rights.lean` | Articles 19-59 and 70: the Bill of Rights and the environmental right | 66 |
| `Kenya/Citizenship.lean` | Articles 14, 15, 17 | 9 |
| `Kenya/Land.lean` | Chapter Five: land and environment | 17 |
| `Kenya/Ethics.lean` | Chapter Six: leadership and integrity | 8 |
| `Kenya/Counties.lean` | First Schedule: the 47 counties | 4 |
| `Kenya/County.lean` | Articles 177, 197: special seats | 18 |
| `Kenya/Devolution.lean` | Articles 174-196 | 39 |
| `Kenya/Finance.lean` | Articles 201-233 | 43 |
| `Kenya/PublicService.lean` | Articles 234-237 | 6 |
| `Kenya/Security.lean` | Articles 238-244, 247 | 8 |
| `Kenya/Commissions.lean` | Articles 241, 246 and the Chapter Fifteen frame 248-254 | 21 |
| `Kenya/Amendment.lean` | Articles 255-258 | 14 |
| `Kenya/Transition.lean` | Articles 262, 264, Sixth Schedule | 13 |
| `Kenya/Schedule.lean` | Fifth Schedule counts and the Article 261 clock | 21 |
| `Kenya/Interpretation.lean` | Articles 259, 260: days, ages, financial year | 9 |

## How coverage was decided

- A closed lettered list is counted at the level the clause enumerates; nested
  lists are quoted but not added.
- Prose lists of named things are counted only where the text names a definite
  set (e.g. 108(1)'s two leaders, 120(1)'s three languages).
- Lists introduced by "including" or "in particular" are quoted without a
  count, because they are open.
- A figure the Constitution hands to legislation is a `Figure.delegated`, not a
  number: 68(2)(c)(i)'s acreages carry no value.
- Every other article is quotation coverage only: the clauses are pinned, but
  there is no number to prove.

## What the model does not claim

- That the English text has a single legal meaning. The model formalises the
  arithmetic and the statutory clocks, not the doctrines courts read into them.
- That the PDF-to-passage step is verified by Lean. It runs in Python
  (`tools/extract.py`); the digest pin and the anchor/quotation checks catch a
  different PDF or drift, nothing more. `tools/difftest.py` re-extracts with
  `pdftotext` and finds every quotation there too, so a defect would have to
  fool two independent extractors; it does not verify the offsets.
- Calendar arithmetic: days are natural numbers, not dates; weekday rules
  (Article 141's first Tuesday, 101(1)'s second Tuesday) are pinned in the text
  but not computed.
- The Second to Fourth Schedules (national symbols, oaths, the distribution of
  functions) are outside the model. The First, Fifth and Sixth are covered.
- That the word-list scans prove completeness. They are consistency checks over
  a curated vocabulary.

## Reproducing

Requires [elan](https://leanprover.github.io/lean4/elan/) with Lean 4.36
(`lean-toolchain` pins it), PyMuPDF to regenerate the source module, and
`pdftotext` to run the differential check.

```
lake build
```

```
python tools/extract.py   # PDF -> Kenya/Source.lean, refuses on digest/anchor drift
lake build
python tools/articles.py  # all 264 articles; fails unless the TOC and headers agree
python tools/citemap.py   # cross-reference edges, cycles, write order
python tools/scans.py     # the word-list audits; --all scans every article
python tools/difftest.py  # every quotation present in a second extractor too
python tools/citegraph.py # the citation graph -> viz/ (README image)
```

`README.md` holds the full account: every model-table row, every
build-report line, and the per-article notes on what is counted and what is
quoted only.
