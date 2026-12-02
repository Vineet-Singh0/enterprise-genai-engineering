---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AIF-03.01
  - AIF-03.02
  - AIF-03.03
  - AIF-03.04
  - AIF-03.05
  - AIF-03.06
  - AIF-03.README
concepts_tested:
  - ML problem formulation and learning paradigms
  - Data preparation features labels and leakage
  - Bias variance and generalization
  - Evaluation protocols metrics and model selection
---

# Interview Set — Machine Learning Foundations (AIF-03)

> **Mode:** test · Canonical teaching remains in AIF-03  
> DL architectures, embeddings depth, RET/LLM evaluation systems are referenced only.

## Source Note

- **Curriculum-driven** reasoning questions (AIF-03.01 often lacks interview headings).
- Emphasizes formulation, leakage, generalization, and metric–decision fit.

---

## Q1 — Definition / Why

### Question
What must an ML problem formulation specify before you pick an algorithm, and when is ML the wrong tool?

### Expected Answer
Specify prediction unit, inputs available at decision time, target definition, success criteria, baselines, and constraints. ML is wrong when rules/heuristics suffice, labels/feedback can’t support learning, or the objective isn’t a prediction/decision problem ML can represent. Formulation prevents solving the wrong task.

### What the Interviewer Is Testing
Problem framing discipline.

### Common Weak Answer
Jumping to “let’s train a model” from a vague business wish.

### Canonical Lesson
- ID: `AIF-03.01`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/01-ML-Problem-Formulation.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q2 — Comparison

### Question
How do supervised, unsupervised, and reinforcement learning differ in learning signal, and how would that change a product decision?

### Expected Answer
Supervised learns from labeled examples; unsupervised finds structure without those labels; RL learns from reward/feedback through actions over time. The available signal determines paradigm fit—e.g., no labels ⇒ don’t force supervised accuracy narratives; sequential decisions with rewards may need RL framing (without turning this into an RL textbook).

### What the Interviewer Is Testing
Paradigm selection judgment.

### Common Weak Answer
Naming paradigms without tying them to available feedback.

### Canonical Lesson
- ID: `AIF-03.02`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/02-Learning-Paradigms.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q3 — Failure Analysis

### Question
What is data leakage, how does it show up in metrics, and what engineering checks prevent it?

### Expected Answer
Leakage is using information not legitimately available at prediction time (including target-derived features or future data). Metrics look unrealistically good offline then collapse online. Prevent by auditing feature timing, fitting transforms only on train folds, and aligning train/serve pipelines.

### What the Interviewer Is Testing
Leakage diagnosis.

### Common Weak Answer
“Leakage means the dataset is biased.”

### Canonical Lesson
- ID: `AIF-03.03`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/03-Data-Preparation-Features-and-Labels.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q4 — Why

### Question
Why must training-time feature transforms stay consistent with inference-time behavior?

### Expected Answer
Models learn relative to the training distribution of transformed inputs. Different scaling/encoding/imputation at serve time shifts inputs, degrading performance silently. Consistency is part of the feature contract between train and serve—not an optional cleanup.

### What the Interviewer Is Testing
Train/serve skew awareness.

### Common Weak Answer
“We’ll clean features however in production.”

### Canonical Lesson
- ID: `AIF-03.03`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/03-Data-Preparation-Features-and-Labels.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q5 — Definition

### Question
Explain overfitting and underfitting in terms of bias–variance and what evidence you use to tell them apart.

### Expected Answer
Overfitting: low training error, poor generalization (often high variance). Underfitting: high error from insufficient capacity/representation (high bias). Use train vs validation gaps and learning curves—not training score alone—to choose simplify/regularize vs enrich capacity/features.

### What the Interviewer Is Testing
Generalization diagnosis.

### Common Weak Answer
“Overfitting means bad accuracy.”

### Canonical Lesson
- ID: `AIF-03.04`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/04-Bias-Variance-and-Generalization.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — How

### Question
How should train, validation, and test sets be used differently, and what goes wrong if you repeatedly peek at the test set?

### Expected Answer
Train fits parameters; validation guides model/hyperparameter choices; test estimates final generalization after choices freeze. Repeated test peeking turns the test into another validation set and inflates reported performance (selection bias). Hold out test discipline is part of the protocol.

### What the Interviewer Is Testing
Evaluation role separation.

### Common Weak Answer
Using one split for everything and calling it “the test accuracy.”

### Canonical Lesson
- ID: `AIF-03.05`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/05-Model-Evaluation-and-Cross-Validation.md`

### Difficulty
`junior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q7 — Scenario

### Question
You have time-ordered customer data. Why can a random shuffle split be misleading, and what protocol change would you make?

### Expected Answer
Random splits leak future information into training and don’t match deployment chronology. Use time-based splits (and careful feature windows) so validation mimics predicting the future from the past. Group leakage (same entity across splits) may also require group-aware splitting.

### What the Interviewer Is Testing
Split validity for temporal data.

### Common Weak Answer
“Random CV is always the gold standard.”

### Canonical Lesson
- ID: `AIF-03.05`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/05-Model-Evaluation-and-Cross-Validation.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q8 — Trade-off

### Question
When would you optimize recall over precision for a classification product, and what failure mode makes that choice inappropriate?

### Expected Answer
Prefer recall when missing positives is costlier than extra false positives (e.g., safety/screening). Inappropriate when false positives dominate cost/user trust and overwhelm capacity. Metric choice must match decision costs—not leaderboard habit.

### What the Interviewer Is Testing
Metric–decision fit.

### Common Weak Answer
“Always maximize F1 / accuracy.”

### Canonical Lesson
- ID: `AIF-03.06`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/06-Evaluation-Metrics-and-Model-Selection.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q9 — Failure Analysis

### Question
Accuracy looks high on an imbalanced dataset. What do you challenge next?

### Expected Answer
Check class base rates, confusion matrix, precision/recall/PR curves, and cost-sensitive metrics. A majority-class classifier can look accurate while being useless. Threshold choice and business costs matter more than a single accuracy number.

### What the Interviewer Is Testing
Imbalance skepticism.

### Common Weak Answer
Shipping on accuracy alone.

### Canonical Lesson
- ID: `AIF-03.06`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/06-Evaluation-Metrics-and-Model-Selection.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q10 — Engineering Judgment

### Question
How do you compare two models fairly and justify a selection?

### Expected Answer
Same problem definition, same honest evaluation protocol, metrics aligned to the decision, uncertainty/variance awareness, and a baseline. Justify with evidence and trade-offs (error types, cost, complexity)—not a single leaderboard cell. Be willing to keep the simpler model when gains aren’t meaningful.

### What the Interviewer Is Testing
Model selection hygiene.

### Common Weak Answer
“Model B wins on one metric once.”

### Canonical Lesson
- ID: `AIF-03.06`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/06-Evaluation-Metrics-and-Model-Selection.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `new-ir`

---

## Q11 — Architecture / Boundary

### Question
A teammate wants to reuse AIF-03 “accuracy/F1 thinking” as the primary quality story for a RAG retriever. How do you redirect them?

### Expected Answer
AIF-03 owns classic ML evaluation foundations. Retrieval quality claims, judgments, and retrieval metrics/experiments belong to RET-10 (and retrieval assembly to RET-08, etc.). You may reuse experimental hygiene ideas, but do not pretend classifier metrics own retrieval evaluation. LLM evaluation methodology and benchmark design hand off to `LLM-08`—do not stretch AIF-03 protocols into LLM eval.

### What the Interviewer Is Testing
AIF ↔ RET eval boundary.

### Common Weak Answer
Reporting F1 on retrieved chunks as if it were standard ML classification eval without retrieval methodology.

### Canonical Lesson
- ID: `AIF-03.README`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q12 — Debugging

### Question
Training loss is excellent; online performance is poor. Walk through an AIF-03-first diagnosis before blaming serving infrastructure (PROD).

### Expected Answer
Check leakage, train/serve feature skew, split invalidity, distribution shift, metric mismatch vs product decision, and overfitting evidence. Only after ML-protocol issues are addressed escalate to PROD serving/monitoring. Don’t start with infra restarts for a generalization failure.

### What the Interviewer Is Testing
Offline/online gap diagnosis ownership.

### Common Weak Answer
Immediately scaling GPUs / rewriting the service.

### Canonical Lesson
- ID: `AIF-03.03` / `AIF-03.04` / `AIF-03.05`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/04-Bias-Variance-and-Generalization.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q13 — Scenario

### Question
You must predict subscription cancellation next month. What formulation mistakes would make even a strong model useless?

### Expected Answer
Undefined prediction time (using future features), unclear label window, training on post-cancellation signals, optimizing a metric unrelated to retention actions, or no baseline. Fix formulation and leakage before algorithm shopping.

### What the Interviewer Is Testing
End-to-end formulation under a concrete product example.

### Common Weak Answer
Focusing on model family before defining label timing.

### Canonical Lesson
- ID: `AIF-03.01` / `AIF-03.03`
- Path: `docs/02-AIF/AIF-03-Machine-Learning-Foundations/01-ML-Problem-Formulation.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`
