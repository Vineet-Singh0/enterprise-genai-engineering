---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - PROD-05.01
  - PROD-05.02
  - PROD-05.03
  - PROD-05.README
concepts_recalled:
  - Production AI observability
  - Logs metrics traces
  - AI-specific operational signals
  - Observability architecture and signal design
---

# Cheatsheet — PROD-05 AI Observability & Telemetry

> **Mode:** compress · Does **not** own concepts · Canonical teaching stays in `docs/06-PROD/PROD-05-...`  
> Vendor-neutral: tools are examples, not the curriculum.

## Chapter

`PROD-05` — AI Observability and Telemetry

## Core Definition

- **Observability:** designing **enough operational evidence** to understand system behavior—not “collecting dashboards.”
- **Telemetry:** the emitted signals (logs, metrics, traces, AI-specific signals) that become that evidence after collection, correlation, and analysis.
- **Operational evidence:** trustworthy, correlatable signals that support diagnosis and engineering decisions.

## Mental Model

```text
AI system events
  → logs / metrics / traces / AI-specific signals
  → collect → process → correlate
  → evidence
  → understand / diagnose / decide
```

## Key Distinctions

| Distinction | Remember |
|---|---|
| Monitoring vs observability | Monitoring watches known conditions; observability supports investigation of unknowns |
| Telemetry vs evidence | Raw signals ≠ useful evidence without design/quality |
| PROD-05 vs PROD-06/08/10/11 | Evidence design ≠ reliability/optimization/ops response/eval methodology |
| Classic signals vs AI signals | Tokens, model/version, provider/routing, queue/inference, tool/retrieval outcomes add AI ops visibility |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| High-cardinality labels | Fine diagnosis | Cost, query pain, noise |
| Heavy sampling | Lower cost | Blind spots / weaker evidence |
| Long retention | Historical forensics | Storage cost, privacy exposure |
| Verbose logging | Detail | PII leakage, noise, cost |

## Common Failure Modes

- Signals exist but cannot be correlated (missing IDs/context)
- Measuring the wrong layer (infra up while AI path failing)
- Privacy-blind telemetry (prompts/PII in logs)
- Cardinality explosions / unsustainable cost
- Confusing production telemetry with offline evaluation quality

## Interview Traps

- Naming vendors instead of signal purpose
- “We have Grafana” as proof of observability
- Treating token metrics as model-quality evaluation

## High-Value Interview Questions

1. What makes telemetry *operationally useful* for an AI service?
2. Which AI-specific signals would you add beyond classic RED metrics?
3. How do sampling and cardinality trade off against diagnosis?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Observability foundation | [`docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md`](../../../docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/01-Production-AI-Observability-and-Telemetry.md) | Compressed |
| Logs / metrics / traces / AI signals | [`docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/02-Logs-Metrics-Traces-and-AI-Specific-Signals.md`](../../../docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/02-Logs-Metrics-Traces-and-AI-Specific-Signals.md) | Compressed |
| Architecture & signal design | [`docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/03-AI-Observability-Architecture-and-Signal-Design.md`](../../../docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/03-AI-Observability-Architecture-and-Signal-Design.md) | Compressed |
| Chapter boundaries | [`docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/Readme.md`](../../../docs/06-PROD/PROD-05-AI-Observability-and-Telemetry/Readme.md) | Boundary map |

## Notes / Nuance Pointers

- Reliability actions → PROD-06; performance/cost tuning → PROD-08; incident process → PROD-10; eval criteria → PROD-11 / AGT-10.
- Agent reliability / safety strategy → AGT-11; PROD-05 owns observability evidence design, not agent recovery policy.
