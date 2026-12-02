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
estimated_time: 60-90 min
related_labs: []
interview_format: timed
research_basis: WhatsApp/Slack/chat — SWE Helper, SystemRound, SysDesignPrep
---

# CSD-04 — Real-time Chat Messaging

> **Mode:** design · Classic track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** learn connections, ordering, and offline delivery — not “WebSocket + Kafka” as a slogan  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*

## Problem / Users

Users send 1:1 (and optionally small group) messages with low latency while online, and must receive missed messages after reconnect. Chat feels broken if accepted messages vanish, reorder wildly inside a conversation, or never catch up on a second device.

Presence (“online/typing”) improves UX but is best-effort compared to durable history. Media attachments are common but should ride an upload+URL path so the messaging hot path stays small. Interviewers use this prompt because it forces **connection tier design**, **per-conversation ordering**, and **offline store-and-forward** — not just “open a socket.”

## Clarify with the interviewer

Ask before drawing:

1. 1:1 only or groups? Max group size?
2. Delivery semantics expectation (at-least-once vs “exactly-once” illusion)?
3. History retention? Multi-device sync required?
4. Media attachments in scope on the message path or upload service?
5. End-to-end encryption required? (usually defer deep E2E)
6. Typing/presence in scope for v1?
7. Read receipts / delivery ACKs product-required?

**Assumptions:** 1:1 + small groups (≤50); at-least-once delivery + client idempotency; multi-device eventually consistent cursors; media via upload service + URL; E2E out of scope unless asked; presence/typing best-effort and first to shed; single-region v1 with a clear story for cross-region users as a follow-up (higher deliver RTT, still per-conv order).

## Requirements

### Functional

- Send message to conversation; recipients receive in near real time if online.
- Offline: store and deliver on reconnect / push wake.
- Message history pagination by conversation.
- ACK / read receipts optional (product) — separate from durable accept.
- Presence / typing optional and coalesced.
- Multi-device: deliver to all active sessions; each device tracks its cursor.

### Non-functional

| Concern | Target |
|---|---|
| Online deliver latency | Typically &lt; a few hundred ms regional after send accept (assumption) |
| Durability | Accepted messages not lost after ACK to sender |
| Ordering | Per-conversation ordering (not global across all chats) |
| Connection scale | Millions of concurrent sockets → dedicated gateway tier |
| Catch-up | Reconnect delivers missed seq without dropping accepted history |

## Capacity estimation

Use interview assumptions; show the method.

```text
Assume (state aloud):
  50M DAU; 10% concurrently connected → 5M sockets
  Gateway capacity assumption: 50k–200k conns/box (defend with RAM/fd budget)
    → at 100k/box → ~50 gateway boxes for 5M sockets (order-of-magnitude)

  Avg 20 messages/user/day → 50M × 20 = 1B msgs/day
    ≈ 1e9 / 86400 ≈ 11.6k msgs/s average
  Peaks 5–10× → plan ~50k–100k msgs/s class for hot hours

Fan-out:
  1:1 online → ~1–2 device delivers + sender ACK path
  Group size 50 → up to 50 device delivers / message (amplification)
  Cap group size in v1 to bound hot conversations

Storage:
  ~200B/msg metadata+body_ref × 1B msgs/day ≈ 200GB/day raw
  (+ indexes, replicas, multi-device inbox cursors)
  Retention 1 year → tens of TB — shard by conv_id early in the story

Push wake (offline):
  Fraction offline × msg rate → notification system load (point to CSD-05)
  Do not use push as the durability mechanism
```

**Interview move:** size **concurrent sockets** and **per-conversation fan-out**, not only average messages/day. Call out group amplification explicitly.

## API / Interface

```text
WS / long-poll:
  auth → subscribe conversations / device session
  client → server: SEND { client_msg_id, conv_id, body_ref, reply_to? }
  server → client: DELIVER { msg_id, conv_seq, conv_id, body_ref, ts, sender }
  client → server: ACK { msg_id }            // delivery ACK optional
  client → server: TYPING { conv_id }        // best-effort, coalesced

HTTP:
  GET  /conversations/{id}/messages?cursor=&limit=
  POST /media/upload → { url }               // separate path
  PUT  /devices/{id}/push-token              // for offline wake
```

Keep the websocket frame small; large media never rides the chat frame body.

## Constraints and Assumptions

**Hard**

- No silent drop after send-accept — if you cannot durable-write, error the sender.
- Per-conversation order defended under concurrent senders (define the authority).
- Authz: only members send/read history.

**Soft**

- Presence best-effort; global message order across conversations not required.
- Exactly-once across devices is not promised — idempotent clients.
- Groups capped (e.g. ≤50) in v1 to avoid chat-room broadcast redesign.

## Architecture

```text
Clients ⇄ Connection gateways (sticky sockets, sharded)
              │
              ▼
         Chat service (send path)
              ├─ authz membership
              ├─ dedupe (sender, client_msg_id)
              ├─ assign msg_id + conv_seq (per-conv authority)
              ├─ persist message
              ├─ lookup sessions → pub/sub to recipient gateways
              └─ if offline → durable inbox + push wake (CSD-05 patterns)

Session directory: user/device → gateway_id (+ TTL)
Message store partitioned by conv_id
Device inbox / cursor per device
```

**Trust boundaries:** connect authn at gateway; membership authz on send/history; session directory is internal; push tokens treated as sensitive; admin tools separate from user sockets.

**State:** message store is source of truth for history; session directory is soft state with TTL; device cursors track catch-up; presence is ephemeral and lossy by design.

## Hot path

**Online send (1:1):**

1. Client sends over WS with `client_msg_id` (idempotency key) and `conv_id`.
2. Gateway authenticates session; rate-limits send (CSD-02); forwards to chat service.
3. Chat service checks membership; dedupes on `(sender_id, client_msg_id)`.
4. Assigns `msg_id` + monotonic `conv_seq` via per-conversation sequence authority.
5. **Persist** message to store (durability barrier before promising the sender).
6. Lookup recipient device sessions in directory → publish deliver frames to those gateways.
7. Gateways push `DELIVER` frames on live sockets.
8. If no live session for a device → record pending in inbox / rely on cursor catch-up; trigger push notification wake.
9. ACK sender with server `msg_id` + `conv_seq` (client can reconcile optimistic UI).
10. Emit metrics (accept latency, deliver latency, offline fraction). Never block accept on presence fan-out.

**Reconnect / catch-up:**

1. Client reconnects; authenticates device.
2. Registers session in directory (gateway_id, TTL heartbeat).
3. Fetches `messages where conv_seq > device_cursor` per active conversation (batched).
4. Advances cursor after durable local apply; optional delivery ACKs.

## Data model

```text
conversations(conv_id, type, created_at, max_seq?)
members(conv_id, user_id, role, joined_at)
  unique (conv_id, user_id)

messages(conv_id, conv_seq, msg_id, sender_id, body_ref, client_msg_id, ts)
  PK / cluster: (conv_id, conv_seq)
  unique (sender_id, client_msg_id) for idempotency
  index (conv_id, ts) optional for time UX

device_inbox / cursors:
  (user_id, device_id, conv_id) → last_applied_seq

sessions(user_id, device_id, gateway_id, last_seen, ttl)

Optional:
  receipts(conv_id, msg_id, user_id, type, ts)  -- delivery/read; async
```

## Deep dive — Connection model

| Approach | Gains | Risks | When |
|---|---|---|---|
| WebSocket | Bidirectional low latency | Stateful gateways; LB sticky or pub/sub | Default modern chat |
| Long polling | Simpler proxies | Higher overhead / latency | Constrained clients |
| SSE | Simple server→client | Still need a send channel | Notifications-ish |

**Routing choices:**

- **Sticky LB only:** simple until failover — all in-flight sends to that box die with it; rebalance moves sockets and breaks assumptions.
- **Session directory + pub/sub:** any chat worker publishes to the gateway that currently owns the socket. Better horizontal send path and failover; directory entries need TTL heartbeats so dead gateways do not black-hole deliver.

**Gateway budget:** memory and file descriptors dominate. Separate connection tier from history/query APIs so a history thundering herd does not knock down sockets. Heartbeats keep directory entries fresh; missed heartbeats must expire sessions so delivers stop targeting dead gateways within a bounded TTL (state the TTL aloud — e.g. tens of seconds).

**Backpressure:** when pub/sub or persist slows, gateways should apply send-side pressure (reject/slow `SEND` with a clear error) rather than accepting unbounded in-memory queues that lose messages on crash after a false “sent” UX.

## Deep dive — Ordering and delivery

- Assign `conv_seq` per conversation in **one writer authority** (single partition, mailbox actor, or transactional assigner). Do not rely on wall clocks alone for order.
- Concurrent senders in one conv serialize through that authority; cross-conversation concurrency is free.
- **At-least-once:** retries after uncertain failure can duplicate → client dedupe by `msg_id` / `client_msg_id`. Server unique on `(sender, client_msg_id)` makes send idempotent.
- “Exactly-once” end-to-end across flaky mobiles is a fiction under failures — teach honesty: idempotent processing + at-least-once transport.
- **Groups:** same seq authority scaled carefully; fan-out amplification and hot partitions grow with size — **cap group size in v1** or plan a different broadcast design.
- Gap detection: clients noticing `conv_seq` holes fetch repair ranges rather than inventing order.

## Deep dive — Offline and multi-device

- Each device tracks cursor per conversation; on reconnect, fetch `seq > cursor` until caught up (throttle large backlog).
- Push notifications **wake** the app; they are not a substitute for durable inbox/history. Prefer CSD-05 patterns for wake storms.
- Multi-device: fan-out `DELIVER` to all active sessions; one device’s read receipt is a separate fan-in event, not implied by another device’s ACK.
- Offline sender: client queues locally; on reconnect replays `SEND` with same `client_msg_id` so server dedupe holds.
- Backlog protection: catch-up rate limits per device so a returning power user does not melt history store.

## Evaluation / Correctness

- Idempotent send under client retries and gateway timeouts — same `client_msg_id` must not create two `conv_seq` values.
- Order preserved within conversation under concurrent senders (define and test the sequence authority; inject parallel sends in load tests).
- Kill gateway: clients reconnect; directory TTL expires; in-flight delivers may retry; no durable loss after accept ACK.
- Multi-device: message accepted once appears on device A and B after each catches up; cursors stay independent.
- Load separately: concurrent connections vs messages/s vs history QPS — never mix them into one vanity number.
- Chaos: pub/sub lag, fence a conversation’s seq authority, inbox backlog drain time, presence storm without harming send path.
- Security tests: non-member send/history denied; revoked membership stops further delivers promptly.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Gateway crash | Disconnect storm / session errors | Clients reconnect; directory TTL expiry; republish |
| Pub/sub lag | Deliver latency SLO burn | Partition hot convs; scale consumers; shed presence |
| Split brain seq | Dup/gap monitors | Single writer per conv partition; fencing |
| Inbox backlog | Cursor lag metrics | Catch-up throttle; prioritize recent convs |
| Presence thundering | CPU on gateways | Coalesce typing/presence; sample |
| Hot group | Store/pub hotspot | Cap size; shard fan-out; slow-mode send |
| History scan pileup | DB range latency | Cache recent window; separate read replicas |

## Security

- Authn on connect; short-lived session tokens; rotate on reconnect; reject frames on expired sessions without relying on LB stickiness for security.
- Authz membership on every send and history read — including catch-up queries keyed only by `conv_id`.
- Rate-limit sends and connection attempts (CSD-02); block lists / report flows for abuse.
- Encrypt in transit (TLS); E2E encryption is a separate design (key exchange, sender keys, multi-device key sync) — say so and park unless asked rather than hand-waving “we encrypt.”
- Push tokens and message bodies are PII-sensitive in logs — redact; support tooling gets audited access to history, not open gateway admin.
- Media URLs should be capability-checked or short-lived so sharing a URL outside the conversation is a conscious product choice.

## Cost / Latency

- Socket memory dominates connection-tier cost — budget RAM/fds per gateway and size the fleet from concurrent sockets, not from message QPS alone.
- **Persist-before-deliver** vs deliver-optimistic: durability vs perceived latency. Default interview choice: persist (or equivalent durability barrier) before ACK to sender; then fan out. State the added milliseconds as acceptable tax for “sent means stored.”
- Presence/typing are high-churn and low-value under load — shed first; they should never share a critical thread pool with persist/deliver.
- History range scans are a different capacity pool from live deliver — cache the recent window per conv; push deep history to paginated HTTP with stricter rate limits.
- Group fan-out multiplies deliver cost roughly with membership × active devices — another reason to cap group size before optimizing micro-latency.

## Scaling

**Breaks first:** (1) gateway connection count, (2) hot group conversations, (3) history store range scans, (4) session directory freshness, (5) push wake storms when many users offline.

**Levers in order:**

1. Shard connection gateways; heartbeat session directory
2. Directory + pub/sub routing (avoid sticky-only at scale)
3. Partition message store by `conv_id`; single seq authority per partition
4. Cap group size; separate media upload path
5. Cache recent history; throttle catch-up
6. Backpressure senders; shed presence before risking durable path
7. Offline wake via notification system bulkheads (CSD-05)

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Persist then deliver | Safe accept | Slightly higher latency | Default |
| Deliver then persist | Snappy UX | Loss window after “sent” | Rarely acceptable |
| Sticky WS only | Simple ops | Painful failover | Small systems |
| Directory + pub/sub | Elastic send / failover | Extra moving parts | Scale |
| Large groups same path | One design | Hot partitions | Cap or redesign |
| Strong read receipts | UX clarity | Extra fan-in load | Product-required only |
| E2E encryption | Privacy | Key/sync complexity | Defer unless asked |

## Interview Discussion Points

1. **Q:** Sticky sessions vs pub/sub routing?  
   **Sketch:** Sticky is simple for tiny fleets but couples send path to one box and hurts failover. Session directory + pub/sub lets any worker publish to the gateway holding the socket; heartbeats/TTL prevent black-hole routing.

2. **Q:** How do you order messages in a conversation?  
   **Sketch:** Per-conversation monotonic `conv_seq` from a single writer authority (partition/actor). Wall clocks alone reorder under skew. Cross-conversation order is not required.

3. **Q:** Offline delivery?  
   **Sketch:** Durable history + per-device cursor catch-up on reconnect; optional push wake so the app opens. Push is not durability.

4. **Q:** At-least-once implications?  
   **Sketch:** Client `client_msg_id` + server unique constraint → idempotent send. Receivers dedupe on `msg_id`. Do not promise exactly-once across flaky networks.

5. **Q:** Groups vs 1:1?  
   **Sketch:** Fan-out amplification and hot partitions grow with membership. Cap size in v1; same seq model until broadcast scale forces a different design.

6. **Q:** What do you drop under overload?  
   **Sketch:** Presence/typing first; then non-critical push wakes; never silently drop accepted messages — error the sender if durability cannot be met.

7. **Q:** Boundary vs notification system?  
   **Sketch:** Chat is conversational store + live sync with per-conv order. Notifications are multi-channel one-way alerts with preferences ([CSD-05](../CSD-05-notification-system/)). Push wake may call notification infrastructure without merging the two domains.

8. **Q:** Multi-device read state?  
   **Sketch:** Deliver to all sessions; each device has its own cursor. Read receipts are explicit events, not inferred from another device catching up.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Networking foundations | [`ENG-06.01`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/01-Networking-Basics.md) | primary — connections |
| HTTP / app protocols | [`ENG-06.04`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/04-HTTP-Fundamentals.md) | primary — WS upgrade / HTTP history |
| Coordination | [`ENG-10.07`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/07-Communication-and-Coordination-Between-Tasks.md) | primary — fan-out / pub-sub |
| Storage | [`ENG-07.01`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/01-Relational-Databases.md) | primary — message store |
| Reliability / SLOs | [`PROD-06.01`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md) | primary — durability vs latency |
| Concurrency / patterns / telemetry | ENG-10.01, ENG-10.03, PROD-06.02, PROD-05.01 | supporting |

## Notes / Non-goals

- Not full WhatsApp E2E or Slack enterprise search. Media transcoding out of scope.
- Sibling: [CSD-05](../CSD-05-notification-system/) push wake; [CSD-08](../CSD-08-async-job-queue-workers/) offline fan-out; [CSD-02](../CSD-02-distributed-rate-limiter/) send quotas.
