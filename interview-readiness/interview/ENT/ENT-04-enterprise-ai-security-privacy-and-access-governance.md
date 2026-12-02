---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENT-04.01
  - ENT-04.02
  - ENT-04.03
  - ENT-04.README
concepts_tested:
  - AI security, privacy and access governance
  - Identity, authorization and AI access boundaries
  - Security and privacy controls and governance integration
---

# Interview Set — Enterprise AI Security, Privacy & Access Governance (ENT-04)

> **Mode:** test · Canonical teaching remains in ENT-04  
> Risk (ENT-03), data governance (ENT-05), propagation architecture (ENT-06), PROD implementation referenced only.

## Source Note

- Adapted/deepened from ENT-04 lesson themes and governance-integration framing.
- Scenarios are hypothetical; no fabricated enterprise metrics; no vendor product detail.

---

## Q1 — Definition

### Question
Distinguish authentication, authorization and enforcement for an enterprise AI system.

### Expected Answer
Authentication verifies a claimed identity. Authorization decides what that principal may do to which resource or capability under which conditions. Enforcement is where the decision is actually constrained. A policy that is not enforced at the boundary is intent, not control. Principals include users, services, AI applications and agents.

### What the Interviewer Is Testing
Precise access vocabulary.

### Common Weak Answer
“Login handles it.”

### Canonical Lesson
- ID: `ENT-04.02`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/02-Identity-Authorization-and-AI-Access-Boundaries.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why is enterprise AI security broader than protecting the model?

### Expected Answer
AI systems create multiple boundaries: inputs, outputs, retrieval sources, tools and capabilities, external providers, logs/telemetry and downstream systems. Each transition can introduce security, privacy, access or trust-boundary concerns. Governance must cover information flows and capabilities, not just model weights or endpoints.

### What the Interviewer Is Testing
Boundary thinking for AI.

### Common Weak Answer
“We hardened the model endpoint.”

### Canonical Lesson
- ID: `ENT-04.01`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/01-AI-Security-Privacy-and-Access-Governance.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Comparison

### Question
How do security and privacy differ, and why can't one team's controls simply cover both?

### Expected Answer
Security protects systems, information, identities, capabilities and interactions. Privacy concerns appropriate processing of information about people: purpose, minimization, appropriate use and sharing, deliberate retention, secondary-use review. They overlap (access control serves both) but a secure system can still process personal information inappropriately. Governance needs explicit ownership for each.

### What the Interviewer Is Testing
Not merging privacy into security.

### Common Weak Answer
“Privacy is just encryption and access control.”

### Canonical Lesson
- ID: `ENT-04.01`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/01-AI-Security-Privacy-and-Access-Governance.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q4 — Scenario

### Question
An enterprise copilot answers using a service identity with broad read access. A user without entitlement to HR files receives HR content. What went wrong and what governance fix applies?

### Expected Answer
The user's authorization was not carried into or independently enforced at the data boundary; the AI component's access exceeded the user's—a confused-deputy exposure. Fix: authorize at each meaningful boundary (user, app, capability, data), scope the AI principal's access via least privilege, and decide whose entitlements apply in which conditions. Mechanics of propagating identity context are ENT-06; classification/ownership of HR data is ENT-05.

### What the Interviewer Is Testing
Per-boundary authorization and delegation reasoning.

### Common Weak Answer
“Add a prompt instruction not to reveal HR data.”

### Canonical Lesson
- ID: `ENT-04.02`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/02-Identity-Authorization-and-AI-Access-Boundaries.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q5 — How

### Question
How do you apply least privilege and separation of duties to AI applications, agents and tools?

### Expected Answer
Grant the minimum scope, action, duration and context required; prefer narrow, purpose-bound access over standing broad access. Separate conflicting duties—for example, the principal that proposes an action should not be the sole authority that approves or administers its own permissions. Govern the access lifecycle: request, approve, grant, use, review, revoke. Tool-execution mechanics belong to AGT.

### What the Interviewer Is Testing
Applying classic principles to non-human principals.

### Common Weak Answer
“Give the agent admin so it doesn't fail.”

### Canonical Lesson
- ID: `ENT-04.02`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/02-Identity-Authorization-and-AI-Access-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q6 — Failure Analysis

### Question
An access review shows AI service accounts retaining permissions from a retired pilot. What lifecycle governance failed?

### Expected Answer
Access lifecycle and revocation: no trigger tied access to purpose end, no periodic review, and unclear ownership of the grant. Permissions outlived their justification. Fix with defined owners, time-bound or purpose-bound grants, review cadence, revocation on change/retirement, and evidence that revocation occurred. Authorization failure handling should default safely.

### What the Interviewer Is Testing
Access lifecycle, not just initial grant.

### Common Weak Answer
“We'll clean up accounts in the annual audit.”

### Canonical Lesson
- ID: `ENT-04.02`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/02-Identity-Authorization-and-AI-Access-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q7 — Definition

### Question
Explain preventive, detective and corrective controls and why each needs an objective, owner and evidence.

### Expected Answer
Preventive controls stop an undesirable event; detective controls identify it; corrective controls restore or limit consequences. Governance links requirement → control objective → control → evidence → review. Without objective, owner and evidence, a control cannot be shown to be effective or maintained.

### What the Interviewer Is Testing
Control governance chain.

### Common Weak Answer
“Controls are firewalls and encryption.”

### Canonical Lesson
- ID: `ENT-04.03`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/03-AI-Security-Privacy-Controls-and-Governance-Integration.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q8 — Engineering Judgment

### Question
How would you judge whether a security or privacy control is effective rather than merely present?

### Expected Answer
Check intent, coverage, enforcement, exception management, bypass resistance, monitoring, evidence and review. A control can exist yet cover only some paths, be bypassed by an alternate integration, or lack current evidence. Effectiveness claims should be tied to the control objective and revisited after material change.

### What the Interviewer Is Testing
Effectiveness vs existence.

### Common Weak Answer
“It's in the policy and the platform has it.”

### Canonical Lesson
- ID: `ENT-04.03`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/03-AI-Security-Privacy-Controls-and-Governance-Integration.md`

### Difficulty
`mid`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q9 — Trade-off

### Question
What are the trade-offs of relying on shared platform controls versus application-specific controls?

### Expected Answer
Shared controls give consistency, reuse and lower per-team effort; they risk blind inheritance and a single point of failure. Application-specific controls fit local context but vary in quality. Shared platforms provide inherited controls but do not remove application-level responsibility. Explicitly allocate control ownership across enterprise, platform, application, data/business and provider, and record what is inherited.

### What the Interviewer Is Testing
Shared-responsibility reasoning.

### Common Weak Answer
“The platform team handles security.”

### Canonical Lesson
- ID: `ENT-04.03`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/03-AI-Security-Privacy-Controls-and-Governance-Integration.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q10 — Scenario

### Question
A team cannot meet a required control before a launch date and requests an exception. What governance conditions make this defensible?

### Expected Answer
Documented exception with a named approver within decision rights (ENT-02), explicit risk acknowledgment informed by ENT-03, a compensating control addressing the objective, time bound, evidence and monitoring, and a reassessment trigger. Without expiry and owner, exceptions become permanent drift. Speed alone is not a justification.

### What the Interviewer Is Testing
Exception and compensating-control discipline.

### Common Weak Answer
“Ship now; fix security in the next sprint.”

### Canonical Lesson
- ID: `ENT-04.03`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/03-AI-Security-Privacy-Controls-and-Governance-Integration.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q11 — Failure Analysis

### Question
Why can logging and telemetry for an AI system become a security or privacy problem?

### Expected Answer
Prompts, outputs, retrieved content and traces may contain sensitive or personal information; logs add copies, new access paths, retention and sharing surfaces. Governance should decide what is logged, who may access it, how long it is retained, and how it is protected—balancing evidence and detection value against exposure. Retention rules in depth belong to ENT-05.

### What the Interviewer Is Testing
Awareness of secondary exposure surfaces.

### Common Weak Answer
“More logging is always better for security.”

### Canonical Lesson
- ID: `ENT-04.01`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/01-AI-Security-Privacy-and-Access-Governance.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
How do you separate ENT-04 from ENT-03, ENT-05 and ENT-06 when presenting an AI security design?

### Expected Answer
ENT-04: who/what may access what, and how security/privacy controls are owned, evidenced and reviewed. ENT-03: risk, impact and assurance substance. ENT-05: information ownership, classification, usage and retention. ENT-06: how identity and security context travel across integration boundaries. Avoid turning the answer into a generic cybersecurity or IAM-product tour.

### What the Interviewer Is Testing
Boundary discipline across ENT.

### Common Weak Answer
“It's all security—one team owns it.”

### Canonical Lesson
- ID: `ENT-04.README`
- Path: `docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
