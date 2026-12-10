import Kenya.Election

/-!
# Chapter Eight: the executive

Nominating a President (137), replacing one who dies (139) or resigns (146),
challenging an election (140), the swearing-in (141), the Deputy President
(149), the Cabinet and its dismissal (152), and suspending the DPP (158).

What is not modelled: 141's "first Tuesday" rule, which is calendar
arithmetic; who the "majority of the counties" are; and the grounds courts
read into "unable to perform".
-/

namespace Kenya

/-! ## Article 137: nomination -/

def nominatingVoters : Nat := 2000

/-- A majority of the 47 counties, counted as in `Kenya.Election`. -/
def majorityOfCounties : Nat := majorityThreshold counties

theorem twenty_four_is_a_majority : 2 * majorityOfCounties > 47 := by decide

theorem twenty_three_is_not : ¬ (2 * 23 > 47) := by decide

/-! ## Articles 139, 140, 146: replacing a President -/

/-- 139(1)(b), 146(2)(b): a fresh election within sixty days. -/
def freshElectionDays : Nat := 60

/-- 140(1): a petition is filed within seven days. -/
def petitionDays : Nat := 7

/-- 140(2): the Supreme Court decides within fourteen days. -/
def hearingDays : Nat := 14

theorem the_court_gets_longer_than_the_petitioner : petitionDays < hearingDays := by
  decide

/-- 141(2)(a): sworn in on the first Tuesday after the fourteenth day. -/
def declarationToAssumption : Nat := 14

/-- 141(2)(b): after a petition, the seventh day following judgment. -/
def judgmentToAssumption : Nat := 7

/-! ## Article 149: the Deputy President -/

def deputyNominationDays : Nat := 14

def deputyVoteDays : Nat := 60

/-- Two and a half years, in months. -/
def halfTermMonths : Nat := 30

/-- 149(2)(a): more than half a term left counts as a full term served. -/
abbrev DeemedFullTerm (monthsLeft : Nat) : Prop := 2 * monthsLeft > 60

theorem exactly_half_a_term_is_not_enough : ¬ DeemedFullTerm halfTermMonths := by
  decide

theorem a_month_more_counts_as_full : DeemedFullTerm (halfTermMonths + 1) := by
  decide

/-! ## Article 152: the Cabinet -/

def cabinetMin : Nat := 14

def cabinetMax : Nat := 22

theorem cabinet_span : cabinetMax - cabinetMin = 8 := by decide

/-- 152(6): the motion needs a quarter of all the members. -/
def dismissalMoverVotes : Nat := ceilDiv na.members 4

theorem dismissal_mover_is_88 : dismissalMoverVotes = 88 := by decide

/-- 152(7): a third of the members sends the matter to a select committee. -/
def committeeTriggerVotes : Nat := ceilDiv na.members 3

theorem committee_trigger_is_117 : committeeTriggerVotes = 117 := by decide

def selectCommitteeSize : Nat := 11

def committeeReportDays : Nat := 10

/-- 152(10): the resolution passes on a majority of all the members. -/
def dismissalVotes : Nat := majorityThreshold na.members

theorem dismissal_needs_175 : dismissalVotes = 175 := by decide

theorem mover_below_trigger_below_vote :
    dismissalMoverVotes < committeeTriggerVotes ∧
      committeeTriggerVotes < dismissalVotes := by
  decide

/-! ## Article 158: the Director of Public Prosecutions -/

def dppSuspensionDays : Nat := 14

def dppAdvocateYears : Nat := 15

#eval s!"Article 137: {nominatingVoters} voters in each of {majorityOfCounties} counties"
#eval s!"Article 141: sworn in on the first Tuesday after day {declarationToAssumption}, or the day after a {judgmentToAssumption}-day wait"
#eval s!"Article 152: {cabinetMin}-{cabinetMax} Secretaries; mover {dismissalMoverVotes}, committee at {committeeTriggerVotes}, dismissal at {dismissalVotes}"

end Kenya
