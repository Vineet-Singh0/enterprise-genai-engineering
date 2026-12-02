---
artifact_type: interview-question-set
mode: test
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
concepts_tested:
  - Relational model SQL and schema integrity
  - Indexing transactions and normalization
  - Query execution basics
  - NoSQL models and data modeling judgment
---

# Interview Set — Database Fundamentals (ENG-07)

> **Mode:** test · Canonical teaching remains in ENG-07  
> Vector/retrieval indexes (RET) and enterprise data governance (ENT-05) are referenced only.

## Source Note

- **Adapted / deepened** from ENG-07 curriculum themes and interview-style reasoning.
- **New IR framing** for RET boundary and modeling judgment.

---

## Q1 — Definition

### Question
What does the relational model organize, and why do keys/constraints matter beyond “having tables”?

### Expected Answer
Relational systems organize data into relations (tables) with typed attributes. Keys identify rows; foreign keys and constraints enforce integrity so invalid relationships/states are rejected. Tables without integrity rules are just storage, not a reliable data model.

### What the Interviewer Is Testing
Model vs spreadsheet thinking.

### Common Weak Answer
“Relational means we use SQL.”

### Canonical Lesson
- ID: `ENG-07.01` / `ENG-07.04`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/01-Relational-Databases.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why is schema design a different skill from writing SQL queries?

### Expected Answer
Schema design translates requirements into structures, relationships, and integrity rules that constrain future queries and anomalies. SQL retrieves/modifies data within that structure. Clever queries cannot permanently fix a model that cannot represent the business rules safely.

### What the Interviewer Is Testing
Design vs query syntax.

### Common Weak Answer
Equating database skill with memorizing JOIN syntax.

### Canonical Lesson
- ID: `ENG-07.03`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/03-Schema-Design.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q3 — Trade-off

### Question
When would you add an index, and what risks make that decision inappropriate?

### Expected Answer
Add indexes to accelerate selective, frequent access paths justified by measured slow queries. Inappropriate when writes dominate, indexes aren’t used by plans, or you index low-selectivity columns hoping for magic. Indexes cost storage and slow writes; validate with explain/plans and workload evidence.

### What the Interviewer Is Testing
Index economics.

### Common Weak Answer
“Index every column used in WHERE.”

### Canonical Lesson
- ID: `ENG-07.05`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/05-Indexing-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q4 — Definition

### Question
What problem do transactions and ACID properties address that single-statement intuition misses?

### Expected Answer
Multi-step updates must succeed or fail as a unit under concurrency. ACID describes atomicity, consistency, isolation, and durability guarantees provided by the engine (with isolation-level nuances). Without transactions, partial updates and racey interleaving corrupt state.

### What the Interviewer Is Testing
Why transactions exist.

### Common Weak Answer
“ACID means the database never has bugs.”

### Canonical Lesson
- ID: `ENG-07.06`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/06-Transactions.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q5 — Comparison

### Question
What anomalies does normalization reduce, and when might controlled denormalization be justified?

### Expected Answer
Normalization reduces redundancy and update/insert/delete anomalies by structuring dependencies. Denormalization may be justified for read-heavy paths where join cost dominates and the team accepts sync/consistency complexity. It is a measured trade-off, not a default.

### What the Interviewer Is Testing
Normalization judgment.

### Common Weak Answer
“Always normalize to the highest form” or “always denormalize for performance.”

### Canonical Lesson
- ID: `ENG-07.07`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/07-Database-Normalization.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q6 — How

### Question
At a high level, what happens between submitting SQL and getting rows back, and why should engineers care about execution strategies?

### Expected Answer
The engine parses/analyzes the statement, considers available access paths (scans/indexes/joins), chooses a plan, and executes it. Two semantically identical queries can differ hugely in cost. Engineers use this to interpret slow queries and index usefulness—not to reimplement optimizers.

### What the Interviewer Is Testing
Query execution awareness.

### Common Weak Answer
“SQL is declarative so performance is the database’s problem only.”

### Canonical Lesson
- ID: `ENG-07.08`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/08-Query-Execution-Basics.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q7 — Trade-off

### Question
How do you decide between a relational model and a document-oriented NoSQL model for an application workload?

### Expected Answer
Prefer relational when cross-entity integrity, ad hoc joins, and transactional multi-row updates dominate. Prefer document models when aggregate-oriented access, flexible evolving shapes, and horizontal patterns fit—and the app can own consistency the DB won’t. Decide from access patterns and integrity needs, not slogans.

### What the Interviewer Is Testing
Model selection judgment.

### Common Weak Answer
“NoSQL for scale, SQL for everything else.”

### Canonical Lesson
- ID: `ENG-07.09` / `ENG-07.10`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/09-Introduction-to-NoSQL.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q8 — Scenario

### Question
Two concurrent requests debit the same account balance without a proper transaction boundary. What goes wrong, and what ENG-07 controls are relevant?

### Expected Answer
Lost updates / inconsistent balances from interleaved reads/writes. Use transactional boundaries and appropriate isolation, plus constraints that encode invariants where possible. Application retries must respect idempotency of the business operation.

### What the Interviewer Is Testing
Concurrency + transactions.

### Common Weak Answer
“Just use a faster database.”

### Canonical Lesson
- ID: `ENG-07.06`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/06-Transactions.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q9 — Architecture / Boundary

### Question
A teammate proposes “put embeddings in Postgres indexes and call it our vector database chapter.” What ownership boundary do you draw using ENG-07 vs RET?

### Expected Answer
ENG-07 owns foundational DB concepts (relational/NoSQL modeling, SQL, indexes, transactions). Vector indexes, ANN behavior, and retrieval-system indexing belong to RET (e.g., RET-04/06). You may store vectors as data, but retrieval-index engineering is not ENG-07’s teaching ownership.

### What the Interviewer Is Testing
ENG ↔ RET boundary.

### Common Weak Answer
Expanding ENG-07 into ANN/RAG curriculum.

### Canonical Lesson
- ID: `ENG-07.README`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/README.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q10 — Failure Analysis

### Question
Writes suddenly slow after “performance tuning.” What ENG-07 hypotheses do you test first?

### Expected Answer
Check recently added indexes (write amplification), lock/contention from longer transactions, plan regressions, and constraint-heavy paths. Confirm whether read gains justified write costs. Don’t assume hardware first.

### What the Interviewer Is Testing
Write-path diagnosis after indexing.

### Common Weak Answer
Only scaling the instance size.

### Canonical Lesson
- ID: `ENG-07.05` / `ENG-07.06`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/05-Indexing-Fundamentals.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q11 — How

### Question
How would you translate a business requirement into conceptual, logical, and physical data models without jumping straight to tables?

### Expected Answer
Conceptual: entities/relationships in business language. Logical: attributes, keys, normalized structure independent of a vendor. Physical: concrete types, indexes, storage choices for an engine. Skipping straight to physical tables loses requirement fidelity and integrity design.

### What the Interviewer Is Testing
Modeling layers.

### Common Weak Answer
Opening a SQL editor and creating columns from UI mockups only.

### Canonical Lesson
- ID: `ENG-07.10`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/10-Data-Modeling.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q12 — Why

### Question
Why can missing foreign-key constraints be more dangerous than a missing index?

### Expected Answer
Missing indexes mainly hurt performance. Missing FK/constraints allow permanent invalid relationships and orphaned/inconsistent data that queries will “succeed” on. Integrity bugs are correctness failures; indexes are usually efficiency.

### What the Interviewer Is Testing
Integrity vs performance prioritization.

### Common Weak Answer
Treating indexes as more important than constraints by default.

### Canonical Lesson
- ID: `ENG-07.04`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/04-Keys-and-Constraints.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q13 — Scenario

### Question
An agent system (AGT) needs to persist run state. Which ENG-07 questions should be answered before debating agent memory architecture (AGT-04)?

### Expected Answer
What entities/invariants exist, transactional boundaries for state transitions, access patterns, and whether relational integrity is required. ENG-07 informs storage modeling; AGT-04 owns memory/context architecture. Don’t conflate “we have a table” with memory design.

### What the Interviewer Is Testing
ENG ↔ AGT boundary without absorbing AGT-04.

### Common Weak Answer
Designing agent memory solely as “dump JSON into Mongo.”

### Canonical Lesson
- ID: `ENG-07.README` / `ENG-07.10`
- Path: `docs/01-ENG/ENG-07-Database-Fundamentals/README.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`
