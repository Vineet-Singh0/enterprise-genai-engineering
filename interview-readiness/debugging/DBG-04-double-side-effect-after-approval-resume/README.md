---
artifact_type: debugging
mode: debug
dbg_id: DBG-04
title: Double Side Effect After Approval Resume
domains: [AGT, PROD, ENG]
canonical_lessons:
  primary: [AGT-06.02, AGT-06.03, AGT-07.02, AGT-03.03, AGT-04.01]
  supporting: [AGT-07.01, PROD-06.02, ENG-10.03]
  reference_only: [PROD-05.01, ENT-04.01]
concepts_applied:
  - Checkpoint resume correctness
  - Idempotent tool side effects
  - Approval gate vs execution status machine
difficulty: advanced
estimated_time: 25-40 min
related_labs: [LAB-05]
related_system_design: [SD-02]
related_project_stories: [PS-04]
interview_format: timed-debug
incident_honesty: synthetic
---

# DBG-04 — Double Side Effect After Approval Resume

> **Mode:** debug · ~25–40 min  
> **Honesty:** synthetic incident · high-risk tool double-execute pattern

## Incident / Symptom

Refund tool executed **twice** for one ticket after a human approved once. Finance pages on duplicate payouts. Agent runtime says “resume after approval worked.”

## Constraints

- Do not disable approvals entirely
- Prefer idempotency + status machine fixes over “tell the model not to”

## Artifacts You Get

```text
[synthetic]
run_id: R-100
checkpoint: WAITING_APPROVAL tool=refund amount=40 key=null
event: approval.granted by=alice
resume worker A: execute refund -> 200
resume worker B (requeued): execute refund -> 200
audit: two provider payouts, one approval record
```

## Hypotheses Board

| Hypothesis | Why plausible | How to confirm / kill |
|---|---|---|
| Missing idempotency key | `key=null` | Check tool contract / provider dedupe |
| Double resume consumers | Two workers | Lease / visibility on approval queue |
| Status not transitioned | Still WAITING after first exec | State machine audit |
| Human clicked twice | Two approvals | Approval event count |

## Localization Path

```text
Duplicate side effect?
  → How many approval events?
  → How many execute attempts / workers?
  → Was idempotency key present and honored?
  → Did checkpoint status move to DONE/EXECUTED atomically?
```

## Likely Root Causes

| Rank | Cause | Evidence | First fix |
|---|---|---|---|
| 1 | No idempotency key on refund | `key=null` | Require dedupe key = ticket+amount+run |
| 2 | Non-atomic status on resume | Two workers both saw WAITING | CAS/lock status → EXECUTING |
| 3 | At-least-once queue without handler idempotency | Requeue | Combine 1+2 |

## Fix and Verify

- Status machine: WAITING → EXECUTING → DONE with compare-and-set
- Provider-level idempotency keys mandatory for irreversible tools
- Replay test: deliver approval event twice → one payout

## Anti-Patterns (what not to do first)

- Remove human approval to “simplify”
- Only add a prompt “do not refund twice”
- Restart pods and hope duplicates stop

## Interview Discussion Points

1. Why does at-least-once delivery force idempotent handlers?
2. What belongs in checkpoint vs prompt context?
3. How do you test resume races?
4. When is exactly-once broker marketing a trap?
5. How does this relate to CSD-08 job queue lessons?
6. What audit fields would you require?
7. How would PS-04 / LAB-05 have trained this?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Checkpoints / durable exec | [`AGT-06.02`](../../../docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/02-State-Transitions-Checkpoints-and-Durable-Execution.md) | primary |
| Long-running continuity | [`AGT-06.03`](../../../docs/05-AGT/AGT-06-Workflow-Orchestration-and-Durable-Execution/03-Async-Long-Running-Execution-Continuity-and-Compensation.md) | primary |
| Approval boundaries | [`AGT-07.02`](../../../docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md) | primary |
| Tool side effects | [`AGT-03.03`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md) | primary |
| State lifecycle | [`AGT-04.01`](../../../docs/05-AGT/AGT-04-State-Context-and-Memory/01-Agent-State-Context-and-Lifecycle.md) | primary |

## Related Artifacts

- Lab: [LAB-05](../../labs/AGT/stateful-approval-mini/) — approval/checkpoint **substrate**; this pack’s dual-resume race is a **synthetic extension**
- SD: [SD-02](../../system-design/SD-02-tool-using-support-agent-approvals/)
- Story: [PS-04](../../project-stories/PS-04-human-approval-checkpointed-agent-state/) — already flags double-execute risk
- Classic substrate: [CSD-08](../../system-design/CSD-08-async-job-queue-workers/)

## Notes / Non-goals

- Not a payments ledger course · Ceiling: **synthetic** (race beyond the mini-lab happy path)
