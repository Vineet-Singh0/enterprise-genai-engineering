---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - PROD-01.01
  - PROD-01.02
  - PROD-01.03
  - PROD-01.README
concepts_recalled:
  - AI capability vs production AI system
  - Production requirements, responsibility, and boundaries
  - Component and service boundaries
  - Workload characteristics and architectural trade-offs
---

# Cheatsheet — PROD-01 Production AI System Foundations

> **Mode:** compress · Does **not** own concepts · Canonical teaching stays in `docs/06-PROD/PROD-01-...`  
> Vendor-neutral: tools are examples, not the curriculum.

## Chapter

`PROD-01` — Production AI System Foundations

## Core Definition

- **AI capability:** a model/workflow that can produce a useful result (a prototype can have one).
- **Production AI system:** the capability **plus** users/consumers, requirements, responsibilities, dependencies, boundaries, ownership, and constraints.
- **Workload characteristics:** observable behavior (interactive vs batch, variable traffic, request size, state, dependencies) that, via requirements, drives architecture.

## Mental Model

```text
Capability → users/consumers → requirements (functional + operational)
  → responsibilities → boundaries/dependencies → components/services
  → workload characteristics → requirement → architectural consequence → trade-off
```

## Key Distinctions

| Distinction | Remember |
|---|---|
| Capability vs system | Working model ≠ production-ready system |
| Functional vs operational requirements | What it does vs how it must behave (latency, availability, cost, ownership) |
| System boundary vs deployment vs team boundary | Three different boundaries; do not conflate |
| Component vs service | Logical responsibility vs independently deployed unit; every service boundary has a cost |
| Workload behavior vs requirement | What the system experiences vs what it must satisfy |
| Request count vs workload size | Size, compute intensity, and duration matter, not volume alone |
| PROD-01 vs later PROD | Frames problem/architecture; packaging, serving, delivery, reliability, etc. live in PROD-02…12 |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Split into more services | Isolation, independent change | Coordination, latency, ops burden |
| Keep cohesive/shared | Simplicity | Coupling, contention |
| Sync (immediate) vs async (deferred) | Interactive UX vs resilience/throughput | Latency vs complexity and result delivery |
| Shared vs isolated resources | Efficiency | Noisy neighbors |
| Design for average traffic | Low cost | Fails on bursts |

## Common Failure Modes

- “If the model works, it’s production-ready”
- Boundaries drawn around technology instead of responsibility
- Treating external providers as removing responsibility
- Designing only for average traffic; treating all workloads as interactive
- Assuming AI ⇒ GPU; ignoring state and dependency behavior
- Deferring operational requirements until after architecture

## Interview Traps

- Answering with a component list instead of requirements and responsibilities
- Equating “production” with “deployed”
- Proposing microservices by default
- Optimizing cost before understanding requirements

## High-Value Interview Questions

1. Why is a working AI model not a production system?
2. How do workload characteristics turn into architecture decisions?
3. When should a responsibility get its own service boundary?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Problem framing & boundaries | [`docs/06-PROD/PROD-01-Production-AI-System-Foundations/01-Production-AI-Problem-and-Production-Boundaries.md`](../../../docs/06-PROD/PROD-01-Production-AI-System-Foundations/01-Production-AI-Problem-and-Production-Boundaries.md) | Compressed |
| Architecture & service boundaries | [`docs/06-PROD/PROD-01-Production-AI-System-Foundations/02-Production-AI-System-Architecture-and-Service-Boundaries.md`](../../../docs/06-PROD/PROD-01-Production-AI-System-Foundations/02-Production-AI-System-Architecture-and-Service-Boundaries.md) | Compressed |
| Workload characteristics & trade-offs | [`docs/06-PROD/PROD-01-Production-AI-System-Foundations/03-Production-Workload-Characteristics-and-Trade-offs.md`](../../../docs/06-PROD/PROD-01-Production-AI-System-Foundations/03-Production-Workload-Characteristics-and-Trade-offs.md) | Compressed |
| Chapter boundaries | [`docs/06-PROD/PROD-01-Production-AI-System-Foundations/Readme.md`](../../../docs/06-PROD/PROD-01-Production-AI-System-Foundations/Readme.md) | Boundary map |

## Notes / Nuance Pointers

- Packaging/runtime → PROD-02; serving → PROD-03; release → PROD-04; observability → PROD-05; reliability → PROD-06; scaling → PROD-07; performance/cost → PROD-08; security → PROD-09; operations → PROD-10; lifecycle/eval → PROD-11; readiness synthesis → PROD-12.
