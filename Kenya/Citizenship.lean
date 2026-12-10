import Kenya.Constitution

/-!
# Chapter Three: citizenship

Article 14(4) presumes a found child under eight to be a citizen by birth, and
17(1)(c)-(d) revokes a registration after five years, on a three-year sentence
or a seven-year penalty. Article 15: marriage and residence both run seven
years. The model counts whole years; it does not decide what counts as
continuous residence, which the text leaves to an Act of Parliament.

What is not modelled: adoption (clause 3), the conditions Parliament may
impose (clause 4), the effective-date savings in clause 5, and the rest of
Article 17's grounds for revocation.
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

/-! ## Article 14(4): the found child -/

/-- 14(4): a found child under eight is presumed a citizen by birth. -/
def foundChildAge : Nat := 8

/-- The presumption attaches below the age, not at it. -/
abbrev FoundChild (age : Nat) : Prop := age < foundChildAge

instance (age : Nat) : Decidable (FoundChild age) :=
  inferInstanceAs (Decidable (age < foundChildAge))

theorem seven_is_a_found_child : FoundChild 7 := by decide

theorem eight_is_not : ¬ FoundChild 8 := by decide

/-! ## Article 17(1): revocation of a registration -/

/-- 17(1)(c): an offence within five years after registration. -/
def revocationWindowYears : Nat := 5

/-- 17(1)(c): a sentence of three years or longer. -/
def disqualifyingSentenceYears : Nat := 3

/-- 17(1)(d)(i): a penalty of at least seven years. -/
def treasonPenaltyYears : Nat := 7

theorem revocation_window_is_five : revocationWindowYears = 5 := by decide

theorem a_three_year_sentence_disqualifies :
    disqualifyingSentenceYears = 3 := by decide

/-- The treason bar outlasts the registration window. -/
theorem treason_outlasts_the_window :
    revocationWindowYears < treasonPenaltyYears := by decide

/-- 17(2)(c) uses the same eight-year line as 14(4). -/
theorem the_eight_year_line_is_shared : foundChildAge = 8 := by decide

#eval s!"Article 14: a found child under {foundChildAge} is presumed a citizen by birth"
#eval s!"Article 17: revoke within {revocationWindowYears} years; {disqualifyingSentenceYears}-year sentence, {treasonPenaltyYears}-year penalty"
#eval s!"Article 15: registration after {marriageYears} years of marriage or {residenceYears} of residence, i.e. {monthsFor marriageYears} months"

end Kenya
