---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-11.01
  - PROD-11.02
  - PROD-11.03
  - PROD-11.README
concepts_tested:
  - AI system lifecycle and versioning
  - Production quality signals, regression, drift
  - Evaluation gates and safe change
  - Boundaries vs eval methodology, release, reliability
---

# Interview Set — AI Lifecycle, Evaluation & Continuous Improvement (PROD-11)

> **Mode:** test · Canonical teaching remains in PROD-11  
> Vendor-neutral: name eval tools only as optional examples.  
> Scope note: lifecycle evaluation integration ≠ LLM-08 / RET-10 methodology depth.

## Q1 — Definition

### Question
What changes make up an AI system’s lifecycle, and why isn’t “model version” enough?

### Expected Answer
Model, application, configuration (including prompts), retrieval configuration, dependency, and infrastructure/runtime changes can each alter behavior. A model name or “latest” alias isn’t a stable reference; a unified system version with immutable references enables traceability and rollback.

### What the Interviewer Is Testing
Whole-system lifecycle view.

### Common Weak Answer
“Version the model.”

### Canonical Lesson
- ID: `PROD-11.01`
- Path: `docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/01-AI-Model-Application-and-Configuration-Lifecycle.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — Why (prompts)

### Question
Why should prompt and retrieval changes be treated as lifecycle changes?

### Expected Answer
They independently alter behavior as much as code or model changes but are often mutable and edited casually. Treating them as configuration with versioning, qualification, and controlled release prevents uncontrolled regressions.

### What the Interviewer Is Testing
Configuration lifecycle discipline.

### Common Weak Answer
“Prompts are just text edits.”

### Canonical Lesson
- ID: `PROD-11.01`
- Path: `docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/01-AI-Model-Application-and-Configuration-Lifecycle.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q3 — Concept (health vs quality)

### Question
Why is operational health not AI quality, and what signals address quality in production?

### Expected Answer
A service can be fast and error-free while giving worse answers. Quality needs baselines and signals: AI quality measures, behavioral signals, business outcomes, and human feedback. Multiple signals are stronger than one.

### What the Interviewer Is Testing
Separation of reliability from quality.

### Common Weak Answer
“If errors are low, quality is fine.”

### Canonical Lesson
- ID: `PROD-11.02`
- Path: `docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/02-Production-Evaluation-Drift-and-Quality-Signals.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q4 — Distinction

### Question
Distinguish regression, drift, and behavioral degradation.

### Expected Answer
Regression: quality worsens relative to a baseline, often after a change but not necessarily a model change. Drift: inputs, outputs, tasks, behavior, configuration, or environment shift over time. Degradation: observed decline in behavior. Drift isn’t automatically failure, and no detected drift doesn’t prove quality.

### What the Interviewer Is Testing
Conceptual precision.

### Common Weak Answer
“They’re all the model getting worse.”

### Canonical Lesson
- ID: `PROD-11.02`
- Path: `docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/02-Production-Evaluation-Drift-and-Quality-Signals.md`

### Difficulty
`senior`

### Tags
- type: `definition`

---

## Q5 — Scenario

### Question
Quality drops with no model change and no deployment. What could explain it?

### Expected Answer
Input drift or task drift, provider-side model behavior change, configuration or retrieval-data changes, dependency/environment drift, or data staleness. Compare against baselines and correlate with change records; treat as hypothesis-driven investigation with evidence.

### What the Interviewer Is Testing
Regression without a deploy.

### Common Weak Answer
“Users are asking harder questions.”

### Canonical Lesson
- ID: `PROD-11.02`
- Path: `docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/02-Production-Evaluation-Drift-and-Quality-Signals.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q6 — Concept (baselines)

### Question
What role do quality baselines play, and what are their risks?

### Expected Answer
They provide a reference for comparison and regression detection. Risks: a stale or unrepresentative baseline, or one that normalizes gradual decay. Baselines must be revisited deliberately, not treated as permanent truth.

### What the Interviewer Is Testing
Baseline judgment.

### Common Weak Answer
“Set it once at launch.”

### Canonical Lesson
- ID: `PROD-11.02`
- Path: `docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/02-Production-Evaluation-Drift-and-Quality-Signals.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`

---

## Q7 — Architecture (gates)

### Question
What is an evaluation gate, and how does it differ from a deployment gate?

### Expected Answer
An evaluation gate qualifies a change using evidence against acceptance criteria (absolute and relative); a deployment gate controls release mechanics and operational readiness (PROD-04). Both inform release; PROD-11 answers “acceptable?”, PROD-04 “how to release?”.

### What the Interviewer Is Testing
Gate boundary clarity.

### Common Weak Answer
“A gate is a CI check.”

### Canonical Lesson
- ID: `PROD-11.03`
- Path: `docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/03-Evaluation-Gates-Continuous-Improvement-and-Safe-Change.md`

### Difficulty
`mid`

### Tags
- type: `architecture`

---

## Q8 — Trade-off

### Question
An aggregate quality score improves, but one user segment regresses. Do you ship?

### Expected Answer
Improvement isn’t enough: check segment and failure-mode regressions and guardrails, since multidimensional quality can hide harm. Decide using acceptance criteria, change scope and reversibility, possibly limiting exposure or fixing before shipping.

### What the Interviewer Is Testing
Multidimensional acceptance reasoning.

### Common Weak Answer
“The average went up, ship it.”

### Canonical Lesson
- ID: `PROD-11.03`
- Path: `docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/03-Evaluation-Gates-Continuous-Improvement-and-Safe-Change.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q9 — How (validation methods)

### Question
When would you use shadow, canary, or A/B validation for an AI change?

### Expected Answer
Shadow: compare behavior on real traffic without user impact. Canary: limited real exposure with monitoring. A/B: controlled comparison of outcomes. Choose by change risk, reversibility, and evidence needed; confidence depends on sample size and signal quality.

### What the Interviewer Is Testing
Evidence maturity for qualification.

### Common Weak Answer
“Run an A/B test for everything.”

### Canonical Lesson
- ID: `PROD-11.03`
- Path: `docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/03-Evaluation-Gates-Continuous-Improvement-and-Safe-Change.md`

### Difficulty
`senior`

### Tags
- type: `how`

---

## Q10 — Failure analysis

### Question
A performance optimization shipped, latency improved, and complaints rose. What process failed?

### Expected Answer
The change wasn’t qualified for quality: no before/after evaluation, no regression gate, or insufficient guardrails. Performance or cost gains don’t equal improvement if required quality declines; change classification and gating should have required evidence.

### What the Interviewer Is Testing
Change qualification.

### Common Weak Answer
“Users are noticing noise.”

### Canonical Lesson
- ID: `PROD-11.03`
- Path: `docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/03-Evaluation-Gates-Continuous-Improvement-and-Safe-Change.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`

---

## Q11 — Boundary (methodology)

### Question
How does PROD-11 differ from LLM-08, RET-10, and AGT-10 evaluation content, and from AGT-11?

### Expected Answer
Those chapters own evaluation methodology—metrics, datasets, judges, and domain-specific evaluation. PROD-11 integrates evidence into lifecycle decisions: baselines, drift, gates, qualification, and improvement loops. Agent safety (AGT-11) is separate from quality; don’t collapse safety into generic quality scores. Telemetry collection remains PROD-05.

### What the Interviewer Is Testing
Boundary discipline.

### Common Weak Answer
“PROD-11 is where you learn how to build evals.”

### Canonical Lesson
- ID: `PROD-11.README`
- Path: `docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
