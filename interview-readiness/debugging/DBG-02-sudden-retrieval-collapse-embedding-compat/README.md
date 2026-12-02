---
artifact_type: debugging
mode: debug
dbg_id: DBG-02
title: Sudden Retrieval Collapse — Embedding Compatibility
domains: [RET, ENG, PROD]
canonical_lessons:
  primary: [RET-06.01, RET-06.03, RET-04.01, PROD-05.01]
  supporting: [RET-11.01, ENG-08.01, PROD-06.01]
  reference_only: [RET-02.01, RET-10.02]
concepts_applied:
  - Embedding space_id compatibility
  - Index/query encoder mismatch
  - Avoid LLM blame when candidates vanish
difficulty: intermediate
estimated_time: 25-40 min
related_labs: [LAB-01]
related_system_design: [SD-01, SD-07]
related_project_stories: [PS-01]
interview_format: timed-debug
incident_honesty: lab-derived
---

# DBG-02 — Sudden Retrieval Collapse — Embedding Compatibility

> **Mode:** debug · ~25–40 min  
> **Honesty:** lab-derived pattern (LAB-01 space_id mismatch) · synthetic incident framing

## Incident / Symptom

Yesterday RAG hit_rate@3 ≈ healthy. After a “routine embedding upgrade,” top-k returns near-random chunks; answers abstain or go nonsense. Team wants to roll back the LLM.

## Constraints

- Localize before rolling back generation model
- Assume index rebuild may have happened during the upgrade window

## Artifacts You Get

```text
[synthetic / lab-shaped]
deploy_note: "switched query encoder to emb-v2; index still emb-v1"
trace.retrieve:
  query_space_id: emb-v2
  index_space_id: emb-v1
  topk_scores: unusually flat / near-random neighbors
dashboards: generation latency unchanged; retrieval hit_rate collapsed
```

## Hypotheses Board

| Hypothesis | Why plausible | How to confirm / kill |
|---|---|---|
| space_id mismatch | Deploy note says v2 vs v1 | Compare query vs index compatibility metadata |
| Corrupt index | Rebuild failed | Index size/checksum / smoke queries |
| Bad chunking change | Simultaneous change | Diff ingestion version |
| LLM regression | Answers look worse | But candidates already wrong → kill early |

## Localization Path

```text
Candidates bad?
  → Compare encoder/index space_id (or equivalent compatibility key)
  → If mismatch: stop, fix compat before prompt/model work
  → If match: check index integrity → chunking → then gen
```

## Likely Root Causes

| Rank | Cause | Evidence | First fix |
|---|---|---|---|
| 1 | Query encoder ≠ index embedding space | space_id mismatch | Re-embed or dual-run; enforce compat gate |
| 2 | Partial reindex | Mixed vectors | Full rebuild + version pin |
| 3 | Silent config default change | Deploy diff | Pin configs; canary retrieval metrics |

## Fix and Verify

- Compatibility check in retrieve path (fail closed if mismatch)
- Canary: known queries must recover hit_rate before enabling gen traffic
- Alert on space_id / model-id drift

## Anti-Patterns (what not to do first)

- Fine-tune or swap the chat model
- Increase top-k to “paper over” random neighbors
- Ignore deploy notes that mention embedding changes

## Interview Discussion Points

1. What is embedding compatibility operationally?
2. Why can generation look “broken” when retrieval collapsed?
3. Where should the compat gate live?
4. How do you canary an embedding upgrade safely?
5. What PROD signal would you page on?
6. How does LAB-01 demonstrate this on purpose?
7. When would hybrid retrieval still fail under mismatch?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Embedding compatibility | [`RET-06.01`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md) | primary |
| Dense diagnostics | [`RET-06.03`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/03-Vector-Search-Tuning-and-Dense-Retrieval-Diagnostics.md) | primary |
| Indexes / representations | [`RET-04.01`](../../../docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/01-Searchable-Representations-and-Index-Structures.md) | primary |
| Observability | [`PROD-05.01`](../../../docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md) | primary |

## Related Artifacts

- Lab: [LAB-01](../../labs/RET-LLM/end-to-end-rag-mini/)
- SD (primary sibling): [SD-01](../../system-design/SD-01-internal-rag-knowledge-assistant/)
- SD (secondary / hybrid adjacency): [SD-07](../../system-design/SD-07-hybrid-multimodal-retrieval-slice/)
- Story: [PS-01](../../project-stories/PS-01-grounded-internal-policy-qa/)

## Notes / Non-goals

- Not ANN theory class · Ceiling: **lab-derived** · Prefer SD-01 when discussing design ownership of compat gates
