---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - RET-08.01
  - RET-08.02
  - RET-08.03
  - RET-08.README
concepts_recalled:
  - Candidate generation vs ranking
  - Retriever complementarity
  - Fusion methods
  - Candidate depth dedup coverage
---

# Cheatsheet — RET-08 Hybrid Retrieval & Candidate Generation

> **Mode:** compress · Does **not** re-teach lexical/dense internals or formal eval

## Chapter

`RET-08` — Hybrid Retrieval and Candidate Generation

## Core Definition

- **Candidate generation:** assemble a set of items for downstream ranking/use.
- **Hybrid retrieval:** combine multiple sources (often lexical + dense; sometimes structured/entity/graph) when complementarity is justified.
- **Fusion:** combine source outputs (rank-based or score-based) into one candidate set.
- **Coverage ≠ larger set:** more candidates is not more relevant candidates.

## Mental Model

```text
Sources (lexical / dense / other)
  → retrieve per source
  → fuse + dedupe + keep provenance
  → candidate set (depth/coverage trade-off)
  → handoff to ranking (RET-09)
```

**Boundary:** RET-08 decides *which candidates exist*; RET-09 decides *order*; RET-10 evaluates *quality claims*.

## Key Distinctions

| Distinction | Remember |
|---|---|
| Candidate gen vs final ranking | Ranker cannot recover missing candidates |
| Complementarity vs “add all sources” | Extra sources need unique useful candidates |
| Rank fusion (e.g., RRF) vs score fusion | Score fusion needs compatibility/normalization assumptions |
| Candidate recall vs ranking quality | Different failure modes |
| Coverage check vs RET-10 methodology | Small relevance evidence ≠ full benchmark design |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| More sources / larger depth | Potential coverage | Latency, cost, duplicates, ranking load |
| Cascades | Save work on easy queries | Miss complementary hits if early cut is harsh |
| Aggressive dedup | Cleaner set | Identity bugs / provenance loss |
| Hybrid always on | Simplicity | Paying fusion cost when one source suffices |

## Common Failure Modes

- Hybrid “wins” only by set size, not relevant coverage
- Assuming source scores are comparable
- Losing provenance after merge
- Tuning ranker when relevant docs never entered the candidate set
- Claiming recall improvement without relevance evidence

## Interview Traps

- “Hybrid always beats single retriever”
- Confusing RRF with learned reranking (RET-09)
- Using ANN recall language for candidate-generation coverage

## High-Value Interview Questions

1. When is a second source justified?
2. Why might score fusion be unsafe across retrievers?
3. How do you tell candidate-set failure from ranking failure?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Complementarity | [`docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/01-Candidate-Generation-and-Retriever-Complementarity.md`](../../../docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/01-Candidate-Generation-and-Retriever-Complementarity.md) | Compressed |
| Fusion | [`docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/02-Retrieval-Fusion-and-Candidate-Combination.md`](../../../docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/02-Retrieval-Fusion-and-Candidate-Combination.md) | Compressed |
| Depth / dedup / coverage | [`docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/03-Candidate-Depth-Deduplication-and-Coverage.md`](../../../docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/03-Candidate-Depth-Deduplication-and-Coverage.md) | Compressed |
| Boundaries | [`docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/README.md`](../../../docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/README.md) | Boundaries |

## Notes

- Lexical mechanics → RET-05; dense/ANN → RET-06; formal metrics/experiments → RET-10.
