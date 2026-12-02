---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-02.01
  - AGT-02.02
  - AGT-02.03
  - AGT-02.README
concepts_tested:
  - Runtime harness and execution loop
  - Decision action observation continuation
  - Termination policies and bounded autonomy
---

# Interview Set — Agent Runtime, Loops & Bounded Autonomy (AGT-02)

> **Mode:** test · Canonical teaching remains in AGT-02  
> Tools/planning/safety are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from AGT-02 lesson interview sections.
- **New IR framing** for termination and cross-chapter boundaries.

---

## Q1 — Definition

### Question
What is an agent runtime, and why is a single LLM call insufficient to define one?

### Expected Answer
An agent runtime is the harness that coordinates multi-step execution over time—advancing Decision → Action → Observation → Continuation under control policies. A single LLM call produces model output; it does not by itself provide an execution loop, termination bounds, or observation/continuation control.

### What the Interviewer Is Testing
Runtime vs model-call separation.

### Common Weak Answer
“The runtime is just calling the LLM repeatedly.”

### Canonical Lesson
- ID: `AGT-02.01`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why should runtime execution be separated conceptually from planning?

### Expected Answer
Runtime answers what happens next in the execution loop (continue, stop, take next action). Planning (AGT-05) answers whether the approach to the goal should change. Collapsing them hides whether a bug is control-flow/bounds vs plan quality.

### What the Interviewer Is Testing
AGT-02 ↔ AGT-05 boundary.

### Common Weak Answer
“Every next step is replanning.”

### Canonical Lesson
- ID: `AGT-02.01` / `AGT-02.README`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
Explain the Decision → Action → Observation → Continuation cycle and why continuation is its own concept.

### Expected Answer
Decision chooses the next operation; Action performs it at an execution boundary; Observation makes the outcome available to subsequent control; Continuation decides whether/how to proceed to another step. Treating continuation separately forces explicit stop/continue policy instead of implicit “keep generating.”

### What the Interviewer Is Testing
Cycle mechanics and control clarity.

### Common Weak Answer
Listing the four words without control semantics.

### Canonical Lesson
- ID: `AGT-02.02`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/02-Agent-Decision-Action-Observation-and-Continuation.md`

### Difficulty
`junior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q4 — Debugging

### Question
An action succeeds, but the next step receives no useful information. Where do you investigate first?

### Expected Answer
Inspect the boundary between action result and observation construction: result handling, validation/normalization, observation packaging, and whether execution conditions transitioned correctly—not only the external action itself. Tool contract details may matter (AGT-03) but start at the runtime observation path.

### What the Interviewer Is Testing
Result→observation diagnosis.

### Common Weak Answer
“The model is dumb; re-prompt.”

### Canonical Lesson
- ID: `AGT-02.02`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/02-Agent-Decision-Action-Observation-and-Continuation.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q5 — Why

### Question
What happens if an agent has no explicit termination policy?

### Expected Answer
It can run without bounds: consume steps/time/money, loop on no-progress, or continue after useful completion. Relying on the model to “know when done” is not a production control. Runtime needs success completion, cancellation, timeouts, budgets, step limits, and no-progress detection as layered policies.

### What the Interviewer Is Testing
Necessity of bounded autonomy controls.

### Common Weak Answer
“Users will cancel if it’s wrong.”

### Canonical Lesson
- ID: `AGT-02.03`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q6 — Definition

### Question
Distinguish explicit termination, cancellation, and timeout.

### Expected Answer
Explicit termination: runtime/policy decides the run should end (e.g., goal complete or stop rule). Cancellation: an external/control request stops the run. Timeout: wall-clock/time budget expired. All stop execution but differ in trigger and often in cleanup/observability semantics.

### What the Interviewer Is Testing
Termination taxonomy precision.

### Common Weak Answer
Using the three terms interchangeably.

### Canonical Lesson
- ID: `AGT-02.03`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q7 — Trade-off

### Question
Why is a maximum step count alone insufficient as a bound, and how would you choose between a step limit and a time budget?

### Expected Answer
Step limits miss long-hanging external calls and wall-clock cost; time budgets miss cheap infinite micro-steps. Prefer layered bounds. Choice depends on dominant risk: combinatorial looping vs latency/cost ceilings. Neither replaces no-progress detection.

### What the Interviewer Is Testing
Layered bound design.

### Common Weak Answer
“Always use max_steps=20.”

### Canonical Lesson
- ID: `AGT-02.03`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q8 — Scenario

### Question
An agent repeatedly searches the same source; each search “succeeds.” Should the runtime terminate it?

### Expected Answer
Possibly yes under no-progress / repeated-cycle policy: successful actions that do not advance the task still waste budget. Inspect observations for sameness, cycle detectors, and whether continuation criteria require new evidence. Do not wait only for hard step exhaustion.

### What the Interviewer Is Testing
No-progress vs naive success.

### Common Weak Answer
“If tools succeed, keep going.”

### Canonical Lesson
- ID: `AGT-02.03`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q9 — Failure Analysis

### Question
Does bounded autonomy guarantee safe behavior? What belongs in AGT-02 vs AGT-11?

### Expected Answer
No. Bounds limit runaway execution; they do not by themselves prevent unsafe actions, prompt-injection consequences, or define recovery/containment. AGT-02 owns runtime stop/continue mechanisms; AGT-11 owns broader reliability/safety strategy. Reference AGT-11—do not re-teach it.

### What the Interviewer Is Testing
Autonomy bounds ≠ safety completeness.

### Common Weak Answer
“Step limits make agents safe.”

### Canonical Lesson
- ID: `AGT-02.03` / `AGT-02.README`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q10 — Architecture

### Question
An engineer says the runtime loop is enough and we don’t need Decision/Action/Observation/Continuation as separate concepts. How do you respond?

### Expected Answer
A loop without named stage boundaries makes diagnosis and policy hard: you cannot cleanly attach validation, telemetry, termination checks, or tool boundaries. Separating stages clarifies ownership (e.g., tool execution details in AGT-03) and makes “what failed” answerable.

### What the Interviewer Is Testing
Why abstractions earn their keep.

### Common Weak Answer
Agreeing that “loop” is sufficient without diagnosability.

### Canonical Lesson
- ID: `AGT-02.02`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/02-Agent-Decision-Action-Observation-and-Continuation.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q11 — Debugging

### Question
An agent appears to execute the same operation repeatedly. What runtime information do you inspect first?

### Expected Answer
Step IDs, decisions taken, actions invoked, observations returned, continuation reasons, and termination counters/detectors. Reconstruct whether the loop is repeating because observations are identical, decisions ignore new evidence, or bounds aren’t firing. Tool idempotency issues may be AGT-03; start with runtime evidence.

### What the Interviewer Is Testing
Observability-first reconstruction.

### Common Weak Answer
Jumping straight to prompt changes with no traces.

### Canonical Lesson
- ID: `AGT-02.01`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q12 — Scenario

### Question
An agent exceeds its time budget while an external action is still running. What should happen at the runtime layer?

### Expected Answer
Enforce the time bound: stop accepting new steps, cancel/abort or mark the in-flight action per policy, emit a clear termination reason, and preserve enough telemetry to diagnose. Broader compensation/recovery strategy is AGT-11; human stop authority may involve AGT-07—runtime must still surface the bound.

### What the Interviewer Is Testing
Bound enforcement with in-flight work.

### Common Weak Answer
“Let the tool finish; budgets are soft.”

### Canonical Lesson
- ID: `AGT-02.03`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q13 — Trade-off

### Question
When would you choose a simple execution loop instead of a formal state machine, and what is the risk of putting too much responsibility into the runtime?

### Expected Answer
Prefer a simple loop when the control flow is short, diagnosable, and policies fit step/continue/stop. Formal state machines help when many explicit states/transitions are required. Overloading the runtime with planning, memory, protocols, and safety policy blurs ownership (AGT-04/05/08/11) and makes the harness untestable.

### What the Interviewer Is Testing
Minimal viable control vs kitchen-sink runtime.

### Common Weak Answer
Always building a complex state machine “for enterprise.”

### Canonical Lesson
- ID: `AGT-02.01`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`
