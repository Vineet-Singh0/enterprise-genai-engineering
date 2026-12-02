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
Planning decides what strategy should achieve a goal under constraints. Decomposition breaks the goal into subgoals and actions. A dependency is a relationship where one part relies on another (build before deploy); a prerequisite is a condition that must hold before an action proceeds (artifact exists). Constraints bound the plan’s feasible space. The misconception is that planning is merely “a list of steps” without structure. Decision cue: a usable plan names subgoals, ordering/dependency edges, prerequisites, and constraints—not only a narrative outline—so execution can detect when the strategy breaks.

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
Runtime continuation decides what happens next in execution—continue, stop, or take the next action under bounds. Planning decides whether the strategy remains right and revises it if not. A run can continue without any replanning, and a step limit is not a plan change. Collapsing the two hides whether you have a control-flow bug or a strategy bug. Misconception: “every next step is replanning.” Decision cue: if the approach is unchanged and you are only advancing or stopping, you are in AGT-02; if the approach itself must change, you are in AGT-05.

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
Execution interacts with a changing environment: sources become unavailable, capabilities differ, and constraints shift. A fixed plan becomes invalid when its assumptions break. Adaptive planning lets strategy change when observations invalidate the approach, while remaining bounded by policy and budgets. The trade-off of fixed plans is predictability versus brittleness; the trade-off of unbounded adaptation is thrashing. Misconception: “we adapt because models are unpredictable.” Decision cue: design adaptation triggers around environmental and constraint change—not model mood—and replan only when the strategy no longer holds.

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
A deviation is observed reality differing from expectation. Action failure is one operation not succeeding. Plan invalidation is the strategy no longer reliably achieving the goal. Deviations and failures often leave the plan valid—retry or local fix may suffice—while only invalidation justifies broader change. The misconception is “a failed step means the plan failed.” Decision cue: classify the observation before acting; escalate to replan only when dependencies, required capabilities, constraints, or the goal itself no longer support the current strategy.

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
After an important observation, ask what changed, whether it affects the strategy, and whether a limited modification preserves the broader approach. If so, adapt locally; if a required capability, dependency, constraint, or the goal itself changed, replan—from the latest validated state, preserving valid completed work. The trade-off of always replanning is instability and wasted progress. Misconception: replan whenever anything unexpected happens. Decision cue: prefer the smallest change that restores a valid path to the goal; escalate to full replan only when local patches cannot restore feasibility.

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
Assess impact against the goal and constraints before changing strategy. If the shortfall is a harmless deviation within tolerance, continue and record it; if completeness matters, adapt locally (investigate the gap or fetch the missing records). Replan only if the strategy no longer holds—for example if the source model of the problem was wrong. Misconception: restart from the beginning on any mismatch. Decision cue: write explicit tolerance and completeness rules into the plan so 98/100 is classified as deviation, local adaptation, or invalidation—not vibes.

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
Not by default. Preserve valid completed work, revalidate it only if the change could affect prior results, and replan the remaining path from the latest valid state. Check whether completed work is safe to preserve—side effects and dependencies may require compensation or selective redo. Misconception: “start over to be safe,” which destroys useful progress. Decision cue: inventory what remains valid under the new constraint; keep it, then replan only the invalidated suffix under explicit recovery rules (compensation may involve AGT-06/11).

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
Verification asks whether the plan satisfies known conditions for execution—goal alignment, dependencies, prerequisites, assumptions, constraints, completeness, consistency, and feasibility. Critique asks whether it is a *good* strategy: efficiency, simplicity, robustness, alternatives, and unnecessary complexity. A plan can be verified yet still be a poor strategy, or look elegant yet fail verification. Misconception: treating them as the same “check the plan” step. Decision cue: run verification as a gate before execution; use critique to improve quality when there is time—without confusing “feasible” with “optimal.”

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
Feasibility says the plan can be carried out under assumed conditions; it does not prove the real environment will cooperate. Assumptions can be stale or change mid-execution, so validity must be reassessed during execution. Verification reduces preventable structural errors; it is not a warranty of success. Separate what this chapter owns from adjacent concerns so the interview answer does not become a tour of the whole stack. Misconception: “then verification was done wrong.” Decision cue: treat verification as a pre-execution gate and pair it with runtime observation checks that can trigger local adaptation or replanning when assumptions break.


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
No. Verification checks that one specific plan is sufficiently valid to execute. Evaluation (AGT-10) measures agent performance across defined tests, trajectories, and evaluation sets. A verifier does not replace regression suites or behavioral evaluation. The chapters meet when plan quality affects outcomes, but ownership differs. Prefer a precise boundary over a broad slogan: the strong answer names when the idea applies and when it does not. Misconception: “verifying plans is how we evaluate agents.” Decision cue: use verification inside planning loops; use AGT-10 when asking whether the agent system meets quality bars across scenarios.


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
The replanning threshold is too low or there is no impact assessment separating harmless deviations from invalidation. Add explicit thresholds, prefer local adaptation, preserve completed work, bound adaptation frequency, and log plan changes to measure stability. The trade-off of over-adaptation is thrashing and lost progress; under-adaptation is stuck invalid strategies. In operational terms, treat the claim as a contract you can test: name the precondition, the observable effect, and the owning control surface. Misconception: “make the model more confident.” Decision cue: instrument plan-change rate; if most changes follow minor deviations, raise the invalidation bar and require an impact check before regenerating strategy.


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
Break the goal into subgoals and actions with explicit dependencies, prerequisites, and ordering constraints so execution has a feasible sequence. Represent assumptions and constraints, and choose a planning horizon that covers what must be decided now without pretending the full future is known. Too shallow leaves critical prerequisites and dependencies implicit; too deep over-specifies steps that should adapt at runtime. Planning decides strategy; the runtime loop (AGT-02) still executes step-by-step. Decision cue: decompose until prerequisites and dependencies are testable, then stop—leave adaptive detail to execution rather than freezing a brittle micro-script.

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
