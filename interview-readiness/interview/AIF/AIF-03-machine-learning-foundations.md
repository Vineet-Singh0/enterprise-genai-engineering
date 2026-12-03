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
Specify prediction unit, inputs available at decision time, target definition, success criteria, baselines, and constraints. ML is wrong when rules/heuristics suffice, labels or feedback cannot support learning, or the objective is not a prediction/decision problem ML can represent. Formulation prevents solving the wrong task. Misconception: jumping to “let’s train a model” from a vague business wish. Decision cue: refuse algorithm shopping until the decision-time feature set, label, and success metric are written down—and keep a non-ML baseline on the table.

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
Supervised learns from labeled examples; unsupervised finds structure without those labels; RL learns from reward/feedback through actions over time. The available signal determines paradigm fit—e.g., no labels ⇒ don’t force supervised accuracy narratives; sequential decisions with delayed rewards may need RL framing (without turning this into an RL textbook). Misconception: naming paradigms without tying them to available feedback. Decision cue: inventory the feedback you actually have; choose the paradigm that matches that signal rather than the one that sounds most advanced.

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
Leakage is using information not legitimately available at prediction time—including target-derived features or future data. Metrics look unrealistically good offline then collapse online. Prevent by auditing feature timing, fitting transforms only on train folds, and aligning train/serve pipelines. Failure mode: offline metrics spike while production collapses the moment features unavailable at decision time disappear—so audit timing before celebrating lift.
Misconception: “leakage means the dataset is biased.” Decision cue: for every feature, ask “would this exist at decision time?”; if not, remove it and rebuild the evaluation before trusting scores.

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
Models learn relative to the training distribution of transformed inputs. Different scaling, encoding, or imputation at serve time shifts inputs and degrades performance silently. Consistency is part of the feature contract between train and serve—not an optional cleanup. Trade-off: ad-hoc production cleaning is convenient and creates silent train/serve skew; shared versioned transform artifacts keep the feature contract aligned.
Misconception: “we’ll clean features however in production.” Decision cue: version and share the same transform pipeline artifacts for train and serve; treat train/serve skew as a first-class defect when offline and online diverge.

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
Overfitting: low training error with poor generalization (often high variance). Underfitting: high error from insufficient capacity or representation (high bias). Use train vs validation gaps and learning curves—not training score alone—to choose simplify/regularize versus enrich capacity/features. Trade-off: chasing training score alone cannot tell bias from variance; train–validation gaps and learning curves decide simplify/regularize versus enrich capacity.
Misconception: “overfitting means bad accuracy.” Decision cue: if train is excellent and validation is poor, reduce variance; if both are poor, address bias/capacity—and confirm with curves before changing the model family casually.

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
Train fits parameters; validation guides model and hyperparameter choices; test estimates final generalization after choices freeze. Repeated test peeking turns the test into another validation set and inflates reported performance through selection bias. Hold-out test discipline is part of the protocol. Trade-off: peeking at test accelerates model shopping while converting the hold-out into another tuned validation set and inflating published numbers.
Misconception: using one split for everything and calling it “the test accuracy.” Decision cue: lock the test set until the final evaluation; iterate only on train/validation, then report test once.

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
Random splits leak future information into training and do not match deployment chronology. Use time-based splits (and careful feature windows) so validation mimics predicting the future from the past. Group leakage—same entity across splits—may also require group-aware splitting. Trade-off: random CV looks statistically neat but answers a different question than “predict the future,” so past→future folds are the honest protocol for chronological products.
Misconception: “random CV is always the gold standard.” Decision cue: match the split to the deployment timeline; if production predicts the future, validate with past→future folds, not shuffled rows.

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
Prefer recall when missing positives is costlier than extra false positives—for example safety screening. That choice is inappropriate when false positives dominate cost or user trust and overwhelm capacity. Metric choice must match decision costs, not leaderboard habit. Trade-off: maximizing recall floods operators with false positives; maximizing precision misses costly positives—pick the metric from the cost matrix, not the leaderboard.
Misconception: “always maximize F1 / accuracy.” Decision cue: write the cost of each error type; pick the operating point and metric that minimize expected harm under that cost model.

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
Check class base rates, the confusion matrix, precision/recall or PR curves, and cost-sensitive metrics. A majority-class classifier can look accurate while being useless on the rare class. Threshold choice and business costs matter more than a single accuracy number. Trade-off: accuracy on imbalance can look strong while matching a majority baseline; class-aware metrics and PR/cost views expose the useless rare-class behavior.
Misconception: shipping on accuracy alone. Decision cue: report class-aware metrics and a baseline majority predictor; if accuracy barely beats the base rate, reject the “high accuracy” story.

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
Use the same problem definition, the same honest evaluation protocol, metrics aligned to the decision, uncertainty/variance awareness, and a baseline. Justify with evidence and trade-offs—error types, cost, complexity—not a single leaderboard cell. Be willing to keep the simpler model when gains are not meaningful. Trade-off: a single leaderboard cell favors the flashier model; matched protocols, baselines, and practical significance often keep the simpler option.
Misconception: “Model B wins on one metric once.” Decision cue: require matched protocols and practical significance; if lift is within noise or operational cost rises more than value, keep the simpler option.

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
AIF-03 owns classic ML evaluation foundations. Retrieval quality claims, judgments, and retrieval metrics/experiments belong to RET-10 (and retrieval assembly to RET-08, etc.). You may reuse experimental hygiene ideas, but do not pretend classifier metrics own retrieval evaluation. LLM evaluation methodology and benchmark design hand off to `LLM-08`—do not stretch AIF-03 protocols into LLM eval. Ownership: keep AIF-03 experimental hygiene; retrieval judgments/metrics live in RET-10 (assembly in RET-08), and LLM eval methodology in LLM-08—not classifier F1 on chunks.
Misconception: reporting F1 on retrieved chunks as if it were standard classification eval. Decision cue: keep AIF-03 hygiene; move retrieval-specific metrics and designs to RET-10.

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
Check leakage, train/serve feature skew, split invalidity, distribution shift, metric mismatch versus the product decision, and overfitting evidence. Only after ML-protocol issues are addressed escalate to PROD serving/monitoring. Don’t start with infra restarts for a generalization failure. Trade-off: restarting serving first burns ops time when the offline protocol already fails on production-like inputs—fix ML methodology before PROD infra.
Misconception: immediately scaling GPUs or rewriting the service. Decision cue: reproduce the offline protocol against production-like inputs; if the gap appears there, fix ML methodology before touching infrastructure.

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
Undefined prediction time (using future features), unclear label window, training on post-cancellation signals, optimizing a metric unrelated to retention actions, or no baseline. Fix formulation and leakage before algorithm shopping. Trade-off: algorithm shopping before freezing decision time, feature availability, and label windows produces models that look strong on an ill-posed target.
Misconception: focusing on model family before defining label timing. Decision cue: freeze decision time, feature availability, and label definition first; if those are wrong, no algorithm will salvage the product decision.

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
