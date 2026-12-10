import Kenya.Constitution

/-!
# Chapter Six: leadership and integrity

77(3) states the only cardinal figure: a retired State officer on a public
pension may hold at most two concurrent remunerative positions. 73(1)(a)(i)-(iv)
gives four qualities of the public trust and 73(2)(a)-(e) five guiding
principles of leadership; 75(1) lists three conflicts a State officer must
avoid; 76(2) lists two financial prohibitions on a serving officer; 78(3) two
exemptions from the citizenship bar; and 80 four matters the leadership
legislation must cover. 74's oath and 79's ethics commission state duties, not
numbers, and are quoted only.

What is not modelled: the code of conduct, the oath's form in the Third
Schedule, and the work of the commission Article 79 contemplates.
-/

namespace Kenya

/-- 77(3): at most two concurrent remunerative positions. -/
def concurrentPositions : Nat := 2

theorem two_positions_are_allowed : concurrentPositions = 2 := by decide

theorem a_third_is_barred : ¬ (3 ≤ concurrentPositions) := by decide

/-! ## Article 76: financial probity -/

/-- 76(2)(a)-(b): an offshore account, and a compromising loan or benefit. -/
def officerProhibitions : Nat := 2

theorem two_financial_prohibitions : officerProhibitions = 2 := by decide

/-! ## Article 78: citizenship and State office -/

/-- 78(3)(a)-(b): judges and commissioners, and citizenship by operation of law. -/
def citizenshipExemptions : Nat := 2

theorem two_citizenship_exemptions : citizenshipExemptions = 2 := by decide

/-! ## Article 75: the conduct of State officers -/

/-- 75(1)(a)-(c): a conflict of interest, a compromised public interest, and
conduct that demeans the office. -/
def conflictDuties : Nat := 3

theorem three_conflict_duties : conflictDuties = 3 := by decide

/-! ## Article 80: the leadership legislation -/

/-- 80(a)-(d): administration, penalties, application to public officers, and
anything else the Chapter needs. -/
def leadershipLegislationItems : Nat := 4

theorem four_leadership_legislation_items : leadershipLegislationItems = 4 := by
  decide

/-! ## Article 73: the public trust and its principles -/

/-- 73(1)(a)(i)-(iv): four qualities of the authority's exercise. -/
def trustQualities : Nat := 4

/-- 73(2)(a)-(e): five guiding principles of leadership and integrity. -/
def leadershipPrinciples : Nat := 5

theorem four_trust_qualities : trustQualities = 4 := by decide

theorem five_leadership_principles : leadershipPrinciples = 5 := by decide

#eval s!"Article 73: {trustQualities} qualities of the public trust, {leadershipPrinciples} guiding principles"
#eval s!"Article 77: a retired State officer holds at most {concurrentPositions} concurrent remunerative positions"
#eval s!"Article 76: {officerProhibitions} financial prohibitions on a State officer"
#eval s!"Article 78: {citizenshipExemptions} exemptions from the citizenship bar"
#eval s!"Article 75: {conflictDuties} conflicts a State officer must avoid; Article 80: {leadershipLegislationItems} matters for the leadership legislation"

end Kenya
