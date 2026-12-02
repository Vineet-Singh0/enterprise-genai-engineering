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
A production-readiness review judges whether the complete system satisfies production requirements with evidence across dimensions such as reliability, security, operations, quality, capacity, and observability. An architecture review checks that the design aligns with requirements and constraints. A sound architecture can still be unready if controls are unproven or operations are missing. Treating readiness as “a checklist before launch” without evidence quality is weak. Decision cue: separate design adequacy from evidence that the running system meets acceptance criteria—and record both outcomes.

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
Statements like “we have retries, fallbacks, and monitoring” are claims about intent or design. Evidence shows those controls work under realistic conditions—tests, drills, measured results, and recovery exercises—tied to acceptance criteria. Decisions should rest on evidence quality and sufficiency, not on design-doc assertions. If the design doc says so, it is claimed, not proven. Decision cue: for each critical requirement, ask what artifact proves it; if only a claim exists, mark a gap or condition before calling the system ready.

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
Start from requirements and acceptance criteria; review architecture against them; identify risks and dependencies; evaluate controls across readiness dimensions without re-teaching each chapter; review evidence quality; list gaps as blockers versus non-blocking risks; decide Ready, Conditionally Ready, or Not Ready; and record the decision with owners and follow-ups. Checking monitoring, security, and scaling boxes without evidence is theater. Publish the verdict and open gaps so launch ownership is unambiguous. Decision cue: drive the review from requirements-to-evidence traceability, and refuse a Ready verdict when critical paths lack validation.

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
Conditionally Ready fits when remaining gaps are non-blocking or bounded, with explicit conditions, owners, deadlines, and recorded risk acceptance. Critical blockers must be closed before launch. Exceptions and technical debt must be documented rather than implicit "launch and fix later." Without owners and dates, Conditional becomes a euphemism for untracked risk. Time-box conditions and escalate automatically if deadlines slip. Decision cue: write the conditions as testable follow-ups; if you cannot name owner and deadline for each gap, the honest verdict is Not Ready—not Conditional.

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
Tie each option to requirements and constraints, then assess consequences: quality gains versus latency and cost budgets, routing complexity versus flexibility, vendor dependency and concentration versus operational burden. Evaluate reversibility, blast radius, and fitness for the actual team—not an abstract "best model." "Use the best model available" ignores operability and risk. Prefer reversible choices when evidence quality is still thin. Decision cue: score options against written requirements and residual risks; prefer the choice you can operate and reverse if evidence later fails.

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
Ask who operates each component, how many moving parts and dependencies exist, how failures propagate, what on-call must know, and whether automation reduces or adds risk. Redundancy and managed services trade complexity and control. A design that only works if you “hire SREs later” may be inoperable for the current team. Decision cue: simulate a pager week mentally—if the design cannot be diagnosed and mitigated by the planned owners, reduce complexity or invest in runbooks and automation before calling it ready.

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
Assess dependency concentration, blast radius, and reversibility: what happens on outage, quota exhaustion, or behavior change; whether fallbacks and degraded modes exist and are validated; and lock-in or migration costs. Single-provider dependency can be acceptable with documented risk and mitigations—or a blocker—depending on requirements. Mandating multiple providers always is not nuanced judgment. Make the accepted risk visible to on-call and product owners, not only architects. Decision cue: require explicit residual-risk acceptance plus exercised mitigation for critical single-provider paths, or block Ready until those exist.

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
It covers normal-path, failure-path, and degraded-mode behavior; integration across dependencies; AI quality; and reliability, performance, capacity, security, observability, operational, and recovery validation—against a representative workload and traced to requirements via a validation matrix. Happy-path integration tests alone are insufficient for readiness of an AI system. Prefer fewer high-value failure drills and recovery checks over many shallow happy-path integration checks that never stress dependencies. Decision cue: build a matrix from requirements to validation types, and treat unmapped critical requirements as open gaps that block Ready.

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
Likely the review accepted claims without failure-path or degraded-mode validation, underweighted dependency criticality, or skipped recovery rehearsal. Evidence was insufficient for the decision, and requirement-to-validation traceability was missing. Calling the outage "unforeseeable" often means it was foreseeable but untested. Update the review checklist and required evidence list so the same dependency gap cannot pass silently the next time. Decision cue: for every critical dependency, require exercised failure behavior before Ready; treat untested failover as a blocker, not a residual footnote.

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
Judge representativeness of workload and environment, coverage of requirements and failure scenarios, reproducibility, recency, and confidence. Weak or stale evidence supports Conditional Ready at most, not a full Ready call. Passing tests without linking results to requirements is insufficient for architecture review. Prefer recent drills and production-like data volumes over stale staging screenshots that no longer match traffic mix. Decision cue: for each critical requirement, ask whether evidence is recent, representative, and reproducible; if any answer is no, downgrade confidence and the readiness verdict accordingly.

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
PROD-12 is the integration and decision layer: it evaluates whether capabilities from earlier chapters are adequate collectively, without re-teaching packaging, serving, release, observability, reliability, scaling, performance, security, operations, or lifecycle mechanisms. Readiness changes as workload, dependencies, models, and requirements change, so validation and review recur. Post-launch incident operation remains PROD-10. Claiming PROD-12 merely repeats earlier chapters misses its synthesis role. Decision cue: use earlier chapters for depth; use PROD-12 to make an evidence-backed Ready decision and schedule re-validation when major inputs change.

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
