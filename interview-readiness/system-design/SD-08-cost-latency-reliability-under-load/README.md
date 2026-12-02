---
artifact_type: system-design
mode: design
sd_id: SD-08
title: Cost Latency and Reliability under Load
domains: [PROD, LLM, ENT]
canonical_lessons:
  primary: [PROD-07.01, PROD-08.01, PROD-06.01, PROD-06.02, LLM-05.03]
  supporting: [PROD-03.02, PROD-05.01, LLM-10.04, ENT-08.01]
  reference_only: [ENT-09.01, PROD-10.01, PROD-12.01]
concepts_applied:
  - Capacity and concurrency under contention
  - Workload cost vs unit price
  - Reliability SLOs and deliberate degradation
difficulty: advanced
estimated_time: 45-60 min
related_labs: [LAB-07]
interview_format: timed
---

# SD-08 — Cost, Latency, and Reliability under Load

> **Mode:** design · Timed interview pack (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> Assume a serving edge exists (SD-03); this pack designs **behavior when load and money hurt**

## Problem / Users

Your LLM feature works in staging. In production:

- p95 latency spikes at lunch
- provider bill surprises finance
- retries during an outage make things worse
- leadership asks for “five nines” without budget

Design for **cost, latency, and reliability as coupled controls**, not three separate wishlists.

## Requirements

### Functional

- Define workload classes (interactive, async batch, eval) with separate budgets.
- Enforce admission control and degradation modes (shed, shorten, downgrade model, queue).
- Track **cost per successful task** and per tenant, not only token invoices.
- Expose SLIs/SLOs and error-budget policy for the AI path.
- Support kill switches and load-shed that preserve critical flows.

### Non-functional

- Interactive p95/TTFT targets with explicit load assumptions (RPS, prompt size).
- Availability target that names dependencies (provider, cache, DB).
- Cost envelope (daily/monthly) with alerts before hard fail.
- No unbounded queues for interactive traffic.

## Constraints and Assumptions

```text
Unit price ≠ workload cost
Retries × failures can dominate both cost and latency
Criticality (ENT-09) ≠ “we want it fast” preference
```

**Assumptions:** multi-tenant internal product; hosted model primary; self-host optional later.

## Architecture

```text
Traffic classes → Admission / prioritization
  → Interactive pool (strict latency, small queue)
  → Batch pool (throughput, larger queue, cheaper model OK)
  → Eval pool (isolated, preemptible)
        ↓
Executor + timeout/retry budgets (classified)
        ↓
Degradation controller
  - shorten max tokens / context
  - route to smaller model
  - cache FAQ
  - return retrieval-only / canned safe response
        ↓
Telemetry: latency, queue age, retry rate, cost burn, SLO burn
```

## Data / Retrieval

If RAG present, context size is a first-class cost/latency lever—cap packer budget under load (coordinate with SD-01).

## Model / LLM Layer

- Prefill vs decode shapes capacity (LLM-05.03 awareness).
- Model downgrade is a product decision with quality gates—not silent.
- Prompt caching / identical request coalescing only with tenancy/privacy rules.

## Tools / Orchestration

If agents exist, cap tool fanout under load; defer non-critical tools.

## Evaluation

- Load tests with realistic prompt size mix; measure rejection vs latency.
- Cost replay: estimate bill under growth scenarios.
- Game days: provider 429/5xx → verify retry budgets and degradation.
- Gate: no raise of concurrency without SLO + cost evidence.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Retry storm | Retry rate, upstream errors | Disable retries; shed |
| Queue meltdown | Queue age | Reject interactive; keep batch slow |
| Cost cliff | Burn alerts | Kill switch; downgrade |
| Silent quality drop on downgrade | Offline eval slices | Feature flag; announce |
| “Five nines” without budget | Architecture review | Reset SLO to funded reality |

## Security

- Load-shed must not bypass authz.
- Cost dashboards shouldn’t leak prompts.

## Cost / Latency

- Drivers: tokens, retries, idle streams, GPU idle, cross-region, over-retrieval.
- Own **budgets per class**; publish unit economics to ENT FinOps stakeholders without rewriting ENT-08.

## Scaling

- Breaks first: provider caps or decode capacity, then edge, then human support when degraded UX spikes.
- Levers: pools, caches, prompt/context budgets, batch windows, reserved capacity for critical tenants (ENT-09 concentration awareness).

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| One shared pool | Simple | Noisy neighbor | Low scale only |
| Strict interactive shed | Protects p95 | User-visible rejects | Peak hours |
| Aggressive downgrade | Saves cost | Quality hits | With eval gate |
| Huge queues | Absorbs bursts | Tail latency | Batch only |
| Over-provision GPUs | Headroom | Idle cost | Spiky critical load |

## Interview Discussion Points

1. What is your first bottleneck under 10× load—and how do you know?
2. How do you calculate cost per successful task?
3. When are retries harmful?
4. Design a degradation ladder for interactive chat.
5. How do SLOs and error budgets change AI ops behavior?
6. How would you explain a latency vs cost trade-off to finance and product together?
7. What differs for a criticality-tier-1 AI dependency?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Capacity / scaling | [`PROD-07.01`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md) | primary |
| Latency / throughput / perf | [`PROD-08.01`](../../../docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/01-AI-Latency-Throughput-and-Performance-Analysis.md) | primary |
| SLIs/SLOs / isolation / retries | [`PROD-06.01`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md) · [`PROD-06.02`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | primary |
| Prefill/decode capacity intuition | [`LLM-05.03`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/03-Prefill-Decoding-and-Key-Value-Caching.md) | primary |
| Serving concurrency / telemetry / TCO / FinOps | PROD-03.02, PROD-05.01, LLM-10.04, ENT-08.01 | supporting |
| Criticality / ops / readiness | ENT-09.01, PROD-10.01, PROD-12.01 | reference_only |

## Notes / Non-goals

- Not a full FinOps course or K8s autoscaler deep dive.
- Serving edge mechanics → SD-03 / [LAB-07](../../labs/PROD/production-llm-service-mini/).
- Enterprise criticality governance → ENT-09; readiness sign-off → PROD-12.
- **Classic building blocks to reuse under load:** [CSD-02](../CSD-02-distributed-rate-limiter/) (admission/quotas), [CSD-07](../CSD-07-distributed-cache/) (cache hit-rate vs stampede), [CSD-08](../CSD-08-async-job-queue-workers/) (queue lag, retries, DLQ as reliability levers).
