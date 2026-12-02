---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-01.01
  - PROD-01.02
  - PROD-01.03
  - PROD-01.README
concepts_tested:
  - AI capability vs production AI system
  - Requirements, responsibility, and boundaries
  - Component and service boundaries
  - Workload characteristics and trade-offs
  - Boundaries vs later PROD chapters
---

# Interview Set — Production AI System Foundations (PROD-01)

> **Mode:** test · Canonical teaching remains in PROD-01  
> Vendor-neutral: name tools only as optional examples.

## Q1 — Definition

### Question
What is the difference between an AI capability and a production AI system?

### Expected Answer
A capability is something that can produce useful AI output (e.g., a prototype). A production AI system is that capability plus users and consumers, functional and operational requirements, responsibilities, dependencies, boundaries, ownership, and constraints. Production adds everything required to deliver the capability dependably.

### What the Interviewer Is Testing
Whether you separate “it works” from “it is a system someone is accountable for.”

### Common Weak Answer
“Production is just deploying the model.”

### Canonical Lesson
- ID: `PROD-01.01`
- Path: `docs/06-PROD/PROD-01-Production-AI-System-Foundations/01-Production-AI-Problem-and-Production-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — Why

### Question
Why should operational requirements be defined before architecture rather than after?

### Expected Answer
Operational requirements (latency, availability, cost, ownership, data handling) constrain which architectures are viable. Adding them late forces redesign of boundaries, sync/async choices, and dependencies. Requirements → responsibilities → boundaries → architecture is the intended order.

### What the Interviewer Is Testing
Requirements-first architecture reasoning.

### Common Weak Answer
“We can tune performance and reliability later.”

### Canonical Lesson
- ID: `PROD-01.01`
- Path: `docs/06-PROD/PROD-01-Production-AI-System-Foundations/01-Production-AI-Problem-and-Production-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q3 — How (problem framing)

### Question
Given a new “document summarization” capability, how would you frame it as a production problem?

### Expected Answer
Identify the capability; users and consumers; functional vs operational requirements; responsibilities (including hidden ones like retries, auditing, cost control); external dependencies; constraints; draw the system boundary and ownership; only then consider architectural implications.

### What the Interviewer Is Testing
A structured framing method vs jumping to components.

### Common Weak Answer
“Put the model behind an API and add a queue.”

### Canonical Lesson
- ID: `PROD-01.01`
- Path: `docs/06-PROD/PROD-01-Production-AI-System-Foundations/01-Production-AI-Problem-and-Production-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q4 — Boundary concepts

### Question
Is a system boundary the same as a deployment boundary or a team ownership boundary?

### Expected Answer
No. A system boundary defines responsibility and what is inside vs outside; deployment boundaries describe where things run; team ownership describes who maintains them. They may align but need not; conflating them leads to wrong splits and unclear accountability.

### What the Interviewer Is Testing
Precision about three kinds of boundaries.

### Common Weak Answer
“A boundary is a microservice.”

### Canonical Lesson
- ID: `PROD-01.01` / `PROD-01.02`
- Path: `docs/06-PROD/PROD-01-Production-AI-System-Foundations/02-Production-AI-System-Architecture-and-Service-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q5 — Trade-off

### Question
A team proposes making every AI component its own service. What do you ask, and what do you trade?

### Expected Answer
Ask what responsibility, change rate, scaling, or isolation need justifies each boundary. Services give independent change and isolation but add latency, coordination, interface ownership, and operational burden. Keep cohesive responsibilities together; every boundary has a cost.

### What the Interviewer Is Testing
Anti-microservice-by-default judgment.

### Common Weak Answer
“More services is more scalable.”

### Canonical Lesson
- ID: `PROD-01.02`
- Path: `docs/06-PROD/PROD-01-Production-AI-System-Foundations/02-Production-AI-System-Architecture-and-Service-Boundaries.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q6 — Scenario (external provider)

### Question
Your assistant depends on an external model provider that goes down. Is your system still responsible?

### Expected Answer
Yes. The provider is an external dependency, but the system owns the user-facing outcome. Responsibilities include dependency awareness, failure behavior, and communication. PROD-01 frames this responsibility; handling mechanisms belong to PROD-06 and PROD-10.

### What the Interviewer Is Testing
Responsibility at dependency boundaries.

### Common Weak Answer
“It’s the vendor’s problem.”

### Canonical Lesson
- ID: `PROD-01.01`
- Path: `docs/06-PROD/PROD-01-Production-AI-System-Foundations/01-Production-AI-Problem-and-Production-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `scenario`

---

## Q7 — Workload reasoning

### Question
How do workload characteristics turn into architecture decisions?

### Expected Answer
Reasoning chain: workload characteristic (interactive vs batch, variable traffic, large requests, stateful) → requirement (latency, throughput, availability, cost) → architectural consequence (sync vs async, isolation, state handling) → trade-off. Characteristics are not independent; they interact.

### What the Interviewer Is Testing
Characteristic → requirement → consequence chain.

### Common Weak Answer
“Pick GPUs and autoscale.”

### Canonical Lesson
- ID: `PROD-01.03`
- Path: `docs/06-PROD/PROD-01-Production-AI-System-Foundations/03-Production-Workload-Characteristics-and-Trade-offs.md`

### Difficulty
`senior`

### Tags
- type: `architecture`

---

## Q8 — Scenario (traffic)

### Question
A chatbot gets 10× traffic during a campaign. Which workload characteristics changed, and what does that imply?

### Expected Answer
Demand/traffic variability and concurrency rose; request mix and dependency load may shift; cost pressure rises. At the foundation level: designing from average traffic was the mistake, and the system needs requirements for burst behavior. Mechanisms are scaling (PROD-07) and reliability (PROD-06).

### What the Interviewer Is Testing
Identifying changed characteristics before reaching for fixes.

### Common Weak Answer
“Add more servers.”

### Canonical Lesson
- ID: `PROD-01.03`
- Path: `docs/06-PROD/PROD-01-Production-AI-System-Foundations/03-Production-Workload-Characteristics-and-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `scenario`

---

## Q9 — Failure analysis

### Question
Two systems use the same model but have very different architectures. Is that a problem?

### Expected Answer
Not necessarily. Architecture follows requirements and workload: an interactive support assistant and a nightly batch pipeline justify different designs. The mistake would be copying architecture without checking requirements, or assuming every AI workload is interactive.

### What the Interviewer Is Testing
Workload-driven vs model-driven design.

### Common Weak Answer
“They should be standardized on one architecture.”

### Canonical Lesson
- ID: `PROD-01.03`
- Path: `docs/06-PROD/PROD-01-Production-AI-System-Foundations/03-Production-Workload-Characteristics-and-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`

---

## Q10 — Trade-off (sync vs async)

### Question
When would you choose asynchronous processing over synchronous for an AI workload at the foundation level?

### Expected Answer
When users do not wait for individual results, volume is high or bursty, or latency is not the dominant requirement. Async improves resilience and throughput but adds result delivery, status, and state complexity. Sync suits interactive needs but couples user latency to inference.

### What the Interviewer Is Testing
Architectural trade-off from workload behavior.

### Common Weak Answer
“Async is always better for scale.”

### Canonical Lesson
- ID: `PROD-01.03`
- Path: `docs/06-PROD/PROD-01-Production-AI-System-Foundations/03-Production-Workload-Characteristics-and-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`

---

## Q11 — Boundary (chapter ownership)

### Question
Where does PROD-01 stop and later PROD chapters begin?

### Expected Answer
PROD-01 owns problem framing, requirements, boundaries, architecture responsibilities, workload characteristics, and system-level trade-offs. It defers packaging (PROD-02), serving (PROD-03), delivery (PROD-04), observability (PROD-05), reliability (PROD-06), scaling (PROD-07), performance (PROD-08), security (PROD-09), operations (PROD-10), lifecycle (PROD-11), and readiness review (PROD-12).

### What the Interviewer Is Testing
Curriculum boundary discipline.

### Common Weak Answer
“PROD-01 is the overview of everything.”

### Canonical Lesson
- ID: `PROD-01.README`
- Path: `docs/06-PROD/PROD-01-Production-AI-System-Foundations/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
