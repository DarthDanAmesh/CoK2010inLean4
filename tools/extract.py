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

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "kenya_english_constitution_of_2010.pdf"
OUT = Path(__file__).resolve().parents[1] / "Kenya" / "Source.lean"

# The enacted text, effective 27 August 2010.
PINNED_SHA256 = "b6ae15e0ee1f6f8b727df0aa28a4d128d2d305b5921bd6d9e42e07322c5c5c69"

HEADER = re.compile(r"Constitution\s+of\s+Kenya,\s*2010\s+\d+")

ARTICLES = [
    {
        "id": "art1",
        "label": "Article 1",
        "start": "All sovereign power belongs to the people of Kenya",
        "end": "the county level.",
        "quotes": [
            ("sovereign", "All sovereign power belongs to the people of Kenya"),
            ("direct",
             "either directly or through their democratically elected representatives"),
            ("legislature",
             "Parliament and the legislative assemblies in the county governments"),
            ("executive",
             "the national executive and the executive structures in the county "
             "governments"),
            ("judiciary", "the Judiciary and independent tribunals"),
            ("levels", "the national level"),
            ("county_level", "the county level"),
        ],
    },
    {
        "id": "art2",
        "label": "Article 2",
        "start": "This Constitution is the supreme law of the Republic",
        "end": "shall form part of the law of Kenya under this Constitution.",
        "quotes": [
            ("supreme", "the supreme law of the Republic"),
            ("void", "is void to the extent of the inconsistency"),
            ("customary",
             "Any law, including customary law, that is inconsistent with this "
             "Constitution"),
            ("international",
             "the general rules of international law shall form part of the law "
             "of Kenya"),
            ("treaty",
             "Any treaty or convention ratified by Kenya shall form part of the "
             "law of Kenya"),
        ],
    },
    {
        "id": "art3",
        "label": "Article 3",
        "start": "Every person has an obligation to respect, uphold and defend this Constitution",
        "end": "is unlawful.",
        "quotes": [
            ("duty", "respect, uphold and defend this Constitution"),
            ("unlawful",
             "Any attempt to establish a government otherwise than in compliance "
             "with this Constitution is unlawful"),
        ],
    },
    {
        "id": "art4",
        "label": "Article 4",
        "start": "Kenya is a sovereign Republic",
        "end": "founded on the national values and principles of governance referred to in Article 10.",
        "quotes": [
            ("republic", "Kenya is a sovereign Republic"),
            ("multiparty", "a multi-party democratic State"),
        ],
    },
    {
        "id": "art5",
        "label": "Article 5",
        "start": "Kenya consists of the territory and territorial waters comprising Kenya on the effective date",
        "end": "as defined by an Act of Parliament.",
        "quotes": [
            ("territory",
             "the territory and territorial waters comprising Kenya on the "
             "effective date"),
            ("additional",
             "any additional territory and territorial waters as defined by an "
             "Act of Parliament"),
        ],
    },
    {
        "id": "art6",
        "label": "Article 6",
        "start": "The territory of Kenya is divided into the counties specified in the First Schedule",
        "end": "having regard to the nature of the service.",
        "quotes": [
            ("counties", "divided into the counties specified in the First Schedule"),
            ("distinct", "distinct and inter-dependent"),
            ("cooperation",
             "shall conduct their mutual relations on the basis of consultation "
             "and cooperation"),
            ("access",
             "shall ensure reasonable access to its services in all parts of the "
             "Republic"),
        ],
    },
    {
        "id": "art7",
        "label": "Article 7",
        "start": "The national language of the Republic is Kiswahili",
        "end": "technologies accessible to persons with disabilities.",
        "quotes": [
            ("national", "The national language of the Republic is Kiswahili"),
            ("official",
             "The official languages of the Republic are Kiswahili and English"),
            ("diversity",
             "promote and protect the diversity of language of the people of Kenya"),
            ("indigenous",
             "promote the development and use of indigenous languages"),
        ],
    },
    {
        "id": "art8",
        "label": "Article 8",
        "start": "There shall be no State religion",
        "end": "There shall be no State religion.",
        "quotes": [
            ("none", "There shall be no State religion"),
        ],
    },
    {
        "id": "art11",
        "label": "Article 11",
        "start": "This Constitution recognises culture as the foundation of the nation",
        "end": "their use by the communities of Kenya.",
        "quotes": [
            ("foundation", "culture as the foundation of the nation"),
            ("expression", "promote all forms of national and cultural expression"),
            ("science", "recognise the role of science and indigenous technologies"),
            ("intellectual_property",
             "promote the intellectual property rights of the people of Kenya"),
            ("royalties",
             "communities receive compensation or royalties for the use of their "
             "cultures"),
            ("seeds",
             "recognise and protect the ownership of indigenous seeds and plant "
             "varieties"),
        ],
    },
    {
        "id": "art12",
        "label": "Article 12",
        "start": "Every citizen is entitled to",
        "end": "satisfies the criteria referred to in Article 24.",
        "quotes": [
            ("rights", "the rights, privileges and benefits of citizenship"),
            ("passport",
             "a Kenyan passport and any document of registration or identification"),
            ("limits", "subject to the limits provided or permitted by this Constitution"),
        ],
    },
    {
        "id": "art13",
        "label": "Article 13",
        "start": "Every person who was a citizen immediately before the effective date retains",
        "end": "is not lost through marriage or the dissolution of marriage.",
        "quotes": [
            ("retains", "retains the same citizenship status as of that date"),
            ("acquisition", "Citizenship may be acquired by birth or registration"),
            ("marriage",
             "Citizenship is not lost through marriage or the dissolution of "
             "marriage"),
        ],
    },
    {
        "id": "art16",
        "label": "Article 16",
        "start": "A citizen by birth does not lose citizenship by acquiring the citizenship of another country",
        "end": "does not lose citizenship by acquiring the citizenship of another country.",
        "quotes": [
            ("dual",
             "does not lose citizenship by acquiring the citizenship of another "
             "country"),
        ],
    },
    {
        "id": "art18",
        "label": "Article 18",
        "start": "prescribing procedures by which a person may become a citizen",
        "end": "generally giving effect to the provisions of this Chapter.",
        "quotes": [
            ("procedures", "prescribing procedures by which a person may become a citizen"),
            ("entry", "governing entry into and residence in Kenya"),
            ("permanent", "providing for the status of permanent residents"),
            ("renunciation", "providing for voluntary renunciation of citizenship"),
            ("revocation", "prescribing procedures for revocation of citizenship"),
            ("duties", "prescribing the duties and rights of citizens"),
            ("effect", "generally giving effect to the provisions of this Chapter"),
        ],
    },
    {
        "id": "art25",
        "label": "Article 25",
        "start": "Despite any other provision in this Constitution, the following rights and fundamental freedoms shall not be limited",
        "end": "the right to an order of habeas corpus.",
        "quotes": [
            ("torture",
             "freedom from torture and cruel, inhuman or degrading treatment or "
             "punishment"),
            ("slavery", "freedom from slavery or servitude"),
            ("fair_trial", "the right to a fair trial"),
            ("habeas", "the right to an order of habeas corpus"),
        ],
    },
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
        "id": "art38",
        "label": "Article 38",
        "start": "Every citizen is free to make political choices",
        "end": "and, if elected, to hold office.",
        "quotes": [
            ("form",
             "to form, or participate in forming, a political party"),
            ("participate",
             "to participate in the activities of, or recruit members for, a "
             "political party"),
            ("campaign", "to campaign for a political party or cause"),
            ("elections",
             "free, fair and regular elections based on universal suffrage"),
            ("register", "to be registered as a voter"),
            ("secret_ballot",
             "to vote by secret ballot in any election or referendum"),
            ("candidacy", "to be a candidate for public office"),
        ],
    },
    {
        "id": "art42",
        "label": "Article 42",
        "start": "Every person has the right to a clean and healthy environment",
        "end": "to have obligations relating to the environment fulfilled under Article 70.",
        "quotes": [
            ("clean_healthy", "right to a clean and healthy environment"),
            ("generations",
             "protected for the benefit of present and future generations "
             "through legislative and other measures"),
            ("obligations",
             "obligations relating to the environment fulfilled under Article 70"),
        ],
    },
    {
        "id": "art70",
        "label": "Article 70",
        "start": "If a person alleges that a right to a clean and healthy environment",
        "end": "an applicant does not have to demonstrate that any person has "
               "incurred loss or suffered injury.",
        "quotes": [
            ("apply_court",
             "the person may apply to a court for redress in addition to any "
             "other legal remedies"),
            ("prevent",
             "to prevent, stop or discontinue any act or omission that is harmful "
             "to the environment"),
            ("compel",
             "to compel any public officer to take measures to prevent or "
             "discontinue any act or omission"),
            ("compensation",
             "to provide compensation for any victim of a violation of the right "
             "to a clean and healthy environment"),
            ("no_loss",
             "does not have to demonstrate that any person has incurred loss or "
             "suffered injury"),
        ],
    },
    {
        "id": "art43",
        "label": "Article 43",
        "start": "to the highest attainable standard of health",
        "end": "unable to support themselves and their dependants.",
        "quotes": [
            ("health",
             "the right to health care services, including reproductive "
             "health care"),
            ("housing",
             "accessible and adequate housing, and to reasonable standards of "
             "sanitation"),
            ("food",
             "to be free from hunger, and to have adequate food of acceptable "
             "quality"),
            ("water", "to clean and safe water in adequate quantities"),
            ("social_security", "to social security"),
            ("education", "to education"),
            ("emergency",
             "A person shall not be denied emergency medical treatment"),
            ("dependants",
             "The State shall provide appropriate social security to persons "
             "who are unable to support themselves and their dependants"),
        ],
    },
    {
        "id": "art24",
        "label": "Article 24",
        "start": "A right or fundamental freedom in the Bill of Rights shall not "
                 "be limited except by law",
        "end": "Rights of arrested persons.",
        "quotes": [
            ("by_law", "shall not be limited except by law"),
            ("justifiable",
             "reasonable and justifiable in an open and democratic society "
             "based on human dignity, equality and freedom"),
            ("factors", "the nature of the right or fundamental freedom"),
            ("purpose", "the importance of the purpose of the limitation"),
            ("less_restrictive",
             "whether there are less restrictive means to achieve the purpose"),
            ("express",
             "specifically expresses the intention to limit that right or "
             "fundamental freedom"),
            ("clear",
             "clear and specific about the right or freedom to be limited"),
            ("core", "derogate from its core or essential content"),
            ("demonstrate",
             "shall demonstrate to the court, tribunal or other authority"),
            ("services",
             "persons serving in the Kenya Defence Forces or the National "
             "Police Service"),
            ("article31", "Article 31 Privacy"),
            ("article36", "Article 36 Freedom of association"),
            ("article37",
             "Article 37 Assembly, demonstration, picketing and petition"),
            ("article41", "Article 41 Labour relations"),
            ("article43", "Article 43 Economic and social rights"),
            ("article49", "Article 49 Rights of arrested persons"),
        ],
    },
    {
        "id": "art22",
        "label": "Article 22",
        "start": "Every person has the right to institute court proceedings",
        "end": "and to have the matter heard and determined by a court.",
        "quotes": [
            ("own_interest",
             "In addition to a person acting in their own interest"),
            ("another",
             "a person acting on behalf of another person who cannot act in "
             "their own name"),
            ("group",
             "a person acting as a member of, or in the interest of, a group "
             "or class of persons"),
            ("public_interest", "a person acting in the public interest"),
            ("association",
             "an association acting in the interest of one or more of its "
             "members"),
            ("facilitated",
             "the rights of standing provided for in clause (2) are fully "
             "facilitated"),
            ("informal",
             "entertain proceedings on the basis of informal documentation"),
            ("no_fee", "no fee may be charged for commencing the proceedings"),
            ("not_restricted",
             "shall not be unreasonably restricted by procedural technicalities"),
            ("friend",
             "may, with the leave of the court, appear as a friend of the "
             "court"),
        ],
    },
    {
        "id": "art29",
        "label": "Article 29",
        "start": "Every person has the right to freedom and security of the person",
        "end": "treated or punished in a cruel, inhuman or degrading manner.",
        "quotes": [
            ("arbitrary", "deprived of freedom arbitrarily or without just cause"),
            ("detention",
             "detained without trial, except during a state of emergency"),
            ("violence",
             "subjected to any form of violence from either public or private "
             "sources"),
            ("torture",
             "subjected to torture in any manner, whether physical or "
             "psychological"),
            ("corporal", "subjected to corporal punishment"),
            ("cruel",
             "treated or punished in a cruel, inhuman or degrading manner"),
        ],
    },
    {
        "id": "art31",
        "label": "Article 31",
        "start": "Every person has the right to privacy",
        "end": "the privacy of their communications infringed.",
        "quotes": [
            ("search", "their person, home or property searched"),
            ("seize", "their possessions seized"),
            ("information",
             "information relating to their family or private affairs "
             "unnecessarily required or revealed"),
            ("communications", "the privacy of their communications infringed"),
        ],
    },
    {
        "id": "art33",
        "label": "Article 33",
        "start": "Every person has the right to freedom of expression",
        "end": "every person shall respect the rights and reputation of others.",
        "quotes": [
            ("seek_receive",
             "freedom to seek, receive or impart information or ideas"),
            ("artistic", "freedom of artistic creativity"),
            ("academic", "academic freedom and freedom of scientific research"),
            ("war", "propaganda for war"),
            ("violence", "incitement to violence"),
            ("hate_speech", "hate speech"),
            ("hatred", "advocacy of hatred"),
            ("respect",
             "every person shall respect the rights and reputation of others"),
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
        "id": "art96",
        "label": "Article 96",
        "start": "The Senate represents the counties, and serves to protect the "
                 "interests of the counties and their governments",
        "end": "in accordance with Article 145.",
        "quotes": [
            ("represents", "The Senate represents the counties"),
            ("law_making",
             "The Senate participates in the law-making function of Parliament by "
             "considering, debating and approving Bills concerning counties"),
            ("allocation",
             "The Senate determines the allocation of national revenue among "
             "counties"),
            ("oversight",
             "exercises oversight over national revenue allocated to the county "
             "governments"),
            ("removal",
             "considering and determining any resolution to remove the President "
             "or Deputy President from office in accordance with Article 145"),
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
        "label": "Article 204",
        "start": "There is established an Equalisation Fund",
        "end": "This Article lapses twenty years after the effective date",
        "quotes": [
            ("half_per_cent",
             "one half per cent of all the revenue collected by the national government"),
            ("lapse", "lapses twenty years after the effective date"),
        ],
    },
    {
        "id": "art9",
        "label": "Article 9(3)",
        "start": "The national days are",
        "end": "A national day shall be a public holiday.",
        "quotes": [
            ("madaraka", "Madaraka Day, to be observed on 1st June"),
            ("mashujaa", "Mashujaa Day, to be observed on 20th October"),
            ("jamhuri", "Jamhuri Day, to be observed on 12th December"),
        ],
    },
    {
        "id": "art10",
        "label": "Article 10",
        "start": "The national values and principles of governance in this Article bind",
        "end": "sustainable development.",
        "quotes": [
            ("bind",
             "The national values and principles of governance in this Article "
             "bind all State organs, State officers, public officers and all "
             "persons"),
            ("occasions", "applies or interprets this Constitution"),
            ("values",
             "patriotism, national unity, sharing and devolution of power, the "
             "rule of law, democracy and participation of the people"),
            ("governance",
             "good governance, integrity, transparency and accountability"),
            ("development", "sustainable development"),
        ],
    },
    {
        "id": "art101",
        "label": "Article 101(1)-(5)",
        "start": "A general election of members of Parliament shall be held",
        "end": "immediately before a general election.",
        "quotes": [
            ("general_election",
             "on the second Tuesday in August in every fifth year"),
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
            ("tribunal_cooling",
             "have not been members of the Judicial Service Commission at any time "
             "within the immediately preceding three years"),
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
        "id": "art176",
        "label": "Article 176",
        "start": "There shall be a county government for each county",
        "end": "to the extent that it is efficient and practicable to do so.",
        "quotes": [
            ("consists",
             "consisting of a county assembly and a county executive"),
            ("decentralise",
             "decentralise its functions and the provision of its services"),
        ],
    },
    {
        "id": "art178",
        "label": "Article 178",
        "start": "Each county assembly shall have a speaker",
        "end": "election and removal from office of speakers of the county assemblies.",
        "quotes": [
            ("speaker",
             "a speaker elected by the county assembly from among persons who are "
             "not members of the assembly"),
            ("presiding",
             "a sitting of the county assembly shall be presided over by"),
            ("absence",
             "in the absence of the speaker, another member of the assembly "
             "elected by the assembly"),
            ("legislation",
             "Parliament shall enact legislation providing for the election and "
             "removal from office of speakers"),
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
        "id": "art262",
        "label": "Article 262",
        "start": "The transitional and consequential provisions set out in the Sixth Schedule",
        "end": "shall take effect on the effective date.",
        "quotes": [
            ("take_effect", "shall take effect on the effective date"),
        ],
    },
    {
        "id": "art264",
        "label": "Article 264",
        "start": "Subject to the Sixth Schedule, for the avoidance of doubt",
        "end": "shall stand repealed on the effective date.",
        "quotes": [
            ("repeal", "shall stand repealed on the effective date"),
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
    {
        "id": "art15",
        "label": "Article 15",
        "start": "A person who has been married to a citizen for a period of at least seven years",
        "end": "partially before, and partially after, the effective date.",
        "quotes": [
            ("marriage", "married to a citizen for a period of at least seven years"),
            ("residence",
             "lawfully resident in Kenya for a continuous period of at least seven years"),
        ],
    },
    {
        "id": "art46",
        "label": "Article 46",
        "start": "Consumers have the right",
        "end": "compensation for loss or injury arising from defects in goods or services.",
        "quotes": [
            ("quality", "goods and services of reasonable quality"),
            ("information",
             "information necessary for them to gain full benefit from goods and "
             "services"),
            ("protection",
             "the protection of their health, safety, and economic interests"),
            ("compensation",
             "compensation for loss or injury arising from defects in goods or "
             "services"),
        ],
    },
    {
        "id": "art47",
        "label": "Article 47",
        "start": "Every person has the right to administrative action",
        "end": "promote efficient administration.",
        "quotes": [
            ("qualities",
             "expeditious, efficient, lawful, reasonable and procedurally fair"),
            ("reasons", "to be given written reasons for the action"),
            ("review",
             "provide for the review of administrative action by a court"),
            ("efficient", "promote efficient administration"),
        ],
    },
    {
        "id": "art49",
        "label": "Article 49(1)-(2)",
        "start": "An arrested person has the right",
        "end": "imprisonment for not more than six months.",
        "quotes": [
            ("hours", "twenty-four hours after being arrested"),
            ("next_court_day", "the end of the next court day"),
            ("remand", "imprisonment for not more than six months"),
        ],
    },
    {
        "id": "art50",
        "label": "Article 50",
        "start": "Every person has the right to have any dispute",
        "end": "welfare of victims of offences.",
        "quotes": [
            ("public_hearing",
             "decided in a fair and public hearing before a court"),
            ("presumed_innocent",
             "to be presumed innocent until the contrary is proved"),
            ("self_incriminating", "to refuse to give self-incriminating evidence"),
            ("exclusion",
             "Evidence obtained in a manner that violates any right or fundamental "
             "freedom in the Bill of Rights shall be excluded"),
            ("new_trial", "may petition the High Court for a new trial"),
            ("victims",
             "providing for the protection, rights and welfare of victims of "
             "offences"),
        ],
    },
    {
        "id": "art51",
        "label": "Article 51",
        "start": "A person who is detained, held in custody or imprisoned",
        "end": "instruments.",
        "quotes": [
            ("retained",
             "retains all the rights and fundamental freedoms in the Bill of "
             "Rights"),
            ("habeas", "petition for an order of habeas corpus"),
            ("humane",
             "provides for the humane treatment of persons detained, held in "
             "custody or imprisoned"),
            ("instruments",
             "takes into account the relevant international human rights "
             "instruments"),
        ],
    },
    {
        "id": "art53",
        "label": "Article 53",
        "start": "Every child has the right",
        "end": "concerning the child.",
        "quotes": [
            ("name", "to a name and nationality from birth"),
            ("education", "to free and compulsory basic education"),
            ("nutrition", "to basic nutrition, shelter and health care"),
            ("protection",
             "protected from abuse, neglect, harmful cultural practices"),
            ("parental", "to parental care and protection"),
            ("last_resort", "except as a measure of last resort"),
            ("separate",
             "separate from adults and in conditions that take account"),
        ],
    },
    {
        "id": "art58",
        "label": "Article 58",
        "start": "A state of emergency may be declared only under Article 132",
        "end": "in respect of any unlawful act or omission.",
        "quotes": [
            ("fourteen_days",
             "for not longer than fourteen days from the date of the declaration"),
            ("first_extension",
             "at least two-thirds of all the members of the National Assembly"),
            ("later_extension",
             "at least three-quarters of all the members of the National Assembly"),
            ("two_months", "for not longer than two months at a time"),
        ],
    },
    {
        "id": "art19",
        "label": "Article 19",
        "start": "The Bill of Rights is an integral part of Kenya",
        "end": "subject only to the limitations contemplated in this Constitution.",
        "quotes": [
            ("not_granted",
             "belong to each individual and are not granted by the State"),
            ("other_rights",
             "do not exclude other rights and fundamental freedoms not in the "
             "Bill of Rights"),
            ("limited", "subject only to the limitations contemplated in this "
                        "Constitution"),
        ],
    },
    {
        "id": "art20",
        "label": "Article 20",
        "start": "The Bill of Rights applies to all law and binds all State organs",
        "end": "solely on the basis that it would have reached a different "
               "conclusion.",
        "quotes": [
            ("develop", "develop the law to the extent that it does not give "
                        "effect to a right"),
            ("favours", "adopt the interpretation that most favours the "
                        "enforcement of a right"),
            ("resources_claim",
             "it is the responsibility of the State to show that the resources "
             "are not available"),
            ("no_interference",
             "may not interfere with a decision by a State organ concerning "
             "the allocation of available resources"),
        ],
    },
    {
        "id": "art21",
        "label": "Article 21",
        "start": "It is a fundamental duty of the State and every State organ",
        "end": "in respect of human rights and fundamental freedoms.",
        "quotes": [
            ("five_duties",
             "to observe, respect, protect, promote and fulfil the rights and "
             "fundamental freedoms"),
            ("progressive",
             "progressive realisation of the rights guaranteed under Article 43"),
            ("vulnerable",
             "the duty to address the needs of vulnerable groups within society"),
            ("international",
             "enact and implement legislation to fulfil its international "
             "obligations"),
        ],
    },
    {
        "id": "art23",
        "label": "Article 23",
        "start": "The High Court has jurisdiction, in accordance with Article 165, "
                 "to hear",
        "end": "an order of judicial review.",
        "quotes": [
            ("jurisdiction",
             "to hear and determine applications for redress of a denial, "
             "violation or infringement"),
            ("invalidity",
             "a declaration of invalidity of any law that denies, violates, "
             "infringes, or threatens a right"),
            ("compensation", "an order for compensation"),
            ("review", "an order of judicial review"),
        ],
    },
    {
        "id": "art26",
        "label": "Article 26",
        "start": "Every person has the right to life",
        "end": "or if permitted by any other written law.",
        "quotes": [
            ("life", "Every person has the right to life"),
            ("conception", "The life of a person begins at conception"),
            ("intentional",
             "A person shall not be deprived of life intentionally"),
            ("abortion",
             "there is need for emergency treatment, or the life or health of "
             "the mother is in danger"),
        ],
    },
    {
        "id": "art28",
        "label": "Article 28",
        "start": "Every person has inherent dignity",
        "end": "the right to have that dignity respected and protected.",
        "quotes": [
            ("inherent", "Every person has inherent dignity"),
            ("respected",
             "the right to have that dignity respected and protected"),
        ],
    },
    {
        "id": "art30",
        "label": "Article 30",
        "start": "A person shall not be held in slavery or servitude",
        "end": "A person shall not be required to perform forced labour.",
        "quotes": [
            ("slavery", "A person shall not be held in slavery or servitude"),
            ("forced_labour",
             "A person shall not be required to perform forced labour"),
        ],
    },
    {
        "id": "art32",
        "label": "Article 32",
        "start": "Every person has the right to freedom of conscience",
        "end": "contrary to the person’s belief or religion.",
        "quotes": [
            ("conscience",
             "freedom of conscience, religion, thought, belief and opinion"),
            ("manifest", "through worship, practice, teaching or observance"),
            ("no_denial",
             "A person may not be denied access to any institution, employment "
             "or facility"),
            ("no_compulsion",
             "shall not be compelled to act, or engage in any act, that is "
             "contrary to the person's belief or religion"),
        ],
    },
    {
        "id": "art34",
        "label": "Article 34",
        "start": "Freedom and independence of electronic, print and all other "
                 "types of media",
        "end": "compliance with those standards.",
        "quotes": [
            ("not_absolute",
             "does not extend to any expression specified in Article 33 (2)"),
            ("no_penalty",
             "penalise any person for any opinion or view or the content of any "
             "broadcast"),
            ("editorial",
             "be free to determine independently the editorial content of their "
             "broadcasts"),
            ("divergent",
             "afford fair opportunity for the presentation of divergent views"),
        ],
    },
    {
        "id": "art35",
        "label": "Article 35",
        "start": "Every citizen has the right of access to",
        "end": "important information affecting the nation.",
        "quotes": [
            ("state_information", "information held by the State"),
            ("other_information",
             "information held by another person and required for the exercise "
             "or protection of any right"),
            ("correction",
             "the right to the correction or deletion of untrue or misleading "
             "information"),
            ("publish",
             "publish and publicise any important information affecting the "
             "nation"),
        ],
    },
    {
        "id": "art36",
        "label": "Article 36",
        "start": "Every person has the right to freedom of association",
        "end": "before a registration is cancelled.",
        "quotes": [
            ("form_join",
             "the right to form, join or participate in the activities of an "
             "association of any kind"),
            ("not_compelled",
             "A person shall not be compelled to join an association of any kind"),
            ("withheld",
             "registration may not be withheld or withdrawn unreasonably"),
            ("fair_hearing",
             "a right to have a fair hearing before a registration is cancelled"),
        ],
    },
    {
        "id": "art37",
        "label": "Article 37",
        "start": "Every person has the right, peaceably and unarmed, to assemble",
        "end": "to present petitions to public authorities.",
        "quotes": [
            ("assemble",
             "peaceably and unarmed, to assemble, to demonstrate, to picket"),
            ("petitions", "to present petitions to public authorities"),
        ],
    },
    {
        "id": "art39",
        "label": "Article 39",
        "start": "Every person has the right to freedom of movement",
        "end": "reside anywhere in Kenya.",
        "quotes": [
            ("movement", "the right to freedom of movement"),
            ("leave", "the right to leave Kenya"),
            ("enter", "the right to enter, remain in and reside anywhere in Kenya"),
        ],
    },
    {
        "id": "art40",
        "label": "Article 40",
        "start": "Subject to Article 65, every person has the right",
        "end": "found to have been unlawfully acquired.",
        "quotes": [
            ("acquire", "to acquire and own property"),
            ("arbitrary_deprivation",
             "to arbitrarily deprive a person of property of any description"),
            ("just_compensation",
             "requires prompt payment in full, of just compensation to the person"),
            ("access_to_court", "a right of access to a court of law"),
            ("intellectual",
             "support, promote and protect the intellectual property rights of "
             "the people of Kenya"),
            ("unlawful",
             "do not extend to any property that has been found to have been "
             "unlawfully acquired"),
        ],
    },
    {
        "id": "art41",
        "label": "Article 41",
        "start": "Every person has the right to fair labour practices",
        "end": "the right to engage in collective bargaining.",
        "quotes": [
            ("remuneration", "to fair remuneration"),
            ("working_conditions", "reasonable working conditions"),
            ("strike", "to go on strike"),
            ("employers_organisation",
             "to form and join an employers organisation"),
            ("administration",
             "to determine its own administration, programmes and activities"),
            ("collective_bargaining",
             "the right to engage in collective bargaining"),
        ],
    },
    {
        "id": "art44",
        "label": "Article 44",
        "start": "Every person has the right to use the language",
        "end": "perform, observe or undergo any cultural practice or rite.",
        "quotes": [
            ("cultural_life",
             "to use the language, and to participate in the cultural life, of "
             "the person's choice"),
            ("enjoy_culture",
             "to enjoy the person's culture and use the person's language"),
            ("associations",
             "to form, join and maintain cultural and linguistic associations"),
            ("no_compulsion",
             "A person shall not compel another person to perform, observe or "
             "undergo any cultural practice or rite"),
        ],
    },
    {
        "id": "art45",
        "label": "Article 45",
        "start": "The family is the natural and fundamental unit of society",
        "end": "are consistent with this Constitution.",
        "quotes": [
            ("recognition",
             "shall enjoy the recognition and protection of the State"),
            ("marry",
             "the right to marry a person of the opposite sex, based on the "
             "free consent of the parties"),
            ("equal_rights",
             "entitled to equal rights at the time of the marriage, during the "
             "marriage and at the dissolution of the marriage"),
            ("tradition",
             "marriages concluded under any tradition, or system of religious, "
             "personal or family law"),
        ],
    },
    {
        "id": "art48",
        "label": "Article 48",
        "start": "The State shall ensure access to justice for all persons",
        "end": "shall not impede access to justice.",
        "quotes": [
            ("access", "The State shall ensure access to justice for all persons"),
            ("reasonable_fee",
             "if any fee is required, it shall be reasonable and shall not "
             "impede access to justice"),
        ],
    },
    {
        "id": "art52",
        "label": "Article 52",
        "start": "This Part elaborates certain rights to ensure greater certainty",
        "end": "shall not be construed as limiting or qualifying any right.",
        "quotes": [
            ("elaborates",
             "This Part elaborates certain rights to ensure greater certainty"),
            ("not_limiting",
             "shall not be construed as limiting or qualifying any right"),
        ],
    },
    {
        "id": "art55",
        "label": "Article 55",
        "start": "The State shall take measures, including affirmative action "
                 "programmes, to ensure that the youth",
        "end": "harmful cultural practices and exploitation.",
        "quotes": [
            ("affirmative_action", "including affirmative action programmes"),
            ("education", "access relevant education and training"),
            ("employment", "access employment"),
            ("protected",
             "are protected from harmful cultural practices and exploitation"),
        ],
    },
    {
        "id": "art56",
        "label": "Article 56",
        "start": "The State shall put in place affirmative action programmes "
                 "designed",
        "end": "water, health services and infrastructure.",
        "quotes": [
            ("representation",
             "participate and are represented in governance and other spheres "
             "of life"),
            ("opportunities",
             "provided special opportunities in educational and economic fields"),
            ("culture", "develop their cultural values, languages and practices"),
            ("services",
             "have reasonable access to water, health services and infrastructure"),
        ],
    },
    {
        "id": "art57",
        "label": "Article 57",
        "start": "The State shall take measures to ensure the rights of older "
                 "persons",
        "end": "reasonable care and assistance from their family and the State.",
        "quotes": [
            ("participation", "to fully participate in the affairs of society"),
            ("development", "to pursue their personal development"),
            ("dignity", "to live in dignity and respect and be free from abuse"),
            ("care",
             "to receive reasonable care and assistance from their family and "
             "the State"),
        ],
    },
    {
        "id": "art59",
        "label": "Article 59",
        "start": "There is established the Kenya National Human Rights and "
                 "Equality Commission",
        "end": "the status and powers of a commission under that Chapter.",
        "quotes": [
            ("promote",
             "to promote respect for human rights and develop a culture of "
             "human rights"),
            ("gender", "to promote gender equality and equity generally"),
            ("monitor",
             "to monitor, investigate and report on the observance of human "
             "rights"),
            ("complaints",
             "to receive and investigate complaints about alleged abuses of "
             "human rights"),
            ("complain", "Every person has the right to complain to the Commission"),
            ("two_or_more",
             "may restructure the Commission into two or more separate "
             "commissions"),
            ("assign",
             "assign each function of the Commission specified in this Article "
             "to one or the other"),
        ],
    },
    {
        "id": "art82",
        "label": "Article 82",
        "start": "the delimitation by the Independent Electoral and Boundaries "
                 "Commission",
        "end": "other persons or groups with special needs.",
        "quotes": [
            ("delimitation",
             "delimitation by the Independent Electoral and Boundaries "
             "Commission of electoral units"),
            ("registration",
             "the continuous registration of citizens as voters"),
            ("outside_kenya",
             "the progressive registration of citizens residing outside Kenya"),
            ("special_needs", "takes into account the special needs of"),
        ],
    },
    {
        "id": "art84",
        "label": "Article 84",
        "start": "In every election, all candidates and all political parties "
                 "shall comply",
        "end": "code of conduct prescribed by the Independent Electoral and "
               "Boundaries Commission.",
        "quotes": [
            ("comply",
             "all candidates and all political parties shall comply with the "
             "code of conduct"),
            ("code",
             "the code of conduct prescribed by the Independent Electoral and "
             "Boundaries Commission"),
        ],
    },
    {
        "id": "art86",
        "label": "Article 86",
        "start": "At every election, the Independent Electoral and Boundaries "
                 "Commission shall ensure that",
        "end": "including the safekeeping of election materials.",
        "quotes": [
            ("simple",
             "the system is simple, accurate, verifiable, secure, accountable "
             "and transparent"),
            ("counting",
             "the votes cast are counted, tabulated and the results announced "
             "promptly"),
            ("collation",
             "the results from the polling stations are openly and accurately "
             "collated"),
            ("malpractice",
             "appropriate structures and mechanisms to eliminate electoral "
             "malpractice"),
        ],
    },
    {
        "id": "art90",
        "label": "Article 90",
        "start": "Elections for the seats in Parliament provided for under "
                 "Articles 97",
        "end": "won by candidates of the political party at the general "
               "election.",
        "quotes": [
            ("party_lists",
             "proportional representation by use of party lists"),
            ("nominations",
             "nominates and submits a list of all the persons who would stand "
             "elected"),
            ("alternates", "alternates between male and female candidates"),
            ("diversity",
             "each party list reflects the regional and ethnic diversity of "
             "the people of Kenya"),
        ],
    },
    {
        "id": "art91",
        "label": "Article 91",
        "start": "have a national character as prescribed by an Act of Parliament",
        "end": "accept or use public resources to promote its interests or its "
               "candidates in elections.",
        "quotes": [
            ("national_character",
             "have a national character as prescribed by an Act of Parliament"),
            ("governing_body", "have a democratically elected governing body"),
            ("democracy",
             "promote and practise democracy through regular, fair and free "
             "elections within the party"),
            ("human_rights",
             "respect and promote human rights and fundamental freedoms, and "
             "gender equality and equity"),
            ("no_paramilitary",
             "establish or maintain a paramilitary force, militia or similar "
             "organisation"),
            ("no_bribery", "engage in bribery or other forms of corruption"),
        ],
    },
    {
        "id": "art92",
        "label": "Article 92",
        "start": "reasonable and equitable allocation of airtime",
        "end": "any other matters necessary for the management of political "
               "parties.",
        "quotes": [
            ("airtime",
             "reasonable and equitable allocation of airtime, by State- owned"),
            ("broadcast",
             "the regulation of freedom to broadcast in order to ensure fair "
             "election campaigning"),
            ("fund",
             "the establishment and management of a political parties fund"),
            ("accounts", "the accounts and audit of political parties"),
            ("public_resources",
             "restrictions on the use of public resources to promote the "
             "interests of political parties"),
        ],
    },
    {
        "id": "art93",
        "label": "Article 93",
        "start": "There is established a Parliament of Kenya",
        "end": "shall perform their respective functions in accordance with "
               "this Constitution.",
        "quotes": [
            ("two_houses",
             "which shall consist of the National Assembly and the Senate"),
            ("functions",
             "shall perform their respective functions in accordance with this "
             "Constitution"),
        ],
    },
    {
        "id": "art94",
        "label": "Article 94",
        "start": "The legislative authority of the Republic is derived from the "
                 "people",
        "end": "the principles and standards applicable to the law made under "
               "the authority.",
        "quotes": [
            ("derived",
             "The legislative authority of the Republic is derived from the "
             "people"),
            ("diversity",
             "Parliament manifests the diversity of the nation, represents the "
             "will of the people"),
            ("protect",
             "Parliament shall protect this Constitution and promote the "
             "democratic governance"),
            ("exclusive",
             "No person or body, other than Parliament, has the power to make "
             "provision having the force of law"),
            ("specification",
             "shall expressly specify the purpose and objectives for which that "
             "authority is conferred, the limits of the authority"),
        ],
    },
    {
        "id": "art95",
        "label": "Article 95",
        "start": "The National Assembly represents the people of the "
                 "constituencies",
        "end": "approves declarations of war and extensions of states of "
               "emergency.",
        "quotes": [
            ("represents",
             "represents the people of the constituencies and special interests"),
            ("deliberates",
             "deliberates on and resolves issues of concern to the people"),
            ("allocates",
             "determines the allocation of national revenue between the levels "
             "of government"),
            ("appropriates",
             "appropriates funds for expenditure by the national government"),
            ("oversight",
             "exercises oversight over national revenue and its expenditure"),
            ("war",
             "approves declarations of war and extensions of states of "
             "emergency"),
        ],
    },
    {
        "id": "art100",
        "label": "Article 100",
        "start": "Parliament shall enact legislation to promote the "
                 "representation in Parliament",
        "end": "marginalised communities.",
        "quotes": [
            ("representation",
             "Parliament shall enact legislation to promote the representation "
             "in Parliament"),
            ("groups",
             "women; (b) persons with disabilities; (c) youth; (d) ethnic and "
             "other minorities"),
        ],
    },
    {
        "id": "art104",
        "label": "Article 104",
        "start": "The electorate under Articles 97 and 98 have the right to "
                 "recall",
        "end": "the grounds on which a member may be recalled and the procedure "
               "to be followed.",
        "quotes": [
            ("recall",
             "the right to recall the member of Parliament representing their "
             "constituency"),
            ("legislation",
             "the grounds on which a member may be recalled and the procedure "
             "to be followed"),
        ],
    },
    {
        "id": "art107",
        "label": "Article 107",
        "start": "At any sitting of a House of Parliament",
        "end": "assisted by the Speaker of the Senate.",
        "quotes": [
            ("speaker", "the Speaker presides"),
            ("deputy",
             "in the absence of the Speaker, the Deputy Speaker presides"),
            ("other_member",
             "another member of the House elected by the House presides"),
            ("joint",
             "the Speaker of the National Assembly shall preside, assisted by "
             "the Speaker of the Senate"),
        ],
    },
    {
        "id": "art117",
        "label": "Article 117",
        "start": "There shall be freedom of speech and debate in Parliament",
        "end": "the chairpersons of committees and members.",
        "quotes": [
            ("freedom",
             "There shall be freedom of speech and debate in Parliament"),
            ("privileges",
             "provide for the powers, privileges and immunities of Parliament"),
        ],
    },
    {
        "id": "art118",
        "label": "Article 118",
        "start": "conduct its business in an open manner, and its sittings",
        "end": "there are justifiable reasons for the exclusion.",
        "quotes": [
            ("open",
             "conduct its business in an open manner, and its sittings and "
             "those of its committees shall be open to the public"),
            ("participation",
             "facilitate public participation and involvement in the "
             "legislative and other business"),
            ("exclusion",
             "Parliament may not exclude the public, or any media, from any "
             "sitting"),
        ],
    },
    {
        "id": "art119",
        "label": "Article 119",
        "start": "Every person has a right to petition Parliament",
        "end": "Parliament shall make provision for the procedure for the "
               "exercise of this right.",
        "quotes": [
            ("petition",
             "Every person has a right to petition Parliament to consider any "
             "matter within its authority"),
            ("procedure",
             "Parliament shall make provision for the procedure for the "
             "exercise of this right"),
        ],
    },
    {
        "id": "art120",
        "label": "Article 120",
        "start": "The official languages of Parliament shall be Kiswahili",
        "end": "the version signed by the President shall prevail.",
        "quotes": [
            ("languages",
             "The official languages of Parliament shall be Kiswahili, English "
             "and Kenyan Sign language"),
            ("conflict",
             "In case of a conflict between different language versions of an "
             "Act of Parliament"),
            ("president", "the version signed by the President shall prevail"),
        ],
    },
    {
        "id": "art124",
        "label": "Article 124",
        "start": "Each House of Parliament may establish committees",
        "end": "the proceedings of the committee and the House shall be open to "
               "the public.",
        "quotes": [
            ("committees",
             "Each House of Parliament may establish committees"),
            ("joint",
             "Parliament may establish joint committees consisting of members "
             "of both Houses"),
            ("vacancy", "a vacancy in its membership"),
            ("approval",
             "the appointment shall be considered by a committee of the "
             "relevant House"),
            ("open",
             "the proceedings of the committee and the House shall be open to "
             "the public"),
        ],
    },
    {
        "id": "art125",
        "label": "Article 125",
        "start": "Either House of Parliament, and any of its committees, has "
                 "power to summon",
        "end": "issue a commission or request to examine witnesses abroad.",
        "quotes": [
            ("summon",
             "has power to summon any person to appear before it for the "
             "purpose of giving evidence"),
            ("same_powers",
             "a House of Parliament and any of its committees has the same "
             "powers as the High Court"),
            ("attendance",
             "to enforce the attendance of witnesses and examine them on oath"),
            ("documents", "to compel the production of documents"),
            ("abroad",
             "issue a commission or request to examine witnesses abroad"),
        ],
    },
    {
        "id": "art128",
        "label": "Article 128",
        "start": "There shall be a Clerk for each House of Parliament",
        "end": "offices of members of the staff of the Clerks shall be offices "
               "in the Parliamentary Service.",
        "quotes": [
            ("clerk", "There shall be a Clerk for each House of Parliament"),
            ("appointment",
             "appointed by the Parliamentary Service Commission with the "
             "approval of the relevant House"),
            ("service", "shall be offices in the Parliamentary Service"),
        ],
    },
    {
        "id": "art60",
        "label": "Article 60",
        "start": "Land in Kenya shall be held, used and managed",
        "end": "recognised local community initiatives consistent with this Constitution.",
        "quotes": [
            ("equitable_access", "equitable access to land"),
            ("security", "security of land rights"),
            ("sustainable", "sustainable and productive management of land resources"),
            ("administration", "transparent and cost effective administration of land"),
            ("conservation",
             "sound conservation and protection of ecologically sensitive areas"),
            ("gender",
             "elimination of gender discrimination in law, customs and practices "
             "related to land"),
            ("disputes",
             "encouragement of communities to settle land disputes through "
             "recognised local community initiatives"),
        ],
    },
    {
        "id": "art61",
        "label": "Article 61",
        "start": "All land in Kenya belongs to the people of Kenya collectively",
        "end": "classified as public, community or private.",
        "quotes": [
            ("collective",
             "belongs to the people of Kenya collectively as a nation, as "
             "communities and as individuals"),
            ("classes", "classified as public, community or private"),
        ],
    },
    {
        "id": "art62",
        "label": "Article 62",
        "start": "land which at the effective date was unalienated government land",
        "end": "Public land shall not be disposed of or otherwise used except in "
               "terms of an Act of Parliament",
        "quotes": [
            ("unalienated",
             "land which at the effective date was unalienated government land"),
            ("state_organ",
             "land lawfully held, used or occupied by any State organ"),
            ("minerals", "all minerals and mineral oils as defined by law"),
            ("territorial",
             "the territorial sea, the exclusive economic zone and the sea bed"),
            ("not_classified",
             "any land not classified as private or community land under this "
             "Constitution"),
            ("county_classes", "clause (1) (a), (c), (d) or (e)"),
            ("county_trust",
             "shall vest in and be held by a county government in trust for the "
             "people resident in the county"),
            ("national_trust",
             "shall vest in and be held by the national government in trust for "
             "the people of Kenya"),
            ("disposal",
             "Public land shall not be disposed of or otherwise used except in "
             "terms of an Act of Parliament"),
        ],
    },
    {
        "id": "art63",
        "label": "Article 63",
        "start": "Community land shall vest in and be held by communities identified "
                 "on the basis of ethnicity, culture or similar community of interest",
        "end": "Parliament shall enact legislation to give effect to this Article.",
        "quotes": [
            ("ethnicity",
             "identified on the basis of ethnicity, culture or similar community "
             "of interest"),
            ("group_representatives",
             "land lawfully registered in the name of group representatives"),
            ("transferred",
             "land lawfully transferred to a specific community by any process of "
             "law"),
            ("declared",
             "any other land declared to be community land by an Act of Parliament"),
            ("forests",
             "lawfully held, managed or used by specific communities as community "
             "forests, grazing areas or shrines"),
            ("ancestral",
             "ancestral lands and lands traditionally occupied by hunter-gatherer "
             "communities"),
            ("trust_land",
             "lawfully held as trust land by the county governments"),
            ("disposal",
             "Community land shall not be disposed of or otherwise used except in "
             "terms of legislation"),
        ],
    },
    {
        "id": "art64",
        "label": "Article 64",
        "start": "Private land consists of",
        "end": "any other land declared private land under an Act of Parliament.",
        "quotes": [
            ("freehold",
             "registered land held by any person under any freehold tenure"),
            ("leasehold", "land held by any person under leasehold tenure"),
            ("act", "any other land declared private land under an Act of Parliament"),
        ],
    },
    {
        "id": "art66",
        "label": "Article 66",
        "start": "The State may regulate the use of any land",
        "end": "investments in property benefit local communities and their economies.",
        "quotes": [
            ("interests",
             "in the interest of defence, public safety, public order, public "
             "morality, public health, or land use planning"),
            ("investment",
             "investments in property benefit local communities and their economies"),
        ],
    },
    {
        "id": "art67",
        "label": "Article 67",
        "start": "There is established the National Land Commission",
        "end": "any other functions prescribed by national legislation.",
        "quotes": [
            ("manage",
             "to manage public land on behalf of the national and county governments"),
            ("policy", "to recommend a national land policy to the national government"),
            ("registration",
             "advise the national government on a comprehensive programme for the "
             "registration of title in land"),
            ("research",
             "to conduct research related to land and the use of natural resources"),
            ("injustices",
             "into present or historical land injustices, and recommend "
             "appropriate redress"),
            ("traditional",
             "to encourage the application of traditional dispute resolution "
             "mechanisms in land conflicts"),
            ("tax", "to assess tax on land and premiums on immovable property"),
            ("oversight",
             "to monitor and have oversight responsibilities over land use planning"),
        ],
    },
    {
        "id": "art65",
        "label": "Article 65(1)-(2)",
        "start": "A person who is not a citizen may hold land on the basis of leasehold tenure only",
        "end": "further provision for the operation of this Article.",
        "quotes": [
            ("ninety_nine_years", "shall not exceed ninety-nine years"),
            ("read_down", "greater than a ninety-nine year lease"),
        ],
    },
    {
        "id": "art68",
        "label": "Article 68",
        "start": "revise, consolidate and rationalise existing land laws",
        "end": "to provide for any other matter necessary to give effect to the "
               "provisions of this Chapter.",
        "quotes": [
            ("rationalise",
             "revise, consolidate and rationalise existing land laws"),
            ("principles",
             "revise sectoral land use laws in accordance with the principles "
             "set out in Article 60 (1)"),
            ("acreages",
             "to prescribe minimum and maximum land holding acreages in respect "
             "of private land"),
            ("conversion",
             "to regulate the manner in which any land may be converted from "
             "one category to another"),
            ("matrimonial",
             "to regulate the recognition and protection of matrimonial "
             "property"),
            ("public_land",
             "to protect, conserve and provide access to all public land"),
            ("grants",
             "to enable the review of all grants or dispositions of public "
             "land"),
            ("dependants",
             "to protect the dependants of deceased persons holding interests "
             "in any land"),
            ("other",
             "to provide for any other matter necessary to give effect to the "
             "provisions of this Chapter"),
        ],
    },
    {
        "id": "art71",
        "label": "Article 71",
        "start": "A transaction is subject to ratification by Parliament",
        "end": "providing for the classes of transactions subject to ratification under clause (1).",
        "quotes": [
            ("grant", "involves the grant of a right or concession"),
            ("exploitation", "for the exploitation of any natural resource of Kenya"),
            ("date", "is entered into on or after the effective date"),
            ("classes",
             "providing for the classes of transactions subject to ratification"),
        ],
    },
    {
        "id": "art72",
        "label": "Article 72",
        "start": "Parliament shall enact legislation to give full effect to the provisions of this Part",
        "end": "to give full effect to the provisions of this Part.",
        "quotes": [
            ("effect",
             "Parliament shall enact legislation to give full effect to the "
             "provisions of this Part"),
        ],
    },
    {
        "id": "art83",
        "label": "Article 83(1)",
        "start": "A person qualifies for registration as a voter at elections or referenda",
        "end": "the right to vote or stand for election.",
        "quotes": [
            ("offence_bar", "during the preceding five years"),
        ],
    },
    {
        "id": "art85",
        "label": "Article 85",
        "start": "Any person is eligible to stand as an independent candidate for election",
        "end": "in the case of a candidate for election to a county assembly.",
        "quotes": [
            ("quiet_months", "has not been a member for at least three months"),
        ],
    },
    {
        "id": "art88",
        "label": "Article 88(2)",
        "start": "There is established the Independent Electoral and Boundaries Commission",
        "end": "in accordance with this Constitution and national legislation.",
        "quotes": [
            ("cooling_years", "within the preceding five years"),
        ],
    },
    {
        "id": "art99",
        "label": "Article 99",
        "start": "Unless disqualified under clause (2), a person is eligible for election as a member of Parliament",
        "end": "marginalised communities.",
        "quotes": [
            ("assembly_voters",
             "by at least one thousand registered voters in the constituency"),
            ("senate_voters",
             "by at least two thousand registered voters in the county"),
            ("citizenship_years",
             "the ten years immediately preceding the date of election"),
            ("sentence", "imprisonment of at least six months"),
        ],
    },
    {
        "id": "art102",
        "label": "Article 102(2)-(3)",
        "start": "The term of each House of Parliament expires",
        "end": "for a total of more than twelve months.",
        "quotes": [
            ("wartime_vote", "at least two-thirds of all the members of the House"),
            ("six_months", "not more than six months at a time"),
            ("twelve_months", "a total of more than twelve months"),
        ],
    },
    {
        "id": "art103",
        "label": "Article 103(1)(b)",
        "start": "The office of a member of Parliament becomes vacant",
        "end": "to have resigned from the party.",
        "quotes": [
            ("eight_sittings", "absent from eight sittings"),
        ],
    },
    {
        "id": "art105",
        "label": "Article 105(2)",
        "start": "The High Court shall hear and determine any question whether",
        "end": "give full effect to this Article.",
        "quotes": [
            ("six_months", "within six months of the date of lodging the petition"),
        ],
    },
    {
        "id": "art106",
        "label": "Article 106(2)(c)",
        "start": "a Speaker for each House of Parliament, who shall be elected by that House",
        "end": "resigns from office in a letter addressed to the relevant House.",
        "quotes": [
            ("removal", "at least two-thirds of its members"),
        ],
    },
    {
        "id": "art111",
        "label": "Article 111",
        "start": "A special Bill concerning a county government shall proceed",
        "end": "in the form adopted by the Senate, to the President for assent.",
        "quotes": [
            ("veto", "at least two-thirds of the members of the Assembly"),
            ("refer_days", "within seven days, refer the Bill"),
        ],
    },
    {
        "id": "art112",
        "label": "Article 112(2)",
        "start": "If one House passes an ordinary Bill concerning counties",
        "end": "referred to a mediation committee under Article 113.",
        "quotes": [
            ("refer_days", "within seven days for assent"),
        ],
    },
    {
        "id": "art113",
        "label": "Article 113(3)-(4)",
        "start": "If a Bill is referred to a mediation committee under Article 112",
        "end": "the Bill is defeated.",
        "quotes": [
            ("refer_days", "within seven days for assent"),
            ("mediation_days", "within thirty days"),
        ],
    },
    {
        "id": "art114",
        "label": "Article 114",
        "start": "A money Bill may not deal with any matter other than",
        "end": "do not include any tax, public money or loan raised by a county.",
        "quotes": [
            ("definition",
             "a money Bill means a Bill, other than a Bill specified in "
             "Article 218"),
            ("taxes", "contains provisions dealing with (a) taxes"),
            ("charges",
             "the imposition of charges on a public fund or the variation or "
             "repeal of any of those charges"),
            ("appropriation",
             "the appropriation, receipt, custody, investment or issue of public "
             "money"),
            ("loans", "the raising or guaranteeing of any loan or its repayment"),
            ("incidental", "matters incidental to any of those matters"),
            ("county_excluded",
             "do not include any tax, public money or loan raised by a county"),
        ],
    },
    {
        "id": "art122",
        "label": "Article 122",
        "start": "Except as otherwise provided in this Constitution, any question proposed for decision",
        "end": "shall not be counted as a member.",
        "quotes": [
            ("majority",
             "a majority of the members in that House, present and voting"),
            ("speaker",
             "the Speaker of that House shall not be counted as a member"),
        ],
    },
    {
        "id": "art126",
        "label": "Article 126(2)",
        "start": "A sitting of either House may be held at any place",
        "end": "not more than thirty days after the election.",
        "quotes": [
            ("first_sitting", "not more than thirty days after the election"),
        ],
    },
    {
        "id": "art134",
        "label": "Article 134",
        "start": "A person who holds the office of President or who is authorised in "
                 "terms of this Constitution to exercise the powers of the President",
        "end": "the authority to confer honours in the name of the people and the "
               "Republic.",
        "quotes": [
            ("first_vote",
             "during the period commencing on the date of the first vote in a "
             "presidential election"),
            ("absent", "while the President is absent or incapacitated"),
            ("judges",
             "the nomination or appointment of the judges of the superior courts"),
            ("mercy", "the power of mercy"),
            ("honours",
             "the authority to confer honours in the name of the people and the "
             "Republic"),
        ],
    },
    {
        "id": "art137",
        "label": "Article 137(1)",
        "start": "A person qualifies for nomination as a presidential candidate",
        "end": "the Deputy President; or (c) a member of Parliament.",
        "quotes": [
            ("nominating_voters",
             "not fewer than two thousand voters from each of a majority of the counties"),
        ],
    },
    {
        "id": "art136",
        "label": "Article 136(2)",
        "start": "The President shall be elected by registered voters in a national election",
        "end": "in the circumstances contemplated in Article 146.",
        "quotes": [
            ("same_day",
             "on the same day as a general election of Members of Parliament, being "
             "the second Tuesday in August, in every fifth year"),
        ],
    },
    {
        "id": "art139",
        "label": "Article 139(1), (3)",
        "start": "If a President-elect dies after being declared elected as President",
        "end": "within sixty days after the second death.",
        "quotes": [
            ("fresh_election",
             "within sixty days after the death of the President-elect"),
            ("second_death", "within sixty days after the second death"),
        ],
    },
    {
        "id": "art140",
        "label": "Article 140",
        "start": "A person may file a petition in the Supreme Court to challenge",
        "end": "within sixty days after the determination.",
        "quotes": [
            ("petition", "within seven days after the date of the declaration"),
            ("hearing", "within fourteen days after the filing of a petition"),
            ("fresh_election", "within sixty days after the determination"),
        ],
    },
    {
        "id": "art141",
        "label": "Article 141(2)",
        "start": "The swearing in of the President-elect shall be in public",
        "end": "the procedure and ceremony for the swearing-in of a President-elect.",
        "quotes": [
            ("fourteenth_day",
             "the fourteenth day after the date of the declaration"),
            ("seventh_day",
             "the seventh day following the date on which the court renders a decision"),
        ],
    },
    {
        "id": "art146",
        "label": "Article 146(2)",
        "start": "The office of President shall become vacant if the holder of the office",
        "end": "as President, in any other case.",
        "quotes": [
            ("vacancy_election",
             "an election to the office of President shall be held within sixty days"),
        ],
    },
    {
        "id": "art147",
        "label": "Article 147",
        "start": "The Deputy President shall be the principal assistant of the President",
        "end": "The Deputy President shall not hold any other State or public office.",
        "quotes": [
            ("principal",
             "the principal assistant of the President"),
            ("assigned",
             "perform the functions conferred by this Constitution and any other "
             "functions of the President as the President may assign"),
            ("acting",
             "the Deputy President shall act as the President"),
            ("no_other",
             "shall not hold any other State or public office"),
        ],
    },
    {
        "id": "art149",
        "label": "Article 149",
        "start": "Within fourteen days after a vacancy in the office of Deputy President arises",
        "end": "as Deputy President, in any other case.",
        "quotes": [
            ("nomination", "within fourteen days after a vacancy"),
            ("assembly_vote", "within sixty days after receiving it"),
            ("half_term", "more than two and a half years remain"),
        ],
    },
    {
        "id": "art152",
        "label": "Article 152",
        "start": "The Cabinet consists of",
        "end": "the President shall dismiss the Cabinet Secretary.",
        "quotes": [
            ("cabinet_size",
             "not fewer than fourteen and not more than twenty-two Cabinet Secretaries"),
            ("mover", "at least one-quarter of all the members"),
            ("committee_trigger", "at least one-third of the members"),
            ("committee_size", "comprising eleven of its members"),
            ("committee_report", "within ten days, report to the Assembly"),
            ("dismissal_vote",
             "supported by a majority of the members of the National Assembly"),
        ],
    },
    {
        "id": "art154",
        "label": "Article 154",
        "start": "There is established the office of Secretary to the Cabinet",
        "end": "may resign from office by giving notice, in writing, to the President.",
        "quotes": [
            ("office",
             "There is established the office of Secretary to the Cabinet, which "
             "is an office in the public service"),
            ("appointment",
             "be nominated and, with the approval of the National Assembly, "
             "appointed by the President"),
            ("cabinet_office", "have charge of the Cabinet office"),
            ("minutes",
             "arranging the business, and keeping the minutes, of the Cabinet"),
            ("convey",
             "convey the decisions of the Cabinet to the appropriate persons or "
             "authorities"),
            ("other", "have other functions as directed by the Cabinet"),
            ("resign",
             "may resign from office by giving notice, in writing, to the "
             "President"),
        ],
    },
    {
        "id": "art155",
        "label": "Article 155",
        "start": "There is established the office of Principal Secretary",
        "end": "may resign from office by giving notice, in writing, to the President.",
        "quotes": [
            ("department",
             "Each State department shall be under the administration of a "
             "Principal Secretary"),
            ("commission",
             "from among persons recommended by the Public Service Commission"),
            ("appointment",
             "with the approval of the National Assembly, appoint Principal "
             "Secretaries"),
            ("reassign", "The President may re-assign a Principal Secretary"),
            ("resign",
             "may resign from office by giving notice, in writing, to the "
             "President"),
        ],
    },
    {
        "id": "art156",
        "label": "Article 156",
        "start": "There is established the office of Attorney-General",
        "end": "may be exercised in person or by subordinate officers acting in "
               "accordance with general or special instructions.",
        "quotes": [
            ("adviser", "is the principal legal adviser to the Government"),
            ("represent",
             "shall represent the national government in court or in any other "
             "legal proceedings"),
            ("other",
             "shall perform any other functions conferred on the office by an Act "
             "of Parliament or by the President"),
            ("friend", "appear as a friend of the court in any civil proceedings"),
            ("rule_of_law",
             "promote, protect and uphold the rule of law and defend the public "
             "interest"),
            ("subordinate",
             "may be exercised in person or by subordinate officers acting in "
             "accordance with general or special instructions"),
        ],
    },
    {
        "id": "art158",
        "label": "Article 158",
        "start": "The Director of Public Prosecutions may be removed from office only on the grounds",
        "end": "notice, in writing, to the President.",
        "quotes": [
            ("suspension",
             "within fourteen days, suspend the Director of Public Prosecutions"),
            ("judges",
             "four members from among persons who hold or have held office as a "
             "judge of a superior court"),
            ("advocate", "at least fifteen years' standing"),
            ("tribunal_advocate", "one advocate of at least fifteen years"),
            ("others", "two other persons with experience in public affairs"),
            ("half_pay", "shall be entitled to half of their remuneration"),
        ],
    },
    {
        "id": "art129",
        "label": "Article 129",
        "start": "Executive authority derives from the people of Kenya",
        "end": "well- being and benefit.",
        "quotes": [
            ("from_the_people",
             "Executive authority derives from the people of Kenya"),
            ("service",
             "Executive authority shall be exercised in a manner compatible "
             "with the principle of service to the people of Kenya"),
        ],
    },
    {
        "id": "art130",
        "label": "Article 130",
        "start": "The national executive of the Republic comprises",
        "end": "regional and ethnic diversity of the people of Kenya.",
        "quotes": [
            ("composition",
             "comprises the President, the Deputy President and the rest of "
             "the Cabinet"),
            ("diversity",
             "shall reflect the regional and ethnic diversity of the people of "
             "Kenya"),
        ],
    },
    {
        "id": "art131",
        "label": "Article 131",
        "start": "is the Head of State and Government",
        "end": "The President shall not hold any other State or public office.",
        "quotes": [
            ("head_of_state", "is the Head of State and Government"),
            ("executive_authority",
             "exercises the executive authority of the Republic, with the "
             "assistance of the Deputy President and Cabinet Secretaries"),
            ("commander_in_chief",
             "is the Commander-in-Chief of the Kenya Defence Forces"),
            ("security_chair",
             "is the chairperson of the National Security Council"),
            ("unity", "is a symbol of national unity"),
            ("safeguard", "respect, uphold and safeguard this Constitution"),
            ("human_rights",
             "ensure the protection of human rights and fundamental freedoms "
             "and the rule of law"),
            ("no_other_office",
             "The President shall not hold any other State or public office"),
        ],
    },
    {
        "id": "art132",
        "label": "Article 132",
        "start": "address the opening of each newly elected Parliament",
        "end": "through the actions of the relevant Cabinet Secretaries.",
        "quotes": [
            ("opening", "address the opening of each newly elected Parliament"),
            ("annual_address",
             "address a special sitting of Parliament once every year"),
            ("national_values",
             "report, in an address to the nation, on all the measures taken "
             "and the progress achieved in the realisation of the national "
             "values"),
            ("gazette",
             "publish in the Gazette the details of the measures and progress "
             "under sub-paragraph (i)"),
            ("international_report",
             "submit a report for debate to the National Assembly on the "
             "progress made in fulfilling the international obligations of the "
             "Republic"),
            ("appointments",
             "The President shall nominate and, with the approval of the "
             "National Assembly, appoint, and may dismiss"),
            ("diplomats",
             "high commissioners, ambassadors and diplomatic and consular "
             "representatives"),
            ("chair_cabinet", "chair Cabinet meetings"),
            ("assign",
             "by a decision published in the Gazette, assign responsibility "
             "for the implementation and administration of any Act of "
             "Parliament to a Cabinet Secretary"),
            ("declare_war", "with the approval of Parliament, declare war"),
            ("fulfil",
             "The President shall ensure that the international obligations of "
             "the Republic are fulfilled through the actions of the relevant "
             "Cabinet Secretaries"),
        ],
    },
    {
        "id": "art135",
        "label": "Article 135",
        "start": "A decision of the President in the performance of any function",
        "end": "shall bear the seal and signature of the President.",
        "quotes": [
            ("in_writing",
             "A decision of the President in the performance of any function "
             "of the President under this Constitution shall be in writing"),
            ("seal", "shall bear the seal and signature of the President"),
        ],
    },
    {
        "id": "art143",
        "label": "Article 143",
        "start": "Criminal proceedings shall not be instituted or continued in any court against the President",
        "end": "which prohibits such immunity.",
        "quotes": [
            ("criminal",
             "Criminal proceedings shall not be instituted or continued in any "
             "court against the President"),
            ("civil",
             "Civil proceedings shall not be instituted in any court against "
             "the President"),
            ("tolling",
             "shall not be taken into account in calculating the period of "
             "time prescribed by that law"),
            ("treaty",
             "shall not extend to a crime for which the President may be "
             "prosecuted under any treaty to which Kenya is party"),
        ],
    },
    {
        "id": "art150",
        "label": "Article 150",
        "start": "The Deputy President may be removed from office",
        "end": "removal of the Deputy President.",
        "quotes": [
            ("incapacity",
             "on the ground of physical or mental incapacity to perform the "
             "functions of the office"),
            ("impeachment", "on impeachment"),
            ("gross_violation",
             "on the ground of a gross violation of a provision of this "
             "Constitution or any other law"),
            ("crime",
             "where there are serious reasons to believe that the Deputy "
             "President has committed a crime under national or international "
             "law"),
            ("misconduct", "for gross misconduct"),
            ("borrowed",
             "The provisions of Articles 144 and 145 relating to the removal "
             "of the President shall apply"),
        ],
    },
    {
        "id": "art151",
        "label": "Article 151",
        "start": "The remuneration and benefits payable to the President and the Deputy President shall be a charge on the Consolidated Fund",
        "end": "shall not be varied to their disadvantage during their lifetime.",
        "quotes": [
            ("consolidated_fund", "shall be a charge on the Consolidated Fund"),
            ("in_office",
             "shall not be varied to their disadvantage while in office"),
            ("retirement",
             "the facilities available to and the privileges enjoyed by them, "
             "shall not be varied to their disadvantage during their lifetime"),
        ],
    },
    {
        "id": "art153",
        "label": "Article 153",
        "start": "A decision by the Cabinet shall be in writing",
        "end": "provide Parliament with full and regular reports concerning matters under their control.",
        "quotes": [
            ("in_writing", "A decision by the Cabinet shall be in writing"),
            ("accountable",
             "Cabinet Secretaries are accountable individually, and "
             "collectively, to the President"),
            ("attend",
             "A Cabinet Secretary shall attend before a committee of the "
             "National Assembly, or the Senate, when required by the committee"),
            ("act", "act in accordance with this Constitution"),
            ("reports",
             "provide Parliament with full and regular reports concerning "
             "matters under their control"),
        ],
    },
    {
        "id": "art159",
        "label": "Article 159",
        "start": "Judicial authority is derived from the people and vests in",
        "end": "is inconsistent with this Constitution or any written law.",
        "quotes": [
            ("from_the_people",
             "Judicial authority is derived from the people"),
            ("justice_to_all",
             "justice shall be done to all, irrespective of status"),
            ("no_delay", "justice shall not be delayed"),
            ("alternative_dispute",
             "alternative forms of dispute resolution including "
             "reconciliation, mediation, arbitration and traditional dispute "
             "resolution mechanisms shall be promoted"),
            ("technicalities",
             "justice shall be administered without undue regard to "
             "procedural technicalities"),
            ("constitution_promoted",
             "the purpose and principles of this Constitution shall be "
             "protected and promoted"),
            ("bill_of_rights", "contravenes the Bill of Rights"),
            ("repugnant",
             "is repugnant to justice and morality or results in outcomes "
             "that are repugnant to justice or morality"),
            ("inconsistent",
             "is inconsistent with this Constitution or any written law"),
        ],
    },
    {
        "id": "art160",
        "label": "Article 160",
        "start": "In the exercise of judicial authority, the Judiciary, as constituted by Article 161",
        "end": "in the lawful performance of a judicial function.",
        "quotes": [
            ("subject_only",
             "shall be subject only to this Constitution and the law and "
             "shall not be subject to the control or direction of any person "
             "or authority"),
            ("not_abolished",
             "shall not be abolished while there is a substantive holder of "
             "the office"),
            ("consolidated_fund", "shall be a charge on the Consolidated Fund"),
            ("not_varied",
             "shall not be varied to the disadvantage of that judge"),
            ("immunity",
             "not liable in an action or suit in respect of anything done or "
             "omitted to be done in good faith"),
        ],
    },
    {
        "id": "art161",
        "label": "Article 161",
        "start": "The Judiciary consists of the judges of the superior courts",
        "end": "may establish other offices of registrar as may be necessary.",
        "quotes": [
            ("chief_justice", "Chief Justice, who shall be the Head of the Judiciary"),
            ("deputy",
             "Deputy Chief Justice, who shall be the Deputy Head of the Judiciary"),
            ("registrar",
             "Chief Registrar of the Judiciary, who shall be the chief "
             "administrator and accounting officer of the Judiciary"),
            ("other_registrars",
             "may establish other offices of registrar as may be necessary"),
        ],
    },
    {
        "id": "art162",
        "label": "Article 162",
        "start": "The superior courts are the Supreme Court, the Court of Appeal, the High Court",
        "end": "The subordinate courts are the courts established under Article 169, "
               "or by Parliament in accordance with that Article.",
        "quotes": [
            ("superior",
             "The superior courts are the Supreme Court, the Court of Appeal, the "
             "High Court"),
            ("labour", "employment and labour relations"),
            ("environment",
             "the environment and the use and occupation of, and title to, land"),
            ("subordinate",
             "The subordinate courts are the courts established under Article 169"),
        ],
    },
    {
        "id": "art163",
        "label": "Article 163(1)-(2)",
        "start": "There is established the Supreme Court, which shall consists",
        "end": "further provision for the operation of the Supreme Court.",
        "quotes": [
            ("other_judges", "five other judges"),
            ("quorum", "composed of five judges"),
        ],
    },
    {
        "id": "art164",
        "label": "Article 164(1)",
        "start": "There is established the Court of Appeal, which",
        "end": "any other court or tribunal as prescribed by an Act of Parliament.",
        "quotes": [
            ("judges_floor", "not fewer than twelve"),
        ],
    },
    {
        "id": "art166",
        "label": "Article 166(3)-(5)",
        "start": "Each judge of a superior court shall be appointed from among persons who",
        "end": "held the qualifications specified in paragraphs (a) and (b) for a period amounting, in the aggregate, to ten years.",
        "quotes": [
            ("supreme_experience", "at least fifteen years"),
            ("lower_experience", "at least ten years"),
        ],
    },
    {
        "id": "art167",
        "label": "Article 167(1)-(2)",
        "start": "A judge shall retire from office on attaining the age of seventy years",
        "end": "may resign from office by giving notice, in writing, to the President.",
        "quotes": [
            ("retirement", "the age of seventy years"),
            ("early", "after attaining the age of sixty-five years"),
            ("chief_justice", "a maximum of ten years"),
        ],
    },
    {
        "id": "art169",
        "label": "Article 169",
        "start": "the Magistrates courts",
        "end": "Parliament shall enact legislation conferring jurisdiction, functions "
               "and powers on the courts established under clause (1).",
        "quotes": [
            ("magistrates", "the Magistrates courts"),
            ("kadhis", "the Kadhis"),
            ("martial", "the Courts Martial"),
            ("other",
             "any other court or local tribunal as may be established by an Act of "
             "Parliament"),
            ("legislation",
             "Parliament shall enact legislation conferring jurisdiction, functions "
             "and powers"),
        ],
    },
    {
        "id": "art170",
        "label": "Article 170(1)",
        "start": "There shall be a Chief Kadhi and such number, being not fewer than three",
        "end": "submit to the jurisdiction of the Kadhi",
        "quotes": [
            ("kadhi_floor", "not fewer than three"),
        ],
    },
    {
        "id": "art171",
        "label": "Article 171",
        "start": "There is established the Judicial Service Commission",
        "end": "one further term of five years.",
        "quotes": [
            ("advocate_experience", "at least fifteen years' experience"),
            ("supreme_judge",
             "one Supreme Court judge elected by the judges of the Supreme Court"),
            ("appeal_judge",
             "one Court of Appeal judge elected by the judges of the Court of Appeal"),
            ("high_court_and_magistrate", "one High Court judge and one magistrate"),
            ("advocates", "two advocates, one a woman and one a man"),
            ("public", "one woman and one man to represent the public"),
            ("term",
             "a term of five years and shall be eligible to be nominated for one further term of five years"),
        ],
    },
    {
        "id": "art172",
        "label": "Article 172",
        "start": "The Judicial Service Commission shall promote and facilitate the independence and accountability",
        "end": "the promotion of gender equality.",
        "quotes": [
            ("recommend",
             "recommend to the President persons for appointment as judges"),
            ("conditions",
             "review and make recommendations on the conditions of service of"),
            ("appoint_discipline",
             "appoint, receive complaints against, investigate and remove from "
             "office or otherwise discipline registrars, magistrates, other "
             "judicial officers and other staff of the Judiciary"),
            ("training",
             "prepare and implement programmes for the continuing education "
             "and training of judges and judicial officers"),
            ("advise",
             "advise the national government on improving the efficiency of "
             "the administration of justice"),
            ("competitiveness",
             "competitiveness and transparent processes of appointment of "
             "judicial officers"),
            ("gender", "the promotion of gender equality"),
        ],
    },
    {
        "id": "art173",
        "label": "Article 173",
        "start": "There is established a fund to be known as the Judiciary Fund",
        "end": "Parliament shall enact legislation to provide for the regulation of the Fund.",
        "quotes": [
            ("administrator",
             "which shall be administered by the Chief Registrar of the "
             "Judiciary"),
            ("purpose",
             "The Fund shall be used for administrative expenses of the "
             "Judiciary"),
            ("estimates",
             "the Chief Registrar shall prepare estimates of expenditure for "
             "the following year, and submit them to the National Assembly for "
             "approval"),
            ("charge",
             "the expenditure of the Judiciary shall be a charge on the "
             "Consolidated Fund and the funds shall be paid directly into the "
             "Judiciary Fund"),
            ("legislation",
             "Parliament shall enact legislation to provide for the regulation "
             "of the Fund"),
        ],
    },
    {
        "id": "art174",
        "label": "Article 174",
        "start": "The objects of the devolution of government are",
        "end": "and the separation of",
        "quotes": [
            ("democratic", "to promote democratic and accountable exercise of power"),
            ("unity", "to foster national unity by recognising diversity"),
            ("self_governance",
             "to give powers of self-governance to the people"),
            ("minorities",
             "protect and promote the interests and rights of minorities and "
             "marginalised communities"),
            ("equitable",
             "ensure equitable sharing of national and local resources throughout "
             "Kenya"),
        ],
    },
    {
        "id": "art175",
        "label": "Article 175(c)",
        "start": "County governments established under this Constitution shall reflect the following principles",
        "end": "shall be of the same gender.",
        "quotes": [
            ("gender_cap",
             "no more than two-thirds of the members of representative bodies"),
        ],
    },
    {
        "id": "art179",
        "label": "Article 179(3)",
        "start": "The executive authority of the county is vested in, and exercised by, a county executive committee",
        "end": "appointed under clause (2) (b) cease to hold office.",
        "quotes": [
            ("one_third",
             "one-third of the number of members of the county assembly"),
            ("ten_members", "ten, if the assembly has thirty or more members"),
        ],
    },
    {
        "id": "art182",
        "label": "Article 182",
        "start": "The office of the county governor shall become vacant",
        "end": "following the next election held under Article 180 (1).",
        "quotes": [
            ("sentence", "imprisonment for at least twelve months"),
            ("half_term", "more than two and a half years remain"),
            ("vacancy_election",
             "within sixty days after the speaker assumes the office"),
        ],
    },
    {
        "id": "art183",
        "label": "Article 183",
        "start": "A county executive committee shall",
        "end": "full and regular reports on matters relating to the county.",
        "quotes": [
            ("county_legislation", "implement county legislation"),
            ("national_legislation",
             "implement, within the county, national legislation to the extent "
             "that the legislation so requires"),
            ("coordinate",
             "manage and coordinate the functions of the county administration "
             "and its departments"),
            ("other",
             "perform any other functions conferred on it by this Constitution "
             "or national legislation"),
            ("reports",
             "provide the county assembly with full and regular reports on "
             "matters relating to the county"),
        ],
    },
    {
        "id": "art187",
        "label": "Article 187",
        "start": "A function or power of government at one level may be transferred",
        "end": "assigned by the Fourth Schedule.",
        "quotes": [
            ("effective",
             "the function or power would be more effectively performed or "
             "exercised by the receiving government"),
            ("not_prohibited",
             "is not prohibited by the legislation under which it is to be "
             "performed or exercised"),
            ("resources",
             "arrangements shall be put in place to ensure that the resources "
             "necessary for the performance of the function"),
            ("responsibility",
             "constitutional responsibility for the performance of the function "
             "or exercise of the power shall remain with the government to which "
             "it is assigned by the Fourth Schedule"),
        ],
    },
    {
        "id": "art188",
        "label": "Article 188(1)(b)",
        "start": "The boundaries of a county may be altered only by a resolution",
        "end": "and (g) geographical features.",
        "quotes": [
            ("assembly",
             "at least two-thirds of all of the members of the Assembly"),
            ("senate", "at least two-thirds of all of the county delegations"),
        ],
    },
    {
        "id": "art192",
        "label": "Article 192(5)",
        "start": "The President may suspend a county government",
        "end": "elections for the relevant county government shall be held.",
        "quotes": [
            ("suspension_days", "shall not extend beyond a period of ninety days"),
        ],
    },
    {
        "id": "art193",
        "label": "Article 193(1)",
        "start": "Unless disqualified under clause (2), a person is eligible for election as a member of a county assembly",
        "end": "review of the relevant sentence or decision has been exhausted.",
        "quotes": [
            ("ward_voters", "at least five hundred registered voters"),
            ("cooling_years", "within the five years immediately before"),
            ("citizenship_years", "the ten years immediately preceding"),
            ("sentence", "at least six months"),
        ],
    },
    {
        "id": "art181",
        "label": "Article 181",
        "start": "A county governor may be removed from office on any of",
        "end": "functions of office",
        "quotes": [
            ("violation", "gross violation of this Constitution or any other law"),
            ("crime", "committed a crime under national or international law"),
            ("abuse", "abuse of office or gross misconduct"),
            ("incapacity",
             "physical or mental incapacity to perform the functions of office"),
        ],
    },
    {
        "id": "art184",
        "label": "Article 184",
        "start": "National legislation shall provide for the governance",
        "end": "and for their governance.",
        "quotes": [
            ("classification",
             "establish criteria for classifying areas as urban areas and cities"),
            ("principles",
             "establish the principles of governance and management of urban areas "
             "and cities"),
            ("participation",
             "provide for participation by residents in the governance of urban "
             "areas and cities"),
            ("categories",
             "mechanisms for identifying different categories of urban areas and "
             "cities"),
        ],
    },
    {
        "id": "art185",
        "label": "Article 185",
        "start": "The legislative authority of a county is vested in",
        "end": "development and management of its infrastructure",
        "quotes": [
            ("vested",
             "the legislative authority of a county is vested in, and exercised "
             "by, its county assembly"),
            ("laws",
             "make any laws that are necessary for, or incidental to, the "
             "effective performance"),
            ("oversight",
             "exercise oversight over the county executive committee"),
            ("plans", "receive and approve plans and policies for"),
        ],
    },
    {
        "id": "art186",
        "label": "Article 186",
        "start": "Except as otherwise provided by this Constitution",
        "end": "on any matter.",
        "quotes": [
            ("fourth_schedule",
             "the functions and powers of the national government and the county "
             "governments, respectively, are as set out in the Fourth Schedule"),
            ("concurrent",
             "within the concurrent jurisdiction of each of those levels of "
             "government"),
            ("residual",
             "not assigned by this Constitution or national legislation to a "
             "county is a function or power of the national government"),
            ("parliament",
             "Parliament may legislate for the Republic on any matter"),
        ],
    },
    {
        "id": "art189",
        "label": "Article 189",
        "start": "Government at either level shall",
        "end": "including negotiation, mediation and arbitration.",
        "quotes": [
            ("integrity",
             "respects the functional and institutional integrity of government "
             "at the other level"),
            ("assist",
             "assist, support and consult and, as appropriate, implement the "
             "legislation of the other level"),
            ("liaise",
             "liaise with government at the other level for the purpose of"),
            ("joint", "may set up joint committees and joint authorities"),
            ("dispute", "make every reasonable effort to settle the dispute"),
        ],
    },
    {
        "id": "art190",
        "label": "Article 190",
        "start": "Parliament shall by legislation ensure that county",
        "end": "by which the Senate may bring the",
        "quotes": [
            ("support",
             "ensure that county governments have adequate support to enable them "
             "to perform their functions"),
            ("financial_systems",
             "operate financial management systems that comply with any "
             "requirements prescribed by national legislation"),
            ("intervention",
             "provide for intervention by the national government if a county "
             "government"),
            ("notice",
             "require notice to be given to a county government of any measures "
             "that the national government intends to take"),
            ("resume",
             "assist the county government to resume full responsibility for its "
             "functions"),
        ],
    },
    {
        "id": "art191",
        "label": "Article 191",
        "start": "This Article applies to conflicts between national and county legislation",
        "end": "to the extent of the inconsistency.",
        "quotes": [
            ("uniform", "applies uniformly throughout Kenya"),
            ("unreasonable",
             "aimed at preventing unreasonable action by a county"),
            ("conditions",
             "a matter that cannot be regulated effectively by legislation "
             "enacted by the individual counties"),
            ("national_security", "the maintenance of national security"),
            ("reasonable_interpretation",
             "prefer a reasonable interpretation of the legislation that avoids a "
             "conflict"),
            ("inoperative",
             "the other provision is inoperative to the extent of the "
             "inconsistency"),
        ],
    },
    {
        "id": "art195",
        "label": "Article 195",
        "start": "A county assembly or any of its committees has power to",
        "end": "examine witnesses abroad.",
        "quotes": [
            ("summon",
             "summon any person to appear before it for the purpose of giving "
             "evidence or providing information"),
            ("attendance",
             "enforce the attendance of witnesses and examining them on oath, "
             "affirmation or otherwise"),
            ("documents", "compel the production of documents"),
            ("abroad",
             "issue a commission or request to examine witnesses abroad"),
        ],
    },
    {
        "id": "art196",
        "label": "Article 196",
        "start": "conduct its business in an open manner, and hold its sittings",
        "end": "their committees and members.",
        "quotes": [
            ("open",
             "conduct its business in an open manner, and hold its sittings and "
             "those of its committees, in public"),
            ("participation",
             "facilitate public participation and involvement in the legislative "
             "and other business of the assembly"),
            ("exclude",
             "may not exclude the public, or any media, from any sitting"),
            ("privileges",
             "powers, privileges and immunities of county assemblies, their "
             "committees and members"),
        ],
    },
    {
        "id": "art198",
        "label": "Article 198",
        "start": "While an election is being held to constitute a county",
        "end": "is constituted after the",
        "quotes": [
            ("remains",
             "the executive committee of the county, as last constituted, remains "
             "competent"),
            ("administrative",
             "remains competent to perform administrative functions"),
            ("constituted",
             "until a new executive committee is constituted after"),
        ],
    },
    {
        "id": "art199",
        "label": "Article 199",
        "start": "County legislation does not take effect unless published",
        "end": "publication of county legislation.",
        "quotes": [
            ("gazette",
             "county legislation does not take effect unless published in the "
             "Gazette"),
            ("additional",
             "may prescribe additional requirements in respect of the publication "
             "of county legislation"),
        ],
    },
    {
        "id": "art200",
        "label": "Article 200",
        "start": "Parliament shall enact legislation providing for all matters necessary",
        "end": "the suspension of assemblies and executive committees.",
        "quotes": [
            ("necessary",
             "all matters necessary or convenient to give effect to this Chapter"),
            ("capital",
             "the governance of the capital city, other cities and urban areas"),
            ("transfer",
             "the transfer of functions and powers by one level of government to "
             "another"),
            ("offices",
             "the manner of election or appointment of persons to, and their "
             "removal from, offices in county governments"),
            ("quorum",
             "the procedure of assemblies and executive committees, including the "
             "chairing and frequency of meetings, quorums and voting"),
        ],
    },
    {
        "id": "art201",
        "label": "Article 201",
        "start": "The following principles shall guide all aspects of public finance in the Republic",
        "end": "fiscal reporting shall be clear.",
        "quotes": [
            ("openness",
             "openness and accountability, including public participation in "
             "financial matters"),
            ("equitable_society",
             "the public finance system shall promote an equitable society"),
            ("generations",
             "shared equitably between present and future generations"),
            ("prudent",
             "public money shall be used in a prudent and responsible way"),
            ("reporting",
             "financial management shall be responsible, and fiscal reporting "
             "shall be clear"),
        ],
    },
    {
        "id": "art202",
        "label": "Article 202",
        "start": "Revenue raised nationally shall be shared equitably among the national and county governments",
        "end": "either conditionally or unconditionally.",
        "quotes": [
            ("sharing",
             "Revenue raised nationally shall be shared equitably among the "
             "national and county governments"),
            ("conditional", "either conditionally or unconditionally"),
        ],
    },
    {
        "id": "art205",
        "label": "Article 205",
        "start": "When a Bill that includes provisions dealing with the sharing of revenue",
        "end": "each House shall consider the recommendations before voting on the Bill.",
        "quotes": [
            ("commission",
             "the Commission on Revenue Allocation shall consider those "
             "provisions and may make recommendations"),
            ("tabled",
             "Any recommendations made by the Commission shall be tabled in "
             "Parliament"),
        ],
    },
    {
        "id": "art206",
        "label": "Article 206",
        "start": "There is established the Consolidated Fund into which shall be paid all money",
        "end": "unless the Controller of Budget has approved the withdrawal.",
        "quotes": [
            ("excluded",
             "is reasonably excluded from the Fund by an Act of Parliament"),
            ("retained",
             "be retained by the State organ that received it"),
            ("appropriation", "in accordance with an appropriation by an Act of Parliament"),
            ("charge",
             "as a charge against the Fund as authorised by this Constitution or "
             "an Act of Parliament"),
            ("controller",
             "unless the Controller of Budget has approved the withdrawal"),
        ],
    },
    {
        "id": "art207",
        "label": "Article 207",
        "start": "There shall be established a Revenue Fund for each county government",
        "end": "the management of those funds.",
        "quotes": [
            ("charge",
             "as a charge against the Revenue Fund that is provided for by an Act "
             "of Parliament or by legislation of the county"),
            ("appropriation",
             "as authorised by an appropriation by legislation of the county"),
            ("controller",
             "unless the Controller of Budget has approved the withdrawal"),
            ("further",
             "make further provision for the withdrawal of funds from a county "
             "Revenue Fund"),
        ],
    },
    {
        "id": "art208",
        "label": "Article 208",
        "start": "There is established a Contingencies Fund",
        "end": "urgent and unforeseen need for expenditure for which there is no other authority.",
        "quotes": [
            ("fund",
             "There is established a Contingencies Fund, the operation of which "
             "shall be in accordance with an Act of Parliament"),
            ("urgent",
             "urgent and unforeseen need for expenditure for which there is no "
             "other authority"),
        ],
    },
    {
        "id": "art209",
        "label": "Article 209",
        "start": "Only the national government may impose",
        "end": "the national mobility of goods, services, capital or labour.",
        "quotes": [
            ("income", "income tax"),
            ("value_added", "value-added tax"),
            ("customs", "customs duties and other duties on import and export goods"),
            ("excise", "excise tax"),
            ("property", "property rates"),
            ("entertainment", "entertainment taxes"),
            ("charges", "may impose charges for the services they provide"),
        ],
    },
    {
        "id": "art210",
        "label": "Article 210",
        "start": "No tax or licensing fee may be imposed, waived or varied except as provided by legislation.",
        "end": "the nature of the work of the State officer.",
        "quotes": [
            ("record",
             "a public record of each waiver shall be maintained together with the "
             "reason for the waiver"),
            ("auditor",
             "each waiver, and the reason for it, shall be reported to the "
             "Auditor-General"),
            ("office", "the office held by that State officer"),
            ("nature", "the nature of the work of the State officer"),
        ],
    },
    {
        "id": "art212",
        "label": "Article 212",
        "start": "A county government may borrow only",
        "end": "with the approval of the county government\u2019s assembly.",
        "quotes": [
            ("guarantee", "if the national government guarantees the loan"),
            ("approval", "with the approval of the county government\u2019s assembly"),
        ],
    },
    {
        "id": "art214",
        "label": "Article 214",
        "start": "The public debt is a charge on the Consolidated Fund",
        "end": "securities issued or guaranteed by the national government.",
        "quotes": [
            ("charge", "The public debt is a charge on the Consolidated Fund"),
            ("definition",
             "all financial obligations attendant to loans raised or guaranteed"),
        ],
    },
    {
        "id": "art216",
        "label": "Article 216",
        "start": "The principal function of the Commission on Revenue Allocation is to make recommendations",
        "end": "county assemblies and county executives.",
        "quotes": [
            ("between", "between the national and county governments"),
            ("among", "among the county governments"),
            ("criteria",
             "to promote and give effect to the criteria set out in Article 203 (1)"),
            ("sources",
             "to define and enhance the revenue sources of the national and county "
             "governments"),
            ("fiscal", "to encourage fiscal responsibility"),
            ("submit",
             "The Commission shall submit its recommendations to the Senate, the "
             "National Assembly, the national executive"),
        ],
    },
    {
        "id": "art217",
        "label": "Article 217",
        "start": "Once every five years, the Senate shall, by resolution, determine the basis",
        "end": "apply to a resolution under clause (8).",
        "quotes": [
            ("five_years", "Once every five years"),
            ("refer", "Within ten days"),
            ("assembly_days", "Within sixty days"),
            ("assembly_amendment",
             "at least two-thirds of the members of the Assembly"),
            ("senate_amendment", "at least two-thirds of its members"),
        ],
    },
    {
        "id": "art218",
        "label": "Article 218(1)",
        "start": "At least two months before the end of each financial year, there shall be introduced in Parliament",
        "end": "with an explanation for each such deviation.",
        "quotes": [
            ("lead_months",
             "At least two months before the end of each financial year"),
        ],
    },
    {
        "id": "art219",
        "label": "Article 219",
        "start": "A county\u2019s share of revenue raised by the national government shall be transferred",
        "end": "except when the transfer has been stopped under Article 225.",
        "quotes": [
            ("delay",
             "transferred to the county without undue delay and without deduction"),
            ("stop", "except when the transfer has been stopped under Article 225"),
        ],
    },
    {
        "id": "art220",
        "label": "Article 220",
        "start": "Budgets of the national and county governments shall contain",
        "end": "will increase public debt during the following year.",
        "quotes": [
            ("recurrent",
             "differentiating between recurrent and development expenditure"),
            ("deficit",
             "proposals for financing any anticipated deficit for the period to "
             "which they apply"),
            ("borrowing",
             "proposals regarding borrowing and other forms of public liability "
             "that will increase public debt"),
        ],
    },
    {
        "id": "art224",
        "label": "Article 224",
        "start": "On the basis of the Division of Revenue Bill passed by Parliament under Article 218",
        "end": "prescribed in an Act of Parliament.",
        "quotes": [
            ("basis",
             "On the basis of the Division of Revenue Bill passed by Parliament "
             "under Article 218"),
            ("own",
             "each county government shall prepare and adopt its own annual budget "
             "and appropriation Bill"),
        ],
    },
    {
        "id": "art226",
        "label": "Article 226",
        "start": "the keeping of financial records and the auditing of accounts of all governments",
        "end": "shall make good the loss, whether the person remains the holder of the office or not.",
        "quotes": [
            ("records",
             "the keeping of financial records and the auditing of accounts of all "
             "governments and other public entities"),
            ("officer",
             "the designation of an accounting officer in every public entity"),
            ("national",
             "accountable to the National Assembly for its financial management"),
            ("county",
             "accountable to the county assembly for its financial management"),
            ("liability",
             "the person is liable for any loss arising from that use and shall "
             "make good the loss"),
        ],
    },
    {
        "id": "art227",
        "label": "Article 227",
        "start": "When a State organ or any other public entity contracts for goods or services",
        "end": "serious violations of fair employment laws and practices.",
        "quotes": [
            ("system",
             "fair, equitable, transparent, competitive and cost-effective"),
            ("preference", "categories of preference in the allocation of contracts"),
            ("disadvantaged",
             "the protection or advancement of persons, categories of persons or "
             "groups previously disadvantaged"),
            ("sanctions",
             "sanctions against contractors that have not performed according to "
             "professionally regulated procedures"),
            ("tax_default",
             "sanctions against persons who have defaulted on their tax "
             "obligations"),
        ],
    },
    {
        "id": "art231",
        "label": "Article 231",
        "start": "There is established the Central Bank of Kenya",
        "end": "the composition, powers, functions and operations of the Central Bank of Kenya.",
        "quotes": [
            ("policy",
             "formulating monetary policy, promoting price stability, issuing "
             "currency"),
            ("independent",
             "shall not be under the direction or control of any person or "
             "authority"),
            ("portrait", "shall not bear the portrait of any individual"),
            ("composition",
             "the composition, powers, functions and operations of the Central "
             "Bank of Kenya"),
        ],
    },
    {
        "id": "art221",
        "label": "Article 221(1)",
        "start": "At least two months before the end of each financial year, the Cabinet Secretary responsible for finance shall submit",
        "end": "charged on the Consolidated Fund by this Constitution or an Act of Parliament.",
        "quotes": [
            ("lead_months",
             "At least two months before the end of each financial year"),
        ],
    },
    {
        "id": "art222",
        "label": "Article 222(2)",
        "start": "If the Appropriation Act for a financial year has not been assented to",
        "end": "be included, under separate votes for the several services in respect of which they were withdrawn, in the Appropriation Act.",
        "quotes": [
            ("one_half",
             "not exceed in total one-half of the amount included in the estimates"),
        ],
    },
    {
        "id": "art223",
        "label": "Article 223",
        "start": "may spend money that has not been appropriated",
        "end": "Parliament has approved a higher percentage.",
        "quotes": [
            ("approval_months", "within two months after the first withdrawal"),
            ("sitting_weeks", "within two weeks after it next sits"),
            ("ten_percent",
             "more than ten per cent of the sum appropriated by Parliament"),
        ],
    },
    {
        "id": "art225",
        "label": "Article 225(4)-(6)",
        "start": "A decision to stop the transfer of funds under clause (3)",
        "end": "before the relevant parliamentary committee.",
        "quotes": [
            ("fifty_percent",
             "more than fifty per cent of funds due to a county government"),
            ("sixty_days", "for more than sixty days"),
            ("approval_days", "within thirty days after the date of the decision"),
            ("renewal", "no more than sixty days at a time"),
        ],
    },
    {
        "id": "art228",
        "label": "Article 228",
        "start": "There shall be a Controller of Budget",
        "end": "implementation of the budgets of the national and county governments.",
        "quotes": [
            ("experience", "at least ten years experience"),
            ("term", "a term of eight years"),
            ("reports", "Every four months"),
        ],
    },
    {
        "id": "art229",
        "label": "Article 229",
        "start": "There shall be an Auditor-General",
        "end": "take appropriate action.",
        "quotes": [
            ("experience", "at least ten years experience"),
            ("term", "a term of eight years"),
            ("audit_months",
             "Within six months after the end of each financial year"),
            ("debate_months", "Within three months after receiving an audit report"),
        ],
    },
    {
        "id": "art232",
        "label": "Article 232",
        "start": "The values and principles of public service include",
        "end": "Parliament shall enact legislation to give full effect to this Article.",
        "quotes": [
            ("ethics", "high standards of professional ethics"),
            ("resources", "efficient, effective and economic use of resources"),
            ("services",
             "responsive, prompt, effective, impartial and equitable provision of "
             "services"),
            ("policy", "involvement of the people in the process of policy making"),
            ("accountability", "accountability for administrative acts"),
            ("transparency",
             "transparency and provision to the public of timely, accurate "
             "information"),
            ("merit",
             "fair competition and merit as the basis of appointments and "
             "promotions"),
            ("communities",
             "representation of Kenya"),
            ("equal",
             "affording adequate and equal opportunities for appointment, "
             "training and advancement"),
            ("men_women", "men and women"),
            ("ethnic", "the members of all ethnic groups"),
            ("disabilities", "persons with disabilities"),
            ("state_organs",
             "all State organs in both levels of government"),
            ("corporations", "all State corporations"),
        ],
    },
    {
        "id": "art233",
        "label": "Article 233",
        "start": "There is established the Public Service Commission",
        "end": "is eligible for re-appointment once.",
        "quotes": [
            ("members",
             "a chairperson, a vice chairperson and seven other members"),
            ("term", "a term of five years"),
            ("once",
             "for a term of five years, and is eligible for re-appointment once"),
            ("cooling", "within the preceding five years"),
            ("elections", "after two general elections for Parliament have been held"),
        ],
    },
    {
        "id": "art234",
        "label": "Article 234",
        "start": "The functions and powers of the Commission are as set out in this Article",
        "end": "or to any officer, body or authority in the public service.",
        "quotes": [
            ("offices", "establish and abolish offices in the public service"),
            ("appoint", "appoint persons to hold or act in those offices"),
            ("confirm", "to confirm appointments"),
            ("discipline",
             "exercise disciplinary control over and remove persons holding or "
             "acting in those offices"),
            ("values",
             "promote the values and principles referred to in Articles 10 and 232"),
            ("investigate",
             "investigate, monitor and evaluate the organisation, administration "
             "and personnel practices of the public service"),
            ("efficient", "ensure that the public service is efficient and effective"),
            ("human_resources", "develop human resources in the public service"),
            ("conditions",
             "review and make recommendations to the national government in "
             "respect of conditions of service, code of conduct and qualifications"),
            ("appeals",
             "hear and determine appeals in respect of county governments"),
            ("residual",
             "perform any other functions and exercise any other powers conferred "
             "by national legislation"),
            ("exempt",
             "Clauses (1) and (2) shall not apply to any of the following offices"),
            ("parliamentary", "the Parliamentary Service Commission"),
            ("judicial", "the Judicial Service Commission"),
            ("teachers", "the Teachers Service Commission"),
            ("police", "the National Police Service Commission"),
            ("misprint",
             "or (b) an office in the service of a county government, except as "
             "contemplated in clause (2) (i)"),
        ],
    },
    {
        "id": "art235",
        "label": "Article 235",
        "start": "A county government is responsible, within a framework of uniform norms and standards",
        "end": "Clause (1) shall not apply to any office or position subject to the Teachers Service Commission.",
        "quotes": [
            ("establish", "establishing and abolishing offices in its public service"),
            ("appoint",
             "appointing persons to hold or act in those offices, and confirming "
             "appointments"),
            ("discipline",
             "exercising disciplinary control over and removing persons"),
            ("teachers",
             "Clause (1) shall not apply to any office or position subject to the "
             "Teachers Service Commission"),
        ],
    },
    {
        "id": "art236",
        "label": "Article 236",
        "start": "A public officer shall not be",
        "end": "without due process of law.",
        "quotes": [
            ("victimised",
             "victimised or discriminated against for having performed the "
             "functions of office"),
            ("due_process", "without due process of law"),
        ],
    },
    {
        "id": "art237",
        "label": "Article 237",
        "start": "There is established the Teachers Service Commission",
        "end": "advise the national government on matters relating to the teaching profession.",
        "quotes": [
            ("register", "to register trained teachers"),
            ("recruit", "to recruit and employ registered teachers"),
            ("assign",
             "to assign teachers employed by the Commission for service in any "
             "public school or institution"),
            ("promote", "to promote and transfer teachers"),
            ("discipline", "to exercise disciplinary control over teachers"),
            ("terminate", "to terminate the employment of teachers"),
            ("standards",
             "review the standards of education and training of persons entering "
             "the teaching service"),
            ("demand", "review the demand for and the supply of teachers"),
            ("advise",
             "advise the national government on matters relating to the teaching "
             "profession"),
        ],
    },
    {
        "id": "art245",
        "label": "Article 245(6)",
        "start": "There is established the office of the Inspector-General",
        "end": "any other just cause.",
        "quotes": [
            ("term", "a single four-year term"),
        ],
    },
    {
        "id": "art248",
        "label": "Article 248",
        "start": "This Chapter applies to the commissions specified in clause (2)",
        "end": "the Controller of Budget.",
        "quotes": [
            ("human_rights", "the Kenya National Human Rights and Equality Commission"),
            ("land", "the National Land Commission"),
            ("police", "the National Police Service Commission"),
            ("auditor", "the Auditor-General"),
            ("controller", "the Controller of Budget"),
        ],
    },
    {
        "id": "art249",
        "label": "Article 249",
        "start": "The objects of the commissions and the independent offices are to",
        "end": "not subject to direction or control by any person or authority.",
        "quotes": [
            ("sovereignty", "protect the sovereignty of the people"),
            ("democratic",
             "secure the observance by all State organs of democratic values "
             "and principles"),
            ("constitutionalism", "promote constitutionalism"),
            ("independence",
             "independent and not subject to direction or control by any person "
             "or authority"),
        ],
    },
    {
        "id": "art250",
        "label": "Article 250",
        "start": "Each commission shall consist of at least three",
        "end": "the chief executive officer of the commission.",
        "quotes": [
            ("size", "at least three, but not more than nine"),
            ("term", "a single term of six years"),
        ],
    },
    {
        "id": "art251",
        "label": "Article 251(6)",
        "start": "A member of a commission (other than an ex officio member), or the holder of an independent office, may be removed from office only for",
        "end": "while suspended.",
        "quotes": [
            ("action_days", "within thirty days"),
            ("half_pay",
             "one-half of the remuneration and benefits of the office while suspended"),
        ],
    },
    {
        "id": "art252",
        "label": "Article 252",
        "start": "Each commission, and each holder of an independent office",
        "end": "the Auditor-General.",
        "quotes": [
            ("investigate", "may conduct investigations on its own initiative"),
            ("conciliation",
             "has the powers necessary for conciliation, mediation and negotiation"),
            ("staff", "shall recruit its own staff"),
            ("legislation_powers",
             "may perform any functions and exercise any powers prescribed by "
             "legislation"),
            ("summons", "the power to issue a summons to a witness"),
        ],
    },
    {
        "id": "art253",
        "label": "Article 253",
        "start": "is a body corporate with perpetual succession and a seal",
        "end": "is capable of suing and being sued in its corporate name.",
        "quotes": [
            ("corporate",
             "is a body corporate with perpetual succession and a seal"),
            ("sue", "is capable of suing and being sued in its corporate name"),
        ],
    },
    {
        "id": "art254",
        "label": "Article 254",
        "start": "As soon as practicable after the end of each financial year, each commission",
        "end": "shall be published and publicised.",
        "quotes": [
            ("recipients",
             "shall submit a report to the President and to Parliament"),
            ("requesters",
             "the President, the National Assembly or the Senate may require a "
             "commission"),
            ("publish", "shall be published and publicised"),
        ],
    },
    {
        "id": "art255",
        "label": "Article 255",
        "start": "A proposed amendment to this Constitution shall be enacted in accordance with Article 256 or 257",
        "end": "in accordance with Article 257.",
        "quotes": [
            ("turnout",
             "at least twenty per cent of the registered voters in each of at least half of the counties"),
            ("majority", "a simple majority of the citizens voting"),
        ],
    },
    {
        "id": "art256",
        "label": "Article 256",
        "start": "A Bill to amend this Constitution",
        "end": "shall assent to the Bill and cause it to be published.",
        "quotes": [
            ("wait", "within ninety days after the first reading"),
            ("vote", "not less than two-thirds of all the members of that House"),
            ("assent", "within thirty days after the Bill is enacted"),
            ("iebc", "within ninety days"),
        ],
    },
    {
        "id": "art257",
        "label": "Article 257",
        "start": "An amendment to this Constitution may be proposed by a popular initiative",
        "end": "submitted to the people in a referendum.",
        "quotes": [
            ("signatures", "at least one million registered voters"),
            ("county_months",
             "within three months after the date it was submitted"),
            ("counties", "approved by a majority of the county assemblies"),
            ("houses", "supported by a majority of the members of each House"),
        ],
    },
    {
        "id": "art260",
        "label": "Article 260",
        "start": "In this Constitution, unless the context requires otherwise",
        "end": "have not attained the age of thirty-five years.",
        "quotes": [
            ("adult", "attained the age of eighteen years"),
            ("older", "the age of sixty years"),
            ("financial_year", "the period of twelve months"),
            ("youth", "have not attained the age of thirty-five years"),
        ],
    },
    {
        "id": "art14",
        "label": "Article 14(2)-(4)",
        "start": "A person is a citizen by birth if on the day of the person",
        "end": "is presumed to be a citizen by birth.",
        "quotes": [
            ("found_child", "less than eight years of age"),
            ("presumed", "is presumed to be a citizen by birth"),
        ],
    },
    {
        "id": "art17",
        "label": "Article 17",
        "start": "If a person acquired citizenship by registration, the citizenship may be revoked",
        "end": "older than eight years when found in Kenya.",
        "quotes": [
            ("revocation_window", "within five years after registration"),
            ("sentence", "imprisonment for a term of three years or longer"),
            ("penalty", "a penalty of at least seven years imprisonment"),
            ("found_child", "older than eight years when found in Kenya"),
        ],
    },
    {
        "id": "art54",
        "label": "Article 54(2)",
        "start": "A person with any disability is entitled",
        "end": "are persons with disabilities.",
        "quotes": [
            ("five_percent",
             "at least five percent of the members of the public in elective and "
             "appointive bodies"),
        ],
    },
    {
        "id": "art69",
        "label": "Article 69(1)-(2)",
        "start": "ensure sustainable exploitation, utilisation, management and conservation of the environment",
        "end": "ecologically sustainable development and use of natural resources.",
        "quotes": [
            ("ten_percent", "at least ten per cent of the land area of Kenya"),
        ],
    },
    {
        "id": "art73",
        "label": "Article 73",
        "start": "Authority assigned to a State officer",
        "end": "discipline and commitment in service to the people.",
        "quotes": [
            ("consistent",
             "is consistent with the purposes and objects of this Constitution"),
            ("respect", "demonstrates respect for the people"),
            ("honour", "brings honour to the nation and dignity to the office"),
            ("confidence", "promotes public confidence in the integrity of the office"),
            ("serve",
             "the responsibility to serve the people, rather than the power to "
             "rule them"),
            ("integrity",
             "selection on the basis of personal integrity, competence and "
             "suitability"),
            ("objectivity", "objectivity and impartiality in decision making"),
            ("selfless", "selfless service based solely on the public interest"),
            ("accountability", "accountability to the public for decisions and actions"),
            ("discipline", "discipline and commitment in service to the people"),
        ],
    },
    {
        "id": "art74",
        "label": "Article 74",
        "start": "Before assuming a State office",
        "end": "prescribed by the Third Schedule or under an Act of Parliament.",
        "quotes": [
            ("oath", "shall take and subscribe the oath or affirmation of office"),
            ("third_schedule",
             "in the manner and form prescribed by the Third Schedule or under "
             "an Act of Parliament"),
        ],
    },
    {
        "id": "art75",
        "label": "Article 75",
        "start": "A State officer shall behave, whether in public and official life",
        "end": "is disqualified from holding any other State office.",
        "quotes": [
            ("conflict",
             "any conflict between personal interests and public or official duties"),
            ("compromising",
             "compromising any public or official interest in favour of a personal "
             "interest"),
            ("demeaning", "demeaning the office the officer holds"),
            ("disqualified",
             "is disqualified from holding any other State office"),
        ],
    },
    {
        "id": "art77",
        "label": "Article 77(3)",
        "start": "A full-time State officer shall not participate in any other gainful employment",
        "end": "other than as contemplated in clause (3).",
        "quotes": [
            ("two_positions",
             "shall not hold more than two concurrent remunerative positions"),
        ],
    },
    {
        "id": "art76",
        "label": "Article 76",
        "start": "A gift or donation to a State officer on a public or official occasion",
        "end": "seek or accept a personal loan or benefit in circumstances that "
               "compromise the integrity of the State officer.",
        "quotes": [
            ("gift", "a gift or donation to the Republic"),
            ("bank",
             "maintain a bank account outside Kenya except in accordance with an "
             "Act of Parliament"),
            ("loan",
             "seek or accept a personal loan or benefit in circumstances that "
             "compromise the integrity of the State officer"),
        ],
    },
    {
        "id": "art78",
        "label": "Article 78",
        "start": "A person is not eligible for election or appointment to a State office",
        "end": "without ability to opt out.",
        "quotes": [
            ("citizen", "unless the person is a citizen of Kenya"),
            ("dual",
             "A State officer or a member of the defence forces shall not hold "
             "dual citizenship"),
            ("judges", "judges and members of commissions"),
            ("by_operation",
             "made a citizen of another country by operation of that country"),
        ],
    },
    {
        "id": "art79",
        "label": "Article 79",
        "start": "Parliament shall enact legislation to establish an independent ethics and anti-corruption commission",
        "end": "the provisions of this Chapter.",
        "quotes": [
            ("commission", "an independent ethics and anti-corruption commission"),
            ("status",
             "shall be and have the status and powers of a commission under "
             "Chapter Fifteen"),
            ("compliance",
             "ensuring compliance with, and enforcement of, the provisions of "
             "this Chapter"),
        ],
    },
    {
        "id": "art80",
        "label": "Article 80",
        "start": "establishing procedures and mechanisms for the effective "
                 "administration of this Chapter",
        "end": "and the enforcement of this Chapter.",
        "quotes": [
            ("procedures",
             "establishing procedures and mechanisms for the effective "
             "administration of this Chapter"),
            ("penalties",
             "prescribing the penalties, in addition to the penalties referred to "
             "in Article 75"),
            ("public_officers",
             "providing for the application of this Chapter, with the necessary "
             "modifications, to public officers"),
            ("other_provision",
             "making any other provision necessary for ensuring the promotion of "
             "the principles of leadership and integrity"),
        ],
    },
    {
        "id": "art87",
        "label": "Article 87(2)",
        "start": "Parliament shall enact legislation to establish mechanisms for timely settling of electoral disputes",
        "end": "advertisement in a newspaper with national circulation.",
        "quotes": [
            ("petition_days",
             "within twenty-eight days after the declaration of the election results"),
        ],
    },
    {
        "id": "art108",
        "label": "Article 108",
        "start": "There shall be a leader of the majority party and a leader of the minority party",
        "end": "the Speaker of the National Assembly; (b) the leader of the majority "
               "party; and (c) the leader of the minority party.",
        "quotes": [
            ("two_leaders",
             "a leader of the majority party and a leader of the minority party"),
            ("majority",
             "the person who is the leader in the National Assembly of the largest "
             "party or coalition of parties"),
            ("minority",
             "the person who is the leader in the National Assembly of the second "
             "largest party or coalition of parties"),
            ("precedence",
             "the Speaker of the National Assembly; (b) the leader of the majority "
             "party; and (c) the leader of the minority party"),
        ],
    },
    {
        "id": "art109",
        "label": "Article 109",
        "start": "Parliament shall exercise its legislative power through Bills "
                 "passed by Parliament and assented to by the President",
        "end": "a money Bill may be introduced only in the National Assembly in "
               "accordance with Article 114.",
        "quotes": [
            ("through_bills",
             "Parliament shall exercise its legislative power through Bills passed "
             "by Parliament"),
            ("originate", "Any Bill may originate in the National Assembly"),
            ("not_county",
             "A Bill not concerning county government is considered only in the "
             "National Assembly"),
            ("county_both",
             "A Bill concerning county government may originate in the National "
             "Assembly or the Senate"),
            ("money_only",
             "a money Bill may be introduced only in the National Assembly"),
        ],
    },
    {
        "id": "art110",
        "label": "Article 110(5)",
        "start": "When any Bill concerning county government has been passed by one House",
        "end": "refer the Bill to the President for assent.",
        "quotes": [
            ("refer_days", "within seven days, refer the Bill to the President for assent"),
        ],
    },
    {
        "id": "art123",
        "label": "Article 123(4)",
        "start": "On election, all the members of the Senate who were registered as voters in a particular county",
        "end": "supported by a majority of all the delegations.",
        "quotes": [
            ("senator_vote", "each senator has one vote"),
            ("delegation_vote", "each county delegation shall have one vote"),
            ("majority_of_delegations", "supported by a majority of all the delegations"),
        ],
    },
    {
        "id": "art127",
        "label": "Article 127(2)",
        "start": "There is established the Parliamentary Service Commission",
        "end": "necessary for the well-being of the members and staff of Parliament",
        "quotes": [
            ("seven_members", "seven members appointed by Parliament"),
            ("four_government", "four shall be nominated equally from both Houses"),
            ("two_women", "at least two shall be women"),
            ("three_opposition",
             "three shall be nominated by the parties not forming the national government"),
            ("one_man_one_woman", "one man and one woman appointed by Parliament"),
        ],
    },
    {
        "id": "art133",
        "label": "Article 133",
        "start": "On the petition of any person, the President may exercise a power of mercy",
        "end": "the views of the victims of the offence",
        "quotes": [
            ("five_others",
             "at least five other members as prescribed by an Act of Parliament"),
        ],
    },
    {
        "id": "art142",
        "label": "Article 142(2)",
        "start": "The President shall hold office for a term beginning on the date on which the President was sworn in",
        "end": "as President for more than two terms.",
        "quotes": [
            ("two_terms", "shall not hold office as President for more than two terms"),
        ],
    },
    {
        "id": "art148",
        "label": "Article 148(8)",
        "start": "Each candidate in a presidential election shall nominate a person who is qualified for nomination for election as President",
        "end": "as Deputy President for more than two terms.",
        "quotes": [
            ("two_terms",
             "shall not hold office as Deputy President for more than two terms"),
        ],
    },
    {
        "id": "art157",
        "label": "Article 157",
        "start": "There is established the office of Director of Public Prosecutions",
        "end": "authorities other than the Director of Public Prosecutions.",
        "quotes": [
            ("eight_years",
             "shall hold office for a term of eight years and shall not be eligible "
             "for re-appointment"),
        ],
    },
    {
        "id": "art165",
        "label": "Article 165(4)",
        "start": "There is established the High Court, which",
        "end": "ensure the fair administration of justice.",
        "quotes": [
            ("three_judges", "being not less than three, assigned by the Chief Justice"),
        ],
    },
    {
        "id": "art180",
        "label": "Article 180",
        "start": "The county governor shall be directly elected by the voters registered in the county",
        "end": "subject only to Article 182 (3) (b).",
        "quotes": [
            ("fifth_year", "the second Tuesday in August, in every fifth year"),
            ("governor_two_terms", "as a county governor for more than two terms"),
            ("deputy_two_terms", "as a deputy county governor for more than two terms"),
        ],
    },
    {
        "id": "art194",
        "label": "Article 194(1)(b)",
        "start": "The office of a member of a county assembly becomes vacant",
        "end": "to have resigned from the party.",
        "quotes": [
            ("eight_sittings", "absent from eight sittings of the assembly"),
        ],
    },
    {
        "id": "art211",
        "label": "Article 211(2)",
        "start": "prescribe the terms on which the national government may borrow",
        "end": "the progress made in the repayment of the loan.",
        "quotes": [
            ("seven_days",
             "Within seven days after either House of Parliament so requests by "
             "resolution"),
        ],
    },
    {
        "id": "art213",
        "label": "Article 213(2)",
        "start": "An Act of Parliament shall prescribe terms and conditions under which the national government may guarantee loans",
        "end": "the guarantees that it gave during that year.",
        "quotes": [
            ("two_months", "Within two months after the end of each financial year"),
        ],
    },
    {
        "id": "art215",
        "label": "Article 215(2)",
        "start": "There is established the Commission on Revenue Allocation",
        "end": "extensive professional experience in financial and economic matters.",
        "quotes": [
            ("assembly_two",
             "two persons nominated by the political parties represented in the "
             "National Assembly"),
            ("senate_five",
             "five persons nominated by the political parties represented in the "
             "Senate"),
        ],
    },
    {
        "id": "art230",
        "label": "Article 230(2)",
        "start": "There is established the Salaries and Remuneration Commission",
        "end": "transparency and fairness.",
        "quotes": [
            ("bodies", "one person each nominated by the following bodies"),
            ("umbrella_unions", "an umbrella body representing trade unions"),
            ("human_resources",
             "one person who has experience in the management of human resources "
             "in the public service"),
        ],
    },
    {
        "id": "art238",
        "label": "Article 238",
        "start": "National security is the protection against internal and external threats",
        "end": "recruitment by the national security organs shall reflect the "
               "diversity of the Kenyan people in equitable proportions.",
        "quotes": [
            ("protection",
             "protection against internal and external threats to Kenya"),
            ("constitution",
             "national security is subject to the authority of this Constitution "
             "and Parliament"),
            ("rule_of_law",
             "compliance with the law and with the utmost respect for the rule of "
             "law, democracy, human rights and fundamental freedoms"),
            ("culture",
             "national security organs shall respect the diverse culture of the "
             "communities within Kenya"),
            ("recruitment",
             "recruitment by the national security organs shall reflect the "
             "diversity of the Kenyan people in equitable proportions"),
        ],
    },
    {
        "id": "art239",
        "label": "Article 239",
        "start": "The national security organs are",
        "end": "Parliament shall enact legislation to provide for the functions, "
               "organisation and administration of the national security organs.",
        "quotes": [
            ("defence", "the Kenya Defence Forces"),
            ("intelligence", "the National Intelligence Service"),
            ("police", "the National Police Service"),
            ("partisan", "act in a partisan manner"),
            ("party_interest",
             "further any interest of a political party or cause"),
            ("civilian",
             "the national security organs are subordinate to civilian authority"),
            ("legislation",
             "Parliament shall enact legislation to provide for the functions, "
             "organisation and administration of the national security organs"),
        ],
    },
    {
        "id": "art240",
        "label": "Article 240",
        "start": "There is established a National Security Council",
        "end": "approve the deployment of foreign forces in Kenya.",
        "quotes": [
            ("president", "the Council consists of (a) the President"),
            ("deputy", "the Deputy President"),
            ("cabinet_defence",
             "the Cabinet Secretary responsible for defence"),
            ("chief", "the Chief of Kenya Defence Forces"),
            ("director",
             "the Director-General of the National Intelligence Service"),
            ("inspector",
             "the Inspector-General of the National Police Service"),
            ("report",
             "report annually to Parliament on the state of the security of Kenya"),
            ("deploy", "deploy national forces outside Kenya"),
            ("foreign", "approve the deployment of foreign forces in Kenya"),
        ],
    },
    {
        "id": "art241",
        "label": "Article 241",
        "start": "There are established the Kenya Defence Forces",
        "end": "supervision of the Kenya Defence Forces",
        "quotes": [
            ("three_commanders", "the three commanders of the defence forces"),
        ],
    },
    {
        "id": "art242",
        "label": "Article 242",
        "start": "There is established the National Intelligence Service",
        "end": "performs any other functions prescribed by national legislation.",
        "quotes": [
            ("established", "There is established the National Intelligence Service"),
            ("intelligence",
             "security intelligence and counter intelligence to enhance national "
             "security"),
            ("residual",
             "performs any other functions prescribed by national legislation"),
        ],
    },
    {
        "id": "art243",
        "label": "Article 243",
        "start": "There is established the National Police Service. (2) The",
        "end": "Parliament shall enact legislation to give full effect to this Article.",
        "quotes": [
            ("police", "There is established the National Police Service"),
            ("kenya", "the Kenya Police Service"),
            ("administration", "the Administration Police Service"),
            ("national",
             "is a national service and shall function throughout Kenya"),
            ("legislation",
             "Parliament shall enact legislation to give full effect to this "
             "Article"),
        ],
    },
    {
        "id": "art244",
        "label": "Article 244",
        "start": "The National Police Service shall",
        "end": "foster and promote relationships with the broader society.",
        "quotes": [
            ("professionalism",
             "strive for the highest standards of professionalism and discipline"),
            ("corruption",
             "prevent corruption and promote and practice transparency and "
             "accountability"),
            ("rights",
             "comply with constitutional standards of human rights and "
             "fundamental freedoms"),
            ("train",
             "train staff to the highest possible standards of competence and "
             "integrity"),
            ("society",
             "foster and promote relationships with the broader society"),
        ],
    },
    {
        "id": "art247",
        "label": "Article 247",
        "start": "Parliament may enact legislation establishing other police services",
        "end": "and the command of the Inspector-General of the Service.",
        "quotes": [
            ("other",
             "establishing other police services under the supervision of the "
             "National Police Service"),
            ("command", "the command of the Inspector-General of the Service"),
        ],
    },
    {
        "id": "art246",
        "label": "Article 246(2)",
        "start": "There is established the National Police Service Commission",
        "end": "reflect the regional and ethnic diversity of the people of Kenya.",
        "quotes": [
            ("two_retired", "two retired senior police officers"),
            ("three_integrity",
             "three persons of integrity who have served the public with distinction"),
            ("deputies",
             "both Deputy Inspectors-General of the National Police Service"),
        ],
    },
    {
        "id": "art258",
        "label": "Article 258",
        "start": "Every person has the right to institute court proceedings, claiming that this Constitution has been contravened",
        "end": "an association acting in the interest of one or more of its members.",
        "quotes": [
            ("self", "a person acting in their own interest"),
            ("another",
             "a person acting on behalf of another person who cannot act in "
             "their own name"),
            ("group",
             "a person acting as a member of, or in the interest of, a group or "
             "class of persons"),
            ("public", "a person acting in the public interest"),
            ("association",
             "an association acting in the interest of one or more of its members"),
        ],
    },
    {
        "id": "art259",
        "label": "Article 259(5)-(6)",
        "start": "This Constitution shall be interpreted in a manner that",
        "end": "except to the extent that this Constitution provides otherwise.",
        "quotes": [
            ("counting_days", "In calculating time between two events"),
            ("first_day_excluded",
             "the day on which the first event occurs shall be excluded"),
            ("last_day_included",
             "the day by which the last event may occur shall be included"),
            ("six_days", "six days or less, Sundays and public holidays shall not count"),
        ],
    },
    {
        "id": "first_schedule",
        "label": "First Schedule",
        "start": "FIRST SCHEDULE (Article 6 (1)) COUNTIES",
        "end": "47. Nairobi City",
        "quotes": [
            ("counties",
             "1. Mombasa 2. Kwale 3. Kilifi 4. Tana River 5. Lamu 6. Taita/Taveta "
             "7. Garissa 8. Wajir 9. Mandera 10. Marsabit 11. Isiolo 12. Meru "
             "13. Tharaka-Nithi 14. Embu 15. Kitui 16. Machakos 17. Makueni "
             "18. Nyandarua 19. Nyeri 20. Kirinyaga 21. Murang'a 22. Kiambu "
             "23. Turkana 24. West Pokot 25. Samburu 26. Trans Nzoia "
             "27. Uasin Gishu 28. Elgeyo/Marakwet 29. Nandi 30. Baringo "
             "31. Laikipia 32. Nakuru 33. Narok 34. Kajiado 35. Kericho "
             "36. Bomet 37. Kakamega 38. Vihiga 39. Bungoma 40. Busia "
             "41. Siaya 42. Kisumu 43. Homa Bay 44. Migori 45. Kisii "
             "46. Nyamira 47. Nairobi City"),
        ],
    },
    {
        "id": "sixth_schedule",
        "label": "Sixth Schedule",
        "start": "SIXTH SCHEDULE (Article 262)",
        "end": "the subsequent appointments to those offices shall be made under this Constitution.",
        "quotes": [
            ("implementation_size",
             "a chairperson; and (b) eight other members"),
            ("implementation_life",
             "shall stand dissolved five years after it is established"),
            ("first_election",
             "within sixty days after the dissolution of the National Assembly"),
            ("commission_days", "at least thirty days to consider legislation"),
            ("phased_transfer",
             "not more than three years from the date of the first election of county assemblies"),
            ("revenue_interval", "at three year intervals, rather than every five years"),
            ("provincial", "Within five years after the effective date"),
            ("jsc_days", "within sixty days after the effective date"),
            ("jsc_minimum", "unless five members have been appointed"),
            ("supreme_court", "within one year after the effective date"),
            ("chief_justice", "within six months after the effective date"),
            ("commissions_days", "within ninety days after the effective date"),
            ("src_months", "within nine months after the effective date"),
            ("appointments", "finalised within one year"),
            ("ag_auditor", "no more than twelve months after the effective date"),
            ("land_conversion", "a ninety-nine year lease at a peppercorn rent"),
            ("land_read_down", "converted to a ninety-nine year lease"),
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
