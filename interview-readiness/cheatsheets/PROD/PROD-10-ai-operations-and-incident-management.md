---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - PROD-10.01
  - PROD-10.02
  - PROD-10.03
  - PROD-10.README
concepts_recalled:
  - Operational ownership and on-call readiness
  - Incident detection, diagnosis, mitigation, recovery
  - Runbooks, postmortems, operational learning
---

# Cheatsheet — PROD-10 AI Operations & Incident Management

> **Mode:** compress · Does **not** own concepts · Canonical teaching stays in `docs/06-PROD/PROD-10-...`  
> Vendor-neutral: paging/incident tools are examples, not the curriculum.

## Chapter

`PROD-10` — AI Operations and Incident Management (AI-specific, not a general SRE course)

## Core Definition

- **Operations:** owning a running AI service—context, dependencies, alerts, escalation, change awareness.
- **Incident management:** detect → triage → diagnose → mitigate → recover/verify → learn.
- **Operational learning:** runbooks, postmortems, and corrective/preventive actions that improve the system.

## Mental Model

```text
Prepare → detect → triage (impact/urgency) → diagnose (hypotheses, change correlation)
  → mitigate/contain → restore → verify user-visible recovery
  → postmortem → corrective actions → operational improvement
```

## Key Distinctions

| Distinction | Remember |
|---|---|
| Alert vs incident | Signal vs confirmed user/business impact |
| Diagnosis vs mitigation | Restore service first; root cause can follow |
| Recovery vs “metrics green” | Verify user-visible resolution |
| PROD-06 vs PROD-10 | What the system does on failure vs how operators respond |
| PROD-05 vs PROD-10 | Producing evidence vs using it in an incident |
| PROD-04 vs PROD-10 | Rollback engineering vs incident decision to roll back |
| Runbook vs documentation | Runbooks encode decisions, not only commands |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Sensitive alerting | Early detection | Alert fatigue |
| Fast mitigation (rollback/disable) | Shorter impact | Loses forensic evidence |
| Automated runbooks | Speed | Wrong automation at scale |
| Blameless postmortems | Honest learning | Needs follow-through discipline |
| DR investment (RTO/RPO) | Continuity | Cost; untested plans |

## Common Failure Modes

- No owner for an alert or dependency (provider, model version)
- Infra healthy but AI behavior degraded, missed by detection
- Changes not correlated to onset (prompt/model/config)
- Postmortem actions never completed or never effective
- Failover/restore never rehearsed

## Interview Traps

- Debugging root cause before containing impact
- Listing tools rather than a response flow
- Re-teaching retries/timeouts as “ops”

## High-Value Interview Questions

1. Walk through the first 15 minutes of an AI quality incident.
2. How do you diagnose a provider-side degradation?
3. What makes a runbook or postmortem effective?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Operations & on-call readiness | [`docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/01-AI-Production-Operations-and-On-Call-Readiness.md`](../../../docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/01-AI-Production-Operations-and-On-Call-Readiness.md) | Compressed |
| Incident detection → recovery, DR | [`docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/02-AI-Incident-Detection-Diagnosis-Recovery-and-Disaster-Readiness.md`](../../../docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/02-AI-Incident-Detection-Diagnosis-Recovery-and-Disaster-Readiness.md) | Compressed |
| Runbooks, postmortems, learning | [`docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/03-Runbooks-Postmortems-and-Operational-Learning.md`](../../../docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/03-Runbooks-Postmortems-and-Operational-Learning.md) | Compressed |
| Chapter boundaries | [`docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/Readme.md`](../../../docs/06-PROD/PROD-10-AI-Operations-and-Incident-Management/Readme.md) | Boundary map |

## Notes / Nuance Pointers

- Reliability mechanisms → PROD-06; telemetry design → PROD-05; agent recovery → AGT-11; quality evaluation → PROD-11; readiness review → PROD-12.
