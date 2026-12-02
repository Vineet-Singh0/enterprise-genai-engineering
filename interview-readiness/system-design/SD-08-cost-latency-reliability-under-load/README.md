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
estimated_time: 60-90 min
related_labs: [LAB-07]
interview_format: timed
---

# SD-08 — Cost, Latency, and Reliability under Load

> **Mode:** design · GenAI track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** design coupled controls for cost, latency, and reliability when load and money hurt — not three wishlists  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*  
> **Framework-free first** · Autoscaler/vendor brands are optional comparisons  
> **Assumes SD-03 exists:** serving edge already provides validate, admission hooks, queues, timeouts, streaming, telemetry — this pack designs **behavior under contention**

## Problem / Users

Your LLM feature works in staging. In production:

- p95 / TTFT spikes every weekday lunch
- Finance sees a surprise provider bill mid-month
- An upstream blip triggers retries that amplify the outage
- Leadership asks for “five nines” without funding headroom or on-call

Assume a production serving edge already exists ([SD-03](../SD-03-production-llm-api-serving-edge/)): auth, validation, basic quotas, bounded queues, classified retries, streaming semantics, and cost signals. Your job is to design **how the system behaves when load and money collide** — workload classes, admission under pressure, degradation ladders, SLOs/error budgets, and unit economics that product and finance can share.

**Why this is an interview staple:** GenAI systems fail as *coupled* cost × latency × reliability problems. Interviewers listen for deliberate shed/degrade order, retry budgets, and “cost per successful task,” not token unit price trivia alone.

## Clarify with the interviewer

Ask before drawing:

1. Traffic mix — interactive chat vs async batch vs offline eval? Separate pools or one queue today?
2. Hosted provider only, self-hosted GPUs, or hybrid? Caps differ.
3. Multi-tenant? Noisy-neighbor and per-tenant kill switches matter.
4. What is “critical” — ENT criticality tier, revenue path, or just VIP opinions?
5. Existing SLOs / error budgets, or greenfield?
6. Can product accept shorter answers, smaller models, or retrieval-only under load?
7. Peak shape — 2× lunch spike or 20× launch event?

**State aloud (example assumptions for this pack):**

- Multi-tenant internal product; hosted model primary; self-host optional later.
- SD-03 edge already emits `trace_id`, latency, retries, estimated cost_units.
- Interactive traffic must not share unbounded queues with batch/eval.
- No fabricated “we hold p95=200ms at 10k RPS” claims — show the method and funded assumptions.

## Requirements

### Functional

- Define **workload classes** (interactive, async batch, eval) with separate concurrency, queue, and cost budgets.
- Enforce **admission control** and **degradation modes**: shed, shorten context/tokens, downgrade model, queue/ defer, cache/FAQ, safe canned response.
- Track **cost per successful task** and per tenant — not only raw token invoices.
- Expose SLIs/SLOs and an **error-budget policy** for the AI path (what slows feature launches when burned).
- Kill switches and load-shed that preserve critical flows without bypassing authz.
- Retry / timeout budgets that are **class-aware** (interactive ≠ batch).

### Non-functional

| Concern | Target to defend in interview |
|---|---|
| Interactive latency | p95 / TTFT with explicit RPS + prompt-size assumptions |
| Availability | Named dependencies (provider, cache, DB, retrieval); funded target ≠ aspirational five nines |
| Cost envelope | Daily/monthly burn alerts before hard fail; per-tenant caps |
| Queueing | No unbounded interactive queues; reject with Retry-After / 429/503 |
| Operability | Game-day proven degradation; dashboards for retry rate, queue age, SLO burn, cost burn |

## Capacity estimation

Show the method; plug interviewer numbers.

```text
Assume interactive chat:
  20 RPS average, peak 5× → 100 RPS
  Prompt 2k tokens in + 500 out average
  Hosted: cost ≈ RPS × (in+out tokens) × unit_price × (1 + retry_overhead)
  Retry overhead during partial outage: if 30% calls retry once → ~1.3× tokens and load

Concurrency intuition (order-of-magnitude):
  If p50 latency 2s holding a worker/slot → need ~ RPS × latency slots
  100 RPS × 2s ≈ 200 in-flight interactive slots (plus headroom)
  Batch jobs with 30s latency eat slots differently — isolate pools

Decode-sensitive note (LLM-05.03 awareness):
  Long completions hold capacity longer than short FAQ answers
  Prefill-heavy large contexts spike TTFT and cost even at modest RPS
```

**Interview move:** always convert “10× load” into **in-flight slots**, **token burn**, and **retry multiplier** — not only RPS on a slide.

## API / Interface

Extend the SD-03 edge with control-plane semantics (shapes illustrative):

```text
POST /v1/generate  (existing)
  headers: x-workload-class: interactive|batch|eval
           x-tenant-id: ...
  → may return 429/503 with Retry-After under admission shed

POST /v1/admin/degradation
  body: { level: 0..N, reasons[], tenant?, class? }   // privileged

GET  /v1/metrics/unit-economics
  → { cost_per_success_by_class, burn_vs_envelope, retry_tax }

GET  /v1/slo/status
  → { sli, slo, error_budget_remaining, burn_rate }
```

Clients must treat **admission rejection** as first-class — not as a bug to infinite-retry.

## Constraints and Assumptions

**Hard**

```text
Unit price ≠ workload cost
Retries × failures can dominate both cost and latency
Criticality (ENT-09) ≠ “we want it fast” preference
SD-03 primitives exist — do not redesign the whole edge from scratch
Silent model downgrade without product/eval gate is a quality incident
```

**Soft**

- Prefer shed batch/eval before interactive; shed optional UX before critical tenants if ENT tiers exist.
- Prefer shorten/downgrade before serving corrupt partials.
- Huge queues absorb bursts for **batch only**.

## Architecture

```text
Traffic classes → Admission / prioritization (quotas, concurrency, envelope)
  → Interactive pool (strict latency, small/no queue)
  → Batch pool (throughput, larger bounded queue, cheaper model OK)
  → Eval pool (isolated, preemptible)
        ↓
Executor (SD-03) + class-aware timeout/retry budgets
        ↓
Degradation controller (ordered ladder)
  - coalesce / cache hit
  - shorten max tokens / context pack budget
  - route to smaller / cheaper model (flagged)
  - retrieval-only or FAQ / canned safe response
  - shed: 429/503 with Retry-After
        ↓
Telemetry: latency, TTFT, queue age, retry rate, cost burn, SLO burn
```

**Trust boundaries:** admin degradation and kill switches are privileged; load-shed never skips authz; cost dashboards redact prompts.

**State:** budgets and degradation level are control-plane config; edge request path remains mostly stateless aside from queue/slot accounting; ledger/metrics are append-only.

## Hot path

**Interactive request under rising load:**

1. Authenticate; classify workload (`interactive` default for chat UI).
2. Admission: check tenant QPS, class concurrency slots, daily cost envelope.
3. If over interactive slot cap → try degradation ladder step before hard shed (policy).
4. Execute via SD-03 path with **tight** timeout and **minimal** retries (often zero retries on overload).
5. On provider 429/5xx: respect retry classification — many interactive paths should fail fast to shed, not amplify.
6. Emit cost_units + success/fail; update burn counters asynchronously.
7. If stream: apply idle/TTFT timeouts; cancel upstream on client abort (do not keep decoding into the void).

**Batch path:** enqueue to bounded batch queue; workers pull with cheaper model defaults; lag is OK until queue-age SLO; shed eval first when batch backlog threatens shared dependencies.

## Data / Retrieval

If RAG is in front (SD-01), **context size is a first-class load lever**:

- Under degradation, shrink packer budget (fewer chunks / tokens) before widening retrieval.
- Over-retrieval at peak multiplies prefill cost and TTFT — cap top-k under load.
- Cache frequent FAQ retrieval packs when tenancy/privacy allows; invalidate on corpus pin change.

## Model / LLM Layer

- **Prefill vs decode** shapes capacity (LLM-05.03): long prompts hurt TTFT and slot time; long max_tokens hurt decode occupancy and bill.
- Model **downgrade** is a product decision with offline eval gates and a user/ops-visible flag — not a silent swap.
- Prompt caching / identical-request coalescing only with tenant isolation and privacy rules; never coalesce across tenants.
- Fallback model ≠ load-balancing identical replicas — say which you mean (SD-03 routing vs this pack’s degrade).

## Tools / Orchestration

If agents exist (SD-02): under load, **cap tool fanout**, defer non-critical tools, and never speculative-fire high-risk mutate tools. Approval waits are async and must not hold interactive inference slots.

## Deep dive — Workload classes and admission

| Class | Latency posture | Queue | Retry posture | Cost posture |
|---|---|---|---|---|
| Interactive | TTFT / p95 sacred | Tiny or none | Rare, budgeted | Highest unit willingness |
| Batch | Throughput; lag OK | Bounded, larger | More patience | Optimize $/task |
| Eval | Best-effort | Preemptible | Minimal | Hard cap; isolate |

**Admission levers:** per-tenant RPS, global class concurrency, in-flight token estimates, daily envelope. Reuse classic patterns from [CSD-02](../CSD-02-distributed-rate-limiter/) for distributed quotas — GenAI does not invent rate limiting from scratch.

**Interview claim:** one shared pool is fine only at low scale; noisy-neighbor appears as soon as batch eval and chat share decode capacity.

## Deep dive — Degradation ladder

Order matters; write it down and game-day it:

1. **Serve from cache / coalesce** identical in-flight asks (privacy-safe).
2. **Shorten** max completion tokens and RAG context budget.
3. **Downgrade** to smaller/cheaper model with feature flag + quality gate.
4. **Retrieval-only / FAQ / canned safe** response — still authz-correct.
5. **Shed** interactive non-critical with 429/503 + Retry-After; keep critical tier if funded (ENT-09).
6. **Kill switch** feature or tenant when burn or error budget demands.

**Anti-patterns:** infinite queues as “degradation”; retries as the only response to 500s; silent quality drop; shedding by turning off auth checks.

## Deep dive — Cost per successful task and retry tax

```text
cost_per_success ≈
  (sum tokens × unit_price
   + infra allocation
   + retry_tokens × unit_price
   + wasted partial streams)
  / count(successful_tasks)
```

- Unit price from the invoice is an input, not the KPI.
- Partial streams canceled late still cost prefill/decode — cancel promptly.
- Retry tax during outages can dominate monthly spend; graph `retry_rate × upstream_error` on the same dashboard as burn.
- Publish class-level unit economics to FinOps stakeholders (ENT-08 awareness) without rewriting a FinOps course.

## Evaluation / Correctness

- **Load tests** with realistic prompt-size mix; measure rejection rate vs latency vs cost — not latency alone.
- **Cost replay:** grow RPS and tokens; estimate envelope breach date.
- **Game days:** provider 429/5xx; verify retry budgets, no storm; verify ladder steps and kill switch.
- **Downgrade gates:** offline slice metrics before enabling cheaper model under load.
- **Policy gate:** no raise of concurrency limits without SLO + cost evidence (PROD culture, not vibes).

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Retry storm | Retry rate × upstream errors | Disable/classify retries; shed; jitter |
| Queue meltdown | Queue age / depth | Reject interactive; keep batch slow or shed eval |
| Cost cliff | Burn alerts vs envelope | Kill switch; force downgrade; freeze batch |
| Silent quality drop on downgrade | Offline/online quality slices | Feature flag off; announce |
| “Five nines” without budget | Architecture / exec review | Reset SLO to funded dependency reality |
| Partial stream cost leak | Idle stream metrics | Cancel upstream; shorter idle timeouts |
| Critical tier starved by batch | Class concurrency metrics | Isolate pools; preempt eval |

## Security

- Load-shed and degradation **must not bypass authz** or ACL-aware retrieval filters.
- Cost and trace dashboards redact prompts/PII by default.
- Admin degrade/kill APIs are privileged and audited.
- Tenant A’s coalescing cache must not return Tenant B’s completion.

## Cost / Latency

**Drivers:** tokens (in/out), retries, idle streams, GPU idle from poor batching, cross-region calls, over-retrieval, agent tool fanout.

**Own budgets per class;** interactive pays for latency headroom; batch pays for $/task; eval is capped and preemptible.

Coordinate with SD-03 for emission of cost_units; this pack owns envelopes, alerts, and what you cut first.

## Scaling

**Breaks first:** provider caps or decode capacity → interactive p95; then edge queue wait; then human support when degraded UX spikes; then finance when retry tax hits.

**Levers in order:**

1. Class pools + admission (CSD-02-style quotas)
2. Degradation ladder (shorten → downgrade → shed)
3. Cache / coalesce (CSD-07 patterns; stampede-aware)
4. Batch windows / async deferral (CSD-08 substrate)
5. Reserved capacity for criticality-tier-1 tenants (ENT-09)
6. Only then “more GPUs / higher provider tier” with unit-economics proof

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| One shared pool | Simple | Noisy neighbor | Low scale only |
| Strict interactive shed | Protects p95 | User-visible rejects | Peak hours |
| Aggressive downgrade | Saves cost | Quality hits | With eval gate + flag |
| Huge queues | Absorbs bursts | Tail latency disaster | Batch only |
| Over-provision GPUs | Headroom | Idle cost | Spiky critical load with funding |
| Heavy retries | Mask blips | Outage amplification + bill | Only retryable + budgeted |

## Interview Discussion Points

1. **Q:** What is your first bottleneck under 10× load — and how do you know?  
   **Sketch:** Instrument queue age, in-flight slots, provider 429s, TTFT, token burn. Name the first red SLI; don’t guess “the LLM” vaguely.

2. **Q:** How do you calculate cost per successful task?  
   **Sketch:** Include tokens, retry tax, wasted partials, infra allocation; divide by successes per class/tenant — not invoice line items alone.

3. **Q:** When are retries harmful?  
   **Sketch:** Non-retryable errors, overload/429s, saturated error budgets — retries multiply load and cost. Budget and classify (PROD-06.02).

4. **Q:** Design a degradation ladder for interactive chat.  
   **Sketch:** cache/coalesce → shorten tokens/context → flagged smaller model → FAQ/retrieval-only → 429/503; never silent corrupt answers.

5. **Q:** How do SLOs and error budgets change AI ops behavior?  
   **Sketch:** Burn → freeze risky launches, force degrade, page on burn rate; aspirational five nines without funded deps is rejected.

6. **Q:** Explain latency vs cost to finance and product together.  
   **Sketch:** Show $/successful interactive task vs p95; options: pay for headroom, accept shed, or accept downgrade with quality gate.

7. **Q:** What differs for a criticality-tier-1 AI dependency?  
   **Sketch:** Reserved capacity, stricter shed priority (others cut first), tighter game days, explicit ENT-09 posture — still not unfunded five nines.

8. **Q:** What do you reuse from SD-03 vs invent here?  
   **Sketch:** SD-03: edge mechanics (queue, timeout, stream, telemetry). SD-08: classes, envelopes, ladder, SLO policy, unit economics under load.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Capacity / scaling | [`PROD-07.01`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md) | primary — estimation + levers |
| Latency / throughput / perf | [`PROD-08.01`](../../../docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/01-AI-Latency-Throughput-and-Performance-Analysis.md) | primary — p95/TTFT under load |
| SLIs/SLOs / isolation / retries | [`PROD-06.01`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md) · [`PROD-06.02`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | primary — budgets + backpressure |
| Prefill/decode capacity intuition | [`LLM-05.03`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/03-Prefill-Decoding-and-Key-Value-Caching.md) | primary — slot/time intuition |
| Serving concurrency / telemetry / TCO / FinOps | PROD-03.02, PROD-05.01, LLM-10.04, ENT-08.01 | supporting |
| Criticality / ops / readiness | ENT-09.01, PROD-10.01, PROD-12.01 | reference_only |

## Notes / Non-goals

- Not a full FinOps course, K8s autoscaler deep dive, or provider contract negotiation class.
- Serving edge mechanics → [SD-03](../SD-03-production-llm-api-serving-edge/) / [LAB-07](../../labs/PROD/production-llm-service-mini/).
- Enterprise criticality governance → ENT-09; readiness sign-off → PROD-12.
- **Classic building blocks under load:** [CSD-02](../CSD-02-distributed-rate-limiter/) (admission/quotas), [CSD-07](../CSD-07-distributed-cache/) (hit-rate vs stampede), [CSD-08](../CSD-08-async-job-queue-workers/) (queue lag, retries, DLQ).
