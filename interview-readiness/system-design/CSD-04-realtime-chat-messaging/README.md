---
artifact_type: system-design
mode: design
sd_id: CSD-04
track: classic
title: Real-time Chat Messaging
domains: [ENG, PROD]
canonical_lessons:
  primary: [ENG-06.01, ENG-06.04, ENG-10.07, ENG-07.01, PROD-06.01]
  supporting: [ENG-10.01, ENG-10.03, PROD-06.02, PROD-05.01]
  reference_only: [ENG-06.05, PROD-07.01]
concepts_applied:
  - Persistent connections and presence
  - Ordering and delivery semantics
  - Offline store-and-forward
difficulty: advanced
estimated_time: 45-60 min
related_labs: []
interview_format: timed
research_basis: WhatsApp/Slack/chat — SWE Helper, SystemRound, SysDesignPrep
---

# CSD-04 — Real-time Chat Messaging

> **Mode:** design · Classic track · Timed interview (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`

## Problem / Users

Design 1:1 and group messaging with near-real-time delivery, presence, and offline catch-up. Devices are frequently offline; messages must not vanish.

## Requirements

### Functional

- Send/receive messages in a chat; group fan-out.
- Delivery states: sent / delivered / read (define precisely).
- Presence: online/offline/typing (best-effort OK if stated).
- Multi-device sync for the same user.

### Non-functional

- Low send-to-receive latency when both online.
- At-least-once delivery with idempotent clients (or exactly-once *effect*).
- Ordering: per-chat total order is a common expectation — defend how.

## Constraints and Assumptions

```text
WebSocket/long-lived connections at edge gateways
Offline → durable inbox / message store
Group chat ≠ naive N times 1:1 without care
E2E encryption is optional depth — mention boundary, don’t derail unless asked
```

## Architecture

```text
Clients ↔ Connection gateways (sticky sessions / conn registry)
        ↔ Chat service
             → Message store (append per chat)
             → Fan-out to online connections
             → Inbox for offline devices
Presence service (ephemeral heartbeats)
Push notification fallback (CSD-05) when offline too long
```

## Data / Retrieval

- `messages(chat_id, seq, sender, payload_ref, ts)`
- `chat_members`, device session registry
- Sequence numbers or Lamport/hybrid clocks — pick one and state gaps.

## Model / LLM Layer

N/A.

## Tools / Orchestration

Async fan-out / push via queues when needed.

## Evaluation

- Ordering tests under concurrency.
- Offline → online catch-up correctness.
- Gateway drain / reconnect storms.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Split brain presence | Flapping metrics | Longer heartbeat grace |
| Duplicate delivery | Client dedupe ids | Idempotent apply |
| Hot group | Fan-out lag | Shard; hierarchical fan-out |
| Gateway crash | Conn drops | Reconnect + resume cursor |

## Security

- Authn on connect; authz membership checks.
- HTTPS/WSS; optional E2E as explicit add-on.
- Abuse: rate limit sends (CSD-02).

## Cost / Latency

- Persistent connections are memory-heavy — capacity by concurrent sockets.
- Media/attachments via object storage + CDN, not in message path.

## Scaling

- Breaks first: gateway connections, then hot groups.
- Levers: conn sharding, regional gateways, async offline push.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Sticky gateway + local fan-out | Simple online path | Rebalance pain on drain | Small/medium scale |
| Conn registry + pub/sub | Gateway-agnostic delivery | Extra hop / registry HA | Multi-gateway fleets |
| Per-chat total order | Simple UX | Throughput limits | Most chat apps |
| Causal/partial order | Scale | Harder UX | Huge rooms |
| Store-and-forward | Offline OK | Storage cost | Mobile chat |
| E2E encryption | Privacy | Search/server features limited | Security-first |

**Group write-amplification:** a 10k-member send is not “1:1 × N” on the online path — prefer membership-aware fan-out (or hierarchical fan-out) and offline inbox batching rather than N synchronous pushes.

## Interview Discussion Points

1. How is per-chat ordering enforced?
2. What happens when the recipient has three devices offline?
3. How do you fan-out a 10k-member group message?
4. Presence accuracy vs cost — where do you compromise?
5. At-least-once vs exactly-once — what do clients need?
6. How is this different from notification push (CSD-05)?
7. What would you cut in 45 minutes vs a staff-level deep dive?

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Networking basics | [`ENG-06.01`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/01-Networking-Basics.md) | primary — connection model |
| HTTP fundamentals | [`ENG-06.04`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/04-HTTP-Fundamentals.md) | primary — request/upgrade intuition |
| Task coordination | [`ENG-10.07`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/07-Communication-and-Coordination-Between-Tasks.md) | primary — fan-out / delivery |
| Relational storage | [`ENG-07.01`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/01-Relational-Databases.md) | primary — message/inbox store |
| Reliability / SLOs | [`PROD-06.01`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md) | primary — delivery SLOs (general) |
| Concurrency / isolation / HTTPS / capacity | ENG-10.01, ENG-10.03, PROD-06.02, ENG-06.05, PROD-07.01 | supporting / reference_only |

## Notes / Non-goals

- Not a full Discord voice design. Not Signal protocol textbook.
- GenAI assistants sending chat messages should reuse these delivery semantics, not invent new ones.
- Building-block neighbors: [CSD-02](../CSD-02-distributed-rate-limiter/) (send abuse limits), [CSD-05](../CSD-05-notification-system/) (offline push), [CSD-08](../CSD-08-async-job-queue-workers/) (async fan-out).
