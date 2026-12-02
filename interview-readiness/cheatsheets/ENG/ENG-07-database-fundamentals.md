---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENG-07.01
  - ENG-07.02
  - ENG-07.03
  - ENG-07.04
  - ENG-07.05
  - ENG-07.06
  - ENG-07.07
  - ENG-07.08
  - ENG-07.09
  - ENG-07.10
  - ENG-07.README
concepts_recalled:
  - Relational model SQL and schema integrity
  - Indexing transactions and normalization
  - Query execution basics
  - NoSQL models and data modeling judgment
---

# Cheatsheet — ENG-07 Database Fundamentals

> **Mode:** compress · Does **not** own vector indexes (RET), ORM tutorials, or distributed DB ops

## Chapter

`ENG-07` — Database Fundamentals

## Core Definition

- **Relational model:** data in tables/relations with typed columns; relationships via keys.
- **SQL:** declare what to retrieve/modify; engine chooses how (within limits).
- **Integrity:** primary/foreign keys and constraints prevent invalid states.
- **Index:** accelerate access paths; costs write overhead and storage.
- **Transaction + ACID:** group operations into atomic units with consistency/isolation/durability guarantees (as provided by the engine).
- **Normalization:** reduce redundancy/anomalies; may trade join cost/complexity.
- **NoSQL models:** document/key-value/column/graph-style trade-offs vs relational assumptions.

## Mental Model

```text
Requirements → conceptual/logical/physical model
  → schema + constraints
  → queries (SQL) + indexes
  → transactions under concurrency
  → engine plans/executes
Choose model (relational vs NoSQL) from access patterns & integrity needs
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Schema design vs query syntax | Structure/integrity ≠ memorizing SELECT |
| Index benefit vs write cost | Faster reads can slow writes |
| Normalization vs denormalization | Anomaly control vs read/join cost |
| Transaction isolation vs “no races forever” | Isolation levels still allow anomalies |
| Relational DB vs vector/retrieval indexes | ENG-07 storage fundamentals ≠ RET-04/06 |
| App data model vs enterprise data governance | Modeling judgment ≠ ENT-05 policy |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| More indexes | Faster selective reads | Write amplification; wrong indexes unused |
| Higher normal form | Less redundancy | More joins; complex writes |
| Strong transactional boundaries | Safer multi-step updates | Contention/latency |
| Document/NoSQL flexibility | Evolving shapes, scale patterns | Weaker cross-entity integrity unless app-enforced |
| Denormalized read models | Fast reads | Sync/consistency burden |

## Common Failure Modes

- Missing constraints → orphan/invalid data
- Over-indexing or indexing wrong columns → slow writes, no read win
- Ignoring transaction boundaries under concurrent updates
- Treating ORMs/auto-migrations as a substitute for schema thinking
- Choosing NoSQL “for scale” without access-pattern evidence
- Confusing DB indexes with ANN/vector search indexes (RET)

## Interview Traps

- “Normalization is always better”
- “ACID means no concurrency bugs”
- “NoSQL means no schema and no integrity concerns”
- Equating SQL skill with database engineering judgment

## High-Value Interview Questions

1. When would you add an index, and what do you measure after?
2. What anomalies does normalization reduce, and when might you denormalize?
3. How do you choose relational vs a document model for a workload?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Relational model / SQL | [`01-Relational-Databases.md`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/01-Relational-Databases.md) · [`02-SQL-Fundamentals.md`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/02-SQL-Fundamentals.md) | Compressed |
| Schema / keys | [`03-Schema-Design.md`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/03-Schema-Design.md) · [`04-Keys-and-Constraints.md`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/04-Keys-and-Constraints.md) | Compressed |
| Indexes / transactions / normalization | [`05-Indexing-Fundamentals.md`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/05-Indexing-Fundamentals.md) · [`06-Transactions.md`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/06-Transactions.md) · [`07-Database-Normalization.md`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/07-Database-Normalization.md) | Compressed |
| Execution / NoSQL / modeling | [`08-Query-Execution-Basics.md`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/08-Query-Execution-Basics.md) · [`09-Introduction-to-NoSQL.md`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/09-Introduction-to-NoSQL.md) · [`10-Data-Modeling.md`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/10-Data-Modeling.md) | Compressed |
| Scope | [`docs/01-ENG/ENG-07-Database-Fundamentals/README.md`](../../../docs/01-ENG/ENG-07-Database-Fundamentals/README.md) | Boundaries |

## Notes

- Vector/ANN retrieval indexes → RET. Agent state persistence uses DB concepts but agent architecture → AGT. Production data access patterns deepen in PROD; governance in ENT-05.
