---
artifact_type: lab
mode: apply
lab_id: LAB-07
type: design-and-build
domains: [PROD, LLM, ENG]
canonical_lessons:
  primary: [PROD-03.01, PROD-03.02, PROD-05.01, PROD-05.02, PROD-06.01, LLM-05.07]
  supporting: [PROD-02.01, PROD-02.02, ENG-06.01, ENG-08.01]
  reference_only: [PROD-04.README, PROD-08.README, LLM-05.03]
concepts_applied:
  - Serving boundary over an inference dependency
  - Validation, timeouts, retries
  - Streaming path and stream failure
  - Latency/cost observability hooks
difficulty: advanced
estimated_time: 4-8 hours
execution_modes: [mock, real-optional]
project_story_candidate: true
---

# LAB-07 — Production LLM Service

> **Mode:** apply · Does **not** own PROD/LLM concepts · Canonical teaching remains in `docs/`  
> **Default:** mock provider · FastAPI serving surface · no paid API

## Goal

Build a small production-oriented LLM **service boundary**: validate requests, call an inference dependency, enforce timeout/retry policy, support streaming, and emit measurable latency/cost signals.

## Concepts Applied

- Serving vs generation ownership (PROD serving wraps LLM generation)
- Retryable vs non-retryable failures
- Observability hooks (attempts, latency_ms, cost_units, traces)

## Learning Objectives

Implement and observe:

```text
request → validate → provider call → timeout/retry policy → response/error → traces
```

## Domains and Canonical Lessons

| Domain | Role |
|---|---|
| PROD | primary — serving, observability, reliability controls |
| LLM | primary map entry LLM-05.07 streaming semantics (applied at boundary) |
| ENG | supporting — API/client engineering |

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Inference serving | [`PROD-03.01`](../../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/01-Production-Inference-and-Model-Serving.md) | primary |
| Concurrency/streaming serving | [`PROD-03.02`](../../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md) | primary |
| Observability | PROD-05.01 / PROD-05.02 | primary — traces/latency/cost hooks |
| Reliability/continuity | PROD-06.01 | primary — timeout/retry |
| Streaming generation | [`LLM-05.07`](../../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/07-Streaming-Generation-and-Output-Semantics.md) | primary |

## Prerequisites

PROD-03, PROD-05, LLM-05 READMEs · Python ≥3.10 · `uv`

## Difficulty

`advanced`

## Estimated Time

`4–8 hours`

## Architecture / Mental Model

```text
Client → FastAPI /v1/generate
           → LLMService (validate, timeout, retry)
                → MockLLMProvider (deterministic)
           ← text | typed error_class + traces
```

## Project Structure

```text
production-llm-service-mini/
├── README.md
├── requirements.txt
├── run_tests.py
└── src/
    ├── provider.py
    ├── service.py
    ├── app.py
    └── __main__.py
```

## Setup / Dependencies

```bash
# Verified: fastapi 0.165.0, httpx 0.28.1
uv run --with 'fastapi>=0.115,<1' --with 'httpx>=0.27' --python 3.12 python run_tests.py
```

FastAPI is used as the serving surface required by the curated map — this is not a FastAPI tutorial.

## Implementation Steps

1. Read `provider.py` — fail modes.
2. Read `service.py` — validation/timeout/retry policy.
3. Read `app.py` — HTTP boundary.
4. Run `--demo all`; record measured latency/cost fields (lab signals).

## How to Run

```bash
cd interview-readiness/labs/PROD/production-llm-service-mini
uv run --with 'fastapi>=0.115,<1' --with 'httpx>=0.27' --python 3.12 python -m src --demo all
uv run --with 'fastapi>=0.115,<1' --with 'httpx>=0.27' --python 3.12 python run_tests.py
```

## Expected Behavior

Lab-scale measurement, not a production benchmark.

| Scenario | Expected |
|---|---|
| success | ok=true, MOCK text, attempts=1 |
| validation | error_class=validation |
| timeout | error_class=timeout |
| retry then ok | ok=true after transient failures |
| retry exhausted | error_class=retry_exhausted |
| non_retryable | attempts=1 |
| stream_fail | ConnectionError / stream_failure |

## Tests

Behavioral tests cover validation, success, timeout, retry, exhaustion, non-retryable, streaming, HTTP health/generate.

## Failure Modes

See scenarios above. Traces must show attempt history.

## Engineering Trade-offs

- mock provider vs real adapter
- retry amplification vs fail-fast
- streaming UX vs partial failure complexity
- FastAPI convenience vs minimal stdlib server

## Production Perspective

Release gates, autoscaling, authn/z, and multi-region routing are out of scope (PROD-04/08 reference).

## Interview Questions

1. Who owns timeout policy — serving or generation?
2. Why classify retryable vs non-retryable errors?
3. What does `cost_units` mean if it’s not real currency?
4. How would you add a real provider without rewriting the service?

## Limitations

- Mock provider only by default
- Single-process TestClient demos
- Not a full deploy/K8s lab — see [LAB-11](../docker-k8s-ci-eval-gate/) for packaging + CI eval gate

## Extensions

- Optional real-provider adapter behind env flag
- [LAB-11](../docker-k8s-ci-eval-gate/) packaging + CI evaluation gate

## Cleanup / Reset

No external resources.

## Ownership Reminder

Applies PROD/LLM serving concepts; does not re-teach inference internals.
