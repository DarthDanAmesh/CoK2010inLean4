import Kenya.Constitution

/-!
# Article 261 and the Fifth Schedule: the legislative clock

Parliament must pass the laws this Constitution requires within the periods the
Fifth Schedule states, may buy one more year once, and starts again after a
dissolution. `Kenya.Source` proves each row stands in the PDF; this file counts
the rows and dates them.
-/

namespace Kenya

/-! ## The table of deadlines -/

structure Item where
  /-- The row's title, as printed. -/
  title : String
  /-- The period in months; the table's years are counted as twelve months. -/
  months : Nat
  deriving DecidableEq, Repr

/-- The Fifth Schedule in table order. -/
def schedule : List Item := scheduleRows.map fun (t, m) => ⟨t, m⟩

def count : Nat := schedule.length

theorem count_eq : count = 49 := by decide

/-- Rows that give this many months. -/
def countWith (m : Nat) : Nat := schedule.countP fun i => i.months == m

theorem one_year : countWith 12 = 16 := by decide
theorem eighteen_months : countWith 18 = 5 := by decide
theorem two_years : countWith 24 = 9 := by decide
theorem three_years : countWith 36 = 4 := by decide
theorem four_years : countWith 48 = 8 := by decide
theorem five_years : countWith 60 = 7 := by decide

/-- No row falls outside the six periods the table uses, so the counts above are
the whole distribution. -/
theorem periods_are_stated :
    schedule.all (fun i =>
      i.months == 12 || i.months == 18 || i.months == 24 ||
      i.months == 36 || i.months == 48 || i.months == 60) = true := by decide

theorem counts_add_up :
    countWith 12 + countWith 18 + countWith 24 + countWith 36 + countWith 48 +
      countWith 60 = count := by decide

/-- The longest period in the table, in months. -/
def longest : Nat := schedule.foldl (fun acc i => max acc i.months) 0

theorem longest_eq : longest = 60 := by decide

theorem all_within_five_years :
    schedule.all (fun i => i.months ≤ 60) = true := by decide

/-! ## Article 261(2)-(3): one extension, of one year, once -/

/-- The clock for one scheduled matter: the table's months, whether the once-only
year has been used, and how many Parliaments have run it. -/
structure Clock where
  base : Nat
  used : Bool := false
  rounds : Nat := 1
  deriving DecidableEq, Repr

def Clock.deadline (c : Clock) : Nat := c.base + if c.used then 12 else 0

def Clock.extend (c : Clock) : Clock := { c with used := true }

theorem extend_gives_a_year (c : Clock) : c.extend.deadline = c.base + 12 := by
  simp [Clock.deadline, Clock.extend]

/-- Clause (3)(a): a second extension adds no time beyond the first. -/
theorem no_second_year (c : Clock) : c.extend.extend.deadline = c.base + 12 := by
  simp [Clock.deadline, Clock.extend]

/-- Even the longest item, extended, ends within six years. -/
theorem deadline_within_six_years (c : Clock) (h : c.base ≤ 60) :
    c.deadline ≤ 72 := by
  unfold Clock.deadline
  split <;> omega

/-- The longest item, extended, is exactly the six-year bound. -/
theorem longest_extended :
    ({ base := longest, used := true } : Clock).deadline = 72 := by decide

/-- Clause (8)-(9): a dissolution restarts the periods from the new term, and the
once-only year is available again. -/
def Clock.restart (c : Clock) : Clock := ⟨c.base, false, c.rounds + 1⟩

theorem restart_rearms (c : Clock) : c.restart.extend.deadline = c.base + 12 := by
  simp [Clock.deadline, Clock.extend, Clock.restart]

theorem restart_same_base (c : Clock) : c.restart.base = c.base := rfl

theorem restart_counts (c : Clock) : c.restart.rounds = c.rounds + 1 := rfl

/-- Clause (2) counts all members: two-thirds of 349 is 233, one more than the 232
the gender cap allows of one gender. -/
theorem extension_needs_233 : ceilTwoThirds na.members = cap na.members + 1 := by
  decide

/-! ## Article 263: when the Constitution came into force -/

/-- Promulgation, or fourteen days after the Gazette notice of the referendum
result, whichever is earlier. -/
def effectiveDate (promulgation gazette : Nat) : Nat :=
  if promulgation ≤ gazette + 14 then promulgation else gazette + 14

theorem effective_on_promulgation (p g : Nat) (h : p ≤ g + 14) :
    effectiveDate p g = p := by
  unfold effectiveDate
  split <;> omega

theorem effective_after_gazette (p g : Nat) (h : g + 14 ≤ p) :
    effectiveDate p g = g + 14 := by
  unfold effectiveDate
  split <;> omega

#eval s!"Fifth Schedule: {count} items, longest {longest} months; 12m x{countWith 12}, 18m x{countWith 18}, 24m x{countWith 24}, 36m x{countWith 36}, 48m x{countWith 48}, 60m x{countWith 60}"
#eval s!"Latest deadline after the once-only year: {({ base := longest, used := true } : Clock).deadline} months"

end Kenya
