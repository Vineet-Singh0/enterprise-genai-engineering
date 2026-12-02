---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - PROD-06.01
  - PROD-06.02
  - PROD-06.03
  - PROD-06.README
concepts_recalled:
  - Reliability SLIs, SLOs, error budgets
  - Failure isolation, timeouts, retries, backpressure
  - Graceful degradation, fallbacks, dependency failure
---

# Cheatsheet — PROD-06 Production AI Reliability

> **Mode:** compress · Does **not** own concepts · Canonical teaching stays in `docs/06-PROD/PROD-06-...`  
> Vendor-neutral: libraries are examples, not the curriculum.

## Chapter

`PROD-06` — Production AI Reliability (service reliability; **≠ AGT-11 agent safety**)

## Core Definition

- **Reliability:** acceptable, predictable behavior despite workload variation and failure—not “no failures.”
- **SLI / SLO / error budget:** measured indicator → target → allowed unreliability that constrains change velocity.
- **Reliability controls:** isolation, timeouts, bounded retries, backpressure, load shedding, fallback, degraded modes.

## Mental Model

```text
Define & measure (SLI → SLO → error budget)
  → contain failure/overload (isolation, timeouts, retries, backpressure)
  → degrade safely (fallback, degraded mode, fail-open/closed)
  → protect the user-visible outcome
```

## Key Distinctions

| Distinction | Remember |
|---|---|
| Reliability vs availability | Availability is one dimension; latency, timeouts, freshness count |
| Reliability vs AI quality | Up and fast ≠ correct (quality → PROD-11) |
| Retry vs fallback vs degraded mode | Same path again vs alternate path vs reduced function |
| Timeout vs circuit breaker | Breaker doesn’t replace timeouts |
| Backpressure vs load shedding | Slow producers/bound work vs reject excess |
| Error budget vs permission to fail | A constraint on risk and change, not a license |
| PROD-06 vs AGT-11 | Runtime failure behavior vs agent-specific safety controls |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Retries | Recover transient faults | Amplification, retry storms |
| Tight timeouts | Fast failure, freed resources | Premature failure on long AI calls |
| Fallback model/provider | Continuity | Quality/contract mismatch; untested path fails too |
| Stale/cached response | Availability | Freshness/correctness risk |
| Fail-open vs fail-closed | Availability vs safety | Pick per dependency criticality |

## Common Failure Modes

- Missing/unpropagated timeouts and deadlines
- Unbounded or non-idempotent retries amplifying outages
- SLIs ignoring tail latency, streaming, async, or user-visible outcome
- Shared pools letting one dependency take everything down
- Fallback never exercised

## Interview Traps

- “Add retries” as the first answer
- Treating 99.99% as always better regardless of cost
- Mixing reliability with prompt-injection/agent guardrails

## High-Value Interview Questions

1. How do you define SLIs for a streaming LLM service?
2. How do retries become outages, and how do you stop that?
3. How do you choose a fallback and avoid fallback failure?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| SLIs, SLOs, error budgets | [`docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md) | Compressed |
| Isolation, timeouts, retries, backpressure | [`docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | Compressed |
| Degradation, fallbacks, dependency failure | [`docs/06-PROD/PROD-06-Production-AI-Reliability/03-Graceful-Degradation-Fallbacks-and-Dependency-Failure.md`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/03-Graceful-Degradation-Fallbacks-and-Dependency-Failure.md) | Compressed |
| Chapter boundaries | [`docs/06-PROD/PROD-06-Production-AI-Reliability/Readme.md`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/Readme.md) | Boundary map |

## Notes / Nuance Pointers

- Agent safety/containment → AGT-11; evidence signals → PROD-05; incident handling → PROD-10; capacity → PROD-07; quality evaluation → PROD-11.
