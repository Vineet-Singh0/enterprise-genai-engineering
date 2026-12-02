---
artifact_type: system-design
mode: design
sd_id: CSD-02
track: classic
title: Distributed Rate Limiter
domains: [ENG, PROD]
canonical_lessons:
  primary: [ENG-10.01, ENG-10.04, ENG-10.07, PROD-06.02, PROD-03.02]
  supporting: [ENG-06.04, PROD-06.01, PROD-07.01, ENG-07.05]
  reference_only: [PROD-05.01, ENG-03.01]
concepts_applied:
  - Token bucket / sliding window limiting
  - Shared-state distributed enforcement
  - Accuracy vs latency under concurrency
difficulty: intermediate
estimated_time: 60-90 min
related_labs: []
interview_format: timed
research_basis: Top infra question — SWE Helper, SystemRound, SysDesignPrep, Firecode
---

# CSD-02 — Distributed Rate Limiter

> **Mode:** design · Classic track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** learn to design shared-quota enforcement across many gateways — not name-drop Redis  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*

## Problem / Users

APIs and edge gateways must enforce per-tenant / per-IP / per-route quotas so one client cannot exhaust shared capacity. Multiple gateway instances run behind a load balancer; a limit that only exists in one process memory is useless — the fleet silently multiplies allowance by instance count.

Product and platform owners care about three outcomes at once: protect upstream capacity, give fair multi-tenant isolation, and keep the check itself cheap enough that healthy traffic barely notices it. Abuse, billing tiers, and partner integrations all ride the same mechanism with different keys and budgets.

**Why this pack exists:** rate limiting is the canonical interview for distributed shared state, concurrency, and accuracy-vs-latency trade-offs. Interviewers want algorithm choice, atomic check/update, fail-open vs fail-closed, and hot-key scaling — not a vendor screenshot.

## Clarify with the interviewer

Ask before drawing:

1. Which keys? (user, API key, IP, tenant, route, or combinations / hierarchy)
2. Exact vs approximate limits OK? How much overshoot is tolerable?
3. Fail-open or fail-closed when the limiter store is down?
4. Global cluster quota vs per-region quotas (and is brief global overshoot OK)?
5. Soft throttle (delay / queue) vs hard reject (`429`)?
6. Need `Retry-After` / remaining quota headers for clients?
7. Burst allowed above steady rate, or flat cap only?

**Assumptions for this pack:** hard reject with `429` + `Retry-After`; shared store across gateway fleet; per-API-key primary key with optional route composition; approximate sliding window / token bucket acceptable at high QPS; start single-region, discuss multi-region as follow-up.

## Requirements

### Functional

- Allow or reject each request under configured quotas (e.g. N req/min, burst M).
- Support multiple dimensions (compose keys: `tenant:route` or layered checks).
- Return `429` and optional `X-RateLimit-*` / `Retry-After`.
- Admin can change quotas without redeploying gateways (config service / dynamic config).
- Optional: cost-weighted checks (batch endpoints cost &gt; 1).

### Non-functional

| Concern | Target to defend |
|---|---|
| Limiter overhead | Add low single-digit ms on the hot path when healthy (state as assumption) |
| Consistency | Brief overshoot OK if stated; no silent “unlimited” on partition unless fail-open chosen |
| Availability | Decide fail-open vs fail-closed explicitly in the first minutes |
| Operability | Metrics: allow/deny rates, store latency, estimated overshoot, config version |
| Cardinality | Idle keys expire; memory bounded for millions of keys |

## Capacity estimation

Use interview assumptions; show the method. Label numbers as assumptions, not measured benchmarks.

```text
Assume (state aloud):
  Gateway fleet peak aggregate = 50k RPS
  Hot tenant peak = 2k RPS on one key
  Limiter store ops ≈ 1–2 round trips / request
    (read-modify-write, or one atomic script)
  → store must sustain ≥ 50k–100k ops/s at peak, not “store is fast”

Memory — token bucket / counter style:
  Active keys (assumption): 10M
  Per key ≈ 64–128B (tokens, timestamps, key overhead)
  10M × 100B ≈ 1GB raw (+ replica / AOF overhead → plan 2–3×)

Memory — sliding window log:
  Hot key at 2k RPS × 60s window → 120k timestamps
  120k × 8B ≈ 1MB just for that key → logs blow up under hot keys
  Prefer counters / weighted buckets at high QPS

Shard sketch:
  Single store node uncomfortable near fleet peak
  Hash(key) → N shards; each shard ~ peak_ops / N
  Hot key still pins one shard → isolate / split composite keys

Config fan-out:
  Quota changes rare vs check QPS; cache config locally with version watch
```

**Interview move:** size *store ops at fleet peak* and *memory under hot keys*, not average QPS alone. Call out that sliding logs and counters have different memory physics.

## API / Interface

```text
Gateway middleware (internal):
  check(key, cost=1) → { allow, remaining, reset_at, limit }

HTTP to clients:
  200 ... + X-RateLimit-Limit / Remaining / Reset
  429 Too Many Requests + Retry-After (+ optional error body)

Admin:
  PUT /config/quotas/{key_pattern}
    body: { limit, window_sec, burst, algorithm? }
  GET /config/quotas/{key_pattern}
  POST /admin/limiter/flush/{key}   (privileged abuse response)
```

Keep the check on a **minimal gateway path** — no fat application work before deny.

## Constraints and Assumptions

**Hard**

- Enforcement must work across instances (shared state or an equivalent that does not multiply by N).
- Unique business key semantics agreed with product (who the quota bills).
- Policy on store failure is explicit (fail-open / fail-closed / degraded local).

**Soft**

- Prefer central store simplicity over perfect global exactness on day one.
- Approximate algorithms OK if overshoot bound is stated.
- Per-region limits first; global reconcile later if needed.

## Architecture

```text
Client → LB → Gateway instances
                 │
                 ├─ authn (identity for key)
                 ├─ load quota config (local cache + version)
                 ├─ rate limit check ──▶ Limiter store (shared, sharded by key)
                 │         │ allow
                 │         │ deny → 429 + headers (no upstream)
                 ▼         ▼
               API handlers / upstream

Config service ──watch/push──▶ gateways (quota tables)
Metrics / traces: allow, deny, store RTT, overshoot estimate
```

**Trust boundaries:** clients are untrusted; identity for billing quotas comes from authn, not spoofable headers alone. Admin config APIs are privileged and audited. Limiter store is an internal dependency with a declared failure policy.

**State:** quota config in config service (source of truth for limits); runtime counters/windows in limiter store (ephemeral operational state); gateways are mostly stateless besides local config cache. Do not treat local remaining-quota caches as truth unless overshoot is budgeted.

## Hot path

**Check (must be short and atomic):**

1. Authenticate request; resolve identity (API key / user / tenant). Reject unauthenticated floods with a cheap IP/pre-auth limit before expensive auth if needed.
2. Build key(s) from identity + route template (e.g. `key:tenantA:POST:/v1/orders`). Apply hierarchy if product requires global then tenant then route.
3. Resolve quota config from local cache (limit, window, burst, algorithm version).
4. `check(key, cost)` against shared store — **one atomic** decrement / window update (script or txn). Prefer store server time for window math.
5. If deny → return `429` + `Retry-After` / remaining headers; **do not** call upstream; emit deny metric.
6. If allow → proceed to handler; attach remaining headers on success path if product wants them.
7. Emit metrics (allow/deny, store RTT, key cardinality samples). Never block the request on analytics sinks.
8. On store timeout: apply declared policy (fail-open / fail-closed / local degraded cap) and metric the degradation path loudly.

**Config change path (not per-request):** admin updates quota → versioned config → gateways refresh → next check uses new limits. Avoid requiring store rewrite of all keys on config change when algorithm can recompute from limit + state.

## Data model

```text
quota_config:
  key_pattern → { limit, window_sec, burst, algorithm, version, updated_at }

runtime (store) — pick one primary shape:
  token_bucket: key → { tokens, last_refill_ts }
  sliding_window_counter: key → { curr_window_id, curr_count, prev_count }
  sliding_window_log: key → sorted timestamps   -- high memory; niche

optional:
  key TTL / idle expiry so cardinality decays
  shadow_metrics: estimated_overshoot counters for canaries
```

Index/access pattern is **point get/update by key** only — never scan all keys on the request path.

## Deep dive — Algorithms

| Algorithm | Idea | Gains | Risks | When |
|---|---|---|---|---|
| Fixed window | Count in [T, T+W) | Simple | Boundary burst (~2× at edge) | Coarse quotas |
| Sliding window log | Store timestamps | Accurate | Memory/CPU at high QPS | Low-cardinality keys |
| Sliding window counter | Weighted previous+current buckets | Good approx | Bounded error | Default high QPS |
| Token bucket | Refill tokens over time | Smooth + burst control | Tuning refill/burst | Bursty API clients |
| Leaky bucket | Steady drain | Smooth egress | Less intuitive burst | Outbound shaping |

**Fixed-window boundary burst (worked intuition):** limit 60/min. Client sends 60 at `0:59` and 60 at `1:00` → 120 in ~2s while each window is “legal.” Call this out; it is why interviews dislike naïve fixed windows for abuse-sensitive APIs.

**Sliding window counter sketch:**  
`estimate = prev_count * (1 - elapsed_in_curr/window) + curr_count`.  
Allow if `estimate + cost ≤ limit`. Error is bounded and memory is two counters per key — defend this as the high-QPS default alongside token bucket.

**Token bucket sketch:** capacity = burst; refill `rate` tokens/sec; allow if `tokens ≥ cost`, then subtract. Steady rate + controlled burst in one structure.

**Interview move:** pick token bucket *or* sliding window counter; explain fixed-window edge burst; say when exact logs are too expensive (hot keys, large windows).

## Deep dive — Shared state across instances

- **Local memory only:** each instance allows `limit` → fleet allows `limit × N` (classic bug). Say this in the first minute if the interviewer asks “why distributed?”
- **Shared store:** atomic ops or Lua/txn so check+update is one critical section. Non-atomic read-then-write races under concurrent gateways.
- **Sharding:** hash keys across store shards so fleet RPS is not one node. Plan for **hot keys** that still pin a shard — tenant isolation, separate burst budgets, or split composite keys (`tenant:route`) when one tenant dominates.
- **Local decision cache:** caching “allow for 50ms” creates bounded overshoot (`extra ≈ RPS_local × cache_ttl`). If used, state the budget; usually cache **config only**, not remaining quota.
- **Sticky LB without shared state** is fragile under rebalance (instance count changes → effective limit changes). Prefer shared counters unless the prompt forces sticky and you name the rebalance hazard.

## Deep dive — Fail-open vs fail-closed

| Mode | Behavior when store down | When |
|---|---|---|
| Fail-closed | Reject / shed with `503`/`429` | Paid APIs, abuse-sensitive, billing integrity |
| Fail-open | Allow + alert | Availability &gt; strict quota for that class |
| Degraded local | Per-instance conservative fraction of limit | Middle ground; still overshoots by ≤ N×fraction |

State the choice in the first five minutes and tie it to **product risk** (bill shock vs outage amplification). Also discuss:

- **Timeouts:** a hung store must not hang every request — budget a tight deadline (e.g. low ms) then policy.
- **Clock skew:** windows based on gateway clocks disagree; prefer **store server time** for refill/window id.
- **Partial partitions:** some shards up, some down — apply policy per check, metric by shard.

## Evaluation / Correctness

- **Unit:** algorithm math — refill, window weights, burst caps, cost &gt; 1.
- **Integration:** two+ gateways against one key never exceed agreed overshoot bound under concurrency.
- **Load:** store p99 under peak check RPS; deny path stays cheap; no deadlock on contended keys.
- **Chaos:** kill store primary; verify fail-open/closed/degraded behavior and alerts fire.
- **Config:** push new limit; observe version pickup without restart; no thundering herd on config bus.
- **Cardinality:** create many idle keys; confirm TTL/expiry keeps memory flat.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Store latency spike | p99 check latency / timeout rate | Tighten timeout; shed non-critical; invoke policy |
| Store outage | health / error storm | Fail-open or closed as designed; page on policy path volume |
| Hot key hammering one shard | shard CPU / latency | Split key space; isolate tenant; lower burst |
| Config push lag | wrong limits vs admin UI | Version config; force refresh; sticky admin read path |
| Clock skew | odd resets / unequal windows | Use store time; NTP hygiene on gateways |
| Key cardinality explosion | memory / eviction | TTL idle keys; reject absurd key templates |
| Atomic script regressions | overshoot monitors | Shadow second algorithm in canary; rollback config |

## Security

- Keys for **billing** quotas must not be spoofable — prefer authenticated API key / user id over raw `X-Forwarded-For` alone.
- Still rate-limit unauthenticated IP / CDN edge to stop cheap DoS before auth.
- Admin config changes authenticated, authorized, and audited.
- Do not leak whether a key exists via verbose limiter errors if that is a privacy concern.
- Abuse response: privileged flush / temporary ban lists without redeploying gateways.

## Cost / Latency

- Extra RTT to the limiter store is the tax on every request — keep payloads tiny; pipeline/batch only where semantics stay correct (usually per-request atomicity wins).
- Memory grows with **cardinality of keys**, not with QPS alone — expire idle keys; avoid per-request unique keys.
- Approximate algorithms buy CPU/memory headroom; exact logs buy precision at hot-key cost.
- Separate “limiter SLO” from upstream SLO so a slow store is visible as *your* tax, not blamed on the API handler.

## Scaling

**Breaks first:** (1) hot tenant keys pinning a shard, (2) store CPU at fleet-wide check RPS, (3) cardinality / memory, (4) multi-region “global exact quota” dreams.

**Levers in order:**

1. Atomic shared check + correct algorithm for QPS class
2. Shard store by key hash; watch hot keys
3. Approximate windows / token buckets instead of logs
4. Regional limiters with async global reconcile (accept bounded overshoot)
5. Isolate abusive tenants onto separate budgets / queues
6. Edge enforcement for unauthenticated floods before hitting core store

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Exact sliding log | Precise | Expensive memory/CPU | Low QPS / audit keys |
| Approx window / bucket | Fast, cheap | Bounded overshoot | Default high QPS |
| Fail-open | Availability | Bill shock / abuse | Explicit product call |
| Fail-closed | Safety | Outage amplifies rejects | Abuse / paid tiers |
| Per-region limits | Lower latency | Global overshoot | Geo fleets |
| Local quota cache | Fewer store hits | Extra overshoot | Only with budget |
| Hierarchical keys | Fine-grained fairness | More checks / complexity | Multi-tenant platforms |

## Interview Discussion Points

1. **Q:** Why is per-process limiting wrong behind an LB?  
   **Sketch:** Each instance enforces `limit` independently, so effective allowance ≈ `limit × N`. Under autoscale, N changes and so does the real quota. Need shared state (or sticky routing with a careful rebalance story you can defend).

2. **Q:** Token bucket vs fixed window?  
   **Sketch:** Fixed window allows ~2× burst at boundaries. Token bucket refills continuously with an explicit burst capacity — better for APIs with spiky clients. Sliding window counter is the other strong high-QPS default.

3. **Q:** Fail-open or fail-closed?  
   **Sketch:** Product risk: paid/abuse-sensitive → fail-closed; user-facing availability critical and quota soft → fail-open with loud metrics. Always pair with a store timeout so hung checks do not hang the fleet.

4. **Q:** How do you key limits?  
   **Sketch:** Hierarchy (global → tenant → route). Authenticated identity beats raw IP for billing. Compose keys carefully to avoid cardinality bombs (`user_id` + normalized route template, not raw URLs with ids).

5. **Q:** Can gateways cache remaining quota locally?  
   **Sketch:** Yes only with a stated overshoot budget (`extra ≈ local_RPS × TTL`). Usually cache config/version, not counters. Shadow canaries can compare local vs shared decisions.

6. **Q:** How is this different from an API gateway product feature?  
   **Sketch:** Same ideas live in gateways; the interview grades algorithm choice, atomic distributed check, failure policy, and hot-key scaling — not vendor consoles or click-ops.

7. **Q:** Where does this stop and a full abuse platform start?  
   **Sketch:** Bot scoring, device fingerprinting, WAF rules, anomaly ML, and challenge pages are non-goals. This pack owns quota enforcement mechanics and isolation.

8. **Q:** Multi-region global quota?  
   **Sketch:** Synchronous global counter adds cross-region RTT and failure coupling. Prefer regional limits + async reconcile with bounded overshoot unless the interviewer demands strict global exactness — then price the latency.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Concurrency basics | [`ENG-10.01`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/01-Concurrency-Fundamentals.md) | primary — shared counters |
| Synchronization | [`ENG-10.04`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/04-Synchronization-Fundamentals.md) | primary — atomic check/update |
| Coordination / queues | [`ENG-10.07`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/07-Communication-and-Coordination-Between-Tasks.md) | primary — distributed coordination |
| Reliability patterns | [`PROD-06.02`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | primary — fail-open/closed |
| Async workers / edge | [`PROD-03.02`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md) | primary — gateway path |
| HTTP / SLOs / capacity / indexes | ENG-06.04, PROD-06.01, PROD-07.01, ENG-07.05 | supporting |

## Notes / Non-goals

- Not a full WAF/bot-management design. Not GenAI-specific (see SD-08 for load/cost under LLM traffic).
- Sibling packs: [CSD-01](../CSD-01-url-shortener/) (create limits), [CSD-07](../CSD-07-distributed-cache/) (store patterns), [CSD-08](../CSD-08-async-job-queue-workers/) (async config fan-out).
