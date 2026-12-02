---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AIF-06.01
  - AIF-06.02
  - AIF-06.03
  - AIF-06.README
concepts_recalled:
  - Sequential data, order, context, and sequence tasks
  - Recurrent networks, hidden state, and LSTM gating
  - Recurrent limitations and the motivation for attention
---

# Cheatsheet — AIF-06 Sequence Modeling

> **Mode:** compress · Does **not** own general gradient/training mechanics (AIF-04), embeddings (AIF-05), or attention equations, multi-head attention, positional encoding, transformer internals (AIF-07)

## Chapter

`AIF-06` — Sequence Modeling

## Core Definitions

- **Sequential data:** ordered elements where position and context can change meaning.
- **Sequence tasks:** next-step prediction, sequence classification (sequence-to-one), sequence-to-sequence.
- **RNN:** carries a **hidden state** updated from the current input and prior state, reusing the same parameters at every step.
- **BPTT:** gradients flow backward through the unrolled steps; long chains invite vanishing or exploding gradients.
- **LSTM:** adds a cell state with forget, input, and output gates to regulate retention and update.
- **Attention motivation:** recurrence forces information through a single evolving state; attention gives more direct access (taught in AIF-07).

## Mental Model

```text
x1 → [state] → x2 → [state] → x3 → … → output(s)
   state = compressed, lossy memory of the past
Limits: bottleneck, distant dependencies, gradient decay, step-by-step compute
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Context available vs context used | A model can have information and still fail to use it |
| Hidden state vs perfect memory | State is learned and lossy |
| Information access vs gradient learning | Two separate long-range challenges |
| Sequence-to-one vs sequence-to-sequence | Different outputs and uses |
| Padding vs real content | Padded positions must be handled correctly |
| AIF-06 motivation vs AIF-07 mechanism | Why attention vs how it works |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| RNN | Simple, streaming-friendly, small footprint | Weak long-range learning; sequential compute |
| LSTM | Better retention and gradient pathway | More parameters; still sequential |
| Bag-of-words | Simple, cheap | Loses order |
| Attention-based | Direct access; parallelism across positions | Memory and compute costs |
| Swap architecture | Possible quality gain | Untested vs a diagnosed data or training issue |

## Common Failure Modes

- Discarding order that the task needs
- Padding not masked or handled
- Assuming the hidden state remembers everything
- Gradient decay across very long sequences
- Treating LSTM as a cure for every dependency
- Changing architecture before diagnosing data and training

## Interview Traps

- “LSTMs solve long-range dependencies”
- “Attention is always better than recurrence”
- “Longer context means the model uses it”
- Explaining queries/keys/values here (AIF-07)

## High-Value Interview Questions

1. What does a hidden state keep, and what does it lose?
2. What does the LSTM cell state fix, and what remains?
3. When might you still choose a recurrent model?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Sequential data | [`docs/02-AIF/AIF-06-Sequence-Modeling/01-Sequential-Data-and-Language-Sequences.md`](../../../docs/02-AIF/AIF-06-Sequence-Modeling/01-Sequential-Data-and-Language-Sequences.md) | Compressed |
| RNN / LSTM | [`docs/02-AIF/AIF-06-Sequence-Modeling/02-Recurrent-Neural-Networks-and-LSTMs.md`](../../../docs/02-AIF/AIF-06-Sequence-Modeling/02-Recurrent-Neural-Networks-and-LSTMs.md) | Compressed |
| Attention motivation | [`docs/02-AIF/AIF-06-Sequence-Modeling/03-Attention-Motivation-and-Sequential-Limitations.md`](../../../docs/02-AIF/AIF-06-Sequence-Modeling/03-Attention-Motivation-and-Sequential-Limitations.md) | Compressed |
| Scope | [`docs/02-AIF/AIF-06-Sequence-Modeling/Readme.md`](../../../docs/02-AIF/AIF-06-Sequence-Modeling/Readme.md) | Boundaries |

## Notes

- Neural training mechanics → AIF-04. Embeddings → AIF-05. Attention and transformers → AIF-07. LLM inference → LLM. Serving → PROD.
