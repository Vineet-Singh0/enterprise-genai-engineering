---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AIF-06.01
  - AIF-06.02
  - AIF-06.03
  - AIF-06.README
concepts_tested:
  - Sequential data, order, context, and sequence tasks
  - Recurrent networks, hidden state, and LSTM gating
  - Recurrent limitations and the motivation for attention
---

# Interview Set — Sequence Modeling (AIF-06)

> **Mode:** test · Canonical teaching remains in AIF-06  
> General gradient/training mechanics (AIF-04), embeddings (AIF-05), and attention/transformer mechanics (AIF-07) are referenced only.

## Source Note

- **Reasoning questions** authored for interview readiness from lesson concepts.
- Emphasizes what recurrence preserves and loses, and why limits motivated attention—without teaching attention itself.

---

## Q1 — Why

### Question
Why does order matter in sequential data, and what does a bag-of-words representation lose?

### Expected Answer
When relationships between elements affect the task, the same elements in a different order can mean something different. Bag-of-words keeps counts but discards order, so negation, sequence of events, or word dependencies can be lost. Choose the representation by the information the task requires. Trade-off: bag-of-words is cheap and often strong for topic signals, but it systematically erases order-dependent meaning (negation, event order, local syntax).
Misconception: “order only matters for text.” Decision cue: if swapping order changes the label, you need an order-aware model—not a bag representation dressed up as sequence modeling.

### What the Interviewer Is Testing
Order-aware problem framing.

### Common Weak Answer
“Order only matters for text.”

### Canonical Lesson
- ID: `AIF-06.01`
- Path: `docs/02-AIF/AIF-06-Sequence-Modeling/01-Sequential-Data-and-Language-Sequences.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q2 — Comparison

### Question
Distinguish next-step prediction, sequence classification, and sequence-to-sequence tasks.

### Expected Answer
Next-step prediction forecasts the next element; sequence classification (sequence-to-one) assigns a label to the whole sequence; sequence-to-sequence transforms an input sequence into an output sequence. They differ in inputs, outputs, and what context the model needs. Trade-off: calling every sequence problem “prediction” hides whether you need next-step, sequence-label, or seq2seq outputs—and thus the wrong loss/architecture.
Misconception: treating all sequence problems as “prediction.” Decision cue: name the input/output shapes first; that taxonomy drives architecture and loss choices more cleanly than calling everything NLP.

### What the Interviewer Is Testing
Task taxonomy.

### Common Weak Answer
Treating all sequence problems as “prediction.”

### Canonical Lesson
- ID: `AIF-06.01`
- Path: `docs/02-AIF/AIF-06-Sequence-Modeling/01-Sequential-Data-and-Language-Sequences.md`

### Difficulty
`junior`

### Tags
- type: `comparison`
- origin: `new-ir`

---

## Q3 — Failure Analysis

### Question
Batches of variable-length sequences are padded. What can go wrong?

### Expected Answer
Padded positions can be treated as real content, distorting predictions, losses, or summaries. Padding must be handled correctly—ignored or masked—so alignment for batching does not change meaning. The trade-off of padding is efficient batching versus careful mask discipline: without masks, pad tokens leak into loss and pooling and silently skew short-sequence metrics.
Misconception: “padding is just formatting.” Decision cue: verify that loss and attention/pooling ignore pad tokens; if metrics look oddly good or bad on short sequences, inspect pad handling first.

### What the Interviewer Is Testing
Practical sequence-handling care.

### Common Weak Answer
“Padding is just formatting.”

### Canonical Lesson
- ID: `AIF-06.01`
- Path: `docs/02-AIF/AIF-06-Sequence-Modeling/01-Sequential-Data-and-Language-Sequences.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q4 — Definition

### Question
How does an RNN process a sequence, and why are its parameters shared across steps?

### Expected Answer
At each step the hidden state is computed from the current input and the previous state. The same parameters are reused at every position, so one set handles variable-length sequences without a separate parameter set per position. The state carries learned information forward but is not perfect memory. Trade-off: shared-parameter recurrence handles variable length compactly but the hidden state is a lossy summary—not lossless memory of the full history.
Misconception: “it remembers everything seen so far.” Decision cue: describe recurrence as shared-parameter state updates; do not claim lossless memory when discussing long histories.

### What the Interviewer Is Testing
Core recurrent mechanism.

### Common Weak Answer
“It remembers everything seen so far.”

### Canonical Lesson
- ID: `AIF-06.02`
- Path: `docs/02-AIF/AIF-06-Sequence-Modeling/02-Recurrent-Neural-Networks-and-LSTMs.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `new-ir`

---

## Q5 — How

### Question
What is backpropagation through time, and why does it create gradient problems on long sequences?

### Expected Answer
BPTT applies backpropagation through the unrolled recurrent steps. Gradients pass through many repeated transformations, so they can shrink (vanishing) and weaken learning of distant dependencies, or grow (exploding) and destabilize training. General gradient-flow mechanics are AIF-04; here the point is that recurrence lengthens the chain. Trade-off: unrolling longer histories for BPTT exposes more long-range signal while lengthening the gradient chain that can vanish or explode (general gradient mechanics → AIF-04).
Misconception: “RNNs forget because they’re old.” Decision cue: when long-range learning fails, inspect gradient flow across time before declaring the architecture obsolete.

### What the Interviewer Is Testing
Linking recurrence to gradient behavior.

### Common Weak Answer
“RNNs forget because they’re old.”

### Canonical Lesson
- ID: `AIF-06.02`
- Path: `docs/02-AIF/AIF-06-Sequence-Modeling/02-Recurrent-Neural-Networks-and-LSTMs.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `new-ir`

---

## Q6 — Why

### Question
What problem do LSTM gates and the cell state address, and what do they not solve?

### Expected Answer
They regulate retention and update: the forget gate controls what is kept, the input gate controls candidate updates, and the output gate controls what is exposed as hidden state. The gated cell-state path improves long-range learning relative to a vanilla RNN. LSTMs still process steps sequentially and do not eliminate every long-dependency or cost limitation. Trade-off: LSTM gates improve long-range learning vs vanilla RNNs but keep sequential cost and do not erase every long-dependency failure—evaluate residual limits honestly.
Misconception: “LSTMs solve long-term memory.” Decision cue: credit gates for better gradient pathways, then still evaluate sequential cost and residual long-range failures honestly.

### What the Interviewer Is Testing
Mechanism and honest limits.

### Common Weak Answer
“LSTMs solve long-term memory.”

### Canonical Lesson
- ID: `AIF-06.02`
- Path: `docs/02-AIF/AIF-06-Sequence-Modeling/02-Recurrent-Neural-Networks-and-LSTMs.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q7 — Trade-off

### Question
When would you still choose an RNN or LSTM over an attention-based model?

### Expected Answer
Streaming, low-latency, small-footprint, or resource-constrained workloads may suit recurrent state, which stays compact as the sequence grows. Attention brings its own memory and compute costs that grow with context. Decide from workload requirements and measured evaluation, not fashion. Trade-off: attention buys parallel long-range access at growing memory/compute cost; recurrence keeps bounded state for streaming when measured quality is adequate.
Misconception: “recurrent models are obsolete.” Decision cue: if you need online updates with bounded state and measured quality is adequate, keep recurrence; move to attention when long-range access or parallelism dominate the requirements.

### What the Interviewer Is Testing
Requirements-driven architecture choice.

### Common Weak Answer
“Recurrent models are obsolete.”

### Canonical Lesson
- ID: `AIF-06.03`
- Path: `docs/02-AIF/AIF-06-Sequence-Modeling/03-Attention-Motivation-and-Sequential-Limitations.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `new-ir`

---

## Q8 — Why

### Question
Name the main limitations of recurrent sequence processing that motivated attention.

### Expected Answer
Information must pass through every recurrent step; a single state must serve many future needs (a bottleneck); long-range dependencies are hard to learn; gradients vanish or explode; and steps depend on each other, limiting parallelism across positions. Attention offers more direct access between positions, at its own cost. Ownership: state recurrence bottlenecks and parallelism limits here as motivation; Q/K/V multi-head mechanics belong to AIF-07, not an AIF-06 deep dive.
Misconception: describing queries, keys, and values here. Decision cue: state these limitations as motivation, then hand the attention mechanism itself to AIF-07.

### What the Interviewer Is Testing
Motivation for the next architecture, not its mechanics.

### Common Weak Answer
Describing queries, keys, and values.

### Canonical Lesson
- ID: `AIF-06.03`
- Path: `docs/02-AIF/AIF-06-Sequence-Modeling/03-Attention-Motivation-and-Sequential-Limitations.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q9 — Definition / Misconception

### Question
Distinguish context availability from context utilization. Why does it matter?

### Expected Answer
Having earlier information in the input or state does not mean the model uses it. A model can have the context yet fail to learn or exploit the dependency. Diagnose whether the problem is access, learning (gradients), data, or representation before changing architecture. Trade-off: expanding the context window adds access without guaranteeing utilization; if the signal is present but unused, fix learning/data before swapping architecture.
Misconception: “a longer context window fixes it.” Decision cue: measure whether distant signals affect predictions; if access exists but utilization fails, fix learning or data before blindly expanding context or swapping architectures.

### What the Interviewer Is Testing
Separating access from learning.

### Common Weak Answer
“A longer context window fixes it.”

### Canonical Lesson
- ID: `AIF-06.01` / `AIF-06.03`
- Path: `docs/02-AIF/AIF-06-Sequence-Modeling/03-Attention-Motivation-and-Sequential-Limitations.md`

### Difficulty
`senior`

### Tags
- type: `definition`
- origin: `new-ir`

---

## Q10 — Scenario

### Question
An event-history model misses dependencies across long histories. Before proposing a new architecture, what do you check?

### Expected Answer
Verify data quality and ordering, how sequences are truncated or padded, training stability (gradient behavior), and whether the dependencies exist and matter in labels. Measure against workload requirements—latency, memory. Only then weigh an attention-based alternative. Trade-off: architecture shopping before data/order/pad/gradient checks often replaces a solvable training bug with a heavier model that still misses the dependency.
Misconception: “switch to the newest architecture.” Decision cue: exhaust data, masking, and training diagnostics; if long-range signal is real and still unused under a healthy train, then consider architectural change.

### What the Interviewer Is Testing
Measure before replacing.

### Common Weak Answer
“Switch to the newest architecture.”

### Canonical Lesson
- ID: `AIF-06.03`
- Path: `docs/02-AIF/AIF-06-Sequence-Modeling/03-Attention-Motivation-and-Sequential-Limitations.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q11 — Architecture / Boundary

### Question
You are asked to walk through queries, keys, values and multi-head attention in a sequence-modeling interview. How do you scope your answer?

### Expected Answer
AIF-06 covers why recurrence is limited and why attention became attractive. The attention mechanism, multi-head attention, positional encoding, and transformer internals belong to AIF-07. State the motivation here and hand off the mechanism there; general gradient mechanics sit with AIF-04. Ownership: give the limitation story in AIF-06, then hand Q/K/V, multi-head, positional encoding, and transformer internals to AIF-07 (gradients to AIF-04).
Misconception: trying to teach the full transformer inside a recurrence answer. Decision cue: give the limitation story, name the handoff, and invite the interviewer to AIF-07 for Q/K/V mechanics.

### What the Interviewer Is Testing
AIF-06 ↔ AIF-07 boundary.

### Common Weak Answer
Trying to teach the full transformer inside a recurrence answer.

### Canonical Lesson
- ID: `AIF-06.README`
- Path: `docs/02-AIF/AIF-06-Sequence-Modeling/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`
