---
artifact_type: lab
mode: apply
lab_id: LAB-05
type: build
domains: [AGT, LLM, PROD]
canonical_lessons:
  primary: [AGT-04.01, AGT-04.02, AGT-06.02, AGT-06.03, AGT-07.01, AGT-07.02]
  supporting: [AGT-02.01, PROD-06.01]
  reference_only: [AGT-11.01, ENT-04.README]
concepts_applied:
  - Explicit agent state vs step context vs retained memory
  - Checkpoint / resume across an interrupt
  - Human approval before high-risk actions
  - Reject and timeout without silent side effects
difficulty: advanced
estimated_time: 4-6 hours
execution_modes: [mock]
project_story_candidate: true
---

# LAB-05 — Stateful Agent and Human Approval

> **Mode:** apply · Does **not** own AGT concepts · Canonical teaching remains in `docs/`  
> **Runtime:** framework-free · deterministic policy · local JSON checkpoints · no LLM API

## Goal

Build a small stateful agent that cannot be understood as plain `input → loop → output`. Execution must explicitly manage state, step context, retained memory, human approval, checkpoint/resume, and termination.

## Concepts Applied

- State ≠ Context ≠ Memory (kept as separate structures)
- Approval **before** high-risk side effects
- Checkpoint persistence and resume without restarting completed work
- Reject / timeout paths that block `send_refund`

## Learning Objectives

Make this flow observable:

```text
Task → State → Context → Decision → Action → Observation
  → State/Memory update → Approval (if required) → Resume → Complete/Terminate
```

## Engineering Problem / Scenario

Process a refund for a customer. Looking up a profile and preparing a draft are allowed automatically. **Sending** the refund is high-risk and must pause for human approval. State must survive the pause.

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| AGT | primary — state/context/memory, durable pause/resume, human approval |
| LLM | map domain — decision policy is a **teaching substitute**, not an LLM |
| PROD | supporting — operational continuity pointer (PROD-06), not a deploy lab |

| Concept | Canonical Lesson | Usage |
|---|---|---|
| State / lifecycle | [`AGT-04.01`](../../../../docs/05-AGT/AGT-04-State-Context-and-Memory/01-Agent-State-Context-and-Lifecycle.md) | primary — `AgentState` |
| Step context | [`AGT-04.02`](../../../../docs/05-AGT/AGT-04-State-Context-and-Memory/02-Context-Engineering-and-Execution-Context-Management.md) | primary — `StepContext` / `assemble_context` |
| Checkpoints / durable pause | [`AGT-06.02`](../../../../docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/02-State-Transitions-Checkpoints-and-Durable-Execution.md) | primary — JSON checkpoint |
| Continuity after interrupt | [`AGT-06.03`](../../../../docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/03-Async-Long-Running-Execution-Continuity-and-Compensation.md) | primary — resume; reject discards pending send (minimal continuity) |
| HITL patterns | [`AGT-07.01`](../../../../docs/05-AGT/AGT-07-Human-Control-and-Approval/01-Human-in-the-Loop-and-Intervention-Patterns.md) | primary — pause for human |
| Approval boundaries | [`AGT-07.02`](../../../../docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md) | primary — gate `send_refund` |
| Runtime loop | AGT-02.01 | supporting |
| Agent safety / ENT authz | AGT-11 / ENT-04 | reference_only — not implemented |

### State vs Context vs Memory

```text
State   = current execution condition (status, step, pending_action, …)
Context = information assembled for *this* decision step
Memory  = intentionally retained profile/draft for later steps
```

This lab does **not** implement a production memory platform.

## Prerequisites

- LAB-03 (runtime intuition) · AGT-04 · AGT-06 · AGT-07 READMEs
- Python ≥ 3.10; prefer `uv`

## Difficulty

`advanced`

## Estimated Time

`4–6 hours`

## Architecture / Mental Model

```text
policy.decide(StepContext)
        │
        ├─ act(safe tool) → observe → update State + Memory
        ├─ await_approval(send_refund) → checkpoint → PAUSE
        └─ finish

human: approved | rejected | timeout
        │
        └─ resume from checkpoint (no silent send on reject/timeout)
```

Deterministic `decide()` is a teaching substitute — not an LLM agent.

## Project Structure

```text
stateful-approval-mini/
├── README.md
├── requirements.txt
├── run_tests.py
└── src/
    ├── state.py
    ├── tools.py
    ├── policy.py
    ├── checkpoint.py
    ├── runtime.py
    └── __main__.py
```

## Environment / Dependencies

stdlib only. No LangGraph/LangChain/DB/cloud.

## Implementation Steps

1. Read `state.py` — keep State/Context/Memory distinct.
2. Read `policy.py` — when `send_refund` is proposed, approval is required.
3. Read `runtime.py` / `checkpoint.py` — pause, persist, resume.
4. Run `--demo all`; compare approve vs reject vs timeout.
5. Confirm `send_refund` never appears in `completed_tools` before approval.

## How to Run

```bash
cd interview-readiness/labs/AGT/stateful-approval-mini
uv run --python 3.12 python -m src --demo all
uv run --python 3.12 python run_tests.py
```

## Expected Behavior

Lab-scale measurement, not a production benchmark.

| Demo | Expected |
|---|---|
| approve | pause at `awaiting_approval` → after approve → `completed` + `send_refund` executed |
| reject | pause → `terminated_rejected` + `send_refund` **not** executed |
| timeout | pause → `terminated_approval_timeout` + `send_refund` **not** executed |

## Tests

```bash
uv run --python 3.12 python run_tests.py
```

Covers state/context, updates, approval gate, approve/reject/timeout, checkpoint restore, resume continuity.

## Failure Modes

| Case | Behavior |
|---|---|
| A approved | high-risk executes after gate |
| B rejected | action blocked; controlled termination |
| C resume | completed tools preserved; not a cold restart |
| D timeout | treated as no approval; action blocked |

## Engineering Trade-offs

- in-memory vs JSON checkpoint
- automatic safe tools vs gated high-risk tools
- full autonomy vs bounded autonomy with HITL
- simple state fields vs richer workflow engines
- resume vs restart
- approval before action vs after (lab enforces before)

## Production Perspective

Production systems add durable stores, authn/z, approval SLAs, audit trails, and compensation workflows. This lab is an educational checkpoint/approval slice — not IAM (ENT) and not AGT-11 containment.

## Interview Questions

1. Why isn’t “show a dialog” sufficient as an approval boundary?
2. What must be preserved across pause/resume?
3. How do state, context, and memory differ in your implementation?
4. What happens on timeout, and why isn’t silent execution acceptable?
5. Where does enterprise authorization (ENT) begin beyond this lab?

## Limitations

- Simulated human via CLI choice (not a real UI)
- JSON file checkpoint ≠ production durable workflow platform
- Minimal continuity on reject (discard pending send); not a full compensation saga
- No LLM, no enterprise IAM

## Extensions

- Optional LangGraph interrupt/resume comparison after this baseline
- Richer approval context payload for reviewers

## Cleanup / Reset

Delete the temp checkpoint directory printed by the demo (or `--checkpoint-dir` folder).

## Ownership Reminder

This lab **applies** AGT-04/06/07. It does not re-own state, durability, or human-control curriculum.
