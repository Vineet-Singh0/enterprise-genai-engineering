---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENT-01.01
  - ENT-01.02
  - ENT-01.03
  - ENT-01.README
concepts_tested:
  - Enterprise AI capabilities and architectural boundaries
  - Centralized federated and hybrid operating models
  - Architecture principles trade-offs and decisions
---

# Interview Set — Enterprise AI Capability Architecture & Operating Models (ENT-01)

> **Mode:** test · Canonical teaching remains in ENT-01  
> Governance (ENT-02), integration (ENT-06), providers/economics (ENT-07/08) referenced only.

## Source Note

- Adapted from ENT-01 boundary/decision themes.
- Scenario reasoning prioritized at mid/senior levels.

---

## Q1 — Definition

### Question
What is an enterprise AI capability, and how does it differ from an AI application or technical component?

### Expected Answer
A capability is an organizational ability to deliver AI outcomes with defined boundaries and ownership. An application realizes or consumes capabilities; a component is an implementation piece. Mixing these grains causes wrong reuse, ownership, and architecture decisions.

### What the Interviewer Is Testing
Capability grain.

### Common Weak Answer
“Capability means we deployed a model API.”

### Canonical Lesson
- ID: `ENT-01.01`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why do poorly defined capability and architectural boundaries create enterprise problems?

### Expected Answer
Unclear begin/end lines produce overlapping ownership, hidden coupling, duplicated platforms, and blame gaps when failures cross teams. Boundaries answer what belongs inside, what is shared vs domain-specific, and where responsibility changes.

### What the Interviewer Is Testing
Boundary necessity.

### Common Weak Answer
“Boundaries are org-chart bureaucracy.”

### Canonical Lesson
- ID: `ENT-01.01`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Comparison

### Question
When would a shared AI capability be preferable to a domain-specific one, and when is the reverse true?

### Expected Answer
Shared when reuse, consistency, and specialized central expertise dominate and domains share similar needs. Domain-specific when local workflows, data, or optimization needs diverge enough that forced sharing creates coupling and poor fit. Decide from consumers, boundaries, and trade-offs—not slogans.

### What the Interviewer Is Testing
Shared vs domain judgment.

### Common Weak Answer
“Everything should be a shared platform.”

### Canonical Lesson
- ID: `ENT-01.01`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
Compare centralized, federated, and hybrid AI operating models: what does each optimize, and what fails if chosen blindly?

### Expected Answer
Centralized optimizes standardization/reuse/control but risks bottlenecks and poor domain fit. Federated optimizes autonomy/speed but risks fragmentation and uneven quality. Hybrid seeks shared platforms with domain ownership—fails when seams/decision authority stay ambiguous. Selection is contextual.

### What the Interviewer Is Testing
Operating-model conditions.

### Common Weak Answer
“Large enterprises must be centralized.”

### Canonical Lesson
- ID: `ENT-01.02`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/02-Centralized-Federated-and-Hybrid-AI-Operating-Models.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Scenario

### Question
An enterprise wants one centralized AI platform for every business unit. What architectural and operating-model questions would you ask before approving that design?

### Expected Answer
Ask what capabilities are truly shared vs domain-specific; whether unit needs diverge; who owns platform vs domain responsibilities; standardization vs local optimization trade-offs; coupling risks; and how exceptions are handled. Do not approve on “one platform” branding alone. Governance approvals are ENT-02—here focus on structure/ops-model fitness.

### What the Interviewer Is Testing
Pre-approval architecture interrogation.

### Common Weak Answer
Immediately endorsing centralization as enterprise best practice.

### Canonical Lesson
- ID: `ENT-01.02` / `ENT-01.01`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/02-Centralized-Federated-and-Hybrid-AI-Operating-Models.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q6 — Definition

### Question
How do architecture principles, rules, and constraints differ when defending an enterprise AI design?

### Expected Answer
Principles guide judgment; rules are more prescriptive norms; constraints are hard limits (regulatory, capacity, dependency). Defensible decisions cite which apply, what options were considered, and why—without treating preferences as constraints.

### What the Interviewer Is Testing
Decision vocabulary.

### Common Weak Answer
Using “principle,” “rule,” and “constraint” interchangeably.

### Canonical Lesson
- ID: `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/03-Enterprise-AI-Architecture-Principles-Boundaries-and-Decisions.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q7 — How

### Question
How would you structure the defense of an enterprise AI architecture decision in an interview?

### Expected Answer
State the capability/problem; list options; name principles/constraints/criteria; make trade-offs explicit (reuse vs coupling, standardization vs flexibility, central control vs autonomy); state the choice and consequences; note what was deferred to other owners (governance, integration, providers). Prefer rationale over fashion.

### What the Interviewer Is Testing
Decision defense method.

### Common Weak Answer
“We followed industry standard architecture.”

### Canonical Lesson
- ID: `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/03-Enterprise-AI-Architecture-Principles-Boundaries-and-Decisions.md`

### Difficulty
`senior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q8 — Architecture / Boundary

### Question
How is an enterprise AI architecture decision different from an enterprise AI governance decision?

### Expected Answer
Architecture decides what capabilities, components, boundaries, and relationships should exist and how work is operated. Governance decides who is accountable, who has decision rights, who approves, and how control persists over the lifecycle (ENT-02). They interact but answer different questions.

### What the Interviewer Is Testing
ENT-01 ↔ ENT-02 boundary.

### Common Weak Answer
“Governance is architecture with approvals.”

### Canonical Lesson
- ID: `ENT-01.README`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q9 — Architecture / Boundary

### Question
Where does ENT-01 stop and ENT-06 begin when someone proposes “shared platforms, gateways, and control planes”?

### Expected Answer
ENT-01 may identify the need for shared capabilities and operating-model placement. ENT-06 owns enterprise integration, shared platform interfaces, interoperability, and Enterprise AI Control Architecture depth. Don’t expand ENT-01 into interface/control-architecture design.

### What the Interviewer Is Testing
ENT-01 ↔ ENT-06 boundary.

### Common Weak Answer
Explaining Kubernetes control planes as ENT-01 content.

### Canonical Lesson
- ID: `ENT-01.README` / `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q10 — Failure Analysis

### Question
A “shared AI capability” becomes a bottleneck and domains build shadow stacks. What ENT-01 failure modes are plausible?

### Expected Answer
Over-centralization without hybrid seams; unclear shared vs domain boundaries; standardization that blocks legitimate local needs; missing operating-level decision authority at the edge. Fix by reassessing capability boundaries and operating-model fit—not only adding headcount to the central team.

### What the Interviewer Is Testing
Operating-model failure diagnosis.

### Common Weak Answer
“Domains are non-compliant; force them onto the platform.”

### Canonical Lesson
- ID: `ENT-01.02`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/02-Centralized-Federated-and-Hybrid-AI-Operating-Models.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q11 — Scenario

### Question
Two options: (A) one enterprise embedding/search capability used by all products; (B) each product owns its retrieval stack. What ENT-01 criteria would you use—without redesigning RET algorithms?

### Expected Answer
Compare shared reuse/consistency vs domain-specific access patterns and coupling; clarify capability boundary (search capability vs product UX); note operating-model implications for ownership. Retrieval mechanics stay in RET; provider choice implications may touch ENT-07—keep ENT-01 on structure/ops trade-offs.

### What the Interviewer Is Testing
Capability decision under AI-specific context without absorbing RET.

### Common Weak Answer
Deep ANN/ranking debate as the architecture answer.

### Canonical Lesson
- ID: `ENT-01.01` / `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q12 — Trade-off

### Question
Explain the trade-off between reuse and coupling in enterprise AI architecture decisions.

### Expected Answer
Reuse reduces duplication and concentrates expertise; coupling means changes in a shared capability ripple across consumers. Good boundaries limit accidental coupling while preserving intentional reuse. Maximize reuse without unbounded shared dependencies.

### What the Interviewer Is Testing
Reuse/coupling judgment.

### Common Weak Answer
“Reuse is always good.”

### Canonical Lesson
- ID: `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/03-Enterprise-AI-Architecture-Principles-Boundaries-and-Decisions.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q13 — Engineering Judgment

### Question
Why must an architecture decision state consequences, not only the chosen option?

### Expected Answer
Consequences reveal what was traded away (autonomy, speed, flexibility, local optimization) and what new dependencies appear. Without consequences, “decisions” are preferences. Interview-quality defense shows awareness of follow-on impacts across teams and later ENT concerns without re-teaching those chapters.

### What the Interviewer Is Testing
Consequence-aware architecture judgment.

### Common Weak Answer
Listing a diagram without impacts.

### Canonical Lesson
- ID: `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/03-Enterprise-AI-Architecture-Principles-Boundaries-and-Decisions.md`

### Difficulty
`mid`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`
