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
The source document is the original information and identity; a retrieval unit is a portion that can become a candidate (section or chunk); a searchable representation is content or attributes prepared for a retrieval operation (terms, metadata fields, vectors); an index organizes searchable entries for lookup and candidate discovery. Mechanism: an index entry is not necessarily what the user sees—it resolves back to content via the unit ID and serving path. Trade-off/boundary: RET-04 owns representation/index contracts; lexical scoring is RET-05 and vector search is RET-06. Misconception: “the index is where documents are stored.” Decision: design and validate each layer’s contract (unit ↔ representation ↔ entry ↔ resolution) so failures can be attributed to the right layer.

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
Candidates are discovered as IDs and then resolved to content and source, so the entry→unit association is the central invariant of indexing. Mechanism: a wrong ID returns unrelated content; missing units create coverage gaps; wrong metadata attributes cause filters to exclude valid or admit invalid candidates. A correct representation cannot compensate for a wrong association, and an index cannot recover information the representation dropped. Trade-off/boundary: structural correctness precedes score tuning. Misconception: “the index just speeds things up.” Decision: validate identity associations and coverage before optimizing retrieval scores or ANN parameters.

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
The representation decides what searchable information exists; the index structure organizes that information for lookup. Mechanism: term-oriented systems expose terms organized by an inverted mapping from terms to unit IDs; vector-oriented systems store a vector per unit organized by a vector index—choosing a representation does not decide the implementation. Trade-off/boundary: analyzer/scoring behavior is RET-05; vector search and ANN are RET-06—RET-04 stops at representation vs structure. Misconception: “a vector index and embeddings are the same thing.” Decision: specify what must be searchable first, then select an organizing structure that supports required lookups, filters, and updates under the workload.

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
Define the expected index state explicitly before build and publication. Mechanism: specify the input boundary (snapshot, version boundary, or record versions), expected units and representations, identities/versions, treatment of replacement and deletion, and acceptance conditions; validate coverage, identity associations, required representations, and representative lookups before publishing. If the source changes mid-build, decide whether the build is a fixed snapshot or needs reconciliation. Trade-off/boundary: a green job is not proof the intended state is searchable. Misconception: “run the job and check it finished.” Decision: gate publication on state validation against the declared boundary, not on job success alone.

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
An API success can mean an entry was accepted while still not queryable, excluded by publication rules, or resolving to an obsolete version. Mechanism: measure visibility delay from the authoritative change time to the earliest verified time the update is discoverable through the actual retrieval path under the declared consistency guarantee—matching per-record versus corpus-generation semantics. Trade-off/boundary: last-indexed timestamps are not freshness. Misconception: “freshness is the last-indexed timestamp.” Decision: define the consistency guarantee first, then instrument end-to-end retrievability probes that prove the intended version is visible within the SLO.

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
Incremental refresh reduces work and visibility delay but must correctly handle retries, replacements, deletions, and interruptions. Full rebuild simplifies reconciliation against a defined boundary but costs resources and still needs validation and safe publication. Per-record consistency follows each record’s replacement policy and allows mixed update times; corpus-level consistency requires a defined snapshot or generation. Trade-off/boundary: a per-record workflow must not claim snapshot consistency without establishing it. Misconception: “always rebuild nightly.” Decision: choose refresh mode and consistency scope from update rate, failure cost of mixed versions, and operational capacity—then validate the guarantee you claim.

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
Two naive transitions both break replacement semantics: add v3 without retiring v2 (both versions stay discoverable), or remove v2 before v3 is ready (temporary disappearance). Mechanism: neither order is universally right—choose based on availability, freshness, and consistency requirements using version-aware entries, validation, and controlled publication (versioned state or atomic alias switch where supported). Trade-off/boundary: verify the intended version is visible and obsolete state is handled per policy. Misconception: “delete then insert” as a universal rule. Decision: design an explicit replacement protocol with visibility checks for the target version and retirement of the obsolete one under the declared consistency guarantee.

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
Deletion requires explicit guarantees: which entries and derived representations are affected, when removal takes effect for retrieval and access, how removal is verified, and what happens if cleanup fails or is interrupted (retry/reconcile). Mechanism: index cleanup can be asynchronous, so access revocation must be enforced separately by the authoritative retrieval path—not assumed from eventual cleanup. Trade-off/boundary: verify with retrievability checks after the deletion guarantee window. Misconception: “run the delete job again” as the whole fix. Decision: separate hard access denial from eventual index hygiene, and prove both—immediate denial now, cleanup completion within the published window.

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
Start from workload requirements, not from a preferred store. Mechanism: specify query semantics, corpus size/growth, query rate, update rate, filter selectivity, latency, resource, and relevance needs; separate hard constraints (tenant isolation, eligibility) from soft objectives; remove infeasible designs; compare feasible ones under a representative workload with controlled conditions measuring quality, latency (including p95/p99), throughput, build/update cost, freshness, and storage; record the decision and reevaluation triggers. Trade-off/boundary: a design that violates a mandatory constraint is out regardless of speed. Misconception: “use the most popular vector store.” Decision: pick the design that meets hard constraints and best balances measured trade-offs on your workload.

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
With restrictive mandatory filters, post-filtering a fixed candidate set can leave too few eligible results even when eligible, relevant records exist elsewhere in the corpus. Pre-filtering during candidate generation helps spend the budget on eligible units but is engine-dependent and not always efficient or supported; mixed strategies are possible. Trade-off/boundary: never relax post-filters to fill result counts, and never treat a search filter as authorization; evaluate real filter combinations, not attributes alone—detailed filter execution/diagnosis is RET-07. Misconception: “always pre-filter, it is faster.” Decision: choose filter application timing from eligibility criticality and engine capability, and validate under realistic multi-filter workloads.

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
Candidate coverage asks whether relevant records enter the set and is shaped by representations, index design, filters, and candidate budgets. Ranking quality concerns ordering among retrieved items—a ranker cannot recover omitted records. End-to-end quality reflects production stages combined. Trade-off/boundary: changing ranking cannot fix coverage; retriever mechanics → RET-05/06, combination → RET-08, ordering → RET-09, measurement → RET-10, diagnosis → RET-11. Misconception: “add a reranker” as the first move. Decision: measure whether relevant IDs are absent from candidates versus poorly ordered; fix index/representation/filter coverage before investing in ranking.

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
Add a second retrieval path only when its measured contribution beats the strongest single-path baseline on the same workload and relevance criteria after accounting for latency, complexity, and duplicate candidates. Mechanism: plan candidate merging and identity resolution, score comparability, and evaluate both the merged candidate pool and final results. Trade-off/boundary: fusion mechanics are RET-08; evaluation methodology is RET-10—RET-04 justifies the index/representation investment. Misconception: “hybrid is always better.” Decision: require controlled evidence of incremental value versus the best single path before deploying a second index path.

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
