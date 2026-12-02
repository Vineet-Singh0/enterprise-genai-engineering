---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - LLM-04.01
  - LLM-04.02
  - LLM-04.03
  - LLM-04.04
  - LLM-04.05
  - LLM-04.06
  - LLM-04.README
concepts_recalled:
  - Embedding lookup and matrices
  - Parameter counts and tensor shapes
  - How embeddings are learned
  - Representation flow, hidden states, weight tying
  - Geometry limits and internal vs retrieval embeddings
---

# Cheatsheet — LLM-04 Embedding Systems in Language Models

> **Mode:** compress · Does **not** own tokenization (LLM-03), general representation learning (AIF-05), transformer internals (AIF-07), or retrieval embeddings/vector search (RET)

## Chapter

`LLM-04` — Embedding Systems in Language Models

## Core Definition

- **Embedding lookup:** a token ID indexes a row of a learned embedding matrix to give an input vector.
- **Shapes:** matrix \((V,d)\); parameters \(V \times d\); raw storage ≈ \(V \times d \times b\) bytes; batch output commonly \((B,L,d)\).
- **Parameters vs activations:** the table is a parameter tensor; lookup outputs are activations.
- **Learning:** embedding rows are trainable; gradients have the matrix’s shape; used rows receive signal; a gradient is not a guaranteed update.
- **Representation flow:** input embeddings (+ positional information) → hidden states → output projection → logits (scores, not probabilities).
- **Weight tying:** input and output embedding weights may be shared or separate—verify per architecture.
- **Geometry:** magnitude vs direction; cosine similarity vs Euclidean distance answer different questions.
- **Internal vs retrieval embeddings:** both are vectors, but roles and training differ.

## Mental Model

```text
token ID → embedding row (V,d) → (B,L,d) → [+ position] → contextual hidden states
        → output projection → logits (vocab-sized)
Inspect real tensor shapes at component boundaries; don't infer from assumptions
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Token ID vs embedding vector | ID identifies; vector is learned |
| Input embedding vs contextual hidden state | Entry point ≠ endpoint of computation |
| Parameter count vs storage vs runtime memory | Different quantities |
| Embedding dim vs hidden width | Equal only in some designs |
| Cosine vs Euclidean | Direction vs direction+magnitude |
| Internal LM embeddings vs retrieval embeddings (RET) | Not interchangeable because both are vectors |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Larger vocabulary \(V\) | Potentially shorter sequences | More embedding parameters/storage |
| Larger \(d\) | More representational width | More parameters/memory |
| Tied input/output weights | Fewer parameters | Constrains design; check actual model |
| Normalization before comparing | Reduces magnitude effects | Changes what is being compared |
| Nearest-neighbor inspection | Quick exploration | Not proof of quality |

## Common Failure Modes

- Treating ID proximity as semantic similarity
- Confusing \((V,d)\) with \((B,L,d)\) and miscounting parameters
- Out-of-range IDs: indexing behavior differs across libraries—validate explicitly
- Assuming padding is automatically ignored by every operation
- Reading meaning into single embedding dimensions
- Assuming equal dimensionality implies compatible embeddings

## Interview Traps

- “Embedding table = the model’s understanding”
- “High cosine similarity proves semantic equivalence”
- “Logits are probabilities”
- “Embedding dimension always equals hidden size”
- Explaining attention internals or vector search (AIF-07 / RET)

## High-Value Interview Questions

1. Derive the embedding matrix shape and parameter count; estimate storage under a stated precision.
2. How are embedding parameters learned, and how do input embeddings differ from hidden states?
3. Why isn’t a plausible nearest-neighbor list evidence of embedding quality?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Lookup / shapes | [`01`](../../../docs/03-LLM/LLM-04-Embedding-Systems-in-Language-Models/01-From-Token-IDs-to-Learned-Embeddings.md) · [`02`](../../../docs/03-LLM/LLM-04-Embedding-Systems-in-Language-Models/02-Embedding-Matrices-Parameters-and-Tensor-Shapes.md) | Compressed |
| Learning | [`03`](../../../docs/03-LLM/LLM-04-Embedding-Systems-in-Language-Models/03-How-Embedding-Representations-Are-Learned.md) | Compressed |
| Representation flow | [`04`](../../../docs/03-LLM/LLM-04-Embedding-Systems-in-Language-Models/04-Embeddings-in-Model-Architecture-and-Representation-Flow.md) | Compressed |
| Geometry / inspection | [`05`](../../../docs/03-LLM/LLM-04-Embedding-Systems-in-Language-Models/05-Embedding-Geometry-Interpretation-and-Quality.md) · [`06`](../../../docs/03-LLM/LLM-04-Embedding-Systems-in-Language-Models/06-Inspecting-Embedding-Systems-in-Practice.md) | Compressed |
| Scope | [`Readme.md`](../../../docs/03-LLM/LLM-04-Embedding-Systems-in-Language-Models/Readme.md) | Boundaries |

## Notes

- Tokenization → LLM-03. General representation spaces → AIF-05. Attention/positional foundations → AIF-07. Output decoding/generation → LLM-05. Retrieval embeddings, vector search → RET.
