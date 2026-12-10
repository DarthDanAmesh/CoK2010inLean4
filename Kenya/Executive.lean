import Kenya.Election

/-!
# Chapter Nine: the executive

The principles and shape of the executive (129, 130), the authority and
functions of the President (131, 132), decisions and immunity (135, 143),
nominating a President (137), replacing one who dies (139) or resigns (146),
challenging an election (140), the swearing-in (141), the term limit (142), the
powers withheld during a temporary incumbency (134), the Deputy President
(147-151), the Cabinet and its dismissal (152, 153), the Secretary to the
Cabinet and the Principal Secretaries (154, 155), the Attorney-General (156),
mercy (133), and the DPP's term, suspension and tribunal (157, 158).

Article 129's two principles are its two clauses and the marginal heading is
plural. 130 names three office-holders; 131's two lists of five are lettered
closed lists. 132 counts its four lettered lists and the annual-report triple
nested in 132(1)(c). 143's two immunities are clauses (1) and (2); the time
tolling and the treaty exception are quoted, not counted. 150's two grounds
carry three impeachment particulars. 135 and 151 state duties and protections
without a list and are quoted only.

What is not modelled: 141's "first Tuesday" rule, which is calendar
arithmetic; who the "majority of the counties" are; the grounds courts read
into "unable to perform"; and whether a decision bears the President's seal.
-/

namespace Kenya

/-! ## Article 137: nomination -/

def nominatingVoters : Nat := 2000

/-- A majority of the 47 counties, counted as in `Kenya.Election`. -/
def majorityOfCounties : Nat := majorityThreshold counties

theorem twenty_four_is_a_majority : 2 * majorityOfCounties > 47 := by decide

theorem twenty_three_is_not : ¬ (2 * 23 > 47) := by decide

/-! ## Articles 139, 140, 146: replacing a President -/

/-- 139(1)(b), 146(2)(b): a fresh election within sixty days. -/
def freshElectionDays : Nat := 60

/-- 140(1): a petition is filed within seven days. -/
def petitionDays : Nat := 7

/-- 140(2): the Supreme Court decides within fourteen days. -/
def hearingDays : Nat := 14

theorem the_court_gets_longer_than_the_petitioner : petitionDays < hearingDays := by
  decide

/-- 141(2)(a): sworn in on the first Tuesday after the fourteenth day. -/
def declarationToAssumption : Nat := 14

/-- 141(2)(b): after a petition, the seventh day following judgment. -/
def judgmentToAssumption : Nat := 7

/-! ## Article 149: the Deputy President -/

def deputyNominationDays : Nat := 14

def deputyVoteDays : Nat := 60

/-- Two and a half years, in months. Article 149(2)(a) lets it decide the
Deputy President's term, and 146(4) applies the same line to a President who
succeeds. -/
def halfTermMonths : Nat := 30

/-- 149(2)(a): more than half a term left counts as a full term served. -/
abbrev DeemedFullTerm (monthsLeft : Nat) : Prop := 2 * monthsLeft > 60

theorem exactly_half_a_term_is_not_enough : ¬ DeemedFullTerm halfTermMonths := by
  decide

theorem a_month_more_counts_as_full : DeemedFullTerm (halfTermMonths + 1) := by
  decide

/-! ## Article 134: the powers withheld during a temporary incumbency -/

/-- 134(1)(a)-(b): between the first vote and the swearing in, or while the
President is absent or incapacitated. -/
def temporaryIncumbencyPeriods : Nat := 2

/-- 134(2)(a)-(f): judicial appointments, other public officers, Cabinet and
State officers, diplomats, mercy, and honours. -/
def withheldPowers : Nat := 6

theorem two_temporary_periods : temporaryIncumbencyPeriods = 2 := by decide

theorem six_withheld_powers : withheldPowers = 6 := by decide

/-! ## Article 147: the Deputy President's functions -/

/-- 147(1)-(3): deputise, perform the functions assigned, and act as President. -/
def deputyFunctions : Nat := 3

/-- 147(4): the Deputy President holds no other State or public office. -/
def deputyOtherOffices : Nat := 0

theorem three_deputy_functions : deputyFunctions = 3 := by decide

theorem the_deputy_holds_no_other_office : deputyOtherOffices = 0 := by decide

/-! ## Article 152: the Cabinet -/

def cabinetMin : Nat := 14

def cabinetMax : Nat := 22

theorem cabinet_span : cabinetMax - cabinetMin = 8 := by decide

/-- 152(6): the motion needs a quarter of all the members. -/
def dismissalMoverVotes : Nat := ceilDiv na.members 4

theorem dismissal_mover_is_88 : dismissalMoverVotes = 88 := by decide

/-- 152(7): a third of the members sends the matter to a select committee. -/
def committeeTriggerVotes : Nat := ceilDiv na.members 3

theorem committee_trigger_is_117 : committeeTriggerVotes = 117 := by decide

def selectCommitteeSize : Nat := 11

def committeeReportDays : Nat := 10

/-- 152(10): the resolution passes on a majority of all the members. -/
def dismissalVotes : Nat := majorityThreshold na.members

theorem dismissal_needs_175 : dismissalVotes = 175 := by decide

theorem mover_below_trigger_below_vote :
    dismissalMoverVotes < committeeTriggerVotes ∧
      committeeTriggerVotes < dismissalVotes := by
  decide

/-! ## Article 158: the Director of Public Prosecutions -/

def dppSuspensionDays : Nat := 14

def dppAdvocateYears : Nat := 15

/-- 158(4)(a): four members who hold or have held office as a superior-court
judge. -/
def dppTribunalJudges : Nat := 4

/-- 158(4)(b): one advocate of fifteen years' standing. -/
def dppTribunalAdvocates : Nat := 1

/-- 158(4)(c): two others with experience in public affairs. -/
def dppTribunalOthers : Nat := 2

/-- 158(4): the tribunal the President appoints. -/
def dppTribunalSize : Nat :=
  dppTribunalJudges + dppTribunalAdvocates + dppTribunalOthers

/-- 158(6): a suspended Director keeps half of the remuneration. -/
def dppSuspendedPay (pay : Nat) : Nat := pay / 2

theorem the_dpp_tribunal_is_seven : dppTribunalSize = 7 := by decide

theorem the_dpp_tribunal_cannot_split_evenly : dppTribunalSize % 2 = 1 := by
  decide

theorem the_dpps_pay_is_halved (pay : Nat) : 2 * dppSuspendedPay pay ≤ pay :=
  Nat.mul_div_le pay 2

/-- 157(5): a single eight-year term. -/
def dppTermYears : Nat := 8

/-- 157(5): no re-appointment. -/
def dppTermLimit : Nat := 1

theorem the_dpp_serves_eight_years : dppTermYears = 8 := by decide

theorem the_dpp_serves_once : dppTermYears * dppTermLimit = 8 := by decide

/-! ## Article 142: the presidential term -/

/-- 142(2): no more than two terms. -/
def presidentialTermLimit : Nat := 2

theorem the_president_serves_two_terms : presidentialTermLimit = 2 := by decide

/-! ## Article 148(8): the Deputy President's term -/

/-- 148: the same two-term limit. -/
def deputyTermLimit : Nat := 2

theorem the_two_term_limits_agree : presidentialTermLimit = deputyTermLimit := by
  decide

/-! ## Article 133(2)(c): the Advisory Committee on Mercy -/

/-- 133(2)(c): at least five other members besides the two office-holders. -/
def mercyCommitteeOthers : Nat := 5

/-- The Attorney-General, the correctional-services Secretary, and the five. -/
def mercyCommitteeMin : Nat := 2 + mercyCommitteeOthers

theorem the_committee_has_seven : mercyCommitteeMin = 7 := by decide

/-- 133(2)(c): "at least", so more than five is allowed. -/
theorem the_five_are_a_floor : 5 ≤ mercyCommitteeOthers := by decide

#eval s!"Article 137: {nominatingVoters} voters in each of {majorityOfCounties} counties"
#eval s!"Article 141: sworn in on the first Tuesday after day {declarationToAssumption}, or the day after a {judgmentToAssumption}-day wait"
/-! ## Articles 154, 155, 156: the Cabinet's officers -/

/-- 154(3)(a)-(d): the Cabinet office, its business and minutes, its decisions,
and whatever else the Cabinet directs. -/
def secretaryToCabinetFunctions : Nat := 4

/-- 155(2): one Principal Secretary administers each State department. -/
def principalSecretariesPerDepartment : Nat := 1

/-- 156(4)(a)-(c): legal adviser, representative in court, and other functions. -/
def attorneyGeneralFunctions : Nat := 3

theorem four_secretary_functions : secretaryToCabinetFunctions = 4 := by decide

theorem one_principal_secretary_per_department :
    principalSecretariesPerDepartment = 1 := by decide

theorem three_attorney_general_functions : attorneyGeneralFunctions = 3 := by
  decide

#eval s!"Article 152: {cabinetMin}-{cabinetMax} Secretaries; mover {dismissalMoverVotes}, committee at {committeeTriggerVotes}, dismissal at {dismissalVotes}"
#eval s!"Article 142: {presidentialTermLimit} presidential terms and {deputyTermLimit} deputy terms"
#eval s!"Article 133: mercy committee at least {mercyCommitteeMin} members"
#eval s!"Article 157: DPP one {dppTermYears}-year term, no re-appointment"
#eval s!"Article 154: {secretaryToCabinetFunctions} functions for the Secretary to the Cabinet; 155: {principalSecretariesPerDepartment} Principal Secretary per department"
#eval s!"Article 156: {attorneyGeneralFunctions} statutory functions for the Attorney-General"
#eval s!"Article 134: {withheldPowers} powers withheld across {temporaryIncumbencyPeriods} temporary periods"
#eval s!"Article 147: {deputyFunctions} Deputy President functions, {deputyOtherOffices} other offices"

/-! ## Articles 129, 130: the principles and shape of the executive -/

/-- 129(1)-(2): authority derives from the people, and is exercised as service
to them. The marginal heading reads "Principles", in the plural. -/
def executivePrinciples : Nat := 2

/-- 130(1): the President, the Deputy President and the rest of the Cabinet. -/
def nationalExecutiveComponents : Nat := 3

theorem two_executive_principles : executivePrinciples = 2 := by decide

theorem three_executive_components : nationalExecutiveComponents = 3 := by decide

/-! ## Article 131: the authority of the President -/

/-- 131(1)(a)-(e): Head of State and Government, the executive authority, the
Commander-in-Chief, the chair of the National Security Council, and a symbol of
national unity. -/
def presidentAttributes : Nat := 5

/-- 131(2)(a)-(e): respect the Constitution, safeguard sovereignty, promote
unity, respect diversity, and protect rights and the rule of law. -/
def presidentDuties : Nat := 5

/-- 131(3): no other State or public office. -/
def presidentOtherOffices : Nat := 0

theorem five_presidential_attributes : presidentAttributes = 5 := by decide

theorem five_presidential_duties : presidentDuties = 5 := by decide

theorem the_president_holds_no_other_office : presidentOtherOffices = 0 := by
  decide

/-! ## Article 132: the functions of the President -/

/-- 132(1)(a)-(c): open a new Parliament, address Parliament annually, and
report annually. -/
def presidentFunctions : Nat := 3

/-- 132(1)(c)(i)-(iii): the address to the nation, the Gazette publication, and
the report to the National Assembly. -/
def annualPresidentialReports : Nat := 3

/-- 132(2)(a)-(f): Cabinet Secretaries, the Attorney-General, the Secretary to
the Cabinet, Principal Secretaries, diplomats, and anyone else the Constitution
lets the President appoint. -/
def presidentAppointmentCategories : Nat := 6

/-- 132(3)(a)-(c): chair Cabinet, direct ministries and departments, assign
responsibility. -/
def presidentDirectiveDuties : Nat := 3

/-- 132(4)(a)-(e): other executive functions, foreign representatives, honours,
the emergency, and war. -/
def presidentDiscretionaryPowers : Nat := 5

theorem three_presidential_functions : presidentFunctions = 3 := by decide

theorem three_annual_presidential_reports : annualPresidentialReports = 3 := by
  decide

theorem six_appointment_categories : presidentAppointmentCategories = 6 := by
  decide

theorem three_directive_duties : presidentDirectiveDuties = 3 := by decide

theorem five_discretionary_powers : presidentDiscretionaryPowers = 5 := by
  decide

/-! ## Article 143: protection from legal proceedings -/

/-- 143(1)-(2): criminal and civil proceedings are both barred during tenure.
The tolling in (3) and the treaty exception in (4) are quoted, not counted. -/
def presidentialImmunities : Nat := 2

theorem two_presidential_immunities : presidentialImmunities = 2 := by decide

/-! ## Article 150: removing the Deputy President -/

/-- 150(1)(a)-(b): incapacity, or impeachment. -/
def deputyRemovalGrounds : Nat := 2

/-- 150(1)(b)(i)-(iii): a gross violation, a crime, or gross misconduct. -/
def deputyImpeachmentGrounds : Nat := 3

theorem two_deputy_removal_grounds : deputyRemovalGrounds = 2 := by decide

theorem three_deputy_impeachment_grounds : deputyImpeachmentGrounds = 3 := by
  decide

/-! ## Article 153: the Cabinet's decisions and answers -/

/-- 153(2): accountable individually and collectively. -/
def cabinetAccountabilities : Nat := 2

/-- 153(4)(a)-(b): obey the Constitution, and report to Parliament. -/
def cabinetSecretaryDuties : Nat := 2

theorem two_cabinet_accountabilities : cabinetAccountabilities = 2 := by decide

theorem two_cabinet_secretary_duties : cabinetSecretaryDuties = 2 := by decide

#eval s!"Article 129: {executivePrinciples} principles of executive authority; 130: {nationalExecutiveComponents} components of the national executive"
#eval s!"Article 131: {presidentAttributes} attributes and {presidentDuties} duties; {presidentOtherOffices} other offices"
#eval s!"Article 132: {presidentFunctions} functions, {annualPresidentialReports} annual reports, {presidentAppointmentCategories} appointment categories, {presidentDirectiveDuties} directives, {presidentDiscretionaryPowers} discretionary powers"
#eval s!"Article 143: {presidentialImmunities} immunities; 150: {deputyRemovalGrounds} removal grounds with {deputyImpeachmentGrounds} impeachment particulars"
#eval s!"Article 153: {cabinetAccountabilities} Cabinet accountabilities, {cabinetSecretaryDuties} Secretary duties"

end Kenya
