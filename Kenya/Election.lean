import Kenya.Constitution

/-!
# Article 138: the presidential election

Two tests decide the first round, a fresh election follows if neither is met, and
a cancelled election gets twice the runway of a runoff. `Kenya.Source` proves the
quotations; this file checks the arithmetic.

What is not modelled: who may be nominated (137), and the calendar rule in 141
that fixes the swearing-in to the first Tuesday after a stated day.
-/

namespace Kenya

/-! ## The 47 counties -/

/-- The 47 counties; each elects one senator (Article 98(1)(a)). -/
def counties : Nat := 47

theorem counties_eq_delegations : counties = countyDelegations := by decide

/-! ## Article 138(4): the two tests -/

/-- Clause (4)(a): more than half of all the votes cast. -/
abbrev HasMajority (cast forCandidate : Nat) : Prop := 2 * forCandidate > cast

/-- The fewest votes that beat `cast`: floor(cast / 2) + 1. -/
def majorityThreshold (cast : Nat) : Nat := cast / 2 + 1

theorem majority_suffices (cast : Nat) :
    HasMajority cast (majorityThreshold cast) := by
  simp only [HasMajority, majorityThreshold]
  have h := Nat.div_add_mod cast 2
  have h2 : cast % 2 < 2 := Nat.mod_lt cast (by decide)
  omega

theorem majority_is_least {cast votes : Nat} (h : HasMajority cast votes) :
    majorityThreshold cast ≤ votes := by
  simp only [HasMajority, majorityThreshold] at h ⊢
  have hq := Nat.div_add_mod cast 2
  omega

/-- The threshold is exactly "more than half". -/
theorem majority_iff (cast votes : Nat) :
    HasMajority cast votes ↔ majorityThreshold cast ≤ votes := by
  constructor
  · exact majority_is_least
  · intro h
    have hs := majority_suffices cast
    simp only [HasMajority] at hs ⊢
    simp only [majorityThreshold] at h
    omega

/-- 463 votes: 231 is half rounded down and loses, 232 wins. -/
theorem short_by_one_at_463 : ¬ HasMajority 463 231 := by decide

theorem exact_half_plus_one_at_463 : HasMajority 463 232 := by decide

/-- Clause (4)(b): at least twenty-five per cent of the votes cast in a county. -/
abbrev HasQuarter (cast got : Nat) : Prop := 4 * got ≥ cast

/-- A quarter of five votes is 1.25, so one vote is short and two suffice. -/
theorem quarter_of_five_rounds_up : HasQuarter 5 2 ∧ ¬ HasQuarter 5 1 := by decide

theorem quarter_of_a_hundred : HasQuarter 100 25 ∧ ¬ HasQuarter 100 24 := by decide

/-! ## The county spread -/

/-- One county's tally for one candidate. -/
structure CountyTally where
  cast : Nat
  got : Nat
  deriving DecidableEq, Repr

abbrev CountyTally.reached (c : CountyTally) : Prop := HasQuarter c.cast c.got

def countiesReached (ts : List CountyTally) : Nat :=
  ts.countP fun c => decide c.reached

/-- Clause (4)(b) on a complete tally: a quarter in each of more than half of the
47 counties. -/
abbrev HasSpread (ts : List CountyTally) : Prop :=
  ts.length = counties ∧ 2 * countiesReached ts > counties

/-- At least 24 counties, since 24 is the first integer above half of 47. -/
theorem spread_iff_24 {ts : List CountyTally} (hlen : ts.length = counties) :
    HasSpread ts ↔ 24 ≤ countiesReached ts := by
  simp only [HasSpread, counties] at hlen ⊢
  constructor
  · intro h
    have h2 := h.2
    omega
  · intro h
    exact ⟨hlen, by omega⟩

theorem twenty_four_counties_suffice :
    HasSpread (List.replicate 24 ⟨(4 : Nat), 1⟩ ++ List.replicate 23 ⟨4, 0⟩) := by
  decide

theorem twenty_three_counties_fall_short :
    ¬ HasSpread (List.replicate 23 ⟨(4 : Nat), 1⟩ ++ List.replicate 24 ⟨4, 0⟩) := by
  decide

/-- Clause (4): both tests, one candidate. -/
abbrev Elected (cast forCandidate : Nat) (ts : List CountyTally) : Prop :=
  HasMajority cast forCandidate ∧ HasSpread ts

/-- A majority with the spread short by one county is not election. -/
theorem majority_without_spread :
    ¬ Elected 100 51 (List.replicate 23 ⟨(4 : Nat), 1⟩ ++ List.replicate 24 ⟨4, 0⟩) := by
  decide

/-! ## Article 138(5)-(7): the fresh election -/

def greatest (ns : List Nat) : Nat := ns.foldl max 0

def removeFirst (x : Nat) : List Nat → List Nat
  | [] => []
  | y :: ys => if y == x then ys else y :: removeFirst x ys

def runnerUp (ns : List Nat) : Nat := greatest (removeFirst (greatest ns) ns)

/-- Clause (5): only the greatest and second-greatest counts contest. -/
abbrev Contests (ns : List Nat) (votes : Nat) : Prop :=
  votes = greatest ns ∨ votes = runnerUp ns

/-- Clause (6): when the lead is shared, only the leaders contest. -/
theorem tie_leaves_third_place_out : ¬ Contests [5, 5, 3] 3 := by decide

theorem tie_sends_both_leaders : Contests [5, 5, 3] 5 := by decide

/-- With a clear leader, the second-greatest contests too. -/
theorem clear_leader_sends_the_runner_up : Contests [5, 4, 4] 4 := by decide

/-- Clause (7): most votes wins, with no second majority test. -/
def RunoffWinner (ns : List Nat) : Nat := greatest ns

/-- Three candidates tied for first (clause 6 lets all three through) can
produce a runoff winner with 30 of 100 votes. -/
theorem runoff_winner_needs_no_majority :
    ¬ HasMajority 100 (RunoffWinner [30, 30, 30, 10]) := by decide

/-! ## Article 138(5), (9), (10): the clocks -/

def runoffWindow : Nat := 30

def cancellationWindow : Nat := 60

def declarationWindow : Nat := 7

def RunoffDeadline (electionDay : Nat) : Nat := electionDay + runoffWindow

def CancellationDeadline (scheduledDay : Nat) : Nat := scheduledDay + cancellationWindow

def DeclarationDeadline (electionDay : Nat) : Nat := electionDay + declarationWindow

theorem declared_before_the_runoff_is_due (d : Nat) :
    DeclarationDeadline d < RunoffDeadline d := by
  unfold DeclarationDeadline RunoffDeadline declarationWindow runoffWindow
  omega

theorem cancellation_doubles_the_runway (d : Nat) :
    RunoffDeadline d + runoffWindow = CancellationDeadline d := by
  unfold RunoffDeadline CancellationDeadline runoffWindow cancellationWindow
  omega

#eval s!"Article 138: a majority of 1000 votes is {majorityThreshold 1000}; a spread is 24 of {counties} counties"
#eval s!"Windows: runoff {runoffWindow} days, cancelled election {cancellationWindow} days, result declared {declarationWindow} days"

end Kenya
