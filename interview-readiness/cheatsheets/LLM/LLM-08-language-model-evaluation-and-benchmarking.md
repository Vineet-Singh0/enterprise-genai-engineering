---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - LLM-08.01
  - LLM-08.02
  - LLM-08.03
  - LLM-08.04
  - LLM-08.05
  - LLM-08.06
  - LLM-08.07
  - LLM-08.08
  - LLM-08.09
  - LLM-08.README
concepts_recalled:
  - Evaluation objectives and dataset integrity
  - Metrics, human evaluation, LLM-as-a-judge
  - Task and application-level evaluation
  - Benchmarking and statistical interpretation
  - Reproducible evaluation workflows
---

# Cheatsheet — LLM-08 Language Model Evaluation and Benchmarking

> **Mode:** compress · Does **not** own retrieval evaluation (RET-10), agent/trajectory evaluation (AGT), behavior diagnosis (LLM-07), model selection (LLM-10), or production monitoring (PROD)

## Chapter

`LLM-08` — Language Model Evaluation and Benchmarking

## Core Definition

- **Evaluation:** evidence that a model or application meets defined requirements; relevant, credible, and sufficient for the decision.
- **Related activities:** evaluation vs benchmarking vs regression testing vs production monitoring answer different questions.
- **Dataset integrity:** target population, coverage, label quality, splits; leakage/contamination; provenance and versioning.
- **Metrics:** each measures only some properties (exact match, BLEU/ROUGE overlap, semantic similarity, structured validity vs field correctness, factual vs grounded).
- **Human evaluation:** rubric, calibrated raters, disagreement as evidence; agreement ≠ correctness.
- **LLM-as-a-judge:** an evaluator that must itself be validated against independent labels.
- **Benchmark:** controlled comparison on a defined task suite and procedure.
- **Statistics:** uncertainty, paired designs, significance vs practical significance.
- **Reproducibility:** versioned inputs, persisted raw outputs, traceable reports.

## Mental Model

```text
decision → objective + success criteria → dataset → metrics/raters
  → controlled run (baseline, same conditions) → uncertainty → report
Evaluate at the level where the outcome matters; lower levels explain
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Validity vs correctness (structure vs content) | Schema-valid ≠ right |
| Factual correctness vs grounding | True claim may be unsupported by given evidence |
| Test-data contamination vs test-set overfitting | Different leakage routes |
| Model-output vs task vs application evaluation | Different units of success |
| Judge repeatability vs judge accuracy | Consistent can be consistently wrong |
| Statistical vs practical significance | A detectable gap may not matter |
| LLM-08 general method vs RET-10 retrieval evaluation | Retrieval metrics and design are RET-owned |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Automated judge | Scale, speed | Bias, circular validation |
| Human rubric | Interpretive quality | Cost, rater bias, disagreement |
| Single composite score | Easy ranking | Hides trade-offs; hard constraints get averaged away |
| Paired comparison | Controls case difficulty | Needs the same cases for all candidates |
| Large dataset | More power | Not automatically representative |
| Caching results | Saves cost | Stale results without invalidation rules |

## Common Failure Modes

- Declaring a winner from one score, one run, or a few examples
- Tuning the judge or prompts against the held-out set
- High judge accuracy that hides missed rare severe failures
- Comparing candidates under different conditions or prompts
- Multiple comparisons without accounting for them
- Unversioned datasets/prompts, so regressions can’t be explained

## Interview Traps

- “BLEU/ROUGE measure correctness”
- “Embedding similarity proves equivalence”
- “p < 0.05 means it’s worth shipping”
- “The judge model is stronger, so it needs no validation”
- Answering retrieval-quality questions with LLM-08 methods alone (RET-10)

## High-Value Interview Questions

1. How do you validate an LLM judge before trusting its pass rate?
2. How do you design a fair comparison of two model configurations?
3. When is an observed improvement credible rather than noise?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Foundations / data | [`01`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/01-Evaluation-Foundations-and-Objectives.md) · [`02`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/02-Evaluation-Dataset-Design-and-Data-Integrity.md) | Compressed |
| Metrics / human / judge | [`03`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/03-Metrics-for-Language-Model-Evaluation.md)–[`05`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/05-Automated-Evaluation-and-LLM-as-a-Judge.md) | Compressed |
| Task / application | [`06`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/06-Task-Specific-and-Application-Level-Evaluation.md) | Compressed |
| Benchmark / statistics | [`07`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/07-Benchmarking-and-Controlled-Model-Comparison.md) · [`08`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/08-Experimental-Design-and-Statistical-Interpretation.md) | Compressed |
| Reproducibility | [`09`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/09-Reproducible-Evaluation-Workflows-and-Practical-Lab.md) | Compressed |
| Scope | [`Readme.md`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/Readme.md) | Boundaries |

## Notes

- Retrieval evaluation → RET-10. Agent trajectories → AGT. Failure diagnosis → LLM-07. Selection decisions → LLM-10. Production monitoring → PROD.
