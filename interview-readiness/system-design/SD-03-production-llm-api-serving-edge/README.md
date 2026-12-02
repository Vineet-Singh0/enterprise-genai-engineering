---
artifact_type: system-design
mode: design
sd_id: SD-03
title: Production LLM API Serving Edge
domains: [PROD, LLM, ENG]
canonical_lessons:
  primary: [PROD-03.01, PROD-03.02, PROD-05.01, PROD-06.01, LLM-05.01, LLM-05.03]
  supporting: [PROD-02.01, PROD-07.01, PROD-08.01, ENG-06.01]
  reference_only: [PROD-04.01, ENT-07.01, LLM-10.01]
concepts_applied:
  - Serving boundary over inference dependency
  - Queues concurrency backpressure timeouts retries
  - Streaming semantics and cost/latency signals
difficulty: intermediate
estimated_time: 45-60 min
related_labs: [LAB-07]
interview_format: timed
---

# SD-03 — Production LLM API Serving Edge

> **Mode:** design · Timed interview pack (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> **Framework-free first** · FastAPI/gateway brands are optional; the design is the serving edge

## Problem / Users

Product teams need a shared **LLM inference API** used by multiple internal apps (chat UI, backend jobs, assistants).

Today each team calls a provider SDK directly: inconsistent timeouts, unbounded concurrency, no shared cost attribution, streaming half-implemented, and silent retries that amplify outages.

Design the **production serving edge** that sits between callers and model execution (hosted API and/or self-hosted workers).

```text
Serving (PROD-03) = how requests execute at scale
≠ Generation mechanics (LLM-05) = how tokens are produced
```

## Requirements

### Functional

- Sync generate and **streaming** generate endpoints with explicit finish/error semantics.
- Request validation (schema, max tokens, allowed models).
- Provider/model **routing** by request field or policy (version pin).
- Typed errors: validation, timeout, upstream, rate-limit, content-filter (as applicable).
- Emit **trace_id**, attempt count, latency_ms, estimated cost_units.

### Non-functional

- **Latency:** p95 TTFT and end-to-end budgets owned per route class (interactive vs batch).
- **Reliability:** timeouts mandatory; retries only for classified retryable failures; no retry storms.
- **Concurrency:** hard caps per tenant and per worker; queue with bounded depth.
- **Cost:** per-tenant attribution; kill switches for runaway spend.
- **Security:** authn between services; no API keys in client apps; redact prompts in logs by default.

## Constraints and Assumptions

**Hard**

- Do not equate “add replicas” with a complete design—name queues, admission, and backpressure.
- Do not answer serving questions with sampling/temperature lectures (LLM-05 owns that).
- Streaming partial output is incomplete until finish; clients must not treat mid-stream JSON as final.

**Assumptions**

- Mixed traffic: interactive chat + asynchronous jobs.
- At least one external provider; optional self-hosted path later.
- Multi-tenant internal callers with identity from mesh/mTLS or gateway tokens.
- Deploy/K8s detail is shallow here (PROD-04 / [LAB-11](../../labs/PROD/docker-k8s-ci-eval-gate/))—focus on serving behavior.

## Architecture

```text
Caller apps → Auth gateway
  → LLM Serving Edge
       → validate + normalize
       → admission control (tenant/concurrency quotas)
       → bounded queue
       → router (model/version/provider target)
       → executor
            → provider adapter OR GPU/CPU worker pool
            → timeout / retry policy (classified)
            → stream or unary response
       → telemetry + cost ledger
```

**Responsibilities:** edge owns admission, policy, observability, failure classification. Workers/providers own token generation. Config/version pins live in controlled config, not ad-hoc client strings when policy requires it.

## Data / Retrieval

N/A for pure serving edge. If RAG is in front, that is SD-01—keep retrieval out of this pack’s core path.

## Model / LLM Layer

- Treat model as a dependency with SLOs, not as “the system.”
- Pin model id/version where reproducibility matters.
- Prefill vs decode cost profiles affect batching and streaming capacity (reference LLM-05.03; do not re-teach KV math).
- Fallback model ≠ load balancing across identical replicas—say which you mean.

## Tools / Orchestration

N/A (not an agent runtime). Tool execution belongs to AGT packs.

## Evaluation

**Offline / pre-prod**

- Contract tests: validation errors, timeout path, retry exhaustion, stream abort.
- Load test: concurrency caps, queue rejection behavior, p95 latency under target RPS.
- Chaos: provider 500/429; ensure retry classes behave.

**Online**

- SLIs: availability, p95 latency, TTFT, error budget burn, cost/tenant, queue depth, retry rate.
- Gate: raise concurrency limits only with evidence, not vibes.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Unbounded concurrency OOM | Worker memory / GPU util | Admission caps; shed load |
| Unbounded queue latency explosion | Queue age / depth | Reject with 429/503; backpressure |
| Retry amplification | Retry rate × upstream errors | Classify non-retryable; jitter; budget |
| Stream stall / client cancel | TTFT / stream idle timeout | Cancel upstream; record partial |
| Cold start spikes | Load/reload events | Warm pools; separate interactive from batch |
| Cost runaway | Tenant cost burn | Quotas + kill switch |

## Security

- Service identity to the edge; tenants cannot steal each other’s quotas/data.
- Secrets only in edge/provider adapters.
- Prompt/response logging opt-in with redaction.
- Provider strategy / vendor lock-in depth → ENT-07 / LLM-10 (reference).

## Cost / Latency

- Drivers: prompt+completion tokens, retries, idle streamed connections, GPU underutilization, cross-region calls.
- Separate **interactive** (TTFT-sensitive) from **batch** (throughput-sensitive) pools when contention appears.
- Report cost per successful request and per tenant, not only token invoices.

## Scaling

- Breaks first: provider rate limits or GPU decode capacity, then edge CPU for JSON/stream fanout, then queue wait.
- Levers: batching compatible requests, separate pools, cache identical deterministic prompts (careful with tenancy/privacy), autoscaling on queue age not only CPU.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Hosted provider only | Low ops | Dependency, rate limits | Early product |
| Self-host workers | Control | Capacity/ops burden | Stable high volume / data residency |
| Larger dynamic batches | Throughput | Wait latency | Batch/offline |
| Unbounded queue | Rare reject | Tail latency disaster | Never for interactive |
| Aggressive retries | Mask blips | Outage amplification | Only retryable + budgeted |
| Streaming everywhere | Perceived speed | Connection hold, partial semantics | Chat UX; not all jobs |

## Interview Discussion Points

1. How do routing, fallback, and load balancing differ?
2. What makes a failure retryable at the serving edge?
3. Why bound queues even if it means rejecting work?
4. How does streaming change timeout and cancellation design?
5. Where does LLM-05 stop and PROD-03 start in your diagram?
6. How would you attribute cost to tenants fairly?
7. What is your degradation mode when the primary model is saturated?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Inference serving | [`PROD-03.01`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/01-Production-Inference-and-Model-Serving.md) | primary — edge responsibility |
| Concurrency / queues / batching / streaming | [`PROD-03.02`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md) | primary |
| Observability | [`PROD-05.01`](../../../docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md) | primary — traces/cost |
| Reliability / SLOs | [`PROD-06.01`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md) | primary — timeouts/retries |
| Inference lifecycle / KV-prefill awareness | [`LLM-05.01`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/01-Inference-Fundamentals-and-Execution-Lifecycle.md) · [`LLM-05.03`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/03-Prefill-Decoding-and-Key-Value-Caching.md) | primary — capacity intuition |
| Packaging / scale / perf / networking | PROD-02.01, PROD-07.01, PROD-08.01, ENG-06.01 | supporting |
| CI/CD / vendor / selection | PROD-04.01, ENT-07.01, LLM-10.01 | reference_only |

## Notes / Non-goals

- Not a full Kubernetes/deploy deep dive — packaging/CI gate practice → [LAB-11](../../labs/PROD/docker-k8s-ci-eval-gate/). Not RAG. Not agent tool loops.
- Related lab: [LAB-07](../../labs/PROD/production-llm-service-mini/) applies a mini serving boundary with mock provider.
- Cost/reliability under sustained load deep-dive → SD-08.
- **Classic building blocks to reuse (do not re-invent as GenAI-only lore):** [CSD-02](../CSD-02-distributed-rate-limiter/) (edge quotas), [CSD-07](../CSD-07-distributed-cache/) (hot-path cache), [CSD-08](../CSD-08-async-job-queue-workers/) (async work / backpressure substrate).
