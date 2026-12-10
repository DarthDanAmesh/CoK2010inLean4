import Kenya.Election

/-!
# Chapter Seven, Part 2: the mechanics of representation

Eligibility (83, 85, 99), the electoral commission's cooling-off (88), the
life of a Parliament (102, 103), election petitions (105), the Speaker (106),
special county Bills (111-113), voting (122) and the first sitting (126).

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

#eval s!"Article 99: independents need {assemblyIndependentVoters} voters for the Assembly, {senateIndependentVoters} for the Senate"
#eval s!"Article 122: 175 of 349 carries the Assembly, 34 of 67 the Senate"
#eval s!"Articles 111/113: veto by {specialBillVetoVotes}, referral in {specialBillReferDays} days, mediation {mediationDays} days"

end Kenya
