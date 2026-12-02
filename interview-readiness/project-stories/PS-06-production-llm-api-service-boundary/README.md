---
artifact_type: project-story
mode: narrate
ps_id: PS-06
title: Production LLM API Service Boundary
source_lab: LAB-07
related_system_design: [SD-03, SD-08]
domains: [PROD, LLM, ENG]
canonical_lessons:
  primary: [PROD-03.01, PROD-03.02, PROD-05.01, PROD-06.01, PROD-06.02]
  supporting: [PROD-05.02, LLM-05.07, ENG-06.01]
  reference_only: [PROD-07.01, PROD-08.01]
concepts_applied:
  - Request validation and inference dependency boundary
  - Timeout retry streaming and cost/latency signals
  - Reusing classic rate-limit / queue / cache building blocks
difficulty: advanced
estimated_time: 8-12 min
interview_format: behavioral-technical
honesty_ceiling: production-shaped
---

# PS-06 — Production LLM API Service Boundary

> **Mode:** narrate · ~8–12 min  
> **Source:** [LAB-07](../../labs/PROD/production-llm-service-mini/)  
> **Honesty:** production-**shaped** mini service — real patterns, lab-scale traffic; not a hyperscale SRE war story

## Pitch (30 seconds)

I owned an LLM API edge that validates requests, talks to an inference dependency with timeout/retry policy, supports streaming, and emits latency/cost signals you can actually operate on.

## Situation

- Product needs a stable `/v1/chat`-style boundary; model provider is a flaky dependency.
- Without an edge, every client reinvents retries and nobody can attribute cost or tail latency.

## Scope You Own

- Service boundary: validation, concurrency/queues mindset, timeouts, retries, streaming, telemetry
- **Not** owning: full FinOps org process, RAG/agent internals; packaging/CI gate depth → [LAB-11](../../labs/PROD/docker-k8s-ci-eval-gate/)

## Approach

```text
Client → API validate → inference client (timeout/retry)
  → stream or complete → metrics (latency, tokens/cost) → errors classified
```

Lab core is validate / timeout / retry / stream / telemetry. Admission queues, distributed rate limits, and cache are **hardening / classic building-block** next steps ([CSD-02](../../system-design/CSD-02-distributed-rate-limiter/), [CSD-07](../../system-design/CSD-07-distributed-cache/), [CSD-08](../../system-design/CSD-08-async-job-queue-workers/)) — do not invent “LLM-only” lore or claim the mini lab already ran a full queue edge.

## Decisions and Trade-offs

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| Edge ownership | Explicit service boundary | Call provider from every feature | One policy + telemetry place |
| Retries | Classified / bounded | Blind retry storms | Protects dependency + self |
| Streaming | First-class path | Buffer-only | UX + TTFB ownership |
| Load | Queue/backpressure mindset | Infinite accept | Survives bursts |

## What Broke / How You Diagnosed

| Symptom | Root cause | Fix / mitigation | Signal |
|---|---|---|---|
| Tail latency spike | Provider slow + retry amplification | Tighten budgets; fail faster | p99 + retry rate |
| Cost surprise | Unbounded tokens / fan-out | Quotas + cost metrics | $/request |
| Cascade | Retry storm | Jitter, caps, shed | Dependency error class |

## Evidence (honest)

- Local FastAPI-style mini service behavior from LAB-07
- Measurable latency/cost hooks in mock/real-optional mode
- **Do not claim:** multi-region SLO proofs or real $ burn charts from this lab alone

## Production Hardening (if asked “what next?”)

1. Regional failover + provider abstraction (SD-03)  
2. Load testing & cost/latency under sustained load (SD-08)  
3. Authn/z, abuse rate limits (CSD-02), async offload (CSD-08)

## Interview Follow-ups

1. What belongs in the edge vs inside the model client SDK?
2. When do you retry vs fail closed?
3. How do you attribute cost to a tenant?
4. How does streaming change timeout design?
5. What breaks first under a traffic spike?
6. Which classic SD packs would you reuse tomorrow?
7. How would you explain this vs “we just use the OpenAI SDK in the app”?

## Canonical Lessons

| Concept | Canonical Lesson | How this story uses it |
|---|---|---|
| Serving fundamentals | [`PROD-03.01`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/01-Production-Inference-and-Model-Serving.md) | primary |
| Queues / concurrency | [`PROD-03.02`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md) | primary |
| Observability | [`PROD-05.01`](../../../docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md) | primary |
| SLOs | [`PROD-06.01`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md) | primary |
| Isolation / retries | [`PROD-06.02`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | primary |

## Related Artifacts

- Lab: [LAB-07](../../labs/PROD/production-llm-service-mini/)
- SD: [SD-03](../../system-design/SD-03-production-llm-api-serving-edge/) · [SD-08](../../system-design/SD-08-cost-latency-reliability-under-load/)
- Classic blocks: CSD-02 / CSD-07 / CSD-08

## Notes / Non-goals

- Not a Kubernetes deep dive · Ceiling: **production-shaped** (patterns real; scale claims modest)
