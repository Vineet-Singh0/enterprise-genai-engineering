---
artifact_type: lab
mode: apply
lab_id: LAB-12
type: debug
domains: [AIF, ENG]
canonical_lessons:
  primary: [AIF-03.01, AIF-03.03, AIF-03.04, AIF-04.04, AIF-04.06, AIF-05.01]
  supporting: [AIF-01.07, ENG-08.01]
  reference_only: [LLM-08.01, AIF-07.README]
concepts_applied:
  - Split discipline
  - Failure diagnosis (leakage, shift, threshold)
  - Corrective action + re-evaluation
difficulty: intermediate
estimated_time: 2-4 hours
execution_modes: [mock]
project_story_candidate: false
---

# LAB-12 — ML Model Failure Analysis

> **Mode:** apply · Diagnosis lab · CPU/stdlib synthetic data

## Goal

Diagnose model failures:

```text
behavior → failure → evidence → hypothesis → experiment → root cause → fix → re-eval
```

## Concepts Applied

- Feature leakage
- Distribution shift
- Threshold error
- Train/val/test discipline

## Learning Objectives

Separate data/model/decision-threshold failure hypotheses; avoid metric worship without splits.

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| AIF | primary |
| ENG | supporting — testing/experiment hygiene |

## Prerequisites

AIF-03 · AIF-04 · Python ≥3.10

## Difficulty

`intermediate`

## Estimated Time

`2–4 hours`

## Architecture / Mental Model

```text
synthetic dataset variants
   → simple threshold model
   → metrics by split
   → diagnosis + corrective re-run
```

## Project Structure

```text
ml-failure-analysis-mini/
├── README.md
├── requirements.txt
├── run_tests.py
└── src/ data.py model.py diagnose.py __main__.py
```

## Setup / Dependencies

stdlib only.

## Implementation Steps

1. Run healthy baseline.
2. Run leakage/shift/threshold scenarios.
3. Compare before/after metrics.
4. Write the root-cause label and corrective action.

## How to Run

```bash
cd interview-readiness/labs/AIF/ml-failure-analysis-mini
uv run --python 3.12 python -m src
uv run --python 3.12 python run_tests.py
```

## Expected Behavior

Measured locally: leakage uses cheating feature; shift shows test drop; threshold fix improves accuracy.

## Tests

Reproducible leakage · shift signal · threshold root cause · corrective action · re-eval fields.

## Failure Modes

Reading only train accuracy · fixing the wrong component · no held-out check.

## Engineering Trade-offs

Synthetic clarity vs real messy data · simple threshold model vs complex learners.

## Production Perspective

Monitoring for shift and leakage audits are operational concerns beyond this lab.

## Interview Questions

1. How do you spot feature leakage?
2. Why can val look fine under shift?
3. What is a threshold error vs an underfitting story?

## Limitations

Synthetic data; not an algorithm encyclopedia.

## Extensions

Add class-imbalance scenario.

## Cleanup / Reset

None.

## Ownership Reminder

Applies AIF diagnosis concepts; does not re-teach ML foundations.
