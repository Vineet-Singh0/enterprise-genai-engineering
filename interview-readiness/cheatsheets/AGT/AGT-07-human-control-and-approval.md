---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-07.01
  - AGT-07.02
  - AGT-07.README
concepts_recalled:
  - Human-in-the-loop and intervention patterns
  - Approval boundaries, escalation, and high-risk actions
---

# Cheatsheet — AGT-07 Human Control & Approval

> **Mode:** compress · Does **not** own agent safety/excessive-agency controls (AGT-11), tool contracts (AGT-03), durable pause/resume mechanics (AGT-06), or enterprise authorization/governance (ENT)

## Chapter

`AGT-07` — Human Control & Approval

## Core Definition

- **HITL:** human participates at a defined decision/action control point.
- **HOTL / human-over-the-loop:** agent runs autonomously; human monitors and can intervene (at action level or higher-level supervision).
- **Approval:** human decision authorizing a proposed action within a control boundary; **rejection** blocks it.
- **Escalation:** transferring a decision to an appropriate human authority.
- **Override / takeover / redirection:** authorized human supersedes, becomes the operator, or changes direction.

## Mental Model / Execution Flow

```text
Proposed action
  → risk assessment
  → control decision: autonomous | conditional | human approval
  → human decision: approve | reject | redirect
  → authorization → enforcement → execution
```

```text
Approval ≠ Authorization ≠ Enforcement
Approval:      did the right human permit it?
Authorization: is it within authority and scope?
Enforcement:   what technically blocks it without permission?
```

**Boundary:** AGT-07 owns *when and how humans decide, intervene, escalate*. AGT-11 owns agent safety strategy: failure containment, excessive-agency limits, and system-enforced boundaries. A human approval step does not replace safety controls.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Human approval vs safety (AGT-11) | Human gate ≠ full safety architecture |
| Oversight vs intervention | Observing ≠ able to change behavior |
| HITL vs HOTL | Control point per decision vs monitoring with intervention |
| Approval vs authorization vs enforcement | Permission, scope, and technical blocking are different layers |
| Agent approval (AGT-07) vs enterprise authz/governance (ENT) | Human gate on a proposed action ≠ org access policy, compliance, or IAM |
| Escalation vs approval | Transfer of authority vs yes/no on a proposal |
| Takeover vs redirection vs override | Different degrees of human control |
| Sync vs async control point | Waiting blocks or pauses; mechanics are AGT-06 |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Approve every action | Maximal control | Approval fatigue, rubber-stamping, latency |
| Approve only high-risk | Throughput | Misclassified risk slips through |
| Synchronous gate | Immediate decision | Blocks execution |
| Asynchronous gate | Non-blocking | Stale context at decision time |
| Fine-grained intervention | Precision | Operator burden |

## Failure Modes

- Approval fatigue → reflexive approval
- Approval presented without enough context to decide
- Human unavailable with no timeout/fallback behavior
- Approval granted but not enforced (agent can still execute)
- Approved action drifts from what is executed
- Ambiguous authority: nobody owns escalation
- Rejection path undefined

## Interview Traps

- “Add a human in the loop and it’s safe”
- “Approval is the same as permissions”
- Treating every action as high-risk
- Re-teaching AGT-11 excessive agency

## High-Value Interview Questions

1. HITL vs HOTL—when each?
2. What happens when the approver is unavailable?
3. How do approval, authorization, and enforcement differ?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| HITL / intervention | [`docs/05-AGT/AGT-07-Human-Control-and-Approval/01-Human-in-the-Loop-and-Intervention-Patterns.md`](../../../docs/05-AGT/AGT-07-Human-Control-and-Approval/01-Human-in-the-Loop-and-Intervention-Patterns.md) | Compressed |
| Approval / escalation | [`docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md`](../../../docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md) | Compressed |
| Boundaries | [`docs/05-AGT/AGT-07-Human-Control-and-Approval/Readme.md`](../../../docs/05-AGT/AGT-07-Human-Control-and-Approval/Readme.md) | Boundaries |

## Notes

- Runtime → AGT-02. Tools → AGT-03. Durable pause/resume → AGT-06. Protocols → AGT-08. Safety/excessive agency → AGT-11. Synthesis → AGT-12.
- Enterprise authorization, access policy, compliance, and governance → **ENT** (esp. ENT-04)—do not collapse into human approval.
