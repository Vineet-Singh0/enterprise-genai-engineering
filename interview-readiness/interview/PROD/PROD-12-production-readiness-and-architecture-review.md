---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-12.01
  - PROD-12.02
  - PROD-12.03
  - PROD-12.README
concepts_tested:
  - Production-readiness judgment
  - Architecture review and evidence
  - Production and operational trade-offs
  - End-to-end validation
  - Synthesis boundary vs PROD-02..11
---

# Interview Set — Production Readiness & Architecture Review (PROD-12)

> **Mode:** test · Canonical teaching remains in PROD-12  
> Vendor-neutral. PROD-12 synthesizes earlier chapters; it does not re-teach them.

## Q1 — Definition

### Question
What is a production-readiness review, and how does it differ from an architecture review?

### Expected Answer
A readiness review judges whether the complete system satisfies production requirements with evidence (reliability, security, operations, quality, capacity, etc.). An architecture review checks that design aligns with requirements and constraints. A sound architecture can still be unready.

### What the Interviewer Is Testing
Decision-level vs design-level thinking.

### Common Weak Answer
“A checklist before launch.”

### Canonical Lesson
- ID: `PROD-12.01`
- Path: `docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/01-Production-Readiness-and-Architecture-Review.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — Why (evidence)

### Question
Why distinguish claims from evidence in a readiness review?

### Expected Answer
“We have retries/fallbacks/monitoring” are claims; evidence shows they work (tests, drills, measured results). Decisions should rest on evidence quality and sufficiency, tied to acceptance criteria.

### What the Interviewer Is Testing
Evidence discipline.

### Common Weak Answer
“If the design doc says so, it’s covered.”

### Canonical Lesson
- ID: `PROD-12.01`
- Path: `docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/01-Production-Readiness-and-Architecture-Review.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q3 — How (process)

### Question
Walk through how you would review an AI customer-support service for production.

### Expected Answer
Review requirements and acceptance criteria; review architecture against them; identify risks and dependencies; evaluate controls across readiness dimensions; review evidence; list gaps separating blockers from non-blocking risks; decide Ready, Conditionally Ready, or Not Ready; record the decision and owners.

### What the Interviewer Is Testing
Structured review method.

### Common Weak Answer
“Check monitoring, security, and scaling boxes.”

### Canonical Lesson
- ID: `PROD-12.01`
- Path: `docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/01-Production-Readiness-and-Architecture-Review.md`

### Difficulty
`senior`

### Tags
- type: `how`

---

## Q4 — Decision

### Question
When is “Conditionally Ready” appropriate, and what must accompany it?

### Expected Answer
When remaining gaps are non-blocking or bounded, with explicit conditions, owners, deadlines, and risk acceptance recorded. Critical blockers must be closed first. Exceptions and technical debt are documented rather than implicit.

### What the Interviewer Is Testing
Go/no-go reasoning.

### Common Weak Answer
“Launch and fix later.”

### Canonical Lesson
- ID: `PROD-12.01`
- Path: `docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/01-Production-Readiness-and-Architecture-Review.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q5 — Trade-off (AI-specific)

### Question
How do you evaluate trade-offs such as quality vs latency/cost, routing, or external vs self-hosted models?

### Expected Answer
Tie each to requirements and constraints, then assess consequences: quality gains vs latency/cost budgets, routing complexity vs flexibility, vendor dependency and concentration vs operational burden. Evaluate reversibility, blast radius, and fitness, not abstract “best.”

### What the Interviewer Is Testing
Constraint-driven trade-off reasoning.

### Common Weak Answer
“Use the best model available.”

### Canonical Lesson
- ID: `PROD-12.02`
- Path: `docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/02-Production-Trade-offs-and-Operational-Design.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q6 — Operational design

### Question
How do you assess operational burden and complexity in a design?

### Expected Answer
Ask who operates each component, how many moving parts and dependencies exist, how failures propagate, what on-call must know, and whether automation adds or reduces risk. Redundancy and managed services trade complexity and control. The design must be operable by the actual team.

### What the Interviewer Is Testing
Operational design assessment.

### Common Weak Answer
“We’ll hire SREs.”

### Canonical Lesson
- ID: `PROD-12.02`
- Path: `docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/02-Production-Trade-offs-and-Operational-Design.md`

### Difficulty
`senior`

### Tags
- type: `architecture`

---

## Q7 — Risk (dependency concentration)

### Question
Your system depends on a single external model provider. How does that factor into readiness?

### Expected Answer
Assess dependency concentration, blast radius, and reversibility: what happens on outage, quota, or behavior change; whether fallbacks and degraded modes exist and are validated; vendor lock-in costs. It may be acceptable with documented risk and mitigations, or a blocker, depending on requirements.

### What the Interviewer Is Testing
Risk judgment over rules.

### Common Weak Answer
“Always use multiple providers.”

### Canonical Lesson
- ID: `PROD-12.02`
- Path: `docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/02-Production-Trade-offs-and-Operational-Design.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q8 — Validation

### Question
What does end-to-end production validation cover beyond the happy path?

### Expected Answer
Normal-path, failure-path, and degraded-mode behavior; integration; AI quality; reliability, performance, capacity, security, observability, operational, and recovery validation, all with a representative workload and traceable to requirements through a validation matrix.

### What the Interviewer Is Testing
Validation breadth.

### Common Weak Answer
“Run integration tests.”

### Canonical Lesson
- ID: `PROD-12.03`
- Path: `docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/03-End-to-End-Production-System-Validation.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q9 — Failure analysis

### Question
A system passed review and failed its first provider outage. What went wrong in the review?

### Expected Answer
Likely claims accepted without failure-path or degraded-mode validation, dependency criticality not tested, or recovery not rehearsed. Evidence was insufficient for the decision; requirement-to-validation traceability was missing.

### What the Interviewer Is Testing
Review failure modes.

### Common Weak Answer
“It was unforeseeable.”

### Canonical Lesson
- ID: `PROD-12.03`
- Path: `docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/03-End-to-End-Production-System-Validation.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`

---

## Q10 — Evidence quality

### Question
How do you judge whether validation evidence is sufficient?

### Expected Answer
Check representativeness of workload and environment, coverage of requirements and failure scenarios, reproducibility, recency, and confidence. Weak or stale evidence supports conditional readiness at most. Connect each result to a requirement.

### What the Interviewer Is Testing
Evidence quality and confidence.

### Common Weak Answer
“Tests passed.”

### Canonical Lesson
- ID: `PROD-12.03`
- Path: `docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/03-End-to-End-Production-System-Validation.md`

### Difficulty
`senior`

### Tags
- type: `how`

---

## Q11 — Boundary

### Question
How does PROD-12 relate to PROD-02 through PROD-11, and why does readiness need continuous validation?

### Expected Answer
PROD-12 is the integration and decision layer: it evaluates whether capabilities from earlier chapters are adequate collectively, without re-teaching their mechanisms. Readiness changes with workload, dependencies, models, and requirements, so validation and review recur; post-launch operation is PROD-10.

### What the Interviewer Is Testing
Synthesis role and continuity.

### Common Weak Answer
“PROD-12 repeats the earlier chapters.”

### Canonical Lesson
- ID: `PROD-12.README`
- Path: `docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/README.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
