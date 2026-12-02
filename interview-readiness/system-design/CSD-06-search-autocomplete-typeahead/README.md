---
artifact_type: system-design
mode: design
sd_id: CSD-06
track: classic
title: Search Autocomplete Typeahead
domains: [ENG, RET, PROD]
canonical_lessons:
  primary: [ENG-07.05, RET-05.01, ENG-06.04, PROD-07.01, PROD-08.01]
  supporting: [ENG-07.01, RET-07.01, PROD-05.01, ENG-01.01]
  reference_only: [RET-06.01, ENG-03.01]
concepts_applied:
  - Prefix indexing and suggestion ranking
  - Ultra-low latency caching
  - Boundary vs full search / RAG
difficulty: intermediate
estimated_time: 45-60 min
related_labs: []
interview_format: timed
research_basis: Typeahead/autocomplete appears in common SD corpora as latency-critical prefix retrieval
---

# CSD-06 — Search Autocomplete / Typeahead

> **Mode:** design · Classic track · Timed interview (~45–60 min)  
> **Does not own concepts** · Canonical teaching remains in `docs/`

## Problem / Users

As the user types, show top suggestions within a tight latency budget. Suggestions may include popular queries, entity names, or recent user searches—without becoming a full search engine or RAG system.

## Requirements

### Functional

- Prefix query → ranked top-k suggestions.
- Update dictionary/index as content popularity changes.
- Optional personalization (recent searches) with privacy controls.

### Non-functional

- Extremely low latency (discuss p99 target, often <50–100ms end-to-end).
- High QPS; mostly read-heavy.
- Graceful empty results; never block typing UX.

## Constraints and Assumptions

```text
Typeahead ≠ document search ≠ RAG answer generation
Prefix retrieval is lexical-first; dense optional later
Personalization must not leak across users
```

## Architecture

```text
Client keystrokes (debounced) → Edge cache → Autocomplete service
  → Prefix index (trie / sorted terms / search engine completion)
  → Ranker (popularity, freshness, optional personal)
  → Response top-k
Async: logs → aggregation → rebuild popularity → index updater
```

## Data / Retrieval

- Term dictionary with prefix structures; postings of suggestion payloads.
- Popularity counters; time decay.
- Personal recent queries in per-user store with TTL.

## Model / LLM Layer

N/A for core. LLM rewrites are out of scope (would break latency). Dense retrieval is reference-only extension.

## Tools / Orchestration

Offline/nearline aggregation jobs (CSD-08).

## Evaluation

- Offline: suggestion quality judgments on prefixes.
- Online: latency histograms, empty rate, click-through on suggestions.
- Never claim ranking quality from latency wins alone.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Stale garbage suggestions | CTR / complaints | Faster rebuild; kill switch |
| Hot prefix stampede | Cache miss storms | Edge cache; singleflight |
| Personalization leak | Security review | Strict tenancy keys |
| Over-personalization | UX | Mix global + personal |

## Security

- Auth for personalization; anonymous global suggestions otherwise.
- Filter offensive terms; abuse of suggestion injection.

## Cost / Latency

- Precompute + cache dominate; avoid heavyweight ranking on every keystroke.
- Debounce client-side; limit fanout.

## Scaling

- Breaks first: hotspot prefixes and index memory.
- Levers: shard by prefix range, edge caches, approximate top popularity.

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Trie in memory | Fast | Memory | Bounded vocab |
| Search engine completion | Features | Ops weight | Large vocab |
| Personalized | Relevance | Privacy/complexity | Logged-in users |
| LLM suggestions | Fluent | Latency/cost | Not default typeahead |

## Interview Discussion Points

1. What data structure fits prefix query at your scale?
2. How do you keep p99 low under flash crowds?
3. How is typeahead different from RET full search / SD-01 RAG?
4. How do you refresh popularity without constant reindex?
5. Personalization vs privacy — design the boundary.
6. What metrics prove suggestions are useful?
7. When would you add dense retrieval to typeahead (and when not)?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Indexing / lexical / HTTP / capacity / latency | ENG-07.05, RET-05.01, ENG-06.04, PROD-07.01, PROD-08.01 | primary |

## Notes / Non-goals

- Not hybrid multimodal search product (SD-07). Not semantic answer engine.
