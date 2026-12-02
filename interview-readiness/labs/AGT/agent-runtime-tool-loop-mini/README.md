---
artifact_type: lab
mode: apply
lab_id: LAB-03
type: build
domains: [AGT, LLM, ENG]
canonical_lessons:
  primary: [AGT-02.01, AGT-02.02, AGT-02.03, AGT-03.01, AGT-03.02, AGT-03.03]
  supporting: [AGT-01.01, ENG-08.01, LLM-05.06]
  reference_only: [AGT-11.01, PROD-06.README]
concepts_applied:
  - Bounded runtime loop
  - Decision / action / observation / continuation
  - Tool registry contracts
  - Unknown-tool and tool-failure handling
  - No-progress and step-budget termination
  - Minimal runtime state propagation
difficulty: intermediate
estimated_time: 2-4 hours
execution_modes: [mock]
project_story_candidate: true
---

# LAB-03 — Agent Runtime and Tool Loop

> **Mode:** apply · Does **not** own AGT concepts · Canonical teaching remains in `docs/`  
> **Runtime:** framework-free · deterministic rule policy · no LLM API

## Goal

Build a minimal agent runtime that makes this loop observable:

```text
Goal → Decision → Action/Tool Call → Observation → State Update → Continue/Terminate
```

Prove you can bound autonomy with budgets, no-progress detection, and explicit tool-boundary failures.

## Concepts Applied

- Bounded decide → act → observe → continue/terminate loop
- Tool registry contracts and typed tool errors
- Step budget, no-progress, unknown-tool, and tool-failure termination
- Minimal runtime state propagation across steps

## Learning Objectives

Exercise runtime controls without frameworks or LLM APIs: decision/action/observation traces, tool contracts, and explicit termination reasons.

## Engineering Problem / Scenario

You need an in-process runtime that can select tools, invoke them under contracts, record observations, and stop safely—without a framework and without calling a model API.

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| AGT | primary — runtime loop + tool execution boundary |
| ENG | supporting — Python modules/tests |
| LLM | supporting map entry — tool-call *request* concepts are adjacent; this lab’s decision policy is **not** an LLM |

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Runtime harness / loop | [`AGT-02.01`](../../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md) | primary — `AgentRuntime.run` |
| Decision/action/observation | [`AGT-02.02`](../../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/02-Agent-Decision-Action-Observation-and-Continuation.md) | primary — decide → observe → continue |
| Termination / budgets | [`AGT-02.03`](../../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md) | primary — `max_steps`, no-progress |
| Tool contracts | [`AGT-03.01`](../../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md) | primary — `ToolSpec` |
| Invocation | [`AGT-03.02`](../../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/02-Tool-Selection-Routing-and-Execution.md) | primary — registry invoke |
| Failures / side effects | [`AGT-03.03`](../../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md) | primary — error classes + `side_effecting` |
| Safety / excessive agency | AGT-11.01 | reference_only — not an AGT-11 lab |

## Prerequisites

- AGT-02 and AGT-03 chapter READMEs (minimum)
- Python ≥ 3.10; prefer `uv`

## Difficulty

`intermediate`

## Estimated Time

`2–4 hours`

## Architecture / Mental Model

```text
goal
  → decide()   # deterministic teaching policy — NOT an LLM
  → registry.invoke(tool, args)
  → observation + RuntimeState update
  → continue | terminate (success | unknown_tool | tool_failure | no_progress | budget)
```

### Decision policy label

`decide()` is a **teaching substitute** for model-driven tool selection. It is deterministic and local. It is **not** equivalent to an LLM agent.

## Project Structure

```text
agent-runtime-tool-loop-mini/
├── README.md
├── requirements.txt
├── run_tests.py
└── src/
    ├── tools.py
    ├── registry.py
    ├── decide.py
    ├── runtime.py
    └── __main__.py
```

## Environment / Dependencies

- **Required:** Python stdlib only
- **Optional:** pytest (see `requirements.txt`)
- No LangGraph / LangChain / paid API

## Implementation Steps

1. Read `tools.py` — contracts (`required_args`, `side_effecting`), including `boom` failure tool.
2. Read `registry.py` — unknown / validation / execution errors.
3. Read `runtime.py` — bounded loop, state, no-progress, budgets.
4. Run `--demo all`; compare statuses and termination reasons.
5. Optional: gate `side_effecting` tools (AGT-07 pointer only — not implemented here).

## How to Run

```bash
cd interview-readiness/labs/AGT/agent-runtime-tool-loop-mini
uv run --python 3.12 python -m src --demo all
uv run --python 3.12 python run_tests.py
```

## Expected Behavior

Lab-scale measurement, not a production benchmark. Re-run locally to refresh.

| Demo | Expected status |
|---|---|
| success (`add 2 and 3`) | `completed` with `sum=5.0` |
| unknown | `terminated_unknown_tool` |
| tool_failure | `terminated_tool_failure` |
| loop | `terminated_no_progress` |

Trace shape (compact):

```text
STEP 1
  decision → ...
  action   → tool(...)
  observation → {...}
STEP 2
  termination → ...
```

## Tests

```bash
uv run --python 3.12 python run_tests.py
```

Covers: successful completion, unknown tool, tool failure, no-progress, step budget, state propagation.

## Failure Modes

| Scenario | What you should see |
|---|---|
| A success | tool ok → finish `add_done` |
| B unknown tool | `unknown_tool` → `stop_on_unknown_tool` |
| C no progress | repeated failing lookup → `no_progress` |
| D tool failure | `boom` execution_error → `stop_on_tool_failure` |

## Engineering Trade-offs

- Rule policy vs LLM decision: reproducible teaching vs realistic selection
- In-process registry vs protocol-exposed capabilities (see **LAB-04** / AGT-08)
- Fail-fast on tool errors vs retry policies (retry is out of scope; AGT-11 is reference_only)

## Production Perspective

Production runtimes add durable state, approvals, authz, telemetry backends, and recovery playbooks. This lab only proves the control loop. Safety architecture remains AGT-11 / PROD territory.

## Interview Questions

1. Why stop on repeated identical failing actions?
2. How do you distinguish unknown-tool from tool-execution failure?
3. Why mark `charge` side-effecting even in a demo?
4. What changes when tools become remote MCP capabilities (LAB-04)?
5. Why is a rule router not “the same as” an LLM agent?

## Limitations

- No LLM, no durable checkpointing, no human approval gate
- Not an AGT-11 containment lab
- Not MCP (LAB-04)

## Extensions

- Optional LangGraph comparison **after** this baseline (map note only)
- Idempotency key on `charge`
- Approval gate before side-effecting tools (AGT-07 pointer)

## Cleanup / Reset

No external services. Delete `__pycache__` if desired; no other cleanup.

## Ownership Reminder

This lab **applies** AGT-02/03. It does not re-own runtime or tool curriculum.
