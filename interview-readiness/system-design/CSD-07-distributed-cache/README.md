---
artifact_type: system-design
mode: design
sd_id: CSD-07
track: classic
title: Distributed Cache
domains: [ENG, PROD]
canonical_lessons:
  primary: [ENG-01.03, ENG-10.04, ENG-07.05, PROD-06.02, PROD-07.01]
  supporting: [ENG-10.01, ENG-10.07, PROD-06.01, PROD-05.01]
  reference_only: [ENG-03.01, ENG-06.01]
concepts_applied:
  - Cache-aside and related patterns
  - Stampede control and consistency
  - Sharding and failure modes
difficulty: intermediate
estimated_time: 60-90 min
related_labs: []
interview_format: timed
research_basis: Distributed cache appears as infrastructure building-block across SD prep corpora
---

# CSD-07 — Distributed Cache

> **Mode:** design · Classic track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** learn cache patterns, stampede, consistency, and shard failure — not “put Redis in front”  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*

## Problem / Users

A read-heavy application is overloading its primary data store. You introduce a distributed cache tier so hot keys are served from memory across app instances, with clear rules for TTL, invalidation, and what happens when cache nodes die.

**Why this is a staple interview:** almost every other classic design depends on this building block. Interviewers probe whether you understand *patterns*, stampede, hot keys, and consistency — not whether you can name a vendor.

## Clarify with the interviewer

1. Cache-aside vs read-through vs write-through vs write-behind?
2. How stale can data be?
3. Key cardinality and hot-key skew?
4. Need cross-region cache?
5. Who owns invalidation on writes?
6. Soft vs hard memory limits / eviction policy?

**Assumptions:** cache-aside as default; TTL + explicit invalidate on write; single region; accept brief staleness unless told otherwise.

**State aloud:** DB (or primary store) remains source of truth; cache is derived; miss path must protect the DB.

## Requirements

### Functional

- `get(key)` / `set(key, value, ttl)` / `del(key)` across the fleet.
- Transparent to many app nodes (shared cache cluster).
- Invalidate or update on source-of-truth writes.
- Optional: bulk delete by prefix/namespace for deploy or tenant wipe (careful: expensive).

### Non-functional

| Concern | Target |
|---|---|
| Hit latency | Sub-ms to low-ms in-region |
| Hit ratio | Workload-specific; measure |
| Stampede safety | Thundering herd does not melt DB |
| Failure | Node loss → partial degradation, not total outage |
| Consistency | Staleness bounded by TTL and invalidate path |

## Capacity estimation

Use interview assumptions; show the method. Label every number as an assumption, not a measured benchmark.

```text
Assume (state aloud):
  App read QPS 100k peak; write QPS 5k
  Target hit ratio 90% → origin/DB sees ~10k read QPS (vs 100k without cache)
  Miss path must be sized for worst case (flush, deploy, node loss), not only steady 10k

Working set:
  Avg value 2KB; unique hot keys in window ≈ 25M → 25M × 2KB ≈ 50GB payload
  Add per-key overhead (key string, TTL, allocator): often +20–50% → plan ~60–75GB
  With 1 replica factor (primary+replica per shard) → ~120–150GB cluster RAM before headroom
  Headroom 20–30% for fragmentation / spikes → size to ~180–200GB advertised memory

QPS per node (order-of-magnitude):
  100k hits / 10 shards ≈ 10k gets/s/shard (easy for in-memory if not giant values)
  Hot-key skew: 5% of keys may take ~80% of QPS → one logical key can exceed one shard’s comfort
  Plan hot-key replication or local L1, not only “add shards”

Bandwidth:
  90k hits/s × 2KB ≈ 180 MB/s payload out of cache tier (cluster aggregate)
  Network and serialization matter when values grow (cache pointer to object store instead)

Invalidation rate:
  5k writes/s × del ≈ 5k invalidations/s — cheap vs reads, but must be reliable
```

**Flush / deploy miss storm (sanity check):** if hit ratio drops from 90% → 50% briefly, DB read QPS jumps 10k → 50k. Admission-control the fill path (max concurrent loads) or the cache “win” becomes a self-inflicted outage.

**Interview move:** size *memory for working set + replicas*, *miss QPS to DB after hit ratio*, and *hot-key skew* — not only average QPS.

## API / Interface

```text
App → CacheClient.get(key) → hit? return : load DB → set → return
App write path → DB write → CacheClient.del(key)  (or set)
Admin: flush prefix / node remove / warm job
```

Client library responsibilities: timeouts, retries with jitter, key namespacing, optional singleflight. Do not let unbounded retry storms amplify a cache outage into a DB outage.

## Constraints and Assumptions

**Hard:** DB remains source of truth for cache-aside; incorrect invalidate → stale bugs; miss path must shed under overload.  
**Soft:** eventual consistency between cache replicas OK if stated; multi-region active-active cache is out of v1 unless required.

## Architecture

```text
App fleet
   │
   ├─ get → Cache cluster (sharded + replica)
   │         hit → return
   │         miss → DB → fill cache (singleflight)
   │
   └─ write → DB → invalidate/update cache
```

**Trust boundaries:** app authenticates to cache network (VPC / ACL / AUTH); tenants namespaced in keys; admin flush is privileged; DB credentials never live only behind “we have a cache.”

**State:** primary DB owns durable truth; cache holds derived, expiring copies; local L1 (optional) is even more ephemeral and must respect the same invalidate story or use tiny TTLs.

## Hot path

**Read (must protect the DB):**

1. Compute cache key (namespace + entity id + schema version if needed).
2. `GET` from cache cluster (router / hash slot).
3. On hit: optional cheap version/TTL check; return payload.
4. On miss: enter singleflight / request coalesce for that key so one loader runs.
5. Loader reads DB (prefer primary or read-your-writes sticky if required).
6. `SET` with TTL (+ optional jitter); release singleflight; return.
7. On cache errors: fail open to DB **with** concurrency limits / shed — never unbounded.

**Write:**

1. Write DB (source of truth) and wait for commit success.
2. `DEL` cache key (invalidate) **or** write-through `SET` of new value.
3. Prefer invalidate for simplicity when write shapes differ from read models.
4. Emit metrics: hit ratio, miss latency, DB QPS, singleflight joins.

## Data model

```text
logical: key → { payload, version?, expiry }
shard map: consistent hash ring / slots
metadata: TTL, size for eviction
```

Key design: stable, explicit namespaces (`user:v2:{id}`), avoid huge keys, avoid storing secrets unmarked. Value design: keep small; for large blobs cache a pointer + checksum and fetch from object store on miss of the blob tier.

## Deep dive — Patterns

| Pattern | Flow | Gains | Risks | When |
|---|---|---|---|---|
| Cache-aside | App loads DB on miss | Simple; DB authoritative | Stampede; stale if forget invalidate | Default |
| Read-through | Cache loads DB | Encapsulated | Cache coupling | Shared library |
| Write-through | Write DB+cache sync | Fresher cache | Write latency | Stronger freshness |
| Write-behind | Async DB write | Fast writes | Loss window | Special cases only |

**Interview default:** cache-aside + TTL + invalidate-on-write. Mention write-through when the interviewer stresses “user must see update immediately on next read in this region.” Avoid write-behind for money/ledger-like data unless durability of the async path is explicitly designed.

**TTL jitter:** add small random skew to expiry so synchronized stampedes on popular keys are less likely after a mass fill.

## Deep dive — Stampede and consistency

- **Stampede:** many misses on one key (expiry, flush, deploy) → singleflight / per-key lock / early refresh / probabilistic early expire (“soft TTL”).
- **Serve stale:** while one request refreshes, others may receive slightly stale data — state the staleness bound.
- **TTL-only:** simple but stale until expiry — bad for “disable user now” / abuse takedown.
- **Invalidate-on-write:** delete key after DB commit; race: read refill with old DB **replica lag** — discuss sticky reads or primary reads for critical keys.
- **Versioned values:** store `version` or `updated_at`; ignore older sets; helps with concurrent fillers.
- **Negative caching:** short TTL for “not found” to protect DB from scanners — careful with create races (user creates entity that was negatively cached).

**Consistency sentence to say:** “Cache-aside gives *bounded staleness*, not linearizability, unless we add versions + careful read paths.”

## Deep dive — Sharding, eviction, node loss

- **Consistent hashing** (or slot-based sharding) to minimize remaps; virtual nodes to smooth imbalance.
- **Hot keys:** replicate hot key to many nodes; or local app L1 with tiny TTL; or split key (shard by sub-resource); never assume “more shards” fixes one viral key.
- **Eviction:** LRU/LFU/TTL — defend choice (LRU common; LFU for long-tail popularity; pure TTL for simple derived data).
- **Node loss:** requests remap to other nodes → expect miss storm → rate-limit fills; pre-warm critical keys; circuit-break cache and shed non-critical reads if DB saturates.
- **Cold start after flush:** staged warm (top-N keys job) or serve degraded; never flush all nodes at once in production without a plan.
- **Replica failover:** brief dual-write or accept miss spike; monitor hit ratio and DB QPS as first alarms.

## Evaluation / Correctness

- Hit ratio + DB QPS before/after under representative skew.
- Chaos: kill one cache node under load; measure miss storm and DB protection.
- Correctness: after write+invalidate, readers see new value within stated lag bound (replica policy included).
- Load: hot-key test explicitly; value-size test (large payloads).
- Client: timeout/retry behavior does not amplify outages.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Stampede | DB QPS spike | Singleflight; serve stale briefly; jitter TTL |
| Hot key | One shard CPU / bandwidth | Replicate/split; local tiny L1 |
| Node loss | Remap misses | Shed; warm; autoscale; limit fill concurrency |
| Stale after write | User reports | Fix invalidate path; shorten TTL; version |
| Thundering herd reconnect | Cluster event | Jittered retry; client backoff |
| Cache totally down | Error rate | Cap concurrent DB reads; shed; fail non-critical |

## Security

- Don’t cache secrets without encryption/controls and strict TTL.
- Key namespaces per tenant to avoid collisions.
- Multi-tenant: prevent cross-tenant key guessing if keys are predictable (use opaque ids; authorize before get).
- Network: cache not on the public internet; AUTH/ACL between app and cache.
- Admin flush and KEYS-style scans are dangerous — prefer targeted delete APIs.

## Cost / Latency

- Memory is the bill; oversized values belong in object store + cache pointer.
- Miss path cost = DB; protect it ruthlessly (admission control on fills).
- Local L1 reduces network hops for ultra-hot keys but multiplies invalidation complexity — use tiny TTLs or explicit bust.
- Measure hit ratio as a first-class SLO input: a “fast cache” with 40% hit ratio may still melt the DB.

## Scaling

**Breaks first:** hot keys and miss storms after deploy/flush; giant values; retry storms when cache is down.  
**Levers (in order):**

1. Fix key design + TTL + invalidate correctness
2. Singleflight / soft TTL / serve stale
3. More shards + replicas; hot-key replication
4. Local L1 for extreme head keys
5. Read replicas on DB for miss path
6. Write-through for a tiny critical set that cannot tolerate stale

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Short TTL | Fresher | More misses | Volatile data |
| Long TTL + invalidate | Hits | Bug if invalidate missed | Stable objects |
| Serve stale on lock | Protect DB | Temporary wrongness | Stampede control |
| Write-behind | Fast writes | Data loss | Rarely for money data |
| Local L1 | Ultra-low latency | Coherence / invalidate | Extreme hot keys |
| Negative cache | Protect DB | Create races | Scanner-heavy keys |

## Interview Discussion Points

1. **Q:** Why cache-aside vs write-through?  
   **Sketch:** aside is simple/common and keeps DB authoritative; write-through reduces stale reads at the cost of write latency and tighter coupling.

2. **Q:** How do you stop a stampede?  
   **Sketch:** singleflight/coalesce; soft TTL / early refresh; serve stale; expiry jitter; limit fill concurrency.

3. **Q:** Hot key?  
   **Sketch:** replicate the key; tiny L1; split the keyspace; never assume more shards alone fix one viral id.

4. **Q:** What happens when a node dies?  
   **Sketch:** remap → miss storm → protect DB with admission control; warm critical keys; avoid simultaneous multi-node flush.

5. **Q:** Invalidate races with replicas?  
   **Sketch:** read-your-writes sticky or read primary for critical path; versioned values; accept brief lag if the product allows.

6. **Q:** Where used in other packs?  
   **Sketch:** [CSD-01](../CSD-01-url-shortener/) redirects; [CSD-06](../CSD-06-search-autocomplete-typeahead/) suggests; feeds and sessions elsewhere.

7. **Q:** Non-goals?  
   **Sketch:** memorizing one vendor’s cluster internals; inventing global multi-master cache CAP magic in 45 minutes.

8. **Q:** How do you size the cluster?  
   **Sketch:** working set × overhead × replica factor × headroom; separately size miss QPS to DB at target hit ratio and under flush scenarios.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Memory / locality | [`ENG-01.03`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/03-Memory-Hierarchy.md) | primary — why caching works |
| Synchronization | [`ENG-10.04`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/04-Synchronization-Fundamentals.md) | primary — singleflight |
| Indexing / keys | [`ENG-07.05`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/05-Indexing-Fundamentals.md) | primary — key design |
| Reliability patterns | [`PROD-06.02`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | primary — degrade/stampede |
| Capacity | [`PROD-07.01`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md) | primary — sizing |
| Concurrency / coordination / SLOs / telemetry | ENG-10.01, ENG-10.07, PROD-06.01, PROD-05.01 | supporting |

## Notes / Non-goals

- Building-block pack for almost every other CSD. Not a vendor certification guide.
- Sibling usage: [CSD-01](../CSD-01-url-shortener/), [CSD-03](../CSD-03-news-feed-home-timeline/), [CSD-06](../CSD-06-search-autocomplete-typeahead/).
