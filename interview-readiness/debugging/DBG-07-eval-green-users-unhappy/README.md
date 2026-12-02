---
artifact_type: debugging
mode: debug
dbg_id: DBG-07
title: Eval Green but Users Unhappy — Measurement Lie
domains: [RET, AGT, LLM, PROD]
canonical_lessons:
  primary: [RET-10.02, AGT-10.01, AGT-10.03, RET-11.01, PROD-05.01]
  supporting: [RET-10.01, AGT-10.02, LLM-08.01]
  reference_only: [PROD-11.02, RET-10.03]
concepts_applied:
  - Evaluation quality vs product quality
  - Coverage and label gaps
  - False-green dashboards
difficulty: intermediate
estimated_time: 25-40 min
related_labs: [LAB-02, LAB-06]
related_system_design: [SD-04]
related_project_stories: [PS-02, PS-05]
interview_format: timed-debug
incident_honesty: synthetic
---

# DBG-07 — Eval Green but Users Unhappy — Measurement Lie

> **Mode:** debug · ~25–40 min  
> **Honesty:** synthetic product/eval mismatch

## Incident / Symptom

Offline eval dashboard is green (retrieval hit_rate and agent “success” up). Support tickets spike: “wrong tools,” “outdated answers,” “ignored approvals.” Leadership asks why metrics lie.

## Constraints

- Separate **product failure** from **evaluation quality failure**
- Do not “fix” by gaming the metric

## Artifacts You Get

```text
[synthetic]
offline:
  retrieval_hit@3 = 0.92 (↑)
  agent_task_success = 0.88 (↑)
tickets:
  - refund without approval (2)
  - answers cite outdated policy (many)
  - paraphrase queries miss (many)
eval_set_notes:
  - 40 paraphrases underrepresented
  - no must-not-call-refund-without-approval cases
  - judgments frozen 4 months ago
```

## Hypotheses Board

| Hypothesis | Why plausible | How to confirm / kill |
|---|---|---|
| Coverage gap | Missing paraphrase / policy cases | Diff tickets vs eval taxonomy |
| Stale judgments | 4 months old | Freshness of labels vs corpus |
| Wrong success definition | Agent success ignores policy | Inspect scorer |
| Real retrieval regression | Still possible | Per-slice metrics |

## Localization Path

```text
Users unhappy + metrics green?
  → Map tickets to failure classes
  → Check whether eval can even catch those classes
  → Check label freshness / scorer definition
  → Only then treat model/retriever as primary regression
```

## Likely Root Causes

| Rank | Cause | Evidence | First fix |
|---|---|---|---|
| 1 | Eval cannot see the failures users hit | Missing must-not / paraphrase / freshness | Expand cases; policy assertions (LAB-06) |
| 2 | Stale judgments vs changed corpus | 4-month freeze | Refresh labels; monitor drift |
| 3 | Success metric too coarse | Ignores approval violations | Behavioral assertions, not final-text only |

## Fix and Verify

- Add failing ticket archetypes into eval; expect red before claiming fix
- Slice dashboards by failure class, not one green number
- Gate releases on policy cases + retrieval slices (SD-04)

## Anti-Patterns (what not to do first)

- Celebrate green aggregates while tickets rise
- Delete “hard” cases to keep CI green
- Swap models without measuring eval trust

## Interview Discussion Points

1. Agent quality vs evaluation quality — explain with this incident
2. What makes a must-not behavioral case?
3. How do stale judgments create false greens?
4. When is hit_rate the wrong north star?
5. How would you explain this to a VP in two minutes?
6. Which labs train the two halves (LAB-02 vs LAB-06)?
7. What online signals complement offline greens?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Judgments / metrics | [`RET-10.02`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md) | primary |
| Behavioral eval | [`AGT-10.01`](../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/01-Agent-Task-Success-and-Behavioral-Evaluation.md) | primary |
| Regression sets | [`AGT-10.03`](../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/03-Agent-Evaluation-Sets-Metrics-and-Regression-Testing.md) | primary |
| Failure triage | [`RET-11.01`](../../../docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/01-Retrieval-Failure-Taxonomy-and-Triage.md) | primary |
| Telemetry | [`PROD-05.01`](../../../docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md) | primary |

## Related Artifacts

- Labs: [LAB-02](../../labs/RET/retrieval-evaluation-mini/) · [LAB-06](../../labs/AGT/agent-evaluation-harness-mini/)
- SD: [SD-04](../../system-design/SD-04-retrieval-generation-evaluation-system/)
- Stories: [PS-02](../../project-stories/PS-02-retrieval-evaluation-before-generation-blame/) · [PS-05](../../project-stories/PS-05-agent-behavior-evaluation-harness/)

## Notes / Non-goals

- Not a full LLM-08 course · Ceiling: **synthetic**
