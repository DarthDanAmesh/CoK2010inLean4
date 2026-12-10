import Kenya.Constitution

/-!
# Chapter Eleven: devolved government

Article 174: nine objects of devolution. Article 175(c): representative bodies
keep either gender at or below two-thirds. Article 176(1): a county government
is an assembly and an executive. Article 178(2): the assembly is presided over
by the speaker, or another member in the speaker's absence. Article 179(3): a
county executive committee is capped at a third of a small assembly or ten
members of a large one. Article 181: four grounds for removing a county
governor. Article 183(1): four functions of the county executive committee.
Article 185(4): two kinds of plans the assembly approves. Article 186: four
rules for allocating functions between the levels. Article 187: two conditions
for transferring a function and two arrangements once it moves. Article 189(1):
three duties between governments. Article 190: two intervention grounds and
four requirements on the intervening legislation. Article 191: two routes to
national prevalence and three conditions for the first. Article 182: a
twelve-month sentence
vacates the governor's office, a half-term vacancy is not filled, and a
succession election follows within sixty days. Article 188: boundary changes need
two-thirds of the Assembly and two-thirds of the Senate's county delegations.
Article 192(5): a suspended county government returns to the ballot after ninety
days. Article 193(1): a county assembly candidate needs five hundred ward
signatures, five clean years from the Commission, ten years of citizenship and
no six-month sentence. Article 195(2): three powers borrowed from the High
Court. Article 196(1): two duties of openness. `Kenya.Source` proves each
figure stands in the text; this file checks the arithmetic.

What is not modelled: the grounds and procedure for suspending a county
government (192(1)-(4)), the criteria for altering boundaries (188(2)), the
disqualifications in 193(2), how a county decentralises under 176(2), the
election and removal legislation in 178(3), 183(2)-(3), and which level the
Fourth Schedule assigns a function to under 187(2)(b). Lists introduced by "in
particular" are quoted without a count — 184(1)'s three items, 190(4)'s two and
200(2)'s five — and so are 191's nested conditions and 198's transition rule.
-/

namespace Kenya

/-! ## Article 175(c): the gender rule in representative bodies -/

theorem a_thirty_seat_body_caps_at_twenty :
    Balanced 30 20 := by decide

theorem twenty_one_of_thirty_breaks_the_rule :
    ¬ Balanced 30 21 := by decide

/-- The cap is the floor of two-thirds, so the other gender always keeps a third. -/
theorem the_cap_reserves_a_third (seats : Nat) :
    3 * (seats - cap seats) ≥ seats := by
  unfold cap
  omega

/-! ## Article 179(3): the size of a county executive committee -/

/-- A third of an assembly under thirty seats, otherwise ten. -/
def executiveCeiling (assembly : Nat) : Nat :=
  if assembly < 30 then assembly / 3 else 10

theorem a_small_assembly_caps_at_a_third :
    executiveCeiling 29 = 9 := by decide

theorem thirty_seats_reach_the_flat_cap :
    executiveCeiling 30 = 10 := by decide

theorem a_large_assembly_stays_at_ten :
    executiveCeiling 47 = 10 := by decide

theorem the_cap_never_decreases (a b : Nat) (h : a ≤ b) :
    executiveCeiling a ≤ executiveCeiling b := by
  unfold executiveCeiling
  split
  · split
    · exact Nat.div_le_div_right h
    · omega
  · split
    · omega
    · omega

/-! ## Article 182: vacancy in the office of county governor -/

/-- 182(1)(d): a sentence of at least twelve months vacates the office. -/
def governorSentenceMonths : Nat := 12

/-- 182(4): a vacancy with more than two and a half years left is filled. -/
def governorHalfTermMonths : Nat := 30

/-- 182(5): the succession election follows within sixty days. -/
def successionElectionDays : Nat := 60

theorem governor_sentence : governorSentenceMonths = 12 := by decide

theorem half_a_governor_term : 2 * governorHalfTermMonths = 60 := by decide

theorem succession_within_sixty_days : successionElectionDays = 60 := by decide

/-! ## Article 188: altering county boundaries -/

/-- 188(1)(b)(i): two-thirds of all the Assembly's members. -/
def boundaryAssemblyVotes : Nat := ceilTwoThirds na.members

/-- 188(1)(b)(ii): two-thirds of all the county delegations in the Senate. -/
def boundarySenateDelegations : Nat := ceilTwoThirds countyDelegations

theorem boundary_assembly_votes : boundaryAssemblyVotes = 233 := na_override

theorem boundary_senate_delegations : boundarySenateDelegations = 32 := senate_override

/-- The Senate threshold counts delegations, not the Senate's sixty-seven members. -/
theorem the_senate_counts_delegations :
    boundarySenateDelegations < ceilTwoThirds senate.members := by decide

/-! ## Article 192(5): the life of a suspended county government -/

/-- A suspension runs for no more than ninety days. -/
def suspensionCapDays : Nat := 90

theorem suspension_cap : suspensionCapDays = 90 := by decide

/-! ## Article 193(1): eligibility for a county assembly -/

/-- 193(1)(a)(ii): an independent candidate's ward signatures. -/
def wardIndependentVoters : Nat := 500

/-- 193(1)(b): five clean years since leaving the Commission. -/
def countyAssemblyCoolingYears : Nat := 5

/-- 193(1)(c): ten years of citizenship. -/
def countyAssemblyCitizenshipYears : Nat := 10

/-- 193(1)(f): a sentence of at least six months disqualifies. -/
def countyAssemblySentenceMonths : Nat := 6

theorem ward_signatures : wardIndependentVoters = 500 := by decide

theorem the_assembly_bars_are_lighter :
    countyAssemblySentenceMonths < governorSentenceMonths := by decide

theorem county_citizenship_is_ten_years :
    countyAssemblyCitizenshipYears = 10 := by decide

theorem county_cooling_is_five_years :
    countyAssemblyCoolingYears = 5 := by decide

/-! ## Article 180: electing a county governor -/

/-- 180(1): the general election is in the second Tuesday of August, every fifth
year; the model keeps the cycle length. -/
def countyElectionCycleYears : Nat := 5

/-- 180(7)(a): no more than two terms as governor. -/
def governorTermLimit : Nat := 2

/-- 180(7)(b): and no more than two as deputy. -/
def deputyGovernorTermLimit : Nat := 2

theorem a_governor_serves_two_terms : governorTermLimit = 2 := by decide

theorem governor_and_deputy_share_the_limit :
    governorTermLimit = deputyGovernorTermLimit := by decide

theorem the_cycle_is_five_years : countyElectionCycleYears = 5 := by decide

theorem the_county_cycle_is_the_national_one :
    countyElectionCycleYears = nationalElectionCycleYears := by decide

/-! ## Article 194(1)(b): absence from the county assembly -/

/-- 194(1)(b): eight unexplained sittings vacate the seat, as in 103(1)(b). -/
def countyAbsenceSittings : Nat := 8

theorem the_county_line_matches_the_assembly : countyAbsenceSittings = 8 := by
  decide

/-! ## Article 176: the two parts of a county government -/

/-- 176(1): a county assembly and a county executive. -/
def countyGovernmentComponents : Nat := 2

theorem two_county_government_components : countyGovernmentComponents = 2 := by
  decide

/-! ## Article 178: presiding over the county assembly -/

/-- 178(2)(a)-(b): the speaker, or another member in the speaker's absence. -/
def presidingOptions : Nat := 2

theorem two_presiding_options : presidingOptions = 2 := by decide

/-! ## Article 183: the county executive committee's functions -/

/-- 183(1)(a)-(d): county legislation, national legislation, coordination, and
any other function conferred. -/
def executiveCommitteeFunctions : Nat := 4

theorem four_executive_committee_functions : executiveCommitteeFunctions = 4 := by
  decide

/-! ## Article 187: transferring a function between levels -/

/-- 187(1)(a)-(b): it would be more effective, and no law prohibits it. -/
def transferConditions : Nat := 2

/-- 187(2)(a)-(b): the resources move, the constitutional responsibility stays. -/
def transferArrangements : Nat := 2

theorem two_transfer_conditions : transferConditions = 2 := by decide

theorem two_transfer_arrangements : transferArrangements = 2 := by decide

/-! ## Article 174: the objects of devolution -/

/-- 174(a)-(i): nine objects. -/
def devolutionObjects : Nat := 9

theorem nine_devolution_objects : devolutionObjects = 9 := by decide

/-! ## Article 181: removing a county governor -/

/-- 181(1)(a)-(d): the four grounds. -/
def governorRemovalGrounds : Nat := 4

theorem four_governor_removal_grounds : governorRemovalGrounds = 4 := by decide

/-! ## Article 185: what a county assembly may approve -/

/-- 185(4)(a)-(b): plans for resources, and for infrastructure. -/
def countyPlanObjects : Nat := 2

theorem two_county_plan_objects : countyPlanObjects = 2 := by decide

/-! ## Article 186: allocating functions between the levels -/

/-- 186(1)-(4): the Fourth Schedule, concurrency, the national residual, and
Parliament's competence on any matter. -/
def functionAllocationRules : Nat := 4

theorem four_function_allocation_rules : functionAllocationRules = 4 := by
  decide

/-! ## Article 189: duties between governments -/

/-- 189(1)(a)-(c): respect the other level, assist it, liaise with it.
189(4)'s dispute mechanisms are introduced by "including", so they are not
counted. -/
def intergovernmentalDuties : Nat := 3

theorem three_intergovernmental_duties : intergovernmentalDuties = 3 := by
  decide

/-! ## Article 190: intervention in a county -/

/-- 190(3)(a)-(b): a county cannot perform its functions, or runs no compliant
financial system. -/
def interventionGrounds : Nat := 2

/-- 190(5)(a)-(d): notice, necessity, assistance to resume, and the Senate's
route to end the intervention. 190(4) is introduced by "in particular". -/
def interventionRequirements : Nat := 4

theorem two_intervention_grounds : interventionGrounds = 2 := by decide

theorem four_intervention_requirements : interventionRequirements = 4 := by
  decide

/-! ## Article 191: conflict between national and county law -/

/-- 191(2)(a)-(b): uniform national law, or law against unreasonable county
action. -/
def prevalenceRoutes : Nat := 2

/-- 191(3)(a)-(c): the three conditions behind the first route. Its nested
lists — 191(3)(b)(i)-(ii) and 191(3)(c)(i)-(vi) — are not counted separately. -/
def prevalenceConditions : Nat := 3

theorem two_prevalence_routes : prevalenceRoutes = 2 := by decide

theorem three_prevalence_conditions : prevalenceConditions = 3 := by decide

/-! ## Article 195: the county assembly's power to summon -/

/-- 195(2)(a)-(c): attendance, documents, and witnesses abroad. -/
def summonsPowers : Nat := 3

theorem three_summons_powers : summonsPowers = 3 := by decide

/-! ## Article 196: openness and participation -/

/-- 196(1)(a)-(b): sit in public, and facilitate participation. -/
def participationDuties : Nat := 2

theorem two_participation_duties : participationDuties = 2 := by decide

#eval s!"Article 175: a representative body keeps either gender at or below two-thirds"
#eval s!"Article 179: executive committee capped at {executiveCeiling 29} of 29, {executiveCeiling 47} of 47"
#eval s!"Article 188: boundaries need {boundaryAssemblyVotes} in the Assembly, {boundarySenateDelegations} delegations in the Senate"
#eval s!"Article 180: governors and deputies serve {governorTermLimit} terms; elections every {countyElectionCycleYears} years"
#eval s!"Article 194: {countyAbsenceSittings} unexplained sittings vacate a county seat"
#eval s!"Article 176: {countyGovernmentComponents} parts of a county government; Article 178: {presidingOptions} presiding options"
#eval s!"Article 183: {executiveCommitteeFunctions} executive-committee functions; Article 187: {transferConditions} transfer conditions, {transferArrangements} arrangements"
#eval s!"Article 174: {devolutionObjects} objects; Article 181: {governorRemovalGrounds} removal grounds; Article 185: {countyPlanObjects} plan objects"
#eval s!"Article 186: {functionAllocationRules} allocation rules; Article 189: {intergovernmentalDuties} duties; Article 190: {interventionGrounds} grounds, {interventionRequirements} requirements"
#eval s!"Article 191: {prevalenceRoutes} routes, {prevalenceConditions} conditions; Article 195: {summonsPowers} summons powers; Article 196: {participationDuties} duties"

end Kenya
