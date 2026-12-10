import Kenya.Structure

/-!
# Articles 62, 63, 65, 68 and 69: public and community land, non-citizen land, land legislation and the environment

62 classifies public land in fourteen ways: five (62(1)(a)-(e)) held by a
county government, eight (62(1)(f)-(m)) by the national government, and one
(62(1)(n)) left to an Act. 63 classifies community land in four ways, three of
them within clause (2)(d). A non-citizen may hold land only on a lease, and no
lease may run past ninety-nine years; a longer grant is read down instead of
being voided. 68(2)(c)(i) hands the private-land acreages to an Act of
Parliament, so the model records the delegation and no number. 69(1)(b) aims at
tree cover of ten per cent of the land area.

What is not modelled: the corporate and trust definitions in 65(3), the
legislation 65(4) contemplates, the content of the seven land laws 68 requires,
the disposal terms 62(4) and 63(4) leave to legislation, and the rest of
Article 69's duties.
-/

namespace Kenya

/-! ## Article 62: the public-land classification -/

/-- 62(1)(a)-(n): fourteen categories, printed as letters, never as a numeral. -/
def publicLandCategories : Nat := 14

/-- 62(2): 62(1)(a), (c), (d), (e) and, with an exception, (b). -/
def countyHeldCategories : Nat := 5

/-- 62(3): 62(1)(f) to (m). -/
def nationalHeldCategories : Nat := 8

/-- 62(1)(n): whatever else an Act declares public land; 62(2)-(3) assign it
to neither level. -/
def actDeclaredCategories : Nat := 1

theorem fourteen_public_land_categories : publicLandCategories = 14 := by
  decide

theorem the_public_land_split :
    countyHeldCategories + nationalHeldCategories + actDeclaredCategories
      = publicLandCategories := by decide

/-! ## Article 63: the community-land classification -/

/-- 63(2)(a)-(d): four sources of community land. -/
def communityLandCategories : Nat := 4

/-- 63(2)(d)(i)-(iii): forests, shrines and grazing; ancestral land; trust land. -/
def communityLandHeldKinds : Nat := 3

theorem four_community_land_categories : communityLandCategories = 4 := by
  decide

theorem three_community_land_held_kinds : communityLandHeldKinds = 3 := by
  decide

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
#eval s!"Article 62: {publicLandCategories} public-land categories; {countyHeldCategories} county, {nationalHeldCategories} national, {actDeclaredCategories} left to an Act"
#eval s!"Article 63: {communityLandCategories} community-land categories, {communityLandHeldKinds} kinds under clause (2)(d)"
#eval s!"Article 68: {landLegislationItems} land laws; the acreages are delegated, not stated"
#eval s!"Article 69: tree cover at {treeCoverPercent} per cent; {treeCoverFloor 100000} of 100,000 square kilometres"

end Kenya
