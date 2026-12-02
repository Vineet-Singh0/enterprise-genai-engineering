---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - RET-04.01
  - RET-04.02
  - RET-04.03
  - RET-04.README
concepts_recalled:
  - Searchable representations and index structures
  - Index lifecycle, freshness, and consistency
  - Workload-driven index design trade-offs
---

# Cheatsheet — RET-04 Retrieval Representations & Indexing

> **Mode:** compress · Does **not** own lexical scoring (RET-05), vector/ANN mechanics (RET-06), or evaluation methodology (RET-10)

## Chapter

`RET-04` — Retrieval Representations and Indexing

## Core Definition

- **Searchable representation:** content or attributes prepared for a retrieval operation (terms, metadata fields, vectors).
- **Index:** a structure organizing searchable entries for lookup/candidate discovery; entries map to **retrieval-unit IDs**.
- **Invariant:** every searchable entry stays correctly associated with the unit it represents.
- **Index = derived state**, not the source of truth.
- **Freshness:** delay from source change to verified search visibility through the real retrieval path.

## Mental Model

```text
Source doc → retrieval unit → representations (term / metadata / vector)
→ index entries keyed to unit ID → candidate IDs → resolve to content + source

Lifecycle: expected state → build → validate → publish → reconcile
Design: workload → hard constraints → feasible designs → controlled comparison → decision record
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Representation vs index organization | Choosing what is searchable does not choose the structure |
| Candidate discovery vs relevance ranking | Found ≠ best |
| Indexing job success vs searchable correctness | Entries can be missing, stale, or mis-associated |
| Per-record vs corpus-level consistency | A per-record flow cannot claim snapshot consistency |
| Index cleanup vs access revocation | Async cleanup is not immediate revocation |
| Eligibility (hard) vs relevance (preference) | Faster or higher-scoring designs cannot break mandatory constraints |
| Index design (RET-04) vs algorithm depth | BM25 → RET-05; ANN tuning → RET-06 |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Incremental refresh | Lower visibility delay, less work | Retry/replace/delete bugs |
| Full rebuild | Simple reconciliation against a boundary | Resource cost, still needs safe publication |
| Pre-filter vs post-filter | Candidate budget usefulness vs engine-dependent behavior | Too few eligible results; assumed efficiency |
| Extra representations | Search performance, coverage | Storage, build and maintenance cost |
| Second retrieval path | Possible recall gain | Latency, duplicate candidates, complexity |

## Common Failure Modes

- Dropped information in the representation (an index cannot recover it)
- Index entry points to the wrong unit ID
- v2 never retired (both visible) or v2 removed before v3 ready (gap)
- Partial or interrupted build accepted as complete
- Deletion issued but unverified; failed cleanup unreconciled
- Benchmarking on an unrepresentative corpus or ignoring tail latency

## Interview Traps

- “We picked a vector DB, so the index design is done”
- “The indexing API returned 200, so it's searchable”
- “A search filter is our authorization layer”
- “Rerank to fix candidate gaps”

## High-Value Interview Questions

1. What is the difference between a representation and an index?
2. How do you verify an update is actually searchable?
3. How would you choose between two index designs?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Representations & structures | [`docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/01-Searchable-Representations-and-Index-Structures.md`](../../../docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/01-Searchable-Representations-and-Index-Structures.md) | Compressed |
| Lifecycle & consistency | [`docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/02-Index-Lifecycle-Freshness-and-Consistency.md`](../../../docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/02-Index-Lifecycle-Freshness-and-Consistency.md) | Compressed |
| Design trade-offs | [`docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/03-Index-Design-and-Engineering-Trade-offs.md`](../../../docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/03-Index-Design-and-Engineering-Trade-offs.md) | Compressed |
| Scope boundaries | [`docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/Readme.md`](../../../docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/Readme.md) | Boundaries |

## Notes

- Corpus lifecycle → RET-02. Unit design → RET-03. Lexical → RET-05. Dense/ANN → RET-06. Fusion → RET-08. Controlled evaluation → RET-10.
