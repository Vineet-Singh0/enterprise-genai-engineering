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
estimated_time: 60-90 min
related_labs: []
interview_format: timed
research_basis: Notification system — common list item (SWE Helper / SysDesignPrep families)
---

# CSD-05 — Multi-channel Notification System

> **Mode:** design · Classic track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** learn event → preference → channel fan-out with isolation — not a vendor push console  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*

## Problem / Users

Product events (mentions, shipments, security alerts, billing notices) must reach users on **push, email, SMS** (and maybe in-app) according to preferences, quiet hours, and priority. Users hate spam; security teams hate missed alerts; finance hates accidental SMS storms.

One slow or down provider must not freeze every channel. Retries must not double-charge SMS. Marketing and transactional traffic share infrastructure but not fate — different SLOs, compliance rules, and shed order under load.

**Why this pack exists:** it is the classic multi-channel fan-out + isolation interview. Success means preference enforcement, durable ingest, per-channel bulkheads, and honest retry/idempotency — not listing APNs/FCM brand names.

## Clarify with the interviewer

Ask before drawing:

1. Which channels are in scope (push, email, SMS, in-app, webhook)?
2. Transactional vs marketing mix (compliance and quiet hours differ)?
3. User preference center required in v1?
4. Ordering across channels needed, or per-channel best-effort?
5. Expected peak events/sec and fan-out factor?
6. Dedup window (same event retried; similar content storms)?
7. Critical alerts may bypass quiet hours? Who defines “critical”?

**Assumptions:** push + email + SMS; preferences + quiet hours for non-critical; critical security alerts may bypass quiet hours with audited policy; at-least-once to providers with idempotency keys; cross-channel ordering not required; in-app notification inbox optional and treated as just another channel with its own queue if mentioned.

## Requirements

### Functional

- Ingest notification events from internal producers.
- Resolve user preferences, locale/templates, quiet hours, device tokens.
- Fan-out to eligible channels via providers.
- Deduplicate retries; respect priority and backlog classes.
- Track delivery status best-effort for support / debugging.
- Preference APIs for users to opt channels/categories in or out.

### Non-functional

| Concern | Target |
|---|---|
| Ingest durability | Accept → durable queue before producer ACK |
| Channel isolation | Email provider down ≠ push dead |
| Latency | Critical push in seconds; email can be minutes (state assumptions) |
| Abuse/safety | Preference + rate limits; no accidental SMS storms |
| Cost control | SMS/email gated by priority and caps |
| Operability | Per-channel lag, provider error rate, DLQ depth |

## Capacity estimation

Use interview assumptions; show the method.

```text
Assume (state aloud):
  20M notify-worthy events/day
    ≈ 20e6 / 86400 ≈ 230 events/s average
  Peak 10–20× (launches, outages, viral moments) → ~2k–5k events/s

Fan-out:
  Avg 1.5 channel sends / event (many push-only; some email+push)
  Peak provider calls ≈ 5k × 1.5 = 7.5k sends/s (order-of-magnitude)
  Split by channel — do not assume one pool absorbs all

SMS cost intuition (labels as assumptions, not quotes):
  Even a low per-SMS unit cost × millions → real money
  Preference + priority gates are cost controls, not niceties

Token / preference storage:
  50M devices × ~100B token records ≈ 5GB (+ indexes, replicas)
  Preferences: 50M users × small JSON → modest vs send volume

Queue backlog drain:
  If peak leaves 10M pending email tasks and workers do 2k/s
    → ~5e3 seconds ≈ 1.4 hours to drain — autoscale + shed marketing
```

**Interview move:** size **event ingest**, **per-channel send QPS**, and **backlog drain time** after a peak — not only “we’ll use a queue.”

## API / Interface

```text
POST /internal/events
  auth: service identity
  body: {
    event_id, user_id, type, priority,
    payload_ref, idem_key, created_at?
  }
  → 202 { accepted: true }

GET  /users/me/preferences
PUT  /users/me/preferences
  body: { channels, categories, quiet_hours }

GET  /internal/events/{event_id}/status   (support)

Providers (outbound adapters):
  PushProvider.send(token, proto, idem_key)
  EmailProvider.send(msg, idem_key)
  SmsProvider.send(msg, idem_key)
```

Producers see a **durable accept** contract. They must not embed provider SDKs in request paths.

## Constraints and Assumptions

**Hard**

- Durable accept before producer success.
- Preference enforcement for marketing / non-critical categories.
- Idempotent provider sends under at-least-once workers.
- Channel bulkheads — shared fate across providers is a design bug.

**Soft**

- Exact cross-channel ordering not required.
- Best-effort delivery status (providers lie; receipts lag).
- Template/CMS richness out of scope — `payload_ref` + simple templates OK.

## Architecture

```text
Producers → Event API → durable queue (partition by user_id)
                         ▼
                  Notification planner workers
                         ├─ load preferences / quiet hours / devices
                         ├─ classify priority / category
                         ├─ plan channel set (drop / delay / send)
                         └─ enqueue per-channel send tasks
                              (idem_key = hash(event_id, channel))

Per-channel queues → channel workers → Provider A/B (circuit breakers)
                         ├─ status log
                         └─ DLQ + replay tooling

Config: templates, provider credentials, kill switches by category
```

**Trust boundaries:** internal event API is authenticated service-to-service; user preference APIs are user-authz; provider credentials stay in channel workers; support status APIs are privileged. Producers never talk to SMS/email vendors directly.

**State:** durable event log/queue is source of truth for “accepted”; preferences and devices are sources of truth for eligibility; send_log is derived operational history; provider side is external and unreliable.

## Hot path

**Event accept → plan → send:**

1. Producer sends event with `event_id` / `idem_key`.
2. Event API validates schema + auth; writes durable event (or enqueues durably); ACK `202`.
3. Planner worker dequeues; **idempotently** skips if event already planned.
4. Load preferences, quiet hours, locale, devices/tokens for `user_id`.
5. Resolve category × channel matrix; drop disallowed channels; apply frequency caps.
6. Quiet hours: if non-critical and inside quiet window → schedule `visible_after` / delay queue (**do not delete**).
7. Critical policy override may bypass quiet hours — audit that path.
8. Create per-channel send records with `idem_key = hash(event_id, channel)`.
9. Channel worker calls provider with idempotency key; timeout budgeted.
10. On retryable error → exponential backoff within retry budget; on poison / permanent fail → DLQ.
11. Record status; emit metrics by channel/provider/priority. Never block planner on slow SMS when push can proceed (separate queues).

## Data model

```text
events(event_id, user_id, type, priority, category, payload_ref, idem_key, created_at)
  unique event_id / idem_key

preferences(user_id, rules_json, updated_at)
  -- category × channel allow/deny, quiet_hours, locale

devices(user_id, device_id, push_token, platform, last_seen)
  index (user_id); prune dead tokens on provider bounce codes

send_log(event_id, channel, status, attempts, provider_msg_id, updated_at)
  unique (event_id, channel)

delayed_send(visible_after, event_id, channel)  -- quiet hours / defer

dlq(event_id, channel, reason, payload_ref, created_at)
```

Partition planning/work by `user_id` so one user’s storm stays localized and preference reads are local to the partition key.

## Deep dive — Preferences and quiet hours

- **Matrix:** category (security, transactional, social, marketing) × channel (push, email, SMS). Defaults differ by category — security often push+email on; marketing opt-in.
- **Quiet hours:** delay non-critical to the next allowed window via `visible_after` / delay queue. **Never silently drop** critical without an explicit policy — dropping security alerts is a product incident.
- **Frequency caps:** e.g. max marketing emails/day — separate from hard preferences; coalesce into digests when capped.
- **Locale/templates:** resolve template id + locale at plan time; keep payload small (`payload_ref`) so retries do not re-carry huge blobs.
- **Preference propagation:** cache preferences with short TTL or version; stale allow is better discussed than stale deny for security — state your bias.

## Deep dive — Provider isolation

- **Bulkheads:** separate queues, worker pools, concurrency, and retry budgets per channel — and ideally per provider vendor.
- **Circuit breakers:** trip on error rate / latency; fail that channel fast; keep others healthy.
- **Failover:** secondary email/SMS vendor if contracted; push often has platform split (iOS/Android) already — isolate those too.
- **Timeouts:** a hung SMS HTTP call must not exhaust the worker pool — hard timeouts + bounded concurrency.
- **Shed order under overload:** marketing digests → low-priority email → SMS (cost) before transactional push, unless product says otherwise. State the order aloud.
- One shared “notifications” queue with mixed SMS+push work is the classic anti-pattern — call it out.
- **Priority lanes:** within a channel, critical/transactional work should not sit behind a marketing backlog — separate topics or weighted fair consumption so a digest campaign cannot delay password-reset email.
- **Producer guidance:** document which `priority`/`category` values exist; taxonomy drift is how quiet-hour and cost bugs are born.

## Deep dive — Dedup and retries

- Queue/at-least-once workers ⇒ **idempotent provider keys** (`hash(event_id, channel)` or provider-native idempotency).
- Planner dedupe on `event_id` so double-produce from upstream does not double-plan.
- **Content coalescing (optional):** windowed merge for `(user, type, subject)` social storms (“5 people liked”) — product feature, not a substitute for idempotency.
- Retry budget: max attempts × backoff; then DLQ with replay tooling (CSD-08). Distinguish retryable (429/5xx/timeout) vs permanent (invalid token, bad address).
- Bad push tokens: prune on bounce codes so retries do not infinite-loop.

## Evaluation / Correctness

- Preference matrix unit tests (category × channel × quiet hours × critical override) — treat the matrix as code you can table-test, not tribal knowledge.
- Idempotent retry does not double-SMS (provider sandbox or fake adapter counting sends per `idem_key`).
- Quiet hours: non-critical email arriving in-window is delayed to `visible_after`; critical push still sends; assert both.
- Chaos: kill email provider / introduce latency — push channel lag stays within SLO; breaker opens; no shared worker starvation.
- Load: backlog drain time after synthetic peak; autoscale behavior; shed marketing first and measure time-to-recover transactional push.
- Kill switches: disable category or channel without redeploying producers; verify in-flight planners honor the switch within one config refresh.
- Audit trail for quiet-hour bypass on critical alerts — who/what policy allowed it.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Provider outage | Error rate / latency / breaker open | Circuit break; failover; delay that channel only |
| Preference bug spam | Complaint spike / send volume anomaly | Kill switch by category; revert config |
| Hot user event storm | Per-user send rate | Cap; coalesce; partition isolation |
| Queue backlog | Lag / age of oldest | Autoscale; shed marketing; defer digests |
| Bad device tokens | Bounce codes | Prune tokens; stop retry loops |
| Quiet-hour mis-tag | Critical delayed wrongly | Fix taxonomy; audit override path |
| DLQ pileup | DLQ depth | Replay after fix; page on critical DLQ |

## Security

- Authz on preference changes (user can only edit self); internal event API authenticated and rate-limited per producer service.
- PII minimization in payloads and logs; SMS content especially sensitive — prefer `payload_ref` over inline bodies in durable queues when retention is long.
- Marketing vs transactional compliance boundary — reference ENT lessons; do not redesign legal in 45 minutes, but **name the boundary** (consent, unsubscribe, quiet hours applicability).
- Provider credentials in a secret store; rotate without code push; channel workers get least privilege per vendor.
- Prevent producers from forging other `user_id`s without service ACLs — notification fan-out is a privileged side effect.
- Support status endpoints are privileged; do not expose raw provider payloads to end users.

## Cost / Latency

- **SMS is expensive** — preference gates, priority, and frequency caps are financial controls as much as UX controls. A mis-routed “marketing as transactional” taxonomy bug shows up on the bill before it shows up in dashboards if you are not watching send volume by category.
- Critical path: short push-only pipeline (plan → push queue → provider) with tight SLO; keep planner work cheap (cached prefs/tokens).
- Email/SMS async with looser SLO; never put SMS on the critical user request path of a product API — producers only durable-enqueue.
- Coalesce digests to cut cost and notification fatigue for marketing/social; measure both send count and complaint rate.
- Own **$/notified-user** and **lag by channel** as separate dashboards so finance and SRE are not arguing from one blended metric.
- Retry storms amplify cost: cap attempts and circuit-break before “retry forever” turns a provider blip into an SMS bill event.

## Scaling

**Breaks first:** (1) single shared queue without channel bulkheads, (2) provider rate limits, (3) hot users generating storms, (4) preference/token lookup latency at peak, (5) SMS cost blow-ups from mis-routed categories.

**Levers in order:**

1. Durable ingest + planner vs per-channel send split
2. Partition by `user_id`; per-channel queues and worker pools
3. Circuit breakers + provider pools / failover
4. Coalesce + frequency caps; shed low priority first
5. Cache preferences/tokens; prune dead devices
6. Autoscale on lag; DLQ for poison; kill switches by category

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Sync send in request | Simple | Tail latency / loss coupling | Tiny systems only |
| Durable async | Scale + isolation | More moving parts | Default |
| Strict quiet hours | Better UX sleep | Delayed critical if mis-tagged | Tag priority carefully |
| Coalesce digests | Cheaper / calmer | Less immediate | Marketing / social |
| Shared multi-channel queue | Fewer queues | Fate sharing | Avoid at scale |
| Per-channel bulkheads | Isolation | More ops surface | Default at scale |
| Bypass quiet hours | Safety alerts land | User trust if abused | Audited critical only |

## Interview Discussion Points

1. **Q:** Why per-channel queues?  
   **Sketch:** Bulkheads — different SLOs, costs, and failure modes. A stuck SMS provider must not block push workers. Separate concurrency and retry budgets per channel.

2. **Q:** How do preferences interact with security alerts?  
   **Sketch:** Category policy can override quiet hours / channel opt-outs for critical security, with audit. Do not bury critical alerts under marketing preference rules. Mis-tagging is its own failure mode.

3. **Q:** Dedup strategy?  
   **Sketch:** Durable `event_id` at ingest; `idem_key` per `(event_id, channel)` to providers; optional content coalescing for social storms. Retries without idempotency cause double SMS.

4. **Q:** What do you drop first under overload?  
   **Sketch:** Marketing/email digests and low-priority social before transactional push. State shed order; keep accept path up with backlog if needed, or reject producers with backoff for non-critical types.

5. **Q:** How is this different from chat (CSD-04)?  
   **Sketch:** Notifications are one-way multi-channel alerts with preferences and providers. Chat is conversational sync with per-conversation ordering and long-lived sessions. Push wake may connect them without merging designs.

6. **Q:** Quiet hours implementation?  
   **Sketch:** Delay queue or `visible_after` timestamp — reschedule, do not delete. Critical path uses explicit bypass policy. Users should not “lose” a shipping update forever because it arrived at 1am.

7. **Q:** Non-goals?  
   **Sketch:** Full ESP/CRM marketing automation, template CMS, growth experimentation platform, and cross-channel journey builders — park them and keep fan-out/isolation crisp.

8. **Q:** How do you know a send succeeded?  
   **Sketch:** Best-effort `send_log` + provider ids; providers lie and receipts lag. Support tooling reads status; SLOs use accept→provider-ack latency, not perfect end-user impression tracking.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Coordination / messaging | [`ENG-10.07`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/07-Communication-and-Coordination-Between-Tasks.md) | primary — queues/fan-out |
| Request/runtime patterns | [`PROD-03.02`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md) | primary — async path |
| Reliability patterns | [`PROD-06.02`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/02-Failure-Isolation-Timeouts-Retries-and-Backpressure.md) | primary — retries/bulkheads |
| SLOs | [`PROD-06.01`](../../../docs/06-PROD/PROD-06-Production-AI-Reliability/01-AI-Service-Reliability-SLIs-SLOs-and-Error-Budgets.md) | primary — channel SLOs |
| HTTP | [`ENG-06.04`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/04-HTTP-Fundamentals.md) | primary — provider APIs |
| Storage / capacity / telemetry / concurrency | ENG-07.01, PROD-07.01, PROD-05.01, ENG-10.01 | supporting |

## Notes / Non-goals

- Not a full CRM/ESP. Sibling: [CSD-04](../CSD-04-realtime-chat-messaging/) (wake vs chat), [CSD-08](../CSD-08-async-job-queue-workers/) (workers/DLQ), [CSD-02](../CSD-02-distributed-rate-limiter/) (send caps).
