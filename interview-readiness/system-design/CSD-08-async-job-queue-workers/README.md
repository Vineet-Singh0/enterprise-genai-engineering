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
estimated_time: 45-60 min
related_labs: []
interview_format: timed
research_basis: Async workers/queues underpin notifications, fan-out, and most production backends; concurrency chapters map directly
---

# CSD-08 — Async Job Queue and Workers

> **Mode:** design · Classic track · Timed interview (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`

## Problem / Users

Synchronous APIs must acknowledge quickly while work (image processing, emails, fan-out, report generation) runs asynchronously with retries and visibility for failures.

## Requirements

### Functional

- Enqueue jobs with type, payload ref, priority, delay.
- Workers pull/lease jobs; acknowledge success or retry.
- Dead-letter queue for poison messages after N failures.
- Visibility into lag, in-flight, failure reasons.

### Non-functional

- Durable: jobs survive broker/worker crashes (define durability level).
- At-least-once delivery default; handlers idempotent.
- Backpressure when workers saturate producers.

## Constraints and Assumptions

```text
At-least-once ⇒ duplicates happen
Exactly-once *effects* via idempotency keys / transactional outbox
Dual-write (DB + enqueue without outbox) risks lost or double jobs — prefer outbox
Unbounded queues recreate outages — bound and shed
```

## Architecture

```text
Producer API → validate → persist outbox/enqueue → 202 Accepted
Queue / stream (partitioned by key)
  → Worker pool (lease/visibility timeout)
  → Handler (idempotent side effects)
  → ack | retry | DLQ
Observability: lag, age, retries, DLQ depth
```

## Data / Retrieval

- Job records / broker messages with `job_id`, `dedupe_key`, `attempts`.
- Side-effect stores must support idempotent writes.

## Model / LLM Layer

N/A (GenAI batch inference can be a job type — SD-03/SD-08 GenAI packs).

## Tools / Orchestration

This pack *is* the orchestration substrate used by CSD-03/05 and many GenAI pipelines.

## Evaluation

- Crash worker mid-job → exactly one successful effect with idempotency.
- Poison message → DLQ, not infinite retry.
- Load: lag SLO under burst.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Poison message loop | Attempt spikes | DLQ + alert |
| Visibility timeout too low | Duplicate processing | Tune lease; idempotency |
| Unbounded backlog | Lag | Shed low priority; scale workers |
| Deadlock in handlers | Worker stalls | Timeouts; ENG-10.05 mindset |

## Security

- Authz producers; payload references not giant blobs in queue.
- Sensitive payloads encrypted / short-lived refs.

## Cost / Latency

- Producer latency ≠ job completion latency — separate SLOs.
- More retries ⇒ more cost; budget them.

## Scaling

- Breaks first: hot partitions and slow handlers.
- Levers: partition keys, consumer groups, priority queues, delayed jobs.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| At-least-once | Simple durable | Duplicates | Default |
| Exactly-once broker myth | Marketing | Still need idempotency | Don’t rely |
| Competing consumers | Scale | Ordering loss | Stateless jobs |
| Single partition key order | Ordering | Throughput cap | Per-entity order needed |
| Large payloads in queue | Convenience | Broker pressure | Prefer object refs |
| Transactional outbox | No lost/dup enqueue races | Extra table + relay | Default for critical side effects |
| Dual-write enqueue | Fewer moving parts | Lost jobs on crash | Avoid for money/compliance paths |

## Interview Discussion Points

1. Why do duplicates occur even with a “good” queue?
2. How do you design an idempotent handler?
3. What is a visibility timeout / lease?
4. When do you DLQ vs retry forever?
5. How do you apply backpressure to producers?
6. Ordered vs concurrent processing — pick for payment capture vs image thumbnails.
7. How do GenAI SD packs (fan-out, notifications, batch eval) reuse this design?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Task coordination | [`ENG-10.07`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/07-Communication-and-Coordination-Between-Tasks.md) | primary — queue/worker model |
| Concurrency fundamentals | [`ENG-10.01`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/01-Concurrency-Fundamentals.md) | primary — shared work / races mindset |
| Queues / concurrency serving | [`PROD-03.02`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md) | primary — producer/consumer patterns |
| Isolation / retries / backpressure | [`PROD-06.02`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | primary — retry/DLQ policy |
| Transactions | [`ENG-07.06`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/06-Transactions.md) | primary — outbox / idempotent effects |
| Races / deadlocks / SLOs / capacity | ENG-10.03, ENG-10.05, PROD-06.01, PROD-07.01 | supporting |

## Notes / Non-goals

- Not Kafka internals certification. Not full workflow engine (AGT-06) — related but agent workflows add different semantics.
- Classic building block reused by [CSD-03](../CSD-03-news-feed-home-timeline/), [CSD-05](../CSD-05-notification-system/), and GenAI [SD-03](../SD-03-production-llm-api-serving-edge/) / [SD-08](../SD-08-cost-latency-reliability-under-load/) (async work, not GenAI-specific queue lore).
