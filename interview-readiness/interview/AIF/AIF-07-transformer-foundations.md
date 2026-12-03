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
Each position forms a query, compared with keys of positions it may attend to. Those compatibility scores are normalized into weights, which combine value vectors into a context-aware output. Queries and keys determine the weights; values supply the information. In self-attention all three come from the same sequence. Trade-off: slogan-level “attention finds important words” skips the Q/K/V mechanism that actually produces weights and combines values—and that mechanism is what you debug.
Misconception: “attention finds the important words” without the Q/K/V mechanism. Decision cue: explain the three roles first; only then discuss which positions are allowed to attend under masking.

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
Scaling keeps score magnitudes from growing with dimension, which would push softmax toward saturated, near one-hot weights and weaken useful soft combinations. Weights show how values were combined in one operation, not the model’s whole reasoning; heads, layers, and later transformations also shape outputs. Trade-off: reading one attention map as a full explanation overstates what a single softmax combination shows across heads, layers, and later transforms.
Misconception: treating scaling as a minor normalization detail or treating weights as a complete explanation. Decision cue: mention scale-for-stability, then refuse to over-interpret a single attention map as the model’s full decision process.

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
Multiple heads use separate learned projections to compute attention in parallel, then concatenate and project the results. They offer multiple learned views but not guaranteed specialists. Layers repeat transformations in depth; heads operate side by side within a layer. Trade-off: adding heads widens parallel subspaces inside a block; adding layers deepens the stack—confusing them misdiagnoses capacity and specialization claims.
Misconception: “each head learns a different concept” as a certainty. Decision cue: describe heads as parallel subspaces within a block; do not confuse width-of-attention with depth-of-stacking.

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
Attention alone compares content and does not inherently encode order, so shuffled tokens would look alike. Positional signals fix that: fixed sinusoidal encodings, learned absolute embeddings, or relative approaches that encode relationships between positions. Choices affect length handling and behavior at long context. Trade-off: content-only attention is permutation-invariant; without positional signals, order-sensitive tasks cannot rely on the model “reading left to right.”.
Misconception: “transformers read left to right” by default. Decision cue: if order matters for the task, name how position is injected; do not assume content attention alone preserves sequence order.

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
Attention mixes information across permitted positions; the position-wise feed-forward network transforms each position’s features with shared parameters; residual connections give direct additive paths; normalization stabilizes activations and training. Blocks stack to repeatedly refine representations at higher cost. Trade-off: stacking blocks multiplies capacity and compute; treating FFN/residuals/norms as optional plumbing understates how depth and stability actually work.
Misconception: “attention does everything; the rest is plumbing.” Decision cue: describe the block as attend → transform → residual/norm, and note that depth multiplies both capacity and compute.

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
Missing or incorrect causal masking lets positions see future target tokens during training—information leakage—so training looks easy but generation, which has no future, collapses. The mechanism of the bug is train-time access that inference never has. Verify mask correctness and target alignment. Trade-off: missing causal masks inflate train metrics via future leakage that generation never has—so audit masks before adding capacity or data.
Misconception: calling it plain overfitting. Decision cue: if train metrics are unrealistically high for next-token prediction, audit causal masks before changing capacity or data volume.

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
Encoder-only uses bidirectional context to build input representations; encoder-decoder encodes a source then generates with cross-attention to it; decoder-only uses causal attention for autoregressive generation. Choose from the task’s information-access needs, sequence lengths, and compute/latency constraints; architecture and training objective go together. Trade-off: decoder-only is not universally “modern best”; bidirectional encoding, conditioned generation, and open-ended autoregression need different access patterns and objectives.
Misconception: “decoder-only is simply the modern one.” Decision cue: pick by whether you need bidirectional encoding, conditioned generation from a source, or open-ended autoregression—and match the training objective to that access pattern.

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
Cross-attention lets one sequence draw on another: in encoder-decoder models, decoder queries attend to encoder outputs, conditioning generation on the source. It differs from self-attention, which mixes information within one sequence. Trade-off: calling every multi-head block “cross-attention” erases the encoder-conditioned path that encoder-decoder generation depends on.
Misconception: treating cross-attention as another name for multi-head attention. Decision cue: if generation must condition on a separate encoded source, explain cross-attention; if everything is one causal stream, stay with decoder-only self-attention.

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
In training with teacher forcing, the true tokens are known, so causal masking lets all positions be predicted at once. At inference, each next token depends on the previously chosen one, so generation proceeds token by token. Training objective and generation procedure are different regimes. Trade-off: equating training throughput with generation latency confuses teacher-forced parallel prediction with autoregressive decode that must wait on prior tokens.
Misconception: “the model is faster at training because of GPUs” as the whole explanation. Decision cue: separate teacher-forced parallel training from autoregressive decode; do not expect training throughput patterns to describe generation latency.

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
It reuses previously computed keys and values so earlier tokens are not recomputed at each step, speeding generation, at the price of memory that grows with sequence length and concurrency. AIF-07 owns the intuition; serving and memory management are PROD, and decoding behavior is LLM-05. Ownership: explain KV-cache compute-vs-memory intuition in AIF-07; serving/memory management → PROD; decoding behavior → LLM-05—do not invent ops recipes here.
Misconception: “it makes the model faster for free.” Decision cue: explain the compute-vs-memory trade-off here, then hand ops and memory management to PROD rather than inventing serving guidance from foundations alone.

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
Not reliably. Standard full attention scales poorly with sequence length in compute and memory, hurting latency; model size adds capacity and cost with diminishing, non-proportional returns. Decide with task-quality measurements and workload constraints, not parameter counts. Trade-off: longer context and bigger models raise compute/memory and latency with non-guaranteed quality lift—measure under real budgets before expanding either.
Misconception: “bigger is always better.” Decision cue: measure quality under real latency/memory budgets; expand context or size only when evidence shows lift that clears those costs.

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
AIF-07 owns how a transformer builds contextual representations internally. Embedding meaning, geometry, and similarity are AIF-05; retrieval pipelines and ranking are RET. Do not re-teach embeddings inside transformer answers or claim internal states equal a retrieval system. Ownership: AIF-07 owns contextual transformer mechanics; embedding geometry/quality → AIF-05; retrieval pipelines/ranking → RET—do not teach vector search as attention.
Misconception: explaining vector search as part of attention. Decision cue: acknowledge transformers can emit vectors, then hand geometry/quality to AIF-05 and retrieval systems to RET.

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
From AIF-07: why generation is sequential, and what attention and the KV cache cost in compute and memory. Defer GPU optimization, quantization, serving, and reliability to PROD, and model APIs, tokenization, and decoding systems to LLM. Ownership: cover sequential generation and attention/KV-cache cost intuition here; quantization, batching, serving, and reliability → PROD; APIs/decoding systems → LLM.
Misconception: improvising serving advice from foundations alone. Decision cue: give the compute/memory intuition, then explicitly hand off implementation and ops to PROD/LLM rather than guessing deployment recipes.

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
