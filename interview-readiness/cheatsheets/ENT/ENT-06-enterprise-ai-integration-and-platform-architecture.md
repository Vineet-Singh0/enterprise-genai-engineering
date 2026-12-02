---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENT-06.01
  - ENT-06.02
  - ENT-06.03
  - ENT-06.README
concepts_recalled:
  - Enterprise AI integration patterns and system boundaries
  - AI platforms, shared services, gateways and Enterprise AI Control Architecture
  - Interoperability, identity-context propagation and enterprise interfaces
---

# Cheatsheet — ENT-06 Enterprise AI Integration & Platform Architecture

> **Mode:** compress · Does **not** own capability architecture principles (ENT-01), authorization governance (ENT-04), provider strategy (ENT-07), detailed FinOps (ENT-08), or runtime/infrastructure engineering (PROD)

## Chapter

`ENT-06` — Enterprise AI Integration and Platform Architecture

## Core Definitions

- **Integration:** connectivity plus boundary, ownership, dependency, interaction, change and failure—not just wiring.
- **Integration patterns:** synchronous request/response, asynchronous, event-driven; **embedded** (inside an application) vs **shared** (reusable capability) AI.
- **Enterprise AI platform:** reusable enterprise capabilities provided centrally. **AI gateway:** an integration/control boundary within the platform—not the whole platform.
- **Enterprise AI Control Architecture:** enterprise-level coordination of **identity context, policy integration, routing, governance hooks, usage controls, capability registration and shared AI capabilities** across AI systems.
  - **It is not a Kubernetes/infrastructure control plane.** It coordinates AI capabilities; infrastructure planes manage workloads and state.
- **Interoperability:** shared meaning and compatible expectations, not mere connectivity.
- **Identity/security-context propagation:** intentionally carrying who is acting and under what context across boundaries; propagated context is not automatically trusted.

## Mental Model

```text
BOUNDARY  where does the AI capability sit, who owns it, what couples to it?
PLATFORM  what is centralized (shared value) vs domain-owned (local autonomy)?
CONTROL   identity · policy · routing · governance · usage · registration
INTEROP   interface contract + semantics + context + trust + lifecycle compatibility
```

**Principle:** centralize what creates enterprise-wide value; keep domain ownership where local context matters.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Connectivity vs interoperability | Reachable ≠ understood |
| Gateway vs platform vs Control Architecture | Boundary ≠ capability set ≠ coordination model |
| Control Architecture vs infrastructure control plane | AI capability coordination ≠ infrastructure state |
| Routing architecture (ENT-06) vs provider strategy (ENT-07) | Mechanism ≠ which vendor is strategic |
| Policy enforcement integration (ENT-06) vs authorization governance (ENT-04) | Where enforced ≠ what is allowed |
| Original vs immediate caller identity | Context may differ across hops |
| Schema compatibility vs semantic/behavioral compatibility | AI behavior can change without schema change |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Shared AI services | Reuse, consistent governance hooks | Coupling, blast radius, platform bottleneck |
| Embedded AI | Local fit and speed | Duplication, inconsistent controls |
| Synchronous | Simple, immediate | Tight coupling, cascading failures |
| Asynchronous / event-driven | Decoupling, resilience | Complexity, delayed visibility |
| Centralized gateway control | Uniform enforcement | Single choke point, domain friction |
| Federated/distributed control | Autonomy | Uneven enforcement, harder visibility |

## Common Failure Modes

- Platform centralizes everything and becomes a bottleneck
- Gateway equated with “the platform” or “control plane”
- Identity lost or silently escalated across hops (service identity replaces user context)
- Interface versioned but semantics changed—downstream breaks quietly
- Shared capability changed without compatibility strategy
- Routing hard-coded per application, bypassing governance hooks

## Interview Traps

- “Control architecture = our Kubernetes control plane.”
- “An API gateway is our AI platform.”
- Pulling in OAuth/REST/message-broker tutorials
- Choosing providers inside ENT-06 (that is ENT-07)
- Treating protocol choice as interoperability

## High-Value Interview Questions

1. What belongs in the platform vs the domain, and why?
2. Define Enterprise AI Control Architecture and say what it is not.
3. How can an interface break without a schema change?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Integration patterns / boundaries | [`docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/01-Enterprise-AI-Integration-Patterns-and-System-Boundaries.md`](../../../docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/01-Enterprise-AI-Integration-Patterns-and-System-Boundaries.md) | Compressed |
| Platforms / gateways / Control Architecture | [`docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/02-AI-Platforms-Shared-Services-Gateways-and-Control-Planes.md`](../../../docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/02-AI-Platforms-Shared-Services-Gateways-and-Control-Planes.md) | Compressed |
| Interoperability / context propagation | [`docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/03-AI-Interoperability-Identity-Propagation-and-Enterprise-Interfaces.md`](../../../docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/03-AI-Interoperability-Identity-Propagation-and-Enterprise-Interfaces.md) | Compressed |
| Scope | [`docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/Readme.md`](../../../docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/Readme.md) | Boundaries |

## Notes

- Capability architecture → ENT-01. Governance → ENT-02. Risk → ENT-03. Authorization semantics → ENT-04. Information governance → ENT-05. Provider strategy → ENT-07. Economics → ENT-08. Resilience → ENT-09. Serving/runtime → PROD; agent runtime → AGT.
