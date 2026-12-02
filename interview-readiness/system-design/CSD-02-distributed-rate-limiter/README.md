---
artifact_type: system-design
mode: design
sd_id: CSD-02
track: classic
title: Distributed Rate Limiter
domains: [ENG, PROD]
canonical_lessons:
  primary: [ENG-10.01, ENG-10.03, ENG-10.07, PROD-06.02, PROD-03.02]
  supporting: [ENG-06.04, PROD-06.01, PROD-07.01, ENG-07.05]
  reference_only: [PROD-05.01, ENG-03.01]
concepts_applied:
  - Token bucket / sliding window limiting
  - Shared-state distributed enforcement
  - Accuracy vs latency under concurrency
difficulty: intermediate
estimated_time: 45-60 min
related_labs: []
interview_format: timed
research_basis: Top infra question — SWE Helper, SystemRound, SysDesignPrep, Firecode
---

# CSD-02 — Distributed Rate Limiter

> **Mode:** design · Classic track · Timed interview (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`

## Problem / Users

APIs need per-tenant / per-IP / per-endpoint quotas so one client cannot exhaust shared capacity. Multiple gateway instances must enforce limits consistently enough for business rules.

**Research note:** Rate limiting appears across common interview lists as the canonical distributed shared-state + concurrency problem.

## Requirements

### Functional

- Allow or reject each request under configured quotas (e.g. N req/min).
- Support multiple dimensions (tenant, IP, API-key, route).
- Return standard signals (`429`, `Retry-After` where applicable).
- Admin APIs to set/update quotas.

### Non-functional

- Decision latency tiny vs request budget (sub-ms to low-ms typical discussion).
- Correct enough under concurrency (define accuracy tolerance).
- Survive limiter-store blips with a documented fail-open vs fail-closed policy.

## Constraints and Assumptions

```text
Local in-memory counters ≠ distributed truth
Eventual consistency may over-allow briefly — say if that’s acceptable
Fail-open protects availability; fail-closed protects dependency
```

## Architecture

```text
Request → API Gateway / sidecar
  → Rate limiter client
       → shared store (atomic incr / token ops)
       → decision allow|deny + remaining
  → upstream service (if allow)
```

**Algorithms to compare:** fixed window, sliding window log/counter, token bucket, leaky bucket. Call out burst behavior and multi-instance races.

## Data / Retrieval

- Keys: `{tenant}:{route}:{window}` or token-bucket state.
- TTL aligned to windows; careful with clock skew across nodes.

## Model / LLM Layer

N/A. (GenAI serving may *consume* this — SD-03/SD-08.)

## Tools / Orchestration

N/A.

## Evaluation

- Concurrency tests: N parallel requests near quota boundary.
- Multi-instance tests: two gateways, one store.
- Chaos: store latency spike / outage → verify fail policy.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Race over-allows | Integration tests | Lua/txn atomic ops; accept bounded error |
| Hot key tenant | Store CPU | Shard keys; hierarchical limits |
| Store outage | Errors | Fail-closed for paid abuse paths; document |
| Retry storms after 429 | Upstream load | Jittered client retries; Retry-After |

## Security

- Authenticated identity for tenant limits (don’t trust spoofable headers alone).
- Admin quota changes audited.

## Cost / Latency

- Extra RTT to store on every request — batch/local token caches only with known error bounds.

## Scaling

- Breaks first: hot keys and store QPS.
- Levers: local/global hybrid limits, read replicas (with accuracy cost), regional stores.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Fixed window | Simple | Boundary burst | Low stakes |
| Sliding window | Smoother | More state/compute | Fairness matters |
| Token bucket | Controlled bursts | Tuning complexity | APIs with bursts |
| Strict accuracy | Billing fairness | Latency/availability | Paid tiers |
| Approximate | Speed | Over-allow | Best-effort public APIs |

## Interview Discussion Points

1. Why is in-process rate limiting insufficient behind a load balancer?
2. Compare token bucket vs sliding window for your API.
3. How do you prevent two instances from both allowing the Nth request?
4. Fail-open or fail-closed when Redis is down—defend it.
5. How do tenant + IP + route limits compose?
6. What does “good enough accuracy” mean quantitatively?
7. How does this differ from admission control / load shedding (PROD-06)?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Concurrency fundamentals | [`ENG-10.01`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/01-Concurrency-Fundamentals.md) | primary |
| Races | [`ENG-10.03`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/03-Race-Conditions-and-Data-Races.md) | primary |
| Coordination / queues mindset | [`ENG-10.07`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/07-Communication-and-Coordination-Between-Tasks.md) | primary |
| Backpressure / isolation | [`PROD-06.02`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | primary |
| Queues/concurrency serving patterns | [`PROD-03.02`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md) | primary |
| HTTP / SLOs / capacity / indexing / telemetry | ENG-06.04, PROD-06.01, PROD-07.01, ENG-07.05, PROD-05.01 | supporting / reference_only |

## Notes / Non-goals

- Not WAF product design. Not GenAI-specific threat design (SD-05).
- Classic building block for [CSD-01](../CSD-01-url-shortener/) (protect create) and GenAI [SD-03](../SD-03-production-llm-api-serving-edge/) / [SD-08](../SD-08-cost-latency-reliability-under-load/) (protect inference edge — reuse this pack; do not invent “LLM rate limiter” lore).
