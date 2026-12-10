import Kenya.Representation

/-!
# Chapters Sixteen and Seventeen: amendment and enforcement

Article 255(2): a referendum needs twenty per cent turnout in at least half the
counties, and a simple majority of those voting. Article 256: a ninety-day wait
between readings, two-thirds of each House in both readings, and assent within
thirty days. Article 257: one million signatures, three months in each county
assembly, a majority of the county assemblies, and then a simple majority of
each House. Article 258, in the general provisions that follow, gives five
routes to standing to enforce the Constitution, as Article 22 does for the Bill
of Rights. `Kenya.Source` proves each figure stands in the text; this file
checks the arithmetic.

What is not modelled: which matters fall under 255(1), the verification of
signatures and the delivery of the draft Bill, the publication of the assented
Bill, and the construction rules of Chapter Seventeen beyond 258's list.
-/

namespace Kenya

/-! ## Article 255(2): the referendum -/

/-- 255(2)(a): twenty per cent of the registered voters in each county. -/
def turnoutPercent : Nat := 20

/-- 255(2)(a): at least half of the counties. -/
def countiesInHalf : Nat := ceilDiv countyDelegations 2

/-- 255(2)(b): a simple majority of the citizens voting. -/
def referendumCarries (yes total : Nat) : Prop := 2 * yes > total

instance (yes total : Nat) : Decidable (referendumCarries yes total) :=
  inferInstanceAs (Decidable (2 * yes > total))

theorem turnout_is_twenty : turnoutPercent = 20 := by decide

/-- Half of the forty-seven counties, rounded up. -/
theorem counties_in_half : countiesInHalf = 24 := by decide

theorem half_the_counties_is_a_majority :
    2 * countiesInHalf > countyDelegations := by decide

theorem fifty_one_of_a_hundred_carries : referendumCarries 51 100 := by decide

theorem an_exact_half_does_not : ¬ referendumCarries 50 100 := by decide

/-! ## Article 256: amendment by Parliament -/

/-- 256(1)(c): no second reading within ninety days of the first. -/
def secondReadingDays : Nat := 90

/-- 256(1)(d): two-thirds of all the members of each House, in both readings. -/
def amendmentVotes : Nat := ceilTwoThirds na.members

def amendmentSenateVotes : Nat := ceilTwoThirds senate.members

/-- 256(4): assent within thirty days of enactment. -/
def assentDays : Nat := 30

/-- 256(5)(a): the Commission's referendum is held within ninety days. -/
def referendumRequestDays : Nat := 90

theorem amendment_bar :
    amendmentVotes = 233 ∧ amendmentSenateVotes = 45 := by decide

theorem assent_within_thirty : assentDays = 30 := by decide

theorem the_referendum_window_matches_the_wait :
    referendumRequestDays = secondReadingDays := by decide

/-! ## Article 257: amendment by popular initiative -/

/-- 257(1): one million registered voters. -/
def initiativeVoters : Nat := 1000000

/-- 257(6): a county assembly has three months to approve. -/
def countyAssemblyMonths : Nat := 3

/-- 257(7): a majority of the county assemblies. -/
def initiativeCountyVotes : Nat := countiesInHalf

/-- 257(8): a majority of the members of each House. -/
def initiativeAssemblyVotes : Nat := majorityThreshold na.members

def initiativeSenateVotes : Nat := majorityThreshold senate.members

theorem one_million_signatures : initiativeVoters = 1000000 := by decide

theorem county_assemblies_get_three_months : countyAssemblyMonths = 3 := by decide

theorem the_county_majority_is_the_same_test :
    initiativeCountyVotes = countiesInHalf := rfl

theorem initiative_house_majorities :
    initiativeAssemblyVotes = 175 ∧ initiativeSenateVotes = 34 := by decide

/-- The popular route asks a simple majority; the parliamentary route asks two-thirds. -/
theorem the_popular_route_asks_less_of_parliament :
    initiativeAssemblyVotes < amendmentVotes := by decide

/-! ## Article 258: enforcement of this Constitution -/

/-- 258(1)-(2): the litigant, then four further routes to standing. -/
def constitutionalStandingRoutes : Nat := 5

theorem five_constitutional_standing_routes :
    constitutionalStandingRoutes = 5 := by decide

#eval s!"Article 255: {turnoutPercent} per cent in {countiesInHalf} counties, a simple majority of those voting"
#eval s!"Article 256: wait {secondReadingDays} days, pass by {amendmentVotes}, assent within {assentDays}"
#eval s!"Article 257: {initiativeVoters} signatures, {countyAssemblyMonths} months per county, majorities of {initiativeAssemblyVotes} and {initiativeSenateVotes}"
#eval s!"Article 258: {constitutionalStandingRoutes} routes to standing to enforce the Constitution"

end Kenya
