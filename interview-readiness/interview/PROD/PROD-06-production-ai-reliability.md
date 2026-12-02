---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-06.01
  - PROD-06.02
  - PROD-06.03
  - PROD-06.README
concepts_tested:
  - SLIs, SLOs, error budgets
  - Failure isolation, timeouts, retries, backpressure
  - Graceful degradation and fallbacks
  - Reliability vs AI quality vs agent safety boundaries
---

# Interview Set — Production AI Reliability (PROD-06)

> **Mode:** test · Canonical teaching remains in PROD-06  
> Vendor-neutral: name libraries only as optional examples.  
> Scope note: PROD-06 reliability ≠ AGT-11 agent safety.

## Q1 — Definition

### Question
What does reliability mean for a production AI service, and how is it different from availability?

### Expected Answer
Reliability is acceptable, predictable behavior from the user’s perspective despite workload variation and partial failure—not zero failures. Availability (can I reach the service?) is one dimension; latency, timeouts, successful completion rate, and freshness often matter as much for AI products. Measuring only uptime can declare a slow or empty system “reliable.” Reliability targets should be negotiated with product, not invented from uptime folklore alone. Decision cue: define reliability in user-visible outcomes for the workload, then pick SLIs that reflect those outcomes rather than equating reliability with a single availability percentage alone.

### What the Interviewer Is Testing
User-visible reliability thinking.

### Common Weak Answer
“Uptime percentage.”

### Canonical Lesson
- ID: `PROD-06.01`
- Path: `docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — How (SLI design)

### Question
How would you define SLIs for a streaming LLM API?

### Expected Answer
Prefer event-based, user-visible measures: request success rate, time to first token and completion or inter-token latency as percentiles, timeout rate, and dependency failure rate; add freshness where content age matters. Define measurement boundaries clearly (client edge versus server) because AI latency is heavy-tailed—averages hide pain. “Average latency and 200 rate” is too coarse for streaming. Decision cue: write SLIs that match how users experience streaming (time-to-first meaningful output and successful completion), then set SLOs on percentiles that product stakeholders can defend.

### What the Interviewer Is Testing
AI-aware SLI choices.

### Common Weak Answer
“Average latency and 200 rate.”

### Canonical Lesson
- ID: `PROD-06.01`
- Path: `docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md`

### Difficulty
`senior`

### Tags
- type: `how`

---

## Q3 — Concept (error budgets)

### Question
What is an error budget and how should it influence engineering decisions?

### Expected Answer
An error budget is the allowed unreliability implied by an SLO—the gap between 100% and the target. It is a decision tool: a healthy budget supports change velocity; an exhausted budget shifts engineering focus to reliability work and risk reduction. It is not permission to ignore failures or a license for sloppy releases. Treating it as “errors we may ignore” is the misconception. Decision cue: when proposing a risky AI change, check remaining budget and tighten progressive delivery or freeze feature work if the budget cannot absorb another incident.

### What the Interviewer Is Testing
Budget as decision tool.

### Common Weak Answer
“How many errors we’re allowed to ignore.”

### Canonical Lesson
- ID: `PROD-06.01`
- Path: `docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q4 — Boundary (quality)

### Question
Your SLOs are met but users say answers got worse. Is that a reliability problem?

### Expected Answer
By the reliability SLOs you defined, the service may be healthy while still suffering an AI quality regression. Correctness, helpfulness, and policy adherence need separate quality signals and ownership—typically PROD-11 for lifecycle evaluation integration, with methodology elsewhere. Reliability SLIs cover availability, latency, errors, and similar operational properties; collapsing accuracy into “reliability” muddies both. Decision cue: keep reliability green/red separate from quality acceptance; escalate quality regressions through evaluation and change-control paths rather than inventing an “accuracy SLO” inside reliability without that boundary.

### What the Interviewer Is Testing
Reliability vs quality separation.

### Common Weak Answer
“Add an accuracy SLO to reliability.”

### Canonical Lesson
- ID: `PROD-06.01`
- Path: `docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q5 — Isolation and timeouts

### Question
How do failure isolation and timeout budgets prevent cascading failure?

### Expected Answer
Isolation (failure domains, bulkhead-style resource pools) limits blast radius so one slow or failing dependency cannot consume all shared workers, threads, or connections. Timeouts with deadline propagation bound how long callers wait and free resources; budgets allocate remaining time across stages so nested calls do not each take the full client deadline. Without both, slow calls pile up and spread failure. A single global “30s timeout everywhere” is not a budget. Decision cue: draw the call graph, assign deadlines that shrink downstream, and separate resource pools for critical versus best-effort paths.

### What the Interviewer Is Testing
Controls working together.

### Common Weak Answer
“Set a 30s timeout everywhere.”

### Canonical Lesson
- ID: `PROD-06.02`
- Path: `docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md`

### Difficulty
`senior`

### Tags
- type: `architecture`

---

## Q6 — Failure analysis (retries)

### Question
How can retries turn a partial outage into a full one?

### Expected Answer
Retries multiply load on a struggling dependency—retry amplification or storms—especially when clients, gateways, and services each retry independently. That extra load can finish collapsing a partially healthy dependency. Mitigations include bounded attempts, exponential backoff with jitter, idempotency or retry-safety checks, single ownership of retry policy, circuit breaking, and retrying only transient failures. “Retry until it succeeds” is unsafe. Decision cue: before adding retries, ask who else already retries, whether the operation is safe to repeat, and what happens if every client retries at once.

### What the Interviewer Is Testing
Retry hazards.

### Common Weak Answer
“Retry until it succeeds.”

### Canonical Lesson
- ID: `PROD-06.02`
- Path: `docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`

---

## Q7 — Concept (overload)

### Question
Distinguish backpressure, admission control, and load shedding.

### Expected Answer
Backpressure signals or enforces limits on producers when consumers cannot keep up—bounded queues and concurrency are common forms. Admission control decides which work may enter the system at the edge. Load shedding intentionally rejects excess or lower-priority work to protect capacity for the rest. Together they keep overload from destroying latency for everyone. Autoscaling alone is not an overload strategy because it has lag. Decision cue: under saturation, prefer explicit reject or defer over unbounded accept; choose shedding criteria that protect the highest-value traffic first.

### What the Interviewer Is Testing
Overload vocabulary and intent.

### Common Weak Answer
“Autoscale when overloaded.”

### Canonical Lesson
- ID: `PROD-06.02`
- Path: `docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q8 — Scenario (provider failure)

### Question
Your primary model provider degrades. How do you design behavior?

### Expected Answer
Classify the dependency’s criticality and failure mode, then choose among bounded retry for transient faults, fallback to an alternate provider or model with an explicit contract, or degraded mode (reduced functionality, cached/stale where acceptable, async deferral). Avoid retry storms; verify fallback quality and capacity before relying on it; define recovery and user communication. “Fail over to another provider” without contract and capacity checks is incomplete. Decision cue: document per-dependency playbooks—retry, fallback, or degrade—with quality and SLO implications for each path.

### What the Interviewer Is Testing
Graceful degradation reasoning.

### Common Weak Answer
“Fail over to another provider.”

### Canonical Lesson
- ID: `PROD-06.03`
- Path: `docs/06-PROD/PROD-06-Production-AI-Reliability/03-Graceful-Degradation-Fallbacks-and-Dependency-Failure.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q9 — Trade-off (fallback risk)

### Question
What risks do fallback paths themselves introduce?

### Expected Answer
Fallbacks can change quality, format, or API contract; dump unexpected load onto a colder path; exercise rarely tested code; hide cost spikes; serve stale data; or fail correlatedly if they share underlying dependencies. A fallback that is never exercised is an unproven hope. Fallbacks need explicit contracts, capacity planning, monitoring, and regular drills. The misconception is that any fallback only improves reliability. Decision cue: treat fallback as a first-class path with its own SLOs and tests; if you cannot afford that, prefer a simpler degraded mode you can actually operate.

### What the Interviewer Is Testing
Fallback as architecture decision.

### Common Weak Answer
“A fallback only improves reliability.”

### Canonical Lesson
- ID: `PROD-06.03`
- Path: `docs/06-PROD/PROD-06-Production-AI-Reliability/03-Graceful-Degradation-Fallbacks-and-Dependency-Failure.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q10 — Trade-off (fail-open/closed)

### Question
When would you fail open vs fail closed when a dependency is unavailable?

### Expected Answer
Choose by dependency criticality and consequence of proceeding without it. Fail open when continuing is low-risk and availability matters more than the missing check (for example a non-critical enrichment). Fail closed when proceeding without the dependency risks unacceptable harm, policy violation, or incorrect privileged action. Make the choice explicit per dependency. Agent-specific safety containment belongs to AGT-11, not generic fail-open folklore. Decision cue: for each dependency, write the fail-open versus fail-closed decision with the harm model; default to fail closed when uncertainty is high.

### What the Interviewer Is Testing
Risk-based dependency policy and boundary awareness.

### Common Weak Answer
“Always fail open for uptime.”

### Canonical Lesson
- ID: `PROD-06.03`
- Path: `docs/06-PROD/PROD-06-Production-AI-Reliability/03-Graceful-Degradation-Fallbacks-and-Dependency-Failure.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q11 — Boundary

### Question
How do PROD-06 reliability and AGT-11 agent safety differ?

### Expected Answer
PROD-06 covers service behavior under failure and overload: SLOs, timeouts, retries, backpressure, graceful degradation, and dependency failure policy. AGT-11 covers agent-specific safety controls and containment of harmful agent behavior, tool misuse, and excessive agency. Both may limit damage, but reliability is not safety and safety is not an SLO. Calling guardrails “reliability” blurs ownership. Decision cue: if the question is about surviving dependency failure or overload, stay in PROD-06; if it is about containing agent actions and harmful outcomes, hand off to AGT-11.

### What the Interviewer Is Testing
Boundary discipline.

### Common Weak Answer
“Guardrails are part of reliability.”

### Canonical Lesson
- ID: `PROD-06.README`
- Path: `docs/06-PROD/PROD-06-Production-AI-Reliability/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
