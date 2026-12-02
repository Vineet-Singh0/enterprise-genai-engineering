---
artifact_type: debugging
mode: debug
dbg_id: DBG-06
title: LLM Edge p99 Spike and Retry Storm
domains: [PROD, LLM, ENG]
canonical_lessons:
  primary: [PROD-06.02, PROD-03.02, PROD-06.01, PROD-05.01, PROD-03.01]
  supporting: [PROD-08.01, ENG-06.01, LLM-05.07]
  reference_only: [PROD-07.01, ENT-09.01]
concepts_applied:
  - Timeout and retry classification
  - Self-inflicted load amplification
  - Backpressure vs blind retry
difficulty: advanced
estimated_time: 25-40 min
related_labs: [LAB-07]
related_system_design: [SD-03, SD-08]
related_project_stories: [PS-06]
interview_format: timed-debug
incident_honesty: synthetic
---

# DBG-06 — LLM Edge p99 Spike and Retry Storm

> **Mode:** debug · ~25–40 min  
> **Honesty:** synthetic edge incident · production-shaped patterns, lab-scale claims only

## Incident / Symptom

LLM API edge p99 latency explodes; error rate up; provider status page shows elevated latency. Client teams say “your gateway is broken.” Cost dashboard spikes.

## Constraints

- Protect the dependency and yourselves; don’t amplify load
- Reuse classic limiter/queue thinking (CSD-02/08) — no “LLM magic” retries

## Artifacts You Get

```text
[synthetic]
edge:
  timeout=3s  retries=5  backoff=none
  concurrency unlimited
metrics:
  provider_p95=2.5s  edge_p99=18s  retry_rate=4.2x
  429/5xx from provider rising
  client timeouts rising too
```

## Hypotheses Board

| Hypothesis | Why plausible | How to confirm / kill |
|---|---|---|
| Retry amplification | retries=5, no jitter | Correlate retry_rate vs provider errors |
| Timeout too aggressive | 3s < provider_p95 | Compare budgets |
| No admission control | unlimited concurrency | Queue depth / in-flight |
| Provider total outage | Status page | But self-harm still possible via retries |

## Localization Path

```text
p99 up?
  → Classify errors (timeout, 429, 5xx)
  → Measure retries per original request
  → Check timeout vs dependency latency
  → Check admission/queue / fail-fast policy
```

## Likely Root Causes

| Rank | Cause | Evidence | First fix |
|---|---|---|---|
| 1 | Blind retries amplify load | retry_rate 4.2x, no backoff | Cap retries; jitter; retry only idempotent/safe classes |
| 2 | Timeout < dependency reality | 3s vs p95 2.5s+ | Align budgets; separate TTFB vs total |
| 3 | No shed/backpressure | unlimited concurrency | Queue + load shed (CSD-08 mindset) |

## Fix and Verify

- Retry taxonomy: no retry on 400; bounded retry on 429/503 with Retry-After/jitter
- Canary: retry_rate ≈ 1.x under provider stress test
- Pair with rate limits (CSD-02) at the edge

## Anti-Patterns (what not to do first)

- Raise retries to “push through”
- Restart pods as root cause analysis
- Invent a special LLM-only retry folklore separate from PROD-06

## Interview Discussion Points

1. When is retry the wrong tool?
2. How do timeouts interact with streaming?
3. What SLI would you page on first?
4. How do you explain cost spikes during an outage?
5. Which classic packs help immediately (CSD-02/08)?
6. How would LAB-07 / PS-06 have prepared you?
7. Fail-open vs fail-closed for paid inference?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Isolation / retries / backpressure | [`PROD-06.02`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | primary |
| Queues / concurrency | [`PROD-03.02`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md) | primary |
| SLOs | [`PROD-06.01`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md) | primary |
| Serving fundamentals | [`PROD-03.01`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/01-Production-Inference-and-Model-Serving.md) | primary |
| Telemetry | [`PROD-05.01`](../../../docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md) | primary |

## Related Artifacts

- Lab: [LAB-07](../../labs/PROD/production-llm-service-mini/)
- SD: [SD-03](../../system-design/SD-03-production-llm-api-serving-edge/) · [SD-08](../../system-design/SD-08-cost-latency-reliability-under-load/)
- Story: [PS-06](../../project-stories/PS-06-production-llm-api-service-boundary/)
- Classic: [CSD-02](../../system-design/CSD-02-distributed-rate-limiter/) · [CSD-08](../../system-design/CSD-08-async-job-queue-workers/)

## Notes / Non-goals

- Not a vendor status-page reading course · Ceiling: **synthetic**
