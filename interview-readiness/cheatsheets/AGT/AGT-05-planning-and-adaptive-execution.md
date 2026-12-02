---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-05.01
  - AGT-05.02
  - AGT-05.03
  - AGT-05.README
concepts_recalled:
  - Task decomposition and agent planning
  - Plan execution, replanning, and adaptation
  - Verification, critique, and plan quality
---

# Cheatsheet — AGT-05 Planning & Adaptive Execution

> **Mode:** compress · Does **not** own runtime continuation/termination (AGT-02), tool execution (AGT-03), workflow orchestration (AGT-06), or agent evaluation (AGT-10)

## Chapter

`AGT-05` — Planning & Adaptive Execution

## Core Definition

- **Planning:** deciding *what strategy should achieve the goal*—goal → subgoals → actions, with dependencies, prerequisites, and constraints.
- **Adaptive planning:** strategy changes when new information invalidates assumptions.
- **Verification:** does the plan satisfy known conditions for execution?
- **Critique:** is it a good strategy, or can it be improved?

## Mental Model / Execution Flow

```text
Goal → decompose → candidate plan → verify → critique → accept/revise
  → execute → observe → compare expected vs actual
  → strategy still valid? yes → continue
                          no → local adaptation, else replan from latest valid state
```

Three questions after an important observation: *What changed? Does it affect the strategy? Adapt locally or replan?*

**Boundary:** AGT-05 asks *is this still the right plan?* AGT-02 asks *what happens next in execution (continue/stop)?* Continuation is not replanning.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Planning vs runtime continuation | Strategy revision ≠ loop control (AGT-02) |
| Deviation vs plan invalidation | Differences from expectation are not all fatal |
| Action failure vs plan failure | One failed step may leave the strategy valid |
| Local adaptation vs full replanning | Preserve valid work when possible |
| Feasibility vs execution success | A feasible plan can still fail in reality |
| Verification vs critique | Conditions met vs quality improved |
| Plan verification vs agent evaluation | Single plan check (AGT-05) vs measured performance (AGT-10) |
| Planning vs workflow | “What to do” vs “how execution is structured” (AGT-06) |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Static plan | Predictability | Stale under change |
| Frequent replanning | Responsiveness | Instability, cost, drift |
| Heavy verification | Catches flaws early | Latency; over-planning |
| Detailed plan | Clarity | Brittleness |
| Shortest plan | Efficiency | Fragility, poor recoverability |

## Failure Modes

- Replanning after every minor deviation (plan instability)
- Following a plan after a critical dependency disappears
- Restarting completed work after each failure
- Plans that look complete but ignore prerequisites or constraints
- Over-planning vs under-planning
- Unlogged plan changes → undiagnosable behavior
- Unbounded adaptation loops

## Interview Traps

- “A plan should never change” / “Every failure needs replanning”
- “Replanning means starting over”
- “Verification guarantees success”
- Conflating planning with the runtime loop or evaluation

## High-Value Interview Questions

1. How do deviation, local adaptation, and replanning differ?
2. Why preserve completed work when replanning?
3. How do verification and critique differ?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Decomposition / planning | [`docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/01-Task-Decomposition-and-Agent-Planning.md`](../../../docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/01-Task-Decomposition-and-Agent-Planning.md) | Compressed |
| Replanning / adaptation | [`docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/02-Plan-Execution-Replanning-and-Adaptation.md`](../../../docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/02-Plan-Execution-Replanning-and-Adaptation.md) | Compressed |
| Verification / quality | [`docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/03-Verification-Critique-and-Plan-Quality.md`](../../../docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/03-Verification-Critique-and-Plan-Quality.md) | Compressed |
| Boundaries | [`docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/Readme.md`](../../../docs/05-AGT/AGT-05-Planning-and-Adaptive-Execution/Readme.md) | Boundaries |

## Notes

- Runtime → AGT-02. Tools → AGT-03. Memory → AGT-04. Workflows → AGT-06. Approvals → AGT-07. Eval → AGT-10. Safety → AGT-11.
