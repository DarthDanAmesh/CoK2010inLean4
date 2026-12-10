import Kenya.Constitution

/-!
# Articles 65 and 69: non-citizen land and the environment

A non-citizen may hold land only on a lease, and no lease may run past
ninety-nine years. A longer grant is read down instead of being voided.
69(1)(b) aims at tree cover of ten per cent of the land area.

What is not modelled: the corporate and trust definitions in 65(3), the
legislation 65(4) contemplates, and the rest of Article 69's duties.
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
#eval s!"Article 69: tree cover at {treeCoverPercent} per cent; {treeCoverFloor 100000} of 100,000 square kilometres"

end Kenya
