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
A decision record is a reviewable document of the recommendation so others can audit and revisit it. Mechanism: it should capture workload and requirements, hard constraints vs preferences, shortlist and exclusions, evidence and sufficiency, cost/latency/ecosystem comparison, adaptation dependencies, trade-offs, assumptions, uncertainties, confidence, fallback, and reconsideration triggers. Trade-off/boundary: a model name plus a benchmark score is not a decision—it hides why alternatives lost. Misconception: “The name of the chosen model and its benchmark score.” Decision: write the full record before declaring a winner so the choice can be defended and reopened when conditions change.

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
Describe the real application: task, users, input/output patterns, acceptable outcomes and important failure conditions, plus latency, throughput, availability, resource, privacy, cost, and maintainability needs. Mechanism: separate hard constraints from preferences, distinguish confirmed violations from missing evidence, and expose contradictions and provisional assumptions. Trade-off/boundary: a rigorous comparison on the wrong requirements still yields a poor decision—leaderboards cannot substitute for the workload. Misconception: “Look at the leaderboard and shortlist the top three.” Decision: lock a workload spec before shortlisting so every later comparison maps to the same requirements.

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
Not automatically. Distinguish eligible, ineligible (confirmed mandatory violation), and eligibility-unconfirmed (missing evidence). Mechanism: missing documentation is not proof of failure—investigate if resolving the gap could change the decision, and verify with the provider rather than inferring from marketing labels or silence. Trade-off/boundary: governance policy specifics belong to ENT; LLM-10 owns the eligibility-state discipline that prevents false excludes and false accepts. Misconception: “No guarantee stated, so it fails”—or—“Assume it’s fine.” Decision: mark residency as unconfirmed, seek written proof, and only exclude once a mandatory violation is confirmed.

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
Derive required capabilities from the workload, separate them from optional advantages, discover plausible candidates from relevant sources, and verify basic task, I/O, language, context, and interface compatibility. Mechanism: keep a traceable candidate register with evidence and limitations, and revisit it when requirements change—the shortlist bridges requirements and evaluation. Trade-off/boundary: trying every available model wastes evidence budget. Misconception: “Try every available model.” Decision: shortlist only candidates that clear hard capability/compatibility gates, then evaluate that finite set deeply.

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
Evidence is useful only relative to a specific requirement and decision. Mechanism: assess workload relevance, provenance, transparency, version, and conditions; separate claims, source findings, and conclusions; record sufficiency as Sufficient, Insufficient, or Conflicting. Trade-off/boundary: a credible source can still be insufficient for your workload; gather more when unresolved uncertainty could change the decision. Evaluation methodology itself is LLM-08. Misconception: “It beats the others on the benchmark, so pick it.” Decision: accept public scores only as partial evidence and require workload-mapped eval before selection.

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
Unit price is not workload cost. Mechanism: compare against a defined workload and outcome, include all relevant operations, and prefer cost per successful task when completion rates differ—stating assumptions. Distinguish one-attempt from retry-until-success economics and account for fallbacks; count each expense once with equivalent scopes. Trade-off/boundary: cheaper tokens can be more expensive per success. Misconception: “Pick the cheaper per-token model.” Decision: compute cost per successful outcome under the workload before ranking candidates on price.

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
Use equivalent cost boundaries and a consistent time horizon; treat fixed, variable, and stepwise costs carefully and avoid double-counting shared costs. Mechanism: measure latency at the user/system boundary with percentiles under representative concurrency; separate latency from throughput and end-to-end from model inference latency; use break-even and sensitivity analysis because conclusions depend on assumptions. Trade-off/boundary: serving architecture detail is PROD. Misconception: “Self-hosting is cheaper at scale” with no assumptions. Decision: compare TCO and latency under stated assumptions and sensitivity ranges, then choose—don’t assert scale economics as a universal law.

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
Capability, access method, deployment model, and ecosystem fit are distinct dimensions. Mechanism: hosted APIs reduce some infrastructure duties but add service dependencies; open weights add flexibility while licensing and operational obligations remain; self-hosting shifts serving/maintenance to you; managed hosting of open weights can combine model access with reduced infrastructure ownership. Trade-off/boundary: licensing and data boundaries can be mandatory constraints. Misconception: “Open weights = free and private.” Decision: score access, ops ownership, and license constraints separately from raw model capability before choosing a path.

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
Interface portability does not guarantee behavioral portability. Mechanism: model identity, runtime defaults, and lifecycle changes can invalidate earlier selection evidence even when request/response schemas look compatible—so quality can drop without a “breaking” API change. Trade-off/boundary: ecosystem maturity and SDK convenience are insufficient selection criteria on their own and do not replace workload re-evaluation. Misconception: “Same API schema, so same behavior.” Decision: treat provider and model identity as part of the selection contract and re-run workload evals before cutover.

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
Adaptation potential is a conditional hypothesis, not demonstrated capability—keep measured capability separate from projected improvement. Mechanism: diagnose the failure mode, assess technical/data/compute/operational/economic/governance feasibility, compare against simpler alternatives, and check protected capabilities for regressions. Trade-off/boundary: a passing experiment is not production readiness; compare complete solution paths with lifecycle cost. Adaptation mechanisms are LLM-09. Misconception: “Fine-tune B; it will catch up and cost less.” Decision: only prefer B if a feasible adaptation plan with measured gains and full-path cost beats A’s current fitness.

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
Constraint-first applies mandatory eligibility before ranking; confirmed mandatory failures are excluded from weighted scoring. Weighted scoring organizes explicit priorities for comparable criteria but needs sensitivity testing and must avoid double-counting or mixed scales. Pareto analysis removes dominated candidates without inventing weights. Risk-adjusted analysis addresses uncertainty and failure consequences. Mechanism: none replaces judgment or alone resolves a mandatory constraint. Trade-off/boundary: scoring everything into one total can hide hard failures. Misconception: “Score everything and take the highest total.” Decision: apply constraints first, then use the lightest ranking method that fits the remaining comparable criteria.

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
LLM-10 owns the selection decision workflow: requirements, eligibility, shortlisting, interpreting evidence, economics, ecosystem fit, adaptation dependencies, comparison, decision record, and reconsideration triggers. Mechanism: LLM-01 owns landscape; LLM-08 owns evaluation methodology; LLM-09 owns optimization/adaptation mechanisms; RET owns retrieval-system fitness when selection depends on RAG/search (do not redesign indexes here); AGT owns agent-runtime/tooling fitness (do not design agent loops here); PROD owns serving/ops; ENT owns governance constraints. Trade-off/boundary: selection answers consume neighboring evidence—they should not teach those domains. Misconception: teaching evaluation, serving, retrieval architecture, or agent design inside a selection answer. Decision: keep the decision record here and route deep dives to the owning chapter.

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
