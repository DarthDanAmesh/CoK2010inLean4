import Kenya.Constitution

/-!
# Article 15: registration as a citizen

Marriage and residence both run seven years. The model counts whole years;
it does not decide what counts as continuous residence, which the text leaves
to an Act of Parliament.

What is not modelled: adoption (clause 3), the conditions Parliament may
impose (clause 4), and the effective-date savings in clause 5.
-/

namespace Kenya

/-- Clause (1): seven years of marriage to a citizen. -/
def marriageYears : Nat := 7

/-- Clause (2): seven years of continuous residence. -/
def residenceYears : Nat := 7

theorem both_paths_are_seven_years : marriageYears = residenceYears := by decide

/-- Years to months, as the model counts time. -/
def monthsFor (years : Nat) : Nat := 12 * years

theorem seven_years_is_eighty_four_months : monthsFor marriageYears = 84 := by decide

/-- Six years and eleven months falls short of the marriage period. -/
theorem eleven_months_short : monthsFor 6 + 11 < monthsFor marriageYears := by decide

#eval s!"Article 15: registration after {marriageYears} years of marriage or {residenceYears} of residence, i.e. {monthsFor marriageYears} months"

end Kenya
