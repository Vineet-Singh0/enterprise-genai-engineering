---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - LLM-10.01
  - LLM-10.02
  - LLM-10.03
  - LLM-10.04
  - LLM-10.05
  - LLM-10.06
  - LLM-10.07
  - LLM-10.08
  - LLM-10.README
concepts_recalled:
  - Workload specification and eligibility
  - Shortlisting and evidence sufficiency
  - Cost, latency, and TCO
  - Hosted APIs, open weights, ecosystem fit
  - Comparative decision frameworks and decision records
---

# Cheatsheet — LLM-10 Model Selection and Ecosystem Decisions

> **Mode:** compress · Does **not** own the model landscape (LLM-01), evaluation methodology (LLM-08), optimization mechanisms (LLM-09), serving (PROD), or governance (ENT)

## Chapter

`LLM-10` — Model Selection and Ecosystem Decisions

## Core Definition

- **Principle:** select the simplest model and ecosystem that satisfy requirements, using evidence and explicit constraints—not popularity or one benchmark.
- **Workload specification:** task, I/O patterns, latency/throughput/availability, privacy, cost, maintainability; separates hard constraints from preferences.
- **Eligibility states:** eligible, ineligible (confirmed violation), eligibility-unconfirmed (missing evidence ≠ violation).
- **Shortlist:** plausible candidates derived from required capabilities, kept traceable.
- **Evidence sufficiency:** Sufficient / Insufficient / Conflicting for a defined decision; judge by workload relevance, provenance, version, conditions.
- **Economics:** cost per successful task, retries/fallbacks, end-to-end latency percentiles, concurrency, TCO with consistent scope.
- **Access vs deployment vs ecosystem:** hosted API, open weights, self-hosted, managed hosting; interface portability ≠ behavioral portability.
- **Adaptation feasibility:** a conditional hypothesis, not demonstrated capability.
- **Decision record:** recommendation, evidence, assumptions, risks, fallback, reconsideration triggers.

## Mental Model

```text
workload spec → hard constraints → eligibility → shortlist
  → evidence (LLM-08 methods) → cost/latency/TCO → ecosystem fit
  → adaptation dependencies → compare (constraint-first, then trade-offs)
  → decision record + re-evaluation triggers
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Hard constraint vs preference | Mandatory failure can’t be offset by a high score |
| Missing evidence vs confirmed failure | Unknown ≠ ineligible |
| Measured capability vs projected post-adaptation | Projection is a hypothesis |
| Unit price vs workload cost | Tokens, retries, success rate matter |
| Latency vs throughput; inference vs end-to-end | Different boundaries and loads |
| Access method vs deployment model | Separate decisions |
| LLM-10 uses evidence vs LLM-08 defines method | Decision vs methodology |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Hosted API | Fewer infra duties | Service dependency, behavior drift |
| Open weights / self-host | Flexibility, control | Serving, maintenance, license duties |
| Managed hosting of open weights | Access plus less infra | Provider dependence |
| Weighted scoring | Organizes priorities | Hides assumptions; needs sensitivity analysis |
| Pareto analysis | Removes dominated options without weights | Doesn’t pick among non-dominated |
| Adaptation path | Possible fit gains | Data, compute, regression, lifecycle cost |

## Common Failure Modes

- Choosing by leaderboard or popularity
- Ranking before applying mandatory constraints
- Treating a credible but irrelevant source as sufficient evidence
- Comparing headline prices, double-counting or omitting costs
- Assuming a common API means the same behavior
- Counting projected fine-tune gains as current capability
- No reconsideration triggers when workload or prices change

## Interview Traps

- “Highest benchmark wins”
- “Open weights are cheaper and private”
- “Average latency is enough”
- “A weighted score settles it”
- Re-surveying the landscape (LLM-01) or redesigning evaluation (LLM-08)

## High-Value Interview Questions

1. How do you structure a model selection from requirements to decision record?
2. Hosted API vs open-weight self-hosting for a given workload—what decides it?
3. How do you handle uncertainty and changing conditions in the decision?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Requirements / shortlist | [`01`](../../../docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/01-Requirements-and-Workload-Characterization.md) · [`02`](../../../docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/02-Model-Capability-Fit-and-Candidate-Shortlisting.md) | Compressed |
| Evidence / economics | [`03`](../../../docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/03-Evaluation-Evidence-for-Model-Selection.md) · [`04`](../../../docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/04-Cost-Latency-and-Total-Cost-of-Ownership.md) | Compressed |
| Ecosystem / adaptation | [`05`](../../../docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/05-Hosted-APIs-Open-Weights-and-Ecosystem-Fit.md) · [`06`](../../../docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/06-Adaptation-Feasibility-and-Selection-Dependencies.md) | Compressed |
| Frameworks / synthesis | [`07`](../../../docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/07-Comparative-Decision-Frameworks-and-Trade-offs.md) · [`08`](../../../docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/08-End-to-End-Model-Selection-Lab.md) | Compressed |
| Scope | [`Readme.md`](../../../docs/03-LLM/LLM-10-Model-Selection-and-Ecosystem-Decisions/Readme.md) | Boundaries |

## Notes

- Landscape → LLM-01. Evaluation method → LLM-08. Adaptation/optimization mechanisms → LLM-09. Serving/deployment → PROD. Governance/security → ENT.
- Retrieval-heavy workloads → consider **RET** constraints (corpus, latency, embedding fit) without re-teaching retrieval.
- Agentic workloads → consider **AGT** constraints (tools, autonomy bounds, eval/safety) without re-teaching agents.
- Provider specifics are time-sensitive—verify current sources.
