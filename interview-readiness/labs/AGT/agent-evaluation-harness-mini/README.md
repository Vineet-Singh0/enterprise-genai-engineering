---
artifact_type: lab
mode: apply
lab_id: LAB-06
type: evaluate
domains: [AGT, LLM]
canonical_lessons:
  primary: [AGT-10.01, AGT-10.02, AGT-10.03]
  supporting: [AGT-02.02, AGT-03.02, LLM-08.01]
  reference_only: [PROD-11.02, RET-10.02]
concepts_applied:
  - Task success evaluation
  - Tool-call accuracy
  - Trajectory and termination checks
  - Deterministic agent regression harness
difficulty: intermediate
estimated_time: 3-5 hours
execution_modes: [mock]
project_story_candidate: true
---

# LAB-06 — Agent Evaluation Harness

> **Mode:** apply · Does **not** own AGT-10 concepts · Canonical teaching remains in `docs/`  
> **Runtime:** framework-free · deterministic agent fixture · deterministic evaluator · no LLM judge

## Goal

Build a small harness that runs an agent against explicit test cases and measures **observable behavior**.

Core distinction:

```text
Agent quality     = Did the agent behave correctly?
Evaluation quality = Can we trust the measurement?
```

## Concepts Applied

- Explicit evaluation cases with expected tools/status/termination
- Trajectory capture without hidden chain-of-thought
- Dimension scores + failure labels (not a single opaque number)
- Deliberate bad trajectories detected by the harness

## Learning Objectives

Evaluate:

```text
task success · tool-call accuracy · trajectory · termination · failure behavior
```

Diagnose whether a miss is agent error, tool error, trajectory error, termination error, evaluator error, or a poorly specified case.

## Engineering Problem / Scenario

You have a deterministic agent fixture. Create ~10 cases, run them, score dimensions, and produce a regression-style report.

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| AGT | primary — agent behavioral evaluation |
| LLM | supporting — evaluator methodology boundary (LLM-08); **no LLM-as-judge here** |

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Task success / behavioral eval | [`AGT-10.01`](../../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/01-Agent-Task-Success-and-Behavioral-Evaluation.md) | primary |
| Trajectory / tool evaluation | [`AGT-10.02`](../../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/02-Trajectory-Tool-Planning-and-State-Evaluation.md) | primary |
| Sets / metrics / regression | [`AGT-10.03`](../../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/03-Agent-Evaluation-Sets-Metrics-and-Regression-Testing.md) | primary |
| Observation/continuation | AGT-02.02 | supporting |
| Tool invocation | AGT-03.02 | supporting |
| LLM evaluation methodology | LLM-08.01 | supporting boundary only |

## Prerequisites

- LAB-03 helpful for runtime intuition; **this lab does not import LAB-03/05**
- AGT-10 chapter README
- Python ≥ 3.10; prefer `uv`

## Difficulty

`intermediate`

## Estimated Time

`3–5 hours`

## Architecture / Mental Model

```text
cases (expected behavior)
        ↓
agent_fixture.run_agent(task, mode) → Trajectory
        ↓
scorers.score_case → dimension booleans + failure labels
        ↓
aggregate → rates + overall (lab-scale)
```

### Scoring methodology (documented)

Per case, five boolean dimensions:

1. `task_success`
2. `tool_call_accuracy`
3. `trajectory_ok`
4. `termination_ok`
5. `failure_behavior_ok`

**Overall** = mean over cases of (mean of the five booleans).  
This is a **lab-scale** summary, not a statistically validated production quality score.

## Project Structure

```text
agent-evaluation-harness-mini/
├── README.md
├── requirements.txt
├── run_tests.py
└── src/
    ├── agent_fixture.py
    ├── cases.py
    ├── scorers.py
    ├── harness.py
    └── __main__.py
```

## Environment / Dependencies

stdlib only. No RAGAS / DeepEval / LangSmith / LangGraph required.

## Implementation Steps

1. Read `cases.py` — note success vs intentional failure cases.
2. Read `agent_fixture.py` — independent SUT; modes create different behaviors.
3. Read `scorers.py` — dimension definitions.
4. Run the suite; inspect failures for `case-04` / `case-08`.
5. Ask: is the agent wrong, or is the case underspecified?

## How to Run

```bash
cd interview-readiness/labs/AGT/agent-evaluation-harness-mini
uv run --python 3.12 python -m src --demo all
uv run --python 3.12 python run_tests.py
```

## Expected Behavior

Lab-scale measurement, not a production benchmark.

- 10 cases execute
- At least `case-04` (wrong tool) and `case-08` (budget) appear under Failures
- Overall is in `[0, 1]` and documented as a simple mean

## Tests

```bash
uv run --python 3.12 python run_tests.py
```

Covers case loading, scoring dimensions, wrong-tool detection, budget detection, aggregate, synthetic bad trajectory.

## Failure Modes / Analysis

Ask for each miss:

```text
What failed?
Was the agent wrong?
Was the tool wrong?
Was the trajectory wrong?
Was termination wrong?
Was the evaluator wrong?
Was the test case poorly specified?
```

### Evaluation quality caveats

A high overall score can still be misleading if cases are too easy, expectations underspecified, duplicates dominate, the evaluator is inconsistent, or cases leak implementation assumptions.

## Engineering Trade-offs

- deterministic evaluator vs LLM-as-judge ( deferred to LLM-08 / LAB-08)
- small case set vs statistical confidence
- boolean dimensions vs graded rubrics
- independent fixture vs coupling to LAB-03/05 implementations

## Production Perspective

Production harnesses add larger sets, versioning, CI gates, flake control, and human review. PROD-11 / RET-10 are reference-only here.

## Interview Questions

1. Why can task success be high while tool-call accuracy is low?
2. When is trajectory evaluation more informative than final-answer checks?
3. How would you detect that the evaluator—not the agent—is wrong?
4. Why avoid LLM-as-judge for this lab’s default path?
5. How does LAB-06 differ from LAB-05?

## Limitations

- ~10 cases only
- Deterministic fixture, not a production agent
- No LLM judge / no cloud eval platforms

## Extensions

- Optional comparison to Promptfoo/RAGAS **after** this baseline
- Add state-transition expectations if evaluating LAB-05-like agents (still without importing them)

## Cleanup / Reset

No external services.

## Ownership Reminder

This lab **applies** AGT-10. It does not re-own agent evaluation curriculum or LLM-08 judge calibration.
