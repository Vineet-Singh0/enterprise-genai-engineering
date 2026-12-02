---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-02.01
  - AGT-02.02
  - AGT-02.03
  - AGT-03.01
  - AGT-03.02
  - AGT-03.03
concepts_recalled:
  - Agent runtime loop
  - Bounded autonomy
  - Tool contracts
  - Tool invocation and failures
---

# Cheatsheet — AGT-02/03 Runtime Loop & Tool Execution

> **Mode:** compress · Does **not** own concepts · Canonical teaching stays in `docs/05-AGT/`

## Chapter

`AGT-02` — Agent Runtime, Loops & Bounded Autonomy  
`AGT-03` — Tools & Action Execution

## Core Definition

- **Runtime loop:** repeatedly coordinate Decision → Action → Observation → Continuation under explicit stop conditions.
- **Bounded autonomy:** the agent may act only within step/time/resource/termination policies—not unbounded “keep going.”
- **Tool:** an external capability behind a contract (inputs, outputs, errors, side effects).
- **Action boundary:** reasoning proposes an action; execution happens outside the model and returns a structured result.

## Mental Model

```text
Runtime harness
  → decide next action
  → validate/select tool
  → invoke (side effects possible)
  → observe result / error
  → continue OR terminate (success, cancel, timeout, budget, no-progress)
```

## Key Distinctions

| Concept | Owner | Not the same as |
|---|---|---|
| Runtime loop / termination | AGT-02 | Planning (AGT-05), durable workflows (AGT-06) |
| Tool contracts / invocation | AGT-03 | MCP/A2A protocols (AGT-08) |
| Agent evaluation methodology | AGT-10 | Runtime controls themselves |
| Model token generation | LLM | Tool execution |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| More autonomy / higher step budget | Completes harder tasks | Runaway cost, loops, side effects |
| Strict schemas + validation | Predictable execution | Brittle calls; more validation failures |
| Retries at tool boundary | Transient resilience | Amplifies non-idempotent side effects |
| Broad tool access | Capability | Larger blast radius |

## Failure Modes

- No-progress loops (same action/result cycling)
- Missing termination policy (never stops)
- Malformed tool arguments
- Treating tool errors as model “hallucinations”
- Ignoring side effects / idempotency

## Interview Traps

- “The LLM is the agent” (collapses runtime + tools + model)
- “Just give it more tools” without contracts/budgets
- Mixing protocol interoperability (MCP) with local tool execution ownership

## High-Value Interview Questions

1. What must a runtime decide after every observation?
2. When is a retry at the tool boundary unsafe?
3. How do runtime budgets differ from workflow checkpoints?

## Canonical Lessons

| Concept | Canonical Lesson | How this sheet uses it |
|---|---|---|
| Runtime harness & loop | [`docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md) | Loop definition |
| Decision/action/observation | [`docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/02-Agent-Decision-Action-Observation-and-Continuation.md`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/02-Agent-Decision-Action-Observation-and-Continuation.md) | Cycle model |
| Termination & bounds | [`docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md) | Stop conditions |
| Tool contracts | [`docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md) | Contract basics |
| Selection & execution | [`docs/05-AGT/AGT-03-Tools-and-Action-Execution/02-Tool-Selection-Routing-and-Execution.md`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/02-Tool-Selection-Routing-and-Execution.md) | Invoke path |
| Failures / side effects | [`docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md) | Failure modes |

## Notes / Nuance Pointers

- For MCP vs A2A boundaries → AGT-08 (do not expand here).
- For measuring behavior → AGT-10 (evaluation owns methodology).
