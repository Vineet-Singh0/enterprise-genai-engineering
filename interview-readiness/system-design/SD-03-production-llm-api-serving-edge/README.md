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
estimated_time: 60-90 min
related_labs: [LAB-07]
interview_format: timed
---

# SD-03 — Production LLM API Serving Edge

> **Mode:** design · GenAI track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** design the production serving edge between callers and model execution — queues, backpressure, streaming, telemetry  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*  
> **Framework-free first** · FastAPI/gateway/K8s brands are optional; the design is the serving behavior  
> **Follow-on:** sustained load / cost / degradation policy depth → [SD-08](../SD-08-cost-latency-reliability-under-load/)

## Problem / Users

Product teams need a shared **LLM inference API** used by multiple internal apps (chat UI, backend jobs, assistants).

Today each team calls a provider SDK directly: inconsistent timeouts, unbounded concurrency, no shared cost attribution, streaming half-implemented, and silent retries that amplify outages.

Design the **production serving edge** that sits between callers and model execution (hosted API and/or self-hosted workers).

```text
Serving (PROD-03) = how requests execute at scale
≠ Generation mechanics (LLM-05) = how tokens are produced
```

**Why this is an interview staple:** candidates often answer with temperature/sampling lectures or “add replicas.” Interviewers want admission, bounded queues, backpressure, classified retries, streaming finish semantics, and cost/latency signals.

## Clarify with the interviewer

Ask before drawing:

1. Hosted provider only, self-hosted GPUs, or both? Changes failure and capacity story.
2. Traffic mix — interactive chat (TTFT) vs async batch?
3. Streaming required for all callers or chat-only?
4. Multi-tenant internal callers — identity from mesh/mTLS or gateway tokens?
5. Must model/version be pinned by policy, or can clients pick freely?
6. Hard SLOs already, or greenfield targets to propose?
7. Is RAG/agent orchestration in scope? (Default: **no** — SD-01 / SD-02.)

**State aloud (example assumptions for this pack):**

- Mixed traffic: interactive + asynchronous jobs.
- At least one external provider; optional self-hosted path later.
- Multi-tenant internal callers with service identity.
- Deploy/K8s detail is shallow (PROD-04 / LAB-11) — focus on serving behavior.
- SD-08 will deepen envelopes and degradation ladders; here you still name backpressure and reject behavior.

## Requirements

### Functional

- Sync generate and **streaming** generate endpoints with explicit finish / error semantics.
- Request validation (schema, max tokens, allowed models, size limits).
- Provider/model **routing** by request field or controlled policy (version pin).
- Typed errors: validation, timeout, upstream, rate-limit, content-filter (as applicable).
- Emit **trace_id**, attempt count, latency_ms / TTFT, estimated **cost_units**, tenant_id.
- Cancellation: client abort cancels upstream work when possible.

### Non-functional

| Concern | Target to defend in interview |
|---|---|
| Latency | p95 TTFT and end-to-end budgets per route class (interactive vs batch) |
| Reliability | Timeouts mandatory; retries only for classified retryable failures; budgets against storms |
| Concurrency | Hard caps per tenant and per worker; **bounded** queue depth |
| Backpressure | Reject or slow admit when saturated — never unbounded interactive wait |
| Cost | Per-tenant attribution; kill-switch hooks for runaway spend |
| Security | Authn between services; no provider API keys in client apps; redact prompts in logs by default |

## Capacity estimation

```text
Assume:
  Interactive: 40 RPS avg, peak 4× → 160 RPS
  Avg prompt 1.5k tokens in, 400 out; p50 e2e ~2s holding a slot
  In-flight ≈ RPS × residency_time → 160 × 2s ≈ 320 interactive slots (+ headroom)

Queueing:
  If workers = 200 and arrival > service rate, wait grows as 1/(μ−λ)
  Interactive: max queue depth e.g. 50 — beyond that 429/503
  Batch: separate pool, larger depth, different timeout

Streaming:
  Each open stream holds a connection + decoder slot until finish/cancel
  Idle stream timeout required or slots leak
```

**Interview move:** convert RPS into **in-flight slots** and **queue wait**. “We’ll scale pods” without admission is incomplete.

## API / Interface

```text
POST /v1/generate
  body: { model, input, max_tokens, stream?: false, metadata? }
  → 200 { output, usage, trace_id, latency_ms, cost_units }
  → 4xx/5xx typed error { code, retryable, trace_id }

POST /v1/generate:stream
  → SSE/chunked events:
       event: delta   data: { text }
       event: error   data: { code, retryable }
       event: done    data: { finish_reason, usage, cost_units }
  // Partial deltas are NOT a final answer until "done"

GET  /v1/health          → liveness
GET  /v1/ready           → readiness (queue not meltdown; deps OK)
```

Keep provider secrets on the edge/adapters. Clients get **stable edge errors**, not raw vendor payload passthrough when it leaks internals.

## Constraints and Assumptions

**Hard**

- Do not equate “add replicas” with a complete design — name **queues, admission, and backpressure**.
- Do not answer serving questions with sampling/temperature lectures (LLM-05 owns generation mechanics).
- Streaming partial output is incomplete until finish; clients must not treat mid-stream JSON as final.
- Interactive paths must not use unbounded queues.

**Soft**

- Prefer separate interactive vs batch pools when contention appears.
- Prefer fail-fast typed errors over masking outages with aggressive retries.
- Cache identical deterministic prompts only with tenancy/privacy rules ([CSD-07](../CSD-07-distributed-cache/) patterns).

## Architecture

```text
Caller apps → Auth gateway
  → LLM Serving Edge
       → validate + normalize
       → admission control (tenant/concurrency quotas)
       → bounded queue (per class when split)
       → router (model/version/provider target)
       → executor
            → provider adapter OR GPU/CPU worker pool
            → timeout / retry policy (classified)
            → stream or unary response
       → telemetry + cost ledger signals
```

**Responsibilities:** edge owns admission, policy, observability, failure classification, streaming contract. Workers/providers own token generation. Config/version pins live in controlled config when policy requires it — not only ad-hoc client strings.

**Trust boundaries:** callers authenticate to the edge; tenants cannot steal quotas/data; provider keys stay in adapters; logs redact prompts by default.

**State:** edge request path is mostly soft state (in-flight, queue); durable cost ledger / traces are append-only; model weights live in provider or worker fleet — not in the edge process.

## Hot path

**Unary generate:**

1. Authenticate caller; bind `tenant_id` + `trace_id`.
2. Validate schema, model allowlist, max_tokens ceiling, payload size.
3. Admission: tenant QPS + global concurrency; if over → 429 with Retry-After (backpressure).
4. Enqueue to **bounded** queue; if full → reject (do not invent infinite buffer).
5. Dequeue → route to provider/worker; start timeout clock.
6. On success → record usage/cost_units; return.
7. On failure → classify retryable; if budget remains, retry with jitter; else typed error.

**Streaming generate:**

1. Same validate + admit.
2. Start upstream generation; forward deltas.
3. Enforce **TTFT** timeout (first byte) and **idle** timeout between chunks.
4. Client disconnect → cancel upstream; mark partial; still account cost for work done.
5. Emit terminal `done` or `error` — never hang an open stream without a terminal event.

## Data / Retrieval

N/A for a pure serving edge. If RAG sits in front, that is [SD-01](../SD-01-internal-rag-knowledge-assistant/) — keep retrieval out of this pack’s core path. The edge may still enforce **max input tokens** so retrieval packers cannot blow prefill budgets unnoticed.

## Model / LLM Layer

- Treat the model as a **dependency with SLOs**, not as “the system.”
- Pin model id/version where reproducibility or safety evals require it.
- Prefill vs decode cost profiles affect batching and streaming capacity (LLM-05.03 awareness) — do not re-teach KV math; use it to justify pools and timeouts.
- **Fallback model** (different capability/cost) ≠ **load balancing** across identical replicas — say which you mean.
- Sampling parameters may be passed through within policy caps; they are not the serving design.

## Tools / Orchestration

N/A — not an agent runtime. Tool execution belongs to AGT packs ([SD-02](../SD-02-tool-using-support-agent-approvals/)). If assistants call this edge, they are just clients with quotas.

## Deep dive — Queues, concurrency, and backpressure

| Mechanism | Purpose | Failure if omitted |
|---|---|---|
| Per-tenant quota | Fairness / noisy neighbor | One tenant starves others |
| Global concurrency cap | Protect workers/GPU/provider | OOM / cascading 5xx |
| Bounded queue | Absorb microbursts | Either reject storms or latency explosions |
| Backpressure (429/503) | Signal callers to slow down | Retries without signal amplify load |
| Class pools | Isolate interactive vs batch | Batch steals TTFT |

**Interview claim:** unbounded queues turn overload into **tail-latency meltdown** instead of visible shed. Prefer rejecting interactive work with Retry-After over infinite wait.

Reuse classic rate-limit / queue intuition from [CSD-02](../CSD-02-distributed-rate-limiter/) and [CSD-08](../CSD-08-async-job-queue-workers/) — GenAI serving is not exempt from those physics.

## Deep dive — Timeouts, retries, and failure classification

```text
Retryable examples (often): transient network blip, upstream 503 with Retry-After, idempotent read-style generate if policy says so
Non-retryable examples: 400 validation, authz deny, content-filter hard block, many 429s under global overload (prefer shed)
```

Rules to defend:

- **Timeouts are mandatory** at edge and outbound adapter — no infinite waits.
- Retries have a **budget** (count + deadline) and **jitter**.
- Do not retry non-idempotent side effects here (this edge should be generate-only; mutates belong elsewhere).
- Retry amplification is a first-class failure mode — graph retry rate next to upstream errors.

## Deep dive — Streaming semantics

| Concern | Design move |
|---|---|
| Partial vs final | Clients commit only on `done` |
| TTFT SLO | Measure time to first delta; timeout separately from e2e |
| Idle streams | Idle timeout; cancel upstream |
| Client cancel | Propagate cancellation; free slots |
| Error mid-stream | Terminal `error` event; `retryable` flag |
| Cost | Account tokens/partial work even when canceled |

Streaming improves perceived latency for chat but **holds capacity longer** than short unary FAQ calls — capacity plan must count open streams.

## Evaluation / Correctness

**Offline / pre-prod**

- Contract tests: validation errors, timeout path, retry exhaustion, stream abort, queue-full rejection.
- Load test: concurrency caps, queue rejection behavior, p95/TTFT under target RPS with realistic prompt sizes.
- Chaos: provider 500/429; verify retry classes; verify no storm.

**Online**

- SLIs: availability, p95 latency, TTFT, error-budget burn, cost/tenant, queue depth/age, retry rate, cancel rate.
- Gate: raise concurrency limits only with evidence (feeds SD-08 culture).

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Unbounded concurrency OOM | Worker memory / GPU util | Admission caps; shed load |
| Unbounded queue latency explosion | Queue age / depth | Reject 429/503; backpressure |
| Retry amplification | Retry rate × upstream errors | Classify; cut retries; jitter; shed |
| Stream stall / client cancel leak | TTFT / idle / in-flight | Cancel upstream; tighten timeouts |
| Cold start spikes | Load/reload events | Warm pools; separate interactive from batch |
| Cost runaway | Tenant cost burn | Quotas + kill switch hook |
| Raw provider errors leak | Client reports / PII in errors | Map to typed edge errors |

## Security

- Service identity to the edge; tenants cannot access each other’s prompts, outputs, or quotas.
- Secrets only in edge/provider adapters — never in mobile/web clients.
- Prompt/response logging opt-in with redaction; traces carry ids not raw secrets.
- Provider strategy / vendor lock-in depth → ENT-07 / LLM-10 (reference only).

## Cost / Latency

**Drivers:** prompt + completion tokens, retries, idle streamed connections, GPU underutilization, cross-region calls, JSON/stream fanout CPU on the edge.

- Separate **interactive** (TTFT-sensitive) from **batch** (throughput-sensitive) when contention appears.
- Report **cost per successful request** and per tenant, not only token invoices — SD-08 deepens envelopes; emit the signals here.
- Cache identical deterministic prompts carefully (tenancy/privacy); stampede control on hot keys ([CSD-07](../CSD-07-distributed-cache/)).

## Scaling

**Breaks first:** provider rate limits or GPU decode capacity → then edge CPU for stream fanout → then queue wait → then client retry storms if you mis-signal.

**Levers in order:**

1. Admission + bounded queues + backpressure
2. Separate interactive / batch pools
3. Timeout/retry hygiene
4. Batching compatible non-interactive requests on workers
5. Cache coalescing where safe
6. Scale workers/provider tier with measurement (not vibes)
7. Autoscale on **queue age / slot utilization**, not CPU alone

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Hosted provider only | Low ops | Dependency, rate limits | Early product |
| Self-host workers | Control / residency | Capacity/ops burden | Stable high volume / policy |
| Larger dynamic batches | Throughput | Wait latency | Batch/offline |
| Unbounded queue | Rare reject | Tail latency disaster | Never for interactive |
| Aggressive retries | Mask blips | Outage amplification | Only retryable + budgeted |
| Streaming everywhere | Perceived speed | Connection hold; partial semantics | Chat UX; not all jobs |
| Client-chosen any model | Flexibility | Eval/safety drift | Prefer policy pins for prod |

## Interview Discussion Points

1. **Q:** How do routing, fallback, and load balancing differ?  
   **Sketch:** Routing picks target by policy/request; fallback switches to a different model/provider on failure/sat; load balancing spreads over equivalent replicas. Don’t conflate them.

2. **Q:** What makes a failure retryable at the serving edge?  
   **Sketch:** Transient/upstream availability with idempotent generate; not validation, authz, or hard filter blocks. Budget + jitter required.

3. **Q:** Why bound queues even if it means rejecting work?  
   **Sketch:** Protects tail latency and frees capacity; visible 429/503 enables client backoff; infinite queues hide overload until meltdown.

4. **Q:** How does streaming change timeout and cancellation design?  
   **Sketch:** Separate TTFT vs idle vs e2e; terminal events; cancel upstream on client abort; account partial cost.

5. **Q:** Where does LLM-05 stop and PROD-03 start?  
   **Sketch:** LLM-05: tokens, prefill/decode, sampling. PROD-03: admission, queues, retries, multi-tenant API, telemetry, streaming contract.

6. **Q:** How would you attribute cost to tenants fairly?  
   **Sketch:** Meter tokens + attempts + partial streams per tenant_id; estimated cost_units on each response; dashboards with redaction.

7. **Q:** Degradation when primary model is saturated?  
   **Sketch:** Backpressure first; optional policy fallback model; shed batch before interactive — deeper ladder in SD-08.

8. **Q:** What classic systems pieces are you reusing?  
   **Sketch:** Quotas (CSD-02), cache (CSD-07), queue/backpressure (CSD-08) — applied at an LLM serving boundary.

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
- Cost/reliability under sustained load deep-dive → [SD-08](../SD-08-cost-latency-reliability-under-load/).
- **Classic building blocks:** [CSD-02](../CSD-02-distributed-rate-limiter/) (edge quotas), [CSD-07](../CSD-07-distributed-cache/) (hot-path cache), [CSD-08](../CSD-08-async-job-queue-workers/) (async work / backpressure substrate).
