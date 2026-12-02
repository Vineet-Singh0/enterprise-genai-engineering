---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - RET-07.01
  - RET-07.02
  - RET-07.03
  - RET-07.README
concepts_recalled:
  - Query normalization, rewriting, expansion, decomposition, routing
  - Metadata filters and structured constraints
  - Filter execution, empty results, and query diagnostics
---

# Cheatsheet — RET-07 Query Processing & Metadata Constraints

> **Mode:** compress · Does **not** own retriever mechanics (RET-05/06), fusion (RET-08), general diagnostics (RET-11), or enterprise authorization policy (ENT)

## Chapter

`RET-07` — Query Processing and Metadata Constraints

## Core Definition

- **Normalization:** standardize representation. **Rewriting:** same need, retrieval-friendly form. **Expansion:** add alternative terms to broaden discovery.
- **Decomposition vs multi-query:** decomposition splits distinct evidence needs; multi-query rephrases one need.
- **Routing:** select a retrieval method/source for the request (not agent planning).
- **Hard constraint:** eligibility condition (tenant, environment). **Preference:** influences ordering among eligible results.
- **Pre-/post-filtering:** constraint applied during candidate search vs after.

## Mental Model

```text
Original query (kept) → intent + constraints → needed transforms only
→ method/source routing → validated retrieval request
→ trusted scope + mandatory predicates on EVERY path → results
Empty? → execution ok? predicate correct? data/index state? discovery limit? downstream?
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Original query vs processed form | Original anchors validation and fallback |
| Rewrite vs expansion | Rewrite keeps meaning; expansion broadens |
| Hard constraint vs preference | Turning "prefer recent" into a filter changes the request |
| Constraint correctness vs candidate completeness vs ranking | All returned records can pass a filter and still miss eligible ones |
| Empty result vs defect | Genuine absence is valid; so is an unreported failure |
| Text retrieval vs structured query | Counts and exact lookups need the authoritative structured source |
| Trusted access scope vs user/model-supplied filters | A model must not decide tenant or authorization |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Expansion / multi-query | Vocabulary coverage | Drift, duplicates, cost |
| Pre-filtering | Better use of candidate budget | Engine-dependent behavior; recall |
| Post-filtering | Simple, broad candidate generation | Too few eligible results |
| HyDE / iterative retrieval | Bridges query–document gap, fills gaps | Cost, hallucinated hypothesis, unbounded loops |
| Fallback on empty | Helpfulness | Silently weakening constraints |

## Common Failure Modes

- Rewrite drops negation, version, time range, or invents a cause
- Lowercasing/punctuation stripping breaks identifiers or versions
- Filter field/type mismatch (`environment` vs `deployment_environment`); timezone or boundary errors
- One retrieval branch omits the filter; fusion reintroduces ineligible records
- Removing filters "until something returns"
- Logging raw sensitive queries and metadata; timeouts coerced into empty lists

## Interview Traps

- “Empty results mean the filter is too strict — relax it”
- “Post-filtered results are the global top-k eligible”
- “LLM-generated filters are trusted”
- Using semantic search to answer an exact count

## High-Value Interview Questions

1. How do you validate a model-generated query rewrite?
2. How do you diagnose a filtered query that returns nothing?
3. What distinguishes a hard constraint from a preference?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Query transformation | [`docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/01-Query-Normalization-Rewriting-and-Expansion.md`](../../../docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/01-Query-Normalization-Rewriting-and-Expansion.md) | Compressed |
| Metadata filters & constraints | [`docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/02-Metadata-Filters-and-Structured-Constraints.md`](../../../docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/02-Metadata-Filters-and-Structured-Constraints.md) | Compressed |
| Execution, empties, diagnostics | [`docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/03-Filter-Execution-Empty-Results-and-Query-Diagnostics.md`](../../../docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/03-Filter-Execution-Empty-Results-and-Query-Diagnostics.md) | Compressed |
| Scope boundaries | [`docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/README.md`](../../../docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/README.md) | Boundaries |

## Notes

- Lexical/dense → RET-05/06. Fusion → RET-08. General failure diagnosis → RET-11. Agent planning → AGT. Enterprise authorization policy → ENT.
