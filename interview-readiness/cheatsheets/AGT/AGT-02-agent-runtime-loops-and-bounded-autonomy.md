---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-02.01
  - AGT-02.02
  - AGT-02.03
  - AGT-02.README
concepts_recalled:
  - Runtime harness and execution loop
  - Decision action observation continuation
  - Termination policies and bounded autonomy
---

# Cheatsheet — AGT-02 Runtime, Loops & Bounded Autonomy

> **Mode:** compress · Does **not** own tools (AGT-03), planning (AGT-05), or safety strategy (AGT-11)

## Chapter

`AGT-02` — Agent Runtime, Loops & Bounded Autonomy

## Core Definition

- **Runtime harness:** coordinates execution over time—start, step, observe, continue/stop—with visible control flow.
- **Execution loop:** repeats work until a termination condition fires.
- **Cycle:** Decision → Action → Observation → Continuation → next step.
- **Bounded autonomy:** multi-step action only inside explicit runtime bounds (steps, time, budgets, cancellation, no-progress rules)—not “the model will stop.”

## Mental Model / Execution Flow

```text
Harness starts run
  → decide next action
  → execute action (boundary; tools owned by AGT-03)
  → observe result
  → continuation decision
  → stop if success / cancel / timeout / budget / no-progress / failure policy
```

**Boundary:** AGT-02 asks *what happens next in execution?* AGT-05 asks *is this still the right plan?*

## Key Distinctions

| Keep separate | Why |
|---|---|
| Runtime vs LLM call | One model call ≠ agent runtime |
| Decision vs action | Deciding ≠ performing external work |
| Observation vs raw result | Runtime may validate/normalize before next step |
| Continuation vs replanning | Next-step control ≠ plan revision (AGT-05) |
| Termination vs recovery/safety | Stop mechanisms ≠ AGT-11 recovery/containment strategy |
| Action at runtime vs tool engineering | Invoke/observe at loop level; contracts live in AGT-03 |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Simple loop | Debuggable control | May need richer state machines later |
| Strict step/time budgets | Hard stop on runaway | May cut off useful near-complete work |
| Layered bounds (steps + time + no-progress) | Defense in depth | More policy design/telemetry |
| Exposing raw results as observations | Fidelity | Inconsistent downstream inputs |

## Failure Modes

- No explicit termination → runaway cost/loops
- Step limit only → ignores wall-clock / stuck external calls
- No-progress / repeated-cycle undetected
- Action succeeds but observation empty → broken result→observation boundary
- Invisible termination reasons → undiagnosable stops

## Interview Traps

- “The model knows when it’s done”
- Equating more steps with more planning
- Claiming bounded autonomy guarantees safe behavior (safety → AGT-11)

## High-Value Interview Questions

1. What happens with no termination policy?
2. How do cancellation, timeout, and budget exhaustion differ?
3. How do you separate runtime continuation from replanning?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Harness / loop | [`docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md) | Compressed |
| Decision → continuation | [`docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/02-Agent-Decision-Action-Observation-and-Continuation.md`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/02-Agent-Decision-Action-Observation-and-Continuation.md) | Compressed |
| Termination / bounds | [`docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md) | Compressed |
| Boundaries | [`docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/Readme.md`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/Readme.md) | Boundaries |

## Notes

- Tools → AGT-03. Memory → AGT-04. Planning → AGT-05. Workflows → AGT-06. Approvals → AGT-07. Protocols → AGT-08. Eval → AGT-10. Safety → AGT-11.
