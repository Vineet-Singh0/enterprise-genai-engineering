---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - RET-06.01
  - RET-06.02
  - RET-06.03
  - RET-06.README
concepts_recalled:
  - Dense retrieval
  - Embedding compatibility
  - Exact vs ANN search
  - Multimodal awareness and LLM answer-quality handoff
  - Vector search diagnostics
---

# Cheatsheet — RET-06 Dense Retrieval & Vector Search

> **Mode:** compress · Does **not** own hybrid fusion (RET-08), ranking (RET-09), formal eval (RET-10), or LLM generation (LLM-05/06)

## Chapter

`RET-06` — Dense Retrieval and Vector Search

## Core Definition

- **Dense retrieval:** encode queries and documents into continuous vectors; retrieve by similarity in that space.
- **Compatibility:** query and document encoders (or shared encoder modes) must produce comparable vectors for the same embedding space.
- **Exact NN:** returns true nearest neighbors (quality reference).
- **ANN:** approximates neighbors for speed/scale; quality must be checked against exact search when claims matter.
- **Multimodal awareness:** dense retrieval is not inherently text-only—other modalities can be embedded when encoders and training support a comparable space; full multimodal systems stay out of scope here.

## Mental Model

```text
Query → encode → vector q
Corpus → encode → vectors D
Retrieve → top-k by sim(q, D)
Diagnose → quality vs latency vs resources (vs exact reference when using ANN)
```

## Key Distinctions

- **Similarity ≠ relevance** (task/context still decide usefulness).
- **ANN recall ≠ relevance recall** (index approximation vs information need).
- **Dense retrieval vs LLM answer quality:** retrieval chooses which evidence enters the candidate/context set; the LLM decides how that evidence becomes an answer—**good retrieval ≠ guaranteed good answer** (generation → LLM).
- **Representation learning theory (AIF-05)** ≠ **retrieval system behavior (RET-06)**.
- Hybrid fusion / ranking / formal eval belong to **RET-08 / RET-09 / RET-10**, not here.

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Exact search | Reference quality | Cost/latency at scale |
| ANN | Speed / scale | Silent neighbor misses |
| Larger k | Coverage | Latency, noise, downstream cost |
| Stronger/larger embedder | Potential quality | Cost, drift, ops burden |

## Common Failure Modes

- Query/document embedding **space mismatch**
- Stale or inconsistently encoded corpus
- ANN params that look “fast” but destroy neighbor quality
- Tuning on the wrong signal (latency up while relevance flat)

## Interview Traps

- Saying “we use vectors” without naming **compatibility** and **eval reference**
- Treating ANN settings as universal; they are workload-specific
- Confusing dense retrieval wins with end-to-end RAG answer quality

## High-Value Interview Questions

1. When would lexical retrieval beat dense retrieval?
2. How do you validate an ANN index against exact search?
3. What evidence justifies changing embedding model vs index params?

## Canonical Lessons

| Concept | Canonical Lesson | How this sheet uses it |
|---|---|---|
| Dense retrieval & embedding compatibility | [`docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md) | Compressed definition |
| Exact vs ANN | [`docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/02-Exact-Search-Approximate-Search-and-ANN.md`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/02-Exact-Search-Approximate-Search-and-ANN.md) | Trade-off table |
| Tuning & diagnostics | [`docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/03-Vector-Search-Tuning-and-Dense-Retrieval-Diagnostics.md`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/03-Vector-Search-Tuning-and-Dense-Retrieval-Diagnostics.md) | Failure modes |
| Chapter scope | [`docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/README.md`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/README.md) | Boundaries vs RET-07/08/09/10 |

## Notes / Nuance Pointers

- Keep claims measurable: compare configurations with a defined reference (often exact search for ANN).
- Representation geometry → AIF-05. Answer generation / context use → LLM. Hybrid / ranking / eval methodology → RET-08/09/10.
- For methodology depth, go to RET-10 — do not expand this sheet into an eval textbook.
