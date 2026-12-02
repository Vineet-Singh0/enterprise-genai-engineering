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
Relational systems organize data into relations (tables) with typed attributes and a declared structure. Primary keys identify rows; foreign keys and other constraints enforce integrity so invalid relationships and states are rejected by the engine. Tables without integrity rules are closer to free-form storage than a reliable data model—queries may “succeed” on nonsense. Misconception: “relational just means we use SQL.” Decision: design keys and constraints from business invariants first; treat SQL as the language over that model, not a substitute for it. Governance policy depth is ENT territory.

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
Schema design translates requirements into entities, relationships, and integrity rules that shape what can be represented safely and which anomalies are prevented. SQL retrieves and modifies data within that structure. Clever queries cannot permanently fix a model that cannot express business rules or that invites update anomalies. Misconception: equating database skill with memorizing JOIN syntax. Decision: when requirements change, ask whether the schema still fits before piling on query workarounds; evolve the model deliberately with migrations. Query-plan tuning comes after the structure can represent the domain.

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
Add indexes to accelerate selective, frequent access paths justified by measured slow queries and plans that would use them. Indexes cost storage and slow writes (each modification maintains secondary structures), so they are inappropriate when writes dominate, plans ignore the index, or columns have poor selectivity and you hope for magic. Misconception: “index every column in WHERE.” Decision: capture explain/plan evidence and workload mix; add the smallest useful index; revisit if write latency or storage grows. Do not invent numeric speedups without measurement.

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
Multi-step updates must commit or roll back as a unit while concurrent sessions interleave. ACID names atomicity, consistency, isolation, and durability guarantees the engine aims to provide—with isolation-level nuances that still allow certain phenomena unless configured. Without transactions, partial updates and racey read/write sequences corrupt business state even if each statement “succeeds.” Misconception: “ACID means the database never has bugs.” Decision: wrap related writes in explicit transactions at the right isolation for the invariant; don’t rely on single-row intuition for multi-row workflows.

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
Normalization reduces redundancy and update/insert/delete anomalies by structuring attributes according to functional dependencies so each fact lives in one place. Controlled denormalization may be justified on read-heavy paths where join cost dominates and the team accepts duplication plus sync/consistency complexity. It is a measured trade-off, not a default slogan. Misconception: always normalize to the highest form, or always denormalize “for performance.” Decision: normalize for correctness first; denormalize only with a clear read pattern, ownership of sync, and evidence that joins are the bottleneck.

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
The engine parses and analyzes the statement, considers available access paths (sequential scans, indexes, join methods), chooses a plan, and executes it to produce rows. Two semantically identical queries can differ greatly in cost depending on plans and statistics. Engineers use this awareness to interpret slow queries and judge index usefulness—not to reimplement the optimizer. Misconception: “SQL is declarative, so performance is only the database’s problem.” Decision: when a query is slow, inspect the plan and cardinality assumptions before rewriting application code at random.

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
Prefer relational when cross-entity integrity, ad hoc joins, and transactional multi-row updates dominate the workload. Prefer document models when access is aggregate-oriented, document shapes evolve flexibly, and the application can own consistency the database will not enforce across documents. Decide from access patterns and integrity needs—not “NoSQL for scale” slogans. Misconception: equating NoSQL with automatic horizontal scale. Decision: list invariants and query shapes first; pick the model that makes the common path simple and the invariants enforceable. Enterprise governance of data is ENT-05, not ENG-07.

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
Interleaved read–modify–write sequences can lose updates so balances become inconsistent even though each request “succeeds.” Two sessions can each read the same balance, compute a debit, and write—last writer wins and money disappears. Relevant controls: explicit transactional boundaries, isolation strong enough for the invariant, and constraints that encode rules the engine can enforce. Application retries must respect idempotency so replay does not double-debit. Misconception: “use a faster database.” Decision: serialize the critical section with a transaction (and appropriate locking/isolation), test under concurrency, and keep money-like invariants in the database where possible—not only in application memory.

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
ENG-07 owns foundational database concepts: relational/NoSQL modeling, SQL, classical indexes, transactions, and query basics. Vector indexes, ANN behavior, embedding contracts, and retrieval-system indexing belong to RET (e.g., RET-04/06). You may store vector columns as application data in a general-purpose DB, but teaching retrieval-index engineering and neighbor-search trade-offs is not ENG-07’s ownership—storage location ≠ retrieval curriculum. Misconception: expanding ENG-07 into ANN/RAG curriculum. Trade-off: conflating the chapters muddies both learning paths. Decision: keep ENG-07 answers on general DB fundamentals; hand vector-search design and evaluation to RET packs.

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
Hypothesize write amplification from recently added indexes, lock/contention from longer transactions or higher isolation, plan regressions after stats or query changes, and heavier constraint paths. Mechanism: each write may update multiple index structures and hold locks longer under contended isolation. Confirm whether any read gains justified the write cost with plans and workload evidence. Misconception: scaling the instance first. Decision: correlate the slowdown with the tuning change, measure write latency and lock waits, and drop or revise unused indexes before buying hardware. Avoid fabricated before/after percentages—use observed metrics from your system.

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
Conceptual modeling captures entities and relationships in business language. Logical modeling adds attributes, keys, and normalized structure independent of a specific vendor. Physical modeling chooses concrete types, indexes, partitioning, and storage options for an engine. Skipping straight to CREATE TABLE from UI mockups loses requirement fidelity and integrity design—columns appear without knowing which invariants they serve. Misconception: opening a SQL editor as step one. Trade-off: more upfront modeling costs time but prevents painful migrations later. Decision: walk conceptual → logical → physical, validate invariants with stakeholders, then implement migrations. Tooling specifics vary; the layered thinking does not.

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
A missing index mainly hurts performance—queries still return correct rows, just slower. Missing foreign keys or other integrity constraints allow permanent invalid relationships, orphaned rows, and inconsistent states that queries will happily “succeed” on, silently poisoning downstream features. Integrity bugs are correctness failures; indexes are usually efficiency. Misconception: treating indexes as more important than constraints by default. Trade-off: constraints add write checks; that cost buys durable correctness. Decision: enforce critical relationships in the database; add indexes from measured access paths afterward. Prefer slow-and-correct over fast-and-corrupt when forced to choose temporarily.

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
Clarify which entities and invariants exist, what transactional boundaries wrap state transitions, what the read/write access patterns are, and whether relational integrity across steps is required. ENG-07 informs storage modeling and consistency; AGT-04 owns memory/context architecture for agents. “We have a table” is not memory design, and dumping JSON into a document store without invariants is not an architecture. Misconception: skipping data modeling for agent fashion. Decision: answer ENG-07 storage questions first, then hand off memory strategy to AGT without importing AGT curriculum into ENG-07 answers.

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
