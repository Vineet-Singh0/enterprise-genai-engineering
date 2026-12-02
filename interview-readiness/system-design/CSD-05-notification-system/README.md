---
artifact_type: system-design
mode: design
sd_id: CSD-05
track: classic
title: Multi-channel Notification System
domains: [ENG, PROD]
canonical_lessons:
  primary: [ENG-10.07, PROD-03.02, PROD-06.02, PROD-06.01, ENG-06.04]
  supporting: [ENG-07.01, PROD-07.01, PROD-05.01, ENG-10.01]
  reference_only: [ENG-03.01, ENT-04.01]
concepts_applied:
  - Multi-channel fan-out
  - Dedupe prioritization quiet hours
  - Provider isolation and retry budgets
difficulty: intermediate
estimated_time: 45-60 min
related_labs: []
interview_format: timed
research_basis: Notification system — common list item (SWE Helper / SysDesignPrep families)
---

# CSD-05 — Multi-channel Notification System

> **Mode:** design · Classic track · Timed interview (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`

## Problem / Users

Product events (mentions, shipments, security alerts) must reach users via push, email, and SMS according to preferences—without spamming or coupling producers to every vendor SDK.

## Requirements

### Functional

- Ingest notification events from many producers.
- Resolve user preferences, quiet hours, and channel eligibility.
- Deliver via channel adapters; track delivery state.
- Dedupe identical intents; support priority (security > marketing).

### Non-functional

- High fan-out throughput; producer API stays fast (async).
- Isolate provider outages (SMS down ≠ email down).
- Auditable for compliance-sensitive alerts.

## Constraints and Assumptions

```text
Producer should not block on vendor latency
At-least-once pipeline → idempotent sends / dedupe keys
Preferences are source of truth for non-critical notifications
Critical security alerts may bypass marketing opt-outs (policy — state it)
```

## Architecture

```text
Producers → Notification API → Event log / queue
  → Orchestrator (preferences, dedupe, priority)
  → Channel queues (push | email | SMS)
  → Adapters → Providers
  → Delivery status store + webhooks
```

## Data / Retrieval

- `notification_events`, `delivery_attempts`, `user_preferences`
- Dedupe keys: `{user, template, entity_id, window}`

## Model / LLM Layer

N/A (template rendering may be rules-based; LLM copy is out of scope).

## Tools / Orchestration

Worker pools per channel; DLQ for poison messages (CSD-08).

## Evaluation

- Preference correctness tests.
- Provider failure isolation tests.
- Load: burst events → queue lag SLOs.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Duplicate spam | User reports | Stronger dedupe |
| Provider outage | Adapter errors | Pause channel; retry budget |
| Quiet-hours violation | Audits | Enforce in orchestrator |
| Backlog explosion | Lag | Shed marketing; keep critical |

## Security

- PII minimization in payloads; template server-side.
- Authz for producers; ENT-04 for enterprise identity reference only.

## Cost / Latency

- SMS cost dominates — preference + rate limits essential.
- Async path protects producer latency.

## Scaling

- Breaks first: hot templates and provider rate limits.
- Levers: per-channel quotas, batching email, regional providers.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Sync send in request | Simple | Fragility | Tiny systems |
| Async multi-queue | Isolation | Complexity | Production default |
| Strict dedupe | Less spam | Missed intentional repeats | Marketing |
| Bypass prefs for security | Safety | Trust/policy risk | Explicit policy only |

## Interview Discussion Points

1. Why separate channel queues?
2. How do you dedupe without dropping legitimate repeats?
3. Critical vs marketing — how is policy encoded?
4. What is your retry budget before DLQ?
5. How is this different from chat delivery (CSD-04)?
6. How do you test provider outages?
7. Where would GenAI “summarize and notify” plug in without redesign?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Coordination / queues / retries / SLOs / HTTP | ENG-10.07, PROD-03.02, PROD-06.02, PROD-06.01, ENG-06.04 | primary |

## Notes / Non-goals

- Not a full ESP/CRM product. Not push-certificate ops deep dive.
