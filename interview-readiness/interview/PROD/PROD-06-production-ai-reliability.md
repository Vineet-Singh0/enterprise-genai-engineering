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
Reliability is acceptable, predictable behavior from the user’s perspective despite workload variation and failure. Availability is one dimension; latency, timeouts, success rate, and freshness also matter. It does not mean zero failures.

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
Event-based, user-visible measures: success rate, time to first token and inter-token/completion latency as percentiles, timeout rate, dependency failure rate, and where relevant freshness. Define measurement boundaries clearly; use percentiles because AI latency varies.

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
It is the allowed unreliability implied by the SLO. It constrains change velocity and risk: healthy budget supports changes; exhausted budget shifts focus to reliability. It is not permission to fail.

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
The service is reliable by its SLOs but may have an AI quality regression, owned by PROD-11 (and evaluation methodology elsewhere). Reliability SLIs cover availability, latency, errors, freshness; correctness needs separate quality signals. Make the boundary explicit.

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
Isolation (failure domains, bulkhead-style resource separation) limits blast radius so one slow dependency can’t consume shared resources. Timeouts with deadline propagation bound waiting and free resources; budgets allocate time across stages. Without both, slow calls pile up and spread failure.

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
Retries multiply load on a struggling dependency (retry amplification/storms), especially when layered. Mitigate with bounded retries, exponential backoff with jitter, retry safety/idempotency, single retry ownership, circuit breaking, and retry only transient failures.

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
Backpressure signals or enforces limits on producers when consumers can’t keep up (bounded queues, concurrency limits). Admission control decides what enters. Load shedding intentionally rejects excess or lower-priority work to protect the rest. Together they keep overload from destroying latency.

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
Classify the dependency’s criticality, then choose among retry (bounded), fallback (alternate provider/model with contract compatibility), or degraded mode (reduced functionality, cached/stale where acceptable, async deferral). Avoid retry storms; verify fallback quality and capacity; define recovery behavior.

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
Different quality/format/contract, unexpected load on the fallback, untested code paths, hidden cost, stale data, and correlated failure if dependencies are shared. Fallbacks need explicit contracts, capacity, and regular exercise.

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
Decide by dependency criticality and consequence: fail open when continuing is low-risk and availability matters; fail closed when proceeding without the dependency risks unacceptable harm. Make the choice explicit per dependency. Agent-specific safety containment belongs to AGT-11.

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
PROD-06 covers service behavior under failure and overload: SLOs, timeouts, retries, backpressure, degradation. AGT-11 covers agent-specific safety controls and containment of harmful agent behavior. They may both limit damage, but reliability isn’t safety and vice versa.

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
