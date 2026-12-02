---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-10.01
  - AGT-10.02
  - AGT-10.03
  - AGT-10.README
concepts_recalled:
  - Agent task success and behavioral evaluation
  - Trajectory, tool, planning, and state evaluation
  - Agent evaluation sets, metrics, and regression testing
---

# Cheatsheet — AGT-10 Agent Evaluation & Behavioral Testing

> **Mode:** compress · Does **not** own retrieval evaluation or experimental design (RET-10), plan verification (AGT-05), or runtime safety controls (AGT-11)

## Chapter

`AGT-10` — Agent Evaluation & Behavioral Testing

## Core Definition

- **Task success:** the agent accomplished the intended task per defined requirements.
- **Functional vs behavioral correctness:** right result vs appropriate behavior producing it.
- **Trajectory:** ordered observable execution evidence of how the agent behaved.
- **Evaluation set / regression set:** curated cases for measuring quality and detecting degradation.
- **Evaluator:** component or person judging a specific property from sufficient evidence against explicit criteria.

## Mental Model / Execution Flow

```text
Task → agent execution → trajectory → evidence
  → behavioral evaluation → failure classification → engineering decision
  → (incidents become durable eval cases) → regression gates
```

Evaluation is a **measurement system**, not a single score. Classification says *what* failed; root-cause analysis says *why*.

**Boundary:** AGT-10 evaluates agent behavior—outcome, trajectory, tools, planning, state, termination. RET-10 owns retrieval-quality evaluation and experimental design; reference it only for retrieval sub-steps. Observability supplies evidence; evaluation interprets it.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Final answer vs behavior | Correct output does not prove correct behavior |
| Agent eval (AGT-10) vs retrieval eval (RET-10) | Different system property and methodology |
| Plan verification vs evaluation | One plan (AGT-05) vs performance across sets |
| Trajectory vs root cause | Sequence is evidence, not proof of causation |
| Evidence available vs sufficient | Judgment needs enough relevant evidence |
| Agent quality vs evaluation quality | Evaluators need their own validation |
| Golden vs regression set | Stable reference vs degradation detection |
| Metric vs truth | Aggregates can hide critical failures |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Deep trajectory evaluation | Catches hidden bad behavior | Cost; over-constraining valid paths |
| Outcome-only evaluation | Cheap, simple | Misses unsafe/wasteful paths |
| LLM judge | Scalable | Not ground truth; drift, bias |
| Strict reference answers | Clear scoring | Penalizes valid alternatives |
| Strict release thresholds | Prevent regressions | Slower releases |

## Failure Modes

- Single metric hides important failures
- Aggregate score masks severe segment failures
- Penalizing a valid alternate trajectory
- Dataset contamination or leakage; benchmark gaming
- Evaluator drift changes scores without agent change
- Stale golden dataset
- Unversioned eval artifacts → irreproducible results
- Production incidents never added as cases

## Interview Traps

- “Correct final answer = good agent”
- “One correct trajectory exists”
- “LLM judge score is objective”
- Treating RET-10 retrieval metrics as agent evaluation

## High-Value Interview Questions

1. Why evaluate trajectory, not just outcome?
2. How do you prevent aggregate metrics from hiding critical failures?
3. How do you validate an LLM judge?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Task success / behavior | [`docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/01-Agent-Task-Success-and-Behavioral-Evaluation.md`](../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/01-Agent-Task-Success-and-Behavioral-Evaluation.md) | Compressed |
| Trajectory / state | [`docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/02-Trajectory-Tool-Planning-and-State-Evaluation.md`](../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/02-Trajectory-Tool-Planning-and-State-Evaluation.md) | Compressed |
| Sets / metrics / regression | [`docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/03-Agent-Evaluation-Sets-Metrics-and-Regression-Testing.md`](../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/03-Agent-Evaluation-Sets-Metrics-and-Regression-Testing.md) | Compressed |
| Boundaries | [`docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/Readme.md`](../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/Readme.md) | Boundaries |

## Notes

- Runtime → AGT-02. Tools → AGT-03. Planning verification → AGT-05. Safety → AGT-11. Retrieval eval → RET-10. Synthesis → AGT-12.
