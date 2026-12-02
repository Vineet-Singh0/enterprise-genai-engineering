---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENT-04.01
  - ENT-04.02
  - ENT-04.03
  - ENT-04.README
concepts_recalled:
  - AI security, privacy and access governance
  - Identity, authorization and AI access boundaries
  - Security and privacy controls and governance integration
---

# Cheatsheet — ENT-04 Enterprise AI Security, Privacy & Access Governance

> **Mode:** compress · Does **not** own risk methodology (ENT-03), data governance (ENT-05), context-propagation architecture (ENT-06), or production security implementation (PROD)

## Chapter

`ENT-04` — Enterprise AI Security, Privacy and Access Governance

## Core Definition

- **Identity / principal:** who or what participates in an access decision (user, service, AI app, agent).
- **Authentication:** how a claimed identity is verified. **Authorization:** what the principal may do to which resource, under which conditions. **Enforcement:** where the decision is actually constrained.
- **Security:** protecting systems, information, capabilities and interactions. **Privacy:** appropriate processing of information about people (purpose, minimization, sharing, retention).
- **Least privilege:** minimum scope, action, duration and context. **Separation of duties:** no single principal controls conflicting steps.
- **Control:** preventive / detective / corrective mechanism tied to an objective, owner and evidence.
- **Compensating control:** alternative mitigation when a required control cannot be met—time-bound, evidenced.

## Mental Model

```text
WHAT governed?   security + privacy + access across AI boundaries
WHO may?         principal → action → resource → conditions → enforce
HOW governed?    objective → control → owner → evidence → review → reassess
```

AI boundary chain: `User → AI app/agent → enterprise capability → data/tool/service` — authorize at **each** meaningful boundary.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Authentication vs authorization | Identity proven ≠ permitted |
| User's access vs AI component's access | User rights do not automatically extend to every component or downstream system |
| Security vs privacy | Protection ≠ appropriate use of personal information |
| Policy vs enforcement | Intended rule ≠ constrained behavior |
| Control exists vs control effective | Coverage, bypass resistance, evidence, monitoring |
| Shared platform vs application controls | Inherited ≠ absolved |
| ENT-04 authorization governance vs ENT-06 propagation | Semantics/governance ≠ transport of context |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Broad AI service access | Fast delivery | Over-privilege, confused-deputy exposure |
| Strict least privilege / short-lived access | Smaller blast radius | Friction, access-management load |
| Central shared controls | Consistency, reuse | Blind trust in inherited controls |
| Exceptions with compensating controls | Delivery continues | Permanent “temporary” exceptions |
| Rich logging/telemetry | Evidence, detection | New privacy and exposure surface |

## Common Failure Modes

- AI app uses a broad service identity so user entitlements are bypassed
- Authorization checked only at the front door, not at data/tool boundaries
- Access granted, never reviewed or revoked
- Provider, logs, prompts or outputs ignored as exposure surfaces
- Controls inherited from the platform but owner and evidence undefined
- Control gaps not reassessed after material change

## Interview Traps

- “The model is secure, so the system is.”
- “Authenticated users are authorized for whatever the AI can reach.”
- Reciting IAM products or cryptography instead of governance boundaries
- Re-teaching ENT-03 risk scoring or ENT-05 data classification
- Treating privacy as only a legal checkbox

## High-Value Interview Questions

1. Why is authorization per boundary needed in AI systems?
2. How do you prove a security/privacy control is effective, not just present?
3. When is an exception with compensating controls defensible?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Security / privacy / access governance | [`docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/01-AI-Security-Privacy-and-Access-Governance.md`](../../../docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/01-AI-Security-Privacy-and-Access-Governance.md) | Compressed |
| Identity / authorization / boundaries | [`docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/02-Identity-Authorization-and-AI-Access-Boundaries.md`](../../../docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/02-Identity-Authorization-and-AI-Access-Boundaries.md) | Compressed |
| Controls / governance integration | [`docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/03-AI-Security-Privacy-Controls-and-Governance-Integration.md`](../../../docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/03-AI-Security-Privacy-Controls-and-Governance-Integration.md) | Compressed |
| Scope | [`docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/Readme.md`](../../../docs/07-ENT/ENT-04-Enterprise-AI-Security-Privacy-and-Access-Governance/Readme.md) | Boundaries |

## Notes

- Risk/assurance → ENT-03. Data governance → ENT-05. Identity-context propagation / Control Architecture → ENT-06. Providers → ENT-07. Tool execution / agent safety → AGT-03 / AGT-11. Production security implementation → PROD-09.
