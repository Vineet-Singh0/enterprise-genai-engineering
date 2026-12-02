---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - LLM-07.01
  - LLM-07.02
  - LLM-07.03
  - LLM-07.04
  - LLM-07.05
  - LLM-07.06
  - LLM-07.07
  - LLM-07.README
concepts_recalled:
  - Observable behavior vs attribution
  - Reasoning limits and verification
  - Hallucination, grounding, factuality
  - Instruction compliance, consistency, calibration
  - Failure attribution and mitigation
---

# Cheatsheet — LLM-07 Model Behavior, Reasoning, and Failure Modes

> **Mode:** compress · Does **not** own evaluation methodology (LLM-08), generation mechanics (LLM-05), context construction (LLM-06), retrieval (RET), or agent control flow (AGT)

## Chapter

`LLM-07` — Model Behavior, Reasoning, and Failure Modes

## Core Definition

- **Observable behavior:** what happened at a defined interface; observe → interpret → attribute, in that order.
- **Distinct properties:** factual correctness, reasoning quality, instruction compliance, calibration, consistency, task completion.
- **Hallucination:** false, fabricated, or unsupported generated content in a factual task.
- **Grounding:** evidence that supports the claim and its scope; citations help only if the source supports the claim.
- **Reasoning:** validity of links between information, constraints, intermediate results, and conclusions; explanations may not be faithful records of internal computation.
- **Calibration:** relationship between confidence and correctness across cases, not one lucky confident answer.
- **Attribution:** which components introduced, propagated, or failed to contain an error—proportional to evidence.
- **Mitigation:** narrowest adequate fix, verified against baseline and regressions.

## Mental Model

```text
observe (record input, config, output) → characterize failure type
  → competing hypotheses (model / context / retrieval / generation / app)
  → targeted test + mitigation → compare to baseline → state residual risk
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Symptom vs cause | Where it surfaces ≠ where it began |
| Correct vs compliant vs valid | Syntax/schema validity ≠ factual or semantic correctness |
| Consistency vs correctness | Stable can still be wrong |
| Explanation vs verified solution | Verify the solution, not the narrative |
| Raw model output vs final system result | Different observation points |
| LLM-07 diagnosis vs LLM-08 evaluation | Case investigation vs formal method |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Step-by-step decomposition | Inspectable reasoning | Local steps right, final answer wrong |
| Model self-check | Cheap second look | Not independent verification |
| Abstain / ask for clarification | Avoids unsupported claims | Lower task completion |
| Stricter constraints/validation | Contract compliance | Added latency/complexity |
| Broad prompt rewrites | Fast to try | Can mask or add regressions |

## Common Failure Modes

- Trusting fluency, confidence, or a long explanation as evidence
- Assuming RAG or citations guarantee a faithful answer
- Treating hard constraints and preferences alike
- Dropping constraints across multi-step work
- Reporting attempted tool actions as completed outcomes
- Prompt-tweaking before diagnosing; declaring victory from a few examples

## Interview Traps

- “Chain-of-thought shows how the model really thinks”
- “Lower temperature fixes hallucination”
- “Valid JSON means correct output”
- “Replay reproduces it, so we’ve proven the cause”
- Presenting a benchmark design where a debugging workflow is asked (LLM-08)

## High-Value Interview Questions

1. How do you separate hallucination, reasoning error, and instruction non-compliance?
2. A failure appears at the app boundary—how do you attribute it?
3. How do you verify a mitigation actually helped?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Behavior fundamentals / reasoning | [`01`](../../../docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/01-Model-Behavior-Fundamentals.md) · [`02`](../../../docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/02-Reasoning-Capabilities-and-Limitations.md) | Compressed |
| Factuality / instructions | [`03`](../../../docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/03-Factuality-Hallucination-and-Grounding.md) · [`04`](../../../docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/04-Instruction-Following-and-Constraint-Compliance.md) | Compressed |
| Consistency / calibration | [`05`](../../../docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/05-Consistency-Calibration-and-Behavioral-Variation.md) | Compressed |
| Attribution / mitigation | [`06`](../../../docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/06-Observable-Failure-Patterns-and-Attribution.md) · [`07`](../../../docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/07-Failure-Mitigation-and-Practical-Inspection.md) | Compressed |
| Scope | [`README.md`](../../../docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/README.md) | Boundaries |

## Notes

- Generation → LLM-05. Context → LLM-06. Formal evaluation → LLM-08. Retrieval quality → RET. Agent orchestration/tool execution → AGT. Governance/ops → ENT/PROD.
