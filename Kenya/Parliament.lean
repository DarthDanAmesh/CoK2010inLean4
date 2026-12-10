import Kenya.Representation

/-!
# Articles 82-128: the rest of Chapter Seven — elections law, parties, the Houses, their committees and their officers

82 hands five subjects to election legislation — delimitation, nominations,
voter registration, the conduct of elections and the vote from abroad — and
requires three qualities of voting, with two groups whose special needs must be
taken into account. 86 gives the Commission four duties at every election. 90
sets three rules for the party lists that fill proportional seats. 91 gives
every political party eight requirements and five prohibitions; 92 lists nine
subjects for the legislation on political parties, its last residual. 93
establishes Parliament as two Houses. 94(6) says what a delegation of
law-making authority must specify: four things. 95 gives the National Assembly
three revenue powers and two oversight functions. 100 names five groups whose
representation legislation must promote. 107 gives three ways to preside over a
sitting. 118 gives Parliament two duties of openness, and 120 three official
languages. 124(3) and 124(4) give two grounds on which proceedings stay valid
and three steps for approving an appointment. 125(2) borrows three High Court
powers for a summons.

What is not modelled: the code of conduct itself (84), the grounds for recall
(104), the privileges Parliament may provide for (117), the procedure for a
petition (119) and the Clerk's appointment process (128) are quoted without a
count. The counts are of what the clauses enumerate; none says how a House
should exercise a power. 93's two Houses, 94(6)'s four specifications and 120's
three languages are prose lists of named things, counted like 108(1)'s two
party leaders rather than from letters. "Including" sits inside items already
counted in 82(1)(d), 86(d) and 91(1)(e), so those counts stay at the level of
the letters; 92(i) is residual but lettered, so nine counts the letters.
-/

namespace Kenya

/-! ## Article 82: the election legislation -/

/-- 82(1)(a)-(e): delimitation, nominations, registration, conduct, votes from
abroad. -/
def electionLegislationSubjects : Nat := 5

/-- 82(2)(a)-(c): simple, transparent, and attentive to special needs. -/
def votingQualities : Nat := 3

/-- 82(2)(c)(i)-(ii): persons with disabilities, and others with special
needs. -/
def specialNeedsGroups : Nat := 2

theorem five_election_legislation_subjects :
    electionLegislationSubjects = 5 := by decide

theorem three_voting_qualities : votingQualities = 3 := by decide

theorem two_special_needs_groups : specialNeedsGroups = 2 := by decide

/-! ## Article 86: the Commission's duties at every election -/

/-- 86(a)-(d): a sound system, a prompt count, accurate collation, anti-fraud
structures. -/
def commissionElectionDuties : Nat := 4

theorem four_commission_election_duties : commissionElectionDuties = 4 := by
  decide

/-! ## Article 90: the party lists -/

/-- 90(2)(a)-(c): a full list in time, alternating sexes, regional and ethnic
diversity. -/
def proportionalListRules : Nat := 3

theorem three_proportional_list_rules : proportionalListRules = 3 := by decide

/-! ## Article 91: political parties -/

/-- 91(1)(a)-(h): eight requirements every party must meet. -/
def partyRequirements : Nat := 8

/-- 91(2)(a)-(e): five things a party must not do. -/
def partyProhibitions : Nat := 5

theorem eight_party_requirements : partyRequirements = 8 := by decide

theorem five_party_prohibitions : partyProhibitions = 5 := by decide

/-! ## Article 92: legislation on political parties -/

/-- 92(a)-(i): nine subjects, the last residual ("any other matters"). -/
def partyLegislationSubjects : Nat := 9

theorem nine_party_legislation_subjects : partyLegislationSubjects = 9 := by
  decide

/-! ## Article 93: the two Houses -/

/-- 93(1): the National Assembly and the Senate. -/
def housesOfParliament : Nat := 2

theorem two_houses_of_parliament : housesOfParliament = 2 := by decide

/-! ## Article 94: legislative authority -/

/-- 94(6): purposes, limits, scope, and the principles and standards. -/
def delegationSpecifications : Nat := 4

theorem four_delegation_specifications : delegationSpecifications = 4 := by
  decide

/-! ## Article 95: the National Assembly's role -/

/-- 95(4)(a)-(c): allocate revenue, appropriate funds, oversee spending. -/
def assemblyRevenuePowers : Nat := 3

/-- 95(5)(a)-(b): review State officers' conduct, and oversee State organs. -/
def assemblyOversightFunctions : Nat := 2

theorem three_assembly_revenue_powers : assemblyRevenuePowers = 3 := by decide

theorem two_assembly_oversight_functions : assemblyOversightFunctions = 2 := by
  decide

/-! ## Article 100: promoting representation -/

/-- 100(a)-(e): women, persons with disabilities, youth, minorities,
marginalised communities. -/
def representationPromotionGroups : Nat := 5

theorem five_representation_promotion_groups :
    representationPromotionGroups = 5 := by decide

/-! ## Article 107: presiding over a sitting -/

/-- 107(1)(a)-(c): Speaker, then Deputy Speaker, then a member elected by the
House. -/
def sittingPresiders : Nat := 3

theorem three_sitting_presiders : sittingPresiders = 3 := by decide

/-! ## Article 118: open business -/

/-- 118(1)(a)-(b): sit in public, and facilitate public participation. -/
def parliamentOpennessDuties : Nat := 2

theorem two_parliament_openness_duties : parliamentOpennessDuties = 2 := by
  decide

/-! ## Article 120: the official languages -/

/-- 120(1): Kiswahili, English and Kenyan Sign language. -/
def parliamentLanguages : Nat := 3

theorem three_parliament_languages : parliamentLanguages = 3 := by decide

/-! ## Article 124: committees -/

/-- 124(3)(a)-(b): a vacancy, and a stranger's presence, do not invalidate
proceedings. -/
def proceedingsValidityExclusions : Nat := 2

/-- 124(4)(a)-(c): committee consideration, tabling, and open proceedings. -/
def appointmentApprovalSteps : Nat := 3

theorem two_proceedings_validity_exclusions :
    proceedingsValidityExclusions = 2 := by decide

theorem three_appointment_approval_steps : appointmentApprovalSteps = 3 := by
  decide

/-! ## Article 125: the power to summon -/

/-- 125(2)(a)-(c): attendance on oath, documents, and evidence from abroad. -/
def summonsCourtPowers : Nat := 3

theorem three_summons_court_powers : summonsCourtPowers = 3 := by decide

#eval s!"Article 82: {electionLegislationSubjects} election-law subjects, {votingQualities} voting qualities, {specialNeedsGroups} special-needs groups"
#eval s!"Article 86: {commissionElectionDuties} Commission duties at every election; Article 90: {proportionalListRules} party-list rules"
#eval s!"Article 91: {partyRequirements} party requirements, {partyProhibitions} prohibitions; Article 92: {partyLegislationSubjects} legislation subjects"
#eval s!"Article 93: {housesOfParliament} Houses; Article 94: {delegationSpecifications} specifications for delegated law-making"
#eval s!"Article 95: {assemblyRevenuePowers} revenue powers, {assemblyOversightFunctions} oversight functions; Article 100: {representationPromotionGroups} groups"
#eval s!"Article 107: {sittingPresiders} presiding options; Article 118: {parliamentOpennessDuties} openness duties; Article 120: {parliamentLanguages} languages"
#eval s!"Article 124: {proceedingsValidityExclusions} validity exclusions, {appointmentApprovalSteps} approval steps; Article 125: {summonsCourtPowers} summons powers"

end Kenya
