import Kenya.Finance

/-!
# Chapters Fourteen and Fifteen: the Inspector-General and the commissions

Article 241(6): the Defence Council includes the three service commanders.
Article 245(6): the Inspector-General serves a single four-year term. Article
246(2): the police commission has six appointed members besides the
Inspector-General and his two deputies. Article 250: each commission has at
least three and at most nine members, and each member serves a single six-year
term. Article 251(6): after a tribunal reports, the President acts within
thirty days, and 251(7) keeps a suspended member on half pay. `Kenya.Source` proves each figure stands in the text; this file checks the
arithmetic.

What is not modelled: the grounds for removal in 245(7) and 251(1), the
appointment route for a tribunal in 251(3)-(5), and the disciplines of the
commissions set by Articles 249 and 252.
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

#eval s!"Article 245: Inspector-General one {igTermYears}-year term, no re-appointment"
#eval s!"Article 250: commissions from {commissionMin} to {commissionMax} members, a single {commissionTermYears}-year term"
#eval s!"Article 251: act within {removalActionDays} days; a suspended member keeps half the pay"
#eval s!"Article 241: Defence Council with {defenceCommanders} service commanders; Article 246: police commission {npscMembers}"

end Kenya
