---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AIF-07.01
  - AIF-07.02
  - AIF-07.03
  - AIF-07.04
  - AIF-07.05
  - AIF-07.README
concepts_tested:
  - Attention and self-attention
  - Multi-head attention and positional information
  - Transformer block and architecture families
  - Training, autoregressive inference, KV caching, and scaling intuition
---

# Interview Set — Transformer Foundations (AIF-07)

> **Mode:** test · Canonical teaching remains in AIF-07  
> Embedding/similarity foundations (AIF-05), retrieval (RET), recurrence (AIF-06), general training mechanics (AIF-04), LLM engineering, and serving (PROD) are referenced only.

## Source Note

- **Reasoning questions** authored for interview readiness from lesson concepts.
- Emphasizes information flow, training versus inference, and cost intuition—not implementation detail.

---

## Q1 — Definition

### Question
Explain attention in terms of queries, keys, and values.

### Expected Answer
Each position forms a query, compared with keys of positions it may attend to. Those compatibility scores are normalized into weights, which combine value vectors into a context-aware output. Queries and keys determine the weights; values supply the information. In self-attention all three come from the same sequence.

### What the Interviewer Is Testing
Core mechanism in plain terms.

### Common Weak Answer
“Attention finds the important words.”

### Canonical Lesson
- ID: `AIF-07.01`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/01-Attention-and-Self-Attention.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `new-ir`

---

## Q2 — Why

### Question
Why are attention scores scaled before the softmax, and why not trust attention weights as a full explanation?

### Expected Answer
Scaling keeps score magnitudes from growing with dimension, which would push softmax toward saturated, near one-hot weights. Weights show how values were combined in one operation, not the model’s whole reasoning; heads, layers, and later transformations also shape outputs.

### What the Interviewer Is Testing
Mechanism intuition and interpretability caution.

### Common Weak Answer
“Scaling is a normalization detail” / “weights explain the answer.”

### Canonical Lesson
- ID: `AIF-07.01`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/01-Attention-and-Self-Attention.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q3 — Comparison

### Question
What does multi-head attention add over single-head attention, and how does it differ from adding layers?

### Expected Answer
Multiple heads use separate learned projections to compute attention in parallel, then concatenate and project the results. They offer multiple learned views but not guaranteed specialists. Layers repeat transformations in depth; heads operate side by side within a layer.

### What the Interviewer Is Testing
Heads versus depth.

### Common Weak Answer
“Each head learns a different concept.”

### Canonical Lesson
- ID: `AIF-07.02`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/02-Multi-Head-Attention-and-Positional-Encoding.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `new-ir`

---

## Q4 — Why

### Question
Why does a transformer need positional information, and what are the main options?

### Expected Answer
Attention alone compares content and does not inherently encode order, so shuffled tokens would look alike. Positional signals fix that: fixed sinusoidal, learned absolute embeddings, or relative approaches that encode relationships between positions. Choices affect length handling and behavior at long context.

### What the Interviewer Is Testing
Order handling in attention.

### Common Weak Answer
“Transformers read left to right.”

### Canonical Lesson
- ID: `AIF-07.02`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/02-Multi-Head-Attention-and-Positional-Encoding.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q5 — How

### Question
Walk through one transformer block and the role of each part.

### Expected Answer
Attention mixes information across permitted positions; the position-wise feed-forward network transforms each position’s features with shared parameters; residual connections give direct additive paths; normalization stabilizes activations and training. Blocks stack to repeatedly refine representations at higher cost.

### What the Interviewer Is Testing
Information flow through components.

### Common Weak Answer
“Attention does everything; the rest is plumbing.”

### Canonical Lesson
- ID: `AIF-07.03`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/03-Transformer-Architecture-and-Information-Flow.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `new-ir`

---

## Q6 — Failure Analysis

### Question
A decoder trained for next-token prediction scores surprisingly well, then fails at generation. What mask-related bug could explain it?

### Expected Answer
Missing or incorrect causal masking lets positions see future target tokens during training—information leakage—so training looks easy but generation, which has no future, collapses. Verify mask correctness and target alignment.

### What the Interviewer Is Testing
Masks as information-flow constraints.

### Common Weak Answer
“It’s overfitting.”

### Canonical Lesson
- ID: `AIF-07.03`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/03-Transformer-Architecture-and-Information-Flow.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q7 — Comparison

### Question
Compare encoder-only, encoder-decoder, and decoder-only architectures, and how you would choose.

### Expected Answer
Encoder-only uses bidirectional context to build input representations; encoder-decoder encodes a source then generates with cross-attention to it; decoder-only uses causal attention for autoregressive generation. Choose from the task’s information-access needs, sequence lengths, and compute/latency constraints; architecture and training objective go together.

### What the Interviewer Is Testing
Requirement-driven selection.

### Common Weak Answer
“Decoder-only is simply the modern one.”

### Canonical Lesson
- ID: `AIF-07.04`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/04-Encoder-Decoder-and-Decoder-Only-Architectures.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `new-ir`

---

## Q8 — Definition

### Question
What is cross-attention and when is it used?

### Expected Answer
Cross-attention lets one sequence draw on another: in encoder-decoder models, decoder queries attend to encoder outputs, conditioning generation on the source. It differs from self-attention, which mixes information within one sequence.

### What the Interviewer Is Testing
Self- versus cross-attention.

### Common Weak Answer
Treating cross-attention as another name for multi-head attention.

### Canonical Lesson
- ID: `AIF-07.04`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/04-Encoder-Decoder-and-Decoder-Only-Architectures.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `new-ir`

---

## Q9 — Why

### Question
Why can training process many positions in parallel while generation is sequential?

### Expected Answer
In training with teacher forcing, the true tokens are known, so causal masking lets all positions be predicted at once. At inference, each next token depends on the previously chosen one, so generation proceeds token by token. Training objective and generation procedure are different regimes.

### What the Interviewer Is Testing
Training versus inference.

### Common Weak Answer
“The model is faster at training because of GPUs.”

### Canonical Lesson
- ID: `AIF-07.05`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/05-Transformer-Training-Inference-and-Scaling.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q10 — Trade-off

### Question
What does the KV cache save, what does it cost, and who owns the serving details?

### Expected Answer
It reuses previously computed keys and values so earlier tokens are not recomputed at each step, speeding generation, at the price of memory that grows with sequence length and concurrency. AIF-07 owns the intuition; serving and memory management are PROD, and decoding behavior is LLM-05.

### What the Interviewer Is Testing
Cost intuition with correct scoping.

### Common Weak Answer
“It makes the model faster for free.”

### Canonical Lesson
- ID: `AIF-07.05`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/05-Transformer-Training-Inference-and-Scaling.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `new-ir`

---

## Q11 — Engineering Judgment

### Question
Does a longer context window or a bigger model reliably improve a product, and what grows with each?

### Expected Answer
Not reliably. Standard full attention scales poorly with sequence length in compute and memory, hurting latency; model size adds capacity and cost with diminishing, non-proportional returns. Decide with task-quality measurements and workload constraints, not parameter counts.

### What the Interviewer Is Testing
Scaling realism.

### Common Weak Answer
“Bigger is always better.”

### Canonical Lesson
- ID: `AIF-07.05`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/05-Transformer-Training-Inference-and-Scaling.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `new-ir`

---

## Q12 — Architecture / Boundary

### Question
A candidate says “transformers produce embeddings, so that is how semantic retrieval works.” How do you separate the concerns?

### Expected Answer
AIF-07 owns how a transformer builds contextual representations internally. Embedding meaning, geometry, and similarity are AIF-05; retrieval pipelines and ranking are RET. Do not re-teach embeddings inside transformer answers or claim internal states equal a retrieval system.

### What the Interviewer Is Testing
AIF-07 ↔ AIF-05/RET boundary.

### Common Weak Answer
Explaining vector search as part of attention.

### Canonical Lesson
- ID: `AIF-07.README`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q13 — Architecture / Boundary

### Question
You are asked how to quantize, batch, and serve a transformer at scale. What do you cover from AIF-07, and what do you defer?

### Expected Answer
From AIF-07: why generation is sequential, what attention and the KV cache cost in compute and memory. Defer GPU optimization, quantization, serving, and reliability to PROD, and model APIs, tokenization, and decoding systems to LLM.

### What the Interviewer Is Testing
Foundations versus production scope.

### Common Weak Answer
Improvising serving advice from foundations alone.

### Canonical Lesson
- ID: `AIF-07.README`
- Path: `docs/02-AIF/AIF-07-Transformer-Foundations/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`
