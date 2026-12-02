---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENT-09.01
  - ENT-09.02
  - ENT-09.03
  - ENT-09.README
concepts_tested:
  - AI criticality, dependency mapping and concentration risk
  - Continuity, degraded modes and recovery requirements
  - Enterprise AI resilience and dependency governance
---

# Interview Set — AI Criticality, Resilience & Dependency Governance (ENT-09)

> **Mode:** test · Canonical teaching remains in ENT-09  
> Risk (ENT-03), provider strategy (ENT-07), investment (ENT-08), PROD implementation referenced only.

## Source Note

- Adapted/deepened from ENT-09 lesson themes: criticality → continuity → resilience governance.
- Scenarios are hypothetical; no fabricated uptime, RTO/RPO or cost figures.

---

## Q1 — Comparison

### Question
How does AI criticality differ from AI risk?

### Expected Answer
Criticality: how important the AI-enabled business capability is and what happens if it becomes unavailable or degraded—reasoned from business context. Risk: what could go wrong, how severe, how likely, with what uncertainty (ENT-03). A low-risk capability can be highly critical (the business depends on it), and a high-risk one can be non-critical. Criticality is not derived from model sophistication.

### What the Interviewer Is Testing
The central ENT-09 distinction.

### Common Weak Answer
“Criticality is just the risk score.”

### Canonical Lesson
- ID: `ENT-09.01`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/01-AI-Criticality-Dependency-Mapping-and-Concentration-Risk.md`

### Difficulty
`junior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q2 — Definition

### Question
Define upstream, downstream, shared and common dependencies in an enterprise AI context.

### Expected Answer
Upstream: what the capability depends on. Downstream: what depends on the capability. Shared: a dependency used by multiple AI capabilities. Common: a dependency whose failure can affect multiple otherwise independent capabilities. Dependency existence, importance, criticality and concentration are different concepts to be reasoned separately.

### What the Interviewer Is Testing
Dependency vocabulary.

### Common Weak Answer
“Dependencies are libraries we import.”

### Canonical Lesson
- ID: `ENT-09.01`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/01-AI-Criticality-Dependency-Mapping-and-Concentration-Risk.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q3 — Scenario

### Question
Ten AI applications are built by independent teams, but all call the same provider through the same platform service. What does dependency analysis reveal?

### Expected Answer
Application-level independence does not imply enterprise-level independence: the shared platform and provider are common dependencies, creating correlated disruption and concentration. Map upstream and downstream relationships, identify critical dependencies, and ask whether the concentration is acceptable in context—it may be, given efficiency benefits. The outcome is a decision, not an automatic mandate to diversify (strategic diversification is ENT-07).

### What the Interviewer Is Testing
Concentration and correlated failure reasoning.

### Common Weak Answer
“They're separate apps, so failures are independent.”

### Canonical Lesson
- ID: `ENT-09.01`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/01-AI-Criticality-Dependency-Mapping-and-Concentration-Risk.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q4 — Why

### Question
Why are availability and continuity different, and which does the enterprise actually need?

### Expected Answer
Availability asks whether the AI capability is usable now. Continuity asks whether the business function can continue when it is unavailable or degraded. The business requirement is the outcome, so continuity may be met through manual processes or reduced functionality even when the AI is down. Define continuity requirements before disruption, not during it.

### What the Interviewer Is Testing
Outcome-based continuity.

### Common Weak Answer
“Continuity means 99.9% uptime.”

### Canonical Lesson
- ID: `ENT-09.02`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/02-AI-Continuity-Degraded-Modes-and-Recovery-Requirements.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q5 — How

### Question
How do you define a minimum viable AI capability and an acceptable degraded mode?

### Expected Answer
Start from the required business outcome and continuity tolerance (duration, degradation, delay, capacity, manual effort the business can accept). Identify the least AI-enabled function that preserves an acceptable outcome, and design intentional reductions—lower automation, narrower scope, human handling. Degraded operation can be a legitimate resilience state rather than a failure. How it is implemented belongs to PROD.

### What the Interviewer Is Testing
Requirements-first resilience.

### Common Weak Answer
“Run a second model as a hot standby.”

### Canonical Lesson
- ID: `ENT-09.02`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/02-AI-Continuity-Degraded-Modes-and-Recovery-Requirements.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q6 — Failure Analysis

### Question
A fallback to a second provider failed during an outage because both providers ran on the same cloud region and identity service. What was missed?

### Expected Answer
Alternative capabilities are not automatically independent. The fallback shared upstream dependencies with the primary—a common dependency—so the failure was correlated. Dependency mapping should have exposed it, and the fallback should have been judged for independence and sufficiency against continuity requirements. Remedy may be a different fallback type (including non-AI) rather than only another provider.

### What the Interviewer Is Testing
Independence of fallbacks.

### Common Weak Answer
“Add a third provider.”

### Canonical Lesson
- ID: `ENT-09.02`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/02-AI-Continuity-Degraded-Modes-and-Recovery-Requirements.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q7 — Comparison

### Question
How do enterprise recovery requirements differ from technical recovery procedures?

### Expected Answer
Recovery requirements state the capability or business state that must eventually be restored and the acceptable tolerance—an enterprise outcome. Technical RTO/RPO, backup, replication, failover, restoration and runbooks are implementation owned by production engineering. ENT-09 asks what must be restored and how soon it matters; PROD asks how.

### What the Interviewer Is Testing
ENT-09 vs PROD boundary.

### Common Weak Answer
“Recovery means backups and failover.”

### Canonical Lesson
- ID: `ENT-09.02`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/02-AI-Continuity-Degraded-Modes-and-Recovery-Requirements.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q8 — Trade-off

### Question
When is strategic redundancy justified, and what does it cost?

### Expected Answer
When criticality and continuity requirements make the cost of disruption exceed the cost and complexity of keeping alternative paths. High criticality does not automatically require multi-provider architecture or zero degradation; degraded modes or fallbacks may suffice. Redundancy adds cost, drift between paths and governance burden; funding trade-offs go to ENT-08. Redundancy must be tested and remain sufficient as dependencies change.

### What the Interviewer Is Testing
Proportional resilience.

### Common Weak Answer
“Critical systems always need active-active across providers.”

### Canonical Lesson
- ID: `ENT-09.03`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/03-Enterprise-AI-Resilience-and-Dependency-Governance.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q9 — Definition

### Question
Distinguish resilience strategy, resilience posture and resilience treatment.

### Expected Answer
Strategy: the intended enterprise approach to maintaining resilience. Posture: the current state relative to established requirements. Treatment: a specific action to address resilience exposure. Evaluate posture against requirements; material gaps drive treatment decisions. A good decision records the change, consequence, treatment, rationale and reassessment trigger.

### What the Interviewer Is Testing
Governance vocabulary for resilience.

### Common Weak Answer
“Strategy, posture and treatment all mean the DR plan.”

### Canonical Lesson
- ID: `ENT-09.03`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/03-Enterprise-AI-Resilience-and-Dependency-Governance.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q10 — Scenario

### Question
A provider announces a material model deprecation affecting three capabilities of differing criticality. How does dependency governance respond?

### Expected Answer
Treat it as a material dependency change that triggers reassessment of resilience posture: map affected capabilities and downstream consumers, check continuity requirements and fallback sufficiency per criticality, decide treatment (adapt, substitute, degrade, accept) and record rationale and the next trigger. Prioritize by criticality, not by who complains. Strategic provider/exit options are ENT-07; whether governance reapproval is required is ENT-02/ENT-03.

### What the Interviewer Is Testing
Change-driven reassessment.

### Common Weak Answer
“Engineering will migrate when ready.”

### Canonical Lesson
- ID: `ENT-09.03`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/03-Enterprise-AI-Resilience-and-Dependency-Governance.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q11 — Engineering Judgment

### Question
Centralizing on one AI platform improves efficiency but increases concentration. How do you decide?

### Expected Answer
Concentration is not automatically a defect; ask whether it is acceptable in context. Weigh efficiency and governance benefits against the criticality of dependent capabilities, correlated-failure consequences, and available fallbacks or degraded modes. Treat concentrated critical dependencies where exposure exceeds tolerance, and review as the platform grows. Platform architecture trade-offs are ENT-06; provider diversification is ENT-07.

### What the Interviewer Is Testing
Contextual judgment on concentration.

### Common Weak Answer
“Centralization is always a single point of failure.”

### Canonical Lesson
- ID: `ENT-09.03`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/03-Enterprise-AI-Resilience-and-Dependency-Governance.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
How do you separate ENT-09 from ENT-03, ENT-07 and PROD when answering a resilience question?

### Expected Answer
ENT-09: what resilience a capability requires from its criticality, dependencies, continuity needs and concentration, and how that is governed over time. ENT-03: risk, impact, treatment and assurance. ENT-07: provider selection, portability, diversification and exit strategy. PROD: technical reliability, recovery and operations. Do not reduce resilience to uptime, generic risk scoring or disaster recovery.

### What the Interviewer Is Testing
Boundary discipline.

### Common Weak Answer
“Resilience is risk management plus DR.”

### Canonical Lesson
- ID: `ENT-09.README`
- Path: `docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
