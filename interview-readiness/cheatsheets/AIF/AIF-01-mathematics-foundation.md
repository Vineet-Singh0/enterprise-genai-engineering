---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AIF-01.01
  - AIF-01.02
  - AIF-01.03
  - AIF-01.04
  - AIF-01.05
  - AIF-01.06
  - AIF-01.07
  - AIF-01.README
concepts_recalled:
  - Functions, algebra, exponents and logarithms
  - Probability and statistics for reasoning under uncertainty
  - Vectors, matrices, shapes, and linear transformations
  - Derivatives, gradients, and optimization intuition
---

# Cheatsheet — AIF-01 Mathematics Foundation

> **Mode:** compress · Does **not** own ML algorithms or evaluation (AIF-03), backpropagation (AIF-04), embedding similarity (AIF-05), or transformer computation (AIF-07)

## Chapter

`AIF-01` — Mathematics Foundation

## Core Definition

- **Function:** a rule mapping each allowed input to exactly one output; domain = allowed inputs, range = produced outputs.
- **Exponent / logarithm:** exponentiation multiplies by a factor repeatedly; a log recovers the exponent (the inverse question).
- **Probability:** language for uncertainty over well-defined events; conditioning narrows the situation, Bayes' rule reverses a conditional.
- **Statistics:** summarize observed data and reason from a sample to a population, including variability and bias.
- **Vector / matrix / shape:** ordered values / rectangular values / the dimensions that decide which operations are valid.
- **Gradient:** the vector of partial derivatives; the negative gradient is a local direction of decrease.
- **Optimization:** searching parameter values that improve an objective.

## Mental Model

```text
Quantity → function (mapping)
  → uncertainty: probability (model) / statistics (data)
  → numbers as vectors and matrices (check shapes first)
  → objective → derivative/gradient → update → check behavior
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| P(A given B) vs P(B given A) | Base rates make them very different |
| Independence vs “no visible link” | Independence is a precise condition |
| Mean vs median | Outliers move the mean more |
| Correlation vs causation | Association does not show intervention effect |
| Valid shape vs correct meaning | Multiplication can succeed on mis-arranged data |
| Gradient vs update | Direction information vs step chosen with a learning rate |
| AIF-01 dot product vs AIF-05 similarity | Operation vs semantic interpretation |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Summary statistic | Compact view | Hides shape, outliers, subgroups |
| Larger sample | Less sampling noise | Does not fix sampling bias |
| Log scale | Tames wide ranges, stabilizes arithmetic | Needs positive inputs; harder to read |
| Larger step size | Faster progress | Overshoot or divergence |
| Simple formula | Interpretable | May miss nonlinear relationships |

## Common Failure Modes

- Ignoring domain restrictions (division by zero, log of non-positive)
- Confusing a conditional with its reverse; ignoring the base rate
- Reading correlation as cause
- Shape or axis mix-ups that still “run”
- Trusting an average without checking spread or outliers
- Assuming gradient descent always finds the global minimum

## Interview Traps

- “A bigger sample removes bias”
- “Positive test means high probability of the condition”
- “Dot product means semantic similarity” (AIF-05 owns that)
- “Backpropagation is just calculus” (AIF-04 owns the mechanism)
- Drifting into regression or classifier training (AIF-03)

## High-Value Interview Questions

1. How does a base rate change the meaning of a positive screening result?
2. When is the mean misleading, and what do you check instead?
3. How do you debug a shape mismatch versus a silent semantic error?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Functions | [`docs/02-AIF/AIF-01-Mathematics-Foundation/01-Functions-and-Graphs.md`](../../../docs/02-AIF/AIF-01-Mathematics-Foundation/01-Functions-and-Graphs.md) | Compressed |
| Algebra / logs | [`docs/02-AIF/AIF-01-Mathematics-Foundation/02-Algebra-Exponents-and-Logarithms.md`](../../../docs/02-AIF/AIF-01-Mathematics-Foundation/02-Algebra-Exponents-and-Logarithms.md) | Compressed |
| Probability | [`docs/02-AIF/AIF-01-Mathematics-Foundation/03-Probability-Fundamentals.md`](../../../docs/02-AIF/AIF-01-Mathematics-Foundation/03-Probability-Fundamentals.md) | Compressed |
| Statistics | [`docs/02-AIF/AIF-01-Mathematics-Foundation/04-Statistics-Fundamentals.md`](../../../docs/02-AIF/AIF-01-Mathematics-Foundation/04-Statistics-Fundamentals.md) | Compressed |
| Linear algebra | [`docs/02-AIF/AIF-01-Mathematics-Foundation/05-Linear-Algebra-Foundations.md`](../../../docs/02-AIF/AIF-01-Mathematics-Foundation/05-Linear-Algebra-Foundations.md) | Compressed |
| Vectors / matrices | [`docs/02-AIF/AIF-01-Mathematics-Foundation/06-Vectors-Matrices-and-Operations.md`](../../../docs/02-AIF/AIF-01-Mathematics-Foundation/06-Vectors-Matrices-and-Operations.md) | Compressed |
| Optimization | [`docs/02-AIF/AIF-01-Mathematics-Foundation/07-Optimization-and-Calculus-Intuition.md`](../../../docs/02-AIF/AIF-01-Mathematics-Foundation/07-Optimization-and-Calculus-Intuition.md) | Compressed |
| Scope | [`docs/02-AIF/AIF-01-Mathematics-Foundation/Readme.md`](../../../docs/02-AIF/AIF-01-Mathematics-Foundation/Readme.md) | Boundaries |

## Notes

- Learning, generalization, metrics → AIF-03. Backpropagation and training dynamics → AIF-04. Embedding similarity → AIF-05. Attention computation → AIF-07.
