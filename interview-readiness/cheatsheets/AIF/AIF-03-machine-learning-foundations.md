---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AIF-03.01
  - AIF-03.02
  - AIF-03.03
  - AIF-03.04
  - AIF-03.05
  - AIF-03.06
  - AIF-03.README
concepts_recalled:
  - ML problem formulation and learning paradigms
  - Data preparation features labels and leakage
  - Bias variance and generalization
  - Evaluation protocols metrics and model selection
---

# Cheatsheet — AIF-03 Machine Learning Foundations

> **Mode:** compress · Does **not** own DL architectures (AIF-04), embeddings depth (AIF-05), or RET/LLM eval systems

## Chapter

`AIF-03` — Machine Learning Foundations

## Core Definition

- **ML problem formulation:** map a real objective to inputs, prediction unit, target, success criteria, and baselines—or decide ML is unnecessary.
- **Learning paradigms:** supervised / unsupervised / semi-supervised / self-supervised / RL differ by learning signal and feedback.
- **Features & labels:** training signal quality; leakage makes metrics look good and production fail.
- **Generalization:** perform on unseen data; overfitting/underfitting ↔ bias–variance / complexity.
- **Evaluation protocol:** train/validation/test roles; splits must match independence, groups, or time.
- **Metrics & selection:** choose metrics for the decision; compare models with evidence and limitations.

## Mental Model

```text
Objective → ML task? → paradigm
  → data/features/labels (no leakage)
  → train under complexity/regularization
  → evaluate with honest protocol + fit metrics
  → select model / reject ML if evidence weak
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Training score vs generalization | Fit ≠ unseen performance |
| Validation tuning vs final test | Test is for final estimate, not endless selection |
| Metric optimization vs business objective | Accuracy can hide costly errors |
| Leakage vs “more features” | Future/label info corrupts evaluation |
| AIF-03 ML eval vs RET-10 retrieval eval | Different claims/metrics/owners |
| AIF-03 vs LLM-08 model eval | Foundations ≠ LLM benchmark methodology |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Complex model | Lower bias potential | Overfit; cost; harder diagnosis |
| Aggressive feature engineering | Signal | Leakage; train/serve skew |
| Cross-validation | More stable estimates | Compute; still wrong if split invalid |
| Optimize recall | Catch more positives | More false positives / cost |
| Hold out a pure test set | Honest final check | Temptation to peek repeatedly |

## Common Failure Modes

- Ill-posed target (“predict churn” without timing/unit)
- Train/serve transform mismatch
- Random split on grouped or time-ordered data
- Reporting test metrics after iterative peeking
- Class imbalance ignored while chasing accuracy
- Selecting a model without a baseline

## Interview Traps

- “More data / bigger model always generalizes”
- “High training accuracy means we’re done”
- Treating every problem as supervised classification by default
- Importing RAGAS/LLM-judge language into classic ML eval (wrong owner)

## High-Value Interview Questions

1. How do you detect and prevent data leakage?
2. When is ML the wrong tool?
3. How do bias–variance and learning curves change your next experiment?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Problem formulation | [`docs/02-AIF/AIF-03-Machine-Learning-Foundations/01-ML-Problem-Formulation.md`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/01-ML-Problem-Formulation.md) | Compressed |
| Paradigms | [`docs/02-AIF/AIF-03-Machine-Learning-Foundations/02-Learning-Paradigms.md`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/02-Learning-Paradigms.md) | Compressed |
| Data / leakage | [`docs/02-AIF/AIF-03-Machine-Learning-Foundations/03-Data-Preparation-Features-and-Labels.md`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/03-Data-Preparation-Features-and-Labels.md) | Compressed |
| Bias–variance | [`docs/02-AIF/AIF-03-Machine-Learning-Foundations/04-Bias-Variance-and-Generalization.md`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/04-Bias-Variance-and-Generalization.md) | Compressed |
| Eval protocols | [`docs/02-AIF/AIF-03-Machine-Learning-Foundations/05-Model-Evaluation-and-Cross-Validation.md`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/05-Model-Evaluation-and-Cross-Validation.md) | Compressed |
| Metrics / selection | [`docs/02-AIF/AIF-03-Machine-Learning-Foundations/06-Evaluation-Metrics-and-Model-Selection.md`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/06-Evaluation-Metrics-and-Model-Selection.md) | Compressed |
| Scope | [`docs/02-AIF/AIF-03-Machine-Learning-Foundations/Readme.md`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/Readme.md) | Boundaries |

## Notes

- Embeddings/representation geometry → AIF-05. Neural training mechanics → AIF-04. Retrieval metrics → RET-10. Serving/monitoring → PROD.
