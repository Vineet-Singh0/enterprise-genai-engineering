---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AIF-04.01
  - AIF-04.02
  - AIF-04.03
  - AIF-04.04
  - AIF-04.05
  - AIF-04.06
  - AIF-04.README
concepts_tested:
  - Neurons, multilayer networks, and forward propagation
  - Activation and loss functions
  - Backpropagation and gradient flow
  - Optimization, regularization, and training failure diagnosis
---

# Interview Set — Deep Learning Foundations (AIF-04)

> **Mode:** test · Canonical teaching remains in AIF-04  
> Generalization protocols (AIF-03), embeddings (AIF-05), recurrent models (AIF-06), and attention/transformers (AIF-07) are referenced only.

## Source Note

- **Reasoning questions** authored for interview readiness from lesson concepts.
- Emphasizes mechanism-to-symptom reasoning and disciplined diagnosis.

---

## Q1 — Why

### Question
Why can a single perceptron not represent XOR, and why doesn't more training help?

### Expected Answer
A perceptron has a linear decision boundary, and XOR is not linearly separable. This is a representational limit, not an optimization problem, so more training cannot fix it. Adding layers with nonlinear activations changes what the model can represent.

### What the Interviewer Is Testing
Representation versus training.

### Common Weak Answer
“It needs more epochs or data.”

### Canonical Lesson
- ID: `AIF-04.01`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/01-Neural-Network-Intuition-and-Perceptrons.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q2 — Why

### Question
Why does a deep network need nonlinear activations?

### Expected Answer
Stacked linear layers collapse into one affine transformation, no matter the depth. Nonlinear activations let layers compose into functions a single affine map cannot express. Depth without nonlinearity adds cost, not capability.

### What the Interviewer Is Testing
Core mechanism understanding.

### Common Weak Answer
“Activations make the output between 0 and 1.”

### Canonical Lesson
- ID: `AIF-04.02`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/02-Multilayer-Networks-and-Forward-Propagation.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q3 — Definition

### Question
Distinguish parameters, activations, and hyperparameters, and explain what forward propagation computes.

### Expected Answer
Parameters (weights, biases) are learned; activations are intermediate layer outputs for a given input; hyperparameters configure the model or training. Forward propagation evaluates layers in dependency order to produce a prediction, with tensor shapes aligned at each step. Inference uses fixed parameters.

### What the Interviewer Is Testing
Vocabulary and the training/inference distinction.

### Common Weak Answer
Calling every number in the model a “weight.”

### Canonical Lesson
- ID: `AIF-04.02`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/02-Multilayer-Networks-and-Forward-Propagation.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `new-ir`

---

## Q4 — Engineering Judgment

### Question
How do you choose an output activation and loss for binary, multiclass, and regression targets?

### Expected Answer
Match them to target semantics: sigmoid with binary cross-entropy for binary or independent labels; softmax with categorical cross-entropy for mutually exclusive classes; a regression loss such as MSE for numeric targets. Prefer numerically stable implementations that accept raw scores. The loss is a proxy, so validate against the real goal.

### What the Interviewer Is Testing
Output–objective compatibility.

### Common Weak Answer
Defaulting to softmax and cross-entropy for everything.

### Canonical Lesson
- ID: `AIF-04.03`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/03-Activation-and-Loss-Functions.md`

### Difficulty
`mid`

### Tags
- type: `engineering-judgment`
- origin: `new-ir`

---

## Q5 — Trade-off

### Question
What are the practical downsides of ReLU, sigmoid, and tanh as hidden activations?

### Expected Answer
ReLU is simple but has a zero-gradient region that can leave units inactive. Sigmoid and tanh saturate, shrinking gradients; tanh is zero-centered but still saturates. Choice affects gradient flow, so tie it to observed training behavior rather than habit.

### What the Interviewer Is Testing
Linking activation behavior to gradients.

### Common Weak Answer
“ReLU is always best.”

### Canonical Lesson
- ID: `AIF-04.03`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/03-Activation-and-Loss-Functions.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `new-ir`

---

## Q6 — Definition / Misconception

### Question
What does backpropagation do, and what does it not do?

### Expected Answer
It applies the chain rule over the computational graph to compute gradients of the loss with respect to intermediate values and parameters. It does not update parameters; the optimizer does that using the gradients. Separating the two helps locate failures.

### What the Interviewer Is Testing
Gradient computation versus update.

### Common Weak Answer
“Backprop updates the weights.”

### Canonical Lesson
- ID: `AIF-04.04`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/04-Backpropagation-and-Gradient-Flow.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `new-ir`

---

## Q7 — Failure Analysis

### Question
How do vanishing and exploding gradients show up, and what do you do about each?

### Expected Answer
Vanishing: early layers learn very slowly as signals shrink. Exploding: unstable updates, huge loss, numerical failures. Monitor layer-wise gradient and update magnitudes; consider initialization, activation choice, and gradient clipping for explosion. Treat clipping as a mitigation, not a root-cause fix.

### What the Interviewer Is Testing
Symptom-to-cause reasoning.

### Common Weak Answer
“Lower the learning rate and hope.”

### Canonical Lesson
- ID: `AIF-04.04`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/04-Backpropagation-and-Gradient-Flow.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q8 — Trade-off

### Question
How do learning rate, batch size, momentum/Adam, and initialization influence training?

### Expected Answer
Learning rate sets update scale: too high oscillates or diverges, too low stagnates. Mini-batches trade update noise against efficiency. Momentum and adaptive optimizers smooth or rescale updates. Initialization affects activation scale and gradient flow. Change one factor at a time and read curves.

### What the Interviewer Is Testing
Optimization intuition without tool-chasing.

### Common Weak Answer
“Just use Adam.”

### Canonical Lesson
- ID: `AIF-04.05`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/05-Optimization-and-Training-Dynamics.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `new-ir`

---

## Q9 — Debugging

### Question
Training loss plateaus high in one run, and in another training loss is low but validation loss rises. How do you tell these failures apart and respond?

### Expected Answer
The first is underfitting or an optimization problem: check learning rate, initialization, gradients, data/label sanity, capacity. The second is overfitting: add regularization, early stopping, more or better data. Use train and validation curves as evidence; AIF-03 owns the protocol that makes the validation signal trustworthy.

### What the Interviewer Is Testing
Separating optimization from generalization.

### Common Weak Answer
Applying dropout to every problem.

### Canonical Lesson
- ID: `AIF-04.06`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/06-Regularization-Hyperparameters-and-Failure-Modes.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q10 — Comparison

### Question
Compare weight decay, dropout, early stopping, and augmentation: when would you pick each?

### Expected Answer
Weight decay discourages large parameter magnitudes; dropout masks activations during training; early stopping halts using validation behavior; augmentation adds task-preserving variation. Pick based on diagnosed overfitting evidence and data characteristics; excessive regularization causes underfitting.

### What the Interviewer Is Testing
Intervention selection from evidence.

### Common Weak Answer
Listing techniques without selection criteria.

### Canonical Lesson
- ID: `AIF-04.06`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/06-Regularization-Hyperparameters-and-Failure-Modes.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `new-ir`

---

## Q11 — Debugging

### Question
A network’s loss does not decrease. Describe your diagnosis order.

### Expected Answer
Start simple: verify data and labels, preprocessing consistency, shapes, and output/loss pairing; check the forward pass and loss values; inspect gradients and parameter updates; then examine learning rate, initialization, and optimizer. Change one thing at a time and record experiments.

### What the Interviewer Is Testing
Systematic debugging.

### Common Weak Answer
Changing optimizer, architecture, and learning rate at once.

### Canonical Lesson
- ID: `AIF-04.06`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/06-Regularization-Hyperparameters-and-Failure-Modes.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q12 — Architecture / Boundary

### Question
A colleague wants to explain transformer attention and recurrent memory “from the DL chapter.” What does AIF-04 own, and where do you hand off?

### Expected Answer
AIF-04 owns generic neural-network mechanics: layers, activations, losses, backprop, optimization, regularization. Recurrent sequence processing belongs to AIF-06, and attention and transformer architecture to AIF-07; evaluation protocols stay with AIF-03. Use AIF-04 as the shared training foundation, not the owner of those architectures.

### What the Interviewer Is Testing
AIF-04 ↔ AIF-06/07 boundary.

### Common Weak Answer
Describing transformers as “just bigger neural networks.”

### Canonical Lesson
- ID: `AIF-04.README`
- Path: `docs/02-AIF/AIF-04-Deep-Learning-Foundations/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`
