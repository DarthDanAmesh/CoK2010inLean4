import Kenya.Constitution

/-!
# Chapter Twelve: public finance

Article 217: a five-year allocation cycle, a ten-day referral, sixty days to
consider, and two-thirds of the Assembly to amend or reject. Articles 218 and
221: the Division of Revenue Bill and the estimates lead the financial year by
two months. Article 222: spending before the Appropriation Act is capped at
half the estimates. Article 223: emergency spending needs approval within two
months, or two weeks after the House next sits, and is capped at ten per cent.
Article 225: a stopped transfer is capped at half a county's due funds, lasts
sixty days, and must be approved within thirty. Article 211: loan information
within seven days; 213: guarantees reported within two months. Article 215: a
nine-member Commission on Revenue Allocation. Article 230: a fourteen-member
Salaries and Remuneration Commission. Articles 228 and 229: eight-year
terms for the Controller and the Auditor-General, reports every four months,
audits in six, debate in three. Article 233: a nine-member Public Service
Commission with two five-year terms. Article 232: nine values and principles of
public service, applied in two spheres, with three groups to be given equal
opportunity. `Kenya.Source` proves each figure stands in
the text; this file checks the arithmetic.

What is not modelled: the allocation formula itself (217(2)), the division of
revenue between the two levels (218), the contents of the estimates and the
Appropriation Bill, the fiscal responsibility principles of Article 201, and the
procedure by which Parliament approves a stopped transfer.
-/

namespace Kenya

/-! ## Article 217: the five-year allocation resolution -/

/-- 217(1): the Senate sets the allocation basis once every five years. -/
def allocationCycleYears : Nat := 5

/-- 217(3): the Speaker refers the resolution to the Assembly within ten days. -/
def referralDays : Nat := 10

/-- 217(4): the Assembly considers the resolution within sixty days. -/
def assemblyConsiderDays : Nat := 60

/-- 217(5)(b): an amendment or a rejection needs two-thirds of the members. -/
def resolutionAmendmentVotes : Nat := ceilTwoThirds na.members

/-- 217(8): the Senate amends its own resolution by two-thirds of its members. -/
def senateResolutionVotes : Nat := ceilTwoThirds senate.members

theorem allocation_cycle : allocationCycleYears = 5 := by decide

theorem referral_inside_the_consideration :
    referralDays < assemblyConsiderDays := by decide

theorem resolution_amendment_is_the_override :
    resolutionAmendmentVotes = 233 := na_override

theorem the_senate_amends_its_own_resolution :
    senateResolutionVotes = 45 := senate_override_if_members

/-! ## Articles 218 and 221: the two-month lead -/

/-- 218(1) and 221(1): introduce and submit at least two months early. -/
def billLeadMonths : Nat := 2

theorem a_bill_leads_the_financial_year_by_two_months :
    billLeadMonths = 2 := by decide

/-! ## Article 222: spending before the Appropriation Act -/

/-- 222(2): the total is capped at one-half of the estimates. -/
def caretakerShare (estimate : Nat) : Nat := estimate / 2

theorem half_of_ten_million : caretakerShare 10000000 = 5000000 := by decide

/-! ## Article 223: spending that has not been appropriated -/

/-- 223(2): approval is sought within two months of the first withdrawal. -/
def approvalMonths : Nat := 2

/-- 223(3): if the House is not sitting, within two weeks after it next sits. -/
def sittingWeeks : Nat := 2

/-- 223(5): ten per cent of the appropriated sum, absent special circumstances. -/
def unapprovedCapPercent : Nat := 10

def unapprovedCap (appropriated : Nat) : Nat := appropriated / 10

theorem a_tenth_of_a_thousand : unapprovedCap 1000 = 100 := by decide

theorem the_cap_is_one_tenth : 10 * unapprovedCapPercent = 100 := by decide

/-! ## Article 225: stopping a transfer of funds -/

/-- 225(4): at most half of the funds due to a county may be stopped. -/
def stopShareCap (due : Nat) : Nat := due / 2

/-- 225(5)(a): a stop lasts no more than sixty days. -/
def stopLifeDays : Nat := 60

/-- 225(5)(b): Parliament approves within thirty days or the stop lapses. -/
def stopApprovalDays : Nat := 30

/-- 225(6): each renewal is no more than sixty days. -/
def stopRenewalDays : Nat := 60

theorem half_the_due_funds : stopShareCap 1000 = 500 := by decide

theorem approval_comes_before_lapse :
    stopApprovalDays < stopLifeDays := by decide

theorem a_renewal_repeats_the_life :
    stopRenewalDays = stopLifeDays := by decide

/-! ## Article 228: the Controller of Budget -/

/-- 228(3): a single eight-year term. -/
def controllerTermYears : Nat := 8

/-- 228(6): a report every four months. -/
def controllerReportMonths : Nat := 4

/-- 228(2): ten years of experience. -/
def controllerExperienceYears : Nat := 10

theorem controller_serves_eight : controllerTermYears = 8 := by decide

theorem three_reports_a_year : 12 / controllerReportMonths = 3 := by decide

/-! ## Article 229: the Auditor-General -/

/-- 229(3): a single eight-year term. -/
def auditorTermYears : Nat := 8

/-- 229(4): audit within six months after the end of the financial year. -/
def auditMonths : Nat := 6

/-- 229(8): debate the report within three months of receiving it. -/
def debateMonths : Nat := 3

/-- 229(2): ten years of experience. -/
def auditorExperienceYears : Nat := 10

theorem audit_and_debate_fill_nine_months :
    auditMonths + debateMonths = 9 := by decide

theorem the_two_finance_officers_serve_the_same :
    auditorTermYears = controllerTermYears := by decide

/-! ## Article 233: the Public Service Commission -/

/-- 233(2): a chairperson, a vice-chairperson and seven other members. -/
def pscMembers : Nat := 1 + 1 + 7

/-- 233(4): a term of five years. -/
def pscTermYears : Nat := 5

/-- 233(4): one further term. -/
def pscTermLimit : Nat := 2

/-- 233(3)(a): five clean years before appointment. -/
def pscCoolingYears : Nat := 5

/-- 233(4): the bar ends after two general elections. -/
def pscBarElections : Nat := 2

theorem psc_is_nine : pscMembers = 9 := by decide

theorem psc_max_service : pscTermYears * pscTermLimit = 10 := by decide

theorem the_cooling_matches_the_term :
    pscCoolingYears = pscTermYears := by decide

/-! ## Article 211(2): borrowing information -/

/-- 211(2): seven days after either House asks by resolution. -/
def loanInformationDays : Nat := 7

theorem the_loan_clock_is_a_week : loanInformationDays = 7 := by decide

/-! ## Article 213(2): loan guarantees -/

/-- 213(2): a report within two months of the financial year. -/
def guaranteeReportMonths : Nat := 2

theorem the_guarantee_report_is_two_months : guaranteeReportMonths = 2 := by
  decide

/-! ## Article 215: the Commission on Revenue Allocation -/

/-- 215(2)(b): two nominees of the Assembly parties. -/
def craAssemblyNominees : Nat := 2

/-- 215(2)(c): five nominees of the Senate parties. -/
def craSenateNominees : Nat := 5

/-- 215(2): the chairperson, the seven nominees, and the finance Principal
Secretary. -/
def craMembers : Nat := 1 + craAssemblyNominees + craSenateNominees + 1

theorem the_commission_is_nine : craMembers = 9 := by decide

theorem the_senate_nominates_more :
    craAssemblyNominees < craSenateNominees := by decide

/-! ## Article 230: the Salaries and Remuneration Commission -/

/-- 230(2)(b): one person from each of seven bodies. -/
def srcInstitutionalNominees : Nat := 7

/-- 230(2)(c): three umbrella bodies. -/
def srcUmbrellaNominees : Nat := 3

/-- 230(2)(d): finance and the Attorney-General. -/
def srcCabinetNominees : Nat := 2

/-- 230(2): the chairperson, the nominees, and the human-resources member. -/
def srcMembers : Nat := 1 + srcInstitutionalNominees + srcUmbrellaNominees
  + srcCabinetNominees + 1

theorem the_salaries_commission_is_fourteen : srcMembers = 14 := by decide

theorem salaries_outnumber_revenue_allocation : craMembers < srcMembers := by
  decide

/-! ## Article 232: the values and principles of public service -/

/-- 232(1)(a)-(i): the nine values and principles. -/
def publicServiceValues : Nat := 9

/-- 232(2)(a)-(b): both levels of government, and State corporations. -/
def publicServiceSpheres : Nat := 2

/-- 232(1)(i)(i)-(iii): women and men, ethnic groups, persons with disabilities. -/
def equalOpportunityGroups : Nat := 3

theorem nine_public_service_values : publicServiceValues = 9 := by decide

theorem two_public_service_spheres : publicServiceSpheres = 2 := by decide

theorem three_equal_opportunity_groups : equalOpportunityGroups = 3 := by
  decide

#eval s!"Article 217: referral within {referralDays} days, consider within {assemblyConsiderDays}, amend by {resolutionAmendmentVotes}"
#eval s!"Article 225: stop at half the due funds, for {stopLifeDays} days, approved within {stopApprovalDays}"
#eval s!"Article 233: Public Service Commission {pscMembers} members, {pscTermYears} years, eligible once more"
#eval s!"Article 211: loan information within {loanInformationDays} days; guarantees reported within {guaranteeReportMonths} months"
#eval s!"Article 215: Commission on Revenue Allocation {craMembers} members; Article 230: Salaries and Remuneration {srcMembers}"
#eval s!"Article 232: {publicServiceValues} values, {publicServiceSpheres} spheres, {equalOpportunityGroups} groups to be given equal opportunity"

end Kenya
