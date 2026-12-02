---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - RET-03.01
  - RET-03.02
  - RET-03.03
  - RET-03.README
concepts_recalled:
  - Retrieval granularity and chunking objectives
  - Chunking strategies, boundaries, and overlap
  - Structure and context preservation, chunk comparison
---

# Cheatsheet — RET-03 Chunking & Document Structure

> **Mode:** compress · Does **not** own extraction, index structures, retrieval methods, or evaluation metrics

## Chapter

`RET-03` — Chunking and Document Structure

## Core Definition

- **Retrieval unit:** the portion of a document treated as the item to retrieve. **Granularity:** how much detail each unit holds.
- **Chunking objective:** an explicit statement of what a suitable unit must preserve, set *before* picking a splitter.
- **Strategies:** fixed-size, token/character-based (size measurement), recursive (separator hierarchy), structure-aware, semantic.
- **Overlap:** repeated text across adjacent chunks to soften some boundary loss.
- **Context preservation:** self-contained, context-enriched (e.g., heading path), or relationship-associated (parent link).

## Mental Model

```text
Information needs → minimum useful unit + required context + hard limits
→ choose strategy → set boundaries/overlap/fallbacks
→ preserve structure (headings, tables, lists, code, procedures)
→ inspect same-source outputs across comparison dimensions
```

No universal best size or strategy.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Size compliance vs contextual quality | Every chunk can fit the limit and still split a condition from its action |
| Size measurement vs boundary selection | Token counting does not decide where meaning ends |
| Overlap vs good boundaries | Overlap cannot repair a wrong boundary or lost structure |
| Self-contained vs relationship-linked context | Parent IDs help only if the consumer resolves them |
| Chunk inspection vs retrieval evaluation | Inspection checks unit quality; effectiveness claims belong to RET-10 |
| Chunking (RET-03) vs extraction/indexing | Extraction is RET-02; searchable representations are RET-04 |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Smaller units | Focus | Separated prerequisites and qualifiers |
| Larger units | Context | Mixed topics, harder to isolate evidence, size limits |
| More overlap | Fewer boundary losses | Storage cost, near-duplicate results |
| Semantic chunking | Works without reliable structure | Complexity, unstable boundaries |
| Heading-path enrichment | Orientation | Cost; may not resolve ambiguity |

## Common Failure Modes

- Splitting numbered procedures into individually readable but dependent steps
- Row-level table chunks without column headers
- Raising overlap before diagnosing the boundary problem
- Copying whole parent sections into every chunk
- Trusting a splitter's name instead of its actual separator/fallback behavior
- Equating a tidy, uniform chunk set with a good one

## Interview Traps

- “Smaller chunks are always more precise”
- “Always use 512 tokens with 10% overlap”
- “Semantic chunking is automatically better”
- Declaring victory from chunk lengths or averages

## High-Value Interview Questions

1. Why can a chunk contain every original word and still lose context?
2. When is a parent-relationship better than copying context?
3. What evidence would you request before increasing overlap?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Granularity & objectives | [`docs/04-RET/RET-03-Chunking-and-Document-Structure/01-Retrieval-Granularity-and-Chunking-Objectives.md`](../../../docs/04-RET/RET-03-Chunking-and-Document-Structure/01-Retrieval-Granularity-and-Chunking-Objectives.md) | Compressed |
| Strategies & boundaries | [`docs/04-RET/RET-03-Chunking-and-Document-Structure/02-Chunking-Strategies-and-Boundaries.md`](../../../docs/04-RET/RET-03-Chunking-and-Document-Structure/02-Chunking-Strategies-and-Boundaries.md) | Compressed |
| Structure, context, comparison | [`docs/04-RET/RET-03-Chunking-and-Document-Structure/03-Structure-Context-Preservation-and-Chunk-Comparison.md`](../../../docs/04-RET/RET-03-Chunking-and-Document-Structure/03-Structure-Context-Preservation-and-Chunk-Comparison.md) | Compressed |
| Scope boundaries | [`docs/04-RET/RET-03-Chunking-and-Document-Structure/README.md`](../../../docs/04-RET/RET-03-Chunking-and-Document-Structure/README.md) | Boundaries |

## Notes

- Document preparation → RET-02. Indexing → RET-04. Retrieval methods → RET-05/06. Formal evaluation → RET-10. Chunk-related root cause across stages → RET-11.
