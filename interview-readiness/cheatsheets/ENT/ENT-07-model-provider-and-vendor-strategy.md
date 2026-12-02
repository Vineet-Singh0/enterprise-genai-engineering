---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENT-07.01
  - ENT-07.02
  - ENT-07.03
  - ENT-07.README
concepts_recalled:
  - Enterprise model and provider selection strategy
  - Provider diversification, portability and vendor lock-in
  - AI vendor risk, procurement and exit strategy
---

# Cheatsheet — ENT-07 Model, Provider & Vendor Strategy

> **Mode:** compress · Does **not** own routing/integration mechanisms (ENT-06), detailed economics (ENT-08), continuity/resilience requirements (ENT-09), or model-internals/inference (LLM)

## Chapter

`ENT-07` — Model, Provider and Vendor Strategy

## Core Definitions

- **Model decision:** which AI capability is suitable. **Provider decision:** who supplies it and under what conditions. They are separate.
- **Enterprise suitability:** fit with enterprise requirements beyond capability—technical, enterprise (governance, data, geography, support), and strategic.
- **Strategic fit:** requirements + capability needs + provider characteristics + future evolution.
- **Portability:** practical substitution at acceptable cost, effort and risk—across model, provider, application, data, operations and organizational knowledge.
- **Abstraction:** hides implementation differences; it does **not** by itself deliver portability.
- **Lock-in:** accumulated technical, data, application, operational, commercial and organizational dependency.
- **Concentration vs diversification:** concentration brings standardization and simplicity but strategic exposure; diversification reduces exposure but adds complexity.
- **Exit trigger:** starts reassessment. **Exit criterion:** supports the decision. **Exit readiness:** viable substitution/exit option exists *before* it is needed.

## Mental Model

```text
CHOOSE    requirements → candidates → technical + enterprise + strategic fit → trade-offs
MANAGE    portability · concentration · diversification · lock-in dimensions
PRESERVE  vendor risk → procurement/contract conditions → substitution → exit
```

**Principle:** dependency is not inherently bad—make it *intentional, understood, proportionate and manageable*.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Benchmark performance vs enterprise suitability | Leaderboard ≠ fit |
| Model vs provider dependency | Swapping one does not swap the other |
| Abstraction vs portability | Interface layer ≠ cheap substitution |
| Technical vs commercial vs contractual dependency | Exit difficulty is multi-dimensional |
| Exit trigger vs exit criterion | Start review vs decide |
| ENT-07 strategic substitution vs ENT-09 resilience-required substitution | Strategy ≠ continuity requirement |
| ENT-07 selection vs ENT-06 routing | Which supplier ≠ how requests are routed |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Best-capability single provider | Performance, simplicity | Concentration, bargaining weakness |
| Multi-provider | Optionality, bargaining leverage | Complexity, uneven behavior, duplicated governance |
| Open/self-managed models | Control, potential portability | Operational burden (cost analysis → ENT-08) |
| Thick abstraction layer | Looks portable | Lowest-common-denominator, hidden coupling, false confidence |
| Favorable procurement terms | Flexibility | Cost, negotiation limits |

## Common Failure Modes

- Selecting on benchmarks alone; enterprise suitability checked late
- Portability assumed from an abstraction layer; prompts, evals, data formats and workflows remain provider-specific
- Data and application dependencies ignored when planning exit
- Contracts silent on notice periods, data export, product changes, geography
- Exit plan exists on paper but substitution never tested for adequacy
- Provider change treated as a pure engineering swap (governance reassessment skipped)

## Interview Traps

- “We use a gateway, so we have no lock-in.”
- “Multi-vendor is always safer.”
- “Pick the top benchmark model.”
- Turning the answer into a pricing or FinOps analysis
- Asserting vendor claims or specific products as facts

## High-Value Interview Questions

1. How do you select models/providers beyond benchmarks?
2. Why doesn't an abstraction layer equal portability?
3. What should define exit readiness before you sign?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Model/provider selection | [`docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/01-Enterprise-Model-and-Provider-Selection-Strategy.md`](../../../docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/01-Enterprise-Model-and-Provider-Selection-Strategy.md) | Compressed |
| Portability / diversification / lock-in | [`docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/02-Provider-Diversification-Portability-and-Vendor-Lock-In.md`](../../../docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/02-Provider-Diversification-Portability-and-Vendor-Lock-In.md) | Compressed |
| Vendor risk / procurement / exit | [`docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/03-AI-Vendor-Risk-Procurement-and-Exit-Strategy.md`](../../../docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/03-AI-Vendor-Risk-Procurement-and-Exit-Strategy.md) | Compressed |
| Scope | [`docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/README.md`](../../../docs/07-ENT/ENT-07-Model-Provider-and-Vendor-Strategy/README.md) | Boundaries |

## Notes

- Governance of provider change → ENT-02/03. Routing/gateway → ENT-06. Economics/portfolio → ENT-08. Continuity and degraded modes → ENT-09. Technical serving → PROD.
