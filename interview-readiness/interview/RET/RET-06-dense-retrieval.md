---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-06.01
  - RET-06.02
  - RET-06.03
  - RET-06.README
concepts_tested:
  - Dense retrieval and embedding compatibility
  - Exact vs approximate nearest-neighbor search
  - Vector-search tuning and dense-retrieval diagnostics
---

# Interview Set — Dense Retrieval & Vector Search (RET-06)

> **Mode:** test · Canonical teaching remains in RET-06  
> Lexical, hybrid, reranking, formal eval, and generation are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from RET-06.01–03 teaching scope and diagnostics workflow.
- **New IR framing** for trade-off, diagnostic, and boundary questions.
- **Canonical for RET-06.** Legacy RAG composite: `dense-retrieval-and-rag-retrieval.md` (alias only).

---

## Q1 — Definition

### Question
What is dense retrieval, and what must be true about query and document vectors for similarity search to be a valid retrieval operation?

### Expected Answer
Dense retrieval encodes queries and documents into continuous vectors and retrieves candidates by comparing those vectors under a configured similarity or distance function. Validity requires an **embedding contract**: compatible model/revision, encoding procedure, dimensions/types, normalization, and similarity semantics so that scores reflect the intended retrieval space—not merely that a nearest-neighbor call returns IDs.

### What the Interviewer Is Testing
Dense retrieval as a representation contract, not “vectors magic.”

### Common Weak Answer
“We convert text to vectors and find nearest neighbors” with no compatibility or scoring-contract mention.

### Canonical Lesson
- ID: `RET-06.01`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why can two 768-dimensional vectors be mathematically comparable yet useless for dense retrieval?

### Expected Answer
Dimensional match is not semantic compatibility. Independently trained models (or mismatched query/document encoding paths, prefixes, pooling, or normalization) can share shape while encoding different coordinate systems. Dot products then execute without error but do not rank for the intended task. Compatibility checks must include model identity/revision and encoding procedure, not only `d`.

### What the Interviewer Is Testing
Dimensional vs semantic compatibility.

### Common Weak Answer
“If the shapes match, the vectors are compatible.”

### Canonical Lesson
- ID: `RET-06.01`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Scenario

### Question
A knowledge base was indexed with embedding model revision A. The app is upgraded to revision B, but only queries are re-encoded. Dimensions match and the vector database returns results. Retrieval quality collapses. What should you investigate first, and why?

### Expected Answer
Investigate the **embedding contract** first: query and document vectors may no longer share a compatible representation space. Same dimensionality does not imply revision compatibility. Treat model revision and encoding configuration as part of the index data contract; a query-only upgrade typically requires corpus re-embedding or an explicit compatibility assessment—not immediate ANN parameter changes.

### What the Interviewer Is Testing
Production compatibility failure diagnosis order.

### Common Weak Answer
“Tune the ANN `efSearch` / increase candidates first.”

### Canonical Lesson
- ID: `RET-06.01`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q4 — Comparison

### Question
When are cosine similarity, dot product, and Euclidean distance rankings equivalent for dense retrieval, and when do they diverge?

### Expected Answer
For nonzero **unit-normalized** vectors, maximizing cosine, maximizing dot product, and minimizing Euclidean distance produce equivalent rankings (via the identity relating squared Euclidean distance to dot product). Without unit normalization, rankings can diverge—dot product can favor large-magnitude vectors while cosine ignores magnitude. Choose the metric from the model’s intended scoring behavior and verify score direction (similarity vs distance).

### What the Interviewer Is Testing
Scoring semantics and normalization coupling.

### Common Weak Answer
“Cosine is always better than dot product” without normalization conditions.

### Canonical Lesson
- ID: `RET-06.01`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q5 — How

### Question
What does exact nearest-neighbor search guarantee in a dense-retrieval system, and what does it *not* guarantee?

### Expected Answer
Exact NN guarantees the true nearest neighbors for a **defined search problem**: the current indexed collection, eligibility/filters, configured similarity/distance, numerical representation, and requested \(k\) (including tie handling). It does **not** guarantee semantic relevance—if embeddings fail the information need, exact search faithfully returns the wrong documents. Exactness is a reference for the vector-search objective, not a substitute for relevance judgment.

### What the Interviewer Is Testing
Exactness boundaries vs relevance.

### Common Weak Answer
“Exact search always returns the correct documents for the user.”

### Canonical Lesson
- ID: `RET-06.02`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/02-Exact-Search-Approximate-Search-and-ANN.md`

### Difficulty
`junior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q6 — Trade-off

### Question
When is exact vector search preferable to ANN, and what trade-off changes as the eligible corpus grows?

### Expected Answer
Prefer exact search when you need a quality reference, when \(N\) is small enough that exhaustive/exact methods meet latency SLOs, or when you must validate ANN configurations against ground-truth neighbors. As eligible \(N\) and dimension grow, per-query work scales roughly with scoring cost \(O(Nd)\) plus top-\(k\) selection; latency and resource pressure rise, which motivates ANN. ANN improves practical latency/throughput by accepting neighbor approximation—so measured ANN recall against an exact reference becomes part of the engineering contract. Exact remains the diagnostic baseline even after ANN is deployed.

### What the Interviewer Is Testing
Scale-driven exact↔ANN decision with evidence mindset.

### Common Weak Answer
“Always use ANN in production; exact is only for toys.”

### Canonical Lesson
- ID: `RET-06.02`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/02-Exact-Search-Approximate-Search-and-ANN.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q7 — Architecture

### Question
Why can ANN improve retrieval latency without guaranteeing the exact nearest neighbors, and how should that affect quality claims?

### Expected Answer
ANN reduces search work by exploring promising regions, using compressed representations, or both—so returned neighbors may differ from the exact set. Latency gains come from incomplete exploration relative to exact search, not from better embeddings. Therefore quality claims for ANN configurations must compare approximate results to an exact-search reference (ANN recall) and separately judge semantic relevance. Do not equate “fast” with “correct neighbors” or with “relevant.”

### What the Interviewer Is Testing
ANN mechanism vs guarantee; ANN recall ≠ relevance.

### Common Weak Answer
“ANN always returns the nearest vector, just faster.”

### Canonical Lesson
- ID: `RET-06.02`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/02-Exact-Search-Approximate-Search-and-ANN.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q8 — Debugging

### Question
Exact search ranks a known-relevant document highly, but ANN consistently misses it under the same query vector, filters, and \(k\). What class of problem is this, and what do you check next?

### Expected Answer
This pattern points to an **index/search-execution** problem (approximation, index construction, or inconsistent execution), not a primary representation failure—because exact neighbors already place the document correctly in the configured vector space. Next: verify equivalent inputs/constraints between exact and ANN paths, then inspect ANN index build vs query-time parameters (exploration depth, candidate counts, refinement) and index freshness. Do not start by swapping embedding models.

### What the Interviewer Is Testing
Representation vs search-execution split using exact as reference.

### Common Weak Answer
“The embedding model is bad—retrain or switch models first.”

### Canonical Lesson
- ID: `RET-06.03`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/03-Vector-Search-Tuning-and-Dense-Retrieval-Diagnostics.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q9 — Failure Analysis

### Question
A semantically relevant document exists in the corpus but is missing from top-\(k\) dense results under both exact and ANN search. What would you inspect first?

### Expected Answer
Treat this as a likely **representation/scoring/corpus** problem: embedding compatibility (model/revision/encoding), vector construction content, similarity semantics/score direction, and whether the document’s vector is present and eligible in the active collection. Increasing ANN search effort will not fix a broken embedding contract. Establish the retrieval contract (query vector, index snapshot, filters, \(k\), parameters) before parameter thrashing.

### What the Interviewer Is Testing
Diagnostic ordering when exact and ANN both fail.

### Common Weak Answer
“Lower latency always means better retrieval—so reduce ANN effort” or “the LLM is bad.”

### Canonical Lesson
- ID: `RET-06.03`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/03-Vector-Search-Tuning-and-Dense-Retrieval-Diagnostics.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q10 — Engineering Judgment

### Question
If recall against an exact reference drops after changing ANN search parameters, how do you decide whether the issue is index configuration, query-time exploration, embedding quality, or candidate depth \(k\)?

### Expected Answer
Hold the embedding contract fixed and compare under a recorded retrieval contract. If exact search still recovers the document but ANN does not, focus on ANN index-construction vs query-time exploration/refinement—not embeddings. If exact also fails, investigate representation/scoring before ANN knobs. Separately check whether requested \(k\) or filters exclude the document even when neighbors are correct. Change one layer at a time and measure ANN-vs-exact recall, latency, and resource use so correlation is not mistaken for causation.

### What the Interviewer Is Testing
Layered diagnosis across index, query params, representation, and \(k\).

### Common Weak Answer
“Just raise every ANN parameter until latency breaks.”

### Canonical Lesson
- ID: `RET-06.03`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/03-Vector-Search-Tuning-and-Dense-Retrieval-Diagnostics.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q11 — Boundary

### Question
When should a missing-relevant-document failure be investigated as a dense-retrieval (RET-06) stage issue rather than a reranking (RET-09) or hybrid-fusion (RET-08) issue?

### Expected Answer
Investigate as RET-06 when the document never appears in the dense candidate set under the configured vector search—especially when exact/ANN diagnostics show representation or ANN-neighbor failures. Move to RET-08 when multiple retrievers/fusion determine whether dense candidates enter the fused pool. Move to RET-09 when the document is already in the candidate pool but final ordering after rerank discards it. Do not retune ANN to “fix” a reranker that never saw the ID, and do not teach BM25/fusion mechanics inside RET-06 beyond this hand-off.

### What the Interviewer Is Testing
Stage ownership: dense candidates vs fusion vs rerank.

### Common Weak Answer
“Reranking always fixes missing dense results” or a full hybrid/rerank tutorial.

### Canonical Lesson
- ID: `RET-06.README`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/README.md`

### Difficulty
`senior`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q12 — Boundary

### Question
How would you choose dense retrieval over lexical retrieval for a query class without turning the answer into a BM25 tutorial or a hybrid-system design review?

### Expected Answer
Choose dense when the information need is better captured by learned similarity than by term overlap (paraphrase, vocabulary mismatch) *and* you can maintain an embedding compatibility contract and validate neighbor quality (exact reference / measured ANN behavior). Keep lexical (RET-05) when exact identifiers, rare tokens, or auditable term matching dominate. Hybrid fusion (RET-08) is a separate decision after each channel’s failure profile is understood—not a RET-06 default. Formal A/B methodology lives in RET-10; here the judgment is dense-channel suitability and contract readiness.

### What the Interviewer Is Testing
RET-05↔RET-06 decision without absorbing RET-05/08/10.

### Common Weak Answer
“Vectors are always better than keyword search.”

### Canonical Lesson
- ID: `RET-06.01`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md`

### Difficulty
`mid`

### Tags
- type: `boundary`
- origin: `new-ir`

---
