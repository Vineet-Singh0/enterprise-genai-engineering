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
Lifecycle changes include model, application code, configuration (including prompts), retrieval configuration, dependencies, and infrastructure/runtime changes—each can alter behavior independently. A model name or mutable "latest" alias is not a stable system reference. A unified system version with immutable references to these parts enables traceability and rollback when quality regresses. "Just version the model" misses prompt and retrieval drift. Prefer digests or immutable tags over floating aliases in every environment. Decision cue: when behavior changes, ask which lifecycle component moved; require immutable IDs for every component that can affect outputs.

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
Prompt and retrieval configuration can alter behavior as much as code or model changes, yet they are often edited casually and left mutable in production. Treating them as configuration with versioning, qualification, and controlled release prevents uncontrolled regressions and enables rollback. Calling them "just text edits" is how production quality silently moves without a paper trail. Store who changed what and why so regressions can be attributed quickly. Decision cue: put prompts and retrieval settings under the same change-control expectations as application releases—identity, review, evaluation evidence, and promotion.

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
A service can meet latency and error SLOs while producing worse answers. Quality needs baselines and dedicated signals: AI quality measures, behavioral indicators, business outcomes, and human feedback. Multiple signals are stronger than any single score and reduce gaming. "If errors are low, quality is fine" confuses reliability with quality. Wire quality alerts to owners the same way you wire latency alerts. Decision cue: maintain separate operational health and quality views; escalate quality regressions through evaluation and change control even when reliability dashboards are green.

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
Regression means quality worsens relative to a baseline, often after a change but not necessarily a model change. Drift means inputs, outputs, tasks, behavior, configuration, or environment shift over time—detected change, not automatically failure. Behavioral degradation is observed decline in behavior that may stem from regression, drift, or both. Equating all three with "the model got worse" loses diagnostic precision. Name the baseline and time window whenever you claim regression or drift. Decision cue: classify the observation (worse vs baseline, distribution shift, or perceived decline), then choose investigation and gates accordingly.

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
Candidates include input or task drift, provider-side model behavior change, configuration or retrieval-data changes outside the app deploy, dependency or environment drift, and data staleness. Compare against baselines and correlate with change records; investigate with hypotheses and evidence rather than anecdotes. "Users are asking harder questions" may be task drift—but it still needs measurement before you accept it. Prefer a short hypothesis list with owners over a single speculative narrative. Decision cue: expand the change lens beyond your deploy pipeline; check provider, data, and config lineage before concluding nothing changed.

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
Baselines provide a reference for comparison and regression detection so teams can say "worse than what." Risks include stale or unrepresentative baselines and baselines that quietly normalize gradual decay if never refreshed with intent. Setting a baseline once at launch and never revisiting it creates false confidence as the product evolves. Schedule baseline review as an explicit lifecycle task, not an afterthought. Decision cue: revisit baselines when product tasks, data, or acceptance criteria change—and document why the current baseline remains valid.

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
An evaluation gate qualifies a change using evidence against acceptance criteria—absolute and relative to baseline. A deployment gate (PROD-04) controls release mechanics and operational readiness. Both inform whether to ship, but PROD-11 answers "is the AI change acceptable?" while PROD-04 answers "how do we release safely?" Calling any CI check "a gate" without this split loses clarity. Fail closed on missing evaluation evidence for high-blast-radius AI changes. Decision cue: require evaluation evidence before progressive exposure for quality-affecting changes, and keep operational gates distinct but both mandatory for risky releases.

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
Aggregate improvement is not enough: check segment and failure-mode regressions and guardrails, because multidimensional quality can hide concentrated harm. Decide using acceptance criteria, change scope, reversibility, and possibly limited exposure or a fix-before-ship path. Shipping because "the average went up" is a classic quality-governance failure. Write the segment criteria into the gate so averages cannot quietly override them. Decision cue: if a protected or high-severity segment regresses beyond criteria, block or narrowly canary; do not let a global mean override segment acceptance rules.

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
Shadow compares candidate behavior on real traffic without user-facing impact—good for risk discovery. Canary exposes a limited cohort with monitoring—good when you need real outcomes with bounded blast radius. A/B provides controlled comparison of outcomes when you need statistical confidence on product metrics. Choose by change risk, reversibility, and evidence needed; confidence depends on sample size and signal quality. Running A/B for everything is wasteful. Decision cue: match method to the evidence gap—shadow for silent diffs, canary for limited live risk, A/B when decision quality needs comparative outcomes.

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
The change was not qualified for quality: missing before/after evaluation, no regression gate, or insufficient guardrails. Performance or cost gains are not improvements if required quality declines; change classification should have required quality evidence before promotion. Dismissing complaints as "noise" doubles the process failure and teaches the wrong lesson. Treat quality-affecting perf changes as releases that need the same qualification trail. Decision cue: classify optimizations that can alter outputs as quality-affecting changes and block them on the same evaluation gates as model updates.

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
LLM-08, RET-10, and AGT-10 own evaluation methodology—metrics, datasets, judges, and domain-specific evaluation design. PROD-11 integrates evidence into lifecycle decisions: versioning, baselines, drift detection, gates, qualification, and improvement loops. Agent safety (AGT-11) is separate from quality; do not collapse safety into generic quality scores. Telemetry collection remains PROD-05. Treating PROD-11 as “where you learn to build evals” misses its integration role. Decision cue: borrow methodology from domain chapters; use PROD-11 to decide whether and how a change may enter production based on that evidence.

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
