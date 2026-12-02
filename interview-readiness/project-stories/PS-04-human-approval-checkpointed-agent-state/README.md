---
artifact_type: project-story
mode: narrate
ps_id: PS-04
title: Human Approval and Checkpointed Agent State
source_lab: LAB-05
related_system_design: [SD-02]
domains: [AGT, LLM, PROD]
canonical_lessons:
  primary: [AGT-04.01, AGT-04.02, AGT-07.01, AGT-07.02, AGT-06.02, AGT-06.03]
  supporting: [PROD-06.01, LLM-05.07, AGT-02.01]
  reference_only: [AGT-02.03, ENT-04.01]
concepts_applied:
  - Explicit state vs context vs memory
  - Approval before irreversible tools
  - Checkpoint / resume across pause
difficulty: advanced
estimated_time: 8-12 min
interview_format: behavioral-technical
honesty_ceiling: lab-scale
---

# PS-04 — Human Approval and Checkpointed Agent State

> **Mode:** narrate · ~8–12 min  
> **Source:** [LAB-05](../../labs/AGT/stateful-approval-mini/)  
> **Honesty:** mini stateful agent — not a workflow-engine product claim

## Pitch (30 seconds)

I built a stateful agent path where high-risk actions cannot execute until a human approves, and the run can pause, checkpoint, and resume without losing what “state” meant mid-flight.

## Situation

- Support / ops agent can refund, change entitlements, or call irreversible APIs.
- Compliance requires a human gate; engineering needs resume after the human responds hours later.
- Constraint: must distinguish state, step context, and retained memory — not one blurry “chat history.”

## Scope You Own

- State model, approval boundary, checkpoint/resume, termination after decision
- **Not** owning: full BPM suite, multi-agent org design, MCP transport (LAB-04)

## Approach

```text
Run → risk classify → (safe tools continue | checkpoint + await approval)
  → human decision → resume → execute or abort → durable record
```

## Decisions and Trade-offs

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| Risk gate | Explicit approval boundary | Post-hoc audit only | Prevents irreversible damage |
| Pause model | Checkpoint + resume | Keep process hot forever | Survives human latency |
| State | Explicit fields | Prompt-only memory | Debuggable / testable |
| UX | Block high-risk tools | Ask model to “be careful” | Models are not controls |

## What Broke / How You Diagnosed

| Symptom | Root cause | Fix / mitigation | Signal |
|---|---|---|---|
| Double execute after resume | Missing idempotency / bad checkpoint | Dedupe keys + status machine | Duplicate side effects |
| Lost context after pause | Mixed memory/state | Separate stores | Resume diff |
| Approval bypass | Tool called outside gate | Enforce gateway policy | Audit of unapproved calls |

## Evidence (honest)

- Trace showing pause → approval → resume
- Example high-risk tool blocked without approval
- **Do not claim:** enterprise workflow SLA or SOC2 certification from the lab

## Production Hardening (if asked “what next?”)

1. Durable workflow store + authz on approvers  
2. Timeout / escalation policies for stuck approvals  
3. Pair with eval cases for “must not execute without approval” (PS-05)

## Interview Follow-ups

1. What exactly is checkpointed vs left in prompt context?
2. How do you prevent double side effects on resume?
3. Who is allowed to approve, and how is that enforced?
4. What happens if the human never responds?
5. How is this different from a plain confirmation dialog in a UI?
6. Where would you still allow autonomous tools?
7. How does SD-02 change if approval must be multi-party?

## Canonical Lessons

| Concept | Canonical Lesson | How this story uses it |
|---|---|---|
| State / lifecycle | [`AGT-04.01`](../../../docs/05-AGT/AGT-04-State-Context-and-Memory/01-Agent-State-Context-and-Lifecycle.md) | primary |
| Execution context | [`AGT-04.02`](../../../docs/05-AGT/AGT-04-State-Context-and-Memory/02-Context-Engineering-and-Execution-Context-Management.md) | primary |
| HITL patterns | [`AGT-07.01`](../../../docs/05-AGT/AGT-07-Human-Control-and-Approval/01-Human-in-the-Loop-and-Intervention-Patterns.md) | primary |
| Approval boundaries | [`AGT-07.02`](../../../docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md) | primary |
| Checkpoints / durable execution | [`AGT-06.02`](../../../docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/02-State-Transitions-Checkpoints-and-Durable-Execution.md) | primary |
| Long-running continuity | [`AGT-06.03`](../../../docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/03-Async-Long-Running-Execution-Continuity-and-Compensation.md) | primary |
| SLOs / tool-call requests / runtime | PROD-06.01, LLM-05.07, AGT-02.01 | supporting |

## Related Artifacts

- Lab: [LAB-05](../../labs/AGT/stateful-approval-mini/)
- SD: [SD-02](../../system-design/SD-02-tool-using-support-agent-approvals/)
- Runtime precursor: [PS-03](../PS-03-bounded-tool-using-agent-runtime/)

## Notes / Non-goals

- Not Temporal certification · Not policy-as-code encyclopedia · Ceiling: **lab-scale**
