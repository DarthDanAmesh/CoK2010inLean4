import Kenya.Constitution

/-!
# Chapter Fourteen: national security

238(1) defines national security as protection against internal and external
threats; 238(2) subjects it to four principles — the Constitution and
Parliament, the rule of law, the diverse culture of the communities, and
equitable recruitment by the security organs. 239 names the organs, 240 the
National Security Council, 241 the Defence Forces, 243-245 the police.

What is not modelled: the definition's list of interests, the Council's
procedure, the command structure, and the deployment of the Forces.
-/

namespace Kenya

/-- 238(2)(a)-(d): the four principles national security is pursued under. -/
def securityPrinciples : Nat := 4

theorem four_security_principles : securityPrinciples = 4 := by decide

#eval s!"Article 238: national security is pursued under {securityPrinciples} principles"

end Kenya
