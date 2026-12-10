import Kenya.Finance

/-!
# Chapters Fourteen and Fifteen: the Inspector-General and the commissions

Article 241(6): the Defence Council includes the three service commanders.
Article 245(6): the Inspector-General serves a single four-year term. Article
246(2): the police commission has six appointed members besides the
Inspector-General and his two deputies. Article 250: each commission has at
least three and at most nine members, and each member serves a single six-year
term. Article 251(6): after a tribunal reports, the President acts within
thirty days, and 251(7) keeps a suspended member on half pay. Chapter Fifteen's
frame sits here too: 248 lists ten commissions and two independent offices, 249
gives the commissions three objects and two marks of independence, 252 four
powers and four summoning bodies, 253 two corporate features, and 254 two
report recipients against three bodies that may demand one. `Kenya.Source`
proves each figure stands in the text; this file checks the arithmetic.

What is not modelled: the grounds for removal in 245(7) and 251(1), and the
appointment route for a tribunal in 251(3)-(5). The content of 249's and 252's
lists is quoted, not restated; only their counts and sizes are modelled.
-/

namespace Kenya

/-! ## Article 241(6): the Defence Council -/

/-- 241(6)(c): the commanders of the Army, the Air Force and the Navy. -/
def defenceCommanders : Nat := 3

theorem three_services_three_commanders : defenceCommanders = 3 := by decide

/-! ## Article 246(2): the National Police Service Commission -/

/-- 246(2)(a)(ii): two retired senior police officers. -/
def npscRetiredOfficers : Nat := 2

/-- 246(2)(a)(iii): three persons of integrity. -/
def npscIntegrityMembers : Nat := 3

/-- 246(2)(a): one High Court-qualified person plus the two groups. -/
def npscAppointed : Nat := 1 + npscRetiredOfficers + npscIntegrityMembers

/-- 246(2): the six appointed, the Inspector-General and both deputies. -/
def npscMembers : Nat := npscAppointed + 1 + 2

theorem six_are_appointed : npscAppointed = 6 := by decide

theorem the_police_commission_is_nine : npscMembers = 9 := by decide

/-! ## Article 245: the Inspector-General -/

/-- 245(6): a single four-year term. -/
def igTermYears : Nat := 4

/-- 245(6): no re-appointment. -/
def igTermLimit : Nat := 1

theorem inspector_general_serves_four : igTermYears = 4 := by decide

theorem inspector_general_serves_once : igTermYears * igTermLimit = 4 := by decide

/-! ## Article 250: the size and tenure of commissions -/

/-- 250(1): at least three members. -/
def commissionMin : Nat := 3

/-- 250(1): not more than nine members. -/
def commissionMax : Nat := 9

/-- 250(6): a single term of six years. -/
def commissionTermYears : Nat := 6

/-- 250(6): no re-appointment. -/
def commissionTermLimit : Nat := 1

/-- The nine-member Public Service Commission sits inside the range. -/
theorem the_public_service_commission_fits :
    commissionMin ≤ pscMembers ∧ pscMembers ≤ commissionMax := by decide

theorem a_commission_serves_six : commissionTermYears * commissionTermLimit = 6 := by
  decide

/-- One six-year term is shorter than two five-year terms. -/
theorem the_single_term_is_shorter :
    commissionTermYears < pscTermYears * pscTermLimit := by decide

/-! ## Article 251: removal and suspension -/

/-- 251(6): the President acts on a tribunal's recommendation within thirty days. -/
def removalActionDays : Nat := 30

/-- 251(7): a suspended member keeps one-half of the remuneration. -/
def suspendedShare (remuneration : Nat) : Nat := remuneration / 2

theorem removal_action_days : removalActionDays = 30 := by decide

theorem suspension_halves_the_remuneration (pay : Nat) :
    2 * suspendedShare pay ≤ pay :=
  Nat.mul_div_le pay 2

theorem half_of_a_hundred_thousand : suspendedShare 100000 = 50000 := by decide

/-! ## Article 248: what the chapter covers -/

/-- 248(2)(a)-(j): the ten commissions. -/
def chapterCommissions : Nat := 10

/-- 248(3)(a)-(b): the Auditor-General and the Controller of Budget. -/
def independentOffices : Nat := 2

theorem ten_commissions_under_the_chapter : chapterCommissions = 10 := by decide

theorem two_independent_offices : independentOffices = 2 := by decide

/-! ## Article 249: objects and independence -/

/-- 249(1)(a)-(c): sovereignty, democratic values, constitutionalism. -/
def commissionObjects : Nat := 3

/-- 249(2): subject only to the Constitution and the law; free of direction. -/
def independenceMarks : Nat := 2

theorem three_commission_objects : commissionObjects = 3 := by decide

theorem two_independence_marks : independenceMarks = 2 := by decide

/-! ## Article 252: general functions and powers -/

/-- 252(1)(a)-(d): investigate, conciliate, recruit staff, exercise
legislated powers. -/
def commissionPowers : Nat := 4

/-- 252(3)(a)-(d): the bodies that may summon a witness. -/
def summoningBodies : Nat := 4

theorem four_commission_powers : commissionPowers = 4 := by decide

theorem four_summoning_bodies : summoningBodies = 4 := by decide

/-! ## Article 253: corporate form -/

/-- 253(a)-(b): perpetual succession and a seal; sue and be sued. -/
def corporateFeatures : Nat := 2

theorem two_corporate_features : corporateFeatures = 2 := by decide

/-! ## Article 254: reporting -/

/-- 254(1): a report goes to the President and to Parliament. -/
def reportRecipients : Nat := 2

/-- 254(2): the President, the National Assembly or the Senate may demand one. -/
def reportRequesters : Nat := 3

theorem two_report_recipients : reportRecipients = 2 := by decide

theorem three_report_requesters : reportRequesters = 3 := by decide

/-- More bodies can demand a report than receive the annual one. -/
theorem the_annual_audience_is_smaller :
    reportRecipients < reportRequesters := by decide

#eval s!"Article 245: Inspector-General one {igTermYears}-year term, no re-appointment"
#eval s!"Article 250: commissions from {commissionMin} to {commissionMax} members, a single {commissionTermYears}-year term"
#eval s!"Article 251: act within {removalActionDays} days; a suspended member keeps half the pay"
#eval s!"Article 241: Defence Council with {defenceCommanders} service commanders; Article 246: police commission {npscMembers}"
#eval s!"Article 248: {chapterCommissions} commissions and {independentOffices} independent offices; 249: {commissionObjects} objects"
#eval s!"Article 252: {commissionPowers} powers, {summoningBodies} may summon; 254: {reportRecipients} recipients, {reportRequesters} requesters"

end Kenya
