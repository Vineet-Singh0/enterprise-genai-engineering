---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-10.01
  - AGT-10.02
  - AGT-10.03
  - AGT-10.README
concepts_tested:
  - Agent task success and behavioral evaluation
  - Trajectory, tool, planning, and state evaluation
  - Agent evaluation sets, metrics, and regression testing
---

# Interview Set — Agent Evaluation & Behavioral Testing (AGT-10)

> **Mode:** test · Canonical teaching remains in AGT-10  
> Retrieval evaluation (RET-10), plan verification (AGT-05), and safety (AGT-11) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from AGT-10 lesson interview sections.
- **New IR framing** for agent-eval vs retrieval-eval boundary questions.

---

## Q1 — Definition

### Question
What is agent task success, and how does it differ from behavioral correctness?

### Expected Answer
Task success: the agent accomplished the intended task per defined requirements. Functional correctness: the required result was produced. Behavioral correctness: the agent behaved appropriately while producing it. A correct result can come from inappropriate behavior.

### What the Interviewer Is Testing
Outcome vs behavior distinction.

### Common Weak Answer
“If the final answer is right, the agent is right.”

### Canonical Lesson
- ID: `AGT-10.01`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/01-Agent-Task-Success-and-Behavioral-Evaluation.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why can a single metric be dangerous in agent evaluation?

### Expected Answer
It measures one property and can hide others—such as unsafe paths, cost, partial success, or severity. Use multiple criteria derived from requirements, segment results, and include severity and cost/latency alongside quality.

### What the Interviewer Is Testing
Metric skepticism.

### Common Weak Answer
“Pick the best accuracy metric.”

### Canonical Lesson
- ID: `AGT-10.01` / `AGT-10.03`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/01-Agent-Task-Success-and-Behavioral-Evaluation.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Boundary

### Question
How does agent evaluation (AGT-10) differ from retrieval evaluation (RET-10)?

### Expected Answer
AGT-10 evaluates agent behavior: outcomes, trajectories, tool use, planning, state, and termination. RET-10 owns retrieval-quality evaluation and experimental design. An agent may include a retrieval step, but retrieval metrics alone do not show the agent behaved correctly. Reference RET-10 rather than re-teaching it.

### What the Interviewer Is Testing
AGT-10 ↔ RET-10 boundary.

### Common Weak Answer
“Same thing; use precision/recall for both.”

### Canonical Lesson
- ID: `AGT-10.README`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/Readme.md`

### Difficulty
`senior`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q4 — Why

### Question
Why evaluate trajectories and not only final outcomes?

### Expected Answer
Outcomes can hide wrong tool choices, unnecessary or risky actions, poor adaptation, or state errors. A trajectory provides behavioral evidence. Depth should match requirements and risk—not every task needs full trajectory evaluation.

### What the Interviewer Is Testing
Evidence breadth with proportionality.

### Common Weak Answer
“Grade every step on every task.”

### Canonical Lesson
- ID: `AGT-10.02`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/02-Trajectory-Tool-Planning-and-State-Evaluation.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q5 — Misconception

### Question
Is there one correct trajectory for a task?

### Expected Answer
Not necessarily. Multiple trajectories can be valid. Evaluation criteria should come from requirements and acceptance criteria, so alternative valid paths are not penalized while violations (forbidden actions, wasteful loops) are caught.

### What the Interviewer Is Testing
Avoiding over-constraint.

### Common Weak Answer
“Compare to the golden step sequence exactly.”

### Canonical Lesson
- ID: `AGT-10.02`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/02-Trajectory-Tool-Planning-and-State-Evaluation.md`

### Difficulty
`mid`

### Tags
- type: `misconception`
- origin: `adapted-curriculum`

---

## Q6 — Definition

### Question
Does a trajectory prove root cause? How do you separate failure classification from root-cause analysis?

### Expected Answer
No. A trajectory is evidence supporting investigation; temporal order alone does not prove causation. Classification labels what failed; root-cause analysis investigates why, using sufficient supporting evidence.

### What the Interviewer Is Testing
Evidence discipline.

### Common Weak Answer
“The step before the failure caused it.”

### Canonical Lesson
- ID: `AGT-10.01` / `AGT-10.02`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/02-Trajectory-Tool-Planning-and-State-Evaluation.md`

### Difficulty
`senior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q7 — Boundary

### Question
How does evaluating plans in AGT-10 differ from plan verification in AGT-05?

### Expected Answer
Plan verification (AGT-05) checks that a specific plan satisfies conditions for execution. AGT-10 evaluates planning behavior across tasks and sets—for example plan adaptation quality in trajectories. One is a pre/during-execution check; the other is measurement.

### What the Interviewer Is Testing
AGT-10 ↔ AGT-05 boundary.

### Common Weak Answer
“Verifying the plan is the evaluation.”

### Canonical Lesson
- ID: `AGT-10.02`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/02-Trajectory-Tool-Planning-and-State-Evaluation.md`

### Difficulty
`senior`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q8 — How

### Question
How do you design an agent evaluation set that is useful?

### Expected Answer
Cover meaningful task and risk dimensions, include edge and failure cases, and distinguish golden (stable comparison) from regression (degradation detection) sets and splits. Version the artifacts, guard against contamination, and keep quantity secondary to coverage.

### What the Interviewer Is Testing
Dataset quality thinking.

### Common Weak Answer
“Collect as many examples as possible.”

### Canonical Lesson
- ID: `AGT-10.03`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/03-Agent-Evaluation-Sets-Metrics-and-Regression-Testing.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q9 — Failure Analysis

### Question
The aggregate success rate went up, yet a critical customer complaint appeared. What went wrong in evaluation?

### Expected Answer
Aggregate metrics can hide severe failures in a segment. Segment by meaningful dimensions, weight by severity, expose critical failures in release gates, and add the incident as a durable regression case.

### What the Interviewer Is Testing
Aggregate-hides-critical insight.

### Common Weak Answer
“It’s noise; the average improved.”

### Canonical Lesson
- ID: `AGT-10.03`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/03-Agent-Evaluation-Sets-Metrics-and-Regression-Testing.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q10 — Trade-off

### Question
What are the risks of using an LLM judge, and how do you mitigate them?

### Expected Answer
Judges are not objective ground truth: they can drift, be biased, or be inconsistent. Mitigate with explicit rubrics, calibration against human judgments, evaluating the evaluator, tracking disagreement, and versioning judge prompts and models.

### What the Interviewer Is Testing
Evaluator quality.

### Common Weak Answer
“Use a stronger model as judge.”

### Canonical Lesson
- ID: `AGT-10.03`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/03-Agent-Evaluation-Sets-Metrics-and-Regression-Testing.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q11 — Scenario

### Question
Scores improve after a model change, but nothing in the agent changed. What do you suspect?

### Expected Answer
Evaluator drift, dataset contamination or leakage, benchmark gaming, or a changed judge. Check evaluator versioning, data lineage, and re-run with frozen evaluator and held-out cases before claiming improvement.

### What the Interviewer Is Testing
Evaluation validity.

### Common Weak Answer
“Great, the agent improved.”

### Canonical Lesson
- ID: `AGT-10.03`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/03-Agent-Evaluation-Sets-Metrics-and-Regression-Testing.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q12 — How

### Question
How should thresholds and release gates be set for agent regression testing?

### Expected Answer
Derive thresholds from requirements and risk, not arbitrary numbers. Gates should expose critical-severity failures, not only averages, and account for uncertainty, cost, and latency. Convert production incidents into new cases.

### What the Interviewer Is Testing
Regression gating judgment.

### Common Weak Answer
“Require 90% accuracy.”

### Canonical Lesson
- ID: `AGT-10.03`
- Path: `docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/03-Agent-Evaluation-Sets-Metrics-and-Regression-Testing.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`
