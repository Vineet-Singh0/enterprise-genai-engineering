---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-01.01
  - RET-01.02
  - RET-01.03
  - RET-01.README
concepts_tested:
  - Information needs, corpus scope, and retrieval units
  - Relevance versus similarity and success criteria
  - Retrieval pipeline and system boundaries
---

# Interview Set — Retrieval Problem Formulation & System Fundamentals (RET-01)

> **Mode:** test · Canonical teaching remains in RET-01  
> Ingestion, chunking, retrieval methods, and formal metrics are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from RET-01 knowledge checks and practical exercises.
- **New IR framing** for scenario, trade-off, and boundary questions.

---

## Q1 — Definition

### Question
What is the difference between an information need and a query, and why does the distinction matter for retrieval design?

### Expected Answer
The information need is the task-level outcome the user must achieve; the query is one possibly incomplete or ambiguous expression of that need. Mechanism: design and evaluation should be anchored to the need (e.g., “return the approved API-credential rotation procedure”), then treat queries as noisy evidence of intent—paraphrases, missing constraints, or wrong jargon. Trade-off/boundary: optimizing only for query–document similarity can look strong on surface match while failing the task; ingestion, chunking, and ranking mechanisms live elsewhere—RET-01 owns the need/query framing. Misconception: treating the typed query as identical to the need. Decision: write the task, success evidence, and corpus scope independently of any single query string before choosing retrieval methods.

### What the Interviewer Is Testing
Whether the candidate frames retrieval as task satisfaction rather than text matching.

### Common Weak Answer
"The query is what the user types; the need is the same thing."

### Canonical Lesson
- ID: `RET-01.01`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/01-Retrieval-Problems-and-Information-Needs.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Definition / Distinctions

### Question
Distinguish a document, a retrieval unit, and a candidate.

### Expected Answer
A document is an identifiable information-bearing source; a retrieval unit is the item the system indexes, scores, or returns (section, passage, record); a candidate is any unit surfaced as a potential result—not necessarily relevant. Mechanism: a policy PDF can be the document while a “parental leave eligibility” section is the unit that enters ranking. Trade-off/boundary: unit size and chunking strategy are owned by RET-03; RET-01 only requires the vocabulary so diagnosis can say “wrong unit” versus “wrong document.” Misconception: using “document,” “chunk,” and “result” interchangeably. Decision: name the intended unit in the problem specification before debating algorithms, and treat candidates as provisional until relevance criteria are applied.

### What the Interviewer Is Testing
Precise vocabulary that later supports diagnosis.

### Common Weak Answer
Using "document" and "result" interchangeably.

### Canonical Lesson
- ID: `RET-01.01`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/01-Retrieval-Problems-and-Information-Needs.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q3 — Why

### Question
Why can a highly similar result still be irrelevant?

### Expected Answer
Similarity measures closeness under a representation or scoring method; relevance is usefulness for the user’s task under authority and applicability constraints. Mechanism: lexical or embedding scores can elevate a passage that shares topic language yet describes an outdated procedure, the wrong product version, or a different jurisdiction. Trade-off/boundary: scores estimate usefulness—they do not prove it—so success criteria must encode authority/applicability; formal metric math belongs to RET-10. Misconception: “high score means relevant.” Decision: define task-fit, evidence sufficiency, and applicability explicitly, then treat similarity as one signal among criteria rather than the definition of success.

### What the Interviewer Is Testing
Separation of scoring signal from task-based relevance.

### Common Weak Answer
"High score means relevant."

### Canonical Lesson
- ID: `RET-01.02`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/02-Relevance-and-Retrieval-Success-Criteria.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q4 — How

### Question
How would you define success criteria for a retrieval system before choosing an algorithm?

### Expected Answer
Define task-specific, observable conditions before picking a method: what evidence must appear, what authority/version applies, and what failure looks like. Mechanism: map need types to criteria—fact lookup needs the fact with enough context; troubleshooting needs an applicable procedure for the reported failure; policy lookup needs the authoritative, in-force version—plus review dimensions such as task fit, evidence sufficiency, and consequence of error. Trade-off/boundary: criteria drive later metric and experiment design (RET-10) but RET-01 stops at the requirement itself. Misconception: “pick the model with the best benchmark.” Decision: write acceptance conditions like “return an approved runbook for the relevant environment” (and empty-result behavior) so methods can be judged against the task.

### What the Interviewer Is Testing
Requirement-first thinking and actionable criteria.

### Common Weak Answer
"Pick the model with the best benchmark."

### Canonical Lesson
- ID: `RET-01.02`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/02-Relevance-and-Retrieval-Success-Criteria.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q5 — Trade-off

### Question
How do precision and recall pull against each other, and how does the task change the balance?

### Expected Answer
Returning more candidates usually raises coverage of useful evidence but adds noise; returning fewer reduces noise but risks missing needed passages. Mechanism: the operating point is a product of candidate depth, filters, and ranking cutoffs chosen for the task’s cost of missing versus cost of irrelevant results. Trade-off/boundary: a support assistant may prefer a small set of applicable procedures; a research workflow may prefer breadth—formal metric definitions and experiments belong to RET-10; RET-01 owns the task-driven balance. Misconception: “maximize both by tuning the model.” Decision: state whether the task values precise evidence packs or broad exploration, then set candidate budgets and acceptance criteria accordingly—not as a universal default.

### What the Interviewer Is Testing
Task-dependent trade-off reasoning without drifting into metric methodology.

### Common Weak Answer
"Maximize both; just tune the model."

### Canonical Lesson
- ID: `RET-01.02`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/02-Relevance-and-Retrieval-Success-Criteria.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q6 — Debugging

### Question
An internal assistant answers a runbook question wrongly. How do you decide where to investigate first?

### Expected Answer
Localize with the retrieval boundary by inspecting intermediate artifacts against the problem specification—not by swapping algorithms first. Mechanism: missing version/environment in the query → query preparation (RET-07); runbook absent from the permitted corpus → corpus scope/ingestion (RET-02); present but not returned → candidate retrieval (RET-05/06/08); returned but ranked out → ranking/selection (RET-09); correct evidence retrieved yet contradicted in the answer → generation/application outside RET. Trade-off/boundary: these are ordered hypotheses to confirm with evidence. Misconception: “swap the retrieval algorithm.” Decision: establish need, corpus membership, and stage outputs, then hand off to the owning chapter once the failing stage is identified.

### What the Interviewer Is Testing
Boundary-based fault localization.

### Common Weak Answer
"Swap the retrieval algorithm."

### Canonical Lesson
- ID: `RET-01.03`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/03-Retrieval-Pipeline-and-System-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q7 — Why

### Question
Why can a poor generated answer occur even when retrieval returned useful evidence, and what does that imply for ownership?

### Expected Answer
Retrieval supplies candidate evidence; generation and orchestration decide whether and how that evidence is used. Mechanism: useful passages can be omitted from context, truncated, mis-ordered, misread, or overridden by model priors—so answer quality can fail while retrieval succeeded. Trade-off/boundary: define a retrieval contract (inputs, returned units/metadata, empty-result semantics) so retrieval and generation can be tested independently; context assembly and utilization are owned by `LLM-06`, not RET-01. Misconception: “bad answer means bad retrieval.” Decision: evaluate retrieval against its contract first; only after evidence delivery is verified should failures be attributed to downstream generation or product handling.

### What the Interviewer Is Testing
System-boundary awareness.

### Common Weak Answer
"Bad answer means bad retrieval."

### Canonical Lesson
- ID: `RET-01.03`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/03-Retrieval-Pipeline-and-System-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q8 — Scenario

### Question
A team says "search is broken" because users cannot find the current parental-leave policy. What would you ask before touching any retrieval component?

### Expected Answer
Stabilize the problem formulation before changing retrieval components. Mechanism: ask whether the current policy is in the permitted corpus and which version/region/effective date applies; what the intended information need and retrieval unit are; what queries omit; what success looks like; and what the system should do if no applicable policy exists. Trade-off/boundary: only after specification and corpus scope are clear does localization to query processing, candidate retrieval, ranking, or downstream handling make sense—hybrid/rerank experiments are premature. Misconception: “try hybrid search or a reranker.” Decision: confirm corpus membership and acceptance criteria first; if the current policy is absent or scope is wrong, fix formulation/ingestion before touching RET-05–09 knobs.

### What the Interviewer Is Testing
Problem-formulation discipline before optimization.

### Common Weak Answer
"Try hybrid search or a reranker."

### Canonical Lesson
- ID: `RET-01.01` / `RET-01.03`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/01-Retrieval-Problems-and-Information-Needs.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q9 — Design

### Question
What should a retrieval problem specification contain so another engineer can implement and evaluate against it?

### Expected Answer
A usable specification makes the retrieval problem implementable and testable without tribal knowledge. Mechanism: include user task, information need, representative queries, corpus scope (included/excluded sources, version/time bounds), intended retrieval unit, expected evidence, relevance and acceptance criteria, empty-result behavior, and system boundaries (what retrieval owns versus downstream). Trade-off/boundary: method choice, index design, and formal evaluation plans are later chapters; the spec must still be precise enough that they can attach. Misconception: equating a tool list or vector-database choice with a problem statement. Decision: apply the handoff test—another engineer should implement and judge success without unstated assumptions about need, scope, or unit.

### What the Interviewer Is Testing
Ability to produce an actionable specification.

### Common Weak Answer
A list of tools and a vector database.

### Canonical Lesson
- ID: `RET-01.README`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/README.md`

### Difficulty
`mid`

### Tags
- type: `design`
- origin: `adapted-curriculum`

---

## Q10 — Failure Analysis

### Question
Retrieval returns an obsolete procedure that is topically on point. Which part of the problem formulation was likely under-specified?

### Expected Answer
Relevance and success criteria likely omitted authority and applicability—current approved version, environment, or effective date—so topical similarity satisfied an underspecified definition of “good.” Mechanism: corpus scope may also fail to exclude superseded content, allowing obsolete procedures into the eligible set. Trade-off/boundary: fixing starts with explicit criteria and scope in RET-01; detecting/retiring stale content is RET-02 (lifecycle) and ensuring the index stops serving it is RET-04—not an algorithm swap. Misconception: “boost recent documents” without defining the requirement. Decision: encode authority/applicability in acceptance criteria and scope; then route stale-content remediation to the owning corpus/index chapters.

### What the Interviewer Is Testing
Linking failures to specification gaps and routing to the right owner.

### Common Weak Answer
"Boost recent documents" without defining the requirement.

### Canonical Lesson
- ID: `RET-01.02`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/02-Relevance-and-Retrieval-Success-Criteria.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q11 — Architecture / Boundary

### Question
Which later RET chapters own the mechanisms behind each stage of the query-time pipeline, and what does RET-01 deliberately not claim?

### Expected Answer
RET-01 maps ownership; it does not teach stage algorithms. Mechanism: query processing and constraints → RET-07; lexical/dense candidates → RET-05/06 (fusion in RET-08); ranking/selection → RET-09; formal metrics/experiments → RET-10; cross-stage diagnosis → RET-11; integration → RET-12; corpus preparation → RET-02; units/chunking → RET-03; indexes → RET-04. Trade-off/boundary: RET-01 owns problem formulation, relevance, success criteria, and boundaries only. Misconception: “retrieval is just vector search.” Decision: use RET-01 to specify need/scope/unit/criteria and to assign failures to owners—defer method tutorials and metric methodology to the chapters that own them.

### What the Interviewer Is Testing
Awareness of ownership across the domain.

### Common Weak Answer
"Retrieval is just vector search."

### Canonical Lesson
- ID: `RET-01.README`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/README.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q12 — Trade-off

### Question
Are logical pipeline stages the same as separate services? What design consequence follows?

### Expected Answer
No—query preparation, retrieval, ranking, and delivery are logical responsibilities, not a mandate for one service per stage. Mechanism: a small system may implement several stages in one function; what matters is a clear component contract—accepted query and constraints, returned units and metadata, and empty-result representation—so each responsibility remains testable. Trade-off/boundary: microservices can help scale or isolate failure domains but add operational cost; monoliths are fine when contracts and observability exist. Misconception: “each stage must be a microservice.” Decision: design to contracts and diagnosable boundaries first; choose deployment topology from latency, scale, and ownership needs—not from the logical pipeline diagram alone.

### What the Interviewer Is Testing
Avoiding architecture-by-diagram and focusing on contracts.

### Common Weak Answer
"Each stage must be a microservice."

### Canonical Lesson
- ID: `RET-01.03`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/03-Retrieval-Pipeline-and-System-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`
