import Kenya.Constitution

/-!
# Articles 177 and 197: the county assembly and the two-thirds rule

Article 177 lists what a county assembly is made of and requires "the number of
special seat members necessary to ensure that no more than two-thirds of the
membership of the assembly are of the same gender". Article 197 applies the same
two-thirds rule to every county assembly and county executive committee.
`Kenya.Source` proves the words; this file computes the seats.

What is not modelled: how many wards a county has (delimitation under Article
89 and an Act fix those), the marginalised-group seats of 177(1)(c), the party
proportionality of 177(2), and the election date (second Tuesday in August).
`specialSeats` assumes every seat goes to the smaller gender, which is the only
way to reach the rule with the fewest seats.
-/

namespace Kenya

/-! ## 177(1)(b): the least special seats that restore the rule -/

/-- Least special seats so that the larger gender is within two-thirds. -/
def specialSeats (men women : Nat) : Nat :=
  ceilDiv (3 * max men women) 2 - (men + women)

theorem special_seats_suffice (men women : Nat) :
    3 * max men women ≤
      2 * ((men + women) + specialSeats men women) := by
  unfold specialSeats
  by_cases hle : men + women ≤ ceilDiv (3 * max men women) 2
  · rw [Nat.add_sub_of_le hle]
    exact ceilDiv_spec _ 2 (by decide)
  · rw [Nat.sub_eq_zero_of_le (Nat.le_of_lt (Nat.not_le.mp hle)), Nat.add_zero]
    have hc : 3 * max men women ≤ 2 * ceilDiv (3 * max men women) 2 :=
      ceilDiv_spec _ 2 (by decide)
    omega

theorem special_seats_are_least (men women s : Nat)
    (h : 3 * max men women ≤ 2 * ((men + women) + s)) :
    specialSeats men women ≤ s := by
  unfold specialSeats
  have hc : ceilDiv (3 * max men women) 2 ≤ (men + women) + s :=
    ceilDiv_is_least (by decide) h
  omega

theorem ceilDiv_half_le_self (m : Nat) : ceilDiv m 2 ≤ m := by
  unfold ceilDiv
  have hd := Nat.div_add_mod m 2
  have hm := Nat.mod_lt m (y := 2) (by decide)
  split <;> omega

/-- The seats stop at the point the rule is met: the total never exceeds three
times the larger gender. -/
theorem special_seats_total_within_three_times (men women : Nat) :
    (men + women) + specialSeats men women ≤ 3 * max men women := by
  unfold specialSeats
  by_cases hlt : men + women < ceilDiv (3 * max men women) 2
  · rw [Nat.add_sub_of_le (Nat.le_of_lt hlt)]
    exact ceilDiv_half_le_self (3 * max men women)
  · rw [Nat.sub_eq_zero_of_le (Nat.not_lt.mp hlt), Nat.add_zero]
    have h1 := Nat.le_max_left men women
    have h2 := Nat.le_max_right men women
    omega

/-- With the special seats, the larger gender is within two-thirds and the
smaller is no larger, so the assembly is `Balanced`. -/
theorem special_seats_restore_balance (men women : Nat) :
    Balanced ((men + women) + specialSeats men women) (max men women) := by
  have hsuff := special_seats_suffice men women
  have htotal := special_seats_total_within_three_times men women
  constructor
  · rw [cap_iff]
    exact hsuff
  · rw [cap_iff, Nat.mul_sub_left_distrib]
    omega

/-! ## The rule in practice -/

theorem twenty_three_men_no_women_need_twelve : specialSeats 23 0 = 12 := by
  decide

theorem with_twelve_the_assembly_balances : Balanced 35 23 := by decide

theorem fifteen_men_eight_women_already_balance : specialSeats 15 8 = 0 := by
  decide

theorem sixteen_men_seven_women_need_one : specialSeats 16 7 = 1 := by decide

theorem twenty_three_is_not_enough : ¬ Balanced 23 16 := by decide

theorem twenty_four_is_enough : Balanced 24 16 := by decide

/-- 177(4): a county assembly is elected for five years. -/
def assemblyTermMonths : Nat := 5 * 12

theorem assembly_term : assemblyTermMonths = 60 := by decide

/-! ## Article 197: the same rule for every county body -/

theorem a_thirty_member_committee_caps_at_twenty : cap 30 = 20 := by decide

theorem thirty_member_committee_balances_at_twenty : Balanced 30 20 := by
  decide

theorem thirty_member_committee_rejects_twenty_one : ¬ Balanced 30 21 := by
  decide

theorem a_seven_member_committee_caps_at_four : cap 7 = 4 := by decide

theorem seven_member_committee_balances_at_four : Balanced 7 4 := by decide

theorem seven_member_committee_rejects_five : ¬ Balanced 7 5 := by decide

#eval s!"Article 177: 23 ward members with no women need {specialSeats 23 0} special seats; 15 men and 8 women need {specialSeats 15 8}"
#eval s!"Article 197: a 30-member committee caps each gender at {cap 30}; a 7-member one at {cap 7}"

end Kenya
