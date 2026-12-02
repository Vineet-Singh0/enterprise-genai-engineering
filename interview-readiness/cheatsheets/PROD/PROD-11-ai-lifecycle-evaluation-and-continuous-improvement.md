---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - PROD-11.01
  - PROD-11.02
  - PROD-11.03
  - PROD-11.README
concepts_recalled:
  - Model, application, configuration lifecycle
  - Production evaluation, drift, quality signals
  - Evaluation gates and safe change
---

# Cheatsheet — PROD-11 AI Lifecycle, Evaluation & Continuous Improvement

> **Mode:** compress · Does **not** own concepts · Canonical teaching stays in `docs/06-PROD/PROD-11-...`  
> Vendor-neutral: eval tools are examples, not the curriculum.

## Chapter

`PROD-11` — AI Lifecycle, Evaluation and Continuous Improvement (lifecycle integration; **≠ LLM-08 / RET-10 / AGT-10 methodology depth**)

## Core Definition

- **Lifecycle:** model, application, configuration (prompts, retrieval), dependency, and runtime changes managed as one versioned AI system.
- **Production evaluation:** baselines + quality signals to detect regression, drift, and degradation.
- **Evaluation gate:** evidence-based acceptance for a change. Central question: **is this change acceptable based on evidence?**

## Mental Model

```text
Change → evaluate → observe → compare to baseline → decide
  → improve → validate → controlled change (loop)
```

## Key Distinctions

| Distinction | Remember |
|---|---|
| Regression vs drift vs degradation | Change-caused drop vs shifting inputs/behavior vs observed quality loss |
| Availability vs AI quality | Healthy service can still be wrong (PROD-06) |
| Evaluation gate vs deployment gate | Acceptability vs release mechanics (PROD-04) |
| Absolute vs relative criteria | Threshold vs “no worse than baseline” |
| Prompt/retrieval config vs code | Configuration changes need lifecycle control |
| PROD-11 vs LLM-08/RET-10/AGT-10 | Integrating evidence into lifecycle decisions vs eval methodology (metrics, judges, datasets) |
| Quality vs safety | AGT-11 owns agent safety controls |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Strict gates | Prevent regressions | Slower improvement |
| Shadow/canary/A-B validation | Real-traffic evidence | Cost, exposure, interpretation |
| Multiple signals | Robust judgment | Conflicting signals, complexity |
| Frequent baseline refresh | Tracks reality | Normalizes slow decay |
| Segment-level evaluation | Finds hidden regressions | More data and cost |

## Common Failure Modes

- Model names/“latest” used as versions
- Prompt or retrieval edits shipped without qualification
- Aggregate score hides segment or failure-mode regressions
- “No drift detected” read as “quality fine”
- Cost/latency win accepted without a quality check

## Interview Traps

- Re-teaching judge/metric design instead of gate decisions
- “Eval passed once” as permanent proof
- Treating drift as automatic failure

## High-Value Interview Questions

1. What changes require re-qualification in an AI system?
2. How do you detect quality regression without a model change?
3. How do you design an acceptance gate and handle disagreement between signals?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| AI system lifecycle | [`docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/01-AI-Model-Application-and-Configuration-Lifecycle.md`](../../../docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/01-AI-Model-Application-and-Configuration-Lifecycle.md) | Compressed |
| Production evaluation, drift, signals | [`docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/02-Production-Evaluation-Drift-and-Quality-Signals.md`](../../../docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/02-Production-Evaluation-Drift-and-Quality-Signals.md) | Compressed |
| Evaluation gates & safe change | [`docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/03-Evaluation-Gates-Continuous-Improvement-and-Safe-Change.md`](../../../docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/03-Evaluation-Gates-Continuous-Improvement-and-Safe-Change.md) | Compressed |
| Chapter boundaries | [`docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/Readme.md`](../../../docs/06-PROD/PROD-11-AI-Lifecycle-Evaluation-and-Continuous-Improvement/Readme.md) | Boundary map |

## Notes / Nuance Pointers

- Eval methodology → LLM-08, RET-10, AGT-10; agent safety → AGT-11; telemetry → PROD-05; release mechanics → PROD-04; governance → ENT.
