# The Constitution of Kenya, 2010, as checkable arithmetic

![The 264 articles as a citation graph: 130 references between them, coloured by chapter](viz/citation-graph.png)

<sub>Each dot is an article, clockwise from 1; each thread is a citation,
coloured by the citing chapter.
[Open the interactive version](https://darthdanamesh.github.io/CoK2010inLean4/)
to trace an article's references, pin it, filter by chapter, or jump to an
article by number.</sub>

Lean 4 definitions of the figures the Constitution states in words, each tied
to a quotation that Lean proves stands in the enacted text. The design follows
[Leanvidhan](https://github.com/Kuberwastaken/leanvidhan) (India's Constitution
in Lean, Apache-2.0).

The source is `kenya_english_constitution_of_2010.pdf` at the repository root,
the Laws of Kenya text in force from 27 August 2010 (211 pages, 55,372 words),
pinned by SHA-256. The Swahili PDF beside it is the 6 May 2010 draft for
approval, so it is not used here. `tools/articles.py` lists all 264 articles
and marks the 264 the model covers and the 0 it does not; it fails unless the
table of contents and the body headers both yield Articles 1 to 264.
`tools/citemap.py` maps each article's cross-references and reports any the
model leaves unresolved; with every article modelled, it finds none.

## What is modelled

| Article | Rule | Lean |
|---|---|---|
| 1, 7, 11–13, 18 | three State organs at two levels; two language duties; three cultural duties and two legislation items; two citizenship entitlements; two modes of acquisition; seven legislation subjects | `stateOrgans` = 3, `powerLevels` = 2, `languageDuties` = 2, `cultureDuties` = 3, `cultureLegislationItems` = 2, `citizenEntitlements` = 2, `acquisitionModes` = 2, `citizenshipLegislationItems` = 7 |
| 89(1)-(12) | 290 constituencies, 8–12-year review, 12-month lead, 30/40% margins | `constituency_count`, `gap_in_months`, `WithinMargin` |
| 97(1) | 290 constituency + 47 county women + 12 nominees | `NationalAssembly`, `na_members` = 349 |
| 98(1) | 47 elected + 16 women + 2 youth + 2 disability | `Senate`, `senate_members` = 67 |
| 27(8), 81(b) | not more than two-thirds of one gender | `cap`, `Balanced`, `na_cap` = 232, `senate_cap` = 44 |
| 121 | quorum 50 / 15 | `naQuorum`, `senateQuorum` |
| 115(1), (6) | 14 days to assent, refer, or be taken to assent | `assentWindow`, `daysToForce .deemed` = 35 |
| 115(4), (5) | two-thirds override, 7-day re-submission, 7-day assent | `na_override` = 233, `senate_override` = 32 |
| 116(1), (2) | publication in 7 days, in force on the 14th day after | `publicationWindow`, `commencementDelay` |
| 9(3), 101(1), 136(2) | three national days; a general election on the second Tuesday of August every fifth year | `nationalDays`, `nationalElectionCycleYears` = 5 |
| 101(4), (5) | 21-day notice, 90-day by-election, 3-month blackout | `noticeWindow`, `byElectionWindow` |
| 138(1)-(4) | one nominee is elected; otherwise a poll, won on a majority and a spread | `HasMajority`, `majorityThreshold`, `HasSpread`, `spread_iff_24` |
| 138(5)-(10) | runoff in 30 days, top two unless tied; new election in 60; result in 7 | `Contests`, `RunoffWinner`, `RunoffDeadline`, `CancellationDeadline` |
| 144(1)-(10) | quarter moves, majority supports, five-member tribunal, 14+7 days | `incapacity_mover` = 88, `incapacitySupport` = 175, `tribunalSize` = 5 |
| 145(1)-(7) | third moves, two-thirds support, eleven-member committee, 10 days | `impeachment_mover` = 117, `committeeSize` = 11, `senate_uphold` = 45 |
| 168(5)-(9) | 14-day suspension, a seven-member tribunal either way, three years off the JSC, 10-day appeal, later-of | `chiefJusticeTribunal` = 7, `tribunalCoolingYears` = 3, `actDay`, `suspendedPay` |
| 177(1)(b), (4) | special seats to reach two-thirds; five-year term | `specialSeats`, `special_seats_are_least`, `special_seats_restore_balance` |
| 197(1) | the same two-thirds rule for county assemblies and committees | `Balanced 30 20`, `¬ Balanced 30 21` |
| 203(2), 204 | counties receive not less than 15%; one half per cent to a fund that lapses after twenty years | `countyShareFloor`, `equalisationFloor`, `equalisationLapseYears` = 20 |
| 261(1) | required laws within the Fifth Schedule's periods | `schedule`, `count` = 49 |
| 261(2), (3) | one extension, of at most a year, once, on two-thirds | `Clock`, `extend_gives_a_year` |
| 261(8), (9) | a new Parliament runs the periods again | `Clock.restart`, `restart_rearms` |
| Fifth Schedule | 49 rows at 1, 1.5, 2, 3, 4 and 5 years | `countWith`, `longest` = 60 |
| 263 | in force on promulgation or 14 days after the Gazette | `effectiveDate` |
| 15 | citizenship by marriage or residence: seven years | `marriageYears`, `monthsFor` = 84 |
| 14, 17 | a found child under eight; revocation in five years, three-year sentence, seven-year penalty | `FoundChild`, `treason_outlasts_the_window` |
| 49, 54, 58 | court within 24 hours; six months bars remand; five per cent disability aim; emergency for 14 days | `appearanceDeadline`, `RemandBar`, `disabilityFloor`, `laterExtensionVotes` = 262 |
| 65, 69 | non-citizen leases capped at 99 years; tree cover at ten per cent | `grantedLease`, `treeCoverFloor` |
| 10, 24, 43, 68 | four value clusters and three binding occasions; six economic rights; five limitation factors, three conditions, six rights limitable in the services; seven land-law matters, with the acreages delegated | `valueClusters` = 4, `economicSocialRights` = 6, `limitationFactors` = 5, `mayLimitInService 43`, `landLegislationItems` = 7, `landHoldingAcreages` = `delegated` |
| 22, 33, 76, 78, 114 | five routes to standing and five rules criteria, with no commencing fee; three components of expression and four exclusions; two financial prohibitions; two citizenship exemptions; five money-Bill matters | `standingRoutes` = 5, `rulesCriteria` = 5, `commencingFee` = 0, `expressionComponents` = 3, `expressionExclusions` = 4, `officerProhibitions` = 2, `citizenshipExemptions` = 2, `moneyBillMatters` = 5 |
| 42, 70 | two limbs of the environmental right; three remedies, with no proof of loss | `environmentRightLimbs` = 2, `environmentalRemedies` = 3, `lossNeedNotBeShown` = false |
| 25, 29, 31 | four rights that may never be limited; six guarantees inside security of the person; four privacy items | `unlimitableRights` = 4, `securityOfPersonGuarantees` = 6, `privacyItems` = 4 |
| 38, 46, 47 | three political-choice rights, two election objects, three adult-citizen rights; four consumer rights; two requirements for the fair-administrative-action legislation | `politicalChoiceRights` = 3, `electionObjects` = 2, `adultPoliticalRights` = 3, `consumerRights` = 4, `administrativeLegislationItems` = 2 |
| 50, 51, 53 | seventeen fair-trial guarantees, two record entitlements and two retrial grounds; two legislative items for detained persons; six child rights and two conditions on a child's detention | `fairTrialGuarantees` = 17, `trialRecordEntitlements` = 2, `retrialGrounds` = 2, `detainedPersonLegislationItems` = 2, `childRights` = 6, `childDetentionConditions` = 2 |
| 19, 20, 34–36, 40, 41, 44, 45, 55–57, 59 | three properties of Bill of Rights rights; two application duties, two interpretation objects, three resource principles; two State media prohibitions, two licensing conditions, three State-media duties, three media-body duties; two objects of access to information; two registration safeguards; two dimensions of the property right, two bases of deprivation, two compensation requirements, and no protection for unlawful acquisitions; four worker, two employer and three union rights; two community cultural rights; two marriage-recognition items; four youth measures, five minority measures, four older-person rights; eleven Commission functions, at least two successor commissions, three restructuring rules | `billOfRightsProperties` = 3, `applicationDuties` = 2, `interpretationObjects` = 2, `resourcePrinciples` = 3, `mediaStateProhibitions` = 2, `licensingConditions` = 2, `stateMediaDuties` = 3, `mediaBodyDuties` = 3, `informationAccessObjects` = 2, `registrationSafeguards` = 2, `propertyRightDimensions` = 2, `deprivationBases` = 2, `compensationRequirements` = 2, `unlawfulAcquisitionsProtected` = false, `workerRights` = 4, `employerRights` = 2, `unionRights` = 3, `communityCulturalRights` = 2, `marriageRecognitionItems` = 2, `youthMeasures` = 4, `minorityMeasures` = 5, `olderPersonRights` = 4, `equalityCommissionFunctions` = 11, `successorCommissionMinimum` = 2, `restructuringRules` = 3 |
| 82, 84, 86, 90–95, 100, 104, 107, 117–120, 124, 125, 128 | five election-law subjects, three voting qualities and two special-needs groups; four Commission duties at every election; three party-list rules; eight party requirements and five prohibitions; nine subjects for the party legislation; two Houses; four specifications for delegated law-making; three Assembly revenue powers and two oversight functions; five groups whose representation legislation must promote; three ways to preside; two duties of openness; three official languages; two grounds on which proceedings stay valid and three steps to approve an appointment; three summons powers | `electionLegislationSubjects` = 5, `votingQualities` = 3, `specialNeedsGroups` = 2, `commissionElectionDuties` = 4, `proportionalListRules` = 3, `partyRequirements` = 8, `partyProhibitions` = 5, `partyLegislationSubjects` = 9, `housesOfParliament` = 2, `delegationSpecifications` = 4, `assemblyRevenuePowers` = 3, `assemblyOversightFunctions` = 2, `representationPromotionGroups` = 5, `sittingPresiders` = 3, `parliamentOpennessDuties` = 2, `parliamentLanguages` = 3, `proceedingsValidityExclusions` = 2, `appointmentApprovalSteps` = 3, `summonsCourtPowers` = 3 |
| 174, 181, 185, 186, 189–191, 195, 196 | nine objects of devolution; four removal grounds; two plan objects; four allocation rules; three duties between governments; two intervention grounds and four requirements; two prevalence routes and three conditions; three summons powers; two participation duties | `devolutionObjects` = 9, `governorRemovalGrounds` = 4, `countyPlanObjects` = 2, `functionAllocationRules` = 4, `intergovernmentalDuties` = 3, `interventionGrounds` = 2, `interventionRequirements` = 4, `prevalenceRoutes` = 2, `prevalenceConditions` = 3, `summonsPowers` = 3, `participationDuties` = 2 |
| 176, 178, 183, 187 | two parts of a county government; two presiding options; four executive-committee functions; two transfer conditions and two arrangements | `countyGovernmentComponents` = 2, `presidingOptions` = 2, `executiveCommitteeFunctions` = 4, `transferConditions` = 2, `transferArrangements` = 2 |
| 60, 61, 64, 66, 67, 71 | seven principles of land policy; three classifications; three kinds of private land; six interests for regulating use; eight Commission functions; two ratification conditions | `landPrinciples` = 7, `landClassifications` = 3, `privateLandKinds` = 3, `regulationInterests` = 6, `landCommissionFunctions` = 8, `ratificationConditions` = 2 |
| 62, 63 | fourteen public-land categories, split five county, eight national and one Act-declared; four community-land categories, three kinds under (2)(d) | `publicLandCategories` = 14, `the_public_land_split`, `communityLandCategories` = 4, `communityLandHeldKinds` = 3 |
| 73, 75, 80 | four qualities of the public trust and five guiding principles; three conflicts of interest; four matters for the leadership legislation | `trustQualities` = 4, `leadershipPrinciples` = 5, `conflictDuties` = 3, `leadershipLegislationItems` = 4 |
| 96, 108, 109 | four Senate functions; two party leaders ranked after the Speaker; four routing rules for Bills | `senateFunctions` = 4, `partyLeaders` = 2, `precedenceRanks` = 3, `billRoutingRules` = 4 |
| 154–156, 161 | four Secretary-to-the-Cabinet functions, one Principal Secretary per department, three Attorney-General functions, three named judicial offices | `secretaryToCabinetFunctions` = 4, `principalSecretariesPerDepartment` = 1, `attorneyGeneralFunctions` = 3, `judiciaryOffices` = 3 |
| 232, 238–240 | nine public-service values in two spheres, three equal-opportunity groups; four principles of national security; three security organs and three partisan prohibitions; nine Council members and two deployment approvals | `publicServiceValues` = 9, `publicServiceSpheres` = 2, `equalOpportunityGroups` = 3, `securityPrinciples` = 4, `securityOrgans` = 3, `partisanProhibitions` = 3, `securityCouncilMembers` = 9, `deploymentApprovals` = 2 |
| 77(3) | at most two concurrent remunerative positions | `concurrentPositions` = 2 |
| 83, 85, 88 | voter bars, independent candidates, Commission cooling | `voterBarYears`, `independentQuietMonths`, `commissionCoolingYears` |
| 99, 102, 103, 105 | candidate bars, 6-month wartime extensions, absence, 6-month petition | `wartimeLimitMonths` = 12, `absenceSittings` = 8, `petitionMonths` = 6 |
| 106, 111, 112, 113 | Speaker removal, special Bills, referral and mediation clocks | `speakerRemovalVotes` = 233, `mediationDays` = 30 |
| 87, 110, 123, 127 | petitions in 28 days, county Bills in 7, one vote per delegation, a ten-member commission | `electionPetitionDays` = 28, `the_commission_is_ten` |
| 122, 126 | majority of members present; first sitting within 30 days | `majorityThreshold`, `firstSittingDays` = 30 |
| 133, 142, 148, 157, 158 | mercy committee of seven; two presidential terms; one eight-year DPP term, a seven-member removal tribunal | `mercyCommitteeMin` = 7, `presidentialTermLimit`, `dppTermYears` = 8, `dppTribunalSize` = 7 |
| 137, 139–141, 146, 149, 152, 158 | nomination and succession, petitions, Cabinet, DPP | `nominatingVoters` = 2000, `hearingDays` = 14, `dismissalVotes` = 175 |
| 134, 147 | six powers withheld across two temporary periods; three Deputy President functions and no other office | `withheldPowers` = 6, `temporaryIncumbencyPeriods` = 2, `deputyFunctions` = 3, `deputyOtherOffices` = 0 |
| 129–132, 143, 150, 153 | two principles and three components of the executive; five presidential attributes and five duties; three functions with three annual reports, six appointment categories, three directives and five discretionary powers; two immunities; two removal grounds with three impeachment particulars; two Cabinet accountabilities and two Secretary duties | `executivePrinciples` = 2, `nationalExecutiveComponents` = 3, `presidentAttributes` = 5, `presidentDuties` = 5, `presidentOtherOffices` = 0, `presidentFunctions` = 3, `annualPresidentialReports` = 3, `presidentAppointmentCategories` = 6, `presidentDirectiveDuties` = 3, `presidentDiscretionaryPowers` = 5, `presidentialImmunities` = 2, `deputyRemovalGrounds` = 2, `deputyImpeachmentGrounds` = 3, `cabinetAccountabilities` = 2, `cabinetSecretaryDuties` = 2 |
| 162–167, 169–171 | four superior courts, two with High Court status; four subordinate courts, three named; the courts, their panels and the eleven-seat Judicial Service Commission | `superiorCourtTypes` = 4, `highCourtStatusCourts` = 2, `subordinateCourtTypes` = 4, `supremeCourtSize` = 7, `highCourtPanelFloor` = 3, `jscMembers` = 11 |
| 159, 172 | five principles of judicial authority and three limits on traditional dispute resolution; five Commission functions and two guiding principles | `judicialPrinciples` = 5, `traditionalDisputeLimits` = 3, `jscFunctions` = 5, `jscGuidingPrinciples` = 2 |
| 175, 179, 180, 182, 188, 192, 193, 194 | gender rule in counties, committee size, terms, suspension | `executiveCeiling`, `governorTermLimit`, `countyAbsenceSittings` = 8 |
| 211, 213, 215, 217, 218, 221–223, 225, 228, 229, 230, 233 | allocation resolution, revenue bills, stopped transfers, finance officers | `resolutionAmendmentVotes` = 233, `craMembers` = 9, `srcMembers` = 14 |
| 201, 202, 206, 207, 209, 210, 212, 216, 220, 226, 227 | five principles of public finance; two kinds of additional allocation; two exclusions and three exits at the Consolidated Fund, two county routes; four national and three county taxes, two waiver duties; two borrowing conditions; two recommendation fronts and three aims; three budget contents, two accounting duties, five procurement principles and four framework items | `publicFinancePrinciples` = 5, `additionalAllocationModes` = 2, `consolidatedFundExceptions` = 2, `consolidatedFundWithdrawalModes` = 3, `countyWithdrawalRoutes` = 2, `nationalTaxes` = 4, `countyTaxes` = 3, `taxWaiverDuties` = 2, `countyBorrowingConditions` = 2, `craRecommendationRecipients` = 2, `craRecommendationAims` = 3, `budgetContents` = 3, `accountingDuties` = 2, `procurementPrinciples` = 5, `procurementFrameworkItems` = 4 |
| 234–237 | ten Commission functions out of four exempt commissions; three county staffing duties; two protected rights; six Teachers Service Commission functions and three duties | `publicServiceCommissionFunctions` = 10, `pscExemptCommissions` = 4, `countyStaffingDuties` = 3, `protectedOfficerRights` = 2, `teachersCommissionFunctions` = 6, `teachersCommissionDuties` = 3 |
| 242–244 | two intelligence functions; two police services and five police objects | `intelligenceFunctions` = 2, `policeComponents` = 2, `policeObjects` = 5 |
| 241, 245, 246, 250, 251 | the Defence Council, the Inspector-General, the police commission | `defenceCommanders` = 3, `igTermYears` = 4, `npscMembers` = 9 |
| 248, 249, 252–254 | ten commissions and two independent offices; three objects and two marks of independence; four powers and four summoning bodies; two corporate features; two report recipients against three requesters | `chapterCommissions` = 10, `independentOffices` = 2, `commissionObjects` = 3, `independenceMarks` = 2, `commissionPowers` = 4, `summoningBodies` = 4, `corporateFeatures` = 2, `reportRecipients` = 2, `reportRequesters` = 3 |
| 255–258 | referendum, parliamentary and popular amendment, five enforcement routes | `countiesInHalf` = 24, `amendmentVotes` = 233, `initiativeVoters` = 1000000, `constitutionalStandingRoutes` = 5 |
| 259, 260 | the last day counts, short periods skip Sundays; adult, child, youth, financial year | `countsSundays`, `adultAge` = 18, `youthCeiling` = 35 |
| First Schedule | the forty-seven counties, name for name | `forty_seven_counties`, `no_county_is_listed_twice` |
| Sixth Schedule | the transitional clocks and the implementation commission | `cicMembers` = 9, `transferYears` = 3 |
| Sixth Schedule ¶8 | a converted non-citizen freehold becomes a 99-year lease | `convertedLeaseYears` = 99 |

`lake build` prints the model's own report:

```
National Assembly: 349 members, one gender at most 232, at least 117
Senate: 67 members, one gender at most 44, at least 23
Quorum: 50 of 349 (14%), 15 of 67 (22%)
Receipt to law: assent 35 days, override 49 days
Two-thirds: 233 in the Assembly, 32 Senate delegations
Counties at 1,000,000,000,000: 150000000000, Equalisation Fund: 5000000000
Article 1: 3 State organs at 2 levels; 7: 2 language duties
Article 11: 3 cultural duties, 2 legislation items; 12: 2 entitlements
Article 13: 2 modes of acquisition; 18: 7 citizenship legislation subjects
Article 138: a majority of 1000 votes is 501; a spread is 24 of 47 counties
Windows: runoff 30 days, cancelled election 60 days, result declared 7 days
Article 99: independents need 1000 voters for the Assembly, 2000 for the Senate
Article 122: 175 of 349 carries the Assembly, 34 of 67 the Senate
Articles 111/113: veto by 233, referral in 7 days, mediation 30 days
Article 87: petitions within 28 days
Article 123: 47 delegations, 24 carry a question
Article 127: Parliamentary Service Commission 10 members, 4+3 by Parliament
Article 255: 20 per cent in 24 counties, a simple majority of those voting
Article 256: wait 90 days, pass by 233, assent within 30
Article 257: 1000000 signatures, 3 months per county, majorities of 175 and 34
Article 258: 5 routes to standing to enforce the Constitution
Article 89: 290 constituencies; review gap 96-144 months
Article 89: margins 40% cities, 30% elsewhere; file within 30 days, decide within 3 months
Article 14: a found child under 8 is presumed a citizen by birth
Article 17: revoke within 5 years; 3-year sentence, 7-year penalty
Article 15: registration after 7 years of marriage or 7 of residence, i.e. 84 months
Article 201: 5 principles of public finance; 202: 2 kinds of additional allocation
Article 206: 2 exclusions, 3 ways out; 207: 2 county routes
Article 209: 4 national taxes, 3 county taxes; 210: 2 waiver duties
Article 212: 2 conditions on county borrowing; 216: 2 recipients, 3 aims
Article 220: 3 budget contents; 226: 2 accounting duties; 227: 5 principles, 4 framework items
Article 217: referral within 10 days, consider within 60, amend by 233
Article 225: stop at half the due funds, for 60 days, approved within 30
Article 233: Public Service Commission 9 members, 5 years, eligible once more
Article 211: loan information within 7 days; guarantees reported within 2 months
Article 215: Commission on Revenue Allocation 9 members; Article 230: Salaries and Remuneration 14
Article 245: Inspector-General one 4-year term, no re-appointment
Article 250: commissions from 3 to 9 members, a single 6-year term
Article 251: act within 30 days; a suspended member keeps half the pay
Article 241: Defence Council with 3 service commanders; Article 246: police commission 9
Article 248: 10 commissions and 2 independent offices; 249: 3 objects
Article 252: 4 powers, 4 may summon; 254: 2 recipients, 3 requesters
First Schedule: 47 counties, from (some Mombasa) to (some (Nairobi City))
Article 177: 23 ward members with no women need 12 special seats; 15 men and 8 women need 0
Article 197: a 30-member committee caps each gender at 20; a 7-member one at 4
Article 175: a representative body keeps either gender at or below two-thirds
Article 179: executive committee capped at 9 of 29, 10 of 47
Article 188: boundaries need 233 in the Assembly, 32 delegations in the Senate
Article 180: governors and deputies serve 2 terms; elections every 5 years
Article 194: 8 unexplained sittings vacate a county seat
Article 73: 4 qualities of the public trust, 5 guiding principles
Article 77: a retired State officer holds at most 2 concurrent remunerative positions
Article 76: 2 financial prohibitions on a State officer
Article 78: 2 exemptions from the citizenship bar
Article 22: 5 routes to standing; 5 rules criteria, commencing fee 0
Article 33: 3 components of expression, 4 excluded from its protection
Article 42: 2 limbs of the environmental right; Article 70: 3 remedies, no proof of loss
Article 62: 14 public-land categories; 5 county, 8 national, 1 left to an Act
Article 63: 4 community-land categories, 3 kinds under clause (2)(d)
Article 75: 3 conflicts a State officer must avoid; Article 80: 4 matters for the leadership legislation
Article 96: 4 Senate functions; Article 109: 4 routing rules for Bills
Article 114: a money Bill covers 5 matters; a county's own tax is not one
Article 154: 4 functions for the Secretary to the Cabinet; 155: 1 Principal Secretary per department
Article 156: 3 statutory functions for the Attorney-General
Article 159: 5 principles of judicial authority, 3 limits on traditional dispute resolution
Article 172: 5 Commission functions, 2 guiding principles
Article 161: 3 named offices, plus any registrar the Commission establishes
Article 232: 9 values, 2 spheres, 3 groups to be given equal opportunity
Article 234: 10 Commission functions, 4 exempt commissions
Article 235: 3 county staffing duties; 236: 2 protected rights
Article 237: Teachers Service Commission 6 functions, 3 duties
Article 238: national security is pursued under 4 principles
Article 239: 3 organs, 3 partisan prohibitions, subordinate to civilian authority
Article 240: National Security Council of 9, 2 deployment approvals
Article 242: 2 intelligence functions; 243: 2 police services, 5 objects
Article 108: 2 party leaders, ranked after the Speaker in 3 places
Article 134: 6 powers withheld across 2 temporary periods
Article 147: 3 Deputy President functions, 0 other offices
Article 129: 2 principles of executive authority; 130: 3 components of the national executive
Article 131: 5 attributes and 5 duties; 0 other offices
Article 132: 3 functions, 3 annual reports, 6 appointment categories, 3 directives, 5 discretionary powers
Article 143: 2 immunities; 150: 2 removal grounds with 3 impeachment particulars
Article 153: 2 Cabinet accountabilities, 2 Secretary duties
Article 162: 4 superior court kinds, 2 with High Court status
Article 169: 3 named subordinate courts and 1 by Act, 4 in all
Article 25: 4 rights may not be limited; Article 29: 6 guarantees; Article 31: 4 privacy items
Article 38: 3 political-choice rights, 2 election objects, 3 adult-citizen rights
Article 46: 4 consumer rights; Article 47: 2 legislative requirements
Article 50: 17 fair-trial guarantees; 2 record entitlements, 2 retrial grounds
Article 51: 2 legislative items for detained persons; Article 53: 6 child rights, 2 detention conditions
Article 174: 9 objects; Article 181: 4 removal grounds; Article 185: 2 plan objects
Article 186: 4 allocation rules; Article 189: 3 duties; Article 190: 2 grounds, 4 requirements
Article 191: 2 routes, 3 conditions; Article 195: 3 summons powers; Article 196: 2 duties
Article 176: 2 parts of a county government; Article 178: 2 presiding options
Article 183: 4 executive-committee functions; Article 187: 2 transfer conditions, 2 arrangements
Article 19: 3 properties of Bill of Rights rights; Article 20: 2 application duties, 2 interpretation objects, 3 resource principles
Article 34: 2 State prohibitions, 2 licensing conditions, 3 State-media duties, 3 media-body duties
Article 35: 2 objects of access; Article 36: 2 registration safeguards
Article 40: 2 dimensions, 2 deprivation bases, 2 compensation requirements; unlawful property protected: false
Article 41: 4 worker rights, 2 employer rights, 3 union rights
Article 44: 2 community cultural rights; Article 45: 2 marriage recognition items
Article 55: 4 youth measures; Article 56: 5 minority measures; Article 57: 4 older-person rights
Article 59: 11 Commission functions, at least 2 successor commissions, 3 restructuring rules
Article 82: 5 election-law subjects, 3 voting qualities, 2 special-needs groups
Article 86: 4 Commission duties at every election; Article 90: 3 party-list rules
Article 91: 8 party requirements, 5 prohibitions; Article 92: 9 legislation subjects
Article 93: 2 Houses; Article 94: 4 specifications for delegated law-making
Article 95: 3 revenue powers, 2 oversight functions; Article 100: 5 groups
Article 107: 3 presiding options; Article 118: 2 openness duties; Article 120: 3 languages
Article 124: 2 validity exclusions, 3 approval steps; Article 125: 3 summons powers
Article 137: 2000 voters in each of 24 counties
Article 141: sworn in on the first Tuesday after day 14, or the day after a 7-day wait
Article 152: 14-22 Secretaries; mover 88, committee at 117, dismissal at 175
Article 142: 2 presidential terms and 2 deputy terms
Article 133: mercy committee at least 7 members
Article 157: DPP one 8-year term, no re-appointment
Article 259: first day excluded, last included; 6 days or fewer skip Sundays and public holidays
Article 260: adult 18, child under 18, older member 60, youth 18 to 35
Article 260: financial year of 12 months
Article 168: tribunal 7 members either way; suspend within 14 days, appeal within 10
Article 168: act on the later of the deadline and any appeal, never before day 10; suspended pay is one half
Article 163: Supreme Court 7 judges, quorum 5; Court of Appeal at least 12
Article 167: retire at 70, elect at 65; Chief Justice at most 10 years
Article 165: a substantial question of law goes to 3 or more judges, always an odd number
Article 65: non-citizen leases capped at 99 years; a 150-year grant becomes 99
Article 60: 7 principles of land policy; 61: 3 classifications
Article 64: 3 kinds of private land; 66: 6 regulation interests
Article 67: 8 National Land Commission functions; 71: 2 ratification conditions
Article 68: 7 land laws; the acreages are delegated, not stated
Article 69: tree cover at 10 per cent; 10000 of 100,000 square kilometres
Article 49: appear within 24 hours, or the end of the next court day
Article 54: 5 per cent aim; 5 of 100 members, 2 of 40
Article 58: 14 days, extendable 2 months at a time; first extension 233 votes, later ones 262
Article 43: 6 economic and social rights
Article 24: 5 factors, 3 conditions; 6 rights limitable in the services
Fifth Schedule: 49 items, longest 60 months; 12m x16, 18m x5, 24m x9, 36m x4, 48m x8, 60m x7
Latest deadline after the once-only year: 72 months
Sixth Schedule: implementation commission 9 members for 5 years
Sixth Schedule: first election within 60 days, transfer phased over 3 years
Sixth Schedule: Supreme Court within 12 months, Chief Justice within 6
Sixth Schedule: non-citizen freehold becomes a 99-year lease at a peppercorn rent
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

1051 such theorems for the articles and 49 for the Fifth Schedule's rows: 1100
in all. The `Text` type stores the passage as one base-256 natural number, so the
check is one division and one comparison in the kernel — no Mathlib, no axioms,
no `sorry`.

A second extractor checks the first. `tools/difftest.py` re-reads the same PDF
with `pdftotext` (a different library, its own layout heuristics), folds the
result the same way, and finds all 265 passages' anchors and all 1100 quotations
present there too. It compares presence, not offsets: the First and Fifth
Schedules are two-column tables whose columns reflow differently, so those are
checked row by row.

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
  `tools/difftest.py` re-extracts with `pdftotext` and finds every quotation
  there too, so a defect would have to fool two independent text extractors;
  it does not verify the offsets, which remain PyMuPDF's.
- The citation graph is a reading of the text, not something Lean checks. It
  follows `Article(s) N` references and expands ranges like "109 to 113"
  inclusively; it draws article-to-article edges only, so the Fifth and Sixth
  Schedules' own references are out. It is a map of how the body cites itself,
  not a claim that every citation was found.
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
- The quotation theorems, and almost all `by decide` counting theorems, depend
  on no axioms at all (`#print axioms` confirms). The exception found is
  `no_county_is_listed_twice`, whose list comparison also uses
  `Classical.choice`. The `omega` proofs use `propext` and `Quot.sound`, and
  some also `Classical.choice` (`cap_iff`, `ceilDiv_is_least`, the two mover
  lemmas, `special_seats_are_least`, `special_seats_restore_balance`,
  `thirty_per_cent_is_within_forty`), and `the_dpps_pay_is_halved` reaches
  `propext` through `Nat.mul_div_le`.
  No Mathlib, no `sorry`.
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
- The removal thresholds are the least whole numbers that satisfy the text:
  `ceilDiv_is_least` turns "at least a quarter" into 88 and "at least a third"
  into 117, with 87 and 116 proved too few. The two clocks are sums of
  successive deadlines (2 + 7 + 14 + 7 and 2 + 7 + 10), not dates, and a route
  may be interrupted at any step.
- Removal's later steps are conditions on the Chief Justice, the Deputy Chief
  Justice, the President's family and the Senate. The model leaves out 144(4)'s
  fallback, 144(5)'s substitute nominator, 145(6)'s hearing, and the grounds in
  145(1)(a)-(c).
- Article 89's margins are the outer bounds of clause (6), not a test that any
  actual map complies with clause (5). The model leaves out "as nearly as
  possible", the progressive duty in 89(7), the dissolution rule in 89(9), and
  any rounding rule for the quota (it is plain integer division).
- Article 168's `actDay` places the President's decision at the later of the
  appeal deadline and the end of an appeal, as 168(9) says. It does not model
  the courts' handling of an appeal, the cooling-off period for tribunal
  members, or whether a suspended judge's pay is a whole number of shillings.
- Article 177's `specialSeats` gives every seat to the smaller gender, which is
  the least number that satisfies the rule; a county could in principle reach
  the same total by mixing, and the text does not say it must not. The ward
  count, the marginalised-group seats of 177(1)(c) and the party
  proportionality of 177(2) are outside the model.
- Each new article is quoted at two to six spots. A quotation theorem proves
  those phrases stand in the passage, not that every figure in the article was
  quoted; the Sixth Schedule's passage alone is 19,396 folded characters.
- Article 49's `appearanceDeadline` treats "the end of the next court day" as
  the next midnight (`ceilDiv t 24 * 24`). Weekends, holidays and ordinary court
  hours are not modelled.
- "At least half of the counties" is 24 of 47 by `ceilDiv`, and "a simple
  majority of the citizens voting" is `2 * yes > total`, so an exact half
  fails. Neither is a statement about how any particular referendum was run.
- The First Schedule is transcribed by hand. The kernel proves the list has
  forty-seven distinct entries and that the pinned quotation stands in the
  text; it does not compare each typed name against the quotation.
- Article 179's `executiveCeiling` floors "one-third" for small assemblies; the
  text says nothing about fractional seats. Article 175's county check uses
  `Balanced 30 20` and `¬ Balanced 30 21` as instances of the general `cap`
  theorem, which is stated for every size.
- "After two general elections", "at three year intervals" and the Sixth
  Schedule's "one year" are recorded as two elections, three years and twelve
  months. Whether a particular set of events counts is outside the model.
- Article 54's five per cent is a floor with no dated progression; the text's
  "progressive realisation" is not modelled, and `disabilityFloor` rounds up so
  the aim is never undershot.
- Article 69(b) is a percentage of "the land area". The model takes the area in
  the units the user supplies and does not convert; `treeCoverFloor 100000 =
  10000` is one instance, not a national map.
- Article 77(3)'s two positions are the model's reading of "full time". Part-time
  or unpaid roles a retired State officer may hold are outside it.
- Article 127's vice-chair sits within the seven elected members: the ten are the
  Speaker, the vice-chair, the two leaders and five others, so the "4+3" split
  counts inside the seven, not on top of it.
- Articles 215 and 230 count seats: nine for the revenue commission and fourteen
  for salaries. Whether a particular nominee also sits in the House is not
  decided.
- Article 246's nine assumes the Inspector-General and both deputies sit; a
  vacancy would lower the count. Article 241(6)'s three are the service
  commanders, not the whole Council.
- Article 259 is whole-day arithmetic. `countsSundays` records whether a period
  of six days or fewer counts Sundays and public holidays; it does not produce
  calendar dates.
- Sixth Schedule ¶8 fixes the converted lease at 99 years but leaves the
  peppercorn rent unquantified; only the term is modelled.
- Article 49(2)'s six months resolves "imprisonment for not more than six
  months"; `RemandBar` reads only the sentence length, so a fine-only offence is
  outside it.
- Article 158(4)'s tribunal adds to seven — four judges, one advocate, two
  others — and 158(6) halves the Director's pay; the model does not track the
  President's choice of members or the inquiry in 158(5).
- Article 168(5)(b)(i)'s three years is recorded as a constant, not as a check
  on when the tribunal member last sat on the Commission.
- Article 171's eleven is the sum of the seats enumerated in 171(2); the article
  never prints the word "eleven".
- Article 204(6)'s twenty years is the fund's statutory life; the model does not
  decide when the effective date falls.
- Article 146(4) applies 149(2)(a)'s two-and-a-half-year line to a President who
  succeeds; both use the same `DeemedFullTerm`.
- Article 9(3)'s three national days are recorded as day and month numbers
  (1 June, 20 October, 12 December); they are calendar dates, not clocks.
- Article 101(1), repeated by 136(2)(a), puts the general election on the second
  Tuesday of August every fifth year. The model keeps the five-year cycle; the
  weekday phrase is pinned in `Kenya.Source` but not computed, as with 141's
  first Tuesday.
- Article 100 states no figure and is left unmodelled: it refers forward to an
  Act of Parliament for the promote-and-represent duty.
- Article 132(1)(b)-(c)'s "once every year", 224(1)'s annual county budget and
  240(7)'s annual security report state recurrence without a numeral. The year
  is 260's twelve months (`financialYearMonths`), so no new figure arises.
- The PDF's table of contents prints Article 154 (Secretary to the Cabinet) as
  "153", a second row numbered 153. `tools/articles.py` renumbers the duplicate
  and prints 264 rows; Article 154 is cited by 132(1)(c). The misprint is
  recorded, not corrected in the PDF.
- A header-doubling check over the 264 body slices finds no slice holding a
  second article header (`tools/scans.py` re-runs it). Seventeen slices run on
  to the next chapter heading
  (the chapters introduced by 3, 11, 18, 59, 72, 80, 92, 128, 158, 173, 200,
  231, 237, 247, 254, 257 and 260), because the heading sits between articles;
  that is why chapter names appear in the word scans.
- The word-list audits are curated lists, not proofs: they can miss a figure
  phrased in words not listed, and they read body slices rather than the
  extractor's anchors. They were aimed at the articles still unmodelled; with
  all 264 modelled that set is empty, so the threshold vocabulary (per cent,
  half, quarter, two-thirds, majority), the supplemental vocabulary (quorum,
  limit, minimum and maximum, quota, ratio, proportion, generations), a numeral
  scan for a line that starts with a list marker, and a digit-plus-unit scan
  all now return nothing.
  They are kept in `tools/scans.py`: the default run scans the unmodelled
  remainder, `--all` scans every article and `--article N` prints one slice's
  hits with context.
  That is a consistency check, not a proof that no figure was missed. The
  earlier passes found the two date clauses now pinned (9(3), 101(1) restated
  by 136(2)(a)) and the one delegated threshold, 68(2)(c)(i)'s acreages,
  modelled as a figure that carries no value; 90's "in proportion" and 120's
  "Quorum" heading became modelled with their articles, as did 220 and 224's
  annual budgets.
- Articles 10, 24, 43 and 68 are modelled for their enumerations, not their
  content. 10 counts three binding occasions and four value clusters; 43 counts
  six economic and social rights; 24 counts five limitation factors, three
  conditions and the six rights limitable in the services; 68 counts seven
  land-law matters. The text never prints these numbers — they come from the
  letters (a)-(f) — so they are recorded as derived structure, and 10(2)'s
  "include" means its four clusters are an open list.
- The later enumerations are derived the same way. 22's five routes are the
  litigant in clause (1) plus 22(2)'s four; its five criteria are 22(3)(a)-(e),
  with (c) fixing the fee at nothing. 33 counts 33(1)(a)-(c) and 33(2)(a)-(d).
  73 counts 73(1)(a)(i)-(iv) and 73(2)(a)-(e), with 73(2)(c)(i)-(ii) nested in
  a counted item. 76 counts 76(2)(a)-(b), not the gift rule in 76(1). 78 counts
  78(3)(a)-(b);
  the bar itself in 78(1)-(2) is not a figure. 114 counts 114(3)(a)-(e), where
  (e) is "matters incidental" and 114(4) excludes a county's own taxes. 154
  counts 154(3)(a)-(d); the appointment route in 154(2) is not counted. 155(2)
  gives one Principal Secretary per department, so the model states no total.
  156 counts 156(4)(a)-(c), not the friend-of-court role in 156(5) or the
  rule-of-law duty in 156(6). 161 counts the three offices named in 161(2);
  161(3) lets the Commission create further registrars, so three is a floor of
  named offices, not of office-holders. 232 counts 232(1)(a)-(i) and the three
  groups in 232(1)(i), and its "include" makes the list open like 10(2)'s.
  238 counts 238(2)(a)-(d); the definition in 238(1) is a list of interests,
  not a count. 42 counts 42(a)-(b); 70 counts 70(2)(a)-(c), and its waiver of
  proof in 70(3) is recorded as `false`. 62 counts 62(1)(a)-(n), and
  `the_public_land_split` records 62(2)-(3)'s division: five county entries
  (including 62(1)(b), which is partial because a national State organ's own
  land stays national), eight national entries (62(1)(f)-(m)), and 62(1)(n),
  which neither clause assigns. 63 counts 63(2)(a)-(d) and the three kinds
  inside 63(2)(d). 75 counts 75(1)(a)-(c). 80 counts 80(a)-(d). 96 counts
  96(1)-(4). 109's four rules are 109(2)-(5): the permission for any Bill to
  originate in the Assembly is narrowed by the three clauses after it, and the
  money-Bill rule defers to 114.
- The newest enumerations follow the same rule. 108 counts 108(1)'s two leaders,
  and 108(4) ranks three — Speaker, majority leader, minority leader. 134(1)
  gives two temporary periods and 134(2)(a)-(f) six withheld powers. 147 counts
  147(1)-(3) as three functions, and 147(4)'s ban on other office is recorded as
  zero. 162(1) names three superior courts and treats clause (2)'s courts as a
  fourth kind, two of them (labour, land); 169(1) names three subordinate courts
  and counts an Act-established court or tribunal as the fourth. 239(1) names
  three organs and 239(3) three prohibitions, while its civilian-supremacy
  clause (5) states no figure. 240(2) seats nine office-holders and 240(8) gives
  two deployment approvals. The text prints none of these numbers; they come
  from the letters, so they are derived structure like the counts above.
- Chapter Four's first structural entries count the listed rights: 25(a)-(d),
  29(a)-(f), 31(a)-(d), 38's three clauses (three, two and three), 46(1)(a)-(d).
  Article 47 counts only 47(3)(a)-(b); the five adjectives in 47(1) are
  qualities of an action, not a list, and are quoted without a count. Chapter
  Eleven's 176(1), 178(2), 183(1) and 187(1)-(2) count parts, options, functions
  and conditions. None of these counts says what a right guarantees or how a
  function is exercised; 187(2)(b)'s Fourth Schedule assignment is left out.
- Article 50's seventeen are 50(2)(a)-(q); the record entitlements are
  50(5)(a)-(b) and the retrial grounds 50(6)(a)-(b). 50(4) excludes
  unconstitutionally obtained evidence on a condition — whether it would render
  the trial unfair — which is not a count. 51(3)(a)-(b) are two legislative
  items, and 53(1)(a)-(f) six child rights, with 53(1)(f)(i)-(ii) the two
  conditions on a child's detention. 53(2)'s paramountcy of the child's best
  interests is quoted without a count.
- Chapter Eleven's counts follow the text's own signals. 184(1), 190(4) and
  200(2) are introduced by "in particular" and 189(4) by "including", so their
  items are quoted but not counted; 191's nested lists refine the three
  conditions rather than adding to them; 198 and 199 state single rules with no
  list. Article 186's count is its four clauses, each stating one rule. 174's
  nine objects and 181's four removal grounds are closed lists.
- Chapter Four's remaining enumerations follow the same letter rule. 19(3),
  20(3)-(5), 34(2)-(5), 35(1), 36(3), 40(1), 40(3), 40(3)(b), 41(2)-(4),
  44(2), 45(4), 55, 56, 57, 59(2) and 59(5) are closed lists; 40(6)'s denial of
  protection to unlawfully acquired property is recorded as `false`. 41(3)'s
  letters (e)-(f) continue the worker list of 41(2) rather than restarting, so
  the model counts two employer rights, not six. 59(2)(k) is residual but
  lettered, so eleven counts the letters; 59(4)'s "two or more" successor
  commissions is a printed floor and is modelled as one. Lists introduced by
  "including" — 21(3)'s vulnerable groups, 23(3)'s six reliefs and 32(2)'s
  manifestations — are quoted but not counted, as are 21(1)'s five verbs, 37's
  four acts and 39's three numbered rights, which are prose rather than a
  lettered list; 26(4)'s abortion grounds end in "or if permitted by any other
  written law" and are not a closed list either.
- Chapters Seven and Eight are counted the same way. 82(1)(a)-(e), 82(2)(a)-(c),
  82(2)(c)(i)-(ii), 86(a)-(d), 90(2)(a)-(c), 91(1)(a)-(h), 91(2)(a)-(e),
  92(a)-(i), 95(4)(a)-(c), 95(5)(a)-(b), 100(a)-(e), 107(1)(a)-(c),
  118(1)(a)-(b), 124(3)(a)-(b), 124(4)(a)-(c) and 125(2)(a)-(c) are closed
  lettered lists. 92(i) and 125(2)'s powers are counted at the level the clause
  enumerates, not inside their examples, and 91(1)(e)'s "including" sits inside
  an item already counted. Three counts are prose lists of named things, taken
  like 108(1)'s two leaders: 93(1)'s two Houses, 94(6)'s four specifications and
  120(1)'s three languages. Articles 84, 104, 117, 119 and 128 state duties or
  procedures with no list and are quotation coverage only.
- Chapter Five's remaining articles are counted where the clause enumerates:
  60(1)(a)-(g) seven principles; 61(2)'s "public, community or private" and
  64(a)-(c) three kinds each; 66(1)'s six interests for regulating use;
  67(2)(a)-(h) eight Commission functions; and 71(1)(a)-(b) two ratification
  conditions. 72 states a duty and is quoted only; 62, 63, 65, 68 and 69 were
  already modelled.
- Chapter Six's 73 is the one list the chapter adds: 73(1)(a)(i)-(iv) gives
  four qualities of exercised authority and 73(2)(a)-(e) five guiding
  principles, with 73(2)(c)(i)-(ii) nested inside a counted item. 74's oath and
  79's ethics commission state no number and are quoted only.
- Chapter Nine's remaining articles are counted the same way. 131(1)(a)-(e) and
  131(2)(a)-(e) are two closed lists of five; 132 counts its four lettered
  lists and the annual-report triple nested in 132(1)(c); 143 counts the
  criminal and civil immunities of clauses (1) and (2), leaving the tolling in
  (3) and the treaty exception in (4) as quotation; 150(1)(a)-(b) are two
  grounds with three particulars inside the impeachment limb; 153 counts 153(2)'s
  individual and collective accountability and 153(4)(a)-(b). Article 129's two
  principles are its two clauses, and the marginal heading is plural; 130(1)
  names three office-holders. 135 (a written, sealed and signed decision) and
  151 (a charge on the Consolidated Fund and two protections from reduction)
  have no list and are quotation coverage only.
- Chapter Ten adds 159(2)(a)-(e) and 159(3)(a)-(c), and 172(1)(a)-(e) with
  172(2)(a)-(b). 159(2)(c)'s "including reconciliation, mediation, arbitration
  and traditional dispute resolution mechanisms" sits inside a lettered item
  already counted, so its four modes are quoted but not added. Article 160's
  five election, payment and immunity clauses and Article 173's five fund
  clauses are prose without a list, so they are quotation coverage only.
- Chapter Twelve's counts follow the text's own signals: 201(1)(a)-(e),
  202(2)'s "conditionally or unconditionally", 206(1)(a)-(b) and 206(2)(a)-(c),
  207(2)(a)-(b), 209(1)(a)-(d) and 209(3)(a)-(c), 210(2)(a)-(b), 212(a)-(b),
  216(1)(a)-(b) and 216(3)(a)-(c), 220(1)(a)-(c), 226(1)(a)-(b), and 227(2)(a)-(d)
  beside the five printed qualities of 227(1). 201(1)(b)(i)-(iii) is nested in
  a clause already counted, so its three particulars are quoted but not added.
  216(5)'s five named recipients are prose like 108(1)'s two leaders and are
  quoted without a count; 205, 208, 214, 219, 224 and 231 state rules with no
  list, and 231's three functions end in "and performing other functions".
- Chapter Thirteen adds 234(2)(a)-(j) as ten functions, with 234(2)(a)(i)-(ii)
  nested inside a counted item, and 234(3)(c)(i)-(iv) as four exempt
  commissions; 235(1)(a)-(c) and 236(a)-(b) are closed lists too. 237(2)(a)-(f)
  and 237(3)(a)-(c) give the Teachers Service Commission six functions and
  three duties; 237(1) only establishes it. The enacted PDF prints 234(3)'s
  fourth exclusion as a second "(b)" where a fourth letter is meant, so the
  model counts the four commissions named inside (c) and quotes the
  mislettered clause rather than counting it.
- Chapter Fourteen adds 242(2)(a)-(b), 243(2)(a)-(b) and 244(a)-(e). 242's
  second limb is "any other functions prescribed by national legislation" but
  it is lettered, so it is counted like 92(i). 247 hands other police services
  to an Act and states no list.
- Chapter Fifteen's frame is counted at the level it enumerates: 248(2)(a)-(j)
  is ten commissions and 248(3)(a)-(b) two independent offices; 249(1)(a)-(c)
  is three objects and 249(2)(a)-(b) two marks of independence; 252(1)(a)-(d)
  is four powers and 252(3)(a)-(d) four summoning bodies; 253(a)-(b) is two
  corporate features. 254(1)'s "to the President and to Parliament" and
  254(2)'s "the President, the National Assembly or the Senate" are prose lists
  of named recipients, counted like 108(1)'s two leaders.
- Chapter Seventeen's 258 carries its only list: five routes to standing,
  258(1)'s litigant plus 258(2)(a)-(d), counted like Article 22's parallel
  provision. Chapter Eighteen's 262 and 264 state an effect on the effective
  date without a list or figure, so they are quotation coverage only.
- Chapters One to Three are counted where their clauses enumerate: 1(3)(a)-(c)
  three State organs, exercised at 1(4)(a)-(b)'s two levels; 7(3)(a)-(b) two
  language duties; 11(2)(a)-(c) three cultural duties and 11(3)(a)-(b) two
  legislation items; 12(1)(a)-(b) two citizenship entitlements; 13(2)'s two
  modes of acquisition; and 18(a)-(g) seven legislation subjects. Articles 2-6,
  8 and 16 state supremacy, defence, the Republic and its territory, the
  devolution principles, the separation of State and religion, and the
  single-nationality rule without a list, so they are quotation coverage only.
- A figure the Constitution hands to legislation is a `Figure`, not a `Nat`
  (`Kenya/Structure.lean`): 68(2)(c)(i)'s acreages are `delegated`, and the
  theorem `the_acreages_are_delegated` says the value is `none`. A duty with no
  figure is not represented at all; there is nothing to prove, and the chapter
  docstrings name what is left out.

## Build

Requires [elan](https://leanprover.github.io/lean4/elan/) and Lean 4.36
(`lean-toolchain` pins it).

```
lake build
```

Regenerate the source module from the PDF (needs PyMuPDF):

```
python tools/extract.py
lake build
```

Check the quotations against a second extractor (needs `pdftotext`):

```
python tools/difftest.py
```

Render the citation graph (writes `viz/` and `index.html`; the README png
is a screenshot of the interactive page, which needs no network access):

```
python tools/citegraph.py
```

## Layout

```
CoK2010inLean4/
  kenya_english_constitution_of_2010.pdf  the source, pinned by SHA-256
  kenya_swahili_constitution_of_2010.pdf  the 6 May 2010 draft, unused here
  lean-toolchain             Lean 4.36
  lakefile.toml              library `Kenya`
  Kenya.lean                 root import
  Kenya/Text.lean            base-256 Text, `law!`, `fold`, `has`
  Kenya/Source.lean          GENERATED from the PDF by tools/extract.py,
                             1100 quotation theorems
  Kenya/Structure.lean       stated versus delegated figures; a delegated
                             figure carries no value, 2 theorems
  Kenya/Constitution.lean    members, caps, quorum, clocks, revenue floors, and
                             the opening chapters' enumerations, 44 theorems
  Kenya/Amendment.lean       Articles 255-258: referendum, parliamentary and
                             popular amendment, enforcement, 14 theorems
  Kenya/Boundaries.lean      Article 89: 290 seats, review gaps, margins, quota,
                             16 theorems
  Kenya/Citizenship.lean     Articles 14, 15 and 17: found children, seven years,
                             revocation, 9 theorems
  Kenya/Counties.lean        First Schedule: the 47 counties, 4 theorems
  Kenya/Commissions.lean     Articles 241, 246, 250 and 251, and the Chapter
                             Fifteen frame 248-254: the Defence Council,
                             the police commission, commission terms, removal,
                             objects, powers, corporate form, reporting,
                             21 theorems
  Kenya/County.lean          Articles 177 and 197: special seats and the county
                             two-thirds rule, 18 theorems
  Kenya/Devolution.lean      Articles 174-196: objects, gender rule, county
                             government, presiding, committee size, functions,
                             transfers, boundaries, terms, suspension, conflict
                             of laws, summons, openness, 39 theorems
  Kenya/Election.lean        the presidential vote, spread, runoff and clocks,
                             18 theorems
  Kenya/Ethics.lean          Articles 73-80: the public trust and its guiding
                             principles, conflicts of interest, financial
                             probity, citizenship, concurrent positions and the
                             leadership legislation, 8 theorems
  Kenya/Executive.lean       Articles 129-158: the executive's principles and
                             shape, the President's authority and functions,
                             immunity, succession, temporary incumbency,
                             Cabinet, the Deputy President, secretaries, the
                             Attorney-General, mercy, DPP, 41 theorems
  Kenya/Finance.lean         Articles 201-233: principles, funds, taxes, borrowing,
                             budgets, procurement, allocations, revenue bills,
                             stops, finance officers, commissions,
                             public-service values, 43 theorems
  Kenya/Interpretation.lean  Articles 259 and 260: day counting, ages and the
                             financial year, 9 theorems
  Kenya/Judiciary.lean       Articles 159-173: judicial authority and its
                             principles, the courts and their kinds, their
                             offices, judge removal, the JSC and the Judiciary
                             Fund, 41 theorems
  Kenya/Land.lean            Chapter Five: seven land principles, three
                             classifications, three kinds of private land, six
                             regulation interests and eight Commission
                             functions; the public-land classification,
                             community land, the 99-year lease, the delegated
                             acreages and tree cover, 17 theorems
  Kenya/Removal.lean         Articles 144-145: thresholds, tribunal, clocks,
                             25 theorems
  Kenya/Parliament.lean      Articles 82-128: elections law, political
                             parties, the two Houses, committees and officers,
                             19 theorems
  Kenya/PublicService.lean   Articles 234-237: Commission functions, county
                             staffing, officer protection, the Teachers
                             Service Commission, 6 theorems
  Kenya/Representation.lean  Articles 83-127: candidacy, majorities, the Senate,
                             party leaders, money Bills, Bill routing, clocks,
                             24 theorems
  Kenya/Rights.lean          Articles 19-70: the Bill of Rights from its status
                             to its commission, enforcement, limitation, privacy,
                             expression, political, consumer and property
                             rights, labour, culture, the environment, arrest,
                             trial, detention, children, disability and
                             emergency, 66 theorems
  Kenya/Schedule.lean        Fifth Schedule counts and the 261 clock,
                             21 theorems
  Kenya/Security.lean        Articles 238-244 and 247: national security, its
                             four principles, the three organs, the nine-member
                             Council, intelligence, the police service and its
                             objects, 8 theorems
  Kenya/Transition.lean      Articles 262 and 264, and the Sixth Schedule's
                             transitional clocks and converted lease,
                             13 theorems
  tools/extract.py           PDF -> Source.lean, with the SHA-256 pin
  tools/articles.py          all 264 articles, the 154 TOC fix, coverage
  tools/citemap.py           the reference edges, cycles and a write order
  tools/scans.py             the word-list audits and the header-doubling check
  tools/difftest.py          every quotation present in a second extractor
  tools/citegraph.py         the article citation graph -> viz/ and index.html
  viz/citation-graph.*       the rendered graph; the png is the README image
  index.html                 the interactive page, served by GitHub Pages
```

## How the chapters map to files

The layout is thematic, not one file per chapter. A chapter is split only where
its articles already belong to different themes (Chapter 4's rights sit in
`Rights.lean`, Chapter 5's land articles in `Land.lean`). New files exist only
for clusters with no home: `Parliament.lean` (Chapters Seven and Eight) and
`PublicService.lean` (Chapter Thirteen). Each file's docstring names the
articles it takes.

All 264 articles are now modelled. Chapters One to Three close the corpus:
`Constitution.lean` counts 1's three organs and two power levels, 7's two
language duties, 11's three cultural duties and two legislation items, 12's two
citizenship entitlements, 13's two modes of acquisition and 18's seven
legislation subjects. Articles 2-6, 8 and 16 state rules without a list and are
quoted only, as are the clauses elsewhere whose content enumerates nothing.

## Design note

`Kenya/Text.lean` follows Leanvidhan's kernel
(https://github.com/Kuberwastaken/leanvidhan): a passage is a natural number in
base 256, `law!"..."` elaborates the string to that number, and `fold` drops
everything but letters, digits and parentheses. The reason is the same: a
quotation check becomes arithmetic the kernel can do, however long the article.
