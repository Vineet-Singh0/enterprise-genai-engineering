---
artifact_type: project-story
mode: narrate
ps_id: PS-07
title: Enterprise AI Capability Decision Package
source_lab: LAB-13
related_system_design: [SD-06]
domains: [ENT, LLM, RET, AGT, PROD]
canonical_lessons:
  primary: [ENT-01.01, ENT-01.02, ENT-02.01, ENT-06.01, ENT-06.02, ENT-09.01]
  supporting: [ENT-03.01, ENT-04.01, ENT-08.01]
  reference_only: [PROD-12.01, ENT-07.01]
concepts_applied:
  - Capability boundaries and operating model choice
  - Governance and decision rights under conflict
  - Criticality and dependency honesty
difficulty: advanced
estimated_time: 8-12 min
interview_format: behavioral-technical
honesty_ceiling: design-only
---

# PS-07 — Enterprise AI Capability Decision Package

> **Mode:** narrate · ~8–12 min  
> **Source:** [LAB-13](../../labs/ENT/enterprise-ai-architecture-design/)  
> **Honesty:** **design-only** decision package — no claim you deployed the enterprise platform

## Pitch (30 seconds)

I produced an enterprise AI capability decision package under conflicting constraints — clear boundaries, operating-model choice, governance hooks, and criticality/dependency risks — optimized for justified trade-offs, not a pretty diagram.

## Situation

- Leadership wants “an AI platform”; business units want speed; risk wants control.
- Constraint: cannot boil the ocean; must pick what is central vs federated and what is explicitly out of scope.

## Scope You Own

- Architecture decision narrative: capability boundaries, control plane vs build, governance touchpoints, criticality
- **Not** owning: implementing RAG/agent/serving labs (those are inputs/reality checks)

## Approach

```text
Business capability → constraints (risk, data, vendors, cost)
  → boundary choices → operating model (central/federated/hybrid)
  → control mechanisms → criticality & degraded modes
  → open questions / non-goals
```

## Decisions and Trade-offs

| Decision | Chose | Rejected | Why |
|---|---|---|---|
| Artifact | Decision package | Diagram-only | Interview rewards rationale |
| Scope | Bounded capability | “AI for everything” | Controllable blast radius |
| Operating model | Explicit hybrid/central/federated pick | Vague “platform” | Accountability |
| Risk | Criticality named | Ignore concentration | Continuity planning |

## What Broke / How You Diagnosed

| Symptom | Root cause | Fix / mitigation | Signal |
|---|---|---|---|
| First draft “platform” rejected | Diagram without decision rights | Rewrite as decision package (options + non-goals) | Reviewer: “who decides?” |
| Stakeholders talk past each other | No shared capability boundaries | Bound v1 capability; list conflicts explicitly | Conflicting requirements list |
| Shadow IT AI apps | Over-centralization friction | Federated build + central controls | Bypass inventory |
| Single-vendor panic | Concentration ignored | Dual-run / exit criteria in package | Dependency / criticality map |

## Evidence (honest)

- Written decision sections from LAB-13-style package (options, trade-offs, non-goals)
- Explicit assumptions and open questions
- **Do not claim:** board approval, production rollout, or org transformation outcomes

## Production Hardening (if asked “what next?”)

1. Map to concrete builds: RAG (PS-01), agents (PS-03/04), serving (PS-06)  
2. Control plane services: gateway, eval gates, identity  
3. Criticality playbooks and vendor exit drills (ENT-09)

## Interview Follow-ups

1. What did you explicitly refuse to put in v1 scope?
2. How do you choose central vs federated for model access?
3. Where do product teams still move fast?
4. How do you handle a business unit that bypasses the platform?
5. What is your degraded mode if the primary model vendor dies?
6. How is this different from a system-design whiteboard (SD-06)?
7. What evidence would turn this design package into a go decision?

## Canonical Lessons

| Concept | Canonical Lesson | How this story uses it |
|---|---|---|
| Capability boundaries | [`ENT-01.01`](../../../docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md) | primary |
| Operating models | [`ENT-01.02`](../../../docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/02-Centralized-Federated-and-Hybrid-AI-Operating-Models.md) | primary |
| Decision rights | [`ENT-02.01`](../../../docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/01-AI-Governance-Accountability-and-Decision-Rights.md) | primary |
| Integration patterns | [`ENT-06.01`](../../../docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/01-Enterprise-AI-Integration-Patterns-and-System-Boundaries.md) | primary |
| Control plane | [`ENT-06.02`](../../../docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/02-AI-Platforms-Shared-Services-Gateways-and-Control-Planes.md) | primary |
| Criticality | [`ENT-09.01`](../../../docs/07-ENT/ENT-09-AI-Criticality-Resilience-and-Dependency-Governance/01-AI-Criticality-Dependency-Mapping-and-Concentration-Risk.md) | primary |

## Related Artifacts

- Lab: [LAB-13](../../labs/ENT/enterprise-ai-architecture-design/)
- SD: [SD-06](../../system-design/SD-06-enterprise-ai-capability-control-architecture/)
- Delivery stories: PS-01 / PS-03 / PS-06 as referenced capabilities

## Notes / Non-goals

- Not a consulting slide deck factory · Ceiling: **design-only**
