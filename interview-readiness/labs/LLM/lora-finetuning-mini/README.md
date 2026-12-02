---
artifact_type: lab
mode: apply
lab_id: LAB-10
type: build
domains: [LLM, AIF]
canonical_lessons:
  primary: [LLM-09.03, LLM-09.04, LLM-09.08]
  supporting: [AIF-04.04, AIF-04.05]
  reference_only: [LLM-08.01, PROD-03.README]
concepts_applied:
  - PEFT/LoRA decision framing on a tiny model
  - Baseline vs adapted comparison
  - Generalization check on held-out examples
difficulty: advanced
estimated_time: 4-8 hours
execution_modes: [mock, real-optional]
project_story_candidate: false
---

# LAB-10 — LoRA Fine-Tuning Mini

> **Mode:** apply · CPU/stdlib educational path · No GPU required for default

## Goal

Run a tiny reproducible adaptation experiment:

```text
baseline → data → LoRA config → train adapter → evaluate → compare → limitations
```

## Concepts Applied

- Parameter-efficient adaptation idea (low-rank delta)
- Baseline vs adapted accuracy on a tiny held-out set
- Why vanity metrics are insufficient

## Learning Objectives

Understand when adaptation helps vs prompting/RAG — on a **toy** linear model.

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| LLM | primary — PEFT/adaptation (LLM-09.03/04/08) |
| AIF | supporting — training/generalization intuition |

## Prerequisites

LLM-09 · AIF-04 READMEs · Python ≥3.10

## Difficulty

`advanced`

## Estimated Time

`4–8 hours` (mostly reading + interpreting results)

## Architecture / Mental Model

```text
Linear baseline weights W
        +
LoRA delta ≈ scale * B @ A   (rank << d)
        =
adapted weights
```

**Important:** This is an educational simulation, **not** HuggingFace PEFT / GPU LLM fine-tuning.

## Project Structure

```text
lora-finetuning-mini/
├── README.md
├── requirements.txt
├── run_tests.py
└── src/ dataset.py model.py __main__.py
```

## Setup / Dependencies

stdlib only. No torch/peft required for default path.

## Resource Requirements

- CPU only
- Seconds to run
- Tiny in-memory dataset

## Implementation Steps

1. Inspect TRAIN/TEST.
2. Train baseline; record accuracy.
3. Train LoRA adapter; apply; compare.
4. Discuss limitations vs real LLM LoRA.

## How to Run

```bash
cd interview-readiness/labs/LLM/lora-finetuning-mini
uv run --python 3.12 python -m src
uv run --python 3.12 python run_tests.py
```

## Expected Behavior

Measured locally: prints baseline_acc, adapted_acc, delta_acc. Numbers are lab-scale on a toy task — not LLM quality claims.

### Interpretation of the measured result

Typical measured output on this fixed toy set:

```text
baseline_acc = 1.0
adapted_acc  = 1.0
delta_acc    = 0.0
```

How to read that:

- `baseline_acc=1.0` means the baseline already solves the tiny toy task completely (saturated ceiling).
- `adapted_acc=1.0` therefore cannot demonstrate an accuracy improvement over that baseline.
- `delta_acc=0.0` is a **saturation / ceiling non-result**, not evidence that LoRA improved performance.
- This outcome does **not** validate adapter effectiveness on realistic fine-tuning workloads.
- A meaningful fine-tuning experiment would need a non-saturated task, a representative dataset, and appropriate evaluation — outside this lab’s educational simulation.

## Tests

Dataset load · baseline inference · LoRA config · adapter application/eval.

## Failure Modes

Overclaiming toy accuracy · treating saturated `1.0 → 1.0` / `delta=0.0` as adapter success · confusing simulation with production PEFT.

## Engineering Trade-offs

Mock linear LoRA vs real transformers PEFT · tiny data vs realistic generalization.

## Production Perspective

Real LoRA needs model hosting, eval suites, and serving adapters (PROD-03 reference).

## Interview Questions

1. When does LoRA beat prompting/RAG?
2. Why keep rank small?
3. What would change on a real LLM stack?

## Limitations

Not a real LLM; no GPU; metrics are pedagogical. The observed `1.0 / 1.0 / 0.0` scores reflect a saturated toy ceiling, not model improvement.

## Extensions

Optional real PEFT on a tiny public model — only if environment supports it; keep mock default.

## Cleanup / Reset

None.

## Ownership Reminder

Applies LLM-09; does not re-teach deep learning textbooks.
