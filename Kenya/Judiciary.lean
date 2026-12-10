import Kenya.Constitution

/-!
# Chapter Ten: the courts and the Judicial Service Commission

Article 168: a fourteen-day suspension, a seven-member tribunal in either of its
two shapes, an appeal lodged within ten days, and the President acting on the
later of the appeal deadline and the end of any appeal actually taken.
Article 162: four kinds of superior court, two of them with the status of the
High Court. Article 163: a seven-judge Supreme Court with a five-judge quorum.
Article 164: a Court of Appeal of at least twelve. Article 165: a substantial
question of law goes to an odd panel of at least three. Article 166: fifteen
years' experience for the Supreme Court, ten for the Court of Appeal and the
High Court. Article 167: retirement at seventy, election at sixty-five, a
ten-year Chief Justiceship. Article 169: four subordinate courts, three of them
named. Article 170: three Kadhis besides the Chief Kadhi. Article 171:
fifteen-year advocates and two five-year terms on the Commission. Article 161:
three named offices, with further registrars at the Commission's discretion.
Article 159: five principles of judicial authority and three limits on
traditional dispute resolution. Article 172: five Commission functions and two
guiding principles. Articles 160 and 173 state independence, payment and fund
rules with no list, so they are quotation coverage only.
`Kenya.Source` proves each figure stands in the text; this file checks the
arithmetic.

What is not modelled: the grounds in 168(1) and the petition route in
168(2)-(4), and how the Supreme Court handles an appeal. The three-year
cooling-off in 168(5)(b)(i) is recorded as a constant, not as a check on when a
person last sat on the Commission. `suspendedPay` is
integer division, so half of an odd shilling is floored rather than split.
-/

namespace Kenya

/-! ## The two shapes of the tribunal -/

/-- 168(5)(a): the Speaker, three judges, one advocate, two others. -/
def chiefJusticeTribunal : Nat := 1 + 3 + 1 + 2

/-- 168(5)(b): a chairperson and three members, one advocate, two others. -/
def otherJudgeTribunal : Nat := (1 + 3) + 1 + 2

theorem chief_justice_tribunal_size : chiefJusticeTribunal = 7 := by decide

theorem other_judge_tribunal_size : otherJudgeTribunal = 7 := by decide

theorem both_shapes_are_the_same_size :
    chiefJusticeTribunal = otherJudgeTribunal := by decide

/-- Seven cannot split evenly, so a tribunal's vote always has a majority. -/
theorem tribunal_cannot_split_evenly (yes no : Nat)
    (hsum : yes + no = chiefJusticeTribunal) : yes ≠ no := by
  unfold chiefJusticeTribunal at hsum
  omega

/-- 168(5): the advocate in either shape has fifteen years' standing. -/
def advocateStandingYears : Nat := 15

theorem advocate_standing_years : advocateStandingYears = 15 := by decide

/-- 168(5)(b)(i): a tribunal member has been off the Commission for three years. -/
def tribunalCoolingYears : Nat := 3

theorem the_tribunal_cools_for_three_years : tribunalCoolingYears = 3 := by
  decide

/-! ## The clocks and the pay -/

/-- 168(5): the President suspends within fourteen days of the petition. -/
def suspensionDays : Nat := 14

theorem suspension_days : suspensionDays = 14 := by decide

/-- 168(6): a suspended judge's pay is adjusted to one half. -/
def suspendedPay (pay : Nat) : Nat := pay / 2

theorem suspended_pay_of_a_hundred_thousand : suspendedPay 100000 = 50000 := by
  decide

theorem suspension_halves_the_pay (pay : Nat) : 2 * suspendedPay pay ≤ pay :=
  Nat.mul_div_le pay 2

/-- 168(8): an appeal is lodged within ten days of the recommendation. -/
def appealWindowDays : Nat := 10

def appealDeadline (recommended : Nat) : Nat := recommended + appealWindowDays

/-- 168(9): act on the later of the appeal deadline and the end of any appeal. -/
def actDay (recommended : Nat) (appealEnds : Option Nat) : Nat :=
  match appealEnds with
  | none => appealDeadline recommended
  | some ends => max (appealDeadline recommended) ends

theorem no_appeal_acts_on_the_deadline (r : Nat) :
    actDay r none = appealDeadline r := rfl

theorem appeal_acts_on_the_later_day (r e : Nat) :
    actDay r (some e) = max (appealDeadline r) e := rfl

theorem action_never_precedes_the_deadline (r e : Nat) :
    appealDeadline r ≤ actDay r (some e) := by
  rw [appeal_acts_on_the_later_day]
  exact Nat.le_max_left _ _

theorem action_never_precedes_the_appeal (r e : Nat) :
    e ≤ actDay r (some e) := by
  rw [appeal_acts_on_the_later_day]
  exact Nat.le_max_right _ _

theorem a_quick_appeal_does_not_advance_the_day :
    actDay 100 (some 103) = 110 := by decide

theorem a_slow_appeal_moves_the_day :
    actDay 100 (some 130) = 130 := by decide

/-! ## Article 162: the system of courts -/

/-- 162(1)-(2): the three named superior courts, plus the courts given the
status of the High Court for labour and for land. -/
def superiorCourtTypes : Nat := 3 + 1

/-- 162(2)(a)-(b): employment and labour relations; environment and land. -/
def highCourtStatusCourts : Nat := 2

theorem four_superior_court_types : superiorCourtTypes = 4 := by decide

theorem two_courts_with_high_court_status : highCourtStatusCourts = 2 := by
  decide

/-! ## Article 163: the Supreme Court -/

/-- 163(1)(c): besides the Chief Justice and the Deputy Chief Justice. -/
def supremeOtherJudges : Nat := 5

/-- 163(1): the Chief Justice, the Deputy Chief Justice and five other judges. -/
def supremeCourtSize : Nat := 2 + supremeOtherJudges

/-- 163(2): five judges make the Court properly constituted. -/
def supremeQuorum : Nat := 5

theorem supreme_court_is_seven : supremeCourtSize = 7 := by decide

theorem supreme_quorum : supremeQuorum = 5 := by decide

/-- A five-judge quorum is a majority of the seven-judge court. -/
theorem quorum_is_a_majority : 2 * supremeQuorum > supremeCourtSize := by decide

/-! ## Article 164: the Court of Appeal -/

/-- 164(1)(a): not fewer than twelve judges. -/
def appealJudgesFloor : Nat := 12

theorem appeal_judges_floor : appealJudgesFloor = 12 := by decide

/-! ## Article 166: experience for appointment -/

/-- 166(3): fifteen years for the Supreme Court. -/
def supremeExperienceYears : Nat := 15

/-- 166(4): ten years for the Court of Appeal. -/
def appellateExperienceYears : Nat := 10

/-- 166(5): ten years for the High Court. -/
def highCourtExperienceYears : Nat := 10

theorem supreme_five_years_more :
    supremeExperienceYears = appellateExperienceYears + 5 := by decide

theorem both_superior_courts_ask_ten :
    appellateExperienceYears = highCourtExperienceYears := by decide

/-! ## Article 167: retirement -/

/-- 167(1): a judge retires at seventy. -/
def retirementAge : Nat := 70

/-- 167(1): a judge may elect to retire from sixty-five. -/
def earlyRetirementAge : Nat := 65

/-- 167(2): the Chief Justice serves at most ten years. -/
def chiefJusticeTermYears : Nat := 10

theorem retirement_ages : retirementAge = 70 ∧ earlyRetirementAge = 65 := by decide

theorem chief_justice_term : chiefJusticeTermYears = 10 := by decide

/-- The election window opens five years before compulsory retirement. -/
theorem early_window : retirementAge - earlyRetirementAge = 5 := by decide

/-! ## Article 169: the subordinate courts -/

/-- 169(1)(a)-(c): the Magistrates courts, the Kadhis' courts, the Courts
Martial. -/
def namedSubordinateCourts : Nat := 3

/-- 169(1)(d): any other court or local tribunal established by an Act. -/
def actEstablishedSubordinateCourts : Nat := 1

/-- The four kinds of subordinate court in 169(1). -/
def subordinateCourtTypes : Nat :=
  namedSubordinateCourts + actEstablishedSubordinateCourts

theorem three_named_subordinate_courts : namedSubordinateCourts = 3 := by decide

theorem subordinate_courts_are_four : subordinateCourtTypes = 4 := by decide

/-! ## Article 170: the Kadhi's courts -/

/-- 170(1): at least three Kadhis besides the Chief Kadhi. -/
def kadhiFloor : Nat := 3

theorem kadhi_floor : kadhiFloor = 3 := by decide

/-! ## Article 165(4): a substantial question of law -/

/-- 165(4)(b): an uneven panel of at least three judges. -/
def highCourtPanelFloor : Nat := 3

theorem the_panel_is_odd : highCourtPanelFloor % 2 = 1 := by decide

theorem a_panel_beats_a_single_judge : 1 < highCourtPanelFloor := by decide

/-! ## Article 171: the Judicial Service Commission -/

/-- 171(2)(a): the Chief Justice chairs. -/
def jscChiefJustice : Nat := 1

/-- 171(2)(b): one Supreme Court judge. -/
def jscSupremeJudge : Nat := 1

/-- 171(2)(c): one Court of Appeal judge. -/
def jscAppealJudge : Nat := 1

/-- 171(2)(d): one High Court judge and one magistrate. -/
def jscSuperiorAndMagistrate : Nat := 2

/-- 171(2)(e): the Attorney-General. -/
def jscAttorneyGeneral : Nat := 1

/-- 171(2)(f): two advocates. -/
def jscAdvocates : Nat := 2

/-- 171(2)(g): one nominee of the Public Service Commission. -/
def jscPublicServiceNominee : Nat := 1

/-- 171(2)(h): one woman and one man from the public. -/
def jscPublic : Nat := 2

/-- The seats listed in 171(2), from the Chief Justice to the public pair. -/
def jscMembers : Nat :=
  jscChiefJustice + jscSupremeJudge + jscAppealJudge + jscSuperiorAndMagistrate
    + jscAttorneyGeneral + jscAdvocates + jscPublicServiceNominee + jscPublic

theorem the_commission_is_eleven : jscMembers = 11 := by decide

theorem the_advocates_are_two : jscAdvocates = 2 := by decide

/-- The High Court and the public each send a pair. -/
theorem two_pairs_on_the_commission :
    jscSuperiorAndMagistrate = 2 ∧ jscPublic = 2 := by decide

/-- 171(2)(f): each elected advocate has fifteen years' experience. -/
def jscAdvocateExperienceYears : Nat := 15

/-- 171(4): a term of five years. -/
def jscTermYears : Nat := 5

/-- 171(4): eligible for one further term. -/
def jscTerms : Nat := 2

theorem jsc_term_is_five : jscTermYears = 5 := by decide

/-- The longest continuous service is two five-year terms. -/
theorem jsc_max_service : jscTermYears * jscTerms = 10 := by decide

/-! ## Article 161: the offices of the Judiciary -/

/-- 161(2)(a)-(c): Chief Justice, Deputy Chief Justice, Chief Registrar. -/
def judiciaryOffices : Nat := 3

theorem three_judiciary_offices : judiciaryOffices = 3 := by decide

/-! ## Articles 159, 160: judicial authority and independence -/

/-- 159(2)(a)-(e): justice to all, without delay, alternative dispute
resolution, no undue technicalities, and the Constitution's purpose. -/
def judicialPrinciples : Nat := 5

/-- 159(3)(a)-(c): traditional dispute resolution may not contravene the Bill
of Rights, be repugnant to justice or morality, or conflict with the
Constitution or written law. -/
def traditionalDisputeLimits : Nat := 3

theorem five_judicial_principles : judicialPrinciples = 5 := by decide

theorem three_traditional_dispute_limits : traditionalDisputeLimits = 3 := by
  decide

/- 160 has no list: independence, non-abolition, payment and immunity are
quoted only. -/

/-! ## Articles 172, 173: the Commission's functions and the Fund -/

/-- 172(1)(a)-(e): recommend judges, review conditions of service, discipline
staff, train, and advise on efficiency. -/
def jscFunctions : Nat := 5

/-- 172(2)(a)-(b): competitive appointment, and gender equality. -/
def jscGuidingPrinciples : Nat := 2

theorem five_jsc_functions : jscFunctions = 5 := by decide

theorem two_jsc_guiding_principles : jscGuidingPrinciples = 2 := by decide

/- 173 has no list: the Fund, its purpose, estimates, charge and legislation
are quoted only. -/

#eval s!"Article 159: {judicialPrinciples} principles of judicial authority, {traditionalDisputeLimits} limits on traditional dispute resolution"
#eval s!"Article 172: {jscFunctions} Commission functions, {jscGuidingPrinciples} guiding principles"

#eval s!"Article 161: {judiciaryOffices} named offices, plus any registrar the Commission establishes"

#eval s!"Article 168: tribunal {chiefJusticeTribunal} members either way; suspend within {suspensionDays} days, appeal within {appealWindowDays}"
#eval s!"Article 168: act on the later of the deadline and any appeal, never before day {appealWindowDays}; suspended pay is one half"
#eval s!"Article 163: Supreme Court {supremeCourtSize} judges, quorum {supremeQuorum}; Court of Appeal at least {appealJudgesFloor}"
#eval s!"Article 167: retire at {retirementAge}, elect at {earlyRetirementAge}; Chief Justice at most {chiefJusticeTermYears} years"
#eval s!"Article 165: a substantial question of law goes to {highCourtPanelFloor} or more judges, always an odd number"
#eval s!"Article 162: {superiorCourtTypes} superior court kinds, {highCourtStatusCourts} with High Court status"
#eval s!"Article 169: {namedSubordinateCourts} named subordinate courts and {actEstablishedSubordinateCourts} by Act, {subordinateCourtTypes} in all"

end Kenya
