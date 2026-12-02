---
artifact_type: system-design
mode: design
sd_id: CSD-01
track: classic
title: URL Shortener
domains: [ENG, PROD]
canonical_lessons:
  primary: [ENG-07.01, ENG-07.05, ENG-06.04, ENG-01.01, PROD-07.01]
  supporting: [ENG-07.03, ENG-06.01, PROD-06.01, PROD-05.01]
  reference_only: [ENG-03.01, PROD-06.02]
concepts_applied:
  - Unique ID generation and redirect hot path
  - Read-heavy caching
  - Analytics consistency vs redirect latency
difficulty: intermediate
estimated_time: 45-60 min
related_labs: []
interview_format: timed
research_basis: Common warm-up across SWE Helper top-20, SystemRound, SysDesignPrep, DevToolsDaily
---

# CSD-01 — URL Shortener

> **Mode:** design · Classic track · Timed interview (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> **Framework-free first** · Redis/Kafka/etc. are optional comparisons

## Problem / Users

Build a service like Bitly/TinyURL: users submit long URLs; the system returns a short link; clicks redirect to the original with low latency. Operators want click analytics and abuse controls.

**Why this pack exists:** Research corpora repeatedly list URL shortener as the most common warm-up because it forces unique ID generation, a read-heavy path, caching, and DB indexing under a simple product story.

## Requirements

### Functional

- Create short code → long URL mapping (custom aliases optional).
- Redirect `GET /{code}` to original URL.
- Optional: click counts / basic analytics.
- Optional: expiry and enable/disable links.

### Non-functional

- Redirect p99 latency very low (discuss target; often tens of ms regional).
- High read:write ratio (often cited ~100:1 — treat as assumption, not fact for your deployment).
- Unique codes; no silent collisions.
- Availability of redirect path prioritized over create path.

## Constraints and Assumptions

**Hard**

- Codes must be unique in the active namespace.
- Redirect correctness > perfect analytics consistency (state the consistency choice).

**Assumptions (state in interview)**

- Billions of URLs over years is a common prompt scale — size your ID space accordingly.
- Global users; start single-region then discuss multi-region.

## Architecture

```text
Client
  ├─ POST /shorten → API → ID service → DB (metadata) → Cache set
  └─ GET  /{code}  → Edge/API → Cache lookup → (miss) DB → 301/302 redirect
                         └─ async analytics event (optional queue)
```

**ID strategies to compare:** counter+Base62, pre-generated key pools, hash+collision retry, Snowflake-like IDs. Defend collision probability and operational complexity.

## Data / Retrieval

- Table: `code (PK)`, `long_url`, `owner`, `created_at`, `expires_at`, `status`.
- Index by code for point lookups; do not full-scan.
- Cache aside for hot codes; TTL + explicit invalidate on disable.

## Model / LLM Layer

N/A (classic track).

## Tools / Orchestration

N/A. Analytics can use an async queue (see CSD-08 patterns) so redirect is not blocked.

## Evaluation

- Correctness: create uniqueness under concurrency; redirect mapping tests.
- Load: redirect RPS with cache hit ratio; create RPS separately.
- Chaos: cache flush, primary DB failover behavior.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| ID collision / exhausted space | Unique constraint errors | Wider codes; key service redesign |
| Cache stampede on hot code | DB load spike | Lock/singleflight; longer TTL |
| Analytics loss on crash | Lag metrics | Accept eventual; durable queue |
| Abuse / malware redirects | Reports / scanners | Disable API; blocklists |

## Security

- Auth for create; public redirect.
- Validate URL schemes; phishing/malware scanning policy.
- Rate-limit creates (CSD-02).

## Cost / Latency

- Redirect must avoid DB on hot path when possible.
- Analytics async to protect p99.

## Scaling

- Breaks first: DB on cache miss storms; then ID allocator contention.
- Levers: cache tier, read replicas, sharded key space, CDN/edge redirect where applicable.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| 301 redirect | Cacheable by clients/CDN | Harder to change target / count | Stable evergreen links |
| 302 redirect | Counts + retarget flexible | Less client caching | Analytics-heavy |
| Hash IDs | No central counter | Collisions / ugly codes | Low ops preference |
| Counter Base62 | Compact sequential-ish | Hot counter / predictability | With key service |
| Strongly consistent click counts | Accurate dashboards | Slower redirects | Rarely on hot path |

## Interview Discussion Points

1. How large must the code space be for your assumed volume?
2. Walk through cache miss under a viral link.
3. 301 vs 302 — which and why?
4. How do you generate IDs without a single global lock bottleneck?
5. What do you drop first under overload — creates, analytics, or redirects?
6. How would multi-region redirect work with cache locality?
7. Where does this design stop and a full link-management platform start?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Relational storage | [`ENG-07.01`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/01-Relational-Databases.md) | primary — mapping store |
| Indexing | [`ENG-07.05`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/05-Indexing-Fundamentals.md) | primary — point lookup |
| HTTP semantics | [`ENG-06.04`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/04-HTTP-Fundamentals.md) | primary — redirects |
| Computing foundations | [`ENG-01.01`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/01-Computing-Systems-Overview.md) | primary — ID/hashing intuition |
| Capacity/scaling | [`PROD-07.01`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md) | primary — scale levers (general) |
| Schema / networking / SLOs / telemetry | ENG-07.03, ENG-06.01, PROD-06.01, PROD-05.01 | supporting |

## Notes / Non-goals

- Not a GenAI pack (see SD-01…08). Not a full CDN product design.
- Related classic packs: CSD-02 (rate limit creates), CSD-07 (cache tier), CSD-08 (analytics queue).
