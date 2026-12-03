---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - LLM-08.01
  - LLM-08.02
  - LLM-08.03
  - LLM-08.04
  - LLM-08.05
  - LLM-08.06
  - LLM-08.07
  - LLM-08.08
  - LLM-08.09
  - LLM-08.README
concepts_tested:
  - Evaluation objectives and dataset integrity
  - Metrics, human evaluation, LLM-as-a-judge
  - Task and application-level evaluation
  - Benchmarking and statistical interpretation
  - Reproducible evaluation workflows
---

# Interview Set — Language Model Evaluation and Benchmarking (LLM-08)

> **Mode:** test · Canonical teaching remains in LLM-08  
> Retrieval evaluation (RET-10), agent evaluation (AGT), behavior diagnosis (LLM-07), selection (LLM-10), monitoring (PROD) referenced only.

## Source Note

- Curriculum-driven reasoning questions spanning LLM-08.01–09.
- Emphasizes what evidence establishes; no invented scores or benchmark results.

---

## Q1 — Definition

### Question
Distinguish evaluation, benchmarking, regression testing, and production monitoring.

### Expected Answer
Evaluation gathers evidence that a model or application meets defined requirements. Benchmarking compares candidates under controlled conditions. Regression testing asks whether a change broke previously acceptable behavior. Production monitoring observes the deployed system over time. Mechanism: each answers a different decision question and needs matching data and metrics. Trade-off/boundary: operational monitoring ownership is PROD; LLM-08 owns evaluation methodology, not production ops stacks. Misconception: “They’re all testing.” Decision: name the decision first, then choose evaluation, benchmark, regression, or monitoring—not a generic “test.”

### What the Interviewer Is Testing
Purpose-based vocabulary.

### Common Weak Answer
“They’re all testing.”

### Canonical Lesson
- ID: `LLM-08.01`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/01-Evaluation-Foundations-and-Objectives.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — How

### Question
How do you turn “the assistant should be accurate and helpful” into an evaluation objective?

### Expected Answer
Start from the engineering decision, define the evaluation target and system boundary, then translate vague requirements into observable success criteria—often multidimensional. Mechanism: a single score or a few anecdotes is insufficient; evidence must be relevant, credible, and sufficient for that decision. Trade-off/boundary: picking BLEU or a public leaderboard without mapping to requirements is metric shopping. Misconception: “Pick BLEU and a leaderboard.” Decision: write explicit criteria and properties to measure before selecting metrics or datasets.

### What the Interviewer Is Testing
Requirement-to-measure translation.

### Common Weak Answer
“Pick BLEU and a leaderboard.”

### Canonical Lesson
- ID: `LLM-08.01`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/01-Evaluation-Foundations-and-Objectives.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q3 — Failure Analysis

### Question
Your eval dataset scores are great, but production quality is poor. What dataset problems do you suspect?

### Expected Answer
Suspect target-population mismatch or sampling bias, missing difficult/high-impact cases, weak labels, duplicates, leakage between development and holdout data, or training-data contamination. Mechanism: distinguish contamination from test-set overfitting via repeated development feedback, preserve provenance/versions, and interpret scores only within dataset scope—large ≠ representative of production. Trade-off/boundary: “get more data” without fixing representativeness can amplify the same bias and inflate false confidence. Misconception: “Get more data.” Decision: audit coverage, labels, and leakage against the production population before trusting the high eval score as release evidence.

### What the Interviewer Is Testing
Data-integrity diagnosis.

### Common Weak Answer
“Get more data.”

### Canonical Lesson
- ID: `LLM-08.02`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/02-Evaluation-Dataset-Design-and-Data-Integrity.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q4 — Trade-off

### Question
What do BLEU/ROUGE, semantic similarity, and exact match each tell you—and not tell you?

### Expected Answer
Exact match fits when strict equality is the requirement. BLEU/ROUGE measure n-gram overlap—not universal correctness. Semantic similarity is evidence of relatedness, not proof of equivalence. Mechanism: choose the metric by the property that matters and document what it cannot establish; inspect failure cases alongside aggregates. Trade-off/boundary: higher overlap can reward fluent wrong answers. Misconception: “Higher ROUGE means a better answer.” Decision: map each metric to a property, then reject it when the property you care about is truth, grounding, or policy compliance.

### What the Interviewer Is Testing
Metric blind spots.

### Common Weak Answer
“Higher ROUGE means a better answer.”

### Canonical Lesson
- ID: `LLM-08.03`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/03-Metrics-for-Language-Model-Evaluation.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Comparison

### Question
A structured-output extractor returns valid JSON 99% of the time. What other levels of correctness do you measure? How does grounding differ from factual correctness?

### Expected Answer
Separate structural validity from field-level and record-level correctness; a valid object can still carry wrong values or unsupported claims. Mechanism: factual correctness concerns truth of claims; grounding concerns whether claims are supported by supplied evidence—and these can diverge even when JSON parses cleanly. Trade-off/boundary: averages can hide critical failures, so use hard constraints for non-compensable errors rather than letting them wash out in a mean score. Misconception: “99% valid means 99% good.” Decision: report structure, field accuracy, and grounding/factual checks as distinct metrics, with hard gates where a single bad field is unacceptable.

### What the Interviewer Is Testing
Layered correctness.

### Common Weak Answer
“99% valid means 99% good.”

### Canonical Lesson
- ID: `LLM-08.03`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/03-Metrics-for-Language-Model-Evaluation.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `new-ir`

---

## Q6 — Why

### Question
When is human evaluation needed, and how do you handle rater disagreement?

### Expected Answer
Use human evaluation when target quality requires interpretation that exact matches or deterministic checks cannot capture. Mechanism: define distinct, observable rubric dimensions with levels and examples; calibrate via pilots; choose absolute, pairwise, or ranking methods to fit the decision. Trade-off/boundary: disagreement is evidence to investigate—agreement ≠ correctness—so preserve judgments, rubric versions, and adjudication records. Misconception: “Average the scores and move on.” Decision: treat disagreement as a signal to refine the rubric or sample, not noise to erase by averaging.

### What the Interviewer Is Testing
Rubric design and disagreement handling.

### Common Weak Answer
“Average the scores and move on.”

### Canonical Lesson
- ID: `LLM-08.04`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/04-Human-Evaluation-and-Rubric-Design.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q7 — Engineering Judgment

### Question
A team wants to use an LLM judge to gate releases. How do you establish that it can be trusted?

### Expected Answer
Validate the judge independently of the system under test with a labeled set covering positives, negatives, borderline, conflicting evidence, and common failures—labels not copied from the judge. Mechanism: measure false-pass and false-fail rates by category and severity; aggregate accuracy can hide rare severe misses. Trade-off/boundary: separate development, validation, and held-out sets; repeatability ≠ correctness; acceptance criteria must match decision risk. Misconception: “Use the strongest model as judge; it’s reliable.” Decision: gate releases on the judge only after risk-calibrated error rates are acceptable on held-out cases.

### What the Interviewer Is Testing
Judge validation rigor.

### Common Weak Answer
“Use the strongest model as judge; it’s reliable.”

### Canonical Lesson
- ID: `LLM-08.05`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/05-Automated-Evaluation-and-LLM-as-a-Judge.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q8 — Scenario

### Question
A document-extraction app has good model-level scores but users complain. How do you evaluate it?

### Expected Answer
Distinguish model-output, task-level, and application-level evaluation; evaluate where the user outcome is decided and use lower levels only to explain. Mechanism: define task contracts and failure paths, test the full workflow including error handling, separate technical proxies from user/business outcomes, and verify actual state changes for side-effecting operations. Trade-off/boundary: raising model F1 alone may miss integration, UX, and post-processing failures that users feel. Misconception: “Raise the model’s F1.” Decision: add application-level success criteria and regression tests for recurring end-to-end defects before calling the system improved.

### What the Interviewer Is Testing
Application-level evaluation.

### Common Weak Answer
“Raise the model’s F1.”

### Canonical Lesson
- ID: `LLM-08.06`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/06-Task-Specific-and-Application-Level-Evaluation.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q9 — Scenario

### Question
Design a fair comparison between two model configurations.

### Expected Answer
Start from an explicit decision and comparison question; build a task suite that matches it; establish meaningful baselines; control prompts, settings, evaluation method, and data; apply consistent metrics; report aggregate and category results. Mechanism: treat hard constraints separately from preferences, include operational cost when relevant, and limit conclusions to documented evidence and uncertainty. Trade-off/boundary: the aim is decision evidence, not a leaderboard. Misconception: “Run both on a public benchmark and pick the higher number.” Decision: design a controlled, requirement-mapped comparison before interpreting which config wins.

### What the Interviewer Is Testing
Controlled comparison design.

### Common Weak Answer
“Run both on a public benchmark and pick the higher number.”

### Canonical Lesson
- ID: `LLM-08.07`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/07-Benchmarking-and-Controlled-Model-Comparison.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q10 — Engineering Judgment

### Question
Config B beats A by two points on one run. How do you decide whether it’s real and worth acting on?

### Expected Answer
Frame a testable hypothesis and primary outcome; account for sampling and measurement variability; prefer paired designs where both candidates see the same cases; report uncertainty. Mechanism: distinguish statistical from practical significance, account for repeated comparisons/selection effects, and avoid causal claims beyond the design. Trade-off/boundary: tie the go/no-go to predefined engineering requirements, not a lone delta or a p-value fetish. Misconception: “It’s higher, so B wins,” or “p < 0.05, ship it.” Decision: require repeatable, practically meaningful gains under the stated requirements before acting.

### What the Interviewer Is Testing
Statistical interpretation.

### Common Weak Answer
“It’s higher, so B wins,” or “p < 0.05, ship it.”

### Canonical Lesson
- ID: `LLM-08.08`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/08-Experimental-Design-and-Statistical-Interpretation.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q11 — Debugging

### Question
This week’s eval score dropped and nobody can explain why. What workflow properties would have made this diagnosable?

### Expected Answer
Version datasets, prompts, model configs, and evaluators; separate configuration, execution, scoring, and reporting; persist raw outputs and execution records; make failures, retries, and partial runs visible; cache with explicit invalidation; preserve history and traceable reports. Mechanism: without those artifacts, score movement is unattributable. Trade-off/boundary: perfect reproduction may be impossible—document limits rather than pretending runs are identical. Misconception: “Rerun it and hope it goes back up.” Decision: treat eval pipelines as versioned systems so score changes can be bisected to a concrete change.

### What the Interviewer Is Testing
Reproducible workflow design.

### Common Weak Answer
“Rerun it and hope it goes back up.”

### Canonical Lesson
- ID: `LLM-08.09`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/09-Reproducible-Evaluation-Workflows-and-Practical-Lab.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q12 — Architecture / Boundary

### Question
How does LLM-08 differ from RET-10, and from AGT and LLM-10?

### Expected Answer
LLM-08 owns general evaluation methodology: objectives, datasets, metrics, human/judge evaluation, benchmarking, statistics, and reproducibility. Mechanism: retrieval-specific metrics and component eval belong to RET-10; tool-use/agent trajectory evaluation to AGT; LLM-10 consumes evaluation evidence for selection decisions rather than defining methodology. Trade-off/boundary: do not reuse generic LM metrics as a substitute for retrieval or agent eval contracts. Misconception: “All evaluation is the same; use the same metrics for RAG.” Decision: keep methodology here and route domain-specific eval or selection use of evidence to the owning chapter.

### What the Interviewer Is Testing
Evaluation ownership boundaries.

### Common Weak Answer
“All evaluation is the same; use the same metrics for RAG.”

### Canonical Lesson
- ID: `LLM-08.README`
- Path: `docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
