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
An agent runtime is the harness that coordinates multi-step execution over time—advancing Decision → Action → Observation → Continuation under explicit control policies. A single LLM call produces model output; it does not provide an execution loop, observation packaging, continuation policy, or termination bounds. The mechanism of a runtime is controlled progression across steps with telemetry and stop rules, not “call the model again.” The boundary: planning quality is AGT-05 and tool mechanics are AGT-03; the runtime owns loop control. Misconception: equating repeated prompting with a production runtime. Decision cue: if you cannot point to how steps advance, how observations feed the next decision, and how the run stops, you have model calls—not a runtime.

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
Runtime answers what happens next in the execution loop—continue, stop, or take the next action under control policies. Planning (AGT-05) answers whether the approach to the goal should change—decomposition, replanning, or strategy shift. Separating them clarifies diagnosis: a bug may be control-flow/bounds (runtime) versus plan quality (planning). The trade-off of collapsing them is treating every next step as “replanning,” which hides missing termination, observation handling, or budget enforcement. Misconception: the planner *is* the runtime. Decision cue: when behavior fails, ask whether the loop advanced incorrectly or the intended approach was wrong—then fix the owning layer instead of rewriting prompts indiscriminately.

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
Decision chooses the next operation; Action performs it at an execution boundary; Observation makes the outcome available to subsequent control; Continuation decides whether and how to proceed to another step. Naming continuation separately forces an explicit stop/continue policy instead of implicit “keep generating.” The mechanism attaches validation, telemetry, and bounds at stage boundaries so failures are attributable. The trade-off of a flattened loop is cheaper code today and opaque control tomorrow. Misconception: listing the four words without control semantics. Decision cue: design each stage’s inputs/outputs and attach termination checks at continuation—never only after the model “feels done.”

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
Investigate the boundary between action result and observation construction first: result handling, validation/normalization, observation packaging, and whether execution conditions transitioned correctly—not only the external action itself. The mechanism of failure is often a successful side effect with a lost or empty observation for the next decision. Tool contract details may matter (AGT-03), but start at the runtime observation path before rewriting prompts. Misconception: “the model is dumb; re-prompt.” Decision cue: compare raw tool/result payloads to what was injected as observation; if they diverge, fix packaging and state transition before touching selection or planning logic.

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
Without explicit termination, a run can consume steps, time, and money indefinitely; loop on no-progress; or continue after useful completion. Relying on the model to “know when done” is not a production control. The mechanism is layered policy: success completion, cancellation, timeouts, budgets, step limits, and no-progress detection. The trade-off of soft, model-only stopping is occasional elegance and frequent runaway cost. Misconception: “users will cancel if it’s wrong.” Decision cue: define success and stop conditions before launching autonomy, and ensure the runtime can enforce them even when the model wants another step.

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
Explicit termination is when the runtime or policy decides the run should end—goal complete, stop rule matched, or controlled failure. Cancellation is an external or operator control request that stops the run. Timeout is wall-clock or time-budget expiry. All three stop execution, but they differ in trigger, often in cleanup semantics, and in how you observe and report them. The boundary with human stop authority may involve AGT-07, while recovery strategy is AGT-11; AGT-02 owns the stop mechanisms themselves. Misconception: using the three terms interchangeably. Decision cue: emit a distinct termination reason for each path so operators can tell policy success from user abort from deadline breach.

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
A step limit alone misses long-hanging external calls and wall-clock cost; a time budget alone misses cheap infinite micro-steps that burn tokens without much clock time. Prefer layered bounds that cover both combinatorial looping and latency/cost ceilings, plus no-progress detection. Choice depends on dominant risk: step limits for runaway decision loops; time budgets for hung tools and SLO ceilings; both in production. Misconception: “always use max_steps=20” as a universal fix. Decision cue: pick bounds from the failure mode you fear most, combine them, and verify that termination reasons distinguish which bound fired.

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
Often yes under a no-progress or repeated-cycle policy: successful actions that do not advance the task still waste budget and can loop forever. The mechanism is detecting sameness in observations, cycling tool calls, or missing new evidence required by continuation criteria—not waiting for hard step exhaustion. The trade-off of aggressive no-progress detection is premature stops on legitimately slow exploration; tune with evidence thresholds. Misconception: “if tools succeed, keep going.” Decision cue: if observations are effectively identical across steps and the goal is unchanged, terminate or escalate with a clear no-progress reason rather than trusting action-level success.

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
No. Bounds limit runaway execution—steps, time, cost, no-progress—but they do not by themselves prevent unsafe actions, contain prompt-injection consequences, or define recovery strategy. AGT-02 owns runtime stop/continue mechanisms and termination taxonomy; AGT-11 owns broader reliability and safety strategy. The trade-off of conflating them is false confidence: “we have max_steps, so we’re safe.” Misconception: step limits make agents safe. Decision cue: implement hard runtime bounds here, then hand off unsafe-action prevention, containment, and recovery design to AGT-11 without re-teaching that chapter inside the runtime discussion.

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
A loop without named stage boundaries makes diagnosis and policy hard: you cannot cleanly attach validation, telemetry, termination checks, or tool boundaries to a mush of “do stuff again.” Separating stages clarifies ownership—for example, tool execution details in AGT-03 versus continuation policy here—and makes “what failed” answerable. The trade-off is slightly more abstraction for much better operability. Misconception: agreeing that “loop” is sufficient without diagnosability. Decision cue: keep stage names if you need independent instrumentation or policy hooks; collapse only when the control path is trivial and still fully observable.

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
Inspect step IDs, decisions taken, actions invoked, observations returned, continuation reasons, and termination counters/detectors. Reconstruct whether the loop repeats because observations are identical, decisions ignore new evidence, or bounds are not firing. Tool idempotency may be an AGT-03 issue, but start with runtime evidence before changing prompts. Misconception: jumping straight to prompt edits with no traces. Decision cue: if traces show identical observations and a continue decision, fix no-progress policy or observation usefulness; if bounds never increment, fix instrumentation and enforcement first.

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
Enforce the time bound: stop accepting new steps, cancel/abort or mark the in-flight action per policy, emit a clear termination reason, and preserve enough telemetry to diagnose. Broader compensation and recovery strategy belongs to AGT-11; human stop authority may involve AGT-07—but the runtime must still surface and enforce the bound. The trade-off of “soft budgets” that wait for tools is occasional completion and frequent SLO breaches. Misconception: letting the tool finish because budgets are advisory. Decision cue: define in-flight abort semantics up front, and never silently continue after a time budget fires.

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
Prefer a simple loop when control flow is short, diagnosable, and policies fit step/continue/stop without many explicit states. Formal state machines help when many transitions, recovery paths, or modes must be explicit and reviewed. Overloading the runtime with planning, memory, protocols, and safety policy blurs ownership across AGT-04/05/08/11 and makes the harness untestable. Misconception: always building a complex state machine “for enterprise.” Decision cue: choose the minimal control representation that remains observable and policy-complete; push non-control concerns to their owning chapters.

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
