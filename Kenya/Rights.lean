import Kenya.Constitution

/-!
# Articles 19, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59 and 70: the Bill of Rights from its status to its commission, with enforcement, limitation and the environment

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

The rest of the chapter is covered for its enumerations. 19(3) gives the Bill of
Rights three properties; 20(3), 20(4) and 20(5) give a court two duties of
application, two objects of interpretation and three principles for a resources
claim. 34(2)-(5) give the media two State prohibitions, two licensing
conditions, three duties of State-owned media and three duties of the body
legislation must establish. 35(1) names two objects of access, 36(3) two
registration safeguards and 40(1), 40(3) and 40(3)(b) two dimensions of the
property right, two bases of deprivation and two compensation requirements;
40(6) denies protection to unlawfully acquired property. 41 gives workers four
rights, employers two and unions three — the employer's letters (e) and (f)
continue the worker's list rather than restarting it. 44(2) names two community
cultural rights, 45(4) two items legislation must recognise, 55 four measures
for the youth, 56 five for minorities and 57 four for older persons. 59(2) lists
eleven Commission functions, its last letter residual; 59(4) would split the
Commission into two or more successors, and 59(5) sets three rules for the
split.

What is not modelled: what an "ordinary court day" is (49(1)(f)(ii)), whether a
trial is fair or a limitation reasonable, whether evidence would render a trial
unfair (50(4)), the meaning of a child's best interests (53(2)), the content of
the economic rights, and the rights that survive an emergency. Lists introduced
by "including" are quoted without a count — 23(3)'s six reliefs, 32(2)'s
manifestations and 21(3)'s vulnerable groups — and so are the verbs of 21(1),
the four acts of 37 and the three numbered rights of 39, which are prose rather
than a lettered list; 26(4)'s abortion grounds end in any other written law, so
they are not a closed list either. Articles 19, 20, 25, 29, 31, 34-36, 38,
40-41, 44-47, 50-51, 53, 55-57 and 59 are counted for their enumerations only;
their legal content is not interpreted.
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

/-! ## Article 19: the status of the Bill of Rights -/

/-- 19(3)(a)-(c): not granted, not exhaustive, and limited only by this
Constitution. -/
def billOfRightsProperties : Nat := 3

theorem three_bill_of_rights_properties : billOfRightsProperties = 3 := by
  decide

/-! ## Article 20: applying and interpreting the Bill of Rights -/

/-- 20(3)(a)-(b): develop the law, and prefer the enforcing interpretation. -/
def applicationDuties : Nat := 2

/-- 20(4)(a)-(b): the values of an open society, and the Bill's purpose. -/
def interpretationObjects : Nat := 2

/-- 20(5)(a)-(c): the three principles for a claim of unavailable resources. -/
def resourcePrinciples : Nat := 3

theorem two_application_duties : applicationDuties = 2 := by decide

theorem two_interpretation_objects : interpretationObjects = 2 := by decide

theorem three_resource_principles : resourcePrinciples = 3 := by decide

/-! ## Article 34: the media -/

/-- 34(2)(a)-(b): no control or interference, and no penalty for content. -/
def mediaStateProhibitions : Nat := 2

/-- 34(3)(a)-(b): regulate the airwaves, and stay independent of control. -/
def licensingConditions : Nat := 2

/-- 34(4)(a)-(c): editorial freedom, impartiality, divergent views. -/
def stateMediaDuties : Nat := 3

/-- 34(5)(a)-(c): an independent body, reflecting society, setting standards. -/
def mediaBodyDuties : Nat := 3

theorem two_media_state_prohibitions : mediaStateProhibitions = 2 := by decide

theorem two_licensing_conditions : licensingConditions = 2 := by decide

theorem three_state_media_duties : stateMediaDuties = 3 := by decide

theorem three_media_body_duties : mediaBodyDuties = 3 := by decide

/-! ## Article 35: access to information -/

/-- 35(1)(a)-(b): information held by the State, and information needed to
exercise a right. -/
def informationAccessObjects : Nat := 2

theorem two_information_access_objects : informationAccessObjects = 2 := by
  decide

/-! ## Article 36: freedom of association -/

/-- 36(3)(a)-(b): registration is not unreasonably withheld, and cancellation
follows a hearing. -/
def registrationSafeguards : Nat := 2

theorem two_registration_safeguards : registrationSafeguards = 2 := by decide

/-! ## Article 40: property -/

/-- 40(1)(a)-(b): property of any description, in any part of Kenya. -/
def propertyRightDimensions : Nat := 2

/-- 40(3)(a)-(b): land acquisition, or a public purpose with compensation. -/
def deprivationBases : Nat := 2

/-- 40(3)(b)(i)-(ii): full compensation, and access to a court. -/
def compensationRequirements : Nat := 2

/-- 40(6): property found to have been unlawfully acquired is not protected. -/
def unlawfulAcquisitionsProtected : Bool := false

theorem two_property_right_dimensions : propertyRightDimensions = 2 := by
  decide

theorem two_deprivation_bases : deprivationBases = 2 := by decide

theorem two_compensation_requirements : compensationRequirements = 2 := by
  decide

theorem unlawful_acquisitions_not_protected :
    unlawfulAcquisitionsProtected = false := by decide

/-! ## Article 41: labour relations -/

/-- 41(2)(a)-(d): pay, conditions, union activity, strike. -/
def workerRights : Nat := 4

/-- 41(3)(e)-(f): the employer's list continues the worker's lettering. -/
def employerRights : Nat := 2

/-- 41(4)(a)-(c): self-administration, organising, federation. -/
def unionRights : Nat := 3

theorem four_worker_rights : workerRights = 4 := by decide

theorem two_employer_rights : employerRights = 2 := by decide

theorem three_union_rights : unionRights = 3 := by decide

/-! ## Article 44: culture and language -/

/-- 44(2)(a)-(b): enjoy the culture, and form cultural associations. -/
def communityCulturalRights : Nat := 2

theorem two_community_cultural_rights : communityCulturalRights = 2 := by
  decide

/-! ## Article 45: the family -/

/-- 45(4)(a)-(b): traditional marriages, and systems of personal law. -/
def marriageRecognitionItems : Nat := 2

theorem two_marriage_recognition_items : marriageRecognitionItems = 2 := by
  decide

/-! ## Article 55: the youth -/

/-- 55(a)-(d): education and training, participation, employment, protection. -/
def youthMeasures : Nat := 4

theorem four_youth_measures : youthMeasures = 4 := by decide

/-! ## Article 56: minorities and marginalised groups -/

/-- 56(a)-(e): representation, education and economy, employment, culture,
services. -/
def minorityMeasures : Nat := 5

theorem five_minority_measures : minorityMeasures = 5 := by decide

/-! ## Article 57: older members of society -/

/-- 57(a)-(d): participation, development, dignity, care. -/
def olderPersonRights : Nat := 4

theorem four_older_person_rights : olderPersonRights = 4 := by decide

/-! ## Article 59: the Kenya National Human Rights and Equality Commission -/

/-- 59(2)(a)-(k): the eleven functions of the Commission, the last of them
residual. -/
def equalityCommissionFunctions : Nat := 11

/-- 59(4): legislation may split the Commission into two or more successor
commissions. -/
def successorCommissionMinimum : Nat := 2

/-- 59(5)(a)-(c): allocate the functions, keep equivalent powers, carry
Chapter Fifteen status. -/
def restructuringRules : Nat := 3

theorem eleven_equality_commission_functions :
    equalityCommissionFunctions = 11 := by decide

theorem at_least_two_successor_commissions : successorCommissionMinimum = 2 := by
  decide

theorem three_restructuring_rules : restructuringRules = 3 := by decide


#eval s!"Article 43: {economicSocialRights} economic and social rights"
#eval s!"Article 24: {limitationFactors} factors, {limitationConditions} conditions; {limitableInService.length} rights limitable in the services"
#eval s!"Article 22: {standingRoutes} routes to standing; {rulesCriteria} rules criteria, commencing fee {commencingFee}"
#eval s!"Article 33: {expressionComponents} components of expression, {expressionExclusions} excluded from its protection"
#eval s!"Article 25: {unlimitableRights} rights may not be limited; Article 29: {securityOfPersonGuarantees} guarantees; Article 31: {privacyItems} privacy items"
#eval s!"Article 38: {politicalChoiceRights} political-choice rights, {electionObjects} election objects, {adultPoliticalRights} adult-citizen rights"
#eval s!"Article 46: {consumerRights} consumer rights; Article 47: {administrativeLegislationItems} legislative requirements"
#eval s!"Article 42: {environmentRightLimbs} limbs of the environmental right; Article 70: {environmentalRemedies} remedies, no proof of loss"
#eval s!"Article 19: {billOfRightsProperties} properties of Bill of Rights rights; Article 20: {applicationDuties} application duties, {interpretationObjects} interpretation objects, {resourcePrinciples} resource principles"
#eval s!"Article 34: {mediaStateProhibitions} State prohibitions, {licensingConditions} licensing conditions, {stateMediaDuties} State-media duties, {mediaBodyDuties} media-body duties"
#eval s!"Article 35: {informationAccessObjects} objects of access; Article 36: {registrationSafeguards} registration safeguards"
#eval s!"Article 40: {propertyRightDimensions} dimensions, {deprivationBases} deprivation bases, {compensationRequirements} compensation requirements; unlawful property protected: {unlawfulAcquisitionsProtected}"
#eval s!"Article 41: {workerRights} worker rights, {employerRights} employer rights, {unionRights} union rights"
#eval s!"Article 44: {communityCulturalRights} community cultural rights; Article 45: {marriageRecognitionItems} marriage recognition items"
#eval s!"Article 55: {youthMeasures} youth measures; Article 56: {minorityMeasures} minority measures; Article 57: {olderPersonRights} older-person rights"
#eval s!"Article 59: {equalityCommissionFunctions} Commission functions, at least {successorCommissionMinimum} successor commissions, {restructuringRules} restructuring rules"

end Kenya
