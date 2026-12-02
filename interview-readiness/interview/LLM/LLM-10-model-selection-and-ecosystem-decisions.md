---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - LLM-10.01
  - LLM-10.02
  - LLM-10.03
  - LLM-10.04
  - LLM-10.05
  - LLM-10.06
  - LLM-10.07
  - LLM-10.08
  - LLM-10.README
concepts_tested:
  - Workload specification and eligibility
  - Shortlisting and evidence sufficiency
  - Cost, latency, and TCO
  - Hosted APIs, open weights, ecosystem fit
  - Comparative decision frameworks and decision records
---

# Interview Set — Model Selection and Ecosystem Decisions (LLM-10)

> **Mode:** test · Canonical teaching remains in LLM-10  
> Landscape (LLM-01), evaluation method (LLM-08), optimization mechanisms (LLM-09), serving (PROD), governance (ENT) referenced only.

## Source Note

- Curriculum-driven reasoning questions spanning LLM-10.01–08.
- No named-vendor recommendations, prices, or rankings; those are time-sensitive.

---

## Q1 — Definition

### Question
What is a model-selection decision record, and what should it contain?

### Expected Answer
A reviewable document of the recommendation: workload and requirements, hard constraints vs preferences, shortlist and exclusions, evidence and its sufficiency, cost/latency/ecosystem comparison, adaptation dependencies, trade-offs, assumptions, uncertainties, confidence, fallback, and conditions that would trigger reconsideration. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “The name of the chosen model and its benchmark score. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Decision traceability.

### Common Weak Answer
“The name of the chosen model and its benchmark score.”

### Canonical Lesson
- ID: `LLM-10.08`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/08-End-to-End-Model-Selection-Lab.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — How

### Question
How do you build a workload specification, and why does it come first?

### Expected Answer
Describe the actual application: task, users, input/output patterns, acceptable outcomes and important failure conditions, plus latency, throughput, availability, resource, privacy, cost, and maintainability needs. Separate hard constraints from preferences; distinguish confirmed violations from missing evidence; expose contradictory requirements and provisional assumptions. A rigorous comparison on the wrong requirements still yields a poor decision. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Look at the leaderboard and shortlist the top three. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Requirements-first selection.

### Common Weak Answer
“Look at the leaderboard and shortlist the top three.”

### Canonical Lesson
- ID: `LLM-10.01`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/01-Requirements-and-Workload-Characterization.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q3 — Failure Analysis

### Question
A candidate’s documentation doesn’t mention a data-residency guarantee. Do you exclude it?

### Expected Answer
Not automatically. Distinguish eligible, ineligible (confirmed mandatory violation), and eligibility-unconfirmed (missing evidence). Missing evidence is not proof of failure; investigate if resolving it could materially change the decision, and verify rather than infer from labels. Governance specifics belong to ENT. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “No guarantee stated, so it fails—or—“Assume it’s fine. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Eligibility-state discipline.

### Common Weak Answer
“No guarantee stated, so it fails”—or—“Assume it’s fine.”

### Canonical Lesson
- ID: `LLM-10.02`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/02-Model-Capability-Fit-and-Candidate-Shortlisting.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q4 — How

### Question
How do you shortlist without re-surveying the whole landscape?

### Expected Answer
Derive required capabilities from the workload, separate them from optional advantages, discover plausible candidates from relevant sources, and verify basic task, I/O, language, context, and interface compatibility. Keep a traceable candidate register with evidence and limitations and revisit it when requirements change. The shortlist bridges requirements and evaluation. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Try every available model. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Disciplined narrowing.

### Common Weak Answer
“Try every available model.”

### Canonical Lesson
- ID: `LLM-10.02`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/02-Model-Capability-Fit-and-Candidate-Shortlisting.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q5 — Engineering Judgment

### Question
A vendor shows strong public-benchmark results. Is that enough evidence?

### Expected Answer
Evidence is useful only relative to a specific requirement and decision. Assess workload relevance, provenance, transparency, version, and conditions; separate claims, source findings, and conclusions; record evidence sufficiency as Sufficient, Insufficient, or Conflicting. A credible source can still be insufficient. Gather more when unresolved uncertainty could change the decision; evaluation methodology itself is LLM-08. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “It beats the others on the benchmark, so pick it. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Evidence appraisal.

### Common Weak Answer
“It beats the others on the benchmark, so pick it.”

### Canonical Lesson
- ID: `LLM-10.03`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/03-Evaluation-Evidence-for-Model-Selection.md`

### Difficulty
`mid`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q6 — Trade-off

### Question
Two models differ in price per token and in task success rate. How do you compare cost?

### Expected Answer
Unit price is not workload cost. Compare against a defined workload and outcome, include all relevant operations, and use cost per successful task when completion differs, stating assumptions. Distinguish one-attempt from retry-until-success economics and account for fallbacks. Count each expense once and keep scopes equivalent. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Pick the cheaper per-token model. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Workload-based economics.

### Common Weak Answer
“Pick the cheaper per-token model.”

### Canonical Lesson
- ID: `LLM-10.04`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/04-Cost-Latency-and-Total-Cost-of-Ownership.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q7 — Scenario

### Question
Compare hosted vs self-hosted deployment on TCO and latency for the same workload.

### Expected Answer
Use equivalent boundaries and a consistent time horizon, treat fixed, variable, and stepwise costs appropriately, and avoid double-counting shared costs. Measure latency at the user/system boundary with percentiles under representative concurrency; separate latency from throughput and end-to-end from model inference latency. Use break-even and sensitivity analysis because conclusions depend on assumptions. Serving architecture detail is PROD. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Self-hosting is cheaper at scale with no assumptions. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
TCO and latency rigor.

### Common Weak Answer
“Self-hosting is cheaper at scale” with no assumptions.

### Canonical Lesson
- ID: `LLM-10.04`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/04-Cost-Latency-and-Total-Cost-of-Ownership.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q8 — Comparison

### Question
Hosted API, open weights self-hosted, and managed hosting of open weights: how do they differ as selection dimensions?

### Expected Answer
Capability, access method, deployment model, and ecosystem fit are distinct. Hosted APIs reduce some infrastructure duties but add service dependencies. Open weights add flexibility, but licensing and operational obligations still apply; self-hosting shifts serving and maintenance to you. Managed hosting of open weights can combine model access with reduced infrastructure ownership. Licensing and data boundaries can be mandatory constraints. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Open weights = free and private. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Dimension separation without vendor inflation.

### Common Weak Answer
“Open weights = free and private.”

### Canonical Lesson
- ID: `LLM-10.05`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/05-Hosted-APIs-Open-Weights-and-Ecosystem-Fit.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q9 — Failure Analysis

### Question
You swap providers behind a “compatible” API and quality drops. What was assumed?

### Expected Answer
Interface portability does not guarantee behavioral portability. Model identity, runtime configuration, and lifecycle changes affect the validity of earlier selection evidence, so re-evaluate on the workload. Ecosystem maturity and SDK convenience are insufficient criteria on their own. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Same API schema, so same behavior. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Portability realism.

### Common Weak Answer
“Same API schema, so same behavior.”

### Canonical Lesson
- ID: `LLM-10.05`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/05-Hosted-APIs-Open-Weights-and-Ecosystem-Fit.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q10 — Engineering Judgment

### Question
Candidate A is the best today; candidate B is cheaper and “could reach parity with fine-tuning.” How do you weigh B?

### Expected Answer
Adaptation potential is a conditional hypothesis, not demonstrated capability; keep measured capability separate from projected improvement. Diagnose the failure mechanism, assess technical, data, compute, operational, economic, and governance feasibility, compare against simpler credible alternatives, and check protected capabilities for regressions. Passing an experiment isn’t production readiness; compare complete solution paths with lifecycle cost. Mechanisms are LLM-09. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Fine-tune B; it will catch up and cost less. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Adaptation dependency judgment.

### Common Weak Answer
“Fine-tune B; it will catch up and cost less.”

### Canonical Lesson
- ID: `LLM-10.06`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/06-Adaptation-Feasibility-and-Selection-Dependencies.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q11 — Comparison

### Question
Compare constraint-first selection, weighted scoring, Pareto analysis, and risk-adjusted analysis.

### Expected Answer
Constraint-first applies mandatory eligibility before ranking; confirmed mandatory failures are excluded from weighted ranking. Weighted scoring organizes explicit priorities for comparable criteria but needs sensitivity testing and avoids double-counting or mixing scales. Pareto analysis removes dominated candidates without inventing weights. Risk-adjusted analysis addresses uncertainty and failure consequences. None replaces judgment or resolves a mandatory constraint alone. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Score everything and take the highest total. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Framework literacy and limits.

### Common Weak Answer
“Score everything and take the highest total.”

### Canonical Lesson
- ID: `LLM-10.07`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/07-Comparative-Decision-Frameworks-and-Trade-offs.md`

### Difficulty
`senior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
Where does LLM-10 stop relative to LLM-01, LLM-08, LLM-09, RET, AGT, and PROD/ENT?

### Expected Answer
LLM-10 owns the decision workflow: requirements, eligibility, shortlisting, interpreting evidence, economics, ecosystem fit, adaptation dependencies, comparison, decision record, and reconsideration triggers. LLM-01 owns the landscape; LLM-08 owns evaluation methodology; LLM-09 owns optimization/adaptation mechanisms; **RET** owns retrieval-system requirements and retrieval-channel fitness when selection depends on RAG/search capability (do not redesign indexes here); **AGT** owns agent-runtime/tooling fitness when selection depends on tool-using agents (do not design agent loops here); PROD owns serving and operations; ENT owns governance and enterprise constraints. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Teaching evaluation, serving, retrieval architecture, or agent design inside a selection answer. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Ownership map including RET/AGT hand-offs from the chapter Scope table.

### Common Weak Answer
Teaching evaluation, serving, retrieval architecture, or agent design inside a selection answer.

### Canonical Lesson
- ID: `LLM-10.README`
- Path: `docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
