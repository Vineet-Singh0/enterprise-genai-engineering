---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-04.01
  - RET-04.02
  - RET-04.03
  - RET-04.README
concepts_tested:
  - Searchable representations and index structures
  - Index lifecycle, freshness, and consistency
  - Workload-driven index design and trade-offs
---

# Interview Set — Retrieval Representations & Indexing (RET-04)

> **Mode:** test · Canonical teaching remains in RET-04  
> Lexical scoring (RET-05), vector/ANN depth (RET-06), fusion (RET-08), and evaluation methodology (RET-10) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from RET-04 lessons, exercises, and completion criteria.
- **New IR framing** for lifecycle failure, design, and boundary questions.

---

## Q1 — Definition

### Question
Distinguish source document, retrieval unit, searchable representation, and index.

### Expected Answer
The source document is the original information and identity. A retrieval unit is a portion that can become a candidate (section or chunk). A searchable representation is content or attributes prepared for a retrieval operation (terms, metadata fields, vectors). An index organizes searchable entries for lookup and candidate discovery. An index entry is not necessarily what the user sees; it resolves back to content via the unit ID.

### What the Interviewer Is Testing
Clean vocabulary for the layers.

### Common Weak Answer
"The index is where documents are stored."

### Canonical Lesson
- ID: `RET-04.01`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/01-Searchable-Representations-and-Index-Structures.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why is the association between index entries and retrieval-unit IDs the central invariant?

### Expected Answer
Candidates are discovered as IDs and then resolved to content and source. If an entry points at the wrong ID, unrelated content is returned; if units are missing from the structure, coverage is incomplete; if a metadata attribute is wrong, filters exclude valid or admit invalid candidates. A correct representation cannot compensate for a wrong association, and an index cannot recover information the representation dropped.

### What the Interviewer Is Testing
Structural correctness reasoning.

### Common Weak Answer
"The index just speeds things up."

### Canonical Lesson
- ID: `RET-04.01`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/01-Searchable-Representations-and-Index-Structures.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Definition / Distinctions

### Question
What is the difference between a representation and an index structure? Give term- and vector-oriented examples without explaining the search algorithms.

### Expected Answer
The representation decides what searchable information exists; the index structure organizes it for lookup. Term-oriented: exposed terms organized by an inverted mapping from terms to unit IDs. Vector-oriented: a vector per unit organized by a vector index. Choosing a representation does not decide the implementation. Analyzer and scoring behavior is RET-05; vector search and ANN are RET-06.

### What the Interviewer Is Testing
Layer separation with ownership discipline.

### Common Weak Answer
"A vector index and embeddings are the same thing."

### Canonical Lesson
- ID: `RET-04.01`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/01-Searchable-Representations-and-Index-Structures.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q4 — How

### Question
How do you define and validate the expected state when building an index?

### Expected Answer
Define the input boundary (snapshot, version boundary, or record versions), expected units and representations, identities/versions, treatment of replacement and deletion, and acceptance conditions. Validate coverage, identity associations, required representations, and representative lookups before publishing. If the source changes mid-build, decide whether the build is a fixed snapshot or needs reconciliation. Successful indexing alone does not prove the intended state is searchable.

### What the Interviewer Is Testing
Lifecycle discipline.

### Common Weak Answer
"Run the job and check it finished."

### Canonical Lesson
- ID: `RET-04.02`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/02-Index-Lifecycle-Freshness-and-Consistency.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q5 — Why

### Question
Why is an indexing API success response insufficient evidence of freshness, and how do you measure visibility delay?

### Expected Answer
An entry may be written but not yet queryable, excluded by publication rules, or resolve to an obsolete version. Measure from the authoritative change time to the earliest verified time the update is discoverable through the actual retrieval path under the declared consistency guarantee. The metric must match the guarantee: per-record visibility or corpus-generation visibility.

### What the Interviewer Is Testing
Operational freshness measurement.

### Common Weak Answer
"Freshness is the last-indexed timestamp."

### Canonical Lesson
- ID: `RET-04.02`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/02-Index-Lifecycle-Freshness-and-Consistency.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q6 — Trade-off

### Question
Compare incremental refresh and full rebuild, and per-record versus corpus-level consistency.

### Expected Answer
Incremental refresh reduces work and visibility delay but must handle retries, replacements, deletions, and interruptions correctly. Full rebuild simplifies reconciliation against a defined boundary but costs resources and still needs validation and safe publication. Per-record consistency follows each record's replacement policy and allows mixed update times; corpus-level consistency requires a defined snapshot or generation. A per-record workflow should not claim snapshot consistency without establishing it.

### What the Interviewer Is Testing
Consistency-scope reasoning.

### Common Weak Answer
"Always rebuild nightly."

### Canonical Lesson
- ID: `RET-04.02`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/02-Index-Lifecycle-Freshness-and-Consistency.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q7 — Scenario

### Question
A record moves from v2 to v3. Describe the two naive transitions and what can go wrong.

### Expected Answer
Add v3 without retiring v2: both versions stay discoverable. Remove v2 before v3 is ready: the record disappears temporarily. Neither order is universally right; choose based on availability, freshness, and consistency requirements, using version-aware entries, validation, and controlled publication (versioned state or atomic alias switch where supported). Verify the intended version is visible and obsolete state is handled per policy.

### What the Interviewer Is Testing
Replacement semantics.

### Common Weak Answer
"Delete then insert."

### Canonical Lesson
- ID: `RET-04.02`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/02-Index-Lifecycle-Freshness-and-Consistency.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q8 — Failure Analysis

### Question
A deletion request was issued for restricted content, but it still appears in results. What guarantees did the design need, and how do you separate index cleanup from access control?

### Expected Answer
Define affected entries and derived representations, when deletion takes effect for retrieval and access, how removal is verified, and what happens if cleanup fails or is interrupted (retry/reconcile). Index cleanup can be asynchronous, so access revocation must be enforced separately by the authoritative retrieval path, not assumed from eventual cleanup. Verify with retrievability checks after the deletion guarantee window.

### What the Interviewer Is Testing
Security-aware lifecycle reasoning.

### Common Weak Answer
"Run the delete job again."

### Canonical Lesson
- ID: `RET-04.02`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/02-Index-Lifecycle-Freshness-and-Consistency.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q9 — How

### Question
How would you choose an index design for a workload, starting from requirements?

### Expected Answer
Specify workload: query semantics, corpus size/growth, query rate, update rate, filter selectivity, latency, resource and relevance requirements. Separate hard constraints (tenant isolation, eligibility) from objectives. Remove infeasible designs, compare feasible ones under a representative workload with controlled conditions, measure quality, latency (including p95/p99), throughput, build/update cost, freshness, and storage, then record the decision and reevaluation triggers. A design that violates a mandatory constraint is out regardless of speed.

### What the Interviewer Is Testing
Requirements-first design.

### Common Weak Answer
"Use the most popular vector store."

### Canonical Lesson
- ID: `RET-04.03`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/03-Index-Design-and-Engineering-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q10 — Trade-off

### Question
Pre-filtering versus post-filtering with restrictive mandatory filters: what are the design risks?

### Expected Answer
Post-filtering a fixed candidate set can leave too few eligible results even when eligible, relevant records exist elsewhere. Pre-filtering during candidate generation helps use the budget but is engine-dependent and not guaranteed efficient or supported. Mixed strategies are possible. Post-filtering must never be relaxed to fill the result count, and a search filter is not an authorization check. Evaluate real filter combinations, not individual attributes alone. Detailed filter execution and diagnosis belong to RET-07.

### What the Interviewer Is Testing
Design-level filter trade-offs with ownership boundary.

### Common Weak Answer
"Always pre-filter, it is faster."

### Canonical Lesson
- ID: `RET-04.03`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/03-Index-Design-and-Engineering-Trade-offs.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q11 — Architecture / Boundary

### Question
Poor end-to-end results: how do candidate coverage, ranking quality, and end-to-end quality map to design decisions, and which chapters own further analysis?

### Expected Answer
Candidate coverage (do relevant records enter the set) is shaped by representations, index design, filters, and candidate budgets. Ranking quality is about ordering what was retrieved; a ranker cannot recover omitted records. End-to-end quality reflects the production stages combined. Changing ranking cannot fix coverage. Retriever mechanics → RET-05/06, combination → RET-08, ordering → RET-09, measurement → RET-10, diagnosis → RET-11.

### What the Interviewer Is Testing
Localizing bottlenecks and respecting ownership.

### Common Weak Answer
"Add a reranker."

### Canonical Lesson
- ID: `RET-04.03`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/03-Index-Design-and-Engineering-Trade-offs.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q12 — Design

### Question
When does adding a second retrieval path to an index design make sense, and how do you justify it?

### Expected Answer
Only when its measured contribution beats the strongest single-path baseline on the same workload and relevance criteria, considering latency, complexity, and duplicate candidates. Plan for candidate merging and identity resolution, score comparability, and evaluating both merged candidates and final results. Fusion mechanics are RET-08; evaluation methodology is RET-10.

### What the Interviewer Is Testing
Evidence-based architecture decisions.

### Common Weak Answer
"Hybrid is always better."

### Canonical Lesson
- ID: `RET-04.03`
- Path: `docs/04-RET/RET-04-Retrieval-Representations-and-Indexing/03-Index-Design-and-Engineering-Trade-offs.md`

### Difficulty
`senior`

### Tags
- type: `design`
- origin: `adapted-curriculum`
