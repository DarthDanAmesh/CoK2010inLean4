#!/usr/bin/env python3
"""Regenerate Kenya/Source.lean from the Constitution PDF.

Every passage is cut out of the PDF's text layer after removing the running
headers, so the Lean file cannot drift from the source. Quotations are then
located in the folded passage and recorded with their byte offsets; Lean
re-checks each one.

Exits non-zero if the PDF digest is not the pinned one, an anchor is missing,
or a quotation does not occur.
"""

import hashlib
import re
import sys
from pathlib import Path

import fitz

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "kenya_english_constitution_of_2010.pdf"
OUT = Path(__file__).resolve().parents[1] / "Kenya" / "Source.lean"

# The enacted text, effective 27 August 2010.
PINNED_SHA256 = "b6ae15e0ee1f6f8b727df0aa28a4d128d2d305b5921bd6d9e42e07322c5c5c69"

HEADER = re.compile(r"Constitution\s+of\s+Kenya,\s*2010\s+\d+")

ARTICLES = [
    {
        "id": "art27",
        "label": "Article 27(8)",
        "start": "In addition to the measures contemplated in clause (6)",
        "end": "shall be of the same gender.",
        "quotes": [
            ("gender_elective_or_appointive",
             "not more than two-thirds of the members of elective or appointive "
             "bodies shall be of the same gender"),
        ],
    },
    {
        "id": "art81",
        "label": "Article 81(b)",
        "start": "not more than two-thirds of the members of elective public bodies",
        "end": "same gender;",
        "quotes": [
            ("gender_public_bodies",
             "not more than two-thirds of the members of elective public bodies "
             "shall be of the same gender"),
        ],
    },
    {
        "id": "art97",
        "label": "Article 97(1)",
        "start": "The National Assembly consists of",
        "end": "who is an ex officio member.",
        "quotes": [
            ("constituencies",
             "two hundred and ninety members, each elected by the registered "
             "voters of single member constituencies"),
            ("county_women",
             "forty-seven women, each elected by the registered voters of the counties"),
            ("party_nominees",
             "twelve members nominated by parliamentary political parties"),
            ("speaker",
             "the Speaker, who is an ex officio member"),
        ],
    },
    {
        "id": "art98",
        "label": "Article 98(1)",
        "start": "The Senate consists of",
        "end": "who shall be an ex officio member.",
        "quotes": [
            ("elected",
             "forty-seven members each elected by the registered voters of the counties"),
            ("women_nominated",
             "sixteen women members who shall be nominated by political parties"),
            ("youth",
             "two members, being one man and one woman, representing the youth"),
            ("disabilities",
             "two members, being one man and one woman, representing persons "
             "with disabilities"),
            ("speaker",
             "the Speaker, who shall be an ex officio member"),
        ],
    },
    {
        "id": "art121",
        "label": "Article 121",
        "start": "The quorum of Parliament shall be",
        "end": "in the case of the Senate.",
        "quotes": [
            ("national_assembly",
             "fifty members, in the case of the National Assembly"),
            ("senate",
             "fifteen members, in the case of the Senate"),
        ],
    },
    {
        "id": "art115",
        "label": "Article 115",
        "start": "Within fourteen days after receipt of a Bill",
        "end": "on the expiry of that period.",
        "quotes": [
            ("fourteen_days",
             "Within fourteen days after receipt of a Bill"),
            ("override_national_assembly",
             "by two-thirds of members of the National Assembly"),
            ("override_senate",
             "two-thirds of the delegations in the Senate"),
            ("resubmit",
             "shall within seven days re-submit it to the President"),
            ("assent_after_override",
             "the President shall within seven days assent to the Bill"),
            ("deemed_assent",
             "taken to have been assented to on the expiry of that period"),
        ],
    },
    {
        "id": "art116",
        "label": "Article 116(1)-(2)",
        "start": "A Bill passed by Parliament and assented to by the President shall be published",
        "end": "time at which it will come into force.",
        "quotes": [
            ("publication",
             "published in the Gazette as an Act of Parliament within seven days "
             "after assent"),
            ("commencement",
             "comes into force on the fourteenth day after its publication in the Gazette"),
        ],
    },
    {
        "id": "art203",
        "label": "Article 203(2)-(3)",
        "start": "For every financial year, the equitable share",
        "end": "as approved by the National Assembly.",
        "quotes": [
            ("fifteen_per_cent",
             "shall be not less than fifteen per cent of all revenue collected "
             "by the national government"),
            ("audited_accounts",
             "the most recent audited accounts of revenue received, as approved "
             "by the National Assembly"),
        ],
    },
    {
        "id": "art204",
        "label": "Article 204(1)",
        "start": "There is established an Equalisation Fund",
        "end": "as approved by the National Assembly.",
        "quotes": [
            ("half_per_cent",
             "one half per cent of all the revenue collected by the national government"),
        ],
    },
    {
        "id": "art101",
        "label": "Article 101(4)-(5)",
        "start": "Whenever a vacancy occurs in the office of a member of the National "
                 "Assembly elected under Article 97",
        "end": "immediately before a general election.",
        "quotes": [
            ("notice",
             "within twenty-one days after the occurrence of the vacancy, give "
             "notice in writing"),
            ("by_election",
             "a by-election shall be held within ninety days of the occurrence "
             "of the vacancy"),
            ("blackout",
             "shall not be filled within the three months immediately before a "
             "general election"),
        ],
    },
    {
        "id": "art138",
        "label": "Article 138(1)-(10)",
        "start": "If only one candidate for President is nominated",
        "end": "deliver a written notification of the result to the Chief Justice "
               "and the incumbent President.",
        "quotes": [
            ("sole_candidate",
             "If only one candidate for President is nominated, that candidate "
             "shall be declared elected"),
            ("poll_in_constituencies",
             "If two or more candidates for President are nominated, an election "
             "shall be held in each constituency"),
            ("declared_elected",
             "A candidate shall be declared elected as President if the candidate "
             "receives"),
            ("majority",
             "more than half of all the votes cast in the election"),
            ("counties",
             "at least twenty-five per cent of the votes cast in each of more "
             "than half of the counties"),
            ("runoff_window",
             "a fresh election shall be held within thirty days after the "
             "previous election"),
            ("greatest",
             "the candidate, or the candidates, who received the greatest number "
             "of votes"),
            ("second",
             "the candidate, or the candidates, who received the second greatest "
             "number of votes"),
            ("tie",
             "If more than one candidate receives the greatest number of votes, "
             "clause (5) (b) shall not apply"),
            ("runoff_winner",
             "The candidate who receives the most votes in the fresh election "
             "shall be declared elected as President"),
            ("cancelled",
             "A presidential election shall be cancelled and a new election held if"),
            ("new_election_window",
             "within sixty days after the date set for the previous presidential "
             "election"),
            ("declaration_window",
             "Within seven days after the presidential election"),
        ],
    },
    {
        "id": "removal",
        "label": "Articles 144-145",
        "start": "A member of the National Assembly, supported by at least a quarter",
        "end": "If at least two-thirds of all the members of the Senate vote to "
               "uphold any impeachment charge, the President shall cease to hold "
               "office.",
        "quotes": [
            ("incapacity_mover",
             "supported by at least a quarter of all the members"),
            ("incapacity_support",
             "supported by a majority of all the members of the National Assembly"),
            ("incapacity_notice",
             "the Speaker shall inform the Chief Justice of that resolution "
             "within two days"),
            ("tribunal",
             "Within seven days after receiving notice of the resolution from "
             "the Speaker, the Chief Justice shall appoint a tribunal"),
            ("tribunal_medics",
             "three persons who are qualified to practise medicine"),
            ("tribunal_advocate",
             "one advocate of the High Court"),
            ("tribunal_presidents",
             "one person nominated by the President"),
            ("tribunal_report",
             "within fourteen days after the appointment, report to the Chief "
             "Justice"),
            ("ratify",
             "If a majority of all the members of the National Assembly vote in "
             "favour of ratifying the report"),
            ("table",
             "tabled before the National Assembly within seven days after "
             "receiving it"),
            ("impeachment_mover",
             "supported by at least a third of all the members"),
            ("impeachment_assembly",
             "supported by at least two-thirds of all the members of the "
             "National Assembly"),
            ("impeachment_notice",
             "the Speaker shall inform the Speaker of the Senate of that "
             "resolution within two days"),
            ("convene",
             "Within seven days after receiving notice of a resolution from the "
             "Speaker of the National Assembly"),
            ("committee",
             "the Senate, by resolution, may appoint a special committee "
             "comprising eleven of its members"),
            ("committee_report",
             "report to the Senate within ten days"),
            ("senate_uphold",
             "If at least two-thirds of all the members of the Senate vote to "
             "uphold any impeachment charge, the President shall cease to hold "
             "office"),
        ],
    },
    {
        "id": "art89",
        "label": "Article 89(1)-(12)",
        "start": "There shall be two hundred and ninety constituencies for the purposes",
        "end": "into which Kenya is divided under this Article.",
        "quotes": [
            ("constituencies",
             "two hundred and ninety constituencies"),
            ("review_interval",
             "at intervals of not less than eight years, and not more than "
             "twelve years"),
            ("completion_lead",
             "any review shall be completed at least twelve months before a "
             "general election of members of Parliament"),
            ("late_review",
             "If a general election is to be held within twelve months after "
             "the completion of a review by the Commission, the new boundaries "
             "shall not take effect for purposes of that election"),
            ("margin",
             "may be greater or lesser than the population quota by a margin of "
             "not more than"),
            ("cities_margin",
             "forty per cent for cities and sparsely populated areas"),
            ("other_margin",
             "thirty per cent for the other areas"),
            ("quota",
             "means the number obtained by dividing the number of inhabitants "
             "of Kenya by the number of constituencies or wards"),
            ("filing_window",
             "filed within thirty days of the publication of the decision in "
             "the Gazette"),
            ("hearing_window",
             "heard and determined within three months of the date on which it "
             "is filed"),
        ],
    },
    {
        "id": "art168",
        "label": "Article 168",
        "start": "A judge of a superior court may be removed from office only on the grounds",
        "end": "Parliament shall enact legislation providing for the procedure of a "
               "tribunal appointed under this Article.",
        "quotes": [
            ("suspension",
             "within fourteen days after receiving the petition, suspend the judge "
             "from office"),
            ("speaker_chairs",
             "the Speaker of the National Assembly, as chairperson"),
            ("three_judges",
             "three superior court judges from common-law jurisdictions"),
            ("advocate",
             "one advocate of fifteen years standing"),
            ("others",
             "two other persons with experience in public affairs"),
            ("other_tribunal",
             "a chairperson and three other members"),
            ("half_pay",
             "shall be adjusted to one half"),
            ("appeal",
             "within ten days after the tribunal makes its recommendations"),
            ("later_of",
             "the President shall act in accordance with the recommendations made "
             "by the tribunal on the later of"),
            ("appeal_expiry",
             "the expiry of the time allowed for an appeal under clause (8), if no "
             "such appeal is taken"),
            ("appeal_completion",
             "the completion of all rights of appeal in any proceedings allowed for "
             "under clause (8)"),
        ],
    },
    {
        "id": "art177",
        "label": "Article 177",
        "start": "A county assembly consists of",
        "end": "A county assembly is elected for a term of five years.",
        "quotes": [
            ("wards",
             "members elected by the registered voters of the wards, each ward "
             "constituting a single member constituency"),
            ("special_seats",
             "the number of special seat members necessary to ensure that no more "
             "than two-thirds of the membership of the assembly are of the same "
             "gender"),
            ("marginalised",
             "the number of members of marginalised groups, including persons with "
             "disabilities and the youth, prescribed by an Act of Parliament"),
            ("speaker",
             "the Speaker, who is an ex officio member"),
            ("proportional",
             "nominated by political parties in proportion to the seats received in "
             "that election in that county by each political party"),
            ("after_declaration",
             "The filling of special seats under clause (1) (b) shall be determined "
             "after declaration of elected members from each ward"),
            ("term",
             "A county assembly is elected for a term of five years"),
        ],
    },
    {
        "id": "art197",
        "label": "Article 197",
        "start": "Not more than two-thirds of the members of any county assembly or "
                 "county executive committee",
        "end": "prescribe mechanisms to protect minorities within counties.",
        "quotes": [
            ("same_gender",
             "Not more than two-thirds of the members of any county assembly or "
             "county executive committee shall be of the same gender"),
            ("diversity",
             "ensure that the community and cultural diversity of a county is "
             "reflected in its county assembly and county executive committee"),
            ("minorities",
             "prescribe mechanisms to protect minorities within counties"),
        ],
    },
    {
        "id": "art261",
        "label": "Article 261(1)-(9)",
        "start": "Parliament shall enact any legislation required by this Constitution",
        "end": "the provisions of clauses (1) to (8) shall apply afresh.",
        "quotes": [
            ("fifth_schedule",
             "within the period specified in the Fifth Schedule, commencing on "
             "the effective date"),
            ("two_thirds",
             "by resolution supported by the votes of at least two-thirds of all "
             "the members of the National Assembly"),
            ("one_year",
             "extend the period prescribed in respect of any particular matter "
             "under clause (1), by a period not exceeding one year"),
            ("only_once",
             "only once in respect of any particular matter"),
            ("restart",
             "beginning with the date of commencement of the term of the new "
             "Parliament"),
        ],
    },
    {
        "id": "art263",
        "label": "Article 263",
        "start": "This Constitution shall come into force on its promulgation",
        "end": "whichever is the earlier.",
        "quotes": [
            ("gazette",
             "the expiry of a period of fourteen days from the date of the "
             "publication in the Gazette"),
            ("earlier",
             "whichever is the earlier"),
        ],
    },
]

SCHEDULE_START = "FIFTH SCHEDULE"
SCHEDULE_END = "SIXTH SCHEDULE"
PERIOD_LINE = re.compile(r"^(One|Two|Three|Four|Five|\d+) (year|years|month|months)$")
NUMBER_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


def parse_schedule(raw):
    """Read the Fifth Schedule's two-column table, one row per time spec.

    The text layer puts each cell on its own line and wraps long titles, so a
    row is everything accumulated before a line that is only a period. The
    verbatim tail is kept in `raw_title` so the quotation theorem matches the
    source; `title` drops a conjunction left dangling by a wrap.
    """
    rows, buf = [], []
    for line in raw.splitlines():
        line = " ".join(line.split())
        if not line:
            continue
        if line.startswith(SCHEDULE_START) or line.startswith("LEGISLATION TO BE ENACTED"):
            continue
        if line in ("Chapter and Article", "Time", "Specification"):
            continue
        if line.startswith("CHAPTER ") or line == "GENERAL":
            buf = []
            continue
        m = PERIOD_LINE.match(line)
        if m:
            raw_title = " ".join(buf).strip()
            title = re.sub(r"\s+and$", "", raw_title)
            n = NUMBER_WORDS.get(m.group(1)) or int(m.group(1))
            months = n * 12 if m.group(2).startswith("year") else n
            rows.append((title, months, f"{m.group(1)} {m.group(2)}", raw_title))
            buf = []
        else:
            buf.append(line)
    if buf:
        sys.exit(f"Fifth Schedule: trailing text without a period: {buf!r}")
    return rows


def fold(s):
    """Keep a-z, 0-9 and parentheses; lowercase A-Z; drop the rest."""
    out = []
    for ch in s:
        if "a" <= ch <= "z" or "0" <= ch <= "9" or ch in "()":
            out.append(ch)
        elif "A" <= ch <= "Z":
            out.append(ch.lower())
    return "".join(out)


def lean_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def main():
    raw = PDF.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if PINNED_SHA256 != "PIN" and digest != PINNED_SHA256:
        sys.exit(f"PDF digest {digest} does not match the pinned one")
    print(f"pdf sha256 {digest}")

    doc = fitz.open(PDF)
    raw_text = HEADER.sub(" ", "\n".join(p.get_text() for p in doc))
    text = " ".join(raw_text.split())
    folded = fold(text)

    blocks = []
    total_quotes = 0
    for art in ARTICLES:
        start = text.find(art["start"])
        if start < 0:
            sys.exit(f"{art['id']}: start anchor not found")
        end = text.find(art["end"], start)
        if end < 0:
            sys.exit(f"{art['id']}: end anchor not found")
        passage = text[start:end + len(art["end"])]
        passage = " ".join(passage.replace("\ufffd", " ").split())
        fp = fold(passage)
        if fp not in folded:
            sys.exit(f"{art['id']}: passage is not in the PDF after folding")

        checks = []
        for name, quote in art["quotes"]:
            qf = fold(quote)
            at = fp.find(qf)
            if at < 0:
                sys.exit(f"{art['id']}/{name}: quotation not found in the passage")
            checks.append((name, quote, at))
            total_quotes += 1
        blocks.append((art, passage, fp, checks))
        print(f"{art['id']:7s} {len(passage):5d} raw chars  {len(fp):5d} folded  "
              f"{len(checks)} quotes")

    s = raw_text.rfind(SCHEDULE_START)
    if s < 0:
        sys.exit("Fifth Schedule heading not found")
    e = raw_text.find(SCHEDULE_END, s)
    if e < 0:
        sys.exit("Sixth Schedule heading not found")
    sched_passage = " ".join(raw_text[s:e].replace("\ufffd", " ").split())
    sched_fp = fold(sched_passage)
    if sched_fp not in folded:
        sys.exit("Fifth Schedule passage is not in the PDF after folding")

    sched_checks = []
    for title, months, period, raw_title in parse_schedule(raw_text[s:e]):
        quote = f"{raw_title} {period}"
        at = sched_fp.find(fold(quote))
        if at < 0:
            sys.exit(f"Fifth Schedule row {title!r}: quotation not found")
        sched_checks.append((title, months, quote, at))
        total_quotes += 1

    dist = {}
    for _, months, _, _ in sched_checks:
        dist[months] = dist.get(months, 0) + 1
    print(f"schedule {len(sched_fp):5d} folded chars  {len(sched_checks)} rows  "
          + ", ".join(f"{m}m x{c}" for m, c in sorted(dist.items())))
    for n, (title, months, _, at) in enumerate(sched_checks):
        print(f"  {n:2d} {months:3d} @{at:5d}  {title}")

    out = [
        "/-",
        "Generated by tools/extract.py from kenya_english_constitution_of_2010.pdf",
        f"sha256 {digest}. Do not edit: edit the anchor table and rerun.",
        "",
        "Each `def` holds one article's text, folded to letters, digits and",
        "parentheses. Each theorem says a quotation stands in that article at the",
        "offset shown, by one division and one comparison in the kernel.",
        "-/",
        "import Kenya.Text",
        "",
        "set_option exponentiation.threshold 100000",
        "set_option maxRecDepth 1000000",
        "",
        "namespace Kenya",
        "",
        "/-- SHA-256 of the PDF these passages were cut from. -/",
        f"def sourceDigest : String := {lean_str(digest)}",
        "",
    ]
    for art, passage, fp, checks in blocks:
        out.append(f"/-- {art['label']}: {len(fp)} folded characters. -/")
        out.append(f"def {art['id']} : Text := law!{lean_str(fp)}")
        out.append("")
        for name, quote, at in checks:
            out.append(f"theorem {art['id']}_{name} :")
            out.append(f"    {art['id']}.has {at} (law!{lean_str(quote)}).fold = true := "
                       f"by decide")
        out.append("")

    out.append(f"/-- The Fifth Schedule: {len(sched_fp)} folded characters, "
               f"{len(sched_checks)} rows. -/")
    out.append(f"def fifthSchedule : Text := law!{lean_str(sched_fp)}")
    out.append("")
    out.append("/-- Each row's title and its period in months, in table order. -/")
    out.append("def scheduleRows : List (String × Nat) := [")
    for title, months, _, _ in sched_checks:
        out.append(f"  ({lean_str(title)}, {months}),")
    out.append("]")
    out.append("")
    for n, (title, months, quote, at) in enumerate(sched_checks):
        out.append(f"theorem schedule_row_{n} :")
        out.append(f"    fifthSchedule.has {at} (law!{lean_str(quote)}).fold = true := "
                   f"by decide")
    out.append("")

    out.append("end Kenya")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {OUT.relative_to(ROOT)} with {total_quotes} quotation theorems")


if __name__ == "__main__":
    main()
