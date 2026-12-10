import Kenya.Constitution

/-!
# Articles 144 and 145: removal of the President

An incapacity motion needs a quarter of the Assembly, an impeachment motion a
third. The tribunal in 144(3) has five members and reports in fourteen days;
the Senate's special committee in 145(3)-(4) has eleven and reports in ten.
`Kenya.Source` proves each figure stands in the text; this file checks the
thresholds and the clocks.

What is not modelled: the Deputy Chief Justice's fallback in 144(4), the
substitute nominator in 144(5), the Senate's hearing in 145(6), and the grounds
in 145(1)(a)-(c), which are conditions on courts and the Senate, not arithmetic.
The clocks are sequences of deadlines, not dates.
-/

namespace Kenya

/-! ## Least whole numbers for "at least a share" -/

/-- `ceilDiv a b` is the least `k` with `a ≤ b * k`. -/
theorem ceilDiv_is_least {a b k : Nat} (hb : 0 < b) (h : a ≤ b * k) :
    ceilDiv a b ≤ k := by
  unfold ceilDiv
  split
  · rename_i hmod
    have hm : b * (a / b) = a := by
      have := Nat.div_add_mod a b
      omega
    have hle : b * (a / b) ≤ b * k := by omega
    simpa using Nat.le_of_mul_le_mul_left hle hb
  · rename_i hmod
    have hbk : a < b * k := by
      rcases Nat.lt_or_ge a (b * k) with hlt | hge
      · exact hlt
      · have heq : a = b * k := by omega
        exact absurd (Nat.mod_eq_zero_of_dvd ⟨k, by omega⟩) hmod
    have := Nat.div_lt_of_lt_mul hbk
    omega

/-! ## Article 144: incapacity -/

/-- A quarter of the Assembly moves an investigation (144(1)). -/
def incapacityMover : Nat := ceilDiv na.members 4

theorem incapacity_mover : incapacityMover = 88 := by decide

theorem incapacity_mover_covers_the_house : 4 * incapacityMover ≥ na.members := by
  decide

theorem eighty_seven_does_not : 4 * 87 < na.members := by decide

theorem incapacity_mover_is_least {k : Nat} (h : na.members ≤ 4 * k) :
    incapacityMover ≤ k :=
  ceilDiv_is_least (by decide) h

/-- A majority of the Assembly supports the motion (144(2)). -/
def incapacitySupport : Nat := na.members / 2 + 1

theorem incapacity_support : incapacitySupport = 175 := by decide

theorem incapacity_support_is_least {k : Nat} (h : 2 * k > na.members) :
    incapacitySupport ≤ k := by
  have h349 : na.members = 349 := na_members
  have hs : incapacitySupport = 175 := incapacity_support
  omega

theorem mover_is_below_support : incapacityMover < incapacitySupport := by decide

/-- 144(4): three medics, one advocate, and the President's nominee. -/
def tribunalSize : Nat := 3 + 1 + 1

theorem tribunal_size : tribunalSize = 5 := by decide

theorem tribunal_includes_the_presidents_member : tribunalSize - 3 - 1 = 1 := by
  decide

/-! ## Article 145: impeachment -/

/-- A third of the Assembly moves an impeachment (145(1)). -/
def impeachmentMover : Nat := ceilDiv na.members 3

theorem impeachment_mover : impeachmentMover = 117 := by decide

theorem impeachment_mover_covers_the_house : 3 * impeachmentMover ≥ na.members := by
  decide

theorem a_hundred_and_sixteen_does_not : 3 * 116 < na.members := by decide

theorem impeachment_mover_is_least {k : Nat} (h : na.members ≤ 3 * k) :
    impeachmentMover ≤ k :=
  ceilDiv_is_least (by decide) h

/-- Two-thirds of the Assembly supports the motion (145(2)). -/
theorem impeachment_assembly_vote : ceilTwoThirds na.members = 233 := na_override

theorem impeachment_assembly_is_least {k : Nat} (h : 3 * k ≥ 2 * na.members) :
    233 ≤ k :=
  na_override_least h

/-- Two-thirds of the Senate upholds a charge (145(7)). -/
theorem senate_uphold : ceilTwoThirds senate.members = 45 := senate_override_if_members

theorem senate_uphold_is_least {k : Nat} (h : 3 * k ≥ 2 * senate.members) :
    45 ≤ k := by
  have h67 : senate.members = 67 := senate_members
  omega

/-- 145(3)(b): a special committee of eleven senators. -/
def committeeSize : Nat := 11

theorem committee_fits : committeeSize < senate.members := by decide

/-! ## The clocks -/

def noticeDays : Nat := 2

def appointDays : Nat := 7

def conveneDays : Nat := 7

def tribunalReportDays : Nat := 14

def tableDays : Nat := 7

def senateReportDays : Nat := 10

theorem notice_before_appointment : noticeDays < appointDays := by decide

theorem appointment_before_report : appointDays < tribunalReportDays := by decide

theorem report_then_table : tribunalReportDays + tableDays = 21 := by decide

theorem convening_before_report : conveneDays < senateReportDays := by decide

/-- Speaker informs, Chief Justice appoints, tribunal reports, Speaker tables. -/
def incapacityClock : Nat := noticeDays + appointDays + tribunalReportDays + tableDays

/-- Speaker informs, Senate meets, committee reports. -/
def impeachmentClock : Nat := noticeDays + conveneDays + senateReportDays

theorem incapacity_takes_thirty_days : incapacityClock = 30 := by decide

theorem impeachment_takes_nineteen_days : impeachmentClock = 19 := by decide

theorem impeachment_route_is_faster : impeachmentClock < incapacityClock := by decide

#eval s!"Removal: incapacity mover {incapacityMover} of {na.members}, support {incapacitySupport}; impeachment mover {impeachmentMover}, Assembly {ceilTwoThirds na.members}, Senate {ceilTwoThirds senate.members}"
#eval s!"Removal clocks: incapacity {incapacityClock} days, impeachment {impeachmentClock} days; tribunal {tribunalSize}, committee {committeeSize}"

end Kenya
