import Kenya.Constitution

/-!
# Chapter Six: leadership and integrity

Only Article 77(3) states a figure: a retired State officer on a public pension
may hold at most two concurrent remunerative positions. The chapter's other
articles are duties and codes, not arithmetic.

What is not modelled: the code of conduct, the oath in the Third Schedule, and
the legislation Articles 79 and 80 contemplate.
-/

namespace Kenya

/-- 77(3): at most two concurrent remunerative positions. -/
def concurrentPositions : Nat := 2

theorem two_positions_are_allowed : concurrentPositions = 2 := by decide

theorem a_third_is_barred : ¬ (3 ≤ concurrentPositions) := by decide

#eval s!"Article 77: a retired State officer holds at most {concurrentPositions} concurrent remunerative positions"

end Kenya
