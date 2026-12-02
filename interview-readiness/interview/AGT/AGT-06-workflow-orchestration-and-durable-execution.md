---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-06.01
  - AGT-06.02
  - AGT-06.03
  - AGT-06.README
concepts_tested:
  - Workflow patterns, branches, loops, and parallelism
  - State transitions, checkpoints, and durable execution
  - Async long-running execution, continuity, and compensation
---

# Interview Set — Workflow Orchestration & Durable Execution (AGT-06)

> **Mode:** test · Canonical teaching remains in AGT-06  
> The agent runtime loop (AGT-02), tool contracts (AGT-03), and approvals (AGT-07) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from AGT-06 lesson interview sections.
- **New IR framing** for durable-workflow vs runtime-loop boundary questions.

---

## Q1 — Definition

### Question
What is a workflow in agent engineering, and what are its basic structural patterns?

### Expected Answer
A workflow is a structured execution graph of steps and their relationships. Core patterns: sequence (ordered), branch (path selection), loop (repeat while a condition permits), and parallelism (independent work concurrently, via fan-out/fan-in with synchronization).

### What the Interviewer Is Testing
Structural vocabulary.

### Common Weak Answer
“A list of steps that run in order.”

### Canonical Lesson
- ID: `AGT-06.01`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/01-Workflow-Patterns-Branches-Loops-and-Parallelism.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Boundary

### Question
How does a durable workflow differ from the agent runtime loop (AGT-02)?

### Expected Answer
The runtime loop is the agent’s decision/action/observation/continuation control with termination bounds. A workflow is an explicitly structured orchestration with persisted state that survives failure and can wait over time. A workflow can contain an agent loop, and a loop’s step cap is not durability.

### What the Interviewer Is Testing
AGT-06 ↔ AGT-02 boundary.

### Common Weak Answer
“A workflow is just the loop with more steps.”

### Canonical Lesson
- ID: `AGT-06.02` / `AGT-06.README`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/02-State-Transitions-Checkpoints-and-Durable-Execution.md`

### Difficulty
`mid`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q3 — Why

### Question
Why is parallelism described as a consequence of dependency structure?

### Expected Answer
Only steps with no dependency between them can safely run concurrently. Dependencies determine what must complete first and what fan-in must wait for. Parallelizing dependent work breaks correctness; wanting speed does not create independence.

### What the Interviewer Is Testing
Dependency-driven design.

### Common Weak Answer
“Run everything in parallel to be faster.”

### Canonical Lesson
- ID: `AGT-06.01`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/01-Workflow-Patterns-Branches-Loops-and-Parallelism.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q4 — How

### Question
Explain state transitions, execution history, and checkpoints, and how they enable recovery.

### Expected Answer
A state transition moves workflow state from current to next based on an event or step result. Execution history records what happened, when, and in what order. A checkpoint persists progress as a recovery point. On failure, restore the checkpoint, determine completed work, identify remaining work, and continue safely.

### What the Interviewer Is Testing
Recovery mechanics.

### Common Weak Answer
“Save everything to a database.”

### Canonical Lesson
- ID: `AGT-06.02`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/02-State-Transitions-Checkpoints-and-Durable-Execution.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q5 — Misconception

### Question
Does checkpointing guarantee exactly-once external side effects?

### Expected Answer
No. A checkpoint persists workflow progress, not control over external systems. After a crash an operation may or may not have taken effect, so replay or retry can duplicate it. Safe recovery needs idempotent operations or reconciliation; contract details live in AGT-03.

### What the Interviewer Is Testing
Durability vs side-effect semantics.

### Common Weak Answer
“Yes, resuming from the checkpoint avoids duplicates.”

### Canonical Lesson
- ID: `AGT-06.02`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/02-State-Transitions-Checkpoints-and-Durable-Execution.md`

### Difficulty
`senior`

### Tags
- type: `misconception`
- origin: `adapted-curriculum`

---

## Q6 — Scenario

### Question
An external operation succeeded, then the worker crashed before persisting the result. How should recovery treat it?

### Expected Answer
The outcome is ambiguous—recovery must not blindly assume success or failure. Determine actual status via idempotency keys, a status query, or reconciliation before continuing. Retrying a non-idempotent operation blindly risks duplicates.

### What the Interviewer Is Testing
Ambiguous-completion handling.

### Common Weak Answer
“Retry it; if it already happened, no harm.”

### Canonical Lesson
- ID: `AGT-06.02`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/02-State-Transitions-Checkpoints-and-Durable-Execution.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q7 — Definition

### Question
Distinguish replay as history reconstruction from replay as re-execution.

### Expected Answer
Reconstructing state from persisted history re-derives where the workflow is without re-performing external work. Re-executing steps runs them again and may repeat side effects. The execution model determines which applies, so the side-effect implications must be understood.

### What the Interviewer Is Testing
Replay semantics.

### Common Weak Answer
“Replay just reruns the workflow.”

### Canonical Lesson
- ID: `AGT-06.02`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/02-State-Transitions-Checkpoints-and-Durable-Execution.md`

### Difficulty
`senior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q8 — How

### Question
How does a long-running workflow wait for an external event or timer and resume?

### Expected Answer
It persists state and enters a waiting state; no worker needs to hold it. When the event arrives (validated) or the timer fires, the workflow restores state and resumes. A waiting workflow is alive, not completed.

### What the Interviewer Is Testing
Async continuity.

### Common Weak Answer
“Keep the process running and poll.”

### Canonical Lesson
- ID: `AGT-06.03`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/03-Async-Long-Running-Execution-Continuity-and-Compensation.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q9 — Definition

### Question
Distinguish cancellation, rollback, and compensation.

### Expected Answer
Cancellation stops further execution and does not undo completed effects. Rollback restores transactional state. Compensation performs new, offsetting business actions. Cancellation may trigger compensation by policy, but neither implies the other.

### What the Interviewer Is Testing
Recovery taxonomy.

### Common Weak Answer
“Cancel just undoes everything.”

### Canonical Lesson
- ID: `AGT-06.03`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/03-Async-Long-Running-Execution-Continuity-and-Compensation.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q10 — Scenario

### Question
Step C of an A → B → C workflow fails after A and B committed external effects. What do you do?

### Expected Answer
**AGT-11** decides the recovery *strategy* (retry vs compensate vs contain / stop) for the failure class. **AGT-06** executes the chosen strategy mechanically: if compensation is selected, run compensation in reverse order (compensate B, then A); if retry is selected, retry C under durable workflow rules. Record execution history, handle compensation failures, and accept that some effects may not be fully reversible. Do not invent safety policy inside the orchestrator answer.

### What the Interviewer Is Testing
Compensation execution vs AGT-11 recovery-strategy ownership.

### Common Weak Answer
“Roll back the database.” / Treating workflow mechanics as the full safety strategy.

### Canonical Lesson
- ID: `AGT-06.03`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/03-Async-Long-Running-Execution-Continuity-and-Compensation.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q11 — Boundary

### Question
Is workflow state the same as agent memory?

### Expected Answer
No. Workflow state answers where execution is and what remains; memory is information retained for future use. State may be persisted for durability without becoming memory; memory lifecycle is AGT-04.

### What the Interviewer Is Testing
State vs memory boundary.

### Common Weak Answer
“Both are stored data, so same thing.”

### Canonical Lesson
- ID: `AGT-06.02`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/02-State-Transitions-Checkpoints-and-Durable-Execution.md`

### Difficulty
`mid`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q12 — Trade-off

### Question
When would you choose a durable workflow over a simple in-process agent loop?

### Expected Answer
When execution must outlive a process, wait on events or timers, survive restarts, or coordinate steps with known structure. A short, in-process task may not justify the persistence and operational cost. Choose by interruption tolerance and duration, not fashion.

### What the Interviewer Is Testing
Durability trade-off judgment.

### Common Weak Answer
“Always use durable execution for enterprise.”

### Canonical Lesson
- ID: `AGT-06.03`
- Path: `docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/03-Async-Long-Running-Execution-Continuity-and-Compensation.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `new-ir`
