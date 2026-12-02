---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-05.01
  - AGT-05.02
  - AGT-05.03
  - AGT-05.README
concepts_tested:
  - Task decomposition and agent planning
  - Plan execution, replanning, and adaptation
  - Verification, critique, and plan quality
---

# Interview Set — Planning & Adaptive Execution (AGT-05)

> **Mode:** test · Canonical teaching remains in AGT-05  
> Runtime continuation (AGT-02), workflows (AGT-06), and evaluation (AGT-10) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from AGT-05 lesson interview sections.
- **New IR framing** for planning-vs-continuation boundary questions.

---

## Q1 — Definition

### Question
What is agent planning, and what do decomposition, dependency, and prerequisite mean in it?

### Expected Answer
Planning decides what strategy should achieve a goal. Decomposition breaks the goal into subgoals and actions. A dependency is a relationship where one part relies on another (build before deploy); a prerequisite is a condition that must hold before an action proceeds (artifact exists). Constraints bound the plan.

### What the Interviewer Is Testing
Core planning vocabulary.

### Common Weak Answer
“Planning is a list of steps.”

### Canonical Lesson
- ID: `AGT-05.01`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/01-Task-Decomposition-and-Agent-Planning.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Boundary

### Question
How is planning different from runtime continuation (AGT-02)?

### Expected Answer
Runtime continuation decides what happens next in execution—continue, stop, take the next action under bounds. Planning decides whether the strategy remains right and revises it if not. A run can continue without any replanning, and a step limit is not a plan change.

### What the Interviewer Is Testing
AGT-05 ↔ AGT-02 boundary.

### Common Weak Answer
“Every next step is replanning.”

### Canonical Lesson
- ID: `AGT-05.02` / `AGT-05.README`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/02-Plan-Execution-Replanning-and-Adaptation.md`

### Difficulty
`mid`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q3 — Why

### Question
Why does an agent need adaptive planning rather than a fixed plan?

### Expected Answer
Execution interacts with a changing environment: sources become unavailable, capabilities differ, constraints shift. A fixed plan becomes invalid under such changes. Adaptive planning lets strategy change when assumptions break, while staying bounded.

### What the Interviewer Is Testing
Motivation for adaptation.

### Common Weak Answer
“Because models are unpredictable.”

### Canonical Lesson
- ID: `AGT-05.02`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/02-Plan-Execution-Replanning-and-Adaptation.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q4 — Definition

### Question
Distinguish deviation, action failure, and plan invalidation.

### Expected Answer
A deviation is observed reality differing from expectation. Action failure is one operation not succeeding. Plan invalidation is the strategy no longer reliably achieving the goal. Deviations and failures often leave the plan valid; only invalidation justifies broader change.

### What the Interviewer Is Testing
Precision about when to change strategy.

### Common Weak Answer
“A failed step means the plan failed.”

### Canonical Lesson
- ID: `AGT-05.02`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/02-Plan-Execution-Replanning-and-Adaptation.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q5 — How

### Question
How do you decide between local adaptation and full replanning?

### Expected Answer
After an important observation ask what changed, whether it affects the strategy, and whether a limited modification preserves the broader approach. If so, adapt locally; if a required capability, dependency, constraint, or the goal itself changed, replan—from the latest validated state, preserving valid completed work.

### What the Interviewer Is Testing
Replanning decision model.

### Common Weak Answer
“Replan whenever something unexpected happens.”

### Canonical Lesson
- ID: `AGT-05.02`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/02-Plan-Execution-Replanning-and-Adaptation.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q6 — Scenario

### Question
A plan expected 100 records but received 98. What should the agent do?

### Expected Answer
Assess impact against the goal and constraints. If the shortfall is a harmless deviation within tolerance, continue and record it; if completeness matters, adapt locally (investigate the gap). Replan only if the strategy no longer holds.

### What the Interviewer Is Testing
Avoiding unnecessary replanning.

### Common Weak Answer
“Restart from the beginning.”

### Canonical Lesson
- ID: `AGT-05.02`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/02-Plan-Execution-Replanning-and-Adaptation.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q7 — Scenario

### Question
Four of five steps succeed, then the fifth becomes impossible. Restart?

### Expected Answer
Not by default. Preserve valid completed work, revalidate it only if the change could affect it, and replan the remaining path from the latest valid state. Check whether completed work is safe to preserve before assuming so.

### What the Interviewer Is Testing
Partial-success handling.

### Common Weak Answer
“Start over to be safe.”

### Canonical Lesson
- ID: `AGT-05.02`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/02-Plan-Execution-Replanning-and-Adaptation.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q8 — Definition

### Question
What is the difference between plan verification and critique?

### Expected Answer
Verification asks whether the plan satisfies known conditions for execution—goal alignment, dependencies, prerequisites, assumptions, constraints, completeness, consistency, feasibility. Critique asks whether it is a good strategy: efficiency, simplicity, robustness, alternatives, unnecessary complexity.

### What the Interviewer Is Testing
Two distinct assessment questions.

### Common Weak Answer
“They’re both just checking the plan.”

### Canonical Lesson
- ID: `AGT-05.03`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/03-Verification-Critique-and-Plan-Quality.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q9 — Why

### Question
Why can a verified, feasible plan still fail?

### Expected Answer
Feasibility says the plan can be carried out under assumed conditions; it does not prove the real environment will cooperate. Assumptions can be stale or change mid-execution, so reassess validity during execution.

### What the Interviewer Is Testing
Feasibility vs execution success.

### Common Weak Answer
“Then verification was done wrong.”

### Canonical Lesson
- ID: `AGT-05.03`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/03-Verification-Critique-and-Plan-Quality.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q10 — Boundary

### Question
Is plan verification the same as agent evaluation?

### Expected Answer
No. Verification checks one specific plan is sufficiently valid. Evaluation (AGT-10) measures agent performance across defined tests and evaluation sets. A verifier does not replace regression or trajectory evaluation.

### What the Interviewer Is Testing
AGT-05 ↔ AGT-10 boundary.

### Common Weak Answer
“Verifying plans is how we evaluate agents.”

### Canonical Lesson
- ID: `AGT-05.03`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/03-Verification-Critique-and-Plan-Quality.md`

### Difficulty
`senior`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q11 — Debugging

### Question
An agent regenerates a new plan after every minor deviation. What is wrong and how do you fix it?

### Expected Answer
The replanning threshold is too low or there is no impact assessment. Add explicit thresholds distinguishing harmless deviations from invalidation, prefer local adaptation, preserve completed work, bound adaptation, and log plan changes to measure stability.

### What the Interviewer Is Testing
Plan stability vs adaptability.

### Common Weak Answer
“Make the model more confident.”

### Canonical Lesson
- ID: `AGT-05.02`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/02-Plan-Execution-Replanning-and-Adaptation.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q12 — How

### Question
How do you decompose a complex agent goal into a usable plan, and what makes a decomposition too shallow or too deep?

### Expected Answer
Break the goal into subgoals and actions with explicit dependencies, prerequisites, and ordering constraints so execution has a feasible sequence. Represent assumptions and constraints, and choose a planning horizon that covers what must be decided now without pretending the full future is known. Too shallow leaves critical prerequisites and dependencies implicit; too deep over-specifies steps that should adapt at runtime. Planning decides strategy; the runtime loop (AGT-02) still executes step-by-step.

### What the Interviewer Is Testing
Task decomposition and planning foundations.

### Common Weak Answer
“Just list every micro-action the model might take.”

### Canonical Lesson
- ID: `AGT-05.01`
- Path: `docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/01-Task-Decomposition-and-Agent-Planning.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`
