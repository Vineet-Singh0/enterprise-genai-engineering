---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - RET-01.01
  - RET-01.02
  - RET-01.03
  - RET-01.README
concepts_recalled:
  - Information needs, queries, corpus, and retrieval units
  - Relevance and retrieval success criteria
  - Retrieval pipeline and system boundaries
---

# Cheatsheet — RET-01 Retrieval Problem Formulation & System Fundamentals

> **Mode:** compress · Does **not** own ingestion, chunking, retrieval algorithms, or formal metrics

## Chapter

`RET-01` — Retrieval Problem Formulation and System Fundamentals

## Core Definition

- **Information need:** what the user must find out to complete a task; the **query** is only one expression of it.
- **Corpus:** the defined, permitted collection retrieval can draw evidence from. If evidence is outside it, no algorithm can find it.
- **Retrieval unit vs candidate:** the unit is what gets searched/returned (document, section, passage, record); a candidate is surfaced as a *potential* result, not a relevant one.
- **Relevance:** usefulness for the user's task in context. **Similarity** is a signal; it does not prove relevance.
- **Success criteria:** task-specific, observable conditions defined *before* comparing methods.

## Mental Model

```text
Task → information need → representative queries
→ corpus scope → retrieval unit → expected evidence
→ relevance criteria → acceptance conditions → retrieval boundary
```

Query prep → candidate retrieval → ranking/selection → result delivery (logical stages, not necessarily services).

## Key Distinctions

| Keep separate | Why |
|---|---|
| Information need vs query text | Query can be vague, ambiguous, or use different vocabulary |
| Document vs retrieval unit | A guide is the source; a passage may be the result |
| Candidate vs relevant result | Credential *creation* docs can match a *rotation* query |
| Similarity vs relevance | An outdated procedure can score high and still fail the task |
| Retrieval success vs answer success | Good evidence can still yield a bad generated answer |
| Problem spec (RET-01) vs eval methodology (RET-10) | Precision/recall are named here; metrics and experiments live in RET-10 |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Return more candidates | Recall / coverage | Noise, user filtering burden |
| Return fewer candidates | Precision | Missed evidence |
| Strict authority/version criteria | Safe operational answers | Fewer eligible results |
| Broad corpus scope | More coverage | Unreviewed or irrelevant sources |

Right balance depends on the task: support assistant vs exploratory research.

## Common Failure Modes

- Choosing an algorithm before specifying the problem
- Blaming search when evidence is absent from the corpus
- Vague success ("return good documents") that cannot guide decisions
- Ignoring authority, version, or environment applicability
- Treating a poor generated answer as proof retrieval failed (or the reverse)
- No defined behavior when the corpus has no suitable evidence

## Interview Traps

- “Relevance = keyword overlap or embedding similarity”
- “Query and information need are the same thing”
- “Retrieval worked because it returned results”
- Jumping to vectors/rerankers before defining success

## High-Value Interview Questions

1. Why is a query not a complete description of an information need?
2. How do you diagnose which component owns a bad RAG answer?
3. What belongs in a retrieval problem specification?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Information needs & objects | [`docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/01-Retrieval-Problems-and-Information-Needs.md`](../../../docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/01-Retrieval-Problems-and-Information-Needs.md) | Compressed |
| Relevance & success criteria | [`docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/02-Relevance-and-Retrieval-Success-Criteria.md`](../../../docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/02-Relevance-and-Retrieval-Success-Criteria.md) | Compressed |
| Pipeline & boundaries | [`docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/03-Retrieval-Pipeline-and-System-Boundaries.md`](../../../docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/03-Retrieval-Pipeline-and-System-Boundaries.md) | Compressed |
| Scope boundaries | [`docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/README.md`](../../../docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/README.md) | Boundaries |

## Notes

- Ingestion → RET-02. Chunking → RET-03. Indexing → RET-04. Lexical/dense → RET-05/06. Metrics and experiments → RET-10. Diagnostics → RET-11.
