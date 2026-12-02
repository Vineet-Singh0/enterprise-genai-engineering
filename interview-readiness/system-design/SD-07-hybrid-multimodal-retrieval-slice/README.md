---
artifact_type: system-design
mode: design
sd_id: SD-07
title: Hybrid and Multimodal Retrieval Product Slice
domains: [RET, LLM, AIF]
canonical_lessons:
  primary: [RET-05.01, RET-06.01, RET-08.01, RET-08.02, AIF-05.01]
  supporting: [RET-07.01, RET-09.01, LLM-04.01, RET-03.01]
  reference_only: [RET-10.01, LLM-06.01, AIF-07.01]
concepts_applied:
  - Lexical vs dense complementarity
  - Candidate generation and fusion
  - Multimodal dense awareness without platform sprawl
difficulty: intermediate
estimated_time: 45-60 min
related_labs: [LAB-01]
interview_format: timed
---

# SD-07 — Hybrid and Multimodal Retrieval Product Slice

> **Mode:** design · Timed interview pack (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> Product **slice**: hybrid candidates + multimodal awareness — not a full media platform

## Problem / Users

A product search experience must handle:

- exact IDs, error codes, SKUs (lexical strength)
- paraphrased natural language (dense strength)
- occasional **image → similar docs/products** queries (multimodal awareness)

Today the team argues “vectors only” vs “Elasticsearch only.” Design a **hybrid candidate-generation** architecture with an honest multimodal boundary.

## Requirements

### Functional

- Produce a fused candidate set from ≥2 complementary retrievers (e.g. lexical + dense).
- Preserve traceability: which source contributed which candidate.
- Support metadata/query constraints (filters) without pretending filters are ranking.
- Multimodal: accept an image (or image+text) query path **when** compatible encoders exist; degrade clearly if not configured.
- Expose diagnostics: empty lexical vs empty dense vs fusion wipeouts.

### Non-functional

- Latency budget for interactive search (e.g. p95 < 300–800ms retrieval stage—pick and defend).
- Cost control on dense/multimodal encode.
- Evaluable: offline judgments per query class (exact, semantic, multimodal).

## Constraints and Assumptions

```text
Fusion ≠ ranking magic
Good retrieval ≠ good generated answer (LLM handoff)
Similarity ≠ relevance
Multimodal awareness ≠ full multimodal training/platform
```

**Assumptions:** text corpus primary; image queries are a slice (not video platform); ANN available for dense.

## Architecture

```text
Query (text | image | text+image)
  → query understanding (normalize, constraints)
  → parallel candidate generators
       ├─ Lexical / sparse (inverted index, BM25; optional learned-sparse later)
       └─ Dense (text and/or multimodal encoder → vector index)
  → fusion / combination (RRF / score-aware / constrained merge)
  → optional rerank (RET-09) on fused pool
  → results API  OR  pack for RAG generator (SD-01)
```

**Compatibility:** multimodal and text dense spaces must be intentionally aligned; dimension match alone is not enough (AIF-05 / RET-06).

## Data / Retrieval

- Lexical: analyzer discipline; Boolean/phrase/proximity when structure matters; learned sparse only with baseline evidence.
- Dense: pin embedding model/`space_id`; reindex on change.
- Fusion: define candidate depth per source; avoid double-counting duplicates.
- Chunking still matters for docs (RET-03)—hybrid doesn’t erase granularity choices.

## Model / LLM Layer

- If answers are generated, keep **retrieval vs generation** blame separate.
- Image captioning as a crutch is a product choice—say when you’d use caption→text lexical instead of true cross-modal embeddings.

## Tools / Orchestration

N/A unless search is behind an agent tool—then tool contract wraps this retrieval API.

## Evaluation

- Slice metrics: exact-ID queries, semantic paraphrases, filters+semantics, multimodal queries.
- Ablate: lexical-only, dense-only, fused; don’t declare fusion victory without slices.
- Multimodal: small labeled set; no fake SOTA claims.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Semantic queries fail lexical | Slice Recall | Add/tune dense |
| SKU queries fail dense | Slice Recall | Strengthen lexical / identifiers |
| Fusion hurts both | Ablation | Fix weights/depths; check dupes |
| Multimodal space mismatch | Quality cliff | Pin compatible encoders; block mixed |
| Treating ANN recall as relevance | Eval design | Separate approximation vs need |

## Security

- ACL filters apply to all generators before fusion output.
- User-uploaded images: malware scanning / size limits / retention policy (ops detail light).

## Cost / Latency

- Parallel generators buy recall for latency/cost—cap depths.
- Multimodal encode is expensive—cache, async gallery index, strict interactive limits.

## Scaling

- Breaks first: dense ANN + multimodal encode; lexical usually cheaper at scale for exact match.
- Levers: tiered retrieval (lexical prefilter → dense), approximate fusion depths, offline gallery embedding.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Dense-only | Paraphrase | Weak exact IDs | Conceptual corpora |
| Lexical-only | Exact terms | Vocabulary mismatch | Catalog/logs |
| Hybrid fusion | Complementarity | Complexity, tuning | Mixed query classes |
| Caption→text shortcut | Faster to ship | Caption errors | Low multimodal volume |
| True cross-modal encoders | Direct similarity | Cost, compatibility ops | Core image search |

## Interview Discussion Points

1. For which query classes is lexical still unbeatable?
2. How do you fuse candidates without comparing raw BM25 to cosine as “truth”?
3. Why can’t fusion fix a generator that never retrieved the doc?
4. What does embedding compatibility mean for multimodal?
5. When would you investigate learned sparse instead of jumping to vectors?
6. How do you keep “retrieval win” separate from “answer quality”?
7. What is your minimal multimodal v1 that isn’t a fake platform?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Lexical / inverted index | [`RET-05.01`](../../../docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/01-Term-Matching-and-Inverted-Indexes.md) | primary |
| Dense / compatibility | [`RET-06.01`](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md) | primary |
| Complementarity / fusion | [`RET-08.01`](../../../docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/01-Candidate-Generation-and-Retriever-Complementarity.md) · [`RET-08.02`](../../../docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/02-Retrieval-Fusion-and-Candidate-Combination.md) | primary |
| Representation learning | [`AIF-05.01`](../../../docs/02-AIF/AIF-05-Representation-Learning/01-Feature-Engineering-and-Representation-Learning.md) | primary — geometry≠truth |
| Query processing / ranking / embeddings / chunking | RET-07.01, RET-09.01, LLM-04.01, RET-03.01 | supporting |
| Eval / context / transformers | RET-10.01, LLM-06.01, AIF-07.01 | reference_only |

## Notes / Non-goals

- Not a full media lake / training curriculum. Not end-to-end RAG product (SD-01) though it can feed one.
- Related lab: [LAB-01](../../labs/RET-LLM/end-to-end-rag-mini/) (dense-first teaching path; hybrid is extension/reference).
