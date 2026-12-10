import Kenya.Constitution

/-!
# Chapter Fourteen: national security

238(1) defines national security as protection against internal and external
threats; 238(2) subjects it to four principles — the Constitution and
Parliament, the rule of law, the diverse culture of the communities, and
equitable recruitment by the security organs. 239 names the three organs, bars
three kinds of partisan conduct, and subordinates them to civilian authority.
240 seats nine office-holders on the National Security Council and gives it two
powers of deployment. 241 establishes the Defence Forces and 245-246 the police
command and commission. 242 gives the National Intelligence Service two limbs —
security and counter intelligence, and whatever legislation adds. 243 divides the
National Police Service into the Kenya Police Service and the Administration
Police Service, and 244 gives it five objects. 247 leaves other police services
to an Act.

What is not modelled: the definition's list of interests, the Council's
procedure, the command structure, and when a deployment is approved. Article
247's supervision and command clauses state a rule with no list, so it is
quotation coverage only.
-/

namespace Kenya

/-- 238(2)(a)-(d): the four principles national security is pursued under. -/
def securityPrinciples : Nat := 4

theorem four_security_principles : securityPrinciples = 4 := by decide

/-! ## Article 239: the national security organs -/

/-- 239(1)(a)-(c): the Defence Forces, the National Intelligence Service, and
the National Police Service. -/
def securityOrgans : Nat := 3

/-- 239(3)(a)-(c): no partisanship, no party interest, no prejudice to another's
political interest. -/
def partisanProhibitions : Nat := 3

theorem three_security_organs : securityOrgans = 3 := by decide

theorem three_partisan_prohibitions : partisanProhibitions = 3 := by decide

/-! ## Article 240: the National Security Council -/

/-- 240(2)(a)-(i): the President, the Deputy President, three Cabinet
Secretaries, the Attorney-General, and the three service heads. -/
def securityCouncilMembers : Nat := 5 + 1 + 3

/-- 240(8)(a)-(b): deploying Kenyan forces abroad, and approving the deployment
of foreign forces in Kenya. -/
def deploymentApprovals : Nat := 2

theorem the_council_is_nine : securityCouncilMembers = 9 := by decide

theorem two_deployment_approvals : deploymentApprovals = 2 := by decide

/-! ## Article 242: the National Intelligence Service -/

/-- 242(2)(a)-(b): security and counter intelligence, and functions the
legislation adds. -/
def intelligenceFunctions : Nat := 2

theorem two_intelligence_functions : intelligenceFunctions = 2 := by decide

/-! ## Articles 243 and 244: the National Police Service -/

/-- 243(2)(a)-(b): the Kenya Police Service and the Administration Police
Service. -/
def policeComponents : Nat := 2

/-- 244(a)-(e): professionalism, integrity, rights, training, and public
confidence. -/
def policeObjects : Nat := 5

theorem two_police_components : policeComponents = 2 := by decide

theorem five_police_objects : policeObjects = 5 := by decide

#eval s!"Article 238: national security is pursued under {securityPrinciples} principles"
#eval s!"Article 242: {intelligenceFunctions} intelligence functions; 243: {policeComponents} police services, {policeObjects} objects"
#eval s!"Article 239: {securityOrgans} organs, {partisanProhibitions} partisan prohibitions, subordinate to civilian authority"
#eval s!"Article 240: National Security Council of {securityCouncilMembers}, {deploymentApprovals} deployment approvals"

end Kenya
