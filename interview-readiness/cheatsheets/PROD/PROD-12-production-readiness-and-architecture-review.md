---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - PROD-12.01
  - PROD-12.02
  - PROD-12.03
  - PROD-12.README
concepts_recalled:
  - Production readiness and architecture review
  - Production trade-offs and operational design
  - End-to-end production system validation
---

# Cheatsheet — PROD-12 Production Readiness & Architecture Review

> **Mode:** compress · Does **not** own concepts · Canonical teaching stays in `docs/06-PROD/PROD-12-...`  
> Vendor-neutral. This is a **synthesis** chapter, not a new implementation topic.

## Chapter

`PROD-12` — Production Readiness and Architecture Review

## Core Definition

- **Production readiness:** judgment that the *complete* system meets its production requirements, backed by evidence.
- **Architecture review:** checks requirements-to-architecture alignment, constraints, risks, ownership, and trade-offs.
- **End-to-end validation:** normal-path, failure-path, degraded-mode, AI-quality, performance, capacity, security, and recovery evidence traced to requirements.
- **Outcomes:** Ready, Conditionally Ready, or Not Ready—documented in decision records.

## Mental Model

```text
Requirements → architecture → constraints → operational design
  → evidence (claims vs proof) → gaps/risks → decision (go / conditional / no-go)
  → validation → re-review as system changes
```

## Key Distinctions

| Distinction | Remember |
|---|---|
| Claim vs evidence | “We have retries” ≠ demonstrated failure behavior |
| Architectural correctness vs readiness | Sound design can still be operationally unready |
| Blocker vs non-blocking risk | Decide what must close before launch |
| Review vs implementation | PROD-12 evaluates adequacy; PROD-03…11 teach the mechanisms |
| Conditional readiness vs exception | Time-bound conditions with owners vs accepted deviations |
| One-time sign-off vs continuous validation | Readiness decays as dependencies/workload change |
| PROD-12 vs AGT-12 | Production readiness / operational design ≠ agent-specific architecture coherence |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Quality vs latency/cost | Better outputs | Budget breach |
| External vs self-hosted models | Speed vs control | Vendor concentration vs ops burden |
| Redundancy | Availability | Complexity, cost |
| Automation vs control | Speed | Unsafe blast radius |
| Managed vs owned | Less toil | Less visibility/control |
| Early launch with conditions | Value sooner | Accumulated technical debt |

## Common Failure Modes

- Checklist theater: boxes ticked without evidence
- Validation only on the happy path
- Unowned risks or unrecorded exceptions
- Ignoring dependency concentration and reversibility
- Readiness never revisited after major change

## Interview Traps

- Reciting every PROD chapter instead of making a judgment
- Answering “is it ready?” without defining acceptance criteria
- Re-teaching mechanisms (e.g., canary details) instead of assessing adequacy

## High-Value Interview Questions

1. How do you decide Ready vs Conditionally Ready for an AI launch?
2. What end-to-end failure scenarios must you validate?
3. How do you evaluate reversibility and blast radius of a design?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Readiness & architecture review | [`docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/01-Production-Readiness-and-Architecture-Review.md`](../../../docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/01-Production-Readiness-and-Architecture-Review.md) | Compressed |
| Trade-offs & operational design | [`docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/02-Production-Trade-offs-and-Operational-Design.md`](../../../docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/02-Production-Trade-offs-and-Operational-Design.md) | Compressed |
| End-to-end validation | [`docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/03-End-to-End-Production-System-Validation.md`](../../../docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/03-End-to-End-Production-System-Validation.md) | Compressed |
| Chapter boundaries | [`docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/README.md`](../../../docs/06-PROD/PROD-12-Production-Readiness-and-Architecture-Review/README.md) | Boundary map |

## Notes / Nuance Pointers

- Mechanism depth → owning chapter (PROD-02…11); post-launch operation → PROD-10; enterprise governance → ENT.
- Agent-specific architecture and design review → **AGT-12** (coherence/appropriateness of the agent design—not a substitute for PROD-12 readiness).
