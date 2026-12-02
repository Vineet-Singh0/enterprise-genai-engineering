---
artifact_type: system-design
mode: design
sd_id: SD-06
title: Enterprise AI Capability and Control Architecture
domains: [ENT, PROD, AGT]
canonical_lessons:
  primary: [ENT-01.01, ENT-01.02, ENT-06.01, ENT-06.02, ENT-02.01]
  supporting: [ENT-03.01, ENT-04.01, ENT-09.01, PROD-12.01, AGT-12.01]
  reference_only: [ENT-07.01, ENT-08.01, PROD-03.01]
concepts_applied:
  - Capability architecture and operating model
  - Platform vs gateway vs control architecture
  - Governance risk security and resilience constraints
difficulty: advanced
estimated_time: 45-60 min
related_labs: [LAB-13]
interview_format: timed
---

# SD-06 — Enterprise AI Capability and Control Architecture

> **Mode:** design · Timed interview pack (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`  
> Architecture judgment pack — not a Kubernetes control-plane tutorial

## Problem / Users

A large enterprise has AI features sprouting in every BU: chatbots, RAG search, agents, vendor copilots. Problems:

- inconsistent authz and audit
- duplicate platforms
- unclear ownership when something fails
- gateway team claims “we are the AI platform”

Design the **enterprise capability + control architecture**: what is centralized, what stays domain-owned, and how identity/policy/routing/governance hooks work.

## Requirements

### Functional

- Define AI capabilities (assist, retrieve, act, evaluate) with clear boundaries.
- Choose operating model: centralized / federated / hybrid—with decision rights.
- Specify **platform services** vs **AI gateway** vs **Enterprise AI Control Architecture**.
- Propagate identity/security context across hops without blindly trusting it.
- Provide governance hooks: registration, usage controls, policy enforcement points.
- Map dependencies and concentration risk for critical capabilities.

### Non-functional

- Change without silent semantic breakage (version + compatibility expectations).
- Auditability of who used which capability under which policy.
- Resilience: correlated provider failure considered (criticality).
- Time-to-enable for domains without forcing every team to rebuild IAM.

## Constraints and Assumptions

```text
Gateway ≠ Platform ≠ Control Architecture
Architecture coherence (AGT-12) ≠ Production readiness (PROD-12) ≠ Enterprise fit (ENT)
Risk ≠ Criticality
Control Architecture ≠ Kubernetes/infrastructure control plane
```

**Assumptions:** SSO and enterprise policy engines exist; multiple model providers possible; some agents will call tools that mutate systems of record.

## Architecture

```text
Domains / products
  → consume shared capabilities via interfaces
        ↓
AI Platform (shared services: eval, prompt registry, retrieval platform, model access…)
  → AI Gateway (integration/control boundary: authn context, routing, rate limits, logging hooks)
        ↓
Enterprise AI Control Architecture
  coordinates: identity context · policy integration · routing policy
               governance hooks · usage controls · capability registration
        ↓
Providers / runtimes / data systems
```

**Principle:** centralize what creates enterprise-wide value; keep domain ownership where local context and accountability matter.

## Data / Retrieval

Shared retrieval platforms must enforce **data authority** and ACL propagation; information governance details → ENT-05 (don’t re-teach here). Interface contracts must cover semantic change, not only JSON schema.

## Model / LLM Layer

- Model access is a controlled capability (routing, allowlists, residency).
- Provider strategy depth → ENT-07 reference; selection methodology → LLM-10 reference.

## Tools / Orchestration

- Agents are consumers of enterprise capabilities; tool authz must compose with enterprise identity.
- Agent design review (AGT-12) answers “is the agent architecture appropriate?”—not “is the enterprise ready?”

## Evaluation

- Architecture review checklist: ownership, interfaces, failure paths, audit, concentration.
- Evidence for readiness remains PROD-12; evidence for risk treatment remains ENT-03.
- No single “correct” org chart—defend trade-offs.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Gateway equated to platform | Design review language | Split responsibilities |
| Identity lost across hops | Authz incidents | Propagate + verify context |
| Platform bottleneck | Delivery latency | Federate domain-owned pieces |
| Shadow AI (bypass controls) | Discovery / spend anomalies | Registration + network controls |
| Correlated provider outage | Dependency map | Criticality tier + fallback policy |

## Security

- Policy enforcement points vs authorization semantics (ENT-04).
- Least privilege for shared services; no ambient admin for all domains.

## Cost / Latency

- Platform taxation vs duplication cost—make the trade explicit (ENT-08 reference).
- Central gateway latency budgets published to consumers.

## Scaling

- Control plane scaling is organizational as much as technical: registration throughput, policy change management, support model.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Central platform | Consistency, reuse | Bottleneck, local misfit | Strong shared needs |
| Fully federated | Speed | Inconsistent controls | High domain variance + weak center |
| Hybrid | Balance | Boundary disputes | Most enterprises |
| Heavy gateway mediation | Uniform enforcement | Choke point | High compliance |
| Thin gateway | Autonomy | Uneven enforcement | Low risk apps |

## Interview Discussion Points

1. Define platform vs gateway vs Control Architecture in one minute.
2. What do you centralize vs leave to domains—and why?
3. How can an interface break without a schema change?
4. How do AGT-12, PROD-12, and ENT concerns differ for the same agent launch?
5. How do risk and criticality differ when a vendor is concentrated?
6. What happens when a domain bypasses the platform?
7. What evidence would you require before calling the architecture “good enough”?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Capabilities / boundaries | [`ENT-01.01`](../../../docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md) | primary |
| Operating models | [`ENT-01.02`](../../../docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/02-Centralized-Federated-and-Hybrid-AI-Operating-Models.md) | primary |
| Integration patterns | [`ENT-06.01`](../../../docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/01-Enterprise-AI-Integration-Patterns-and-System-Boundaries.md) | primary |
| Platforms / gateways / control | [`ENT-06.02`](../../../docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/02-AI-Platforms-Shared-Services-Gateways-and-Control-Planes.md) | primary |
| Governance / decision rights | [`ENT-02.01`](../../../docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/01-AI-Governance-Accountability-and-Decision-Rights.md) | primary |
| Risk / authz / criticality / readiness / agent review | ENT-03.01, ENT-04.01, ENT-09.01, PROD-12.01, AGT-12.01 | supporting |
| Provider / FinOps / serving | ENT-07.01, ENT-08.01, PROD-03.01 | reference_only |

## Notes / Non-goals

- Not a cloud landing-zone guide. Not re-teaching PROD serving or AGT runtime internals.
- Related lab: [LAB-13](../../labs/ENT/enterprise-ai-architecture-design/) (design rubric / ADR practice).
