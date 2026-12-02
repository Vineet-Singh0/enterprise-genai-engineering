---
artifact_type: project-story
mode: narrate
ps_id: PS-03
title: Bounded Tool-Using Agent Runtime
source_lab: LAB-03
related_system_design: [SD-02]
domains: [AGT, LLM, ENG]
canonical_lessons:
  primary: [AGT-02.01, AGT-02.03, AGT-03.01, AGT-03.03]
  supporting: [AGT-02.02, AGT-03.02, AGT-04.01, LLM-05.07]
  reference_only: [AGT-01.01, PROD-06.01]
concepts_applied:
  - Observable tool loop with budgets
  - Termination and no-progress detection
  - Framework-free runtime before orchestration brands
difficulty: intermediate
estimated_time: 8-12 min
interview_format: behavioral-technical
honesty_ceiling: lab-scale
---

# PS-03 — Bounded Tool-Using Agent Runtime

> **Mode:** narrate · ~8–12 min  
> **Source:** [LAB-03](../../labs/AGT/agent-runtime-tool-loop-mini/)  
> **Honesty:** mini runtime — **deterministic rule `decide()` policy, no LLM API** · not a multi-agent platform story

## Pitch (30 seconds)

I built a minimal agent runtime where every step is observable — goal → decide → tool → observe → update state → continue/stop — with budgets and no-progress termination so autonomy cannot wander forever. The decision policy in the lab is a deterministic rule router (teaching substitute), not a live LLM.

## Situation

- Product wants a support-style agent that calls tools; leadership fears runaway loops and opaque failures.
- Constraint: start framework-free so tool contracts and termination are understood before LangGraph-class wrappers.
- Honesty constraint: LAB-03 uses a **rule policy `decide()`**, not model-driven tool selection — interview narrative must say that up front.

## Scope You Own

- Runtime loop, tool boundary errors, step budgets, termination conditions
- **Not** owning: durable approval workflows (PS-04 / LAB-05), MCP protocol drill (LAB-04), enterprise control plane (PS-07)
- **Not claiming:** “I shipped an LLM agent” from this lab alone — LLM decisioning is the *next* swap-in after the runtime controls are proven

## Approach

```text
Goal → Decision → Tool call → Observation → State update
  → budget / no-progress checks → Continue | Terminate
```

## Decisions and Trade-offs

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| Starting point | Framework-free loop | LangGraph-first | Own contracts & failure modes |
| Autonomy | Hard budgets | Infinite retry | Interview-visible safety |
| Tool failures | Explicit boundary errors | Swallow & re-prompt forever | Debuggable |
| State | Explicit step state | Hidden chain memory only | Inspectable |

## What Broke / How You Diagnosed

| Symptom | Root cause | Fix / mitigation | Signal |
|---|---|---|---|
| Loop thrash | No-progress | Terminate + reason | Repeated identical observations |
| Budget blowup | Missing step limit | Hard max steps/cost | Step counter |
| “Model failed” noise | Tool contract break | Surface tool error class | Tool error vs LLM error |

## Evidence (honest)

- Traces of bounded runs with terminate reasons
- Demo of tool-boundary failure vs decision failure
- Explicit line: `decide()` = deterministic teaching policy (see LAB-03), not an LLM call
- **Do not claim:** production multi-tenant agent fleet SLOs · “full LLM agent in production”

## Production Hardening (if asked “what next?”)

1. Durable state + human approval for irreversible tools (PS-04)  
2. Eval harness on behaviors (PS-05)  
3. Serving edge + rate limits for tool fan-out (PS-06 / CSD-02)

## Interview Follow-ups

1. Why not start from an agent framework?
2. How do you detect no-progress?
3. What belongs in tool errors vs model errors?
4. How would you add human approval without rewriting the loop?
5. What do you log for an incident review?
6. How is this different from a plain chat completion API?
7. What would you cut in a 45-minute system-design version (SD-02)?

## Canonical Lessons

| Concept | Canonical Lesson | How this story uses it |
|---|---|---|
| Runtime harness / loop | [`AGT-02.01`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md) | primary |
| Bounded autonomy | [`AGT-02.03`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md) | primary |
| Tool contracts | [`AGT-03.01`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md) | primary |
| Tool failures / side effects | [`AGT-03.03`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md) | primary |
| Decision/observe · state · tool-call requests | AGT-02.02, AGT-04.01, LLM-05.07 | supporting |

## Related Artifacts

- Lab: [LAB-03](../../labs/AGT/agent-runtime-tool-loop-mini/)
- SD: [SD-02](../../system-design/SD-02-tool-using-support-agent-approvals/)
- Next stories: [PS-04](../PS-04-human-approval-checkpointed-agent-state/) · [PS-05](../PS-05-agent-behavior-evaluation-harness/)

## Notes / Non-goals

- Not MCP certification · Not LangGraph tutorial · Ceiling: **lab-scale**
