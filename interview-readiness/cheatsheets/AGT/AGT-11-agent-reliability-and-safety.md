---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-11.01
  - AGT-11.02
  - AGT-11.03
  - AGT-11.README
concepts_recalled:
  - Agent failure modes and recovery strategies
  - Execution and state safety
  - Excessive agency and tool boundaries
---

# Cheatsheet — AGT-11 Agent Reliability & Safety

> **Mode:** compress · Does **not** own tool contract design (AGT-03), human approval workflows (AGT-07), or runtime termination mechanics (AGT-02)

## Chapter

`AGT-11` — Agent Reliability & Safety

## Core Definition

- **Failure:** not model-only—tools, planning, state, context, dependencies, and execution can all fail.
- **Recovery:** a chosen response (retry, fallback, repair, escalate, terminate)—not just retry.
- **Execution safety:** was the operation allowed, bounded, and safe (beyond technically succeeding)?
- **State safety:** is the state trustworthy enough to continue on?
- **Excessive agency:** capability or authority beyond what the task needs.

## Mental Model / Execution Flow

```text
Proposed action → preconditions → authorization → execution safety boundary
  → execution → postconditions → resulting-state validation → safe to continue?
Failure → detect → diagnose → select recovery (type, evidence, side effects,
  reversibility, uncertainty, risk, budget) → contain / escalate / terminate
```

Core principle: **minimum capability + minimum authority + explicit action boundaries + risk-appropriate controls.** Untrusted input → model reasoning → *proposed* action → independent system control → allowed/blocked.

**Boundary:** AGT-11 owns safety and reliability controls around agent behavior. AGT-03 owns tool definitions, contracts, idempotency, and invocation boundaries. AGT-07 owns human approval and escalation—one layer, not the whole safety story.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Safety (AGT-11) vs tool contracts (AGT-03) | Controls on behavior vs how tools are defined/invoked |
| Safety vs human approval (AGT-07) | Approval is one defense layer |
| Detection vs diagnosis | Noticing ≠ knowing cause |
| Recovery vs retry | Retry is conditional and bounded |
| Timeout vs failure | Operation may have succeeded |
| Capability vs authority | Can do ≠ may do |
| Model intent vs system authorization | A proposal is not permission |
| Tool availability vs trustworthiness | Tool output is data, not authority |
| Execution correctness vs safety | Succeeding ≠ allowed |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Strict capability restriction | Smaller blast radius | Less flexibility |
| Aggressive retry | Resilience | Duplicate side effects |
| Post-action validation | Catches bad state | Latency; late detection |
| Hard containment/termination | Stops harm | Lost partial progress |
| Defense in depth | No single point of failure | Complexity and policy cost |

## Failure Modes

- Blind retry after unknown outcome with side effects
- Model proposal treated as authority
- Excessive agency: broad tools/permissions “just in case”
- Tool output or retrieved text treated as instructions
- Unsafe state continued without validation
- Delegation escalating authority
- Repeated unsafe behavior not contained
- Single-layer safety assumed sufficient

## Interview Traps

- “Retry fixes failures”
- “Prompt instructions are the safety control”
- “Human approval makes it safe”
- Re-teaching tool schema design instead of safety boundaries

## High-Value Interview Questions

1. Why is blind retry dangerous after a timeout?
2. How do capability, authority, and action scope relate?
3. What does defense in depth look like for an agent?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Failure / recovery | [`docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/01-Agent-Failure-Modes-and-Recovery-Strategies.md`](../../../docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/01-Agent-Failure-Modes-and-Recovery-Strategies.md) | Compressed |
| Execution / state safety | [`docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/02-Execution-and-State-Safety.md`](../../../docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/02-Execution-and-State-Safety.md) | Compressed |
| Excessive agency / tool boundaries | [`docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/03-Agent-Safety-Excessive-Agency-and-Tool-Boundaries.md`](../../../docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/03-Agent-Safety-Excessive-Agency-and-Tool-Boundaries.md) | Compressed |
| Boundaries | [`docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/Readme.md`](../../../docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/Readme.md) | Boundaries |

## Notes

- Runtime → AGT-02. Tools → AGT-03. Memory → AGT-04. Workflows/compensation → AGT-06. Approvals → AGT-07. Eval → AGT-10. Synthesis → AGT-12.
- Service reliability / observability ownership → PROD-06 / PROD-05. Enterprise risk / access governance → ENT-03 / ENT-04.
