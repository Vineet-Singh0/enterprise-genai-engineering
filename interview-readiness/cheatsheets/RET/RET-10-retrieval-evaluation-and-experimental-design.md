---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - RET-10.01
  - RET-10.02
  - RET-10.03
  - RET-10.04
  - RET-10.README
concepts_recalled:
  - Evaluation questions and test queries
  - Relevance judgments and retrieval metrics
  - Baselines controlled experiments ablations
  - Reproducible benchmarks and reports
---

# Cheatsheet — RET-10 Retrieval Evaluation & Experimental Design

> **Mode:** compress · Does **not** implement retrievers or own agent behavioral eval (AGT-10)

## Chapter

`RET-10` — Retrieval Evaluation and Experimental Design

## Core Definition

- **Evaluation starts with questions**, not metrics: what claim must evidence support?
- **Relevance** is a query–document relationship under a rubric—not a document property.
- **Metrics** summarize judged ranked lists under stated assumptions (cutoff, binary threshold, pooling).
- **Experiments** need baselines, controlled interventions, and attribution hygiene.
- **Reports** must be reproducible: queries, judgments, configs, corpus snapshot, limitations.

## Mental Model

```text
Claim → queries/strata → judgments/rubric → metrics
→ baseline + controlled change → ablations if needed
→ reproducible report (what is / is not established)
```

Separate: relevance quality · candidate coverage · ANN fidelity · constraint correctness · downstream answer quality.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Workload vs coverage query selection | Production logs ≠ critical-scenario coverage |
| Binary vs graded relevance (+ threshold) | Threshold changes what Precision/MAP count |
| Unjudged ≠ non-relevant | Incomplete pools bias conclusions |
| Candidate recall vs ANN recall | Different failure modes (RET-08 / RET-06) |
| Offline metric lift vs production suitability | Ops/user behavior not fully captured offline |
| RET-10 methodology vs RET-11 diagnostics | Measure/compare ≠ triage/root-cause workflow |
| RET-10 vs AGT-10 | Retrieval evidence ≠ agent behavioral eval |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Broader query strata | Coverage of failure types | Cost; weaker “production average” claims |
| Graded + nDCG | Nuanced usefulness | Rubric/assessor cost and disagreement |
| Deep pooling | Better judgment coverage | System bias toward pooled methods |
| Multi-factor / factorial design | Interaction evidence | Confounds if weights/calibration uncontrolled |
| Online/shadow after offline | Real workload signal | Risk, noise, attribution difficulty |

## Common Failure Modes

- Picking a metric before stating the decision claim
- Treating logs as a complete, representative benchmark
- Comparing systems with different judgment policies/cutoffs
- Changing multiple components and claiming single-cause wins
- Reporting Recall@K lift when relevant docs never entered candidates (ownership: RET-08 assembly; RET-10 measurement)

## Interview Traps

- “Higher nDCG ⇒ ship” with no baseline, population, or ops guardrails
- Equating MRR improvement with recall improvement
- Using agent-eval language (AGT-10) for retrieval quality claims

## High-Value Interview Questions

1. What evaluation question are you answering, and which metric is fit for that claim?
2. How do incomplete judgments and pooling bias comparisons?
3. How would you ablate a hybrid channel without confounding fusion weights?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Eval questions / test queries | [`docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/01-Retrieval-Evaluation-Questions-and-Test-Queries.md`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/01-Retrieval-Evaluation-Questions-and-Test-Queries.md) | Compressed |
| Judgments / metrics | [`docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md) | Compressed |
| Baselines / experiments / ablations | [`docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/03-Baselines-Controlled-Experiments-and-Ablations.md`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/03-Baselines-Controlled-Experiments-and-Ablations.md) | Compressed |
| Reproducible report | [`docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/04-Reproducible-Retrieval-Benchmark-and-Report.md`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/04-Reproducible-Retrieval-Benchmark-and-Report.md) | Compressed |
| Boundaries | [`docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/README.md`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/README.md) | Boundaries |

## Notes

- Retriever internals → RET-05/06. Candidate assembly → RET-08. Ranking → RET-09. Failure triage → RET-11. Agent eval → AGT-10.
