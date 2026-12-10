import Kenya.Constitution

/-!
# Article 168: removal of a superior court judge

A fourteen-day suspension, a seven-member tribunal in either of its two shapes,
an appeal lodged within ten days, and the President acting on the later of the
appeal deadline and the end of any appeal actually taken. `Kenya.Source` proves
each figure stands in the text; this file checks the arithmetic.

What is not modelled: the grounds in 168(1) and the petition route in
168(2)-(4), the three-year cooling-off period for tribunal members in
168(5)(b), and how the Supreme Court handles an appeal. `suspendedPay` is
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

#eval s!"Article 168: tribunal {chiefJusticeTribunal} members either way; suspend within {suspensionDays} days, appeal within {appealWindowDays}"
#eval s!"Article 168: act on the later of the deadline and any appeal, never before day {appealWindowDays}; suspended pay is one half"

end Kenya
