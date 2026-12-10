import Kenya.Structure

/-!
# Articles 65, 68 and 69: non-citizen land, land legislation and the environment

A non-citizen may hold land only on a lease, and no lease may run past
ninety-nine years. A longer grant is read down instead of being voided.
68(2)(c)(i) hands the private-land acreages to an Act of Parliament, so the
model records the delegation and no number. 69(1)(b) aims at tree cover of ten
per cent of the land area.

What is not modelled: the corporate and trust definitions in 65(3), the
legislation 65(4) contemplates, the content of the seven land laws 68 requires,
and the rest of Article 69's duties.
-/

namespace Kenya

def leaseYears : Nat := 99

/-- The lease the law reads into a grant, whatever was written. -/
def grantedLease (requested : Nat) : Nat := min requested leaseYears

theorem a_longer_grant_is_read_down : grantedLease 150 = 99 := by decide

theorem a_shorter_grant_stands : grantedLease 50 = 50 := by decide

theorem no_grant_exceeds_ninety_nine (requested : Nat) :
    grantedLease requested ≤ leaseYears := by
  unfold grantedLease
  exact Nat.min_le_right _ _

/-! ## Article 68: the land legislation and the acreages left open -/

/-- 68(2)(c)(i)-(vii): the seven matters the legislation must cover. -/
def landLegislationItems : Nat := 7

/-- 68(2)(c)(i): the acreages are delegated; the text names the matter and
prints no figure. -/
def landHoldingAcreages : Figure := .delegated .privateLandAcreages

theorem seven_land_legislation_matters : landLegislationItems = 7 := by decide

theorem the_acreages_are_delegated : landHoldingAcreages.value? = none := by decide

/-! ## Article 69(1)(b): tree cover -/

/-- 69(1)(b): ten per cent of the land area. -/
def treeCoverPercent : Nat := 10

/-- The least whole measure that meets the aim, in the area's own units. -/
def treeCoverFloor (area : Nat) : Nat := ceilDiv (10 * area) 100

theorem the_tree_floor_meets_the_aim (area : Nat) :
    10 * area ≤ 100 * treeCoverFloor area := by
  unfold treeCoverFloor
  exact ceilDiv_spec (10 * area) 100 (by decide)

theorem a_tenth_of_a_hundred_thousand : treeCoverFloor 100000 = 10000 := by decide

#eval s!"Article 65: non-citizen leases capped at {leaseYears} years; a 150-year grant becomes {grantedLease 150}"
#eval s!"Article 68: {landLegislationItems} land laws; the acreages are delegated, not stated"
#eval s!"Article 69: tree cover at {treeCoverPercent} per cent; {treeCoverFloor 100000} of 100,000 square kilometres"

end Kenya
