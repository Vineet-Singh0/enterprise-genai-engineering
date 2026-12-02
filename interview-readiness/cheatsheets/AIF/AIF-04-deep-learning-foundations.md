---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AIF-04.01
  - AIF-04.02
  - AIF-04.03
  - AIF-04.04
  - AIF-04.05
  - AIF-04.06
  - AIF-04.README
concepts_recalled:
  - Neurons, multilayer networks, and forward propagation
  - Activation and loss functions
  - Backpropagation and gradient flow
  - Optimization, regularization, and training failure diagnosis
---

# Cheatsheet — AIF-04 Deep Learning Foundations

> **Mode:** compress · Does **not** own generalization protocols (AIF-03), embedding geometry (AIF-05), recurrent models (AIF-06), or attention/transformers (AIF-07)

## Chapter

`AIF-04` — Deep Learning Foundations

## Core Definitions

- **Neuron / perceptron:** weighted sum plus bias, then an activation; a single perceptron draws only a linear boundary.
- **Multilayer network:** composed parameterized transformations; **forward propagation** evaluates them input to prediction.
- **Activation:** nonlinearity between layers; without it, stacked layers collapse to one affine map.
- **Loss:** training objective measuring prediction–target mismatch; must match output and target semantics.
- **Backpropagation:** chain rule over the computational graph yielding gradients; it does **not** update parameters.
- **Optimizer:** uses gradients, learning rate, and batches to update parameters.
- **Regularization / hyperparameters:** constrain complexity / configure training, chosen by controlled experiments.

## Mental Model

```text
Input → layers (affine + activation) → output → loss
  ← backprop gradients ←
  → optimizer update → repeat
Diagnose: data → forward pass → loss → gradients → updates → validation
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Parameters vs activations vs hyperparameters | Learned / intermediate / configured |
| Gradient computation vs parameter update | Backprop vs optimizer |
| Optimization failure vs overfitting | Different curve patterns, different fixes |
| Activation vs loss | Layer behavior vs training objective |
| Training loss vs real-world success | Objective is a proxy |
| AIF-04 vs AIF-07 | Generic networks vs attention architecture |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Deeper / wider network | Capacity | Cost, instability, overfit |
| Higher learning rate | Faster early progress | Oscillation or divergence |
| Regularization | Better generalization | Underfitting if excessive |
| Adaptive optimizer | Easier tuning | Not a substitute for diagnosis |
| Gradient clipping | Stability | Can mask upstream problems |

## Common Failure Modes

- Wrong output activation or loss for the target type
- Vanishing gradients (slow early layers) or exploding gradients (unstable updates)
- Dead units from saturating or zero-gradient regions
- Learning rate too high (diverge) or too low (stagnate)
- Label errors, preprocessing mismatch, leakage blamed on the optimizer
- Changing many settings at once

## Interview Traps

- “Backprop updates the weights”
- “More training fixes a representation limit”
- “Adam solves training problems”
- Re-teaching cross-validation (AIF-03) or attention (AIF-07)

## High-Value Interview Questions

1. Loss won't decrease—what is your diagnosis order?
2. How do you tell overfitting from an optimization failure?
3. Why is nonlinearity essential?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Neurons / perceptrons | [`docs/02-AIF/AIF-04-Deep-Learning-Foundations/01-Neural-Network-Intuition-and-Perceptrons.md`](../../../docs/02-AIF/AIF-04-Deep-Learning-Foundations/01-Neural-Network-Intuition-and-Perceptrons.md) | Compressed |
| Multilayer / forward | [`docs/02-AIF/AIF-04-Deep-Learning-Foundations/02-Multilayer-Networks-and-Forward-Propagation.md`](../../../docs/02-AIF/AIF-04-Deep-Learning-Foundations/02-Multilayer-Networks-and-Forward-Propagation.md) | Compressed |
| Activation / loss | [`docs/02-AIF/AIF-04-Deep-Learning-Foundations/03-Activation-and-Loss-Functions.md`](../../../docs/02-AIF/AIF-04-Deep-Learning-Foundations/03-Activation-and-Loss-Functions.md) | Compressed |
| Backpropagation | [`docs/02-AIF/AIF-04-Deep-Learning-Foundations/04-Backpropagation-and-Gradient-Flow.md`](../../../docs/02-AIF/AIF-04-Deep-Learning-Foundations/04-Backpropagation-and-Gradient-Flow.md) | Compressed |
| Optimization | [`docs/02-AIF/AIF-04-Deep-Learning-Foundations/05-Optimization-and-Training-Dynamics.md`](../../../docs/02-AIF/AIF-04-Deep-Learning-Foundations/05-Optimization-and-Training-Dynamics.md) | Compressed |
| Regularization / failures | [`docs/02-AIF/AIF-04-Deep-Learning-Foundations/06-Regularization-Hyperparameters-and-Failure-Modes.md`](../../../docs/02-AIF/AIF-04-Deep-Learning-Foundations/06-Regularization-Hyperparameters-and-Failure-Modes.md) | Compressed |
| Scope | [`docs/02-AIF/AIF-04-Deep-Learning-Foundations/Readme.md`](../../../docs/02-AIF/AIF-04-Deep-Learning-Foundations/Readme.md) | Boundaries |

## Notes

- Evaluation protocols → AIF-03. Embeddings → AIF-05. RNN/LSTM → AIF-06. Attention/transformers → AIF-07. Serving and monitoring → PROD.
