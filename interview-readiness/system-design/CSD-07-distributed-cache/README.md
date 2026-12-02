---
artifact_type: system-design
mode: design
sd_id: CSD-07
track: classic
title: Distributed Cache
domains: [ENG, PROD]
canonical_lessons:
  primary: [ENG-01.03, ENG-10.03, ENG-07.05, PROD-06.02, PROD-07.01]
  supporting: [ENG-10.01, ENG-10.07, PROD-06.01, PROD-05.01]
  reference_only: [ENG-03.01, ENG-06.01]
concepts_applied:
  - Cache-aside and related patterns
  - Stampede control and consistency
  - Sharding and failure modes
difficulty: intermediate
estimated_time: 45-60 min
related_labs: []
interview_format: timed
research_basis: Distributed cache appears as infrastructure building-block across SD prep corpora
---

# CSD-07 — Distributed Cache

> **Mode:** design · Classic track · Timed interview (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`

## Problem / Users

A read-heavy API hammers the database. Design a distributed cache tier that cuts latency and DB load without creating consistency disasters or stampedes.

## Requirements

### Functional

- Get/set/delete by key; TTL support.
- Integration pattern with services (cache-aside as default).
- Optional: pub/sub invalidation across nodes.

### Non-functional

- High hit ratio for hot keys; predictable miss behavior.
- Horizontal scale via sharding.
- Failure of cache must not corrupt source of truth (DB remains authoritative unless stated otherwise).

## Constraints and Assumptions

```text
Cache is usually a performance layer, not source of truth
Stampede on expiry can recreate the original outage
Consistency model must be explicit (TTL eventual vs strong invalidate)
```

## Architecture

```text
Service → get(key)
  → cache hit → return
  → cache miss → singleflight/lock → DB → set cache → return
Admin/update path → DB write → delete/invalidate cache key
Cache cluster: sharded nodes + optional replicas
```

**Patterns to compare:** cache-aside, read-through, write-through, write-behind — pick defaults carefully.

## Data / Retrieval

- Key design: include namespace/version to avoid collisions.
- Eviction: LRU/LFU/TTL — match workload.
- Negative caching for misses (with short TTL) optional.

## Model / LLM Layer

N/A. (LLM KV-cache is a different concept — LLM-05; don’t conflate.)

## Tools / Orchestration

Invalidation workers / message bus optional for multi-service coherence.

## Evaluation

- Hit ratio, miss latency, DB QPS before/after.
- Stampede test on hot key expiry.
- Node kill: availability and cold-cache behavior.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Thundering herd | DB spike at TTL | Soft expire; singleflight; jitter TTL |
| Stale reads | Version bugs | Shorter TTL; explicit invalidate |
| Hot key | Node CPU | Replicate hot key; split key |
| Cache down | Errors | Bypass to DB with shed; don’t dual-write chaos |

## Security

- Auth to cache network; no sensitive data without encryption/policy.
- Multi-tenant key prefix isolation.

## Cost / Latency

- Memory cost vs DB cost — size working set intentionally.
- Serialization overhead matters at high QPS.

## Scaling

- Breaks first: hot keys and memory pressure.
- Levers: shard by key hash, add replicas for reads, tiered local+remote cache.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Cache-aside | Simple, resilient | Stampede risk | Default |
| Write-through | Fresher reads | Write latency | Stronger freshness |
| Write-behind | Fast writes | Durability risk | Rare; careful |
| Long TTL | Hit ratio | Stale | Stable data |
| Short TTL | Fresher | More DB | Mutable data |

## Interview Discussion Points

1. Why is cache-aside usually the default?
2. How do you stop a stampede when a hot key expires?
3. How do you choose shard keys?
4. What consistency do callers observe after a write?
5. How is this different from CDN caching?
6. What happens when the entire cache cluster restarts?
7. Where would you place cache in SD-01 RAG or SD-03 serving—and what not to cache?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Computing / memory intuition | [`ENG-01.03`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/03-Memory-Hierarchy.md) | primary — why cache exists |
| Race conditions | [`ENG-10.03`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/03-Race-Conditions-and-Data-Races.md) | primary — stampede / concurrent fill |
| Indexing | [`ENG-07.05`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/05-Indexing-Fundamentals.md) | primary — key lookup mindset |
| Isolation / retries | [`PROD-06.02`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | primary — dependency failure |
| Capacity / scaling | [`PROD-07.01`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md) | primary — shard/hot-key levers |
| Shared state / SLOs / networking | ENG-10.01, ENG-10.07, PROD-06.01, PROD-05.01, ENG-03.01, ENG-06.01 | supporting / reference_only |

## Notes / Non-goals

- Not Redis internals course. Not LLM KV-cache design.
- Classic building block for [CSD-01](../CSD-01-url-shortener/) redirects and GenAI [SD-01](../SD-01-internal-rag-knowledge-assistant/) / [SD-03](../SD-03-production-llm-api-serving-edge/) / [SD-08](../SD-08-cost-latency-reliability-under-load/) edges.
