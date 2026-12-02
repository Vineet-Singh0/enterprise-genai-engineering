---
artifact_type: system-design
mode: design
sd_id: CSD-08
track: classic
title: Async Job Queue and Workers
domains: [ENG, PROD]
canonical_lessons:
  primary: [ENG-10.07, ENG-10.01, PROD-03.02, PROD-06.02, ENG-07.06]
  supporting: [ENG-10.03, ENG-10.05, PROD-06.01, PROD-07.01]
  reference_only: [PROD-05.01, ENG-03.01]
concepts_applied:
  - Durable queues and worker pools
  - At-least-once processing and idempotency
  - Backpressure retries and DLQ
difficulty: intermediate
estimated_time: 60-90 min
related_labs: []
interview_format: timed
research_basis: Async workers/queues underpin notifications, fan-out, and most production backends; concurrency chapters map directly
---

# CSD-08 — Async Job Queue and Workers

> **Mode:** design · Classic track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** learn durable async work with honest delivery semantics — not “use Kafka” as the answer  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*

## Problem / Users

User-facing requests must stay fast, but side work (image processing, fan-out, emails, reindexes) can take seconds to minutes. You need a durable queue, workers, retries, and a dead-letter path so jobs are not lost and poison messages do not block the world.

**Why this is a staple interview:** nearly every product feature with side effects depends on this substrate. Interviewers listen for delivery semantics honesty, idempotency, lease tuning, and backpressure — not broker brand loyalty.

## Clarify with the interviewer

1. What jobs? Latency SLO from enqueue to done?
2. At-least-once OK if handlers are idempotent?
3. Ordering required per key (user/order)?
4. Peak enqueue vs steady consumer rate?
5. Poison message policy?
6. Multi-tenant fairness?

**Assumptions:** at-least-once default; idempotent handlers required; per-`partition_key` ordering optional; DLQ for poison; backoff retries.

**State aloud:** user request latency ≠ job completion latency — separate SLOs; no silent drop after durable enqueue.

## Requirements

### Functional

- Producers enqueue jobs; workers process; ACK/delete on success.
- Retries with backoff; DLQ after N failures.
- Visibility timeout / lease so crashed workers don’t lose jobs forever nor double-run unbounded.
- Observability: lag, age, success/fail, DLQ depth.
- Admin: pause queue, replay DLQ, drain, scale workers.

### Non-functional

| Concern | Target |
|---|---|
| Durability | Enqueued job survives broker/node restart |
| Lag | Age SLO by queue/priority |
| Isolation | Bad job type cannot starve all others |
| Safety | Handlers idempotent under redelivery |
| Producer UX | Enqueue ACK fast; heavy work off request path |

## Capacity estimation

Use interview assumptions; show the method. Label every number as an assumption, not a measured benchmark.

```text
Assume (state aloud):
  500 jobs/s average enqueue; 3k/s peak (burst factor 6×)
  Avg successful processing time 200ms CPU/worker-thread
  Little’s Law style worker need at peak:
    concurrency ≈ arrival × latency = 3000/s × 0.2s = 600 in-flight
  Add headroom 1.5–2× for skew / GC / slow dependencies → ~900–1200 workers
    (or fewer processes with higher concurrency per process if I/O-bound)

Retry tax:
  If 5% fail first attempt and retry up to 3× with backoff:
    extra attempts ≈ 0.05 × (1+2+…) rough → plan ~10–20% more capacity
  Poison fraction small but must not consume infinite workers — attempt caps

Backlog / storage:
  If consumers fall behind by 10 minutes at 3k/s → 1.8M messages buffered
  Avg payload 2KB inline → ~3.6GB; prefer payload_ref to object store for large bodies
  Retention until ACK (or time-based for log-shaped brokers): size ≈ rate × delay × bytes

Partitioning:
  32–128 partitions/shards typical interview sketch for parallelism
  Hot partition_key (one celebrity user) → one shard lag; call out re-key strategy

Enqueue path:
  Producer p99 should be durable write + network, not handler time
```

**Enqueue vs complete SLO (state both):** e.g. enqueue p99 &lt; 50ms durable ACK; “thumbnail ready” age SLO &lt; 60s at p95 — different dashboards, different pages.

**Interview move:** size *worker concurrency from peak × latency*, *retry tax*, and *backlog bytes if lag grows* — not only “autoscaling consumers.”

## API / Interface

```text
Enqueue: POST /jobs { type, payload, partition_key?, delay_until?, idem_key }
Worker lease: Claim → Process → ACK | NACK(requeue|dlq)
Admin: replay DLQ; pause queue; scale workers
```

Optional: `payload_ref` instead of inline blob; `priority` or separate queues per class; `trace_id` propagation for support.

## Constraints and Assumptions

**Hard:** no silent drop after durable enqueue; handlers must be safe under duplicates; poison must not block the queue forever.  
**Soft:** global total order not required; exactly-once broker claims are not a substitute for idempotent sinks.

## Architecture

```text
Producers → API → durable log/queue (partitions)
                      ▼
              Consumer workers (autoscaled)
                      ├─ success → ACK
                      ├─ retryable → visibility restore + backoff
                      └─ poison → DLQ

Metrics: lag by partition, DLQ depth, handler latency
```

**Trust boundaries:** producers authenticated/authorized by job type; workers are privileged to side effects they perform; DLQ access restricted (payloads may contain PII); admin pause/replay is break-glass.

**State:** queue/log is the durable pending work; dedupe table / sink state makes retries safe; DLQ is durable failure isolation, not trash.

## Hot path

**Happy path (enqueue → done):**

1. Producer sends job with `type`, payload (or ref), optional `partition_key`, optional `idem_key`.
2. API authorizes; validates schema; writes to durable queue/log; ACK producer (202/200).
3. Worker claims message under lease / visibility timeout (or poll consumer group).
4. Handler loads payload; executes side effect **idempotently** (upsert / dedupe table keyed by `idem_key` or natural key).
5. On success: ACK/commit offset **after** side effect is durably done (or outbox pattern — say which).
6. If handler runs long: heartbeat / extend lease so visibility does not expire mid-flight.
7. On retryable failure: NACK / restore visibility with backoff + jitter; increment attempts.
8. After max attempts: write DLQ with reason + payload ref; alert; do not tight-loop.

**Crash mid-handler:** lease expires → redelivery → idempotent sink prevents duplicate external effects (double charge, double email) within the dedupe window you designed.

**Outbox variant (when enqueue must commit with a DB write):** app transaction writes business row + outbox row; a relay publishes outbox to the queue; workers still idempotent. Say this when the interviewer asks how you avoid “DB committed but job never enqueued.”

## Data model

```text
job(type, payload_ref, partition_key, attempts, available_at, status)
dedupe(idem_key, result_ref, created_at)  -- handler-side
dlq(job_id, reason, failed_at, payload_ref)
```

Indexes: claim/poll by `available_at` / partition; dedupe unique on `idem_key`; DLQ by `failed_at` for ops. Retention: expire dedupe keys after business-safe window; retain DLQ until replay or explicit drop.

## Deep dive — Delivery semantics

| Semantic | Meaning | Handler duty |
|---|---|---|
| At-most-once | May lose | Usually wrong for business jobs |
| At-least-once | May duplicate | **Idempotency required** (default honesty) |
| Effectively-once | At-least-once + idempotent sink | Practical goal |

Do not claim broker “exactly-once” magically removes handler duplicates across side effects (email APIs, payment APIs, fan-out writes). Exactly-once *end-to-end* is a property of the **sink design** plus the messaging layer, not a checkbox on a product page.

**Idempotency patterns:** natural keys (`order_id` send receipt); dedupe table insert-first; upsert; provider idempotency keys. Avoid check-then-act races without a uniqueness constraint.

**Dedupe window:** keep `idem_key` long enough to cover max retry delay × attempts plus clock skew (hours to days depending on job class). Too short → duplicate side effects after late redelivery; too long → storage growth — expire with a job.

## Deep dive — Visibility, ACK, retries

- Lease/visibility timeout **&gt; p99 handler time**; extend (“heartbeat”) for long jobs instead of setting a 30-minute default blind timeout.
- Too short → duplicate processing storms; too long → slow recovery after crash (job stuck invisible).
- ACK timing: ACK after side effect durability; if you ACK before, you risk at-most-once loss on crash.
- Retry: exponential backoff + jitter; cap attempts; classify retryable (429/5xx/timeout) vs poison (schema/4xx bug).
- Delayed jobs: `available_at` / delay queues for quiet hours and deferred work ([CSD-05](../CSD-05-notification-system/)).
- Poison vs transient: never infinite-retry a permanently bad payload.

## Deep dive — Backpressure and DLQ

- Lag metrics (depth **and** oldest age) drive autoscaling — depth alone hides slow handlers.
- If producers outpace consumers: (1) autoscale workers, (2) shed/defer low priority, (3) throttle producers with 429/Retry-After, (4) spill large payloads to cold storage — pick and defend.
- Priority / bulkheads: separate queues for critical vs best-effort so marketing digests cannot starve security mailers.
- DLQ is not trash: ownership, replay tooling, alert routing, and retention policy required.
- Multi-tenant fairness: per-tenant quotas or fair queues so one tenant’s flood cannot pin all workers ([CSD-02](../CSD-02-distributed-rate-limiter/) ideas).
- Hot partition: re-key (hash salt / break order for that class), or dedicated consumers — call out head-of-line blocking when strict per-key order is required.
- **Drain math:** backlog B messages, effective consume rate C after scale-up → drain time ≈ B / (C − arrival). State this when asked “how long until we catch up after the spike.”

## Evaluation / Correctness

- Crash worker mid-job → job redelivered; sink stays correct via idempotency tests.
- DLQ after N; replay restores processing after fix.
- Load: sustain peak enqueue without unbounded producer RAM; measure drain time after burst.
- Chaos: broker node loss with the durability settings you chose; partition rebalance under load.
- Lease tests: short timeout causes controlled dupes that idempotency absorbs; heartbeat prevents false dupes on long jobs.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Consumer lag | Age / depth | Autoscale; shed low priority |
| Poison message | Attempt cap | DLQ; fix; replay |
| Lease too short | Dup storms | Extend timeout; heartbeat |
| Hot partition key | One shard lag | Re-key; split; dedicated pool |
| Handler non-idempotent bug | Dup side effects | Stop consumers; fix; dedupe backfill |
| Broker disk full | Enqueue errors | Block producers; expand; alert |

## Security

- Authenticate producers; authorize job types (who may enqueue `refund` vs `thumbnail`).
- Payloads may contain PII — encrypt/minimize; restrict DLQ access; scrub logs.
- Multi-tenant: fair queues or quotas so one tenant cannot starve others.
- Workers’ cloud credentials scoped to least privilege for their side effects.
- Replay is privileged — audit who replayed what from DLQ.

## Cost / Latency

- User path latency ≠ job completion latency — separate SLOs and dashboards.
- More workers → $; lag → user-visible delay on async features (feeds, notifies, webhooks).
- Large inline payloads inflate broker storage/network — prefer refs for multi-KB+ bodies.
- Retry storms amplify third-party API cost — backoff and caps are cost controls as well as safety.

## Scaling

**Breaks first:** hot partition keys; non-idempotent handlers at retry storm; single queue for all priorities; visibility mis-tune.  
**Levers (in order):**

1. Idempotent handlers + attempt caps + DLQ
2. Partition by key; bulkheads per job type / priority
3. Autoscale on age/lag; producer throttling
4. Heartbeat long jobs; tune visibility
5. Payload-by-reference; separate hot-key pools
6. Only then: bigger broker cluster / more partitions

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| At-least-once | Durable | Dupes | Default |
| Strict per-key order | Simpler reasoning | Hot keys / head-of-line | Orders, conversations |
| Drop order | Higher parallelism | Reordering | Embarrassingly parallel jobs |
| Long visibility | Fewer false dupes | Slow crash recovery | Prefer heartbeat instead |
| Sync in request | Simple | Tail latency | Tiny work only |
| Shared mega-queue | Simple ops | No isolation | Avoid once multi-SLO |

## Interview Discussion Points

1. **Q:** Why is at-least-once the honest default?  
   **Sketch:** crash between side effect and ACK makes loss-or-dupe a real trade; duplicates are inevitable without distributed transactions everywhere — design idempotent sinks.

2. **Q:** How do you make handlers idempotent?  
   **Sketch:** natural keys / dedupe table with uniqueness / upserts / provider idempotency keys; not “SELECT then INSERT” without constraints.

3. **Q:** Visibility timeout tuning?  
   **Sketch:** &gt; p99 handler; heartbeat for long jobs; too short → dupes; too long → slow crash recovery.

4. **Q:** DLQ purpose?  
   **Sketch:** isolate poison; alert humans; retain for replay after fix — not a black hole.

5. **Q:** Backpressure strategies?  
   **Sketch:** lag/age SLOs; autoscale; shed low priority; producer throttling; never unbounded in-memory buffers in producers.

6. **Q:** Where this pack feeds others?  
   **Sketch:** [CSD-03](../CSD-03-news-feed-home-timeline/) fan-out, [CSD-05](../CSD-05-notification-system/) sends, [CSD-01](../CSD-01-url-shortener/) analytics.

7. **Q:** Non-goals?  
   **Sketch:** full stream-processing SQL engine; exactly-once mythology without sink design; memorizing one broker’s config knobs as the architecture.

8. **Q:** How many workers do you need?  
   **Sketch:** peak enqueue × mean/p99 handle time for in-flight concurrency; add headroom and retry tax; autoscale on age, not only CPU.

9. **Q:** DB write succeeded but job never ran — how?  
   **Sketch:** transactional outbox (or dual-write with reconciliation); never “commit then best-effort enqueue” without a repair path.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Coordination / messaging | [`ENG-10.07`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/07-Communication-and-Coordination-Between-Tasks.md) | primary — queues |
| Concurrency | [`ENG-10.01`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/01-Concurrency-Fundamentals.md) | primary — workers |
| Runtime patterns | [`PROD-03.02`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md) | primary — async offload |
| Reliability patterns | [`PROD-06.02`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | primary — retry/DLQ |
| Transactions / durable commit | [`ENG-07.06`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/06-Transactions.md) | primary — durable enqueue semantics |
| Sync / pools / SLOs / capacity | ENG-10.03, ENG-10.05, PROD-06.01, PROD-07.01 | supporting |

## Notes / Non-goals

- Substrate under feed/notify/batch — not a specific broker vendor course.
- Sibling packs above; GenAI reindex/ingest jobs often reuse this pattern ([SD-01](../SD-01-internal-rag-knowledge-assistant/)).
