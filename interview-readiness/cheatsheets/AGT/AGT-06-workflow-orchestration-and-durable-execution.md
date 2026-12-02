---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-06.01
  - AGT-06.02
  - AGT-06.03
  - AGT-06.README
concepts_recalled:
  - Workflow patterns, branches, loops, and parallelism
  - State transitions, checkpoints, and durable execution
  - Async long-running execution, continuity, and compensation
---

# Cheatsheet — AGT-06 Workflow Orchestration & Durable Execution

> **Mode:** compress · Does **not** own the agent runtime loop (AGT-02), planning (AGT-05), tool idempotency contracts (AGT-03), or approval design (AGT-07)

## Chapter

`AGT-06` — Workflow Orchestration & Durable Execution

## Core Definition

- **Workflow:** structured execution graph of steps and relationships (sequence, branch, loop, parallel).
- **Workflow state:** where execution is, what completed, what remains.
- **Checkpoint:** persisted progress usable as a recovery point.
- **Durable execution:** progress survives process/worker failure and restart.
- **Compensation:** new actions that offset business effects of completed work.

## Mental Model / Execution Flow

```text
Start → step → persist state/checkpoint → (wait: event or timer) → resume → … → complete
Failure → restore checkpoint → determine completed work → identify remaining → continue safely
Step C fails → compensate B → compensate A
```

A workflow can stay logically alive with no worker actively running it.

**Boundary:** AGT-06 owns durable, structured orchestration over time. AGT-02 owns the agent’s decide-act-observe loop and its termination bounds. Planning says *what to do*; workflow says *how execution is structured*.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Workflow vs runtime loop | Orchestration graph/durability ≠ per-step agent control (AGT-02) |
| Planning vs workflow | Strategy vs execution structure (AGT-05) |
| Waiting vs completed | Paused workflow is still alive |
| Checkpoint vs exactly-once side effects | Persisted state does not prevent duplicate external effects |
| Replay (history reconstruction) vs re-execution | Different side-effect implications |
| Cancellation vs rollback vs compensation | Stop ≠ restore ≠ offsetting action |
| Workflow state vs memory | Execution position vs retained information (AGT-04) |
| Parallelism vs speed goal | Follows dependency structure |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Frequent checkpoints | Less lost work | Persistence cost, state bloat |
| Parallel fan-out | Lower latency | Synchronization and partial-failure complexity |
| Durable async execution | Survives interruptions | Operational and versioning complexity |
| Compensation | Business-level recovery | Not always possible; may not equal rollback |

## Failure Modes

- Ambiguous completion: operation succeeded, worker crashed, result not persisted → unknown state
- Replay/retry duplicating non-idempotent side effects
- Fan-in waiting forever on a missing branch
- Resume with stale state or unvalidated external event
- Cancellation assumed to undo effects
- Compensation order or partial-compensation failures

## Interview Traps

- “Checkpointing gives exactly-once”
- “Cancel = rollback”
- “Parallelize everything for speed”
- Describing the agent loop instead of workflow durability

## High-Value Interview Questions

1. Why does a checkpoint not guarantee exactly-once side effects?
2. How do cancellation, rollback, and compensation differ?
3. How do you recover from ambiguous completion?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Patterns | [`docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/01-Workflow-Patterns-Branches-Loops-and-Parallelism.md`](../../../docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/01-Workflow-Patterns-Branches-Loops-and-Parallelism.md) | Compressed |
| State / durability | [`docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/02-State-Transitions-Checkpoints-and-Durable-Execution.md`](../../../docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/02-State-Transitions-Checkpoints-and-Durable-Execution.md) | Compressed |
| Async / compensation | [`docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/03-Async-Long-Running-Execution-Continuity-and-Compensation.md`](../../../docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/03-Async-Long-Running-Execution-Continuity-and-Compensation.md) | Compressed |
| Boundaries | [`docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/Readme.md`](../../../docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/Readme.md) | Boundaries |

## Notes

- Runtime loop → AGT-02. Tool side-effect contracts → AGT-03. Memory → AGT-04. Planning → AGT-05. Approvals → AGT-07. Multi-agent → AGT-09. Safety → AGT-11.
