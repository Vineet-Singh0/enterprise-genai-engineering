---
artifact_type: system-design
mode: design
sd_id: SD-02
title: Tool-Using Support Agent with Human Approval
domains: [AGT, LLM, PROD]
canonical_lessons:
  primary: [AGT-02.01, AGT-03.01, AGT-04.01, AGT-07.01, AGT-07.02, LLM-05.07]
  supporting: [AGT-01.01, AGT-06.02, PROD-06.01, PROD-09.01]
  reference_only: [AGT-11.01, ENT-04.01, AGT-08.02]
concepts_applied:
  - Bounded agent runtime and tool contracts
  - State vs context vs memory
  - High-risk approval before irreversible actions
difficulty: intermediate
estimated_time: 45-60 min
related_labs: [LAB-03, LAB-05, LAB-09]
interview_format: timed
---

# SD-02 — Tool-Using Support Agent with Human Approval

> **Mode:** design · Timed interview pack (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> **Framework-free first** · LangGraph/etc. are optional comparisons after the control loop is clear

## Problem / Users

Customer support wants an assistant that can **look up orders**, draft replies, and—for high-risk cases—**issue refunds**.

Requirements that change the architecture:

- Looking up data is automatic.
- **Sending money / mutating billing** must pause for a human approver.
- Work must **survive** the pause (no “start over” that double-charges).
- The model emitting a tool call must **not** mean the tool already ran.

## Requirements

### Functional

- Multi-step runtime: decide → act → observe → continue/terminate within a step budget.
- Tool registry with schemas, idempotency keys, and error surfacing.
- Explicit statuses: running, awaiting_approval, completed, failed, rejected, timed_out.
- Approval/reject/timeout paths that **cannot** execute protected tools without `approved`.
- Checkpoint across approval interrupt; resume without redoing completed safe steps.

### Non-functional

- Bounded autonomy: max steps, no-progress detection, unknown-tool failure.
- Auditability: who approved what, with what proposal payload.
- Latency: interactive for lookups; approval path may be async (minutes–hours).
- Reliability: no silent double refund on resume.
- Security: tool credentials stay server-side; tenant isolation.

## Constraints and Assumptions

**Hard**

```text
LLM tool-call request  ≠  AGT tool execution
Approval              ≠  Enterprise IAM authorization (ENT)
Human approval        ≠  Full agent safety architecture (AGT-11)
```

**Assumptions**

- Single-agent (not multi-agent debate).
- Approvers reachable via queue/UI; timeout policy exists.
- Refunds are the exemplar high-risk tool; design should generalize to “mutating money/PII.”

## Architecture

```text
User message
  → Agent runtime (step budget)
       → assemble StepContext from State + Memory + observations
       → decide (model or policy): respond | call_tool | request_approval | stop
       → if safe tool: execute via Tool Registry → observe → update State/Memory
       → if high-risk: write pending_action → checkpoint → status=awaiting_approval
            → Human: approve | reject | timeout
            → resume: execute only if approved; else discard pending send
  → Telemetry + audit log
```

**State vs context vs memory**

| Concept | Meaning here |
|---|---|
| State | status, step, pending_action, completed tool results |
| Context | information assembled for *this* decision |
| Memory | retained profile/draft intentionally kept for later steps |

## Data / Retrieval

Optional read-only knowledge lookup can call a retrieval tool, but RAG architecture is SD-01. Keep order tools as system-of-record APIs with contracts.

## Model / LLM Layer

- Model may emit **structured tool-call requests** (name + args) as output.
- Runtime validates schema, authz, risk class, then executes—or refuses.
- Streaming user text ≠ streaming irreversible side effects.
- Fallbacks: deterministic policy router for known intents if model uncertain (lab teaching pattern)—say when you’d use it.

## Tools / Orchestration

- **Contracts:** input schema, errors, idempotency, timeout, side-effect class (read vs mutate).
- **High-risk gate:** hard check `approval_result == approved` before mutate tools.
- **Durability:** checkpoint pending_action + completed effects; resume is not cold start.
- **Termination:** success, budget exceeded, no progress, unknown tool, rejected, timed out.
- MCP/A2A are interoperability options (reference)—not required for v1 in-process registry.

## Evaluation

- Deterministic cases: lookup-only success; approve→refund; reject→no refund; timeout→no refund; unknown tool; step budget.
- Metrics: task success, illegal tool attempts blocked, approval bypass attempts = 0, resume continuity.
- Do not confuse this with LLM-as-judge calibration (SD-04 / LAB-08).

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Model requests refund; runtime skips approval | Audit + tests | Hard gate in executor |
| Double refund on resume | Idempotency keys / ledger | Persist completion before ack |
| Approval without context | Approver UX metrics | Snapshot proposal + evidence in checkpoint |
| Approver unavailable | Timeout SLO | Escalate / safe cancel policy |
| Infinite tool thrash | No-progress detector | Terminate with reason |
| Treating approval as IAM | Design review | Separate ENT authz |

## Security

- Tool credentials never in prompts.
- Argument validation; allowlists for tool names.
- Untrusted user/retrieved text cannot raise privileges (see SD-05).
- Enterprise access policy → ENT-04 reference only.

## Cost / Latency

- Drivers: model steps, tool RTTs, human wait (async), checkpoint storage.
- Cap steps and tool fanout; don’t run high-risk tools “speculatively.”

## Scaling

- Breaks first: human approval queue, then tool API rate limits, then model concurrency.
- Levers: async approval, shard by tenant, separate read-tool pools from mutate path.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Approve every mutate | Control | Fatigue, latency | Early/high-risk domain |
| Risk-tiered approval | Throughput | Mis-tiered tools | Mature taxonomy |
| Sync approval | Immediate | Blocks UX | Low volume |
| Async approval + checkpoint | Scale | Stale context | Real ops |
| Framework-first graph | Speed of scaffolding | Hidden control flow | Only after loop is clear |

## Interview Discussion Points

1. Draw the loop and mark where approval hard-stops execution.
2. How do state, context, and memory differ in your design?
3. What happens on reject vs timeout—can the refund still fire?
4. Why isn’t “the model called refund” sufficient proof of execution?
5. How do you prevent double side effects after resume?
6. When would you refuse an agent and use a deterministic workflow instead?
7. Where does AGT-11 safety begin beyond human approval?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Runtime harness / loop | [`AGT-02.01`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md) | primary |
| Tool contracts | [`AGT-03.01`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md) | primary |
| State / context / lifecycle | [`AGT-04.01`](../../../docs/05-AGT/AGT-04-State-Context-and-Memory/01-Agent-State-Context-and-Lifecycle.md) | primary |
| HITL / approval boundaries | [`AGT-07.01`](../../../docs/05-AGT/AGT-07-Human-Control-and-Approval/01-Human-in-the-Loop-and-Intervention-Patterns.md) · [`AGT-07.02`](../../../docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md) | primary |
| Streaming / output semantics | [`LLM-05.07`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/07-Streaming-Generation-and-Output-Semantics.md) | primary — side effects ≠ stream text |
| Foundations / checkpoints / reliability / secrets | AGT-01.01, AGT-06.02, PROD-06.01, PROD-09.01 | supporting |
| Safety / IAM / MCP | AGT-11.01, ENT-04.01, AGT-08.02 | reference_only |

## Notes / Non-goals

- Not multi-agent (AGT-09), not full safety curriculum (AGT-11), not ENT IAM.
- Labs: [LAB-03](../../labs/AGT/agent-runtime-tool-loop-mini/), [LAB-05](../../labs/AGT/stateful-approval-mini/), [LAB-09](../../labs/AGT/prompt-injection-guardrails-mini/).
- Injection-focused system design → SD-05.
