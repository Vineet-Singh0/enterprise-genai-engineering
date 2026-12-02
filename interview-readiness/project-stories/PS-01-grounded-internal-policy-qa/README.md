---
artifact_type: project-story
mode: narrate
ps_id: PS-01
title: Grounded Internal Policy Q&A (RAG)
source_lab: LAB-01
related_system_design: [SD-01]
domains: [RET, LLM, ENG, PROD]
canonical_lessons:
  primary: [RET-06.01, RET-06.03, RET-03.01, LLM-06.02]
  supporting: [RET-02.01, RET-04.01, RET-09.01, PROD-05.01, ENG-02.01]
  reference_only: [RET-08.01, RET-10.01]
concepts_applied:
  - End-to-end RAG with citations and abstain
  - Embedding compatibility failure diagnosis
  - Context packing under budget
difficulty: intermediate
estimated_time: 8-12 min
interview_format: behavioral-technical
honesty_ceiling: lab-scale
---

# PS-01 — Grounded Internal Policy Q&A (RAG)

> **Mode:** narrate · Project / behavioral-technical story (~8–12 min)  
> **Source:** [LAB-01](../../labs/RET-LLM/end-to-end-rag-mini/) · does **not** replace the lab  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> **Honesty:** lab-scale mock embeddings/generation — not a production RAG deploy story

## Pitch (30 seconds)

I built a small end-to-end internal policy Q&A path that retrieves evidence, packs context, answers with citations, and abstains when evidence is weak — then proved I could break embedding compatibility on purpose and measure the miss.

## Situation

- Stakeholders: employees asking policy questions; risk owner cares about hallucinated policy.
- Pain: “chat with docs” demos that sound fluent but cannot show *which* passage justified the answer.
- Constraint: tiny local corpus, deterministic mock stack (no paid API), reproducible failures preferred over demos.

## Scope You Own

- Ingestion → chunk → embed → retrieve → pack → generate → cite / abstain
- Failure analysis when retrieval or compatibility breaks
- **Not** owning: hybrid fusion depth (SD-07), enterprise IAM (ENT), full RET-10 methodology (LAB-02 / SD-04)

## Approach

```text
Docs → normalize/chunk → HashEmbedder → top-k retrieve
  → context pack (budget) → grounded answer + citations | abstain
  → labeled hit-rate@k + intentional space_id mismatch demo
```

Framework-free pipeline modules; brands (LangChain, etc.) only as optional later comparisons.

## Decisions and Trade-offs

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| Evidence policy | Cite or abstain | Always answer | Policy risk > helpfulness |
| Embeddings | Deterministic mock | Live API first | Reproducible diagnosis |
| Chunking | Exposed size/overlap | Magic defaults | Interview can tune and explain |
| Eval in-story | Hit-rate@3 lab metric | “It feels good” | Separate deeper eval to LAB-02 |

## What Broke / How You Diagnosed

| Symptom | Root cause | Fix / mitigation | Signal |
|---|---|---|---|
| Fluent wrong answer temptation | Weak / missing evidence | Abstain path | Empty/low evidence pack |
| Sudden retrieval collapse | Embedding `space_id` mismatch | Enforce compatibility check | Hit-rate drop + mismatch flag |
| Truncated answers | Context budget | Packer priority / fewer chunks | Token/chunk budget logs |

## Evidence (honest)

- Local run of LAB-01 path; citations tied to chunk ids
- Measurable hit-rate@k on tiny labeled queries
- Demonstrable compatibility failure (intentional mismatch)
- **Do not claim:** production QPS, enterprise corpus size, online A/B wins

## Production Hardening (if asked “what next?”)

1. Real embedding service + index ops; freshness/ACL on corpus  
2. Offline judgment set + online groundedness/refusal monitors (→ LAB-02 / SD-04 / SD-01)  
3. Serving edge quotas/timeouts (→ LAB-07 / SD-03; reuse CSD-02/08)

## Interview Follow-ups

1. When do you abstain vs answer with low confidence?
2. How do you know the failure is retrieval vs generation?
3. What does embedding compatibility mean operationally?
4. What would you change first if users say “answers are outdated”?
5. How would you explain this project in 60 seconds to a hiring manager?
6. Where does this stop and hybrid retrieval / agent tools start?
7. What metrics would you refuse to put on a resume from this lab alone?

## Canonical Lessons

| Concept | Canonical Lesson | How this story uses it |
|---|---|---|
| Dense retrieval / compatibility | [`RET-06.01`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md) | primary — `space_id` |
| Dense diagnostics | [`RET-06.03`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/03-Vector-Search-Tuning-and-Dense-Retrieval-Diagnostics.md) | primary — mismatch demo |
| Chunking objectives | [`RET-03.01`](../../../docs/04-RET/RET-03-Chunking-and-Document-Structure/01-Retrieval-Granularity-and-Chunking-Objectives.md) | primary — size/overlap |
| Context composition | [`LLM-06.02`](../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/02-Context-Composition-and-Information-Selection.md) | primary — packer |
| Scores vs ordering | [`RET-09.01`](../../../docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/01-Candidate-Scores-and-Relevance-Ordering.md) | supporting — don’t over-trust scores |
| Normalization / indexes / telemetry | RET-02.01, RET-04.01, PROD-05.01, ENG-02.01 | supporting |

## Related Artifacts

- Lab (apply): [LAB-01](../../labs/RET-LLM/end-to-end-rag-mini/)
- System design (timed): [SD-01](../../system-design/SD-01-internal-rag-knowledge-assistant/)
- Eval depth: [PS-02](../PS-02-retrieval-evaluation-before-generation-blame/) · [LAB-02](../../labs/RET/retrieval-evaluation-mini/)

## Notes / Non-goals

- Not a second lab README · Not timed SD · Not a resume fabrication kit  
- Keep claims inside **lab-scale** honesty ceiling
