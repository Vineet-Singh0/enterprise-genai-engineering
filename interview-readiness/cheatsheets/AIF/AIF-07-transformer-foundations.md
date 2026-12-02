---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AIF-07.01
  - AIF-07.02
  - AIF-07.03
  - AIF-07.04
  - AIF-07.05
  - AIF-07.README
concepts_recalled:
  - Attention and self-attention
  - Multi-head attention and positional information
  - Transformer block and architecture families
  - Training, autoregressive inference, KV caching, and scaling intuition
---

# Cheatsheet — AIF-07 Transformer Foundations

> **Mode:** compress · Does **not** own embedding/similarity foundations (AIF-05), retrieval (RET), recurrent models (AIF-06), general training mechanics (AIF-04), LLM APIs/tokenization/decoding systems (LLM), or serving (PROD)

## Chapter

`AIF-07` — Transformer Foundations

## Core Definitions

- **Attention:** each position forms a weighted combination of value vectors; query–key compatibility sets the weights. **Self-attention:** all three come from the same sequence.
- **Multi-head attention:** several learned attention projections in parallel, concatenated and projected back.
- **Positional information:** supplied separately because attention alone does not encode order.
- **Transformer block:** attention, position-wise feed-forward, residual connections, normalization; blocks are stacked.
- **Masks:** constrain which positions may be attended (causal masking blocks future tokens).
- **Families:** encoder-only (bidirectional context), encoder-decoder (cross-attention to source), decoder-only (causal generation).
- **KV cache:** reuses past keys/values during generation, trading memory for repeated compute.

## Mental Model

```text
Token representations (+ position)
  → [attention mixes across positions → FFN transforms each position]
    with residual + normalization, repeated per block
  → output logits
Training: next-token targets in parallel (teacher forcing)
Inference: one token at a time, reusing the KV cache
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Attention heads vs layers | Parallel views vs repeated depth |
| Self- vs cross-attention | Within a sequence vs from another sequence |
| Training vs inference | Parallel with known targets vs sequential generation |
| Bidirectional vs causal access | Understanding inputs vs not seeing the future |
| Contextual representation vs retrieval embedding | Internal states ≠ the retrieval stack (AIF-05, RET) |
| Foundations vs LLM/PROD engineering | Mechanism vs APIs and serving |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Longer context | More usable information | Attention cost grows with length; memory, latency |
| More heads | More learned views | Not guaranteed specialists |
| KV cache | Faster generation | Memory growth |
| Bigger model | Capacity | Cost; returns not proportional |
| Decoder-only vs encoder-decoder | Simplicity vs source conditioning | Fit depends on task |

## Common Failure Modes

- Missing or wrong causal mask leaks future tokens in training
- Ignoring positional information
- Reading attention weights as full explanations
- Assuming scaling always improves quality
- Underestimating KV-cache memory at long contexts
- Mixing up training-time and inference-time behavior

## Interview Traps

- “Multi-head means each head learns a distinct concept”
- “Transformer embeddings are the retrieval system”
- “Attention is cheap because it is parallel”
- Re-teaching embeddings or RAG (AIF-05, RET)

## High-Value Interview Questions

1. How does teacher forcing differ from generation?
2. What does the KV cache save and cost?
3. Why do causal masks matter in training?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Attention | [`docs/02-AIF/AIF-07-Transformer-Foundations/01-Attention-and-Self-Attention.md`](../../../docs/02-AIF/AIF-07-Transformer-Foundations/01-Attention-and-Self-Attention.md) | Compressed |
| Multi-head / position | [`docs/02-AIF/AIF-07-Transformer-Foundations/02-Multi-Head-Attention-and-Positional-Encoding.md`](../../../docs/02-AIF/AIF-07-Transformer-Foundations/02-Multi-Head-Attention-and-Positional-Encoding.md) | Compressed |
| Block / information flow | [`docs/02-AIF/AIF-07-Transformer-Foundations/03-Transformer-Architecture-and-Information-Flow.md`](../../../docs/02-AIF/AIF-07-Transformer-Foundations/03-Transformer-Architecture-and-Information-Flow.md) | Compressed |
| Architecture families | [`docs/02-AIF/AIF-07-Transformer-Foundations/04-Encoder-Decoder-and-Decoder-Only-Architectures.md`](../../../docs/02-AIF/AIF-07-Transformer-Foundations/04-Encoder-Decoder-and-Decoder-Only-Architectures.md) | Compressed |
| Training / inference / scaling | [`docs/02-AIF/AIF-07-Transformer-Foundations/05-Transformer-Training-Inference-and-Scaling.md`](../../../docs/02-AIF/AIF-07-Transformer-Foundations/05-Transformer-Training-Inference-and-Scaling.md) | Compressed |
| Scope | [`docs/02-AIF/AIF-07-Transformer-Foundations/Readme.md`](../../../docs/02-AIF/AIF-07-Transformer-Foundations/Readme.md) | Boundaries |

## Notes

- Embeddings and similarity → AIF-05. Retrieval → RET. Decoding and inference systems → LLM-05. Serving, GPU, quantization → PROD.
