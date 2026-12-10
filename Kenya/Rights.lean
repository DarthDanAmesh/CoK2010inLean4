import Kenya.Constitution

/-!
# Articles 22, 24, 25, 29, 31, 33, 38, 42, 43, 46, 47, 49, 50, 51, 53, 54, 58 and 70: enforcement, limitation, the protected core, privacy, expression, political and consumer rights, the environment, economic rights, arrest, trial and detention, children, disability and emergency

22 gives five routes to standing and five criteria the Chief Justice's rules
must meet, one of which is that commencing proceedings costs nothing. 25 lists
the four rights that may never be limited. 29 enumerates six protections inside
freedom and security of the person, and 31 four inside privacy. 33 names
three components of expression and four exclusions from its protection. 38
states three political-choice rights, two objects of an election and three
adult-citizen rights. 42
states the environmental right in two limbs, the second of which is enforced
under 70. 70 offers three remedies and waives any need to prove loss. 43(1)
enumerates six economic and social entitlements. 46 gives consumers four rights,
47(3) two requirements for the legislation that gives effect to fair
administrative action. 24 counts five
limitation factors, three conditions a limiting provision must meet, and the
six rights that may be limited for the Defence Forces and the police. 49(1)(f)
brings an arrested person before a court within twenty-four hours, or the end
of the next court day if the twenty-four hours run out of hours. 50(2)
enumerates seventeen fair-trial guarantees, with two record entitlements and two
retrial grounds. 51(3) hands two items to legislation for people detained, held
in custody or imprisoned. 53(1) gives every child six rights, one of them with
two conditions on detention. 54(2) aims at
five per cent of elective and appointive bodies. 58 states the emergency clocks
and the two votes that extend one.

What is not modelled: what an "ordinary court day" is (49(1)(f)(ii)), whether a
trial is fair or a limitation reasonable, whether evidence would render a trial
unfair (50(4)), the meaning of a child's best interests (53(2)), the content of
the economic rights, and the rights that survive an emergency. Articles 25, 29,
31, 38, 46, 47, 50, 51 and 53 are counted for their enumerations only; their
legal content is not interpreted.
-/

namespace Kenya

/-! ## Article 49(1)(f): the twenty-four hours -/

def appearanceHours : Nat := 24

/-- The end of the court day that covers `t`, rounded up to a whole day. -/
def endOfCourtDay (t : Nat) : Nat := ceilDiv t 24 * 24

theorem end_of_court_day_covers (t : Nat) : t ≤ endOfCourtDay t := by
  unfold endOfCourtDay
  simpa [Nat.mul_comm] using ceilDiv_spec t 24 (by decide)

/-- If the twenty-four hours end in court hours, the deadline is the hour
itself; otherwise it is the end of the next court day. -/
def appearanceDeadline (inCourtHours : Bool) (arrestedAt : Nat) : Nat :=
  if inCourtHours then arrestedAt + appearanceHours
  else endOfCourtDay (arrestedAt + appearanceHours)

theorem deadline_never_before_the_hours (inCourtHours : Bool) (arrestedAt : Nat) :
    arrestedAt + appearanceHours ≤ appearanceDeadline inCourtHours arrestedAt := by
  unfold appearanceDeadline
  split
  · omega
  · simp only [appearanceHours, endOfCourtDay]
    simpa [Nat.mul_comm] using ceilDiv_spec (arrestedAt + 24) 24 (by decide)

theorem in_hours_means_a_day : appearanceDeadline true 100 = 124 := by decide

theorem out_of_hours_rounds_up :
    appearanceDeadline false 100 = endOfCourtDay 124 := by decide

/-- Clause (2): no remand for an offence punishable only by a fine or a short
sentence; six months is the line. -/
def remandMonths : Nat := 6

/-- 49(2): an offence with a sentence of six months or less cannot ground a
remand. -/
def RemandBar (sentenceMonths : Nat) : Prop := sentenceMonths ≤ remandMonths

instance (n : Nat) : Decidable (RemandBar n) :=
  inferInstanceAs (Decidable (n ≤ remandMonths))

theorem a_six_month_offence_bars_remand : RemandBar 6 := by decide

theorem a_seven_month_offence_allows_remand : ¬ RemandBar 7 := by decide

/-! ## Article 50: the fair-trial guarantees -/

/-- 50(2)(a)-(q): the seventeen components of a fair trial. -/
def fairTrialGuarantees : Nat := 17

/-- 50(5)(a)-(b): the record during the trial, and a copy afterwards. -/
def trialRecordEntitlements : Nat := 2

/-- 50(6)(a)-(b): the two grounds for petitioning for a new trial. -/
def retrialGrounds : Nat := 2

theorem seventeen_fair_trial_guarantees : fairTrialGuarantees = 17 := by decide

theorem two_trial_record_entitlements : trialRecordEntitlements = 2 := by decide

theorem two_retrial_grounds : retrialGrounds = 2 := by decide

/-! ## Article 51: persons detained, held in custody or imprisoned -/

/-- 51(3)(a)-(b): humane treatment, and regard for international instruments. -/
def detainedPersonLegislationItems : Nat := 2

theorem two_detained_person_legislation_items :
    detainedPersonLegislationItems = 2 := by decide

/-! ## Article 53: the rights of the child -/

/-- 53(1)(a)-(f): six child rights. -/
def childRights : Nat := 6

/-- 53(1)(f)(i)-(ii): the shortest period, and separation from adults. -/
def childDetentionConditions : Nat := 2

theorem six_child_rights : childRights = 6 := by decide

theorem two_child_detention_conditions : childDetentionConditions = 2 := by
  decide

/-! ## Article 54(2): the five per cent aim -/

/-- 54(2): the share of elective and appointive bodies aimed at. -/
def disabilitySharePercent : Nat := 5

/-- The least whole number of members that meets the aim. -/
def disabilityFloor (members : Nat) : Nat := ceilDiv (5 * members) 100

theorem the_disability_floor_meets_the_aim (members : Nat) :
    5 * members ≤ 100 * disabilityFloor members := by
  unfold disabilityFloor
  exact ceilDiv_spec (5 * members) 100 (by decide)

theorem a_hundred_members_need_five : disabilityFloor 100 = 5 := by decide

theorem forty_members_need_two : disabilityFloor 40 = 2 := by decide

/-! ## Article 58: the emergency clocks -/

def emergencyDays : Nat := 14

def extensionMonths : Nat := 2

/-- The least whole number that is at least three-quarters of `n`. -/
def ceilThreeQuarters (n : Nat) : Nat := (3 * n + 3) / 4

def laterExtensionVotes : Nat := ceilThreeQuarters na.members

theorem first_extension_is_two_thirds : ceilTwoThirds na.members = 233 := na_override

theorem later_extension_is_262 : laterExtensionVotes = 262 := by decide

theorem a_later_extension_needs_more : 233 < laterExtensionVotes := by decide

/-- 261 votes are short of three-quarters of 349 and 262 are enough. -/
theorem three_quarters_of_349 :
    4 * 261 < 3 * na.members ∧ 3 * na.members ≤ 4 * laterExtensionVotes := by
  decide

#eval s!"Article 49: appear within {appearanceHours} hours, or the end of the next court day"
#eval s!"Article 50: {fairTrialGuarantees} fair-trial guarantees; {trialRecordEntitlements} record entitlements, {retrialGrounds} retrial grounds"
#eval s!"Article 51: {detainedPersonLegislationItems} legislative items for detained persons; Article 53: {childRights} child rights, {childDetentionConditions} detention conditions"
#eval s!"Article 54: {disabilitySharePercent} per cent aim; {disabilityFloor 100} of 100 members, {disabilityFloor 40} of 40"
#eval s!"Article 58: {emergencyDays} days, extendable {extensionMonths} months at a time; first extension {ceilTwoThirds na.members} votes, later ones {laterExtensionVotes}"

/-! ## Article 43(1): the economic and social rights -/

/-- 43(1)(a)-(f): six entitlements. The text lists them; it never prints the
number. -/
def economicSocialRights : Nat := 6

theorem six_economic_and_social_rights : economicSocialRights = 6 := by decide

/-! ## Article 24: limiting a right -/

/-- 24(1)(a)-(e): the five factors a limitation must weigh. -/
def limitationFactors : Nat := 5

/-- 24(2)(a)-(c): the three conditions a limiting provision must meet. -/
def limitationConditions : Nat := 3

/-- 24(5)(a)-(f): the six rights that legislation may limit for the Defence
Forces and the National Police Service, in the order the clause lists them. -/
def limitableInService : List Nat := [31, 36, 37, 41, 43, 49]

/-- Whether legislation may limit the right in `article` for the services. -/
def mayLimitInService (article : Nat) : Bool := limitableInService.contains article

theorem five_limitation_factors : limitationFactors = 5 := by decide

theorem three_limitation_conditions : limitationConditions = 3 := by decide

theorem six_rights_limitable_in_service : limitableInService.length = 6 := by decide

theorem economic_rights_are_limitable : mayLimitInService 43 = true := by decide

theorem culture_is_not_limitable : mayLimitInService 44 = false := by decide

/-! ## Article 22: who may bring a Bill of Rights case -/

/-- 22(1)-(2): the litigant, then four further routes to standing. -/
def standingRoutes : Nat := 5

/-- 22(3): the criteria the Chief Justice's rules must satisfy. -/
def rulesCriteria : Nat := 5

/-- 22(3)(c): nothing may be charged for commencing the proceedings. -/
def commencingFee : Nat := 0

theorem five_standing_routes : standingRoutes = 5 := by decide

theorem five_rules_criteria : rulesCriteria = 5 := by decide

theorem no_fee_to_commence : commencingFee = 0 := by decide

/-! ## Article 25: the rights that may not be limited -/

/-- 25(a)-(d): torture, slavery, a fair trial, habeas corpus. -/
def unlimitableRights : Nat := 4

theorem four_unlimitable_rights : unlimitableRights = 4 := by decide

/-! ## Article 29: freedom and security of the person -/

/-- 29(a)-(f): the six things the right protects against. -/
def securityOfPersonGuarantees : Nat := 6

theorem six_security_of_person_guarantees : securityOfPersonGuarantees = 6 := by
  decide

/-! ## Article 31: privacy -/

/-- 31(a)-(d): searches, seizures, private information, communications. -/
def privacyItems : Nat := 4

theorem four_privacy_items : privacyItems = 4 := by decide

/-! ## Article 33: expression and its exclusions -/

/-- 33(1)(a)-(c): information and ideas, art, and research. -/
def expressionComponents : Nat := 3

/-- 33(2)(a)-(d): war propaganda, violence, hate speech, advocacy of hatred. -/
def expressionExclusions : Nat := 4

theorem three_expression_components : expressionComponents = 3 := by decide

theorem four_expression_exclusions : expressionExclusions = 4 := by decide

/-! ## Article 38: political rights -/

/-- 38(1)(a)-(c): form a party, take part in one, campaign. -/
def politicalChoiceRights : Nat := 3

/-- 38(2)(a)-(b): elections to public bodies and to party office. -/
def electionObjects : Nat := 2

/-- 38(3)(a)-(c): register, vote by secret ballot, stand for office. -/
def adultPoliticalRights : Nat := 3

theorem three_political_choice_rights : politicalChoiceRights = 3 := by decide

theorem two_election_objects : electionObjects = 2 := by decide

theorem three_adult_political_rights : adultPoliticalRights = 3 := by decide

/-! ## Article 46: consumer rights -/

/-- 46(1)(a)-(d): quality, information, protection, compensation. -/
def consumerRights : Nat := 4

theorem four_consumer_rights : consumerRights = 4 := by decide

/-! ## Article 47: fair administrative action -/

/-- 47(3)(a)-(b): review by a court or tribunal, and efficient administration.
The five qualities in 47(1) are adjectives, not a list of rights, so they are
quoted but not counted. -/
def administrativeLegislationItems : Nat := 2

theorem two_administrative_legislation_items :
    administrativeLegislationItems = 2 := by decide

/-! ## Article 42: the two limbs of the environmental right -/

/-- 42(a)-(b): protection for future generations, and enforcement under 70. -/
def environmentRightLimbs : Nat := 2

theorem two_environment_right_limbs : environmentRightLimbs = 2 := by decide

/-! ## Article 70: remedies for the environmental right -/

/-- 70(2)(a)-(c): stop the harm, compel an officer, compensate the victim. -/
def environmentalRemedies : Nat := 3

/-- 70(3): no proof of loss or injury is required. -/
def lossNeedNotBeShown : Bool := false

theorem three_environmental_remedies : environmentalRemedies = 3 := by decide

theorem loss_need_not_be_shown : lossNeedNotBeShown = false := by decide

#eval s!"Article 43: {economicSocialRights} economic and social rights"
#eval s!"Article 24: {limitationFactors} factors, {limitationConditions} conditions; {limitableInService.length} rights limitable in the services"
#eval s!"Article 22: {standingRoutes} routes to standing; {rulesCriteria} rules criteria, commencing fee {commencingFee}"
#eval s!"Article 33: {expressionComponents} components of expression, {expressionExclusions} excluded from its protection"
#eval s!"Article 25: {unlimitableRights} rights may not be limited; Article 29: {securityOfPersonGuarantees} guarantees; Article 31: {privacyItems} privacy items"
#eval s!"Article 38: {politicalChoiceRights} political-choice rights, {electionObjects} election objects, {adultPoliticalRights} adult-citizen rights"
#eval s!"Article 46: {consumerRights} consumer rights; Article 47: {administrativeLegislationItems} legislative requirements"
#eval s!"Article 42: {environmentRightLimbs} limbs of the environmental right; Article 70: {environmentalRemedies} remedies, no proof of loss"

end Kenya
