import Kenya.Constitution

/-!
# Articles 259 and 260: interpretation

An adult is eighteen, a child is under eighteen, an older member of society is
sixty, and a youth is from eighteen up to but not including thirty-five. A
financial year is twelve months. 259(5)-(6) fixes how time is counted: the
first day is excluded, the last included, and a period of six days or less
skips Sundays and public holidays. `Kenya.Source` proves each figure stands in
the text; this file checks the arithmetic.

What is not modelled: the definitions of the financial year's end (30 June),
the remaining definitions in Article 260, the rest of Article 259, and the
transitional interpretation in the Sixth Schedule.
-/

namespace Kenya

/-- 260: an adult has attained eighteen. -/
def adultAge : Nat := 18

/-- 260: a child has not attained eighteen. -/
def childAge : Nat := 18

/-- 260: an older member of society has attained sixty. -/
def olderMemberAge : Nat := 60

/-- 260: a youth has attained eighteen. -/
def youthFloor : Nat := 18

/-- 260: a youth has not attained thirty-five. -/
def youthCeiling : Nat := 35

/-- 260: a financial year is twelve months. -/
def financialYearMonths : Nat := 12

theorem adulthood_begins_where_childhood_ends :
    adultAge = childAge := by decide

theorem youth_begins_at_adulthood :
    youthFloor = adultAge := by decide

theorem the_youth_window_is_seventeen_years :
    youthCeiling - youthFloor = 17 := by decide

theorem an_older_member_is_past_youth :
    youthCeiling ≤ olderMemberAge := by decide

theorem a_financial_year_is_twelve_months :
    financialYearMonths = 12 := by decide

/-! ## Article 259(5)-(6): counting time -/

/-- 259(5): days between two events, the first excluded and the last included. -/
def daysBetween (first last : Nat) : Nat := last - first

/-- A week from Monday to the next Monday is seven days, not eight. -/
theorem a_week_is_seven_days : daysBetween 0 7 = 7 := by decide

/-- 259(6): six days or fewer. -/
def shortPeriodDays : Nat := 6

/-- Whether Sundays and public holidays count: only past the short period. -/
def countsSundays (periodDays : Nat) : Bool := periodDays > shortPeriodDays

theorem a_six_day_period_skips_sundays : countsSundays 6 = false := by decide

theorem a_seven_day_period_counts_them : countsSundays 7 = true := by decide

theorem the_short_period_ends_at_six : shortPeriodDays = 6 := by decide

#eval s!"Article 259: first day excluded, last included; {shortPeriodDays} days or fewer skip Sundays and public holidays"

#eval s!"Article 260: adult {adultAge}, child under {childAge}, older member {olderMemberAge}, youth {youthFloor} to {youthCeiling}"
#eval s!"Article 260: financial year of {financialYearMonths} months"

end Kenya
