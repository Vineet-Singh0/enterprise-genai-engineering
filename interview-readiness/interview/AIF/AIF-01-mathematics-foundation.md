---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AIF-01.01
  - AIF-01.02
  - AIF-01.03
  - AIF-01.04
  - AIF-01.05
  - AIF-01.06
  - AIF-01.07
  - AIF-01.README
concepts_tested:
  - Functions, algebra, exponents and logarithms
  - Probability and statistics for reasoning under uncertainty
  - Vectors, matrices, shapes, and linear transformations
  - Derivatives, gradients, and optimization intuition
---

# Interview Set — Mathematics Foundation (AIF-01)

> **Mode:** test · Canonical teaching remains in AIF-01  
> ML algorithms/evaluation (AIF-03), backpropagation (AIF-04), embedding similarity (AIF-05), and transformer computation (AIF-07) are referenced only.

## Source Note

- **Reasoning questions** authored for interview readiness from lesson concepts; they test judgment, not formula recall.
- Emphasizes interpretation: conditionals, variability, shapes, and what gradients can and cannot tell you.

---

## Q1 — Definition / Why

### Question
What does it mean to call a model a function, and why do domain and range matter in practice?

### Expected Answer
A function maps each allowed input to exactly one output. Domain defines which inputs are valid; range describes what outputs can occur. Inputs outside the domain (or operating range seen so far) make outputs meaningless, so mathematical validity does not imply real-world suitability.

### What the Interviewer Is Testing
Precise vocabulary and awareness of input limits.

### Common Weak Answer
“A function is a formula.”

### Canonical Lesson
- ID: `AIF-01.01`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/01-Functions-and-Graphs.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `new-ir`

---

## Q2 — Why

### Question
Why do logarithms show up so often in AI/ML work, and what constraints come with them?

### Expected Answer
A log answers “what exponent produces this value,” turning multiplicative relationships into additive ones and compressing wide ranges. That helps with scale and numerical stability. Constraints: inputs must be positive, and tiny values still need care in software.

### What the Interviewer Is Testing
Intuition over memorized rules.

### Common Weak Answer
“Logs make numbers smaller.”

### Canonical Lesson
- ID: `AIF-01.02`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/02-Algebra-Exponents-and-Logarithms.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q3 — Scenario

### Question
A screening test is 95% accurate and flags a case as positive. Why can the chance the condition is present still be low?

### Expected Answer
P(positive given condition) is not P(condition given positive). When the condition is rare, false positives from the large healthy group can outnumber true positives. Bayes' rule makes the base rate explicit; you need prevalence and error rates, not accuracy alone.

### What the Interviewer Is Testing
Conditional probability and base-rate reasoning.

### Common Weak Answer
“95% accurate means 95% likely to be positive.”

### Canonical Lesson
- ID: `AIF-01.03`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/03-Probability-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q4 — Definition / Misconception

### Question
What does independence mean for two events, and why is it dangerous to assume it?

### Expected Answer
Events are independent when knowing one occurred does not change the probability of the other. Assuming it when events are related (e.g., correlated user behaviors) makes joint-probability estimates wrong, often too optimistic. Check the assumption against the situation.

### What the Interviewer Is Testing
Precise assumption handling.

### Common Weak Answer
“Independent means unrelated or not obviously connected.”

### Canonical Lesson
- ID: `AIF-01.03`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/03-Probability-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `new-ir`

---

## Q5 — Comparison

### Question
When is the mean a misleading summary, and what would you check next?

### Expected Answer
Skewed data or outliers pull the mean away from typical values. Check the median, spread (variance/standard deviation), percentiles, and the distribution shape. A single summary hides subgroups and tails, so choose the statistic for the question being asked.

### What the Interviewer Is Testing
Descriptive-statistics judgment.

### Common Weak Answer
“The mean is always the best average.”

### Canonical Lesson
- ID: `AIF-01.04`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/04-Statistics-Fundamentals.md`

### Difficulty
`junior`

### Tags
- type: `comparison`
- origin: `new-ir`

---

## Q6 — Failure Analysis

### Question
Two samples give different averages. How do you decide whether the difference is meaningful, and what can a bigger sample not fix?

### Expected Answer
Statistics vary from sample to sample, so some difference is expected from sampling variability. Consider sample size, spread, and how data was collected. A bigger sample reduces noise but not sampling bias; a skewed collection process stays skewed.

### What the Interviewer Is Testing
Sampling variability versus sampling bias.

### Common Weak Answer
“Just collect more data.”

### Canonical Lesson
- ID: `AIF-01.04`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/04-Statistics-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q7 — Scenario

### Question
Usage of a feature correlates with higher retention. Can you claim the feature causes retention?

### Expected Answer
No. Correlation shows association; confounders (engaged users adopt more features), reverse causation, or selection can explain it. Causal claims need appropriate design, such as a controlled comparison. State the limitation rather than the headline.

### What the Interviewer Is Testing
Causal humility.

### Common Weak Answer
“Correlation is strong, so it works.”

### Canonical Lesson
- ID: `AIF-01.04`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/04-Statistics-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q8 — Debugging

### Question
A matrix multiplication throws a shape error in one case, and in another it runs but results look wrong. How do you reason about each?

### Expected Answer
Shape errors come from incompatible inner dimensions: state what each axis represents, then check shapes before the operation and derive the output shape. A silent failure means shapes were valid but meaning was wrong (transposed or mis-ordered data). Validity of the operation does not guarantee correct semantics.

### What the Interviewer Is Testing
Shape discipline and semantic checking.

### Common Weak Answer
Transposing until the error disappears.

### Canonical Lesson
- ID: `AIF-01.06`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/06-Vectors-Matrices-and-Operations.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q9 — Why

### Question
What does it mean to say a matrix is a linear transformation, and why is that useful intuition?

### Expected Answer
Multiplying by a matrix maps vectors to new vectors while preserving addition and scaling—stretching, rotating, or reshaping space and possibly changing dimension. Thinking in transformations explains what a layer or projection does to its input rather than treating it as arithmetic.

### What the Interviewer Is Testing
Conceptual linear algebra.

### Common Weak Answer
“A matrix is a table of numbers.”

### Canonical Lesson
- ID: `AIF-01.05`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/05-Linear-Algebra-Foundations.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q10 — Architecture / Boundary

### Question
Someone says “the dot product is the similarity between two embeddings.” What does AIF-01 own here, and where do you redirect the rest?

### Expected Answer
AIF-01 owns the operation: combining equal-length vectors into a scalar, with geometric intuition. Whether that number means semantic similarity depends on how the representation was learned and normalized, which belongs to AIF-05. Do not conflate the arithmetic with its interpretation.

### What the Interviewer Is Testing
AIF-01 ↔ AIF-05 boundary.

### Common Weak Answer
“Higher dot product always means more similar meaning.”

### Canonical Lesson
- ID: `AIF-01.README`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q11 — Trade-off

### Question
How do the derivative, gradient, and learning rate relate in gradient descent, and what can still go wrong?

### Expected Answer
The derivative measures local sensitivity; the gradient collects partial derivatives; the negative gradient points to local decrease. The learning rate sets the step. Too large overshoots or diverges; too small crawls. Non-convex objectives add local minima, saddle points, and flat regions, so monitor behavior rather than assume convergence.

### What the Interviewer Is Testing
Optimization intuition with limits.

### Common Weak Answer
“Gradient descent always finds the best solution.”

### Canonical Lesson
- ID: `AIF-01.07`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/07-Optimization-and-Calculus-Intuition.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `new-ir`

---

## Q12 — Architecture / Boundary

### Question
An interviewer asks you to explain backpropagation, then asks how that relates to ML model evaluation. What does AIF-01 own, and where do you hand off?

### Expected Answer
AIF-01 provides the chain rule: derivatives compose through nested functions, and the gradient is what local optimization needs. Applying that across a network’s computational graph (gradient flow, vanishing/exploding, debugging) belongs to **AIF-04**. Choosing models, loss/metrics, train/validation discipline, and judging generalization belong to **AIF-03**—math supplies tools (probability, gradients, norms) but does not own ML methodology. Be explicit about both handoffs.

### What the Interviewer Is Testing
AIF-01 ↔ AIF-04 and AIF-01 ↔ AIF-03 boundary awareness.

### Common Weak Answer
Describing the entire training loop and ML evaluation as “just calculus.”

### Canonical Lesson
- ID: `AIF-01.07`
- Path: `docs/02-AIF/AIF-01-Mathematics-Foundation/07-Optimization-and-Calculus-Intuition.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`
