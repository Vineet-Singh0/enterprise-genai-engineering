---
artifact_type: project-story
mode: narrate
ps_id: PS-05
title: Agent Behavior Evaluation Harness
source_lab: LAB-06
related_system_design: [SD-04, SD-02]
domains: [AGT, LLM]
canonical_lessons:
  primary: [AGT-10.01, AGT-10.02, AGT-10.03]
  supporting: [AGT-02.03, AGT-03.03, AGT-07.02]
  reference_only: [LLM-08.01, PROD-05.01]
concepts_applied:
  - Behavioral test cases for agents
  - Trajectory / tool-use evaluation
  - Separating agent quality from eval quality
difficulty: intermediate
estimated_time: 8-12 min
interview_format: behavioral-technical
honesty_ceiling: lab-scale
---

# PS-05 — Agent Behavior Evaluation Harness

> **Mode:** narrate · ~8–12 min  
> **Source:** [LAB-06](../../labs/AGT/agent-evaluation-harness-mini/)  
> **Honesty:** small harness — not an eval platform SaaS claim

## Pitch (30 seconds)

I built a harness that scores agents on **observable behavior** — did it call the right tools, respect budgets/approvals, and finish correctly — while keeping “can we trust the measurement?” as a first-class question.

## Situation

- Team has demos; nobody can say if a prompt change regressed tool misuse or skipped approvals.
- Stakeholders ask “did quality improve?” but only have vibe checks and final-answer string match.
- Constraint: small local harness, mock tools, explicit cases — prove measurement trust before scaling eval ops.

## Scope You Own

- Cases → run agent → score trajectory/behavior → report
- **Not** owning: full LLM-as-judge product (LAB-08), production online eval ops

## Approach

```text
Test cases (goals, constraints, expected behaviors)
  → run agent → capture trajectory
  → score success / tool policy / termination
  → fail closed on eval bugs vs agent bugs
```

## Decisions and Trade-offs

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| Unit of eval | Behavior + trajectory | Final text only | Agents fail via tools |
| Trust | Eval quality explicit | Blind scoreboards | Avoid false confidence |
| Scope | Targeted cases | Tiny “AGI suite” | Interview-clear |
| Failure split | Agent vs harness bug | One red number | Debugging speed |

## What Broke / How You Diagnosed

| Symptom | Root cause | Fix / mitigation | Signal |
|---|---|---|---|
| All cases fail | Harness assertion bug | Fix scorer first | Known-good golden run |
| Pass but unsafe | Missing policy case | Add must-not-call cases | Coverage gaps |
| Flaky scores | Non-determinism | Seed/mock tools | Variance across runs |

## Evidence (honest)

- Case list with pass/fail and failure class
- Example trajectory assertion (tool called / not called)
- **Do not claim:** industry leaderboard rank

## Production Hardening (if asked “what next?”)

1. CI gate on agent behavioral suite  
2. Slice cases by risk tier (approval-required)  
3. Pair with online traces + incident replay

## Interview Follow-ups

1. How is agent quality different from evaluation quality?
2. What makes a good behavioral test case?
3. How do you test “must not call refund without approval”?
4. When is string-matching the final answer enough?
5. How would flaky tools affect your harness design?
6. How does this connect to retrieval eval (PS-02)?
7. What would you show in a 5-minute demo to a staff engineer?

## Canonical Lessons

| Concept | Canonical Lesson | How this story uses it |
|---|---|---|
| Behavioral success | [`AGT-10.01`](../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/01-Agent-Task-Success-and-Behavioral-Evaluation.md) | primary |
| Trajectory / tools | [`AGT-10.02`](../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/02-Trajectory-Tool-Planning-and-State-Evaluation.md) | primary |
| Sets / regression | [`AGT-10.03`](../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/03-Agent-Evaluation-Sets-Metrics-and-Regression-Testing.md) | primary |
| Budgets / tool fail / approvals | AGT-02.03, AGT-03.03, AGT-07.02 | supporting |

## Related Artifacts

- Lab: [LAB-06](../../labs/AGT/agent-evaluation-harness-mini/)
- SD: [SD-04](../../system-design/SD-04-retrieval-generation-evaluation-system/) · [SD-02](../../system-design/SD-02-tool-using-support-agent-approvals/)
- Runtime/approval: [PS-03](../PS-03-bounded-tool-using-agent-runtime/) · [PS-04](../PS-04-human-approval-checkpointed-agent-state/)

## Notes / Non-goals

- Not LLM-08 full eval course · Ceiling: **lab-scale**
