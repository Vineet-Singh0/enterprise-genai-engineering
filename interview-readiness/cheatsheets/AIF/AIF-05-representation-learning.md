---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AIF-05.01
  - AIF-05.02
  - AIF-05.03
  - AIF-05.04
  - AIF-05.README
concepts_recalled:
  - Feature engineering vs representation learning
  - Distributed representations and embeddings
  - Representation spaces dimensionality and similarity
  - Distance metrics and representation quality
---

# Cheatsheet — AIF-05 Representation Learning

> **Mode:** compress · Does **not** own dense retrieval systems (RET-06), LLM embedding APIs (LLM-04), or transformer internals (AIF-07)

## Chapter

`AIF-05` — Representation Learning

## Core Definition

- **Representation:** how real-world objects become model-usable inputs; choice constrains what can be learned.
- **Feature engineering vs representation learning:** hand-designed features vs features/embeddings learned from data under an objective.
- **Embedding / distributed representation:** object ↔ vector; dimensions usually lack simple human labels.
- **Representation space:** geometry (magnitude, direction, dimensionality) shapes similarity.
- **Similarity/distance:** dot product, cosine, Euclidean, etc.—task- and scaling-sensitive; proximity ≠ factual equality or causality.
- **Representation quality:** judged by task relevance and failure modes, not “looks clustered.”

## Mental Model

```text
Raw object → engineered features and/or learned embedding
  → vector in a space (dim / norm / direction)
  → choose similarity or distance for the task
  → evaluate quality & failure modes
Downstream (RET/LLM) applies these vectors — does not redefine the foundation
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Engineered features vs learned reps | Different construction & failure modes |
| Dense vs sparse reps | Information packing / interpretability trade-offs |
| Cosine vs Euclidean | Direction vs magnitude-sensitive geometry |
| Geometric nearness vs meaning/truth | Neighbors can be wrong for the task |
| AIF-05 foundations vs RET retrieval systems | Similarity math ≠ ANN indexes / RAG pipelines |
| AIF-05 vs LLM-04 embedding interfaces | Concept ≠ model embedding API/contract |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Higher dimensionality | Capacity | Noise, cost, harder estimation |
| Normalize for cosine | Focus on direction | Discards magnitude signal you may need |
| Learned embeddings | Task-adapted features | Opaque dims; bias; objective mismatch |
| Hand-crafted features | Controllable/auditable | Labor; miss latent structure |
| One metric for all tasks | Simplicity | Wrong geometry for the decision |

## Common Failure Modes

- Treating embedding neighbors as ground-truth facts
- Mixing unnormalized vectors with magnitude-sensitive metrics
- Reusing embeddings trained for one objective on another without validation
- Calling “vector DB recall” a representation-quality proof (RET owns retrieval eval pieces)
- Assuming dimension *i* has a named semantic feature

## Interview Traps

- “Cosine similarity measures meaning”
- “Embeddings replace feature engineering always”
- Explaining RAG/ANN internals as if AIF-05 owns them
- Formula dumping without task/metric fit

## High-Value Interview Questions

1. When prefer cosine over Euclidean distance?
2. Why doesn’t nearby in embedding space imply causal or factual equivalence?
3. How do you judge representation quality for a task?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Feature eng vs representation learning | [`docs/02-AIF/AIF-05-Representation-Learning/01-Feature-Engineering-and-Representation-Learning.md`](../../../docs/02-AIF/AIF-05-Representation-Learning/01-Feature-Engineering-and-Representation-Learning.md) | Compressed |
| Embeddings | [`docs/02-AIF/AIF-05-Representation-Learning/02-Distributed-Representations-and-Embeddings.md`](../../../docs/02-AIF/AIF-05-Representation-Learning/02-Distributed-Representations-and-Embeddings.md) | Compressed |
| Spaces / similarity | [`docs/02-AIF/AIF-05-Representation-Learning/03-Representation-Spaces-Dimensionality-and-Similarity.md`](../../../docs/02-AIF/AIF-05-Representation-Learning/03-Representation-Spaces-Dimensionality-and-Similarity.md) | Compressed |
| Distance / quality | [`docs/02-AIF/AIF-05-Representation-Learning/04-Distance-Metrics-and-Representation-Quality.md`](../../../docs/02-AIF/AIF-05-Representation-Learning/04-Distance-Metrics-and-Representation-Quality.md) | Compressed |
| Boundaries | [`docs/02-AIF/AIF-05-Representation-Learning/Readme.md`](../../../docs/02-AIF/AIF-05-Representation-Learning/Readme.md) | Boundaries |

## Notes

- ML eval protocols/metrics → AIF-03. Transformers → AIF-07. Dense retrieval/ANN → RET-06. Embedding systems in LLMs → LLM-04.
