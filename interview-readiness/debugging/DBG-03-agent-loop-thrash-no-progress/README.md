---
artifact_type: debugging
mode: debug
dbg_id: DBG-03
title: Agent Loop Thrash — No Progress Under Budget
domains: [AGT, LLM, ENG]
canonical_lessons:
  primary: [AGT-02.01, AGT-02.03, AGT-03.03, AGT-02.02]
  supporting: [AGT-03.01, PROD-06.02, ENG-08.01]
  reference_only: [AGT-11.01, LLM-05.07]
concepts_applied:
  - No-progress detection
  - Budget / termination policies
  - Tool error vs decision thrash
difficulty: intermediate
estimated_time: 25-40 min
related_labs: [LAB-03]
related_system_design: [SD-02]
related_project_stories: [PS-03]
interview_format: timed-debug
incident_honesty: lab-derived
---

# DBG-03 — Agent Loop Thrash — No Progress Under Budget

> **Mode:** debug · ~25–40 min  
> **Honesty:** lab-derived runtime controls · recall LAB-03 rule `decide()` is not an LLM

## Incident / Symptom

Support-style agent “runs forever,” burns step budget, and repeats the same tool call with the same args. Ticket says “model is stuck.”

## Constraints

- Localize using traces; do not start by swapping frameworks
- Distinguish tool failures from decision thrash

## Artifacts You Get

```text
[synthetic / lab-shaped]
trace steps 1..20:
  decide -> tool.search_kb(q="reset vpn")
  observe -> {ok: true, n: 0}
  decide -> tool.search_kb(q="reset vpn")   # identical
  ...
terminate: budget_exhausted
no_progress_detector: OFF
```

## Hypotheses Board

| Hypothesis | Why plausible | How to confirm / kill |
|---|---|---|
| No-progress loop | Identical action/observation | Diff consecutive steps |
| Tool always empty | Upstream KB empty | Tool error vs empty-success |
| Missing terminate policy | Budget only | Check termination reasons |
| “LLM stupid” | Narrative | Kill if policy is rule router / identical repeats |

## Localization Path

```text
Budget exhausted?
  → Are action+observation repeating?
  → Is tool failing or returning empty success?
  → Are terminate / no-progress policies enabled?
  → Only then revisit decision policy quality
```

## Likely Root Causes

| Rank | Cause | Evidence | First fix |
|---|---|---|---|
| 1 | No-progress detection disabled | Identical steps | Enable terminate-on-repeat |
| 2 | Empty success treated as progress | `ok:true,n:0` | Map empty to failure / alternate plan |
| 3 | Budget too high hiding the bug | 20 identical steps | Lower budget in canary |

## Fix and Verify

- Terminate with reason `no_progress` on repeated (action, obs hash)
- Test fixture: empty KB must not loop to budget
- Dashboard: loops_terminated_no_progress count

## Anti-Patterns (what not to do first)

- Rewrite in LangGraph before reading traces
- Raise max steps
- Blame “the LLM” when decide() is a rule policy (LAB-03 honesty)

## Interview Discussion Points

1. What counts as progress in a tool loop?
2. Tool error vs empty success — why it matters?
3. Where should budgets live?
4. How is this different from a hung HTTP client?
5. What would you log for an incident review?
6. How does PS-03 / LAB-03 train this without an LLM?
7. When do you escalate to human approval instead of more tools?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Runtime loop | [`AGT-02.01`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md) | primary |
| Bounded autonomy | [`AGT-02.03`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md) | primary |
| Decision/observe | [`AGT-02.02`](../../../docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/02-Agent-Decision-Action-Observation-and-Continuation.md) | primary |
| Tool failures | [`AGT-03.03`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md) | primary |

## Related Artifacts

- Lab: [LAB-03](../../labs/AGT/agent-runtime-tool-loop-mini/)
- SD: [SD-02](../../system-design/SD-02-tool-using-support-agent-approvals/)
- Story: [PS-03](../../project-stories/PS-03-bounded-tool-using-agent-runtime/)

## Notes / Non-goals

- Not multi-agent debate · Ceiling: **lab-derived**
