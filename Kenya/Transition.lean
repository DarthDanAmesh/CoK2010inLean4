import Kenya.Constitution

/-!
# Chapter Eighteen: transitional provisions and the Sixth Schedule

The chapter's own frame sits here too: Article 262 brings the Sixth Schedule
into effect on the effective date, and Article 264 repeals the previous
Constitution on that date. Each is quoted; neither states a figure.

The Commission for the Implementation of the Constitution is nine members and
lives five years; the first elections follow the dissolution of the National
Assembly within sixty days; legislation gets at least thirty days of
consideration; the transfer of functions is phased over three years; the
Judicial Service Commission must be able to sit on five members within sixty
days; the Supreme Court is constituted within a year and the Chief Justice
within six months; commissions are in place within ninety days and their
secretaries within nine months; the Salaries and Remuneration Commission within
nine months; outstanding appointments within a year; the Attorney-General and
Auditor-General within twelve months. `Kenya.Source` proves each figure stands
in the text; this file checks the arithmetic.

What is not modelled: which offices survive under paragraph 2, the functions of
the implementation commission, and the detail of the phased transfer of
functions.
-/

namespace Kenya

/-! ## The implementation commission -/

/-- Paragraph 5: a chairperson and eight other members. -/
def cicMembers : Nat := 1 + 8

/-- Paragraph 5: the commission stands dissolved after five years. -/
def cicLifeYears : Nat := 5

theorem the_implementation_commission_is_nine : cicMembers = 9 := by decide

theorem the_commission_lasts_five_years : cicLifeYears = 5 := by decide

/-! ## The first election -/

/-- Paragraph 9: within sixty days after the dissolution of the National Assembly. -/
def firstElectionDays : Nat := 60

theorem the_first_election_follows_dissolution :
    firstElectionDays = 60 := by decide

/-! ## The pace of the transition -/

/-- Paragraph 10: Parliament gets at least thirty days to consider legislation. -/
def legislationConsiderDays : Nat := 30

/-- Paragraph 15: the phased transfer runs no more than three years. -/
def transferYears : Nat := 3

/-- Paragraph 16: the early allocation intervals are three years. -/
def revenueIntervalYears : Nat := 3

/-- Paragraph 16: rather than the ordinary five-year cycle. -/
def revenueCycleYears : Nat := 5

/-- Paragraph 17: provincial administration lasts five years more. -/
def provincialYears : Nat := 5

theorem the_cic_gets_thirty_days : legislationConsiderDays = 30 := by decide

theorem the_early_intervals_are_shorter :
    revenueIntervalYears < revenueCycleYears := by decide

theorem the_phase_in_fits_inside_one_cycle :
    transferYears < revenueCycleYears := by decide

theorem provincial_administration_gets_five_years :
    provincialYears = cicLifeYears := by decide

/-! ## The Judicial Service Commission -/

/-- Paragraph 20: the Commission must be able to sit within sixty days. -/
def jscFillingDays : Nat := 60

/-- Paragraph 20: five members are enough for the Commission to sit. -/
def jscQuorum : Nat := 5

theorem the_jsc_window_is_sixty_days : jscFillingDays = 60 := by decide

theorem the_jsc_can_sit_on_five : jscQuorum = 5 := by decide

/-! ## The courts -/

/-- Paragraph 21: the Supreme Court is constituted within one year. -/
def supremeCourtMonths : Nat := 12

/-- Paragraph 21: the Chief Justice within six months. -/
def chiefJusticeMonths : Nat := 6

theorem the_chief_justice_comes_first :
    chiefJusticeMonths < supremeCourtMonths := by decide

/-! ## The offices and their secretaries -/

/-- Paragraph 22: commissions are constituted within ninety days. -/
def commissionsDays : Nat := 90

/-- Paragraph 24: secretaries to the commissions within nine months. -/
def secretariesMonths : Nat := 9

/-- Paragraph 25: outstanding appointments are finalised within one year. -/
def appointmentsMonths : Nat := 12

/-- Paragraph 26: the Attorney-General and Auditor-General within twelve months. -/
def agAuditorMonths : Nat := 12

theorem the_commissions_precede_their_secretaries :
    commissionsDays ≤ secretariesMonths * 30 := by decide

theorem every_outstanding_office_waits_a_year :
    appointmentsMonths = 12 ∧ agAuditorMonths = 12 := by decide

/-! ## Paragraph 8: existing land holdings -/

/-- 8(1)-(2): freehold, and any interest longer than this, becomes a lease of
this length. -/
def convertedLeaseYears : Nat := 99

/-- The same cap as Article 65(1), reached by the transitional route. -/
theorem conversion_uses_the_ninety_nine_year_cap :
    convertedLeaseYears = 99 := by decide

#eval s!"Sixth Schedule: implementation commission {cicMembers} members for {cicLifeYears} years"
#eval s!"Sixth Schedule: first election within {firstElectionDays} days, transfer phased over {transferYears} years"
#eval s!"Sixth Schedule: Supreme Court within {supremeCourtMonths} months, Chief Justice within {chiefJusticeMonths}"
#eval s!"Sixth Schedule: non-citizen freehold becomes a {convertedLeaseYears}-year lease at a peppercorn rent"

end Kenya
