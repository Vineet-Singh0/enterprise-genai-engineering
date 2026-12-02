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
estimated_time: 60-90 min
related_labs: []
interview_format: timed
research_basis: Typeahead/autocomplete appears in common SD corpora as latency-critical prefix retrieval
---

# CSD-06 — Search Autocomplete / Typeahead

> **Mode:** design · Classic track · Learning pack (~60–90 min study / ~45–60 min mock)  
> **Goal:** learn ultra-low-latency prefix suggestion — **not** a mini RAG system  
> **Canonical theory** remains in `docs/` · This pack owns the *scenario design*

## Problem / Users

As the user types in a search box, show top-N query suggestions within a tight latency budget so the UI feels instant. Suggestions come from historical popular queries and/or a document title corpus — not full document retrieval with an LLM.

**Why this is a staple interview:** under a “simple” product (dropdown as you type) you must design prefix data structures, aggressive caching, typing-driven QPS, ranking without becoming search/RAG, and graceful degrade when the index or personalization path fails.

## Clarify with the interviewer

1. Suggest queries, documents/titles, or both?
2. Personalization required?
3. Languages / typos / fuzzy match?
4. Index freshness (minutes vs hours)?
5. Abuse / banned terms filtering?
6. Traffic: QPS at peak typing?

**Assumptions:** query suggestions from popular search logs + optional title prefixes; light popularity ranking; fuzzy optional v2; personalization thin; **not** embedding RAG ([SD-01](../SD-01-internal-rag-knowledge-assistant/)).

**State aloud:** exact prefix first; client debounce is in scope; empty/cache-miss returns empty or soft fallback — never block the box on full search.

## Requirements

### Functional

- Given prefix string, return top-N suggestions quickly.
- Update index as new popular queries / titles appear.
- Filter banned terms; optional personalization boost.
- Support normalize rules (casefold, unicode) consistently between index build and query.
- Optional: separate suggestion `type` (query vs title) so the UI can group.

### Non-functional

| Concern | Target |
|---|---|
| Latency | Often &lt; 50–100ms p95 end-to-end (defend) |
| Availability | Degrade to empty/cached rather than slow full search |
| Freshness | New viral queries appear within stated window |
| Cost | Typing creates *many* requests — cache aggressively |
| Correctness | Banned / private titles never leak across ACL |

## Capacity estimation

Use interview assumptions; show the method. Label every number as an assumption, not a measured benchmark.

```text
Assume (state aloud):
  10k concurrent search-box users typing at peak
  Keystroke interval ~200ms; client debounce 75ms → effective suggest
    requests ≈ 1 per ~200–300ms of active typing (not 1 per raw key)
  Active typing fraction: if 10k users, ~30% mid-query → 3k active
  3k active × ~4 suggests/s ≈ 12k QPS baseline
  Peak “sale / launch” typing → 2–4× → ~25k–50k suggest QPS

Result payload:
  8 suggestions × ~80B text+score ≈ 1KB JSON → at 50k QPS ≈ 50 MB/s
  Bandwidth rarely the bottleneck; fanout + index + cache is.

Prefix length mix (typical):
  len 1–2: huge fan-in, tiny diversity → must be precompute + edge cache
  len 3–5: majority of useful suggests
  len 6+: lower QPS, more unique prefixes → live structure OK

Index / memory (order-of-magnitude):
  10M unique query strings; avg 20 chars ≈ 200MB raw strings
  Trie/radix with shared prefixes: often 2–5× raw with pointers/scores
  → plan ~1–4GB hot dictionary per replica before sharding
  Precompute top-8 for all prefixes of length ≤ 3 over alphabet:
    if only a–z + digits + space trimmed: still millions of keys —
    usually precompute *observed* head prefixes from logs, not full cartesian

Cache:
  Working set of hot prefixes (head of Zipf) may be tens of thousands of keys
  Short TTL (1–30s) on ultra-hot single-char prefixes; longer on tail
```

**Interview move:** always size *typing QPS after debounce* and *head-prefix memory/cache*, not only “we have a trie.” Single-letter prefixes break naive designs first.

## API / Interface

```text
GET /suggest?q=pre&limit=8
  → { suggestions: [{ text, score, type }] }

Admin/index:
  POST /index/rebuild  (internal)
  stream of query-log aggregates → indexer
```

Client **debounces** (e.g. 50–100ms) and cancels in-flight requests on new keystrokes. Prefer HTTP/2 or connection reuse so TLS handshake does not dominate the 50–100ms budget.

Optional: `GET /suggest?q=…&session=` for light personalization; never block global path on session store latency.

## Constraints and Assumptions

**Hard:** latency SLO beats perfect ranking; must not become full search/RAG; banned/ACL filtering is mandatory when titles are ACL’d.  
**Soft:** exact prefix first; fuzzy later; personalization is a boost, not a hard dependency.

## Architecture

```text
Client (debounce + cancel) → Edge/API → Suggest service
                                  ├─ cache key = normalize(prefix)
                                  ├─ prefix index lookup (top candidates)
                                  ├─ rank / filter banned
                                  └─ return top-N

Async: query logs → aggregate → indexer → prefix structures (+ cache warm)
```

**Trust boundaries:** suggest is mostly public or session-scoped; personalization and private-title indexes require auth; admin rebuild is privileged; banned-term filter sits after candidate gen *and* at index build.

**State:** durable source is aggregated query/title corpus + banned list; prefix structures and caches are derived; personalization store is optional and failure-isolated.

## Hot path

**Suggest (must stay under the latency budget):**

1. Parse `q`; reject empty, whitespace-only, or over-long prefixes (e.g. &gt; 64–128 chars).
2. Normalize: casefold, unicode NFKC (or stated policy), trim; strip control chars.
3. Optional: early exit for prefixes that only match banned stems (cheap deny list).
4. Build cache key = `suggest:v{schema}:{lang}:{normalized_prefix}:{limit}`.
5. Cache lookup; on hit return (still apply kill-switch banned filter if list can change faster than TTL).
6. On miss: lookup prefix index for a **bounded** candidate set (e.g. 30–100), not unbounded walk.
7. Rank by popularity (+ time decay + optional tiny personalization boost).
8. Filter banned / ACL-unsafe titles; take top-N.
9. Fill cache with TTL chosen by prefix length (shorter for head); return.
10. Emit metrics: latency, hit/miss, candidate count, empty rate — never sync-write click logs on this path.

**Index update (async):** aggregate logs → merge into dictionary → blue/green swap or incremental update → optional cache warm for top head prefixes.

## Data model

```text
suggestion_dict(text, type, score, updated_at)
prefix_index: structure mapping prefix → top candidates
OR sorted keys / ngram tables for reverse indexes
banned_terms
optional: user_recent_queries(user_id, texts) for boost
```

Indexes: point/prefix lookup only on the hot path — never “run full search and truncate.” For Redis-style popularity: `ZSET prefix:{p}` members = suggestions, score = popularity — with key cardinality discipline (head only).

## Deep dive — Prefix data structures

| Structure | Gains | Risks | When |
|---|---|---|---|
| Trie / radix tree | Fast prefix walk | Memory; ops complexity | In-memory hot set |
| Sorted set (score members) | Popular top-N easy | Redis/etc. comparison; key explosion per prefix | Popular query typeahead |
| Inverted prefix / edge n-grams | Fits general search engines | Heavier than pure trie | Already have search cluster |
| Finite automaton / DAWG | Compact | Build complexity | Huge dictionaries |
| Precomputed top-N map | Ultra-fast GET | Storage; rebuild cost | Head prefixes (len ≤ 2–3) |

**Hybrid that interviews like:** precompute top-N for head prefixes (high QPS, low diversity); live trie/sorted structure for mid/tail prefixes; never put the entire product on Elasticsearch edge n-grams unless you already own that cluster and can meet the latency SLO.

**Memory sketch (defend aloud):** 10M strings × ~20B ≈ 200MB raw; trie nodes often dominate — quote a 2–5× overhead assumption and size RAM replicas with headroom. If memory blows up, shard by first character / prefix range and keep the hot shard heavily cached at the edge.

**Interview move:** compare trie vs “precomputed top suggestions per prefix” for head queries; don’t jump to a search-engine brand as the whole design.

## Deep dive — Ranking boundary

- Primary signal: historical frequency and/or success rate (suggestion clicked → search completed).
- Time decay: viral queries need a recency component so yesterday’s meme does not forever dominate `a`.
- Personalization: boost user’s recent searches or category affinity — keep the feature small and **failure-isolated** (timeout → global ranking).
- Diversity: avoid eight near-duplicate strings (`iphone 15`, `iphone15`, …) — light dedupe/stemming at rank time.
- Full semantic retrieval / embeddings = **different product** (reference RET-06 / SD-01); only mention as non-goal unless interviewer asks for hybrid.
- Fuzzy / typo tolerance: edit-distance or phonetic on a **bounded** candidate set after exact miss — never as the default first hop if latency is tight.

**Boundary sentence to say:** “Typeahead returns *query strings to try*; search/RAG returns *documents or answers*. Same box UI does not mean same system.”

## Deep dive — Freshness and typing load

- Offline (or nearline) aggregate of search logs → rebuild or incremental update of prefix structures.
- Freshness SLO example to defend: new viral query visible in suggests within 5–15 minutes for head traffic; titles may lag on a separate indexer.
- Cache TTLs: short for head prefixes (`a`, `ap`, …) that are huge QPS and change often; longer for rare long prefixes.
- Request coalescing / singleflight for identical in-flight prefixes on miss — typing storms amplify stampedes.
- Always debounce + cancel on client — cheapest QPS win; server still must survive clients that ignore debounce.
- Blue/green index swap: keep serving old index until new is warm; avoid lock-the-world rebuild under peak typing.
- Warm path: after swap, optionally prefetch top head-prefix cache keys so the first post-deploy minute does not miss-storm the origin.

## Evaluation / Correctness

- Latency histograms under typing QPS (p50/p95/p99), split by prefix length.
- Offline: suggestion hit-rate (user picks a suggestion) and “useful prefix coverage.”
- Freshness: time until a synthetic new popular query appears in `/suggest`.
- Correctness: banned terms never returned; ACL’d titles never cross tenants.
- Chaos: index reload / cache flush without latency cliff; personalization store kill → still global suggests.

## Failure Modes

| Failure | Detect | First response |
|---|---|---|
| Index rebuild hot swap spike | p99 | Blue/green index; keep old |
| Cache stampedes on head prefixes | Origin QPS | Longer TTL; singleflight; precompute |
| Banned term leak | Reports | Filter layer + kill list; purge cache |
| Personalization store down | Errors / latency | Fall back to global popularity |
| Becoming full search | Scope creep | Hard non-goal; separate API |
| Empty suggests for common prefix | Empty rate | Check index health; warm cache; degrade message |

## Security

- Auth optional for global suggest; personalization requires auth.
- Rate-limit abusive prefix floods ([CSD-02](../CSD-02-distributed-rate-limiter/)).
- Never suggest private document titles across ACL boundaries if titles are ACL’d — filter at index build and again at serve if ACLs can change faster than rebuild.
- Log prefixes carefully (PII in typed queries); retention limits on suggest logs.
- Abuse: prefix scanners and banned-term probing — rate limits + monitoring on sensitive stems.

## Cost / Latency

- Memory for prefix structures dominates CapEx/OpEx for the suggest tier.
- CPU on rank is secondary if candidate set is bounded (e.g. fetch 50 → return 8).
- Edge/API CPU and cache hit ratio dominate the latency budget more than fancy rankers.
- Typing QPS makes “one Redis round-trip + tiny payload” the design center; avoid fan-out to multiple remote systems on the default path.

## Scaling

**Breaks first:** head-prefix QPS; giant tries; synchronous rebuilds; personalization on the critical path.  
**Levers (in order):**

1. Client debounce + cancel
2. Edge / CDN-style cache for head prefixes
3. Precompute top-N for head; live structure for tail
4. Shard dictionary by prefix range; replicate hot shards
5. Isolate personalization; fail open to global
6. Separate suggest cluster from full search cluster

## Trade-offs

| Option | Gains | Risks | When |
|---|---|---|---|
| Precompute top-N per prefix | Ultra fast | Storage; stale | Head traffic |
| Live trie walk | Flexible | Memory/CPU | Tail prefixes |
| Fuzzy / typo | UX | Latency/complexity | After exact works |
| Embedding suggest | Semantic | Cost/latency; RAG confusion | Rarely for classic typeahead |
| Titles in same index | Richer UX | ACL complexity | Only with ACL-safe build |
| Long cache TTL | Cheap hits | Stale / banned linger | Pair with kill-list filter |

## Interview Discussion Points

1. **Q:** Why debounce?  
   **Sketch:** cut QPS by collapsing keystrokes; UX still feels live; cheapest scaling tool before any server work.

2. **Q:** Trie vs sorted-set popularity?  
   **Sketch:** trie generalizes arbitrary prefixes; sorted sets excel at top popular completions per prefix key — hybrid is common (precompute head, structure for tail).

3. **Q:** How is this not RAG?  
   **Sketch:** no evidence pack into an LLM; prefix suggestion ≠ answer generation; different latency and correctness bar ([SD-01](../SD-01-internal-rag-knowledge-assistant/)).

4. **Q:** Personalization failure mode?  
   **Sketch:** time-box the boost lookup; degrade to global popularity; never fail the whole suggest path.

5. **Q:** Banned terms?  
   **Sketch:** exclude at index build; filter again after candidate gen; support emergency kill list that bypasses cache TTL.

6. **Q:** What breaks at scale first?  
   **Sketch:** single-letter / short prefixes; solve with edge cache + precompute top-N + singleflight on miss.

7. **Q:** Non-goals?  
   **Sketch:** full-text search page results, vector KNN, LLM query rewriting — separate systems/APIs if needed.

8. **Q:** How do you size memory for the dictionary?  
   **Sketch:** unique strings × avg length + structure overhead (state 2–5×); shard by prefix if one replica cannot hold the hot set; always call out head vs tail separately.

## Canonical Lessons

| Concept | Canonical Lesson | How this pack uses it |
|---|---|---|
| Indexing | [`ENG-07.05`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/05-Indexing-Fundamentals.md) | primary — prefix structures |
| Lexical retrieval | [`RET-05.01`](../../../docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/01-Term-Matching-and-Inverted-Indexes.md) | primary — lexical/prefix mindset |
| HTTP | [`ENG-06.04`](../../../docs/01-ENG/ENG-06-Networking-Fundamentals/04-HTTP-Fundamentals.md) | primary — suggest API |
| Capacity | [`PROD-07.01`](../../../docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md) | primary — typing QPS |
| Perf/cost | [`PROD-08.01`](../../../docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/01-AI-Latency-Throughput-and-Performance-Analysis.md) | primary — cache/debounce |
| Storage / query constraints / telemetry / CS foundations | ENG-07.01, RET-07.01, PROD-05.01, ENG-01.01 | supporting |

## Notes / Non-goals

- Explicitly **not** [SD-01](../SD-01-internal-rag-knowledge-assistant/) or dense retrieval deep dive ([RET-06](../../../docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/README.md) reference only).
- Sibling: [CSD-07](../CSD-07-distributed-cache/) for suggest cache; [CSD-02](../CSD-02-distributed-rate-limiter/) for abuse.
