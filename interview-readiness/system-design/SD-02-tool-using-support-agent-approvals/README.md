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
  - High-risk approval before irreversible tools
difficulty: intermediate
estimated_time: 60-90 min
related_labs: [LAB-03, LAB-05, LAB-09]
interview_format: timed
---

# SD-02 — Tool-Using Support Agent with Human Approval

> **Mode:** design · GenAI track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** design a bounded tool-using support agent where **approval hard-stops irreversible tools** — and work survives the pause  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*  
> **Framework-free first** · LangGraph/Crew/AutoGen brands are optional comparisons after the control loop is clear

## Problem / Users

Customer support wants an assistant that can **look up orders**, draft replies, and — for high-risk cases — **issue refunds** (or other billing mutations).

Requirements that change the architecture:

- Looking up data is automatic within a step budget.
- **Sending money / mutating billing** must pause for a human approver.
- Work must **survive** the pause — no “start over” that double-charges.
- The model emitting a tool-call request must **not** mean the tool already ran.
- Streaming text to the user must **not** stream irreversible side effects.

**Why this is an interview staple:** under a friendly support story you must separate LLM intent from execution, design durable approval interrupts, and prevent double side effects on resume — classic distributed-systems discipline with an agent loop.

## Clarify with the interviewer

Ask before drawing:

1. Which tools are read-only vs irreversible mutate? Who owns the risk taxonomy?
2. Sync approval in-UI (seconds) or async queue (minutes–hours)?
3. Single agent or multi-agent debate? (This pack: single-agent.)
4. Idempotency — do refund APIs accept client idempotency keys?
5. What happens on approver timeout — cancel, escalate, or re-queue?
6. Tenant isolation — one brand/support org or multi-tenant SaaS?
7. Is prompt injection in ticket text in scope? (Full defense → SD-05; mention boundary.)

**State aloud (example assumptions for this pack):**

- Single-agent runtime; approvers via queue/UI; timeout policy exists.
- Refunds exemplify high-risk tools; design generalizes to “mutating money/PII.”
- Order/customer systems of record expose APIs with contracts; RAG knowledge is optional and owned by SD-01 if deep.
- Human approval ≠ enterprise IAM authorization (ENT-04) and ≠ full agent safety architecture (AGT-11).

## Requirements

### Functional

- Multi-step runtime: decide → act → observe → continue/terminate within a **step budget**.
- Tool registry with schemas, timeouts, error surfacing, **idempotency keys**, and **side-effect class** (read vs mutate).
- Explicit run statuses: `running`, `awaiting_approval`, `completed`, `failed`, `rejected`, `timed_out`.
- Approval / reject / timeout paths that **cannot** execute protected tools without `approval_result == approved`.
- Checkpoint across approval interrupt; resume without redoing completed safe steps; **no double refund**.
- Audit trail: who approved what proposal payload, when, with which evidence snapshot.

### Non-functional

| Concern | Target to defend in interview |
|---|---|
| Bounded autonomy | Max steps; no-progress detection; unknown-tool failure |
| Correctness | Illegal mutate attempts blocked = 0 in tests; resume idempotent |
| Latency | Interactive for lookups; approval path may be async (minutes–hours) |
| Durability | Checkpoint survives process restart; pending_action not lost |
| Security | Tool credentials server-side; tenant isolation; schema allowlists |
| Auditability | Approver identity + proposal hash retained |

## Capacity estimation

```text
Assume support volume:
  5 messages/s average into agent; peak 5× → 25/s
  ~3 model steps median per conversation turn; ~8 step hard cap
  Read tools: order lookup p95 ~100–300ms
  Mutate tools: rare (e.g. 2% of turns) but must be correct

Approval queue:
  50 pending approvals average; peak 500 during incident
  Approver SLA e.g. 15 min median — drives async design, not held HTTP

Storage:
  Run checkpoint ~1–10KB JSON each; 10M runs/month → tens of GB with retention policy
```

**Interview move:** size the **approval queue and idempotency ledger**, not only model QPS. Irreversible correctness dominates clever autonomy.

## API / Interface

```text
POST /v1/agent/runs
  body: { tenant_id, conversation_id, user_message, channel? }
  → 202 { run_id, status: "running" }

GET  /v1/agent/runs/{run_id}
  → { status, step, pending_action?, last_assistant_text?, error? }

POST /v1/agent/runs/{run_id}/approval
  body: { decision: "approved"|"rejected", approver_id, reason? }
  → 200 { status }  // only valid if awaiting_approval

POST /v1/tools/_execute   // INTERNAL only — never exposed to model directly
  // runtime calls registry; model only emits tool_call requests

WS/SSE /v1/agent/runs/{run_id}/events
  // streams status + safe assistant text; never streams “refund executed” without gate
```

Clients may stream **user-visible text**. Side effects go through the registry after policy checks.

## Constraints and Assumptions

**Hard**

```text
LLM tool-call request  ≠  tool execution
Approval              ≠  Enterprise IAM authorization (ENT)
Human approval        ≠  Full agent safety architecture (AGT-11)
Streaming tokens      ≠  License to mutate
```

**Soft**

- Prefer async approval + checkpoint for real ops volume.
- Prefer risk-tiered approval once taxonomy is mature; early: approve every mutate.
- Deterministic policy router for known intents is allowed when model uncertainty is high.

## Architecture

```text
User message
  → Agent runtime (step budget, no-progress detector)
       → assemble StepContext from State + Memory + observations
       → decide (model or policy): respond | call_tool | request_approval | stop
       → if safe tool: Tool Registry execute → observe → update State/Memory
       → if high-risk: write pending_action → checkpoint → status=awaiting_approval
            → Human: approve | reject | timeout
            → resume: execute mutate ONLY if approved (+ authz); else discard pending
  → Telemetry + audit log
```

**Trust boundaries:** model output is untrusted intent; registry is the trust boundary for credentials and side effects; approver actions are authenticated privileged events; systems of record enforce their own authz (approval does not replace IAM).

**State vs context vs memory**

| Concept | Meaning here |
|---|---|
| State | Durable run machine: status, step, pending_action, completed tool results, idempotency keys |
| Context | Ephemeral assembly for *this* decision (prompt + selected observations) |
| Memory | Intentionally retained profile/drafts across steps — not “the whole transcript forever by accident” |

## Hot path

**Lookup-only turn (safe):**

1. Load or create run state; append user message; status=`running`.
2. Assemble StepContext; model returns `call_tool(order_lookup, {order_id})`.
3. Registry validates schema + risk=read + authz; executes; observation written.
4. Model drafts reply; runtime streams text; status=`completed` (or continues within budget).

**Refund path (irreversible — the critical hot path):**

1. Model requests `refund` tool with args → runtime **does not execute**.
2. Classify risk=mutate_high; write `pending_action` (tool, args, evidence snapshot, idempotency_key).
3. Checkpoint durable store; status=`awaiting_approval`; notify approver queue.
4. Approver **reject** → mark rejected; clear pending; never call refund.
5. Approver **timeout** → policy: safe cancel (default) or escalate — still no execute without approved.
6. Approver **approve** → reload checkpoint; verify still `awaiting_approval` and pending hash matches; execute via registry with idempotency key; record completion **before** ack to user; status=`completed`.
7. Resume after crash: if completion record exists, skip execute; if pending without approval, wait; never replay mutate blindly.

## Data / Retrieval

- Order/customer truth comes from **system-of-record APIs** with contracts — not from model memory.
- Optional read-only knowledge lookup may call a retrieval tool; deep RAG design is [SD-01](../SD-01-internal-rag-knowledge-assistant/).
- Evidence for approvers should snapshot retrieved facts (order total, prior refunds) into the checkpoint so approval is not “trust the model’s summary alone.”

## Model / LLM Layer

- Model emits **structured tool-call requests** (name + args) as output — treated as proposals.
- Runtime validates schema, allowlisted tool name, risk class, then executes or pauses.
- **Streaming (LLM-05.07):** stream assistant prose; never stream a side-effect commit. UI may show “refund proposed — awaiting approval.”
- Fallbacks: deterministic intent router for “where is my order?” if model thrash detected — say when you’d use it.
- Do not confuse this pack with LLM-as-judge evaluation (SD-04).

## Tools / Orchestration

**Contracts (per tool):** input schema, error model, timeout, idempotency requirements, side-effect class (`read` | `mutate_low` | `mutate_high`), authz scope.

**High-risk gate (non-negotiable):** executor checks `approval_result == approved` for `mutate_high` **in code**, not in the prompt. Prompt instructions are not a control.

**Durability:** checkpoint `pending_action` + completed effect receipts; resume ≠ cold start.

**Termination:** success, step budget exceeded, no-progress, unknown tool, rejected, timed out, authz deny.

**MCP/A2A:** interoperability options (reference) — not required for v1 in-process registry.

## Deep dive — Approval before irreversible tools

Draw this boundary out loud:

```text
[Model] --proposes--> [Runtime policy]
                          | risk=read     → execute
                          | risk=high     → pending_action + await human
                          | unknown tool  → fail closed
[Human approve] --event--> [Runtime] → re-validate → execute once (idempotent)
```

- **Approve every mutate** early: maximum control, approver fatigue risk.
- **Risk-tiered:** throughput later; mis-tiering is an incident class — review taxonomy like a security control.
- Approval payload must include **tool, args, evidence, risk, idempotency_key** — approving a free-text “looks good” without args is how wrong refunds ship.

## Deep dive — Checkpoint, resume, and double-side-effect prevention

| Technique | Role |
|---|---|
| Durable run state | Survive process death during `awaiting_approval` |
| Idempotency key | Refund API dedupe; key derived from run_id + action identity |
| Completion receipt | Persist “refund executed / provider ref” before user ack |
| Pending hash | Detect stale approve of superseded proposal |
| Exactly-once illusion | You get at-least-once resume + idempotent execute — design for that |

**Failure drill:** crash after provider refund succeeds but before checkpoint update → on resume, idempotent replay returns prior result; user sees one refund.

## Deep dive — State vs context vs memory (interview trap)

Interviewers punish designs that say “the memory is the prompt.”

- **State** is the source of truth for control flow and side effects.
- **Context** is a projection assembled per step (can drop old tool dumps).
- **Memory** is curated retention (customer preference, draft) with explicit write policy.

If approval waits hours, **re-assemble context on resume** from state + fresh order lookup — do not trust a stale prompt blob as reality.

## Evaluation / Correctness

Deterministic harness cases (non-negotiable):

- Lookup-only success.
- Approve → exactly one refund.
- Reject → zero refunds.
- Timeout → zero refunds (under default safe-cancel).
- Unknown tool → fail closed.
- Step budget exceeded → terminate with reason.
- Resume after crash mid-approval / mid-execute → no double mutate.
- Model requests refund → runtime without approval → blocked (audit).

Metrics: task success, illegal tool attempts blocked, approval bypass = 0, resume continuity, approver latency SLO.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Model requests refund; runtime skips approval | Audit + contract tests | Hard gate in executor; kill switch |
| Double refund on resume | Ledger / idempotency conflicts | Persist completion before ack; fix replay |
| Approval without evidence | Approver UX metrics | Require snapshot fields in pending_action |
| Approver unavailable | Timeout SLO | Escalate / safe cancel policy |
| Infinite tool thrash | No-progress detector | Terminate with reason; optional deterministic fallback |
| Treating approval as IAM | Design review | Separate ENT authz on tools/APIs |
| Injection elevates tool | SD-05 controls | Allowlists; never let text choose privileged tools |

## Security

- Tool credentials **never** in prompts or client apps.
- Argument validation; allowlists for tool names; deny-by-default registry.
- Untrusted user/ticket/retrieved text cannot raise privileges (see [SD-05](../SD-05-untrusted-content-prompt-injection-defenses/)).
- Enterprise access policy → ENT-04 reference only; approval is an additional control, not a replacement.
- Audit logs immutable enough for dispute (“who approved $X refund?”).

## Cost / Latency

- Drivers: model steps, tool RTTs, human wait (async — don’t hold inference slots), checkpoint storage.
- Cap steps and tool fanout; never speculative-fire high-risk tools “to save a round trip.”
- Under serving load (SD-03/SD-08), defer non-critical tools; keep mutate path strict.

## Scaling

**Breaks first:** (1) human approval queue, (2) tool API rate limits, (3) model concurrency, (4) checkpoint store hot partitions.

**Levers:** async approval, shard runs by tenant, separate read-tool pools from mutate path, pre-compute evidence packs for approvers, deterministic shortcuts for high-volume lookup intents.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Approve every mutate | Control | Fatigue, latency | Early / high-risk domain |
| Risk-tiered approval | Throughput | Mis-tiered tools | Mature taxonomy |
| Sync approval | Immediate UX | Blocks; poor at volume | Low volume / in-desk tools |
| Async approval + checkpoint | Scale | Stale context if not refreshed | Real ops (default) |
| Framework-first graph | Scaffolding speed | Hidden control flow | Only after loop is clear |
| Model-as-policy for risk | Flexible | Prompt bypass | Never as sole gate |

## Interview Discussion Points

1. **Q:** Draw the loop and mark where approval hard-stops execution.  
   **Sketch:** After tool-call proposal, before registry execute for `mutate_high`; status flips to `awaiting_approval` with durable `pending_action`.

2. **Q:** How do state, context, and memory differ?  
   **Sketch:** State = durable control + effects; context = per-decision assembly; memory = curated retention. Prompt ≠ state.

3. **Q:** Reject vs timeout — can the refund still fire?  
   **Sketch:** No under fail-closed policy; only `approved` executes; timeout defaults to cancel/escalate without mutate.

4. **Q:** Why isn’t “the model called refund” proof of execution?  
   **Sketch:** Tool-call is a request; execution is a privileged runtime/registry event after policy + optional approval.

5. **Q:** How do you prevent double side effects after resume?  
   **Sketch:** Idempotency keys + completion receipts; at-least-once resume against idempotent mutate APIs.

6. **Q:** When refuse an agent and use a deterministic workflow?  
   **Sketch:** High-volume fixed intents, weak model reliability, or regulated paths where a state machine + forms is clearer than a loop.

7. **Q:** Where does AGT-11 safety begin beyond human approval?  
   **Sketch:** Broader misuse, monitoring, red-teaming, systemic controls — approval is necessary but not the whole safety architecture.

8. **Q:** Streaming refund confirmation?  
   **Sketch:** Stream “proposed”; commit message only after registry success + receipt — align with LLM-05.07 output semantics.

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

- Not multi-agent debate (AGT-09), not full safety curriculum (AGT-11), not ENT IAM design.
- Labs: [LAB-03](../../labs/AGT/agent-runtime-tool-loop-mini/), [LAB-05](../../labs/AGT/stateful-approval-mini/), [LAB-09](../../labs/AGT/prompt-injection-guardrails-mini/).
- Injection-focused system design → [SD-05](../SD-05-untrusted-content-prompt-injection-defenses/).
- Serving under load → SD-03 / SD-08; this pack owns the approval control loop.
