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
Normalization standardizes representation while preserving meaning (trimming whitespace, or mapping a documented alias). Rewriting expresses the same need in a retrieval-friendlier form (resolving "it" to `worker-v2` when context supports it). Expansion adds alternative terminology to broaden discovery (adding "process termination"). They address different problems and have different risk profiles. Keep the original query as the reference.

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
Meaning also lives in negation, conditions, scope, quoted text, uncertainty, relationships, and question type. "Not deployed" becoming "deployed", dropping a time range, or turning "might have caused" into "caused" changes the request. A fluent LLM rewrite can add unsupported causes. Preserve the full information need, not just terms.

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
Extract entities, conditions, and constraints from the original; only rewrite when a defined ambiguity or retrieval problem exists; check the candidate for unsupported entities, causes, or changed conditions; deterministic checks for identifiers and known constraints plus optional model-assisted checks; reject uncertain rewrites and fall back to the original query. Model validation is fallible. When ambiguity matters, preserve it or ask for clarification.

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
Multi-query: several formulations of one need to cover vocabulary differences; risk: duplicates, drift, cost. Decomposition: distinct evidence requirements (e.g., deployment change, failure evidence, related incidents), possibly dependent; risks: lost context, lost constraints (exclusions), lost relationships, scope expansion. Do not decompose just because a query is long. Combining result lists is fusion (RET-08).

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
A hard constraint defines eligibility: violators are ineligible regardless of similarity (production only, permitted tenant, exclude staging). A preference helps order eligible results (prefer recently resolved). "Prefer recent incidents" versus "only incidents from the last 30 days" differ materially; if ambiguity matters, apply a defined interpretation policy or ask. Keep mandatory predicates, preferences, and unresolved conditions in separate representations.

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
Pre-filtering restricts candidate search to eligible records per engine semantics, helping use a candidate budget; but implementation, efficiency, and exactness vary by engine. Post-filtering retrieves first and removes ineligible records, so it can return fewer than requested (20 candidates, 12 staging, 8 left) even if more eligible records exist. Neither guarantees completeness or exact top-k over all eligible records, and post-filtering must not return ineligible records to fill the count. Vector and index mechanics belong to RET-06/RET-04.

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
This is an aggregation over authoritative structured records, so use a structured query with the production, service, and date predicates and access scope applied. A limited semantic result set is not authoritative for an exact count. Text retrieval with metadata constraints fits "find reports explaining" questions; a specific ID is direct structured lookup. Preserve access constraints in either path.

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
Access scope must come from trusted identity and authorization, not user text or model output. User constraints may narrow but never expand scope; model-generated filters cannot override mandatory restrictions; every retrieval path must preserve them; failure to construct a mandatory condition must not become an unrestricted query; empty results do not justify relaxing tenant restrictions. Filtering out unauthorized records at the end is weak defense because they may already have affected model context or caches. Enterprise-wide policy is ENT.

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
An empty result can be correct for a valid restrictive request (genuine absence). Silently dropping constraints changes the query meaning (for example returning staging incidents as if they met a production requirement). Any fallback must be explicit, preserve mandatory constraints, and be communicated; for example, offer a wider date range while keeping production and authorization restrictions.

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
Returned records can all satisfy the filter while eligible, relevant records were never discovered (approximate search, small exploration budget) and while order is poor. Do not call a result set complete because each item passed the filter. Diagnostics should show requested limit, candidate budget, candidates generated, candidates passing constraints, results returned, and whether search exhausted or hit a budget.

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
RET-07 owns query transformations, routing, constraint modeling, and filter execution/diagnostics at the query boundary. Lexical and dense behavior → RET-05/06; combining multi-query or multi-retriever results → RET-08; ordering → RET-09; measurement of the change → RET-10; broad cross-stage diagnosis and regression validation → RET-11; autonomous planning → AGT; enterprise authorization policy → ENT. Keep a transformation trace (original, variants, routing, validation, fallback) for investigation.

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
