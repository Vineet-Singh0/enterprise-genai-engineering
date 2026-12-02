---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENT-02.01
  - ENT-02.02
  - ENT-02.03
  - ENT-02.README
concepts_recalled:
  - AI governance accountability and decision rights
  - Governance operating models and control mechanisms
  - Lifecycle governance and material change control
---

# Cheatsheet — ENT-02 Enterprise AI Governance, Accountability & Lifecycle Control

> **Mode:** compress · Does **not** own risk methodology (ENT-03), security/privacy gov (ENT-04), or architecture structure (ENT-01)

## Chapter

`ENT-02` — Enterprise AI Governance, Accountability and Lifecycle Control

## Core Definition

- **Accountability:** who answers for an outcome/obligation.
- **Responsibility:** who performs the work.
- **Decision rights:** who has authority to decide a specific question.
- **Governance operating model:** how governance is organized (centralized / federated / hybrid) and made operational.
- **Control mechanisms:** forums, approvals, escalations, exceptions, evidence, checkpoints—not policy posters alone.
- **Lifecycle governance:** governance accompanies design → eval → deploy → operate → change → retire.
- **Material change:** change that meaningfully alters risk, impact, behavior, authority, data exposure, ops characteristics, or governance obligations → reassessment (reapproval when required).

## Mental Model

```text
WHO?   accountability + decision rights
HOW?   governance operating model + mechanisms (approval/escalation/evidence)
WHEN?  lifecycle checkpoints + material change → reassess / possibly reapprove
```

**Architecture vs governance:** ENT-01 structures capabilities; ENT-02 assigns authority and keeps decisions controlled over time.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Accountability vs responsibility vs decision right | Doer ≠ answerer ≠ approver |
| Policy assignment vs operational governance | Named owners ≠ working controls |
| Architecture choice vs governance approval | What exists ≠ who may authorize |
| Reassessment vs reapproval | Evaluate impact ≠ always full re-sign |
| Routine change vs material change | Proportionality avoids bottleneck/drift |
| ENT-02 governance vs ENT-03 risk/assurance substance | Authority/process ≠ risk methodology |
| Governance vs ENT-04/05 security/data substance | Decision rights around those domains ≠ teaching them |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Centralized governance | Consistency, clear escalation | Slow; local bypass pressure |
| Federated governance | Speed near domains | Uneven standards; gaps |
| Hybrid governance | Shared mechanisms + local execution | Ambiguous control ownership if unclear |
| Strict material-change gates | Prevents governance drift | Delivery friction if everything is “material” |
| Broad delegated routine authority | Throughput | Drift if classification is weak |

## Common Failure Modes

- Many contributors, no clear decision right → accountability gap
- Governance as PDF policy without forums/evidence/escalation
- One-time launch approval; no change reassessment
- Provider/model/API “same contract” used to skip materiality review
- Purpose/autonomy/user-population shift ignored while model weights stay fixed
- Governance drift: live system diverges from approved assumptions

## Interview Traps

- “Governance = architecture with more meetings”
- Generic corporate compliance language without AI lifecycle materiality
- Absorbing ENT-03 risk frameworks or ENT-04 security controls into ENT-02 answers
- Claiming every model bump needs full reapproval

## High-Value Interview Questions

1. Accountability vs decision rights—give an AI example where they differ.
2. When is a non-model change still material?
3. How do you keep governance active without becoming a bottleneck?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Accountability / decision rights | [`docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/01-AI-Governance-Accountability-and-Decision-Rights.md`](../../../docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/01-AI-Governance-Accountability-and-Decision-Rights.md) | Compressed |
| Operating models / mechanisms | [`docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/02-Governance-Operating-Models-and-Control-Mechanisms.md`](../../../docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/02-Governance-Operating-Models-and-Control-Mechanisms.md) | Compressed |
| Lifecycle / material change | [`docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md`](../../../docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/03-AI-Lifecycle-Governance-and-Material-Change-Control.md) | Compressed |
| Scope | [`docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/Readme.md`](../../../docs/07-ENT/ENT-02-Enterprise-AI-Governance-Accountability-and-Lifecycle-Control/Readme.md) | Boundaries |

## Notes

- Capability architecture → ENT-01. Risk/oversight → ENT-03. Security/privacy → ENT-04. Data → ENT-05. Integration/control architecture → ENT-06. Providers → ENT-07. Portfolio → ENT-08. Criticality → ENT-09. Technical reliability → AGT-11/PROD-06.
