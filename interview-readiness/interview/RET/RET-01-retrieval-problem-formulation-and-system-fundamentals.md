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
The information need is what the user must find out to accomplish a task; the query is one possibly incomplete or ambiguous expression of it. A developer asking "how do I rotate an expired API credential" needs the approved rotation procedure. A query-only view can return credential-creation guides that share words but do not serve the task. Specifications should state the task independently of query wording.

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
A document is an identifiable information-bearing source. A retrieval unit is the item the system searches, scores, or returns, such as a section, passage, or record. A candidate is any unit surfaced as a potential result. Candidates are not necessarily relevant. A guide can be the document while a troubleshooting passage inside it is the unit. Choosing the unit's size is RET-03; this question only needs the distinction.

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
Similarity is how closely two items match under a representation or scoring method; relevance is usefulness for the user's task. A passage may be semantically close to a question yet describe an outdated procedure or the wrong product version. Lexical, semantic, and metadata signals estimate usefulness but do not prove it, so authority and applicability need explicit criteria.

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
Choose task-specific, observable conditions. Fact lookup: result contains the fact with enough context. Troubleshooting: an applicable procedure for the reported failure. Policy lookup: the authoritative, applicable version. Add review dimensions such as task fit, evidence sufficiency, authority, and applicability, and weigh failure consequences. "Return good documents" is not actionable; "return an approved runbook for the relevant environment" is.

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
Returning more candidates tends to raise coverage but adds irrelevant results; returning fewer reduces noise but risks missing evidence. A support assistant may favor a small set of applicable procedures; a research workflow may prefer breadth. Formal metric definitions, calculations, and experimental design belong to RET-10; here the point is that the balance is a task decision.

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
Use the retrieval boundary and inspect intermediate outputs. Missing version in the query points to query preparation; runbook absent from the collection points to corpus scope; runbook present but passages not returned points to retrieval; useful passages ranked too low points to ranking/selection; correct evidence retrieved but contradicted points to generation or application handling. These are starting hypotheses to test against evidence, not conclusions.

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
Retrieval supplies candidate evidence; generation and orchestration decide how to use it. The evidence might be omitted from context, truncated, misread, or contradicted. A poor answer does not prove retrieval failed, and good retrieval does not guarantee a correct answer. Define a retrieval contract at the boundary so each side can be tested independently. Context assembly and utilization of retrieved evidence are owned by `LLM-06`—do not re-teach them under RET-01.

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
Is the current policy in the permitted corpus, and which version? What is the intended information need and unit? What does the query omit (region, effective date)? What does success look like, and what should the system do if no applicable policy exists? Only after the specification and corpus scope are clear does it make sense to localize the failure to query, retrieval, ranking, or downstream handling.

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
User task, information need, representative queries, corpus scope (included and excluded sources, version/time bounds), intended retrieval unit, expected evidence, relevance criteria, acceptance conditions, and system boundaries (what retrieval owns versus downstream). Include behavior when no evidence exists. The test: another engineer should not need unstated assumptions.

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
Relevance and success criteria did not encode authority and applicability (current approved version, environment). Corpus scope may also fail to exclude superseded content. Fixes start with explicit criteria and scope; how stale content is detected and retired is RET-02 (corpus lifecycle) and RET-04 (index consistency), not an algorithm swap.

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
Query processing and constraints → RET-07; lexical/dense candidate retrieval → RET-05/06 (combination in RET-08); ranking and selection → RET-09; formal metrics and experiments → RET-10; failure diagnosis → RET-11; integration → RET-12. Corpus preparation is RET-02, units are RET-03, indexes are RET-04. RET-01 defines the problem, relevance, success criteria, and boundaries only; it does not teach or evaluate algorithms.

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
No. Query preparation, retrieval, ranking, and delivery are logical responsibilities; a small system may implement them in one function. What matters is a clear component contract: accepted query and constraints, returned items and metadata, and how an empty result is represented. That makes the component testable and downstream handling consistent regardless of deployment.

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
