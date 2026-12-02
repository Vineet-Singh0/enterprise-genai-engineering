---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-07.01
  - RET-07.02
  - RET-07.03
  - RET-07.README
concepts_tested:
  - Query normalization, rewriting, expansion, decomposition, routing
  - Metadata filters and hard constraints versus preferences
  - Filter execution, empty results, and query diagnostics
---

# Interview Set — Query Processing & Metadata Constraints (RET-07)

> **Mode:** test · Canonical teaching remains in RET-07  
> Retriever mechanics (RET-05/06), fusion (RET-08), general diagnostics (RET-11), agent planning (AGT), and enterprise authorization (ENT) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from RET-07 lessons, exercises, and completion criteria.
- **New IR framing** for constraint, empty-result, and boundary questions.

---

## Q1 — Definition

### Question
Distinguish query normalization, rewriting, and expansion, with an example of each.

### Expected Answer
Normalization standardizes representation while preserving meaning (trimming whitespace, or mapping a documented alias). Rewriting expresses the same need in a retrieval-friendlier form (resolving “it” to `worker-v2` when context supports it). Expansion adds alternative terminology to broaden discovery (adding “process termination”). Mechanism: they address different problems—consistency, intent expression, and vocabulary coverage—with different risk profiles. Trade-off/boundary: keep the original query as the reference for audit and fallback; fusion of multi-query lists is RET-08. Misconception: “all three just clean up the query.” Decision: choose the lightest transform that fixes a defined retrieval problem, and reject transforms that cannot prove need preservation.

### What the Interviewer Is Testing
Precise vocabulary and awareness of risk differences.

### Common Weak Answer
"All three just clean up the query."

### Canonical Lesson
- ID: `RET-07.01`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/01-Query-Normalization-Rewriting-and-Expansion.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why can a rewrite keep every keyword and still change the information need?

### Expected Answer
Keeping keywords does not preserve meaning: need also lives in negation, conditions, scope, quoted text, uncertainty, relationships, and question type. Mechanism: “not deployed” becoming “deployed,” dropping a time range, or turning “might have caused” into “caused” changes the request; a fluent LLM rewrite can invent unsupported causes while retaining entities. Trade-off/boundary: term overlap with the original is a weak safety check. Misconception: “as long as the entities are kept, it is fine.” Decision: validate rewrites against the full information need—including negations and constraints—and fall back to the original when preservation is uncertain.

### What the Interviewer Is Testing
Intent preservation.

### Common Weak Answer
"As long as the entities are kept, it is fine."

### Canonical Lesson
- ID: `RET-07.01`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/01-Query-Normalization-Rewriting-and-Expansion.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
How would you validate an LLM-generated rewrite before using it for retrieval?

### Expected Answer
Validate LLM rewrites defensively before they become the retrieval query. Mechanism: extract entities, conditions, and constraints from the original; rewrite only when a defined ambiguity or retrieval problem exists; check the candidate for unsupported entities, causes, or changed conditions using deterministic checks (identifiers, known constraints) plus optional model-assisted review; reject uncertain rewrites and fall back to the original. Trade-off/boundary: model validation is fallible; when ambiguity matters, preserve it or ask for clarification. Misconception: “trust the model if the rewrite reads well.” Decision: gate retrieval on need-preservation checks, not fluency.

### What the Interviewer Is Testing
Defensive handling of model output.

### Common Weak Answer
"Trust the model if the rewrite reads well."

### Canonical Lesson
- ID: `RET-07.01`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/01-Query-Normalization-Rewriting-and-Expansion.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
When would you use multi-query retrieval versus decomposition, and what risks does each add?

### Expected Answer
Use multi-query for several formulations of one need to cover vocabulary differences—risks include duplicates, drift, and cost. Use decomposition when the need has distinct evidence requirements (deployment change, failure evidence, related incidents), possibly dependent—risks include lost context, lost exclusions, lost relationships, and scope expansion. Mechanism: do not decompose merely because a query is long; do not flood variants without a defined gap. Trade-off/boundary: combining result lists is fusion (RET-08). Misconception: “generate ten queries and merge them.” Decision: pick multi-query for paraphrase coverage of one need, decomposition for separable evidence goals, and require traces that prove constraints survived.

### What the Interviewer Is Testing
Selecting techniques based on problem type.

### Common Weak Answer
"Generate ten queries and merge them."

### Canonical Lesson
- ID: `RET-07.01`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/01-Query-Normalization-Rewriting-and-Expansion.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Definition / Distinctions

### Question
What is the difference between a hard constraint and a relevance preference? Give an example where the wording is ambiguous.

### Expected Answer
A hard constraint defines eligibility: violators are ineligible regardless of similarity (production only, permitted tenant, exclude staging). A preference helps order eligible results (prefer recently resolved). Mechanism: “prefer recent incidents” versus “only incidents from the last 30 days” differ materially—if ambiguity matters, apply a defined interpretation policy or ask. Trade-off/boundary: keep mandatory predicates, preferences, and unresolved conditions in separate representations so filters never silently absorb soft language. Misconception: “turn every condition into a filter.” Decision: classify each condition as hard, preference, or unresolved before execution, and never let preferences override access or eligibility.

### What the Interviewer Is Testing
Faithful constraint modeling.

### Common Weak Answer
"Turn every condition into a filter."

### Canonical Lesson
- ID: `RET-07.02`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/02-Metadata-Filters-and-Structured-Constraints.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — Trade-off

### Question
Compare pre-filtering and post-filtering. What does neither guarantee?

### Expected Answer
Pre-filtering restricts candidate search to eligible records per engine semantics, helping use a candidate budget; but implementation, efficiency, and exactness vary by engine. Post-filtering retrieves first and removes ineligible records, so it can return fewer than requested (20 candidates, 12 staging, 8 left) even if more eligible records exist. Neither guarantees completeness or exact top-k over all eligible records, and post-filtering must not return ineligible records to fill the count. Choose the path with eyes open to short or empty result sets, and document which filter mode the system uses so operators do not assume complete eligible top-k. Vector and index mechanics belong to RET-06/RET-04.

### What the Interviewer Is Testing
Execution-aware filter reasoning.

### Common Weak Answer
"Pre-filtering is always better."

### Canonical Lesson
- ID: `RET-07.02`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/02-Metadata-Filters-and-Structured-Constraints.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q7 — Scenario

### Question
A user asks "How many production timeout incidents involving worker-v2 occurred in October?" What retrieval approach fits and why?

### Expected Answer
This need is an aggregation over authoritative structured records, not a “find similar text” task. Mechanism: issue a structured query with production, service, and date predicates plus access scope, and compute the count from eligible records. A limited semantic top-k set is not authoritative for an exact count; text retrieval with metadata constraints fits “find reports explaining…” questions, while a specific ID is direct structured lookup. Trade-off/boundary: preserve access constraints in either path. Misconception: “retrieve top-k with vector search and count them.” Decision: route count/aggregation needs to structured query paths; use semantic retrieval only when the need is explanatory evidence discovery.

### What the Interviewer Is Testing
Method selection by information need.

### Common Weak Answer
"Retrieve top-k with vector search and count them."

### Canonical Lesson
- ID: `RET-07.02`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/02-Metadata-Filters-and-Structured-Constraints.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q8 — Failure Analysis

### Question
A model-generated filter omitted the tenant predicate in a hybrid retrieval setup. What went wrong in design, and what properties should hold?

### Expected Answer
Access scope must come from trusted identity and authorization, not user text or model output. User constraints may narrow but never expand scope; model-generated filters cannot override mandatory restrictions; every retrieval path must preserve them; failure to construct a mandatory condition must not become an unrestricted query; empty results do not justify relaxing tenant restrictions. Apply mandatory tenant/scope predicates from a trusted control plane before optional model-proposed filters so a generation miss cannot widen eligibility. Filtering out unauthorized records at the end is weak defense because they may already have affected model context or caches. Enterprise-wide policy is ENT.

### What the Interviewer Is Testing
Security boundary at the retrieval layer.

### Common Weak Answer
"Add a post-check on the final answer."

### Canonical Lesson
- ID: `RET-07.02`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/02-Metadata-Filters-and-Structured-Constraints.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q9 — Why

### Question
Why is an empty result not automatically a defect, and why does "remove filters until something returns" fail?

### Expected Answer
An empty result can be correct for a valid restrictive request (genuine absence of eligible evidence). Mechanism: silently dropping constraints changes the query meaning—for example returning staging incidents as if they met a production requirement—so “get something back” becomes a correctness failure. Trade-off/boundary: any fallback must be explicit, preserve mandatory constraints (including authorization), and be communicated (e.g., offer a wider date range while keeping production). Misconception: “relax filters in steps to guarantee non-empty output.” Decision: treat empty as a valid outcome unless diagnostics prove predicate/execution error; only offer user-visible, constraint-preserving widenings.

### What the Interviewer Is Testing
Constraint integrity under pressure for results.

### Common Weak Answer
"Relax filters in steps to guarantee non-empty output."

### Canonical Lesson
- ID: `RET-07.03`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/03-Filter-Execution-Empty-Results-and-Query-Diagnostics.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q10 — Debugging

### Question
A filtered query returns zero results. Walk through your investigation.

### Expected Answer
Did execution complete (timeouts converted to empty lists)? Was the intended predicate built correctly (field name, type, value, grouping, date boundaries, timezone)? Do eligible records exist in the same index snapshot? Missing/null metadata or stale index state? If eligible records exist, could candidate generation (approximate search budget), a branch missing the filter, or downstream processing have removed them? Use incremental counts to find the predicate where the count hits zero, then verify against an authoritative count; keep diagnostics inside the authorized scope. If evidence cannot separate the branches, report uncertainty.

### What the Interviewer Is Testing
Structured, evidence-based triage for query/filter failures.

### Common Weak Answer
"Drop filters to see if results appear."

### Canonical Lesson
- ID: `RET-07.03`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/03-Filter-Execution-Empty-Results-and-Query-Diagnostics.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q11 — Why

### Question
Why do constraint correctness, candidate completeness, and ranking quality need separate treatment?

### Expected Answer
Filter-correct results can still miss eligible relevants and still be poorly ordered. Mechanism: returned records may all satisfy the filter while eligible, relevant records were never discovered (approximate search, small exploration budget) and while order among eligible items is poor—so “everything passed the filter” does not imply completeness or good ranking. Trade-off/boundary: diagnostics should show requested limit, candidate budget, candidates generated, candidates passing constraints, results returned, and whether search exhausted or hit a budget. Misconception: “everything passed the filter, so retrieval is correct.” Decision: measure and debug constraint fidelity, candidate completeness, and ranking quality as separate guarantees with separate owners (RET-07/08/09).

### What the Interviewer Is Testing
Separation of guarantees.

### Common Weak Answer
"Everything passed the filter, so retrieval is correct."

### Canonical Lesson
- ID: `RET-07.03`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/03-Filter-Execution-Empty-Results-and-Query-Diagnostics.md`

### Difficulty
`senior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
Which concerns here belong to RET-07, and which should you hand to other chapters when a query-processing change hurts results?

### Expected Answer
RET-07 owns query transformations, routing, constraint modeling, and filter execution/diagnostics at the query boundary. Mechanism: when a query-processing change hurts results, keep a transformation trace (original, variants, routing, validation, fallback) and hand off by layer—lexical/dense behavior → RET-05/06; combining multi-query or multi-retriever results → RET-08; ordering → RET-09; measurement → RET-10; broad cross-stage diagnosis → RET-11; autonomous planning → AGT; enterprise authorization policy → ENT. Trade-off/boundary: rewriting is not a universal retrieval fix. Misconception: “query rewriting fixes any retrieval problem.” Decision: prove the transform preserved need and constraints; escalate elsewhere once the query boundary is verified.

### What the Interviewer Is Testing
Ownership-aware scoping.

### Common Weak Answer
"Query rewriting fixes any retrieval problem."

### Canonical Lesson
- ID: `RET-07.README`
- Path: `docs/04-RET/RET-07-Query-Processing-and-Metadata-Constraints/README.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`
