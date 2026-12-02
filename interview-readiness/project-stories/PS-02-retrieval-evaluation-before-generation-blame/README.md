---
artifact_type: project-story
mode: narrate
ps_id: PS-02
title: Retrieval Evaluation Before Generation Blame
source_lab: LAB-02
related_system_design: [SD-04, SD-01]
domains: [RET, LLM]
canonical_lessons:
  primary: [RET-10.01, RET-10.02, RET-11.01, RET-09.01]
  supporting: [RET-06.01, RET-05.01, LLM-06.02]
  reference_only: [RET-08.01, PROD-05.01]
concepts_applied:
  - Judgment sets and retrieval metrics
  - Failure taxonomy and controlled ablation
  - Separating retrieval vs generation blame
difficulty: intermediate
estimated_time: 8-12 min
interview_format: behavioral-technical
honesty_ceiling: lab-scale
---

# PS-02 — Retrieval Evaluation Before Generation Blame

> **Mode:** narrate · ~8–12 min  
> **Source:** [LAB-02](../../labs/RET/retrieval-evaluation-mini/)  
> **Honesty:** tiny labeled set — methodology story, not a benchmark platform claim

## Pitch (30 seconds)

I built a retrieval evaluation harness that answers “is retrieval actually working?” with transparent metrics, a failure taxonomy, and one controlled ablation — before anyone blames the LLM.

## Situation

- Team shipping RAG; demos look fine; production complaints are vague (“wrong answers”).
- Risk: optimizing prompts while retrieval is the real miss.
- Constraint: small judgment set; need explainable deltas, not a leaderboard product.

## Scope You Own

- Judgments → retrieve → metrics → failure classes → one ablation → interpret delta
- **Not** owning: full generation eval product, judge calibration deep-dive (LAB-08), serving

## Approach

```text
Queries + judgments → retriever → IDs
  → hit-rate / rank metrics → failure tags
  → change one retrieval knob → remeasure → explain
```

## Decisions and Trade-offs

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| Blame order | Retrieval first | Prompt-first | Localizes cheaply before burning prompt cycles |
| Ablation | One controlled change (`drop_stopwords` / `title_boost` style) | Multi-knob “tuning spree” | Causal before/after you can defend in interview |
| Metric read | Recall@k + Precision@k + MRR@k together | Single vanity score | LAB-02 pattern: recall can stay flat while MRR drops (rank slip on paraphrase query) |
| Failure first | Taxonomy labels before code change | Blind parameter fiddling | Avoid optimizing the wrong failure class |
| No-answer queries | Separate diagnostic bucket | Treat as ordinary miss | Unanswerable ≠ weak retriever |
| Scope | Retrieval slice only | Full RAG platform story | Keeps narrative crisp; gen blame waits for healthy retrieval |

## What Broke / How You Diagnosed

| Symptom | Root cause | Fix / mitigation | Signal |
|---|---|---|---|
| Recall@3 flat, MRR@3 down | Rank slip (relevant doc still in top-k, not #1) | Don’t call it “retrieval broken”; inspect ordering / boosts | Per-query RR + top-id lists |
| Metric looks “good” but users unhappy | Label/metric mismatch | Revisit judgment definition | Spot-check failures |
| Ablation “did nothing” | Knob missed the failure class | Align change to taxonomy (e.g. paraphrase vs stopword) | Failure-class counts before/after |
| Everyone blames LLM | No retrieval report | Publish retrieval slice first | Hit-rate / MRR before gen metrics |

## Evidence (honest)

- Before/after metric table from one ablation (LAB-02: means can hold while MRR moves — observation, not universal win)
- Example failure classes with query ids; paraphrase miss called out when lexical-only
- **Do not claim:** industry SOTA, statistically powered online experiment, production A/B lift

## Production Hardening (if asked “what next?”)

1. Grow judgment coverage + slice by doc type / intent  
2. Add online retrieval monitors beside generation quality (SD-04)  
3. Gate releases on retrieval regressions, not vibes

## Interview Follow-ups

1. How do you separate retrieval miss from context packing failure?
2. What makes an ablation “controlled”?
3. When is hit-rate@k misleading?
4. How would you explain a metric drop to a PM in two minutes?
5. What would you measure next after retrieval looks healthy?
6. How does this story connect to the RAG build in PS-01?
7. What would you refuse to put on a slide from this lab alone?

## Canonical Lessons

| Concept | Canonical Lesson | How this story uses it |
|---|---|---|
| Eval methodology | [`RET-10.01`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/01-Retrieval-Evaluation-Questions-and-Test-Queries.md) | primary |
| Labels / metrics | [`RET-10.02`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md) | primary |
| Failure triage | [`RET-11.01`](../../../docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/01-Retrieval-Failure-Taxonomy-and-Triage.md) | primary |
| Ranking mindset | [`RET-09.01`](../../../docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/01-Candidate-Scores-and-Relevance-Ordering.md) | primary |
| Dense / lexical / packing | RET-06.01, RET-05.01, LLM-06.02 | supporting |

## Related Artifacts

- Lab: [LAB-02](../../labs/RET/retrieval-evaluation-mini/)
- SD: [SD-04](../../system-design/SD-04-retrieval-generation-evaluation-system/) · [SD-01](../../system-design/SD-01-internal-rag-knowledge-assistant/)
- Build story: [PS-01](../PS-01-grounded-internal-policy-qa/)

## Notes / Non-goals

- Not a second RET-10 textbook · Not fabricated benchmark wins · Ceiling: **lab-scale**
