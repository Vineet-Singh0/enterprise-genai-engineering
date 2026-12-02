---
artifact_type: system-design
mode: design
sd_id: SD-04
title: Retrieval and Generation Evaluation System
domains: [RET, LLM, AGT]
canonical_lessons:
  primary: [RET-10.01, RET-10.02, RET-10.03, LLM-08.04, LLM-08.05, AGT-10.01]
  supporting: [RET-11.01, LLM-08.01, AGT-10.02, PROD-11.01]
  reference_only: [PROD-05.01, RET-09.01]
concepts_applied:
  - Separating retrieval blame from generation blame
  - Agent behavioral eval vs judge calibration
  - Release gates without metric worship
difficulty: advanced
estimated_time: 45-60 min
related_labs: [LAB-02, LAB-06, LAB-08]
interview_format: timed
---

# SD-04 — Retrieval and Generation Evaluation System

> **Mode:** design · Timed interview pack (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> Design an **evaluation system**, not a single leaderboard screenshot

## Problem / Users

A team ships RAG + optional tools. Stakeholders ask “is quality good?” Debates mix:

- retrieval metrics
- answer rubrics
- LLM-as-judge scores
- agent trajectory success
- production thumbs-up

Design an evaluation **architecture** that assigns the right method to the right question and feeds release gates honestly.

## Requirements

### Functional

- Store versioned datasets: queries, relevance judgments, conversation/tool traces, human labels.
- Run **retrieval eval** (Recall@k, Precision@k, MRR; unanswerable held out of answerable means).
- Run **generation/application eval** with rubrics (human and/or automated).
- Run **agent behavioral eval** (task success, tool-call accuracy, termination)—without capturing hidden CoT as a product requirement.
- Calibrate judges against human labels before trusting them (agreement, bias slices).
- Produce comparable reports across config versions (baseline vs candidate).

### Non-functional

- Reproducible runs (pins for model, prompt, index, dataset version).
- Cheap enough for PR/nightly; deeper suites pre-release.
- No fake statistical confidence from n=10 toy sets.

## Constraints and Assumptions

```text
RET-10  → retrieval quality questions
LLM-08  → generation/judge methodology
AGT-10  → agent behavior
PROD-11 → lifecycle gates (supporting)
PROD-05 → online telemetry (reference; not a substitute for offline eval)
```

**Assumptions:** you can maintain a modest golden set; full crowd-eval org is optional.

## Architecture

```text
Artifact registry (prompts, index build id, model ids, agent policies)
        ↓
Eval orchestrator
  ├─ Retrieval runner → metrics + failure taxonomy hooks
  ├─ Generation runner → rubric scores / task checks
  ├─ Agent harness → trajectory + tool success
  └─ Judge calibrator → agreement vs human labels
        ↓
Report + gate decision (pass / fail / waive with owner)
        ↓
Optional: sample online traces → offline review queue
```

## Data / Retrieval

- Judgment sets with graded or binary relevance; document **no-answer** categories separately.
- Keep retrieval reports independent of answer text so you can blame the right stage.

## Model / LLM Layer

- Judges are models with bias risk—calibrate; don’t treat agreement on 10 toys as production validation.
- Application eval may use deterministic checkers when possible (exact IDs, schema validity).

## Tools / Orchestration

- Agent eval needs a harness with deterministic fixtures; production tools stubbed or sandboxed.
- Trajectory capture: actions/observations—not a requirement to store private chain-of-thought.

## Evaluation

Meta: this pack *is* the eval system. Define gates like:

- Retrieval: no regression beyond ε on core slices; unanswerable handling intact.
- Generation: rubric floor + citation checks if RAG.
- Agent: zero illegal tool executions on suite; task success floor.
- Judge: calibrated or disabled for gating.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Metric worship (Recall↑ answer↓) | Paired reports | Stage blame; don’t ship on one number |
| Unanswerable mixed into means | Dataset audit | Hold out / separate taxonomy |
| Uncalibrated judge gates | Disagreement analysis | Human labels; revise rubric |
| Flaky agent eval | Non-determinism | Seed/mocks; fix harness |
| Online thumbs replace offline | Incident reviews | Keep both; different jobs |

## Security

- Eval corpora may contain sensitive docs—access control and retention.
- Don’t log raw PII from production sampling without policy.

## Cost / Latency

- Judge calls and large ablations dominate cost—tier suites (smoke / full / release).
- Cache retrieval results when only the generator prompt changes.

## Scaling

- Breaks first: human labeling capacity, then judge spend, then storage of traces.
- Levers: active learning for labels, slice-based sampling, shared fixtures across teams.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Human-only rubrics | Trust | Slow/expensive | High-stakes launches |
| LLM judge | Speed | Bias/drift | After calibration |
| Retrieval-only gates | Cheap | Misses answer errors | Early retrieval work |
| Single blended score | Simple narrative | Hides stage failures | Avoid for gates |
| Huge public benchmarks | Marketing | Poor workload fit | Supplement, don’t replace |

## Interview Discussion Points

1. How do you separate retrieval failure from generation failure in a report?
2. When is MRR more informative than Recall@k?
3. Why calibrate an LLM judge before using it as a gate?
4. What belongs in agent behavioral eval vs model quality eval?
5. How small can a golden set be before gates become theater?
6. What online signals would send a case back to offline review?
7. How do you compare two RAG configs fairly?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Eval questions / test queries | [`RET-10.01`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/01-Retrieval-Evaluation-Questions-and-Test-Queries.md) | primary |
| Judgments / metrics | [`RET-10.02`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md) | primary |
| Baselines / ablations | [`RET-10.03`](../../../docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/03-Baselines-Controlled-Experiments-and-Ablations.md) | primary |
| Human rubrics / LLM judge | [`LLM-08.04`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/04-Human-Evaluation-and-Rubric-Design.md) · [`LLM-08.05`](../../../docs/03-LLM/LLM-08-Language-Model-Evaluation-and-Benchmarking/05-Automated-Evaluation-and-LLM-as-a-Judge.md) | primary |
| Agent task success | [`AGT-10.01`](../../../docs/05-AGT/AGT-10-Agent-Evaluation-and-Behavioral-Testing/01-Agent-Task-Success-and-Behavioral-Evaluation.md) | primary |
| Triage / eval foundations / trajectory / lifecycle | RET-11.01, LLM-08.01, AGT-10.02, PROD-11.01 | supporting |
| Telemetry / ranking | PROD-05.01, RET-09.01 | reference_only |

## Notes / Non-goals

- Not a RAGAS/DeepEval tutorial. Frameworks optional after the architecture is clear.
- Labs: [LAB-02](../../labs/RET/retrieval-evaluation-mini/), [LAB-06](../../labs/AGT/agent-evaluation-harness-mini/), [LAB-08](../../labs/LLM/llm-judge-calibration-mini/).
