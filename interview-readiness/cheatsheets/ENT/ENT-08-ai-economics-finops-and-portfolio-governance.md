---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENT-08.01
  - ENT-08.02
  - ENT-08.03
  - ENT-08.README
concepts_recalled:
  - AI cost models, FinOps and unit economics
  - Portfolio intake, prioritization, funding and value
  - Portfolio governance, optimization and sunset decisions
---

# Cheatsheet — ENT-08 AI Economics, FinOps & Portfolio Governance

> **Mode:** compress · Does **not** own governance authority (ENT-02), provider strategy (ENT-07), resilience requirements (ENT-09), or technical cost-performance engineering (PROD)

## Chapter

`ENT-08` — AI Economics, FinOps and Portfolio Governance

## Core Definitions

- **Cost vs value:** consumption vs useful outcome. **Cost vs price:** enterprise economic cost vs supplier price.
- **Allocation:** assigning shared cost. **Attribution:** associating cost with a workload, capability, consumer or outcome.
- **Unit cost vs unit economics:** cost per unit vs the relationship between cost, success and outcome.
- **AI FinOps:** visibility → allocation/attribution → accountability → forecasting → optimization → economic evidence.
- **Initiative vs capability vs system:** investment effort → enduring enterprise function → concrete implementation. State the decision level.
- **Expected vs realized value:** investment hypothesis vs observed evidence.
- **Economic optimization:** make one workload/capability efficient. **Portfolio optimization:** is it the right use of investment capacity among all capabilities?
- **Portfolio dispositions:** continue, scale, reduce, consolidate, sunset.

## Mental Model

```text
ECONOMICS    cost drivers → unit economics → cost-to-outcome
INVEST       intake → assess → prioritize → fund → experiment → pilot → scale
EVOLVE       realized value → portfolio review → continue/scale/reduce/consolidate/sunset
```

No single metric decides; no universal scoring formula—weigh strategic alignment, expected/realized value, evidence strength, feasibility, reuse, dependencies, capacity and risk inputs.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Cost vs value; lower cost vs better economics | Cheap can be worthless |
| Successful task vs business outcome vs monetized value | Measurement hierarchy |
| Forecast vs budget | Estimate ≠ commitment |
| FinOps vs technical optimization | Economic efficiency ≠ latency/throughput tuning (PROD) |
| Economic vs portfolio optimization | One capability vs composition |
| Overlap vs consolidation | Duplication is not an automatic merge |
| Old vs sunset | Age is not evidence |
| Portfolio decision governance vs ENT-02 governance | Investment decisions ≠ enterprise authority mechanisms |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Fund experiments broadly | Learn under uncertainty | Sprawl, duplicated capabilities |
| Concentrate on proven capabilities | Scale and reuse | Starve emerging options |
| Consolidate overlapping capabilities | Lower cost, reuse | Migration cost, domain fit loss |
| Aggressive cost optimization | Savings | Value or quality erosion |
| Continue under-performing capability | Sunk-cost comfort | Opportunity cost for capacity |

## Common Failure Modes

- Reporting provider price or token usage as economics without outcome linkage
- Shared platform cost left unallocated, hiding true capability cost
- Expected value from the business case never checked against realized evidence
- Pilots scaled without evidence thresholds; no stop condition
- Consolidating on overlap alone; sunsetting on age or budget pressure alone
- Optimizing one workload while the portfolio composition stays wrong

## Interview Traps

- “Cheapest model = best economics.”
- “Unit cost per call is unit economics.”
- Drifting into generic corporate finance or project-portfolio management
- Turning into token-level performance tuning (PROD)
- Quoting made-up ROI numbers

## High-Value Interview Questions

1. Unit cost vs unit economics—show the difference.
2. How do you move from pilot to scale on evidence?
3. What evidence justifies consolidation or sunset?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Cost models / FinOps / unit economics | [`docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/01-AI-Cost-Models-FinOps-and-Unit-Economics.md`](../../../docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/01-AI-Cost-Models-FinOps-and-Unit-Economics.md) | Compressed |
| Intake / prioritization / funding / value | [`docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/02-AI-Portfolio-Intake-Prioritization-Funding-and-Value.md`](../../../docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/02-AI-Portfolio-Intake-Prioritization-Funding-and-Value.md) | Compressed |
| Portfolio governance / optimization / sunset | [`docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/03-AI-Portfolio-Governance-Optimization-and-Sunset-Decisions.md`](../../../docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/03-AI-Portfolio-Governance-Optimization-and-Sunset-Decisions.md) | Compressed |
| Scope | [`docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/Readme.md`](../../../docs/07-ENT/ENT-08-AI-Economics-FinOps-and-Portfolio-Governance/Readme.md) | Boundaries |

## Notes

- Governance → ENT-02. Risk inputs → ENT-03. Provider selection → ENT-07. Resilience-driven investment → ENT-09. Technical cost-performance engineering and operations → PROD.
