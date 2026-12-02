---
artifact_type: lab
mode: apply
lab_id: LAB-08
type: evaluate
domains: [LLM, AGT]
canonical_lessons:
  primary: [LLM-08.04, LLM-08.05, LLM-08.08]
  supporting: [LLM-08.01, LLM-08.02, AGT-10.01]
  reference_only: [PROD-11.02, RET-10.02]
concepts_applied:
  - Rubric/reference labels
  - Judge agreement and disagreement
  - Bias / FP-FN analysis
  - Calibration decision
difficulty: intermediate
estimated_time: 2-4 hours
execution_modes: [mock, real-optional]
project_story_candidate: false
---

# LAB-08 — LLM-as-a-Judge Calibration

> **Mode:** apply · Does **not** own LLM-08 · Deterministic mock judge (no API key)

## Goal

Calibrate an evaluator: compare judge outputs to human/reference labels, analyze disagreements, and decide whether the judge is usable.

```text
cases → rubric/labels → judge → agreement → disagreement analysis → calibration decision
```

## Concepts Applied

- Agreement vs disagreement
- False positive / false negative style errors on binary labels
- Confidence/fluency bias
- Calibration decision (`accept` / `revise` / `reject_biased_judge`)

## Learning Objectives

Distinguish **task/agent quality** (LAB-06) from **evaluation/judge quality** (this lab).

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| LLM | primary — judge/evaluation methodology |
| AGT | supporting — agent eval boundary (AGT-10), not rebuilt |

Primary lessons: LLM-08.04 (rubrics), LLM-08.05 (LLM-as-judge), LLM-08.08 (experimental interpretation).

## Prerequisites

LLM-08 README · Python ≥3.10

## Difficulty

`intermediate`

## Estimated Time

`2–4 hours`

## Architecture / Mental Model

```text
human_label ──┐
              ├─ compare → agreement / FP / FN → calibration_decision
mock_judge ───┘
```

## Project Structure

```text
llm-judge-calibration-mini/
├── README.md
├── requirements.txt
├── run_tests.py
└── src/ cases.py judge.py calibrate.py __main__.py
```

## Setup / Dependencies

stdlib only for default mock judge.

## Implementation Steps

1. Inspect cases + human labels.
2. Run unbiased judge; note disagreements.
3. Run biased judge; observe confidence bias.
4. Decide accept/revise/reject based on agreement.

## How to Run

```bash
cd interview-readiness/labs/LLM/llm-judge-calibration-mini
uv run --python 3.12 python -m src --demo both
uv run --python 3.12 python run_tests.py
```

## Expected Behavior

Lab-scale measurement, not a production benchmark. Unbiased agreement should be high; biased mode should introduce bias tags and/or lower agreement.

## Tests

Reference labels, judge output, agreement, FP/FN classification, biased mode, category analysis.

## Failure Modes

Fluent-but-wrong accepted · good abstain rejected · rubric ambiguity · inconsistent scoring cues.

## Engineering Trade-offs

Deterministic judge vs real LLM judge · binary labels vs graded rubrics · agreement rate vs category-conditioned analysis.

## Production Perspective

Human review sampling, judge versioning, and regression gates belong to broader eval platforms (PROD-11 reference).

## Interview Questions

1. When should you reject an LLM judge despite high average agreement?
2. Why can fluency bias inflate false positives?
3. How is LAB-08 different from LAB-06?

## Limitations

Mock judge only by default; tiny binary set; no statistical significance claims.

## Extensions

Optional real LLM judge adapter behind env flag.

## Cleanup / Reset

None.

## Ownership Reminder

Applies LLM-08; does not re-teach evaluation foundations.
