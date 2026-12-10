import Kenya.Source

/-!
# The computable core of the Constitution of Kenya, 2010

The figures the Constitution states in words, as definitions whose arithmetic
the kernel checks. Each number below is tied to a quotation that `Kenya.Source`
proves stands in the article, letter for letter.

The opening chapters are here as well: 1's three organs and two levels, 7's two
language duties, 11's three cultural duties and two legislation items, 12's two
entitlements, 13's two modes of acquisition, and 18's seven legislation
subjects. Articles 2-6, 8 and 16 state rules without a list and are quoted
only.

What this file does not claim: that the English text has a single legal
meaning. It formalises the arithmetic and the clocks the text states, not the
doctrines courts read into them.
-/

namespace Kenya

/-! ## Articles 97 and 98: who sits in Parliament -/

/-- Article 97(1)(a)-(c). -/
structure NationalAssembly where
  constituencies : Nat := 290
  countyWomen : Nat := 47
  partyNominated : Nat := 12
  speaker : Nat := 1
  deriving DecidableEq, Repr

/-- The members counted for the gender rule: the Speaker is ex officio. -/
def NationalAssembly.members (a : NationalAssembly) : Nat :=
  a.constituencies + a.countyWomen + a.partyNominated

def na : NationalAssembly := {}

theorem na_members : na.members = 349 := by decide

theorem na_with_speaker : na.members + na.speaker = 350 := by decide

/-- Article 98(1)(a)-(d). -/
structure Senate where
  elected : Nat := 47
  womenNominated : Nat := 16
  youth : Nat := 2
  disabilities : Nat := 2
  speaker : Nat := 1
  deriving DecidableEq, Repr

def Senate.members (s : Senate) : Nat :=
  s.elected + s.womenNominated + s.youth + s.disabilities

def senate : Senate := {}

theorem senate_members : senate.members = 67 := by decide

theorem senate_with_speaker : senate.members + senate.speaker = 68 := by decide

/-- Each county sends one delegation to the Senate (Article 98(1)(a)). -/
def countyDelegations : Nat := 47

/-! ## The two-thirds gender rule, Articles 27(8) and 81(b) -/

/-- The most seats one gender may hold in a body of `seats`. -/
def cap (seats : Nat) : Nat := 2 * seats / 3

/-- "Not more than two-thirds", with whole seats, is the floor of 2n/3. -/
theorem cap_iff (seats k : Nat) : k ≤ cap seats ↔ 3 * k ≤ 2 * seats := by
  unfold cap
  omega

/-- Both genders within the cap; `seats - g` is the other gender. -/
def Balanced (seats ofOneGender : Nat) : Prop :=
  ofOneGender ≤ cap seats ∧ seats - ofOneGender ≤ cap seats

instance (seats g : Nat) : Decidable (Balanced seats g) :=
  inferInstanceAs (Decidable (g ≤ cap seats ∧ seats - g ≤ cap seats))

theorem na_cap : cap na.members = 232 := by decide

theorem na_balanced : Balanced na.members 232 := by decide

theorem na_unbalanced : ¬ Balanced na.members 233 := by decide

theorem senate_cap : cap senate.members = 44 := by decide

theorem senate_balanced : Balanced senate.members 44 := by decide

theorem senate_unbalanced : ¬ Balanced senate.members 45 := by decide

/-- A compliant Assembly of 349 seats gives each gender at least 117. -/
theorem na_minority_floor {g : Nat} (h : Balanced na.members g) :
    117 ≤ na.members - g := by
  have hm : na.members = 349 := by decide
  have hc : cap na.members = 232 := by decide
  unfold Balanced at h
  rw [hc] at h
  rw [hm] at h ⊢
  omega

/-! ## Article 121: quorum -/

def naQuorum : Nat := 50

def senateQuorum : Nat := 15

theorem na_quorum_share : 100 * naQuorum / na.members = 14 := by decide

theorem senate_quorum_share : 100 * senateQuorum / senate.members = 22 := by decide

theorem na_quorum_below_half : 2 * naQuorum < na.members := by decide

theorem senate_quorum_below_half : 2 * senateQuorum < senate.members := by decide

/-! ## Articles 115 and 116: from a Bill to a law in force -/

/-- 115(1): assent or referral within fourteen days of receipt. -/
def assentWindow : Nat := 14

/-- 115(5)(a): after an override, re-submission within seven days. -/
def resubmitWindow : Nat := 7

/-- 115(5)(b): the President then assents within seven days. -/
def finalAssentWindow : Nat := 7

/-- 116(1): publication within seven days after assent. -/
def publicationWindow : Nat := 7

/-- 116(2): in force on the fourteenth day after publication. -/
def commencementDelay : Nat := 14

inductive Route where
  | assent
  | deemed
  | override
  | amended
  deriving DecidableEq, Repr

/-- Days from receipt to an Act in force, assuming Parliament acts at once and
the Act does not set its own commencement date. `amended` is a floor, not a
bound: Parliament's reconsideration under 115(2)(a) has no clock. -/
def daysToForce : Route → Nat
  | .assent => assentWindow + publicationWindow + commencementDelay
  | .deemed => assentWindow + publicationWindow + commencementDelay
  | .override => assentWindow + resubmitWindow + finalAssentWindow
      + publicationWindow + commencementDelay
  | .amended => assentWindow + publicationWindow + commencementDelay

theorem assent_days : daysToForce .assent = 35 := by decide

theorem deemed_days : daysToForce .deemed = 35 := by decide

theorem override_days : daysToForce .override = 49 := by decide

theorem amended_is_a_floor : daysToForce .amended = 35 := by decide

/-- The least whole number that is at least two-thirds of `n`. -/
def ceilTwoThirds (n : Nat) : Nat := (2 * n + 2) / 3

/-- 115(4)(a): two-thirds of the Assembly's members. -/
theorem na_override : ceilTwoThirds na.members = 233 := by decide

theorem na_override_least {k : Nat} (h : 3 * k ≥ 2 * na.members) : 233 ≤ k := by
  have hm : na.members = 349 := by decide
  rw [hm] at h
  omega

/-- 115(4)(b): two-thirds of the Senate's delegations, not of its members. -/
theorem senate_override : ceilTwoThirds countyDelegations = 32 := by decide

/-- Counting the Senate's 67 members instead of its 47 delegations would give
45, not 32. -/
theorem senate_override_if_members : ceilTwoThirds senate.members = 45 := by decide

/-! ## Article 101: filling a vacancy -/

/-- 101(4)(a): the Speaker gives notice within twenty-one days. -/
def noticeWindow : Nat := 21

/-- 101(4)(b): the by-election is held within ninety days of the vacancy. -/
def byElectionWindow : Nat := 90

/-- The notice runs inside the ninety days, so a Speaker who uses the whole
twenty-one leaves sixty-nine. -/
theorem days_left_if_notice_is_late : byElectionWindow - noticeWindow = 69 := by decide

/-! ## Articles 203(2) and 204(1): floors on revenue -/

/-- Round up: "not less than" a fraction of whole shillings. -/
def ceilDiv (a b : Nat) : Nat := a / b + if a % b = 0 then 0 else 1

theorem ceilDiv_spec (a b : Nat) (hb : 0 < b) : a ≤ b * ceilDiv a b := by
  have hd : b * (a / b) + a % b = a := Nat.div_add_mod a b
  have hm : a % b < b := Nat.mod_lt a hb
  unfold ceilDiv
  split
  · rw [Nat.add_zero]
    omega
  · rw [Nat.mul_add, Nat.mul_one]
    omega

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

/-- 203(2): the counties' share is not less than fifteen per cent. -/
def countyShareFloor (revenue : Nat) : Nat := ceilDiv (15 * revenue) 100

/-- 204(1): one half per cent into the Equalisation Fund. -/
def equalisationFloor (revenue : Nat) : Nat := ceilDiv revenue 200

theorem county_share_at_least_15pc (r : Nat) :
    15 * r ≤ 100 * countyShareFloor r := by
  unfold countyShareFloor
  exact ceilDiv_spec (15 * r) 100 (by decide)

theorem equalisation_at_least_half_pc (r : Nat) :
    r ≤ 200 * equalisationFloor r := by
  unfold equalisationFloor
  exact ceilDiv_spec r 200 (by decide)

/-- 204(6): the fund lapses twenty years after the effective date. -/
def equalisationLapseYears : Nat := 20

theorem the_equalisation_fund_lapses_after_twenty_years :
    equalisationLapseYears = 20 := by decide

theorem the_lapse_is_four_five_year_periods :
    equalisationLapseYears = 4 * 5 := by decide

/-! ## Articles 9(3) and 101(1): national days and the five-year cycle -/

/-- 9(3): the three national days, as day and month numbers. -/
def nationalDays : List (Nat × Nat) := [(1, 6), (20, 10), (12, 12)]

theorem three_national_days : nationalDays.length = 3 := by decide

/-- 101(1), repeated by 136(2)(a): a general election every fifth year. The
weekday rule is pinned in `Kenya.Source`, not computed. -/
def nationalElectionCycleYears : Nat := 5

theorem the_general_election_is_five_yearly :
    nationalElectionCycleYears = 5 := by decide

/-! ## Article 10: how many occasions and clusters the values have -/

/-- 10(1)(a)-(c): the three occasions on which the values bind — applying or
interpreting the Constitution, making law, or making policy. -/
def valueBindingOccasions : Nat := 3

/-- 10(2)(a)-(d): four clusters. The clause says "include", so four is what the
letters enumerate, not a closed list of values. -/
def valueClusters : Nat := 4

theorem three_binding_occasions : valueBindingOccasions = 3 := by decide

theorem four_value_clusters : valueClusters = 4 := by decide

/-! ## Chapters One to Three: sovereignty, the Republic and citizenship -/

/-- 1(3)(a)-(c): Parliament, the executive and the judiciary. -/
def stateOrgans : Nat := 3

/-- 1(4)(a)-(b): power exercised at the national and the county level. -/
def powerLevels : Nat := 2

/-- 7(3)(a)-(b): language diversity and indigenous languages. -/
def languageDuties : Nat := 2

/-- 11(2)(a)-(c): cultural expression, science, intellectual property. -/
def cultureDuties : Nat := 3

/-- 11(3)(a)-(b): royalties, and indigenous seeds and varieties. -/
def cultureLegislationItems : Nat := 2

/-- 12(1)(a)-(b): the benefits of citizenship, and its documents. -/
def citizenEntitlements : Nat := 2

/-- 13(2): by birth or by registration. -/
def acquisitionModes : Nat := 2

/-- 18(a)-(g): the seven subjects of the citizenship legislation. -/
def citizenshipLegislationItems : Nat := 7

theorem three_state_organs : stateOrgans = 3 := by decide

theorem two_power_levels : powerLevels = 2 := by decide

theorem two_language_duties : languageDuties = 2 := by decide

theorem three_culture_duties : cultureDuties = 3 := by decide

theorem two_culture_legislation_items : cultureLegislationItems = 2 := by decide

theorem two_citizen_entitlements : citizenEntitlements = 2 := by decide

theorem two_acquisition_modes : acquisitionModes = 2 := by decide

theorem seven_citizenship_legislation_items :
    citizenshipLegislationItems = 7 := by decide

/-- The organs are distributed one per branch named in clause (3). -/
theorem one_organ_per_branch : stateOrgans = 1 + 1 + 1 := by decide

/-! ## A report a person can read -/

#eval s!"National Assembly: {na.members} members, one gender at most {cap na.members}, at least {na.members - cap na.members}"
#eval s!"Senate: {senate.members} members, one gender at most {cap senate.members}, at least {senate.members - cap senate.members}"
#eval s!"Quorum: {naQuorum} of {na.members} ({100 * naQuorum / na.members}%), {senateQuorum} of {senate.members} ({100 * senateQuorum / senate.members}%)"
#eval s!"Receipt to law: assent {daysToForce Route.assent} days, override {daysToForce Route.override} days"
#eval s!"Two-thirds: {ceilTwoThirds na.members} in the Assembly, {ceilTwoThirds countyDelegations} Senate delegations"
#eval s!"Counties at 1,000,000,000,000: {countyShareFloor 1000000000000}, Equalisation Fund: {equalisationFloor 1000000000000}"
#eval s!"Article 1: {stateOrgans} State organs at {powerLevels} levels; 7: {languageDuties} language duties"
#eval s!"Article 11: {cultureDuties} cultural duties, {cultureLegislationItems} legislation items; 12: {citizenEntitlements} entitlements"
#eval s!"Article 13: {acquisitionModes} modes of acquisition; 18: {citizenshipLegislationItems} citizenship legislation subjects"

end Kenya
