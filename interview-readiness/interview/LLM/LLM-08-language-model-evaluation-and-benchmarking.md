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
Evaluation gathers evidence that a model or application meets defined requirements. Benchmarking compares candidates under controlled conditions. Regression testing asks whether a change broke previously acceptable behavior. Production monitoring observes the deployed system over time (operational monitoring is PROD-owned). Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “They’re all testing. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Start from the engineering decision; define the evaluation target and system boundary; translate requirements into observable success criteria; treat quality as multidimensional where needed. Avoid unsupported conclusions from a single score or a few examples; the test is whether evidence is relevant, credible, and sufficient for the decision. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Pick BLEU and a leaderboard. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Target-population mismatch or sampling bias, missing difficult or high-impact cases, weak labels, duplicates, leakage between development and final data, or training-data contamination. Distinguish contamination from test-set overfitting through repeated development feedback. Preserve provenance and versions; interpret scores only within dataset scope. Large ≠ representative. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Get more data. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Exact match fits cases where strict equality is the requirement. BLEU and ROUGE are overlap-based, not universal measures of correctness. Semantic similarity is evidence of relatedness, not proof of equivalence. Choose by the property that matters and document what the metric cannot establish; inspect failure cases. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Higher ROUGE means a better answer. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Separate structural validity from field-level and record-level correctness. Factual correctness concerns truth; grounding concerns whether the claim is supported by the supplied evidence. Combine metrics carefully, and use hard constraints when critical failures cannot be compensated for by an average. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “99% valid means 99% good. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
When the target quality requires interpretation and can’t be adequately measured by exact comparison or deterministic checks. Use distinct, observable rubric dimensions with explicit levels and examples; calibrate raters via pilots; pick absolute, pairwise, or ranking per decision. Treat disagreement as evidence to investigate, distinguish agreement from correctness, and preserve judgments, rubric versions, and adjudication records. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Average the scores and move on. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Validate independently of the system being judged: build a labeled validation set (positives, negatives, borderline, conflicting evidence, common failure patterns) with labels not copied from the judge. Compare to reference judgments with false-pass and false-fail rates, per-category and by severity—aggregate accuracy can hide rare severe misses. Separate development, validation, and held-out test sets; test repeatability, noting that repeatable ≠ correct. Match acceptance criteria to decision risk. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Use the strongest model as judge; it’s reliable. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Distinguish model-output, task-level, and application-level evaluation; evaluate at the level where the outcome matters and use lower levels to explain. Define task contracts and success/failure conditions, test the full workflow including failure paths, separate technical proxies from user/business outcomes, run error analysis distinguishing symptoms from root causes, and verify actual state changes for side-effecting operations. Add regression tests for recurring defects. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Raise the model’s F1. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Start from an explicit decision and comparison question; build a task suite matching it; establish meaningful baselines; control relevant variables (prompts, settings, evaluation method, data); apply consistent metrics; report aggregate and category-level results; treat hard constraints separately from preferences; include operational cost when relevant; document uncertainty and configuration and limit conclusions to the evidence. The aim is evidence for a decision, not a leaderboard. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Run both on a public benchmark and pick the higher number. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Frame a testable hypothesis and primary outcome; account for sampling and measurement variability; prefer a paired design where both candidates see the same cases; report confidence intervals/uncertainty; distinguish statistical from practical significance; account for repeated comparisons and selection effects; avoid causal claims beyond the design. Tie the conclusion to predefined engineering requirements. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “It’s higher, so B wins, or “p < 0.05, ship it. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Versioned datasets, prompts, model configs, and evaluators; separate configuration, execution, scoring, and reporting; persisted raw outputs and execution records; visible failures, retries, and partial runs; caching with explicit invalidation; preserved history and traceable reports. Perfect reproduction may not be possible, so document its limits. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Rerun it and hope it goes back up. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
LLM-08 owns general evaluation methodology: objectives, datasets, metrics, human and judge evaluation, benchmarking, statistics, and reproducibility. Retrieval-specific metrics and evaluation of retrieval components belong to RET-10; tool-use and agent trajectory evaluation to AGT; LLM-10 uses evaluation evidence in model-selection decisions rather than defining methodology. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “All evaluation is the same; use the same metrics for RAG. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
