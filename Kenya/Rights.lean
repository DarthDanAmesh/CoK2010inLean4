import Kenya.Constitution

/-!
# Articles 49, 54 and 58: arrest, disability and emergency

49(1)(f) brings an arrested person before a court within twenty-four hours,
or the end of the next court day if the twenty-four hours run out of hours.
54(2) aims at five per cent of elective and appointive bodies. 58 states the
emergency clocks and the two votes that extend one.

What is not modelled: what an "ordinary court day" is (49(1)(f)(ii)), the
speedy-trial guarantees in 50, and the rights that survive an emergency.
-/

namespace Kenya

/-! ## Article 49(1)(f): the twenty-four hours -/

def appearanceHours : Nat := 24

/-- The end of the court day that covers `t`, rounded up to a whole day. -/
def endOfCourtDay (t : Nat) : Nat := ceilDiv t 24 * 24

theorem end_of_court_day_covers (t : Nat) : t ≤ endOfCourtDay t := by
  unfold endOfCourtDay
  simpa [Nat.mul_comm] using ceilDiv_spec t 24 (by decide)

/-- If the twenty-four hours end in court hours, the deadline is the hour
itself; otherwise it is the end of the next court day. -/
def appearanceDeadline (inCourtHours : Bool) (arrestedAt : Nat) : Nat :=
  if inCourtHours then arrestedAt + appearanceHours
  else endOfCourtDay (arrestedAt + appearanceHours)

theorem deadline_never_before_the_hours (inCourtHours : Bool) (arrestedAt : Nat) :
    arrestedAt + appearanceHours ≤ appearanceDeadline inCourtHours arrestedAt := by
  unfold appearanceDeadline
  split
  · omega
  · simp only [appearanceHours, endOfCourtDay]
    simpa [Nat.mul_comm] using ceilDiv_spec (arrestedAt + 24) 24 (by decide)

theorem in_hours_means_a_day : appearanceDeadline true 100 = 124 := by decide

theorem out_of_hours_rounds_up :
    appearanceDeadline false 100 = endOfCourtDay 124 := by decide

/-- Clause (2): no remand for an offence punishable only by a fine or a short
sentence; six months is the line. -/
def remandMonths : Nat := 6

/-- 49(2): an offence with a sentence of six months or less cannot ground a
remand. -/
def RemandBar (sentenceMonths : Nat) : Prop := sentenceMonths ≤ remandMonths

instance (n : Nat) : Decidable (RemandBar n) :=
  inferInstanceAs (Decidable (n ≤ remandMonths))

theorem a_six_month_offence_bars_remand : RemandBar 6 := by decide

theorem a_seven_month_offence_allows_remand : ¬ RemandBar 7 := by decide

/-! ## Article 54(2): the five per cent aim -/

/-- 54(2): the share of elective and appointive bodies aimed at. -/
def disabilitySharePercent : Nat := 5

/-- The least whole number of members that meets the aim. -/
def disabilityFloor (members : Nat) : Nat := ceilDiv (5 * members) 100

theorem the_disability_floor_meets_the_aim (members : Nat) :
    5 * members ≤ 100 * disabilityFloor members := by
  unfold disabilityFloor
  exact ceilDiv_spec (5 * members) 100 (by decide)

theorem a_hundred_members_need_five : disabilityFloor 100 = 5 := by decide

theorem forty_members_need_two : disabilityFloor 40 = 2 := by decide

/-! ## Article 58: the emergency clocks -/

def emergencyDays : Nat := 14

def extensionMonths : Nat := 2

/-- The least whole number that is at least three-quarters of `n`. -/
def ceilThreeQuarters (n : Nat) : Nat := (3 * n + 3) / 4

def laterExtensionVotes : Nat := ceilThreeQuarters na.members

theorem first_extension_is_two_thirds : ceilTwoThirds na.members = 233 := na_override

theorem later_extension_is_262 : laterExtensionVotes = 262 := by decide

theorem a_later_extension_needs_more : 233 < laterExtensionVotes := by decide

/-- 261 votes are short of three-quarters of 349 and 262 are enough. -/
theorem three_quarters_of_349 :
    4 * 261 < 3 * na.members ∧ 3 * na.members ≤ 4 * laterExtensionVotes := by
  decide

#eval s!"Article 49: appear within {appearanceHours} hours, or the end of the next court day"
#eval s!"Article 54: {disabilitySharePercent} per cent aim; {disabilityFloor 100} of 100 members, {disabilityFloor 40} of 40"
#eval s!"Article 58: {emergencyDays} days, extendable {extensionMonths} months at a time; first extension {ceilTwoThirds na.members} votes, later ones {laterExtensionVotes}"

end Kenya
