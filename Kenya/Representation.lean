import Kenya.Election

/-!
# Chapters Seven and Eight, Part 2: the mechanics of representation

Eligibility (83, 85, 99), election petitions (87, 105), the Senate's role (96),
the party leaders (108), special county Bills (110-113), money Bills (114), the
Senate's votes (123), voting (122), the first sitting (126), and the
Parliamentary Service Commission (127).

What is not modelled: registration itself, the code of conduct, the recall
procedure in 104, and who counts as "present and voting" on a given day.
-/

namespace Kenya

/-! ## Eligibility: 83, 85, 88, 99 -/

/-- 83(1)(c): five years clear of an election offence. -/
def voterBarYears : Nat := 5

/-- 85(a): three months out of any party before standing alone. -/
def independentQuietMonths : Nat := 3

/-- 88(2)(a): five years clear of office or candidacy. -/
def commissionCoolingYears : Nat := 5

/-- 99(1)(c)(i): Assembly independents. -/
def assemblyIndependentVoters : Nat := 1000

/-- 99(1)(c)(ii): Senate independents. -/
def senateIndependentVoters : Nat := 2000

theorem senate_needs_twice_the_assembly : 2 * assemblyIndependentVoters = senateIndependentVoters := by
  decide

/-- 99(2)(c): ten years as a citizen. -/
def candidateCitizenshipYears : Nat := 10

/-- 99(2)(g): six months' sentence disqualifies. -/
def candidateSentenceMonths : Nat := 6

/-! ## Parliament: 102, 103, 105, 106, 126 -/

/-- 102(2): a wartime extension of six months at a time. -/
def wartimeExtensionMonths : Nat := 6

/-- 102(3): twelve months in total. -/
def wartimeLimitMonths : Nat := 12

theorem two_extensions_fill_the_limit :
    2 * wartimeExtensionMonths = wartimeLimitMonths := by decide

/-- 102(2): two-thirds of each House extends the term. -/
def wartimeExtensionVotes : Nat := ceilTwoThirds na.members

theorem wartime_extension_is_the_override : wartimeExtensionVotes = 233 := na_override

/-- 103(1)(b): eight unexplained sittings vacate a seat. -/
def absenceSittings : Nat := 8

/-- 105(2): a petition is decided within six months. -/
def petitionMonths : Nat := 6

/-- 106(2)(c): the Speaker is removed by two-thirds of the House. -/
def speakerRemovalVotes : Nat := ceilTwoThirds na.members

theorem speaker_removal_is_the_override : speakerRemovalVotes = 233 := na_override

theorem senate_speaker_removal :
    ceilTwoThirds senate.members = 45 := senate_override_if_members

/-- 126(2): the first sitting is within thirty days of the election. -/
def firstSittingDays : Nat := 30

/-! ## Special county Bills: 111, 112, 113 -/

/-- 111(2): the Assembly amends or vetoes by two-thirds of its members. -/
def specialBillVetoVotes : Nat := ceilTwoThirds na.members

theorem special_veto_is_the_override : specialBillVetoVotes = 233 := na_override

/-- 111(3): a failed veto sends the Bill to the President in seven days. -/
def specialBillReferDays : Nat := 7

/-- 112(2)(a): a reconsidered Bill is referred within seven days. -/
def reconsiderReferDays : Nat := 7

/-- 113(4): the mediation committee has thirty days. -/
def mediationDays : Nat := 30

theorem mediation_outlasts_the_referral :
    specialBillReferDays < mediationDays := by decide

theorem both_referral_clocks_agree : specialBillReferDays = reconsiderReferDays := by
  decide

/-- 110(5): a Bill passed by both Houses is referred to the President in the
same seven days as the special-Bill route. -/
def countyBillReferDays : Nat := 7

theorem the_county_clock_matches_the_special_bill :
    countyBillReferDays = specialBillReferDays := by decide

/-! ## Article 87: election petitions -/

/-- 87(2): twenty-eight days after the result is declared. -/
def electionPetitionDays : Nat := 28

theorem a_petition_window_is_four_weeks :
    electionPetitionDays = 4 * 7 := by decide

/-! ## Article 123: the Senate's votes -/

/-- 123(4)(a): one vote per county delegation. -/
def senateDelegationVotes : Nat := countyDelegations

theorem one_vote_per_delegation : senateDelegationVotes = 47 := by decide

/-- 123(4)(c): carried by a majority of the delegations. -/
theorem delegations_majority_is_24 :
    majorityThreshold countyDelegations = 24 := by decide

/-! ## Article 127: the Parliamentary Service Commission -/

/-- 127(2)(c): seven members appointed by Parliament. -/
def parliamentarySeats : Nat := 7

/-- 127(2)(c)(i): four from the governing parties. -/
def parliamentaryGovernment : Nat := 4

/-- 127(2)(c)(ii): three from the others. -/
def parliamentaryOpposition : Nat := 3

/-- 127(2)(d): one man and one woman from outside Parliament. -/
def parliamentaryOutside : Nat := 2

/-- Chair, the seven, and the two outside members. The vice-chair sits among
the seven. -/
def parliamentaryCommissionMembers : Nat := 1 + parliamentarySeats + parliamentaryOutside

theorem the_seven_split_four_three :
    parliamentaryGovernment + parliamentaryOpposition = parliamentarySeats := by
  decide

theorem the_commission_is_ten : parliamentaryCommissionMembers = 10 := by decide

/-- At least two of the four governing-party members must be women. -/
theorem two_women_fit_the_four : 2 ≤ parliamentaryGovernment := by decide

/-! ## Voting: 122 -/

/-- 122(1): a majority of the members present and voting, with `majorityThreshold`
as the least count that carries the House (see `Kenya.Election`). -/
theorem assembly_majority_is_175 : majorityThreshold na.members = 175 := by decide

theorem senate_majority_is_34 : majorityThreshold senate.members = 34 := by decide

/-- 122(4): the Speaker is not counted when the House reckons its members. -/
theorem the_speaker_is_not_reckoned : na.members + na.speaker = 350 := na_with_speaker

/-- Counting the Speaker would raise the Assembly's bar to 176. -/
theorem the_speaker_would_raise_the_bar :
    majorityThreshold (na.members + na.speaker) = 176 := by decide

/-! ## Article 114: what a money Bill may contain -/

/-- 114(3)(a)-(e): taxes, charges, appropriation, loans, and what is incidental. -/
def moneyBillMatters : Nat := 5

theorem five_money_bill_matters : moneyBillMatters = 5 := by decide

/-! ## Article 96: what the Senate does -/

/-- 96(1)-(4): representation, county Bills, revenue allocation, removal. -/
def senateFunctions : Nat := 4

theorem four_senate_functions : senateFunctions = 4 := by decide

/-! ## Article 109: where a Bill may go -/

/-- 109(2)-(5): any Bill in the Assembly, non-county Bills there alone, county
Bills in either House, money Bills only in the Assembly. -/
def billRoutingRules : Nat := 4

theorem four_bill_routing_rules : billRoutingRules = 4 := by decide

/-! ## Article 108: the party leaders -/

/-- 108(1): one leader of the majority party and one of the minority. -/
def partyLeaders : Nat := 2

/-- 108(4)(a)-(c): the Speaker, then the majority leader, then the minority. -/
def precedenceRanks : Nat := 1 + partyLeaders

theorem two_party_leaders : partyLeaders = 2 := by decide

theorem three_precedence_ranks : precedenceRanks = 3 := by decide

#eval s!"Article 99: independents need {assemblyIndependentVoters} voters for the Assembly, {senateIndependentVoters} for the Senate"
#eval s!"Article 122: 175 of 349 carries the Assembly, 34 of 67 the Senate"
#eval s!"Articles 111/113: veto by {specialBillVetoVotes}, referral in {specialBillReferDays} days, mediation {mediationDays} days"
#eval s!"Article 87: petitions within {electionPetitionDays} days"
#eval s!"Article 123: {senateDelegationVotes} delegations, {majorityThreshold countyDelegations} carry a question"
#eval s!"Article 114: a money Bill covers {moneyBillMatters} matters; a county's own tax is not one"
#eval s!"Article 96: {senateFunctions} Senate functions; Article 109: {billRoutingRules} routing rules for Bills"
#eval s!"Article 127: Parliamentary Service Commission {parliamentaryCommissionMembers} members, {parliamentaryGovernment}+{parliamentaryOpposition} by Parliament"
#eval s!"Article 108: {partyLeaders} party leaders, ranked after the Speaker in {precedenceRanks} places"

end Kenya
