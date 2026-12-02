---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - PROD-07.01
  - PROD-07.02
  - PROD-07.03
  - PROD-07.README
concepts_recalled:
  - Capacity planning and scaling models
  - Autoscaling, concurrency, queues, GPU resources
  - Load testing, burst traffic, scaling failure
---

# Cheatsheet — PROD-07 Scaling & Capacity Engineering

> **Mode:** compress · Does **not** own concepts · Canonical teaching stays in `docs/06-PROD/PROD-07-...`  
> Vendor-neutral: autoscalers/hardware are examples, not the curriculum.

## Chapter

`PROD-07` — Scaling and Capacity Engineering

## Core Definition

- **Capacity:** how much workload the system can handle. **Scaling:** how capacity changes as demand changes.
- **Capacity model:** demand (rate, concurrency, request size) → processing time → per-replica throughput → resources → headroom.
- **Scaling validation:** proving through load/burst/saturation tests that the strategy works.

## Mental Model

```text
Demand + workload characteristics → capacity unit & model
  → limiting resource (CPU/memory/GPU/network/dependency quota)
  → scaling strategy (horizontal/vertical/autoscaling, min/max, warm capacity)
  → load/burst/stress validation → production readiness
```

## Key Distinctions

| Distinction | Remember |
|---|---|
| Capacity vs scaling | Size now vs how it adapts |
| Capacity vs performance | PROD-07 how much; PROD-08 how efficiently |
| Concurrency vs capacity | More in-flight work doesn’t add useful throughput indefinitely |
| GPU memory vs compute | Different bottlenecks; utilization alone misleads |
| Scaling signal vs policy vs mechanism | What is measured, what rule, what acts |
| Warm vs cold capacity | Cold start/model load delays make autoscaling non-instant |
| Load vs stress vs burst vs endurance tests | Distinct questions about the system |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Higher headroom / warm pools | Absorb bursts | Idle cost |
| Scale-to-zero | Cost | Cold-start latency |
| Aggressive scale-down | Savings | Oscillation, dropped capacity |
| Queue-depth/wait scaling | Reflects real backlog | Needs tuning; lag |
| Horizontal vs vertical | Elasticity vs simplicity/model fit | Fragmentation or ceiling |

## Common Failure Modes

- Planning from average traffic; ignoring request size/output length
- Scaling on CPU when the bottleneck is GPU memory or a provider quota
- Scaling delay longer than burst duration
- Downstream dependency limits capping usable capacity
- Oscillation; test environment not representative

## Interview Traps

- “Autoscale on CPU”
- Assuming AI always means GPU
- Treating load tests as one number (peak RPS)

## High-Value Interview Questions

1. How would you size capacity for a variable-output LLM API?
2. Which signal drives autoscaling for GPU inference and why?
3. How do you prove the system survives a 10× burst?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Capacity planning & models | [`docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md) | Compressed |
| Autoscaling, queues, GPU | [`docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/02-Autoscaling-Capacity-Concurrency-Queues-and-GPU-Resources.md`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/02-Autoscaling-Capacity-Concurrency-Queues-and-GPU-Resources.md) | Compressed |
| Load testing, burst, scaling failure | [`docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/03-Load-Testing-Burst-Traffic-and-Scaling-Failure.md`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/03-Load-Testing-Burst-Traffic-and-Scaling-Failure.md) | Compressed |
| Chapter boundaries | [`docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/Readme.md`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/Readme.md) | Boundary map |

## Notes / Nuance Pointers

- Queue mechanics → PROD-03; overload/shedding → PROD-06; efficiency tuning → PROD-08; signals → PROD-05.
