---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENT-01.01
  - ENT-01.02
  - ENT-01.03
  - ENT-01.README
concepts_recalled:
  - Enterprise AI capabilities and architectural boundaries
  - Centralized federated and hybrid operating models
  - Architecture principles trade-offs and decisions
---

# Cheatsheet — ENT-01 Enterprise AI Capability Architecture & Operating Models

> **Mode:** compress · Does **not** own governance mechanisms (ENT-02), integration/control architecture (ENT-06), or provider/economics (ENT-07/08)

## Chapter

`ENT-01` — Enterprise AI Capability Architecture and Operating Models

## Core Definition

- **Enterprise AI capability:** an organizational ability to deliver AI outcomes—not merely an app, model, API, or component.
- **Capability vs application:** capability is the enduring ability/boundary; applications consume or realize it.
- **Architectural boundaries:** where a capability begins/ends; what is shared vs domain-specific; where responsibility changes.
- **Operating model:** how AI work is organized—centralized, federated, or hybrid—and who owns what at the operating level.
- **Architecture decision:** choose and **defend** options using principles, constraints, criteria, trade-offs, and consequences—not fashion.

## Mental Model

```text
WHAT exists?     → capabilities + boundaries
HOW operated?    → centralized / federated / hybrid
HOW decided?     → principles → options → trade-offs → rationale → consequences
```

**Architecture vs governance:** Architecture asks what should exist and how it is structured. Governance (ENT-02) asks who is accountable and who has decision rights.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Capability vs application/component | Wrong grain → wrong ownership/reuse |
| Shared vs domain-specific capability | Standardization vs local fit |
| Centralized vs federated vs hybrid ops | Control/consistency vs autonomy/speed |
| Principles vs rules vs constraints | Guidance ≠ hard limit ≠ fashion slogan |
| Architecture decision vs governance approval | Structure ≠ authority (ENT-02) |
| ENT-01 architecture vs ENT-06 integration/platforms | Capability/ops model ≠ interface/control-architecture depth |
| ENT-01 vs PROD/AGT/RET implementation | Enterprise structure ≠ runtime/retrieval/agent internals |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Centralized operating model | Consistency, reuse, shared expertise | Bottlenecks; weak domain fit |
| Federated operating model | Local speed/autonomy | Fragmentation; duplicated platforms; uneven quality |
| Hybrid | Balance shared platform + domain ownership | Ambiguous seams if boundaries unclear |
| Heavy standardization | Reuse, lower variance | Coupling; blocked local optimization |
| Max domain autonomy | Fit and speed | Incompatible stacks; unclear enterprise capability |

## Common Failure Modes

- Building “an AI app” without defining the capability boundary
- Declaring one enterprise platform for all units without operating-model conditions
- Shared capability with no ownership edge → coupling and blame gaps
- Architecture choice without explicit trade-offs/consequences
- Treating “centralized” as always better for large enterprises

## Interview Traps

- Equating architecture with governance/approvals
- TOGAF/vendor frameworks as substitute for ENT-01 reasoning
- Collapsing capability architecture into Kubernetes/microservices tutorials
- Absorbing ENT-06 Control Architecture or ENT-07 provider strategy into ENT-01 answers

## High-Value Interview Questions

1. Capability vs application—why does the boundary matter?
2. When is hybrid preferable to pure centralized or federated?
3. How do you defend an architecture decision without “best practice” slogans?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Capabilities / boundaries | [`docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md`](../../../docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md) | Compressed |
| Operating models | [`docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/02-Centralized-Federated-and-Hybrid-AI-Operating-Models.md`](../../../docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/02-Centralized-Federated-and-Hybrid-AI-Operating-Models.md) | Compressed |
| Principles / decisions | [`docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/03-Enterprise-AI-Architecture-Principles-Boundaries-and-Decisions.md`](../../../docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/03-Enterprise-AI-Architecture-Principles-Boundaries-and-Decisions.md) | Compressed |
| Scope | [`docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/Readme.md`](../../../docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/Readme.md) | Boundaries |

## Notes

- Governance → ENT-02. Risk/oversight → ENT-03. Security/privacy → ENT-04. Data gov → ENT-05. Integration / Enterprise AI Control Architecture → ENT-06. Providers → ENT-07. Economics → ENT-08. Criticality → ENT-09.
