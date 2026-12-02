---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENT-09.01
  - ENT-09.02
  - ENT-09.03
  - ENT-09.README
concepts_recalled:
  - AI criticality, dependency mapping and concentration risk
  - Continuity, degraded modes and recovery requirements
  - Enterprise AI resilience and dependency governance
---

# Cheatsheet — ENT-09 AI Criticality, Resilience & Dependency Governance

> **Mode:** compress · Does **not** own generic risk methodology (ENT-03), strategic provider diversification/exit (ENT-07), portfolio funding (ENT-08), or technical reliability/DR implementation (PROD)

## Chapter

`ENT-09` — AI Criticality, Resilience and Dependency Governance

## Core Definitions

- **Criticality:** how important the AI-enabled capability is and what happens if it is lost or degraded—judged from business context, not model sophistication. **Not the same as risk.**
- **Upstream dependency:** what it depends on. **Downstream:** what depends on it. **Shared:** used by several capabilities. **Common:** can affect otherwise independent capabilities.
- **Dependency concentration:** how much important capability rests on the same dependency.
- **Availability vs continuity:** usable now vs business outcome can continue.
- **Degraded mode / minimum viable AI capability / fallback / substitution:** intentionally reduced operation; minimum needed for an acceptable outcome; alternative operating mode (not necessarily another model); another capability performing the function.
- **Continuity tolerance:** acceptable duration, degradation, delay or manual effort.
- **Recovery requirement:** enterprise outcome to be restored—**not** technical RTO/RPO procedures (PROD).
- **Resilience strategy / posture / treatment:** intended approach / current state vs requirements / action to close a gap.
- **Strategic redundancy:** alternative paths kept when requirements justify the cost and complexity.

## Mental Model

```text
CRITICALITY → DEPENDENCIES → CONCENTRATION → consequence of loss/degradation
→ CONTINUITY requirement → DEGRADED MODE / FALLBACK / SUBSTITUTION
→ RECOVERY requirement → RESILIENCE STRATEGY → DEPENDENCY GOVERNANCE → CONTINUOUS REVIEW
```

**Core principle:** application-level independence ≠ enterprise-level independence.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Criticality vs risk | Importance/consequence of loss ≠ likelihood/severity assessment |
| Availability vs continuity | Uptime ≠ business outcome preserved |
| Fallback vs second AI model | Manual or reduced process may satisfy the need |
| Recovery requirement vs technical recovery | What must be restored ≠ how |
| ENT-09 resilience-driven substitution vs ENT-07 strategic substitution | Continuity need ≠ vendor strategy |
| Concentration vs defect | Contextual: acceptable or not |
| Alternatives vs independent alternatives | Fallbacks may share the same dependency |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Strategic redundancy | Continuity | Cost, complexity, drift between paths |
| Centralized platform/provider | Efficiency, governance | Concentrated correlated failure exposure |
| Diversified providers | Less concentration | Engineering/governance overhead |
| Intentional degraded mode | Cheaper than full redundancy | Needs defined tolerance and tested fallback |
| Tight continuity targets | Lower business disruption | Investment pressure (ENT-08) |

## Common Failure Modes

- Criticality inferred from model sophistication or hype
- Dependency map stops at the application; shared provider, platform, data or identity service missed
- Fallback defined but depends on the same failing component
- Continuity requirements defined during the outage
- Redundancy assumed for every capability regardless of criticality
- Resilience reviewed once; dependencies changed without reassessment

## Interview Traps

- “High criticality means multi-provider and zero downtime.”
- “Resilience = infrastructure uptime / DR plan.”
- Equating criticality with a generic risk score
- Giving RTO/RPO or failover runbooks as the ENT answer
- Absorbing ENT-07 portability or ENT-03 treatment into the answer

## High-Value Interview Questions

1. Criticality vs risk—give an example where they diverge.
2. How do you define a minimum viable AI capability?
3. When does concentration warrant treatment?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Criticality / dependencies / concentration | [`docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/01-AI-Criticality-Dependency-Mapping-and-Concentration-Risk.md`](../../../docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/01-AI-Criticality-Dependency-Mapping-and-Concentration-Risk.md) | Compressed |
| Continuity / degraded modes / recovery | [`docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/02-AI-Continuity-Degraded-Modes-and-Recovery-Requirements.md`](../../../docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/02-AI-Continuity-Degraded-Modes-and-Recovery-Requirements.md) | Compressed |
| Resilience / dependency governance | [`docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/03-Enterprise-AI-Resilience-and-Dependency-Governance.md`](../../../docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/03-Enterprise-AI-Resilience-and-Dependency-Governance.md) | Compressed |
| Scope | [`docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/Readme.md`](../../../docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/Readme.md) | Boundaries |

## Notes

- Governance → ENT-02. Risk → ENT-03. Dependency structure → ENT-06. Provider strategy/exit → ENT-07. Investment → ENT-08. Technical reliability, DR, incident response → PROD/AGT-11.
