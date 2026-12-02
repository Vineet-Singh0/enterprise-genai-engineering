---
artifact_type: debugging
mode: debug
dbg_id: DBG-01
title: Wrong RAG Answer — Retrieval vs Packing vs Generation
domains: [RET, LLM, PROD]
canonical_lessons:
  primary: [RET-11.01, RET-06.03, LLM-06.02, RET-09.01, PROD-05.01]
  supporting: [RET-10.02, LLM-07.03, RET-03.01]
  reference_only: [RET-08.01, LLM-07.06]
concepts_applied:
  - Stage-owned failure localization
  - Retrieval miss vs packing drop vs generation invent
  - Trace-driven debugging
difficulty: intermediate
estimated_time: 25-40 min
related_labs: [LAB-01, LAB-02]
related_system_design: [SD-01, SD-04]
related_project_stories: [PS-01, PS-02]
interview_format: timed-debug
incident_honesty: synthetic
---

# DBG-01 — Wrong RAG Answer — Retrieval vs Packing vs Generation

> **Mode:** debug · Timed failure-localization (~25–40 min)  
> **Honesty:** synthetic incident · not a production postmortem claim

## Incident / Symptom

Internal policy assistant answers confidently with a citation that **does not support** the claim. Users say “RAG is hallucinating.” Oncall paste shows a fluent answer + two chunk ids.

## Constraints

- 30 minutes to localize the stage and propose a minimal fix
- Do not jump to “replace the model” first
- Corpus ACL/freshness may matter but start with stage traces

## Artifacts You Get

```text
[synthetic]
query: "What is the password rotation period?"
answer: "Rotate every 30 days."  citations: [pwd-policy#2, inc-runbook#1]
trace:
  retrieve.top3 = [inc-runbook#1, leave-policy#4, pwd-policy#9]
  pack.selected = [pwd-policy#2, inc-runbook#1]   # note: #2 was NOT in top3
  gen.finish = answer+citations
metrics_today: hit_rate@3 stable vs yesterday
```

## Hypotheses Board

| Hypothesis | Why plausible | How to confirm / kill |
|---|---|---|
| Retrieval miss | Right doc never in candidates | Inspect top-k ids vs judgment |
| Packing bug / wrong id | Selected chunk not in retrieve set | Diff retrieve vs pack lists |
| Citation fabricator | Model invented supportive cite | Check cite∈selected evidence |
| Stale corpus | Policy changed | Freshness/version of pwd-policy |
| Metric blind spot | hit_rate@3 OK but ranking/packing bad | Per-query traces, not only aggregate |

## Localization Path

```text
Answer wrong?
  → Is cited chunk in packed evidence?
  → Was packed evidence in retrieved candidates?
  → Was relevant doc retrieved at all?
  → Only then consider generation / prompt
```

## Likely Root Causes

| Rank | Cause | Evidence | First fix |
|---|---|---|---|
| 1 | Packer/citation path used an id outside retrieve set | `#2` not in top3 | Enforce cite⊆pack⊆retrieve invariants |
| 2 | Generation ignored weak evidence | Evidence weak but no abstain | Abstain / groundedness gate |
| 3 | Retrieval paraphrase miss | Relevant never in top-k | Retrieval fix (LAB-02 path) |

## Fix and Verify

- Add invariant checks: citations ⊆ packed ≤ retrieved
- Unit test the synthetic case; re-run query trace
- Watch abstain rate and citation-valid rate, not only hit_rate@3

## Anti-Patterns (what not to do first)

- Swap the LLM because “hallucination”
- Tune temperature before reading retrieve/pack traces
- Trust aggregate hit_rate while per-query traces disagree

## Interview Discussion Points

1. Where do you place ownership: RET vs LLM vs PROD telemetry?
2. What invariant would have caught this before users did?
3. When is abstain the correct “fix”?
4. How can hit_rate@3 look fine while answers are wrong?
5. What would you ask for if traces were missing?
6. How does this differ from a pure generation hallucination with no RAG?
7. Which lab would you re-run to practice this (LAB-01 vs LAB-02)?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Failure triage | [`RET-11.01`](../../../docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/01-Retrieval-Failure-Taxonomy-and-Triage.md) | primary |
| Dense diagnostics | [`RET-06.03`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/03-Vector-Search-Tuning-and-Dense-Retrieval-Diagnostics.md) | primary |
| Context packing | [`LLM-06.02`](../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/02-Context-Composition-and-Information-Selection.md) | primary |
| Scores vs ordering | [`RET-09.01`](../../../docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/01-Candidate-Scores-and-Relevance-Ordering.md) | primary |
| Observability | [`PROD-05.01`](../../../docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md) | primary — stage traces |

## Related Artifacts

- Labs: [LAB-01](../../labs/RET-LLM/end-to-end-rag-mini/) · [LAB-02](../../labs/RET/retrieval-evaluation-mini/)
- SD: [SD-01](../../system-design/SD-01-internal-rag-knowledge-assistant/) · [SD-04](../../system-design/SD-04-retrieval-generation-evaluation-system/)
- Stories: [PS-01](../../project-stories/PS-01-grounded-internal-policy-qa/) · [PS-02](../../project-stories/PS-02-retrieval-evaluation-before-generation-blame/)

## Notes / Non-goals

- Not a full RET-11 textbook · Synthetic ids only · Ceiling: **synthetic**
