# The Constitution of Kenya, 2010, as checkable arithmetic

Lean 4 definitions of the figures the Constitution states in words, each tied
to a quotation that Lean proves stands in the enacted text. The design follows
[Leanvidhan](https://github.com/Kuberwastaken/leanvidhan) (India's Constitution
in Lean, Apache-2.0).

The source is `../kenya_english_constitution_of_2010.pdf`, the Laws of Kenya
text in force from 27 August 2010 (211 pages, 55,372 words), pinned by SHA-256.
The Swahili PDF in the repository root is the 6 May 2010 draft for approval, so
it is not used here.

## What is modelled

| Article | Rule | Lean |
|---|---|---|
| 97(1) | 290 constituency + 47 county women + 12 nominees | `NationalAssembly`, `na_members` = 349 |
| 98(1) | 47 elected + 16 women + 2 youth + 2 disability | `Senate`, `senate_members` = 67 |
| 27(8), 81(b) | not more than two-thirds of one gender | `cap`, `Balanced`, `na_cap` = 232, `senate_cap` = 44 |
| 121 | quorum 50 / 15 | `naQuorum`, `senateQuorum` |
| 115(1), (6) | 14 days to assent, refer, or be taken to assent | `assentWindow`, `daysToForce .deemed` = 35 |
| 115(4), (5) | two-thirds override, 7-day re-submission, 7-day assent | `na_override` = 233, `senate_override` = 32 |
| 116(1), (2) | publication in 7 days, in force on the 14th day after | `publicationWindow`, `commencementDelay` |
| 101(4), (5) | 21-day notice, 90-day by-election, 3-month blackout | `noticeWindow`, `byElectionWindow` |
| 138(1)-(4) | one nominee is elected; otherwise a poll, won on a majority and a spread | `HasMajority`, `majorityThreshold`, `HasSpread`, `spread_iff_24` |
| 138(5)-(10) | runoff in 30 days, top two unless tied; new election in 60; result in 7 | `Contests`, `RunoffWinner`, `RunoffDeadline`, `CancellationDeadline` |
| 203(2) | counties receive not less than 15% | `countyShareFloor` |
| 204(1) | one half per cent to the Equalisation Fund | `equalisationFloor` |
| 261(1) | required laws within the Fifth Schedule's periods | `schedule`, `count` = 49 |
| 261(2), (3) | one extension, of at most a year, once, on two-thirds | `Clock`, `extend_gives_a_year` |
| 261(8), (9) | a new Parliament runs the periods again | `Clock.restart`, `restart_rearms` |
| Fifth Schedule | 49 rows at 1, 1.5, 2, 3, 4 and 5 years | `countWith`, `longest` = 60 |
| 263 | in force on promulgation or 14 days after the Gazette | `effectiveDate` |

`lake build` prints the model's own report:

```
National Assembly: 349 members, one gender at most 232, at least 117
Senate: 67 members, one gender at most 44, at least 23
Quorum: 50 of 349 (14%), 15 of 67 (22%)
Receipt to law: assent 35 days, override 49 days
Two-thirds: 233 in the Assembly, 32 Senate delegations
Counties at 1,000,000,000,000: 150000000000, Equalisation Fund: 5000000000
Fifth Schedule: 49 items, longest 60 months; 12m x16, 18m x5, 24m x9,
  36m x4, 48m x8, 60m x7
Latest deadline after the once-only year: 72 months
Article 138: a majority of 1000 votes is 501; a spread is 24 of 47 counties
Windows: runoff 30 days, cancelled election 60 days, result declared 7 days
```

## How the source is pinned

`tools/extract.py` cuts each article out of the PDF's text layer after removing
the running headers, folds it to letters, digits and parentheses, records where
each quotation sits, and writes `Kenya/Source.lean`. It refuses to run if the
PDF digest, an anchor or a quotation has moved. Lean then proves, for each
quote, that it stands at the recorded offset:

```lean
theorem art97_constituencies :
    art97.has 32 (law!"two hundred and ninety members, each elected by the
      registered voters of single member constituencies").fold = true := by decide
```

47 such theorems for the articles and 49 for the Fifth Schedule's rows: 96 in
all. The `Text` type stores the passage as one base-256 natural number, so the
check is one division and one comparison in the kernel — no Mathlib, no axioms,
no `sorry`.

The schedule's rows are cut from the table the same way. Each theorem quotes the
title and the printed period ("Five years", "18 months") exactly as they stand
in the table, so "five years" becomes 60 months in the model but the quotation
proves the words. The table's repeated column headings are skipped; the row that
wraps across a page break ("… and" / "18 months") is quoted with its conjunction
verbatim.

## What the checks prove, and what they do not

- They prove that every figure used in the model appears, letter for letter, in
  a passage that is itself a contiguous run of the PDF's text after headers are
  removed. Case, spaces and punctuation are not compared.
- The PDF-to-passage step runs in Python (`tools/extract.py`), not Lean. A
  defect in that script is not caught by the kernel; the digest pin catches a
  different PDF, and the anchor/quotation checks catch drift, nothing more.
- Legal meaning is not modelled. The file formalises the arithmetic and the
  statutory clocks, not the doctrines courts read into the words.
- The `amended` route in `daysToForce` is a floor, not a bound: Parliament's
  reconsideration under 115(2)(a) has no clock in Article 115.
- Article 101(5) says "three months", not ninety days. The model records three
  months; it does not decide whether a given date falls inside the blackout.
- Calendar arithmetic (weekends, Gazette publication dates) is out of scope;
  days are plain natural numbers.
- The Assembly's 349 excludes the Speaker, who is ex officio. Counting the
  Speaker (350) moves the cap to 233 and the floor to 117, which is why both
  figures are stated as separate theorems.
- Every quotation and counting theorem depends on no axioms at all
  (`#print axioms` confirms). The `omega` proofs use Lean's `propext` and
  `Quot.sound`, and `cap_iff` also `Classical.choice`. No Mathlib, no `sorry`.
- The schedule's months are the extractor's reading of the printed period
  ("Five years" becomes 60). The kernel checks the words, not the multiplication.
- Article 261's later stages are conditions on courts and the President. The
  model has the `restart` transition but does not decide when a court would
  order it, nor whether a dissolution follows.
- A `Clock` counts months from a start date. It does not convert them to
  calendar dates, and `rounds` is a counter, not a limit on how often 261(8)
  can recur.
- Article 138's model takes each county's tally as given. It does not judge
  whether a count is valid (that is 140's petition), and it leaves out 141's
  first-Tuesday rule, which is calendar arithmetic.
- The runoff model carries counts, not candidates: `Contests` and
  `RunoffWinner` work on a list of tallies, so two candidates with the same
  count are indistinguishable, which is what clause (6) actually says.
- "More than half" and "a quarter" are the integer forms `2 * for > cast` and
  `4 * got ≥ cast`: `short_by_one_at_463`, `exact_half_plus_one_at_463`, and the
  five-vote quarter. `HasSpread` requires a complete 47-county list, so a
  partial list cannot pass it.

## Build

Requires [elan](https://leanprover.github.io/lean4/elan/) and Lean 4.36
(`lean-toolchain` pins it).

```
cd constitution
lake build
```

Regenerate the source module from the PDF (needs PyMuPDF):

```
python tools/extract.py
lake build
```

## Layout

```
constitution/
  lean-toolchain            Lean 4.36
  lakefile.toml             library `Kenya`
  Kenya.lean                root import
  Kenya/Text.lean           base-256 Text, `law!`, `fold`, `has`
  Kenya/Source.lean         GENERATED from the PDF by tools/extract.py,
                            96 quotation theorems
  Kenya/Constitution.lean   members, caps, quorum, clocks, revenue floors,
                            28 theorems
  Kenya/Election.lean       the presidential vote, spread, runoff and clocks,
                            18 theorems
  Kenya/Schedule.lean       Fifth Schedule counts and the 261 clock,
                            21 theorems
  tools/extract.py          PDF -> Source.lean, with the SHA-256 pin
```

## Design note

`Kenya/Text.lean` follows Leanvidhan's kernel: a passage is a natural number in
base 256, `law!"..."` elaborates the string to that number, and `fold` drops
everything but letters, digits and parentheses. The reason is the same: a
quotation check becomes arithmetic the kernel can do, however long the article.
