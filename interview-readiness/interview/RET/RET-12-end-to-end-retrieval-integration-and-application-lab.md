---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-12.01
  - RET-12.02
  - RET-12.03
  - RET-12.04
  - RET-12.README
concepts_tested:
  - Consumer-independent retrieval architecture and contracts
  - Constraint enforcement and failure semantics
  - Evidence packaging and downstream integration
  - End-to-end evaluation and design review
---

# Interview Set — End-to-End Retrieval Integration & Application Lab (RET-12)

> **Mode:** test · Canonical teaching remains in RET-12  
> Technique depth lives in RET-02–RET-09; evaluation methodology in RET-10 and diagnostics in RET-11 are referenced, not re-owned. Questions test integration decisions, not implementation steps.

## Source Note

- **Adapted / deepened** from RET-12 interview-preparation prompts.
- **New IR framing** for contract, failure-semantics, and boundary questions.

---

## Q1 — Why

### Question
Why design retrieval as a consumer-independent capability instead of embedding it in a RAG application?

### Expected Answer
Design retrieval as a consumer-independent capability because multiple consumers (RAG assistant, search UI, lookup API, research tool) would otherwise each reimplement query handling, filtering, ranking, and provenance. Mechanism: that duplication causes inconsistent behavior and duplicated effort; a stable contract lets retrieval be tested and evaluated independently of generation or presentation. Trade-off/boundary: retrieval owns finding, ordering where applicable, and returning evidence; the consumer owns what to do with it. Misconception: “RAG is the only use case, so it’s fine to couple.” Decision: expose a versioned retrieval contract and keep generation/presentation outside that boundary.

### What the Interviewer Is Testing
Architectural separation of concerns.

### Common Weak Answer
"RAG is the only use case, so it's fine to couple."

### Canonical Lesson
- ID: `RET-12.01`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/01-End-to-End-Retrieval-Architecture-and-Acceptance-Criteria.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q2 — Architecture / Boundary

### Question
What belongs inside the online retrieval boundary, and what stays upstream or downstream?

### Expected Answer
Inside the online retrieval boundary: request validation, config resolution, stage execution, structured constraint enforcement, candidate generation and (if needed) combination, optional ranking, result normalization, identity/provenance, and execution status. Mechanism: upstream corpus preparation and indexing (RET-02–RET-04) are not necessarily in the request path; downstream presentation, generation, and business workflows consume evidence. Trade-off/boundary: logical responsibilities need not be separate services, but contracts must still be clear. Misconception: “everything from ingestion to the LLM answer.” Decision: draw the online boundary at evidence delivery with status, and keep preparation upstream and consumption downstream.

### What the Interviewer Is Testing
Boundary clarity.

### Common Weak Answer
"Everything from ingestion to the LLM answer."

### Canonical Lesson
- ID: `RET-12.01`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/01-End-to-End-Retrieval-Architecture-and-Acceptance-Criteria.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
How would you define the response contract so a consumer can tell what was actually executed?

### Expected Answer
Define a response contract that makes execution transparent. Mechanism: per result include stable `document_id`/`chunk_id`, source ID, rank, score with score type, and provenance; per response include request ID, status, executed stages, and constraint outcomes (applied, unsupported, skipped, relaxed) with requested versus executed. Trade-off/boundary: the consumer must not assume a requested constraint was enforced; rank and score are not interchangeable; scores from different sources shouldn’t be compared without a justified policy—version the contract. Misconception: “return a list of texts and scores.” Decision: ship contract fields that distinguish requested vs executed behavior so consumers can fail safely.

### What the Interviewer Is Testing
Contract design and transparency.

### Common Weak Answer
"Return a list of texts and scores."

### Canonical Lesson
- ID: `RET-12.01`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/01-End-to-End-Retrieval-Architecture-and-Acceptance-Criteria.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q4 — Failure Analysis

### Question
A mandatory constraint can't be enforced by the selected source and there's no other trusted enforcement point. What should the system return, and why not partial results?

### Expected Answer
Fail closed when a mandatory constraint cannot be enforced and no trusted enforcement point exists. Mechanism: don’t return candidates that might violate the constraint; don’t skip/relax/downgrade it; return a defined constraint-enforcement failure that names the constraint; keep the failure distinct from a successful empty result. Partial results aren’t an acceptable fallback because they’d still be unverified for eligibility. Trade-off/boundary: authorization constraints are never relaxable preferences; detailed predicate/filter semantics are RET-07. Misconception: “return whatever the source gave and log a warning.” Decision: prefer a named enforcement failure over unverified candidates.

### What the Interviewer Is Testing
Safety-first failure semantics.

### Common Weak Answer
"Return whatever the source gave and log a warning."

### Canonical Lesson
- ID: `RET-12.01`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/01-End-to-End-Retrieval-Architecture-and-Acceptance-Criteria.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q5 — Definition / Distinctions

### Question
Distinguish success, empty, partial, and failed retrieval outcomes. Why can't an empty list represent them all?

### Expected Answer
Success means sources completed and results returned. Empty means sources completed with mandatory constraints enforced and no eligible results. Partial means some sources failed while others completed, possibly with results. Failed means required retrieval couldn’t complete safely, including constraint-enforcement failure. Mechanism: an empty list conflates a valid “nothing found” with outages and enforcement failures, which would mislead consumers and hide defects. Trade-off/boundary: status is part of the contract, not optional metadata. Misconception: “no results means nothing matched.” Decision: return distinct statuses so consumers can choose reject, warn, or proceed based on policy.

### What the Interviewer Is Testing
Status semantics.

### Common Weak Answer
"No results means nothing matched."

### Canonical Lesson
- ID: `RET-12.01` / `RET-12.03`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/01-End-to-End-Retrieval-Architecture-and-Acceptance-Criteria.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — Trade-off

### Question
Single-source versus multi-source retrieval, and partial results versus fail-fast: how do you decide?

### Expected Answer
Single-source is simpler to operate and debug; add sources only when workload evidence shows complementary coverage, accepting extra calls, failure modes, dedupe, provenance complexity, cost, and test burden (candidate combination itself is RET-08). Mechanism for partial vs fail-fast: partial results improve availability but reduce completeness, so allow them only when policy permits, mandatory constraints still hold for every returned result, and the response clearly marks incompleteness. Trade-off/boundary: a compliance workflow may require all sources; a discovery UI may accept a warning. Misconception: “more sources is always more robust.” Decision: choose source count and incompleteness policy from workload evidence and constraint criticality, not from default hybrid fashion.

### What the Interviewer Is Testing
Workload-driven integration trade-offs.

### Common Weak Answer
"More sources is always more robust."

### Canonical Lesson
- ID: `RET-12.02`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/02-Implementing-the-Retrieval-Pipeline.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q7 — Why

### Question
Why separate provider adapters from pipeline orchestration, and why not let provider-specific result shapes leak to consumers?

### Expected Answer
Separate adapters from orchestration so policy stays provider-agnostic. Mechanism: adapters translate common requests into provider operations and normalize provider results; orchestration owns policy such as partial failures and status. Leaking provider payloads couples consumers to a backend and breaks portability. Trade-off/boundary: preserve provider IDs separately for diagnostics, but keep the shared identity stable across rebuilds; normalize known differences and reject unexpected shapes rather than silently repairing missing identifiers or provenance. Misconception: “pass the provider response through for flexibility.” Decision: enforce a normalized evidence contract at the adapter boundary and keep orchestration on that contract only.

### What the Interviewer Is Testing
Modularity and contract strictness.

### Common Weak Answer
"Pass the provider response through for flexibility."

### Canonical Lesson
- ID: `RET-12.02`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/02-Implementing-the-Retrieval-Pipeline.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q8 — Why

### Question
Why is a provider's claim that it enforced a filter not sufficient for permission-sensitive retrieval?

### Expected Answer
A provider’s claim that it enforced a filter is not an authorization boundary. Mechanism: provider-side filtering and local verification help but aren’t sufficient—scope should be derived from trusted identity, snapshotted and validated; callers shouldn’t be able to widen it; and evidence should be verified before release. Real-provider evidence is needed before claiming mandatory filters are enforced; an adapter attestation isn’t proof. Trade-off/boundary: packaging is also not authorization, and permissions can change after retrieval; enterprise-wide policy is ENT. Misconception: “the vector DB handles the filter, so we’re secure.” Decision: enforce permission scope from trusted identity with fail-closed semantics, independent of provider marketing claims.

### What the Interviewer Is Testing
Security boundary in integration.

### Common Weak Answer
"The vector DB handles the filter, so we're secure."

### Canonical Lesson
- ID: `RET-12.02`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/02-Implementing-the-Retrieval-Pipeline.md`

### Difficulty
`senior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q9 — How

### Question
How should identity, scores, and overlapping chunks be handled when packaging evidence for consumers?

### Expected Answer
Keep `(document_id, chunk_id)` as the durable evidence identity; titles, URLs, and positions aren't identity. Preserve final order and each source observation with score and source; don't average incomparable scores or fabricate a final score when a ranker only returns an order. Exact duplicate identities are errors; distinct overlapping chunks are valid. A consumer may merge display excerpts only if it keeps references to every contributing chunk. Provenance must come from a trusted source of record and must remain missing if missing.

### What the Interviewer Is Testing
Evidence-contract care.

### Common Weak Answer
"Concatenate overlapping chunks and use the document URL as the ID."

### Canonical Lesson
- ID: `RET-12.03`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/03-Evidence-Packaging-and-Downstream-Integration.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q10 — Scenario

### Question
Your RAG consumer receives a `partial` retrieval status. What should it do, and what does citation validation prove?

### Expected Answer
Apply a workload-specific completeness policy: a strict consumer can reject partial coverage; a search UI might show a warning. Check status and constraint outcomes, not just whether items exist. Never convert partial to success or provider failure into an empty result. Citation validation shows only that cited IDs were among the supplied evidence, not that passages support the claim; render citations from trusted evidence metadata and treat retrieved text as untrusted data. Generation quality is evaluated separately and is LLM-domain.

### What the Interviewer Is Testing
Downstream integration judgment.

### Common Weak Answer
"Generate anyway; the citations are valid."

### Canonical Lesson
- ID: `RET-12.03`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/03-Evidence-Packaging-and-Downstream-Integration.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q11 — How

### Question
How do you evaluate the integrated system end to end without re-teaching RET-10 and RET-11?

### Expected Answer
Evaluate the integrated system by sequencing gates, not by inventing a new methodology. Mechanism: run deterministic checks first—contract, integration, evidence integrity (identity, ranking consistency, provenance, constraint integrity, status distinguishability)—then retrieval evaluation using the RET-10 workload, judgments, and baselines, then failure and regression validation (diagnostics from RET-11), operational acceptance, and architecture review. Trade-off/boundary: fix acceptance criteria before running, version the workload and configuration, inspect segments, and include empty, partial, and rejected cases; strong metrics don’t excuse a broken contract. Misconception: “compute Recall@10 and ship.” Decision: require contract/status integrity before metric claims, and reuse RET-10/11 rather than redefining them in RET-12.

### What the Interviewer Is Testing
Integrated validation with ownership discipline.

### Common Weak Answer
"Compute Recall@10 and ship."

### Canonical Lesson
- ID: `RET-12.04`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/04-End-to-End-Evaluation-and-Design-Review.md`

### Difficulty
`senior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
During design review, one query fails badly. How do you decide whether it justifies redesign, and which chapters own the follow-up?

### Expected Answer
Determine whether it's isolated, systematic, or significant for the workload, and weigh severity (a contract or constraint failure outweighs a small secondary metric move). One badly failing query alone rarely justifies redesign unless it represents a high-severity class or a workload-critical failure mode; once prevalence and severity are clear, scope the fix to the owning stage. Use RET-11 methods to diagnose, RET-10 to quantify against a baseline, and the earlier chapters for the specific stage: ingestion/chunking/indexing (RET-02–RET-04), retrieval and query (RET-05–RET-07), candidates and ranking (RET-08/RET-09). Record the decision and limitations. RET-12 integrates; it doesn't replace them. Deployment is PROD, agent orchestration is AGT.

### What the Interviewer Is Testing
Judgment and ownership-aware scoping.

### Common Weak Answer
"Redesign the pipeline around that query."

### Canonical Lesson
- ID: `RET-12.04` / `RET-12.README`
- Path: `docs/04-RET/RET-12-End-to-End-Retrieval-Integration-and-Application-Lab/04-End-to-End-Evaluation-and-Design-Review.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`
