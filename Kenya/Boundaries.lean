import Kenya.Constitution

/-!
# Article 89: constituencies and their boundaries

290 constituencies, reviewed every eight to twelve years and completed twelve
months before an election, each within 30 or 40 per cent of the population
quota. `Kenya.Source` proves each figure stands in the text; this file checks
the margins and the clocks.

What is not modelled: clause (7)'s duty to consult and to approach the quota
"progressively", clause (9)'s coming into effect on dissolution, and whether a
given map satisfies clause (5)'s "as nearly as possible". The margins below are
the outer bounds clause (6) allows, not a test of any actual boundary.
`populationQuota` is plain integer division; the text gives no rounding rule.
-/

namespace Kenya

/-! ## The 290 seats -/

def constituencyCount : Nat := 290

theorem constituency_count : constituencyCount = na.constituencies := by decide

/-! ## Review every eight to twelve years -/

def reviewGapMinYears : Nat := 8

def reviewGapMaxYears : Nat := 12

def reviewGapMinMonths : Nat := reviewGapMinYears * 12

def reviewGapMaxMonths : Nat := reviewGapMaxYears * 12

theorem gap_in_months : reviewGapMinMonths = 96 ∧ reviewGapMaxMonths = 144 := by
  decide

theorem max_gap_is_four_years_longer :
    reviewGapMaxYears - reviewGapMinYears = 4 := by decide

/-- 89(2): a review must be finished twelve months before an election. -/
def completionLeadMonths : Nat := 12

def Timely (completed election : Nat) : Prop :=
  completed + completionLeadMonths ≤ election

theorem twelve_months_is_timely (c : Nat) : Timely c (c + 12) := by
  simp [Timely, completionLeadMonths]

theorem eleven_months_is_late (c : Nat) : ¬ Timely c (c + 11) := by
  simp [Timely, completionLeadMonths]

/-- 89(4): an election within twelve months of a completed review keeps the
old boundaries for that election. -/
def KeepsOldBoundaries (completed election : Nat) : Prop :=
  election < completed + completionLeadMonths

theorem a_year_away_brings_new_boundaries (c : Nat) :
    ¬ KeepsOldBoundaries c (c + 12) := by
  simp [KeepsOldBoundaries, completionLeadMonths]

theorem next_month_still_uses_old_boundaries (c : Nat) :
    KeepsOldBoundaries c (c + 1) := by
  simp [KeepsOldBoundaries, completionLeadMonths]

/-! ## The margins of clause (6) -/

def citiesMargin : Nat := 40

def otherMargin : Nat := 30

theorem sparsely_populated_gets_the_wider_margin :
    otherMargin < citiesMargin := by decide

/-- Inhabitants within `margin` per cent of the quota, above and below. -/
abbrev WithinMargin (quota inhabitants margin : Nat) : Prop :=
  100 * inhabitants ≤ (100 + margin) * quota ∧
    (100 - margin) * quota ≤ 100 * inhabitants

theorem thirty_per_cent_is_within_forty (q p : Nat)
    (h : WithinMargin q p otherMargin) : WithinMargin q p citiesMargin := by
  simp only [WithinMargin, otherMargin, citiesMargin] at h ⊢
  omega

theorem forty_per_cent_upper_edge :
    WithinMargin 100 140 citiesMargin ∧ ¬ WithinMargin 100 141 citiesMargin := by
  decide

theorem forty_per_cent_lower_edge :
    WithinMargin 100 60 citiesMargin ∧ ¬ WithinMargin 100 59 citiesMargin := by
  decide

theorem thirty_per_cent_upper_edge :
    WithinMargin 100 130 otherMargin ∧ ¬ WithinMargin 100 131 otherMargin := by
  decide

theorem thirty_per_cent_lower_edge :
    WithinMargin 100 70 otherMargin ∧ ¬ WithinMargin 100 69 otherMargin := by
  decide

/-! ## The population quota, 89(12) -/

def populationQuota (inhabitants constituencies : Nat) : Nat :=
  inhabitants / constituencies

theorem quota_is_a_floor (n u : Nat) : u * populationQuota n u ≤ n := by
  unfold populationQuota
  exact Nat.mul_div_le n u

theorem quota_within_one (n u : Nat) (h : 0 < u) :
    n < u * (populationQuota n u + 1) := by
  unfold populationQuota
  have hr := Nat.mod_lt n h
  have hm := Nat.div_add_mod n u
  rw [Nat.mul_add, Nat.mul_one]
  omega

/-! ## Review in court, 89(11) -/

def filingWindowDays : Nat := 30

def determinationWindowMonths : Nat := 3

def determinationWindowDays : Nat := 30 * determinationWindowMonths

theorem determination_outlasts_filing :
    filingWindowDays < determinationWindowDays := by decide

#eval s!"Article 89: {constituencyCount} constituencies; review gap {reviewGapMinMonths}-{reviewGapMaxMonths} months"
#eval s!"Article 89: margins {citiesMargin}% cities, {otherMargin}% elsewhere; file within {filingWindowDays} days, decide within {determinationWindowMonths} months"

end Kenya
