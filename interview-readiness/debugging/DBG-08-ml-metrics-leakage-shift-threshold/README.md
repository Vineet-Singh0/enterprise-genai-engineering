---
artifact_type: debugging
mode: debug
dbg_id: DBG-08
title: ML Metrics Look Fine — Leakage Shift or Threshold
domains: [AIF, ENG]
canonical_lessons:
  primary: [AIF-03.01, AIF-03.03, AIF-03.04, AIF-03.05, AIF-03.06, AIF-04.06]
  supporting: [AIF-05.01, AIF-01.07, ENG-08.01, AIF-04.04]
  reference_only: [LLM-08.01, AIF-07.README]
concepts_applied:
  - Split discipline
  - Leakage vs distribution shift vs threshold error
  - Metric worship without diagnosis
difficulty: intermediate
estimated_time: 25-40 min
related_labs: [LAB-12]
related_system_design: []
related_project_stories: []
interview_format: timed-debug
incident_honesty: lab-derived
---

# DBG-08 — ML Metrics Look Fine — Leakage Shift or Threshold

> **Mode:** debug · ~25–40 min  
> **Honesty:** lab-derived diagnosis pattern (LAB-12) · synthetic framing

## Incident / Symptom

A classifier’s validation accuracy looks excellent. Stakeholders want to ship. A skeptic asks: “Is this leakage, shift, or a threshold toy?” Offline notebook shows near-perfect scores; online pilot is mediocre.

## Constraints

- Diagnose with split/experiment discipline before celebrating metrics
- Propose **one controlled check per hypothesis** (no multi-knob “tuning spree”)
- Time box: localize leakage vs shift vs threshold before discussing model class upgrades
- Do not claim production fleet metrics from LAB-12-scale synthetic data

## Artifacts You Get

```text
[synthetic / lab-shaped]
report:
  train_acc=0.99  val_acc=0.98  test_acc=0.97
suspicions:
  - feature "row_id"-like correlating with label
  - val drawn from same week as train; prod is next quarter
  - decision threshold tuned on test
```

## Hypotheses Board

| Hypothesis | Why plausible | How to confirm / kill |
|---|---|---|
| Feature leakage | Near-perfect + suspicious feature | Ablate / remove feature; score collapse |
| Distribution shift | Time-based prod drift | Time-split / new-period eval |
| Threshold error | Acc high, utility poor | Sweep threshold on held-out; cost-sensitive metric |
| Data bug / split leak | Random split contaminated | Rebuild splits carefully |

## Localization Path

```text
Metrics look too good / online mismatch?
  → Audit features for leakage
  → Audit split protocol (time vs random)
  → Audit threshold selection set
  → Re-eval after each controlled fix
```

## Likely Root Causes

| Rank | Cause | Evidence | First fix |
|---|---|---|---|
| 1 | Leakage feature | Ablation drops score sharply | Remove feature; document |
| 2 | Shift (train≠prod regime) | Time-split hurts | Time-aware validation |
| 3 | Threshold tuned on test | Test used for selection | Freeze test; tune on val only |

## Fix and Verify

- One change at a time; re-measure on untouched split
- Publish failure class + evidence, not only accuracy
- ENG hygiene: tests for split invariants where possible (LAB-12)

## Anti-Patterns (what not to do first)

- Ship on impressive accuracy alone
- Tune threshold on the reporting test set
- Change five things and claim victory

## Interview Discussion Points

1. How do you detect leakage quickly?
2. Random split vs time split — when does each lie?
3. Accuracy vs decision threshold — give an example
4. What experiment proves shift vs model incapacity?
5. How do you explain a “metric non-result” honestly?
6. What does LAB-12 force you to practice?
7. How would this mindset transfer to RAG eval false greens (DBG-07)?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Problem formulation | [`AIF-03.01`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/01-ML-Problem-Formulation.md) | primary |
| Features / labels | [`AIF-03.03`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/03-Data-Preparation-Features-and-Labels.md) | primary — leakage surface |
| Bias/variance / generalization | [`AIF-03.04`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/04-Bias-Variance-and-Generalization.md) | primary |
| Evaluation / cross-validation | [`AIF-03.05`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/05-Model-Evaluation-and-Cross-Validation.md) | primary — split discipline |
| Metrics / selection | [`AIF-03.06`](../../../docs/02-AIF/AIF-03-Machine-Learning-Foundations/06-Evaluation-Metrics-and-Model-Selection.md) | primary — threshold & metric worship |
| Training failure modes | [`AIF-04.06`](../../../docs/02-AIF/AIF-04-Deep-Learning-Foundations/06-Regularization-Hyperparameters-and-Failure-Modes.md) | primary |
| Representations | [`AIF-05.01`](../../../docs/02-AIF/AIF-05-Representation-Learning/01-Feature-Engineering-and-Representation-Learning.md) | supporting |
| Unit-test hygiene | [`ENG-08.01`](../../../docs/01-ENG/ENG-08-Development-Quality/01-Unit-Testing.md) | supporting |
| Optimization intuition | [`AIF-01.07`](../../../docs/02-AIF/AIF-01-Mathematics-Foundation/07-Optimization-and-Calculus-Intuition.md) | supporting |
| Backprop (lab map adjacency) | [`AIF-04.04`](../../../docs/02-AIF/AIF-04-Deep-Learning-Foundations/04-Backpropagation-and-Gradient-Flow.md) | supporting — not the smoking gun here |

## Related Artifacts

- Lab: [LAB-12](../../labs/AIF/ml-failure-analysis-mini/)
- SD / PS: none required — AIF debug drill; optional bridge to [DBG-07](../DBG-07-eval-green-users-unhappy/)

## Notes / Non-goals

- Not a full AutoML product · Not deep neural training · Ceiling: **lab-derived**
