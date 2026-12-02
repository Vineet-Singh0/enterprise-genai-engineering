---
artifact_type: system-design
mode: design
sd_id: CSD-03
track: classic
title: News Feed Home Timeline
domains: [ENG, PROD]
canonical_lessons:
  primary: [ENG-07.01, ENG-07.05, ENG-10.07, PROD-07.01, PROD-03.02]
  supporting: [ENG-07.03, ENG-07.06, PROD-06.01, PROD-05.01]
  reference_only: [ENG-03.01, ENG-06.01]
concepts_applied:
  - Fan-out on write vs fan-out on read
  - Celebrity hotspot handling
  - Freshness vs precomputation
difficulty: advanced
estimated_time: 60-90 min
related_labs: []
interview_format: timed
research_basis: Twitter/X feed / news feed — SWE Helper, SystemRound, SysDesignPrep staple
---

# CSD-03 — News Feed Home Timeline

> **Mode:** design · Classic track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** learn fan-out, celebrity handling, and timeline storage — not “use Kafka + Redis” as an answer  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*

## Problem / Users

Users follow creators and open a **home timeline** of recent posts. The feed must feel fresh and fast when someone opens the app. Most authors have modest follower counts; a few accounts have millions (“celebrity problem”). A naïve fan-out-on-write that pushes every post into every follower’s timeline works for normal users and explodes for celebrities — write amplification, queue meltdown, and hot partitions.

Product wants a scrollable home view with pagination, basic social graph actions (follow/unfollow), and eventual appearance of new posts within seconds for normal cohorts. Ranking quality matters later; **correct delivery and celebrity safety** decide the interview.

## Clarify with the interviewer

Ask before drawing:

1. Chronological vs ranked feed? (ranker can be a plug-in — don’t boil the ocean)
2. Media (images/video) in scope or text/metadata only on the timeline path?
3. Read volume vs write volume rough order? Peak vs average?
4. Soft real-time freshness (seconds) OK, or stricter?
5. Private accounts / blocks / mutes required in v1?
6. Max following graph size assumptions? Celebrity threshold product owns?
7. Deletes / edits — hard scrub or filter-at-read?

**Assumptions:** hybrid fan-out; chronological + optional simple rank plug-in; text/metadata stubs in timeline path; media via CDN refs; eventual consistency OK for “appears within a few seconds”; celebrity threshold on the order of tens of thousands of followers (defend the number).

## Requirements

### Functional

- Publish post; followers eventually see it in home timeline.
- Home timeline read with cursor pagination.
- Follow / unfollow affects future delivery (state lag bound).
- Optional: likes as late ranking signals (not required for v1 correctness).
- Deletes/unpublishes stop showing within a lag bound you state.
- Timeline returns stubs; clients hydrate post bodies separately.

### Non-functional

| Concern | Target |
|---|---|
| Home read p95 | Low hundreds of ms regional (defend your number) |
| Publish (normal user) | Small synchronous accept; fan-out async |
| Publish (celebrity) | Must not sync-write O(followers) |
| Durability | Posts durable; timeline materialization may lag |
| Freshness | p95 time-to-appear by cohort (normal vs celebrity) |
| Write amplification | Bounded for celebrity path by design |

## Capacity estimation

Use interview assumptions; show the method.

```text
Assume (state aloud):
  100M DAU
  Avg user opens feed 10×/day → 1B home reads/day
    ≈ 1e9 / 86400 ≈ 11.6k RPS average; peaks often 3–10× → plan ~50k–100k RPS class
  (If interviewer says 10B reads/day, scale the same method.)

  10M posts/day ≈ 115 posts/s average; peaks higher around events
  Avg user ~200 followers; celebrity ~10M followers

Fan-out-on-write cost — normal author:
  1 post × 200 followers = 200 timeline writes (async OK)

Fan-out-on-write cost — celebrity (the killer):
  1 post × 10M followers = 10M timeline writes
  Even at 50k writes/s sustained → ~200s to drain one post
  Burst of celebrity posts → queue meltdown if mistaken for push

Hybrid savings:
  Skip push for authors above threshold T (e.g. 50k — product choice)
  Readers pull recent posts for those followees on home read

Storage — materialized timelines:
  Entry ≈ 40–80B (user_id implicit in partition, ts, post_id, author_id)
  Keep last N=1000 items / user
  100M users × 1000 × 50B ≈ 5TB raw (+ replication / indexes → multi×)

Graph:
  follows edges: if avg 200 following → 100M × 200 = 20B edges (heavy)
  Interview: index both directions; cache following sets for active users

Bandwidth intuition:
  Home page of 20 stubs ≈ few KB metadata; hydration separate
```

**Interview move:** show that **celebrity × followers** dominates write amplification. Size materialized timeline storage and home-read QPS next — not only “posts/day.”

## API / Interface

```text
POST   /posts
  body: { text?, media_refs?, visibility? }
  → 201 { post_id, ts }

GET    /timeline/home?cursor=&limit=
  → { items: [{ post_id, author_id, ts, rank_score? }], next_cursor }

POST   /follow/{userId}
DELETE /follow/{userId}
DELETE /posts/{postId}          → unpublish
GET    /posts/{postId}          → hydrate body (separate service OK)
```

Timeline returns **stubs** (`post_id`, `author_id`, `ts`, optional light rank features); clients hydrate content from post service / CDN. Keep home read free of large media payloads.

## Constraints and Assumptions

**Hard**

- Celebrity publish must not take down the write path with O(followers) sync work.
- Authz on private content for both push and pull paths.
- Home read must not IDOR across another user’s materialized timeline.

**Soft**

- Ranking quality secondary to correct delivery in 45 minutes.
- Seconds of fan-out lag usually acceptable if stated as an SLO.
- Trim timelines to last N; deep history is a separate archive path.

## Architecture

```text
Publish API → Post service → Post store (source of truth)
                 │
                 ▼
            Fan-out planner
               ├─ normal authors → queue → workers append follower timelines
               └─ celebrities   → mark “pull”; skip massive push

Home API → Timeline service
             ├─ read materialized timeline (cache → store)
             ├─ load following set (cache); identify celebrity followees
             ├─ merge recent posts from celebrity followees (pull)
             ├─ apply mute/block/private filters
             └─ optional rank plug-in → return page of stubs

Async: delete/unpublish jobs; cache invalidation; graph updates
```

**Trust boundaries:** publish and follow APIs authenticated; home read authorized to the caller’s timeline only; private posts filtered in both push workers and pull merge; admin/ops kill switches for fan-out mode.

**State:** posts and follows are sources of truth; materialized timelines and home caches are derived; celebrity flags / thresholds are operational config. Accept lag between post durable write and timeline appearance.

## Hot path

**Home read:**

1. Authenticate; authorize `user_id` matches caller.
2. Load following set from cache (or graph store on miss); remember which followees are celebrities / pull-only.
3. Read materialized timeline segment for user (cache → timeline store), cursor `(ts, post_id)`.
4. Fetch recent posts for celebrity followees (per-author recent cache — friendly to hot authors).
5. Merge push set + pull set by timestamp (or hand candidates to ranker).
6. Apply mute/block/private filters; drop unpublished via status check or tombstone.
7. Dedupe by `post_id`; paginate; return stubs + `next_cursor`.
8. Async: emit read metrics (merge size, cache hit, celebrity pull count). Do not block on hydration of full bodies.

**Publish (normal):**

1. Validate content; write post row durable with `status=active`.
2. Enqueue fan-out job(s) with author_id + post_id (chunk followers if large but under threshold).
3. Workers read follower list pages; append timeline entries; lightly touch / invalidate home caches.
4. ACK client after post durable (do not wait for full fan-out).

**Publish (celebrity):**

1. Write post only; set/confirm pull-only flag for author.
2. Warm author’s recent-posts cache.
3. **No** O(followers) push enqueue. Home readers discover via pull merge.

## Data model

```text
posts(post_id, author_id, ts, content_ref, status, visibility)
  indexes: PK post_id; (author_id, ts DESC) for pull recent

follows(follower_id, followee_id, ts)
  indexes: (follower_id, followee_id) unique;
           (followee_id, follower_id) for fan-out paging

timeline(user_id, ts, post_id, author_id)
  clustered / partitioned by user_id, ordered ts DESC
  trim policy: keep last N

celebrity_flags(user_id) or threshold rule on follower_count
mutes_blocks(user_id, target_id, type)

Cache:
  home:{user_id} → recent page / segment
  following:{user_id} → followee ids + celebrity bits
  recent:{author_id} → last K posts for pull
  post:{id} → content stub for hydration
```

## Deep dive — Fan-out on write vs read vs hybrid

| Strategy | Write cost | Read cost | When |
|---|---|---|---|
| Fan-out on write (push) | High (× followers) | Fast precomputed read | Normal users, bounded followers |
| Fan-out on read (pull) | Cheap publish | Merge many followees on read | Tiny graphs or celebrity authors |
| Hybrid | Planner complexity | Balanced | Real social scale |

**Celebrity rule of thumb:** if follower count &gt; threshold T (e.g. 10k–100k — **defend choice with math**), skip push; readers pull that author’s recent posts into the merge.

**Worked threshold intuition:** at T=50k, one push is 50k writes. If workers do 25k inserts/s, one post costs ~2s of worker time — maybe OK. At 10M followers, same post is minutes of drain and destroys multi-tenant fairness. Threshold exists to keep push jobs within a latency/fairness budget, not as magic.

**Follow/unfollow:** stop future push immediately in planner; leave historical timeline rows (product) or scrub (expensive). Pull path always uses current following set + authz. A burst of follow/unfollow should not rewrite millions of timeline rows synchronously — treat graph mutation as a small metadata change plus future delivery policy.

**Fairness:** fan-out workers should use per-author or fair queues so one celebrity misclassified as push cannot starve every normal author’s freshness SLO.

## Deep dive — Timeline storage

- Materialized list/table per user (Redis lists / wide-column rows / RDBMS partitions — *comparisons*, not requirements).
- **Cluster key:** `user_id` with `ts DESC` so home read is a prefix scan, never a global sort.
- Trim to last N (e.g. 800–2000); older content via optional archive / “jump to date” path if product needs it.
- **Cache:** store first page aggressively; invalidate or short-TTL on fan-out append; celebrity pull often bypasses stale first-page assumptions by merging live recent posts.
- **Unfollow:** stop future push; optionally leave old posts (common) or scrub (costly job).
- **Delete post:** (a) async scrub known timelines, or (b) filter-at-read via post status tombstone (cheaper writes, small read tax). Strict legal takedown may force (a) with SLA.
- **Hot users:** very active home readers create hot timeline partitions — cache + shard; do not put full post bodies in the timeline row.

## Deep dive — Ranking vs chronology

Keep ranking **pluggable**. In 45 minutes:

1. Deliver correct chronological hybrid feed end-to-end.
2. Mention ranker consumes a **candidate set already retrieved** — ranking cannot invent posts never selected (same lesson as retrieval systems).
3. Light features on stubs (`ts`, author_id, optional engagement counters async) are enough to discuss; full ML ranker, ads auction, and session features are explicit non-goals unless the interviewer pulls you there.

If ranker is down: **fall back to chronology** — availability of a correct feed beats a dark home screen.

## Evaluation / Correctness

- Follow graph updates visible to fan-out planner within stated lag; unfollow stops new push within the same bound.
- Celebrity path never enqueues O(followers) push jobs — assert in integration tests and keep a runtime kill switch to pull-only.
- Home merge dedupes by `post_id` and respects mute/block/private on both push-derived and pull-derived candidates.
- Load tests: publish normal vs celebrity separately; home read QPS with merge cost, celebrity-pull count, and cache hit ratio reported as first-class metrics.
- Freshness metrics by cohort (normal push p95 time-to-appear vs celebrity pull discovery).
- Delete/unpublish: tombstone or scrub path meets stated visibility lag; cache invalidation covered in the same test.
- Chaos: pause fan-out workers and confirm publish API still accepts; confirm home read degrades to stale-but-correct rather than empty/error when cache is warm.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Celebrity treated as normal | Queue depth explosion / worker lag | Threshold guardrails; kill switch to pull-only |
| Stale home cache | Watermark / user complaints | Invalidate; shorten TTL; merge pull set |
| Hot partition user | Store latency on one user_id | Cache; shard; isolate |
| Ranker outage | Error rate | Fall back to chronology |
| Fan-out lag | Queue depth / freshness SLO burn | Autoscale workers; degrade freshness; shed non-critical jobs |
| Graph cache poison | Wrong follow set | Versioned cache; force rebuild |
| Delete lag | Still-visible unpublished | Accelerate scrub or strengthen read filter |

## Security

- Private accounts: only approved followers receive posts on push **and** see them on pull — dual-path authz or private posts leak through the cheaper path.
- Blocks/mutes enforced on merge (never trust client filters alone).
- Authz on home read — no IDOR across user timelines; cursor tokens must not encode another user’s id without server checks.
- Rate-limit publish and follow/unfollow to reduce graph churn attacks and fan-out storms (CSD-02 patterns).
- Unpublish / takedown must invalidate caches and author-recent pull caches, not only the post row — stale CDN/body hydration is a separate concern from timeline stub visibility.

## Cost / Latency

Primary trade-off: **precompute (storage + write amp)** vs **read merge CPU**.

- Push path spends write amp and storage to make normal home reads cheap — you pay at publish time for scroll latency later.
- Celebrity pull spends read CPU/IO on the small set of pull followees — usually fine if K celebrities followed per user is small (tens, not thousands).
- Cache home pages and author recent lists; pay for hydration on a separate path so timeline QPS stays metadata-cheap.
- Own freshness SLOs separately from read latency SLOs so ops know which lever to pull when users complain “feed is slow” vs “feed is stale.”
- Ranker CPU is optional tax: only run after candidate generation; under load, skip rank and return chronology before missing the read SLO.

## Scaling

**Breaks first:** (1) celebrity mistaken push, (2) fan-out queue lag, (3) timeline hot keys, (4) following-graph queries at read time, (5) cache stampedes after mass invalidation.

**Levers in order:**

1. Hybrid push/pull with enforced celebrity threshold + kill switch
2. Timeline and following-set caches
3. Async fan-out workers with chunked follower pages (CSD-08)
4. Shard timeline store by `user_id`
5. Separate post-hydration / media CDN from home metadata path
6. Ranker as optional plug-in with chronological fallback

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Push | Fast home for normals | Celebrity blow-up | Below threshold |
| Pull | Simple publish | Slow/variable reads | Tiny graphs / celebrities |
| Hybrid | Balanced at scale | Planner complexity | Default social scale |
| Tombstone deletes | Cheap write path | Read filters forever | High delete volume |
| Eager scrub deletes | Clean read | Huge jobs | Strict legal takedown |
| Ranker always-on | Engagement | Outage → empty feed if no fallback | Only with chrono fallback |
| Long N timeline | Deep scroll | Storage cost | Product-driven retention |

## Interview Discussion Points

1. **Q:** Draw push vs pull; where celebrity breaks push.  
   **Sketch:** Push costs O(followers) writes per post. At millions of followers that is minutes of worker drain and multi-tenant unfairness. Hybrid: push below threshold T, pull above T; defend T with write-budget math.

2. **Q:** What is stored in a materialized timeline row?  
   **Sketch:** `post_id`, `ts`, `author_id` (and maybe light rank features) — not full text or media blobs. Bodies hydrate from post service / CDN after the page returns.

3. **Q:** Unfollow / delete propagation?  
   **Sketch:** Unfollow stops future push; history keep-vs-scrub is product. Delete: tombstone filter-at-read (cheap) vs async scrub (strict). State lag SLO either way.

4. **Q:** Merge celebrity posts into a cached timeline?  
   **Sketch:** On read, load cached push segment + pull recent for celebrity followees; merge by ts/rank; dedupe `post_id`; watch cache pages that omit pull set.

5. **Q:** What consistency do users need for “fresh”?  
   **Sketch:** Seconds of lag usually OK; publish different SLOs for normal vs celebrity cohorts. Durability of the post row is stricter than timeline materialization lag.

6. **Q:** Difference from notification fan-out (CSD-05)?  
   **Sketch:** Notifications are event delivery per preference/channel with provider isolation. Feed is a scrollable materialized/merge view optimized for repeated home reads.

7. **Q:** Explicit non-goals for 45 minutes?  
   **Sketch:** Ads auction, stories/ephemeral, live video, full ML ranker feature store, cross-post recommendations — mention and park them.

8. **Q:** What breaks first if you skip hybrid?  
   **Sketch:** Celebrity publish storms fill the fan-out queue, delay normal users’ freshness, and hot-spot timeline writers — classic production outage pattern. Defend hybrid as an operational necessity, not optional polish.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Relational storage | [`ENG-07.01`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/01-Relational-Databases.md) | primary — posts/follows |
| Indexing | [`ENG-07.05`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/05-Indexing-Fundamentals.md) | primary — timeline keys |
| Coordination | [`ENG-10.07`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/07-Communication-and-Coordination-Between-Tasks.md) | primary — fan-out workers |
| Capacity | [`PROD-07.01`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md) | primary — amplification math |
| Request path | [`PROD-03.02`](../../../docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md) | primary — read path split |
| Schema / transactions / SLOs / telemetry | ENG-07.03, ENG-07.06, PROD-06.01, PROD-05.01 | supporting |

## Notes / Non-goals

- Not Instagram stories/media pipeline; not ads ranking.
- Sibling: [CSD-05](../CSD-05-notification-system/) notifications; [CSD-08](../CSD-08-async-job-queue-workers/) fan-out workers; GenAI feed-of-answers ≠ this problem ([SD-01](../SD-01-internal-rag-knowledge-assistant/)).
