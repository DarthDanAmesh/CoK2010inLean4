import Kenya.Constitution

/-!
# Chapter Thirteen: the public service

Article 232: nine values and principles of public service, applied in two
spheres, with three groups to be given equal opportunity; Article 233: a
nine-member Public Service Commission with two five-year terms. Both are
modelled in `Kenya.Finance`, where the chapter's finance neighbours sit.

This file takes the chapter's remaining articles. Article 234 gives the
Commission ten functions, carved out of four commissions, and Article 235
gives a county government three staffing duties. Article 236 protects two
things: an officer who obeyed the law, and an officer facing discipline
without due process. Article 237 gives the Teachers Service Commission six
functions and three further duties.

What is not modelled: 234(2)(a)'s two sub-paragraphs, which sit inside a
lettered item already counted, and the remaining text of 234(3)-(5). The
enacted PDF misprints 234(3)'s last exclusion as a second "(b)" where a
fourth letter is meant; the quotation pins the words, not the letter. 234
hands its residual power to "national legislation", 235's framework to an
Act, and 237 says nothing about numbers, so no `Figure.delegated` arises.
-/

namespace Kenya

/-! ## Article 234: the Public Service Commission's functions -/

/-- 234(2)(a)-(j): offices, appointments, discipline, values, inquiry,
efficiency, training, conditions, appeals, and a residual power. -/
def publicServiceCommissionFunctions : Nat := 10

/-- 234(3)(c)(i)-(iv): the four commissions whose staff the PSC does not
appoint. -/
def pscExemptCommissions : Nat := 4

theorem ten_commission_functions : publicServiceCommissionFunctions = 10 := by
  decide

theorem four_exempt_commissions : pscExemptCommissions = 4 := by decide

/-! ## Article 235: staffing of county governments -/

/-- 235(1)(a)-(c): establish offices, appoint, and discipline. -/
def countyStaffingDuties : Nat := 3

theorem three_county_staffing_duties : countyStaffingDuties = 3 := by decide

/-! ## Article 236: protection of public officers -/

/-- 236(a)-(b): no victimisation for lawful discharge, and no discipline
without due process. -/
def protectedOfficerRights : Nat := 2

theorem two_protected_officer_rights : protectedOfficerRights = 2 := by decide

/-! ## Article 237: the Teachers Service Commission -/

/-- 237(2)(a)-(f): register, recruit, assign, promote, discipline,
terminate. -/
def teachersCommissionFunctions : Nat := 6

/-- 237(3)(a)-(c): review training standards, review supply and demand, and
advise the government. -/
def teachersCommissionDuties : Nat := 3

theorem six_teachers_commission_functions :
    teachersCommissionFunctions = 6 := by decide

theorem three_teachers_commission_duties :
    teachersCommissionDuties = 3 := by decide

#eval s!"Article 234: {publicServiceCommissionFunctions} Commission functions, {pscExemptCommissions} exempt commissions"
#eval s!"Article 235: {countyStaffingDuties} county staffing duties; 236: {protectedOfficerRights} protected rights"
#eval s!"Article 237: Teachers Service Commission {teachersCommissionFunctions} functions, {teachersCommissionDuties} duties"

end Kenya
