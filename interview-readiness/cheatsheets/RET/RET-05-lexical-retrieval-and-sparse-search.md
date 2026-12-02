---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - RET-05.01
  - RET-05.02
  - RET-05.03
  - RET-05.README
concepts_recalled:
  - Lexical matching and inverted indexes
  - BM25 sparse scoring
  - Boolean, phrase/proximity, and learned sparse awareness
  - Lexical failure modes and tuning
---

# Cheatsheet — RET-05 Lexical Retrieval & Sparse Search

> **Mode:** compress · Does **not** own dense/hybrid/eval methodology

## Chapter

`RET-05` — Lexical Retrieval and Sparse Search

## Core Definition

- **Lexical retrieval:** find/rank documents using terms derived from text (exact tokens, identifiers, terminology).
- **Inverted index:** maps terms → postings (documents/positions) for candidate lookup.
- **Matching vs ranking:** first decide *who matches*; then score *who ranks higher*.
- **BM25:** practical sparse ranking with term frequency saturation (`k1`) and length normalization (`b`); raw scores are not calibrated probabilities.
- **Boolean retrieval:** explicit logical inclusion/exclusion (`AND`/`OR`/`NOT`); answers *who matches*, often before ranked scoring.
- **Phrase / proximity:** require term order, adjacency, or bounded distance—useful when lexical structure matters (docs, logs, legal text).
- **Learned sparse (awareness):** neural models (e.g. SPLADE-style) produce sparse term weights/expansions while staying in a sparse lexical retrieval shape; not automatic upgrade over a BM25 baseline.

## Mental Model

```text
Query text → analyze/tokenize → term lookup in inverted index
→ matching candidates → sparse score (e.g., BM25) → ranked list
Diagnose: analyzer/vocab mismatch vs scoring vs wrong stage (candidate vs rank)
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Candidate match vs relevance rank | A doc can match and still rank poorly |
| Analyzer bugs vs BM25 params | Fix tokenization before “tuning k1 forever” |
| Lexical (RET-05) vs dense (RET-06) | Exact terms vs semantic similarity |
| Lexical source vs hybrid fusion (RET-08) | Source behavior ≠ how sources combine |
| Small diagnostic checks vs RET-10 eval | Local traces ≠ controlled benchmarks |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Aggressive stemming/stopwords | Recall for variants | Break identifiers / over-merge |
| Phrase/proximity constraints | Precision | Miss paraphrases |
| Synonym expansion | Coverage | Noise / unintended matches |
| Higher `k1` / different `b` | Score shape change | Overfit anecdotes without validation |

## Common Failure Modes

- Vocabulary mismatch (query terms absent after analysis)
- Analyzer mismatch (query path ≠ index path)
- Identifier/token splitting destroys exact match
- Treating BM25 score gaps as absolute relevance truth
- Tuning ranking when the relevant doc never matched

## Interview Traps

- “BM25 is outdated; always use vectors”
- Confusing TF-IDF slogans with BM25 behavior
- Claiming “search is broken” without tracing analysis → postings → score

## High-Value Interview Questions

1. When is lexical retrieval preferable to dense retrieval?
2. How do you trace why a document failed to match?
3. What does changing `b` actually control?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Term matching / inverted indexes | [`docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/01-Term-Matching-and-Inverted-Indexes.md`](../../../docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/01-Term-Matching-and-Inverted-Indexes.md) | Compressed |
| Sparse scoring / BM25 | [`docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/02-Sparse-Scoring-and-BM25-Behavior.md`](../../../docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/02-Sparse-Scoring-and-BM25-Behavior.md) | Compressed |
| Failures & tuning | [`docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/03-Lexical-Use-Cases-Failure-Modes-and-Tuning.md`](../../../docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/03-Lexical-Use-Cases-Failure-Modes-and-Tuning.md) | Compressed |
| Scope boundaries | [`docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/Readme.md`](../../../docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/Readme.md) | Boundaries |

## Notes

- Formal metrics → RET-10. Hybrid assembly → RET-08. Dense/ANN → RET-06.
