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
estimated_time: 45-60 min
related_labs: []
interview_format: timed
research_basis: Twitter/X feed / news feed — SWE Helper, SystemRound, SysDesignPrep staple
---

# CSD-03 — News Feed Home Timeline

> **Mode:** design · Classic track · Timed interview (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`

## Problem / Users

Users follow creators and open a home timeline of recent posts. The system must feel fresh and fast even when some accounts have millions of followers (“celebrity problem”).

## Requirements

### Functional

- Publish post; followers eventually see it in home timeline.
- Home timeline read with pagination.
- Optional ranking (recency + simple signals)—keep ranking pluggable.
- Follow/unfollow updates future fan-out.

### Non-functional

- Timeline read p95 low hundreds of ms (defend number).
- Publish latency for normal users small; celebrity publish may be async.
- Durability of posts; timeline materialization can be eventually consistent if stated.

## Constraints and Assumptions

```text
Fan-out-on-write  → fast reads, expensive writes (celebrity blow-up)
Fan-out-on-read   → cheap writes, expensive reads
Hybrid            → push normal users, pull celebrities
```

## Architecture

```text
Publish API → Post service → Post store
                 ↓
            Fan-out worker (for non-celebrity)
                 → insert into follower timeline caches/stores
Home timeline API → read materialized timeline
                 → if celebrity follows: pull recent posts merge/rank
                 → cache user timeline
```

## Data / Retrieval

- `posts(user_id, post_id, ts, content_ref)`
- `followers` / `following` graph indexes
- `timeline(user_id, post_id, ts)` materialized rows or Redis lists
- Ranker inputs optional (likes) — don’t boil the ocean

## Model / LLM Layer

N/A (ranking ML is optional extension; not required).

## Tools / Orchestration

Async fan-out via queue/workers (CSD-08 patterns).

## Evaluation

- Correctness of follow graph updates.
- Load: publish by normal vs celebrity; home read QPS.
- Freshness: time-to-appear metrics by cohort.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Celebrity write storm | Queue lag | Hybrid pull path |
| Stale timeline | User complaints / watermark | Invalidate; repair job |
| Hot partition user | Store hot key | Shard; cache |
| Ranker outage | Errors | Fall back to recency |

## Security

- Private accounts / block lists enforced on fan-out and read merge.
- Authz on timeline reads.

## Cost / Latency

- Precomputation cost vs read latency — primary trade-off of this problem.
- Cache home timelines aggressively with careful invalidation.

## Scaling

- Breaks first: celebrity fan-out and graph queries.
- Levers: hybrid strategy, timeline cache, async workers, shard by user_id.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Fan-out on write | Fast home read | Celebrity amplification | Normal users |
| Fan-out on read | Simple publish | Slow/expensive reads | Tiny graphs |
| Hybrid | Balanced | Complexity | Real social scale |
| Heavy ranking | Engagement | Latency/cost | After basics work |

## Interview Discussion Points

1. Draw push vs pull and where celebrity breaks push.
2. What is stored in a materialized timeline row?
3. How do unfollow and deletes propagate?
4. How do you merge celebrity posts into a cached timeline?
5. What consistency do users actually need for “fresh”?
6. How is this different from a notification fan-out (CSD-05)?
7. What would you explicitly non-goal for a 45-minute interview?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| DB / indexing / coordination / capacity / queues | ENG-07.01, ENG-07.05, ENG-10.07, PROD-07.01, PROD-03.02 | primary |

## Notes / Non-goals

- Not full Instagram (stories, media pipeline). Not ads ranking.
- Classic sibling: CSD-05 notifications; GenAI sibling: SD-01 feed-of-answers is different problem.
