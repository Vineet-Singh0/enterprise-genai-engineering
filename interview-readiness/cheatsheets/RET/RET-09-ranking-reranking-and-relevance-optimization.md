---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - RET-09.01
  - RET-09.02
  - RET-09.03
  - RET-09.README
concepts_recalled:
  - Candidate scores and relevance ordering
  - Reranking strategies and cross-encoders
  - Top-K decisions, ranking errors, and trade-offs
---

# Cheatsheet — RET-09 Ranking, Reranking & Relevance Optimization

> **Mode:** compress · Does **not** own candidate generation/fusion (RET-08), metric methodology (RET-10), or root-cause diagnosis (RET-11)

## Chapter

`RET-09` — Ranking, Reranking, and Relevance Optimization

## Core Definition

- **Ranking:** order the candidates already in hand. **Selection:** decide which ranked candidates are retained (final K or threshold).
- **Score = evidence, not truth.** Retrieval score, ranking score, relevance judgment, and calibrated probability are different things.
- **Bi-encoder:** query and document encoded independently (precomputable, scalable). **Cross-encoder:** query+document scored jointly (more expressive, costlier, applied to a small candidate set).
- **Depths:** candidate depth, reranking depth, final K serve different purposes.
- **Reranker contract:** reorders its input only; cannot recover absent candidates.

## Mental Model

```text
Candidates (given) → ranking signals → optional reranker
→ deterministic ordering (explicit tie-break) → select (fixed-K / threshold / hybrid)
→ result delivery
Missing candidate? → upstream (RET-08). Retrieved but low or cut? → ranking/selection.
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Candidate generation vs ranking | Ranking cannot recover a document never retrieved |
| Score magnitude vs ordering | Raw scores from different methods are not comparable |
| Normalization vs calibration | Min-max rescales; it doesn't establish probability or equivalence |
| Candidate depth vs reranking depth vs final K | Tune each by its own bottleneck |
| Duplicate IDs vs redundant content | Exact ID checks vs a content-level policy |
| Ranking determinism vs end-to-end reproducibility | Upstream and model changes still vary |
| Ranking behavior (RET-09) vs eval/diagnosis (RET-10/11) | Measure and root-cause elsewhere |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Add a cross-encoder reranker | Better pairwise relevance on a good pool | Latency, cost, truncation, model/version drift |
| Larger final K | Coverage, resilience | Noise, redundancy, bigger prompts |
| Threshold selection | Drops weak candidates | Zero results; score-scale dependence |
| Fixed-K | Predictable cost | Weak candidates when all scores low |
| Deeper reranking pool | Fixes more first-stage order errors | Cost scales with depth |

## Common Failure Modes

- Treating a score of 0.8 as 80% relevance
- Comparing lexical and dense scores directly
- Tuning ranking when the relevant item never entered the pool
- Implicit tie-breaking (input-order dependent)
- Boundary swaps near rank K changing the final set
- Truncation removing decisive evidence for the reranker
- Silent fallback hiding persistent reranker failure

## Interview Traps

- “Higher score always means more relevant”
- “Just raise K” or “always add a reranker”
- “Weights are percentages of relevance”
- “A deterministic selector makes the system reproducible”

## High-Value Interview Questions

1. Why can a correct ranking still give poor results?
2. When is a cross-encoder worth its cost?
3. Fixed-K versus threshold: which, and with what fallback?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Scores & ordering | [`docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/01-Candidate-Scores-and-Relevance-Ordering.md`](../../../docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/01-Candidate-Scores-and-Relevance-Ordering.md) | Compressed |
| Reranking & cross-encoders | [`docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/02-Reranking-Strategies-and-Cross-Encoders.md`](../../../docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/02-Reranking-Strategies-and-Cross-Encoders.md) | Compressed |
| Top-K & ranking errors | [`docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/03-Top-K-Decisions-Ranking-Errors-and-Trade-offs.md`](../../../docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/03-Top-K-Decisions-Ranking-Errors-and-Trade-offs.md) | Compressed |
| Scope boundaries | [`docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/README.md`](../../../docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/README.md) | Boundaries |

## Notes

- Candidate sets and fusion → RET-08. Formal metrics and experiments → RET-10. Failure diagnosis and optimization → RET-11.
