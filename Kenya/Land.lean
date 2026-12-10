import Kenya.Constitution

/-!
# Article 65: land held by non-citizens

A non-citizen may hold land only on a lease, and no lease may run past
ninety-nine years. A longer grant is read down instead of being voided.

What is not modelled: the corporate and trust definitions in clause (3), and
the legislation clause (4) contemplates.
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

#eval s!"Article 65: non-citizen leases capped at {leaseYears} years; a 150-year grant becomes {grantedLease 150}"

end Kenya
