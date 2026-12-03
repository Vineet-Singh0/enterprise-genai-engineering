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
**Authentication** verifies a claimed identity; **authorization** decides what that principal may do to which resource or capability under which conditions; **enforcement** is where the decision is actually constrained. A policy that is not enforced at the boundary is intent, not control. Principals include users, services, AI applications, and agents. Trade-off: strong identity without authorization/enforcement still over-exposes data and tools. Misconception: “login handles it.” Decision: design identity, authorization decision, and enforcement as separate controls at each meaningful AI boundary, and verify enforcement with evidence.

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
Enterprise AI security is broader than protecting the model because systems create multiple boundaries—inputs, outputs, retrieval sources, tools and capabilities, external providers, logs/telemetry, and downstream systems. Each transition can introduce security, privacy, access, or trust-boundary concerns. Governance must cover information flows and capabilities, not just model weights or endpoints. Trade-off: endpoint hardening alone leaves retrieval, tools, and telemetry paths open. Misconception: “we hardened the model endpoint.” Decision: inventory AI trust boundaries and assign control ownership for each flow and capability.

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
**Security** protects systems, information, identities, capabilities, and interactions. **Privacy** concerns appropriate processing of information about people—purpose, minimization, appropriate use and sharing, deliberate retention, and secondary-use review. They overlap (access control serves both), but a secure system can still process personal information inappropriately. Governance needs explicit ownership for each. Trade-off: folding privacy into “security” misses purpose and retention obligations. Misconception: privacy is just encryption and access control. Decision: assign security and privacy owners, map overlapping controls, and keep privacy-specific reviews for purpose and secondary use.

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
The user’s authorization was not carried into or independently enforced at the data boundary; the AI component’s access exceeded the user’s—a confused-deputy exposure. Fix by authorizing at each meaningful boundary (user, app, capability, data), scoping the AI principal via least privilege, and deciding whose entitlements apply under which conditions. Trade-off: broad service identities simplify engineering but amplify over-access. Misconception: “add a prompt instruction not to reveal HR data.” Decision: enforce entitlements at the data boundary; leave identity-context propagation mechanics to ENT-06 and HR classification/ownership to ENT-05.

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
Apply least privilege by granting the minimum scope, action, duration, and context required—prefer narrow, purpose-bound access over standing broad access. Separate duties so the principal that proposes an action is not the sole authority that approves or administers its own permissions. Govern the access lifecycle: request, approve, grant, use, review, revoke. Trade-off: over-narrow grants cause failure cascades; over-broad grants create standing blast radius. Misconception: “give the agent admin so it doesn’t fail.” Decision: scope AI apps, agents, and tools as first-class principals with lifecycle-managed grants; leave tool-execution mechanics to AGT.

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
This is an access-lifecycle and revocation failure: no trigger tied access to purpose end, no periodic review, and unclear ownership of the grant—so permissions outlived their justification. Fix with defined owners, time-bound or purpose-bound grants, review cadence, revocation on change/retirement, and evidence that revocation occurred; authorization failure handling should default safely. Trade-off: annual cleanup alone leaves long windows of over-privilege. Misconception: “we’ll clean up in the annual audit.” Decision: bind grants to purpose and retirement events, not just initial provisioning.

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
**Preventive** controls stop an undesirable event; **detective** controls identify it; **corrective** controls restore or limit consequences. Governance links requirement → control objective → control → evidence → review. Without objective, owner, and evidence, a control cannot be shown effective or maintained over time. Trade-off: buying tools without objectives creates shelfware that cannot prove effectiveness. Misconception: “controls are firewalls and encryption.” Decision: for each control, state the objective it serves, name the owner who maintains it, and define the evidence and review cadence that would show it is working—or force redesign.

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
Judge effectiveness by intent, coverage, enforcement, exception management, bypass resistance, monitoring, evidence, and review—not by presence on a platform checklist. A control can exist yet cover only some paths, be bypassed by an alternate integration, or lack current evidence. Effectiveness claims should map to the control objective and be revisited after material change. Trade-off: existence proofs are cheap; effectiveness proofs cost ongoing evidence. Misconception: “it’s in the policy and the platform has it.” Decision: test coverage and bypass paths, require current evidence, and reassess after material change.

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
Shared platform controls give consistency, reuse, and lower per-team effort, but risk blind inheritance and a single point of failure. Application-specific controls fit local context but vary in quality. Shared platforms provide inherited controls yet do not remove application-level responsibility. Explicitly allocate ownership across enterprise, platform, application, data/business, and provider, and record what is inherited. Trade-off: “platform handles security” creates orphaned residual obligations. Misconception: shared controls erase app duty. Decision: document the shared-responsibility matrix and verify inherited controls against application-specific gaps.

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
A defensible exception needs a documented approval within decision rights (ENT-02), explicit risk acknowledgment informed by ENT-03, a compensating control that still addresses the objective, a time bound, evidence and monitoring, and a reassessment trigger. Without expiry and owner, exceptions become permanent drift. Speed alone is not justification. Trade-off: zero exceptions create shadow shipping; open-ended exceptions erase the control. Misconception: “ship now; fix security next sprint.” Decision: grant only conditioned, time-bound exceptions with named owners, compensating controls, and an expiry that forces revisit.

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
Logging and telemetry can become security or privacy problems because prompts, outputs, retrieved content, and traces may contain sensitive or personal information—creating new copies, access paths, retention, and sharing surfaces. Governance should decide what is logged, who may access it, how long it is retained, and how it is protected, balancing detection/evidence value against exposure. Trade-off: more logging helps incident response but expands the sensitive corpus. Misconception: more logging is always better for security. Decision: minimize sensitive content in logs, control access/retention, and leave retention-rule depth to ENT-05.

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
ENT-04 owns who/what may access what, and how security/privacy controls are owned, evidenced, and reviewed. ENT-03 owns risk, impact, and assurance substance. ENT-05 owns information ownership, classification, usage, and retention. ENT-06 owns how identity and security context travel across integration boundaries. Avoid a generic cybersecurity or IAM-product tour. Trade-off: “one security team owns it all” collapses chapter ownership. Misconception: risk, data, and access are one checklist. Decision: present access/privacy control governance here; reference neighbors without absorbing their depth or product catalogs.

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
