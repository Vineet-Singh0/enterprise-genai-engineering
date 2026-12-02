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
An AI capability is the ability to produce useful model-backed output—often a prototype or demo that “works once.” A production AI system is that capability embedded in a durable delivery context: named users and consumers, functional and operational requirements, owned responsibilities, dependencies, explicit boundaries, and constraints such as cost, latency, data handling, and accountability. Production is not “the model deployed”; it is everything required so the capability can be offered dependably under real load and failure. A common misconception is treating architecture as synonymous with production. Decision cue: if you cannot name owners, requirements, and what happens when a dependency fails, you still have a capability, not a production system.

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
Operational requirements—latency, availability, cost ceilings, ownership, data-handling rules, and recovery expectations—constrain which architectures are even viable. Defining them after a component diagram is drawn forces retrofit of sync/async choices, service splits, dependency contracts, and failure behavior, often at high redesign cost. The intended order is requirements → responsibilities → boundaries → architecture. A frequent failure is assuming performance and reliability can be “tuned later” without changing the shape of the system. Decision cue: write the non-functional musts and ownership map first; only then choose topology that can satisfy them.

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
Frame the capability before designing components: who the users and downstream consumers are; functional needs versus operational requirements (latency, cost, audit, retention); responsibilities including hidden ones such as retries, partial failure, and cost control; external dependencies (models, storage, identity); and hard constraints. Then draw the system boundary and ownership, and only after that consider architectural implications such as sync versus async or batch versus interactive. Jumping to “API plus queue” skips accountability. Decision cue: if the framing cannot name consumers, SLOs-ish expectations, and who owns failure at each dependency, stop and complete the problem statement.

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
No. A system boundary defines responsibility—what is inside versus outside the product’s accountable scope. A deployment boundary describes where processes run (hosts, clusters, regions). A team ownership boundary names who maintains and changes a piece. These three may align in a tidy org, but they need not; conflating them produces wrong service splits and unclear accountability when failures cross deploy units or teams. The misconception is “a boundary is a microservice.” Decision cue: for any cut, ask separately what responsibility it owns, where it runs, and who is on the hook—and record when those answers diverge.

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
Ask what responsibility, change rate, scaling needs, failure isolation, or compliance driver justifies each proposed boundary. Independent services buy independent deploy cadence and isolation, but they add network latency, interface ownership, versioning, observability surface, and operational burden. Cohesive responsibilities that change together should usually stay together; every boundary has a coordination tax. The weak pattern is “more services equals more scalable.” Decision cue: keep a boundary only when you can name a concrete isolation or change-rate benefit that outweighs the coupling cost you just accepted.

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
Yes. The provider is an external dependency, but the production system still owns the user-facing outcome and the contract users experience. Framing responsibility includes dependency awareness, declared failure behavior, and how status is communicated—even when the root cause is outside your process. Mechanisms for timeouts, fallbacks, and incident response belong later (PROD-06, PROD-10); PROD-01’s point is ownership at the boundary. The misconception is “it’s the vendor’s problem, so we are not accountable.” Decision cue: if users cannot tell whether *your* product is available, your system still failed them—design the boundary accordingly.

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
Use an explicit chain: workload characteristic (interactive versus batch, bursty traffic, large requests, stateful sessions) → requirement (latency, throughput, availability, cost) → architectural consequence (sync versus async, isolation, state handling, queueing) → stated trade-off. Characteristics interact—bursty interactive traffic is not the same problem as steady batch—so copying a peer system’s topology without this chain is unsafe. The weak answer jumps to “GPUs and autoscale.” Decision cue: name the dominant characteristics and the requirements they imply before proposing components; if two characteristics conflict, surface the trade-off explicitly.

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
Demand variability and concurrency rose; request mix, dependency load, and cost pressure may shift even if the model is unchanged. At the foundations level, the mistake was designing from average traffic without burst requirements. Implications are requirements for peak behavior and clear ownership of overload outcomes—not yet a specific scaling recipe. Mechanisms live in scaling (PROD-07) and reliability (PROD-06). The weak answer is “add more servers” without naming what changed. Decision cue: update workload assumptions and operational requirements first, then choose capacity and protection mechanisms that match the new burst profile.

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
Not necessarily. Architecture should follow requirements and workload, not the model catalog entry. An interactive support assistant and a nightly batch summarization pipeline can rightly share a model while differing in sync/async shape, isolation, state, and cost posture. The failure mode is copying architecture because “we use the same model,” or assuming every AI workload is interactive. Decision cue: compare requirement and workload profiles first; only treat architectural divergence as a problem when shared constraints demand standardization—or when one design was copied without that check.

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
Prefer async when users do not wait on each individual result, when volume is high or bursty, or when latency is not the dominant requirement and work can be completed later with status or notification. Async improves resilience and throughput under load but adds result-delivery, idempotency, and state complexity. Sync suits interactive experiences but couples user-perceived latency to inference and dependencies. The misconception is “async is always better for scale.” Decision cue: if the product promise is immediate answers, stay sync (or hybrid); if the promise is eventual completion at volume, design async deliberately including how users learn outcomes.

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
PROD-01 owns problem framing, requirements, responsibilities, system and service boundaries, workload characteristics, and system-level architectural trade-offs. It deliberately defers packaging and runtime contracts (PROD-02), serving mechanics (PROD-03), delivery and release (PROD-04), observability (PROD-05), reliability controls (PROD-06), scaling and capacity (PROD-07), performance and cost optimization (PROD-08), security controls (PROD-09), operations and incidents (PROD-10), lifecycle evaluation (PROD-11), and readiness review (PROD-12). The misconception is treating PROD-01 as an overview that owns every production topic. Decision cue: stay in foundations until the problem, boundaries, and workload-driven shape are clear; then hand off mechanism depth to the owning chapter.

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
