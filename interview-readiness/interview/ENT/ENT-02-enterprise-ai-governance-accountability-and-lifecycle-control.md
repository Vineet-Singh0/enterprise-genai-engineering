---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENT-02.01
  - ENT-02.02
  - ENT-02.03
  - ENT-02.README
concepts_tested:
  - AI governance accountability and decision rights
  - Governance operating models and control mechanisms
  - Lifecycle governance and material change control
---

# Interview Set — Enterprise AI Governance, Accountability & Lifecycle Control (ENT-02)

> **Mode:** test · Canonical teaching remains in ENT-02  
> Architecture (ENT-01), risk (ENT-03), security/data (ENT-04/05) referenced only.

## Source Note

- Adapted/deepened from ENT-02 interview and accountability themes.
- Scenarios kept hypothetical; no fabricated enterprise metrics.

---

## Q1 — Definition

### Question
Distinguish accountability, responsibility, and decision rights in enterprise AI governance.

### Expected Answer
Accountability: who answers for the outcome/obligation. Responsibility: who performs the work. Decision right: who has authority to make a specific decision. They may sit with different parties; never infer accountability merely from who implements.

### What the Interviewer Is Testing
Core governance vocabulary.

### Common Weak Answer
Treating the three as the same “owner.”

### Canonical Lesson
- ID: `ENT-02.01`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/01-AI-Governance-Accountability-and-Decision-Rights.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why do enterprise AI systems require explicit accountability and decision rights rather than informal collaboration?

### Expected Answer
Many parties contribute (business, platform, data, security, providers). Without explicit authority, enterprises get involvement without decision clarity—an accountability gap. AI changes (models, data, autonomy, purpose) amplify the need for clear who-decides/who-answers.

### What the Interviewer Is Testing
Motivation for explicit governance.

### Common Weak Answer
“Agile teams don’t need RACI for AI.”

### Canonical Lesson
- ID: `ENT-02.01`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/01-AI-Governance-Accountability-and-Decision-Rights.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
How does governance become operational rather than remaining assigned responsibility or policy text?

### Expected Answer
Through a governance operating model plus mechanisms: decision forums, approvals, escalations, exceptions, control ownership, evidence/traceability, workflows/checkpoints, and monitoring of obligations. Names on a slide without mechanisms are not operational governance.

### What the Interviewer Is Testing
Policy vs mechanisms.

### Common Weak Answer
“We published an AI policy.”

### Canonical Lesson
- ID: `ENT-02.02`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/02-Governance-Operating-Models-and-Control-Mechanisms.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
When might centralized AI governance be appropriate, and what failure mode appears if it is over-applied?

### Expected Answer
Appropriate when consistency, scarce expertise, and high-stakes escalations dominate. Over-application creates bottlenecks and bypass incentives. Federated/hybrid alternatives may fit when domains need local speed with shared mechanisms—clarity of control ownership remains essential.

### What the Interviewer Is Testing
Governance operating-model conditions.

### Common Weak Answer
“Central governance is always safer.”

### Canonical Lesson
- ID: `ENT-02.02`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/02-Governance-Operating-Models-and-Control-Mechanisms.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Scenario

### Question
A business unit wants to bypass a central AI governance mechanism to ship faster. What governance questions must be resolved?

### Expected Answer
Clarify which decision rights the mechanism holds; whether an exception path exists; who may grant exceptions; what evidence/conditions attach; escalation if unresolved; and how accountability remains assigned if bypassed. Do not treat speed alone as authority. Architecture fitness is ENT-01; here the issue is authority/control.

### What the Interviewer Is Testing
Bypass/exception reasoning.

### Common Weak Answer
“Let them ship; govern later.”

### Canonical Lesson
- ID: `ENT-02.01` / `ENT-02.02`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/02-Governance-Operating-Models-and-Control-Mechanisms.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q6 — Definition

### Question
What is a material change in an enterprise AI context?

### Expected Answer
A change that can meaningfully alter the system’s risk, impact, behavior, authority, data exposure, operational characteristics, or governance obligations. Materiality is contextual; not every edit is material, and material changes are not limited to model weight updates.

### What the Interviewer Is Testing
Materiality definition.

### Common Weak Answer
“Any code commit to the AI service.”

### Canonical Lesson
- ID: `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q7 — Why

### Question
Why is AI governance a lifecycle concern rather than a one-time launch approval?

### Expected Answer
Initial approval rests on scope, intended use, evidence, assumptions, and conditions that change over time. Material changes can invalidate those assumptions, so governance must include continuing review, reassessment, and sometimes reapproval—with traceability of what was decided when.

### What the Interviewer Is Testing
Lifecycle continuity.

### Common Weak Answer
“Once legal signed off, we’re done.”

### Canonical Lesson
- ID: `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q8 — Scenario

### Question
An AI system changes from internal productivity assistance to customer-facing decision support. Why might that be a material lifecycle change even if the model checkpoint is unchanged?

### Expected Answer
Purpose, users, authority, and impact profile changed. Governance assumptions about human involvement, accountability, approvals, and acceptable use may no longer hold—triggering reassessment. Model identity is only one axis of materiality.

### What the Interviewer Is Testing
Non-model materiality.

### Common Weak Answer
“Same model ⇒ no governance action.”

### Canonical Lesson
- ID: `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q9 — Scenario

### Question
A model provider changes materially. Who decides whether the enterprise must reassess the AI capability, and what should that decision consider?

### Expected Answer
The parties with the relevant decision rights for provider/dependency and governed system changes (may include designated governance authority and accountable business/system owners—exact mapping is enterprise-specific but must be explicit). Assess materiality beyond API sameness: behavior, data handling, contracts, geography, obligations. Provider strategy substance → ENT-07; here focus on governance response.

### What the Interviewer Is Testing
Provider change as governance event.

### Common Weak Answer
“Engineering can swap providers if latency improves.”

### Canonical Lesson
- ID: `ENT-02.03` / `ENT-02.01`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q10 — Comparison

### Question
What is the difference between reassessment and reapproval after a change?

### Expected Answer
Reassessment evaluates whether the change affects existing governance decisions and what response is required. Reapproval is a formal approval outcome when the affected authority must approve the changed state. Not every reassessment requires full reapproval—responses should be proportional.

### What the Interviewer Is Testing
Proportional governance response.

### Common Weak Answer
Equating every review with a full re-sign ceremony.

### Canonical Lesson
- ID: `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q11 — Failure Analysis

### Question
What is governance drift, and how do lifecycle controls reduce it?

### Expected Answer
Drift is divergence of the live system from the assumptions/conditions/decisions under which it was governed. Lifecycle checkpoints, material-change classification, evidence/traceability, and reassessment reduce silent divergence. Without them, approvals age into fiction.

### What the Interviewer Is Testing
Drift concept.

### Common Weak Answer
“Drift means model accuracy dropped.”

### Canonical Lesson
- ID: `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q12 — Engineering Judgment

### Question
How would you keep AI governance from becoming a delivery bottleneck while still preventing unsafe bypasses?

### Expected Answer
Use proportional change classification, delegated authority for routine changes, clear escalation for uncertain/material cases, evidence collection that is usable, and deeper review only when materiality warrants. Bottleneck avoidance is design of mechanisms—not abandoning decision rights.

### What the Interviewer Is Testing
Throughput vs control balance.

### Common Weak Answer
Removing approvals to “move fast.”

### Canonical Lesson
- ID: `ENT-02.02` / `ENT-02.03`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q13 — Architecture / Boundary

### Question
How should an interview answer separate ENT-02 governance from ENT-03 risk/assurance and ENT-01 architecture when discussing a high-impact AI system?

### Expected Answer
ENT-01: what capability/structure should exist. ENT-02: who is accountable, who decides/approves, how controls and lifecycle reassessment work. ENT-03: risk/impact analysis, oversight, and assurance evidence substance. Reference neighbors; don’t deliver a risk-methodology or capability-architecture lecture inside ENT-02.

### What the Interviewer Is Testing
Multi-chapter boundary discipline.

### Common Weak Answer
Merging architecture, risk frameworks, and approvals into one undifferentiated “governance” essay.

### Canonical Lesson
- ID: `ENT-02.README`
- Path: `docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
