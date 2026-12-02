---
artifact_type: system-design
mode: design
sd_id: CSD-01
track: classic
title: URL Shortener
domains: [ENG, PROD]
canonical_lessons:
  primary: [ENG-07.01, ENG-07.05, ENG-06.04, ENG-01.01, PROD-07.01]
  supporting: [ENG-07.03, ENG-06.01, PROD-06.01, PROD-05.01]
  reference_only: [ENG-03.01, PROD-06.02]
concepts_applied:
  - Unique ID generation and redirect hot path
  - Read-heavy caching
  - Analytics consistency vs redirect latency
difficulty: intermediate
estimated_time: 60-90 min
related_labs: []
interview_format: timed
research_basis: Common warm-up across SWE Helper top-20, SystemRound, SysDesignPrep, DevToolsDaily
---

# CSD-01 — URL Shortener

> **Mode:** design · Classic track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** learn to design a real short-link system end-to-end — not a section checklist  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*  
> **Framework-free first** · Redis/Kafka/CDN are optional comparisons

## Problem / Users

Build a service like Bitly/TinyURL:

- Users (or APIs) submit a long URL and receive a short link.
- Anyone who opens the short link is redirected to the original URL with very low latency.
- Operators want click analytics, expiry/disable, and abuse controls.

**Why this is a staple interview:** under a simple product story you must design unique ID generation, a read-heavy hot path, caching, DB indexing, and consistency trade-offs for analytics.

## Clarify with the interviewer

Ask before drawing:

1. Custom aliases? (e.g. `short.ly/launch`) — changes uniqueness + abuse surface.
2. Click analytics required on the hot path, or eventual OK?
3. Expected scale: creates/day vs redirects/day; peak vs average.
4. Single region or global users?
5. Expiry / disable / edit destination after create?
6. Auth model for create (public API key vs logged-in users)?

**State aloud (example assumptions for this pack):**

- ~100:1 read:write (assumption, not a law).
- Start single-region; discuss multi-region as a follow-up.
- Analytics may be eventually consistent; redirect correctness is sacred.
- Custom aliases are optional v2.

## Requirements

### Functional

- `Create`: long URL → short code mapping (optional custom alias).
- `Redirect`: `GET /{code}` → original URL via 301 or 302.
- Optional: click counts / referrer / coarse geo.
- Optional: expiry timestamp; enable/disable without deleting history.
- Admin: look up mapping; disable abusive links.

### Non-functional

| Concern | Target to defend in interview |
|---|---|
| Redirect latency | Regional p99 often tens of ms (e.g. &lt; 50ms excluding client RTT) |
| Availability | Redirect path &gt; create path (creates can queue/fail first) |
| Correctness | No silent collisions; disabled/expired codes must not redirect |
| Durability | Mapping survives process restart; analytics can lag |
| Abuse | Create rate limits; malware URL scanning policy |

## Capacity estimation

Use interview assumptions; show the method.

```text
Assume:
  100M new links / year  ≈ 3 links/s average create
  Peak create ≈ 10× → ~30 creates/s
  Read:write ≈ 100:1 → ~300 redirects/s average, ~3k/s peak (toy scale)
  Or “viral” prompt: 10k–100k redirects/s on hot codes

Storage (metadata only):
  code 8B + url 200B + meta 100B ≈ 300B/row
  1B links ≈ 300GB (+ indexes/replicas) → plan shards early if “billions”

ID space (worked Base62):
  Alphabet |A| = 62 (a-z, A-Z, 0-9)
  62^6 = 56,800,235,584 ≈ 5.7×10^10
  62^7 = 3,521,614,606,208 ≈ 3.5×10^12
  62^8 = 218,340,105,584,896 ≈ 2.2×10^14

  Safety factor: usable ≈ |space| / 10 … / 100 after reserving
    custom aliases, banned words, and birthday-bound collision margin
  Example: 10B lifetime links with 100× margin → need ≥ 1e12 codes
    → length 7 (3.5e12) fits; length 6 (5.7e10) fails the margin test
  Hash-trim into Base62 (random bits → encode, truncate to length L):
    50% collision probability ≈ when n ~ 1.2 × √space  (birthday bound)
    space 62^6 ≈ 5.7e10 → √space ≈ 2.4e5 → ~50% collisions near ~3e5 inserts
    space 62^7 ≈ 3.5e12 → √space ≈ 1.9e6 → ~50% near a few million inserts
    So truncated-hash shorteners need DB unique + retry *early*, not only at “billions.”
    (Counters/range leases avoid birthday pressure; uniqueness still enforced in DB.)

  Predictability: sequential counters leak growth; range leases help ops
    but still encode monotonically — optional HMAC/skip for unguessable codes
```

**Interview move:** always size the *code space* (`62^L` vs lifetime IDs × safety factor) and the *hot-key redirect* path, not only average QPS.

## API / Interface

```text
POST /api/v1/links
  body: { url, alias?, expires_at? }
  → 201 { code, short_url }

GET  /{code}
  → 301/302 Location: <long_url>
  → 404 if missing; 410 if expired/disabled (policy choice)

DELETE /api/v1/links/{code}   (authz) → disable
GET    /api/v1/links/{code}/stats (authz) → counts (async-accurate)
```

Keep redirect on a **minimal edge path** (no fat app framework work on every click).

## Constraints and Assumptions

**Hard**

- Codes unique in the active namespace.
- Redirect must not depend on perfect analytics durability.
- Disabled/expired links must fail closed.

**Soft**

- Prefer cache hit on hot codes.
- Pretty short codes (6–8 chars) unless aliasing demands more.

## Architecture

```text
                    ┌─────────────┐
 Create clients ───▶│  API / Auth │──▶ ID service ──▶ DB (metadata)
                    └─────────────┘         │
                                            ▼
                                         Cache set

 Browser ──GET /{code}──▶ Edge/API ──▶ Cache ──hit──▶ 301/302
                              │           │
                              │          miss
                              │           ▼
                              │          DB ──▶ fill cache ──▶ redirect
                              └─▶ async analytics event (queue)
```

**Trust boundaries:** create is authenticated/rate-limited; redirect is public. Admin disable APIs are privileged.

**State:** DB is source of truth for mappings; cache is derived; analytics store is separate and lag-tolerant.

## Hot path

**Redirect (must be boring and fast):**

1. Parse `code` from path; reject illegal charset early.
2. Lookup cache by `code`.
3. On hit: if status active → redirect; if disabled/expired → 410/404.
4. On miss: read DB; if missing → 404; else populate cache and redirect.
5. Emit analytics event **asynchronously** (do not block redirect on Kafka/DB analytics write).
6. Prefer connection keep-alive / edge deployment so p99 is not dominated by app boot work.

**Create:**

1. Validate URL scheme (`http`/`https`); block obvious javascript/data schemes.
2. Allocate code (see deep dive) or accept custom alias with uniqueness check.
3. Insert row; on unique violation retry (hash) or reject (alias).
4. Optionally warm cache; return short URL.

## Data model

```text
links
  code         PK  (or unique)
  long_url     text not null
  owner_id     nullable
  status       active | disabled | expired
  created_at
  expires_at   nullable
  updated_at

Index: PK/unique on code (point lookup only — never scan)

Optional:
  click_daily(code, day, count)   -- rollups, not hot path
```

Cache value: `{ long_url, status, expires_at }` with TTL + explicit invalidate on disable.

## Deep dive — ID generation

Compare out loud; pick one and defend.

| Strategy | How | Gains | Risks | When |
|---|---|---|---|---|
| Counter + Base62 | Central counter → encode | Compact, simple | Hot counter; predictable codes | With range-allocated key service |
| Pre-generated pools | Batch IDs into app local ranges | Low create latency | Range management; waste | High create QPS |
| Hash(url)(+salt) + trim | Hash then Base62; retry on collision | No counter | Collisions; ugly ops; same URL → same code (maybe desired) | Dedup-by-URL wanted |
| Snowflake-like | Time + worker + sequence | Decentralized | Clock skew; longer codes | Multi-region create |

**Strong default for interviews:** range-allocated counters (each API box gets a million-ID lease from a small ID service) + Base62 length sized for volume. Mention collision handling for hash approaches.

**Worked length choice:** if the prompt says “billions of links over years,” walk `62^6` vs `62^7` with a 10–100× safety factor and reserved alias/blocklist carve-outs; pick **7** unless they demand shorter UX and accept tighter ops. If creates are global multi-region, prefer Snowflake-like or pre-split counter ranges per region so ID allocation is not a cross-region hotspot.

**Custom aliases:** separate namespace check; reserve/blacklist; still rate-limit; reject lookalike abuse (`rn` vs `m`) if the prompt cares about phishing.

## Deep dive — Caching the redirect

- **Pattern:** cache-aside. DB remains source of truth.
- **Invalidate:** on disable/expiry/URL change — delete cache key (do not wait for TTL alone if abuse takedown matters).
- **Stampede:** viral code after cache flush → singleflight / lock / early refresh so one request fills DB.
- **TTL:** long TTL for stable evergreen links; still honor explicit invalidation.
- **Negative cache:** short TTL for 404s to protect DB from scanners — careful with alias creation races.
- **Viral hot key:** one code at 50k–100k rps will pin a single cache shard — replicate that key, add a tiny process-local L1 with sub-second TTL, or push an edge/CDN redirect rule with an explicit bust path on disable (see [CSD-07](../CSD-07-distributed-cache/)).

## Deep dive — 301 vs 302 and analytics

| Redirect | Gains | Risks | When |
|---|---|---|---|
| 301 permanent | Browsers/CDNs *may* cache aggressively | Hard to retarget/revoke; weaker origin counts | Only if mapping truly stable **and** you set explicit `Cache-Control` |
| 302 temporary | Clicks more often return to origin | Higher origin load | Analytics, disable, retarget (common shortener default) |
| 301 + short `Cache-Control` | Some client cache benefit | Bounded revoke/analytics lag (= max-age) | Middle path some products use |

**Analytics consistency:** if redirect must stay fast, write `click_event(code, ts, …)` to a queue (see [CSD-08](../CSD-08-async-job-queue-workers/)). Accept lag on dashboards. Do **not** do synchronous `UPDATE clicks` on the hot path unless the interviewer forces a consistency requirement — then explain the latency cost.

**Third detail — status code ≠ cache policy alone:** browsers often cache bare 301s aggressively (sometimes effectively forever from your POV — you cannot purge user agents). Prefer **302** + explicit `Cache-Control` (e.g. `no-store` / `max-age=0`) when you need per-click analytics, disable, or retarget. If you choose 301, set an explicit short `Cache-Control`/`s-maxage` and own CDN purge — never assume “301” without headers. App-cache `DEL` on disable does **not** clear browser caches.

## Evaluation / Correctness

- **Uniqueness:** concurrent creates never produce duplicate active codes (DB unique constraint is the backstop).
- **Redirect mapping tests:** code → URL for active; disabled/expired never redirect.
- **Load:** separate create RPS vs redirect RPS; report cache hit ratio.
- **Chaos:** flush cache under peak redirect; kill analytics queue; primary DB failover — redirect should degrade predictably.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| ID collision / exhausted space | Unique errors; allocator alarms | Wider codes; fix key service |
| Cache stampede on viral code | DB CPU / latency spike | Singleflight; raise TTL; shed creates first |
| Analytics loss | Consumer lag / drop metrics | Keep redirect up; replay durable queue |
| Abuse / malware redirects | Reports, scanners | Disable API; blocklist; invalidate cache |
| DB primary down | Health checks | Read replica for redirect if policy allows stale; fail creates |

## Security

- Authenticate **create**; keep **redirect** public.
- Validate URL schemes; phishing/malware scanning (async OK if create returns after enqueue — say so).
- Rate-limit creates (CSD-02 patterns).
- Do not leak existence of private aliases via verbose errors if that matters to the prompt.

## Cost / Latency

- Redirect cost dominated by cache miss → DB and by edge RTT.
- Own a **cache hit ratio** SLO for hot traffic.
- Analytics and scanning are budgeted on async paths so they cannot steal redirect p99.

## Scaling

**Breaks first:** (1) DB under cache-miss storms / hot keys, (2) ID allocator contention on creates, (3) multi-region cache locality.

**Levers in order:**

1. Cache tier + singleflight
2. Read replicas for redirect miss path
3. Shard links by code hash if metadata store grows
4. Edge/CDN redirect for ultra-hot codes (with invalidation story)
5. Separate create cluster from redirect cluster

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| 301 (no short TTL) | Offloads origin | Revoke/analytics suffer | Rare for shorteners |
| 302 + Cache-Control | Control + counts | More origin load | Default analytics shortener |
| 301 + short max-age | Some cache benefit | Bounded lag on revoke | Explicit middle path |
| Hash IDs | No central counter | Collisions / ops | Low-ops preference |
| Counter Base62 | Compact | Hot counter without ranges | With ID service |
| Sync click counts | Accurate now | Slower redirects | Rarely on hot path |
| Async analytics | Fast redirects | Laggy dashboards | Default |

## Interview Discussion Points

1. **Q:** How large must the code space be?  
   **Sketch:** Compute `62^L` vs expected IDs × safety factor; discuss alias reserved space; prefer L=7–8 for “billions” prompts.

2. **Q:** Walk through a cache miss on a viral link.  
   **Sketch:** miss → DB → fill cache; without singleflight, thundering herd; disable must invalidate.

3. **Q:** 301 vs 302 — which and why?  
   **Sketch:** Analytics/disable/retarget → 302 (or 301 with short explicit `Cache-Control`). Bare 301 risks sticky browser caches you cannot purge.

4. **Q:** ID generation without a global lock?  
   **Sketch:** range leases / Snowflake; DB unique as safety net.

5. **Q:** What do you drop first under overload?  
   **Sketch:** shed creates and analytics before redirects; return 503 on create with Retry-After.

6. **Q:** Multi-region redirects?  
   **Sketch:** regional caches; replicate metadata async; accept brief cross-region stale on disable unless strong global invalidate required.

7. **Q:** Where does this stop vs a full link platform?  
   **Sketch:** A/B destinations, team workspaces, rich analytics BI, QR branding — out of scope for 45 minutes.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Relational storage | [`ENG-07.01`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/01-Relational-Databases.md) | primary — mapping store |
| Indexing | [`ENG-07.05`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/05-Indexing-Fundamentals.md) | primary — point lookup by code |
| HTTP semantics | [`ENG-06.04`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/04-HTTP-Fundamentals.md) | primary — redirects |
| Computing foundations | [`ENG-01.01`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/01-Computing-Systems-Overview.md) | primary — ID/hashing intuition |
| Capacity/scaling | [`PROD-07.01`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md) | primary — estimation + levers |
| Schema / networking / SLOs / telemetry | ENG-07.03, ENG-06.01, PROD-06.01, PROD-05.01 | supporting |

## Notes / Non-goals

- Not a GenAI pack (see SD-01…08). Not a full CDN or marketing-attribution product.
- Related classic packs: [CSD-02](../CSD-02-distributed-rate-limiter/) (rate-limit creates), [CSD-07](../CSD-07-distributed-cache/) (cache tier), [CSD-08](../CSD-08-async-job-queue-workers/) (analytics queue).
- Theory depth for HTTP/DB/indexing → linked lessons; this pack teaches the *system*.
