import Kenya.Constitution

/-!
# Article 260: interpretation

An adult is eighteen, a child is under eighteen, an older member of society is
sixty, and a youth is from eighteen up to but not including thirty-five. A
financial year is twelve months. `Kenya.Source` proves each figure stands in the
text; this file checks the arithmetic.

What is not modelled: the definition of the financial year's end (30 June), the
remaining definitions in Article 260, and the transitional interpretation in the
Sixth Schedule.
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

#eval s!"Article 260: adult {adultAge}, child under {childAge}, older member {olderMemberAge}, youth {youthFloor} to {youthCeiling}"
#eval s!"Article 260: financial year of {financialYearMonths} months"

end Kenya
