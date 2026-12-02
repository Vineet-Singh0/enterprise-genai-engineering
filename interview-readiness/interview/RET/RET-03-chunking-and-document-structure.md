---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-03.01
  - RET-03.02
  - RET-03.03
  - RET-03.README
concepts_tested:
  - Retrieval granularity and chunking objectives
  - Chunking strategies, boundaries, and overlap
  - Structure and context preservation, chunk comparison
---

# Interview Set — Chunking & Document Structure (RET-03)

> **Mode:** test · Canonical teaching remains in RET-03  
> Extraction (RET-02), indexes (RET-04), and evaluation methodology (RET-10) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from RET-03 interview prompts and self-checks.
- **New IR framing** for scenario, boundary, and decision-record questions.

---

## Q1 — Definition

### Question
What is retrieval granularity, and why might a retrieval unit differ from the source document?

### Expected Answer
Retrieval granularity is the level of detail a retrieval unit represents relative to the source. Mechanism: a single document often contains multiple topics or procedures, so the searchable/returnable unit may be a section, passage, or structured row rather than the whole file—returning the whole document can bury the useful part, while tiny units can strip required conditions. Trade-off/boundary: suitability depends on content type and information need, not token size alone; extraction fidelity is RET-02, indexing is RET-04. Misconception: “chunks exist only to fit the model context window.” Decision: choose the minimum useful unit that still carries required context for the stated need, and record that objective before tuning size parameters.

### What the Interviewer Is Testing
Core vocabulary and the focus-versus-context framing.

### Common Weak Answer
"Chunks are just pieces that fit the model's context window."

### Canonical Lesson
- ID: `RET-03.01`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/01-Retrieval-Granularity-and-Chunking-Objectives.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why are smaller chunks not always more precise, and larger chunks not always better for context?

### Expected Answer
Size is not a proxy for precision or context quality. Mechanism: small chunks can separate facts from conditions, prerequisites, or qualifiers that make them actionable; large chunks can mix unrelated material, hide the needed span, or blow downstream context budgets. A larger coherent section can still be focused; a small self-contained fact can still be complete. Trade-off/boundary: determine the minimum useful unit and the context that must travel with it for the information need—do not optimize token length alone. Misconception: “smaller = more precise; larger = more context.” Decision: inspect representative needs against unit contents and revise the granularity objective before changing size knobs.

### What the Interviewer Is Testing
Rejection of size heuristics.

### Common Weak Answer
"Smaller is more precise; larger is more context."

### Canonical Lesson
- ID: `RET-03.01`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/01-Retrieval-Granularity-and-Chunking-Objectives.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
How would you choose granularity for a corpus of FAQs, API references, and runbooks?

### Expected Answer
Choose granularity per content type, not with one global size. Mechanism: for FAQs, API refs, and runbooks separately, identify expected information needs, the minimum useful content unit, context that must stay attached, and hard size limits; form a granularity hypothesis; inspect representative outputs; refine the objective before tweaking parameters; record decision and rationale. Trade-off/boundary: FAQs may be near Q&A-sized units while runbooks need step+condition cohesion—one 500-token setting will mis-serve some types. Misconception: “use 500-token chunks everywhere.” Decision: publish per-type chunking objectives and revisit when content structure or needs change, not when a single metric wobbles.

### What the Interviewer Is Testing
Objective-first process.

### Common Weak Answer
"Use 500-token chunks everywhere."

### Canonical Lesson
- ID: `RET-03.01`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/01-Retrieval-Granularity-and-Chunking-Objectives.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q4 — Why

### Question
Why can a fixed-size chunker satisfy every size limit and still produce poor retrieval units?

### Expected Answer
Size compliance measures length, not meaning or boundary quality. Mechanism: fixed windows ignore logical boundaries, so they can split a condition from its action, a heading from its body, or a table from its header; token-based splitting aligns with a tokenizer but still does not preserve discourse structure. Trade-off/boundary: fixed-size is simple and predictable and can fit some homogeneous content, but “under the limit” is not a quality proof. Misconception: “fine as long as chunks are under the token limit.” Decision: treat fixed-size as a baseline or fallback, and prefer structure-aware boundaries when meaning depends on intact sections—validate by inspecting split failures, not averages.

### What the Interviewer Is Testing
Distinguishing size measurement from boundary quality.

### Common Weak Answer
"It is fine as long as chunks are under the token limit."

### Canonical Lesson
- ID: `RET-03.02`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/02-Chunking-Strategies-and-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q5 — Trade-off

### Question
Compare recursive, structure-aware, and semantic chunking. When would you prefer structure-aware over semantic?

### Expected Answer
Recursive tries ordered separators and falls back to finer ones—it respects preferred boundaries but does not understand meaning. Structure-aware uses explicit organization (headings, sections) and works well when structure is trustworthy, with explicit handling for oversized units. Semantic uses meaning/topic-change signals and helps where structure is weak, at the cost of complexity and potentially unstable boundaries. Trade-off/boundary: prefer structure-aware for well-formed technical docs with reliable headings; reserve semantic when structure is missing or misleading. Misconception: “semantic is most advanced, so always use it.” Decision: pick the simplest strategy that preserves the boundaries your needs require, and only add semantic segmentation when structure-aware inspection fails.

### What the Interviewer Is Testing
Strategy selection by source characteristics.

### Common Weak Answer
"Semantic chunking is the most advanced, so use that."

### Canonical Lesson
- ID: `RET-03.02`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/02-Chunking-Strategies-and-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q6 — Debugging

### Question
Results often contain incomplete procedures, and a teammate proposes raising overlap. What evidence do you request first?

### Expected Answer
Inspect source-versus-chunk evidence before changing overlap. Mechanism: identify which condition or steps got separated and whether the failure is a wrong boundary or a unit that is simply too small for a multi-step procedure. Overlap can help short spans that cross a cut; it does not reassemble a multi-chunk procedure, reattach headings, or restore lost structure, and it adds storage, tokens, and near-duplicate candidates. Trade-off/boundary: smallest plausible overlap only after confirming a boundary-crossing symptom. Misconception: “increase overlap to 30% and re-index.” Decision: fix segmentation/granularity when procedures are incomplete across units; use overlap as a narrow cross-boundary patch, not a general quality lever.

### What the Interviewer Is Testing
Root-cause thinking about boundaries versus parameters.

### Common Weak Answer
"Increase overlap to 30% and re-index."

### Canonical Lesson
- ID: `RET-03.02`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/02-Chunking-Strategies-and-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q7 — How

### Question
A paragraph exceeds your maximum chunk size. How do you design fallback behavior, and what do you record for reproducibility?

### Expected Answer
Define oversized-unit fallback explicitly rather than relying on library defaults. Mechanism: split at the next-best boundary in a declared separator order, then sentence or token limits as last resort, avoiding cuts inside atomic items (IDs, code fences, table rows) where possible. Record strategy, size measurement/tokenizer, overlap, separator order, structure assumptions, and rules version so generation is reproducible, and inspect size distributions—not only averages. Trade-off/boundary: fallbacks that maximize “fit” can still destroy meaning. Misconception: “the library handles it.” Decision: ship a versioned fallback policy with validation samples for long paragraphs so operators can reproduce and revise boundaries safely.

### What the Interviewer Is Testing
Production robustness and reproducibility.

### Common Weak Answer
"The library handles it."

### Canonical Lesson
- ID: `RET-03.02`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/02-Chunking-Strategies-and-Boundaries.md`

### Difficulty
`senior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q8 — Trade-off

### Question
Compare self-contained, context-enriched, and relationship-associated chunks. When would you pick each?

### Expected Answer
Self-contained chunks carry enough text to interpret alone—good for short facts, at the cost of larger or repetitive units. Context-enriched chunks add a small accurate label (e.g., heading path) when a little structure resolves ambiguity, keeping enrichment distinguishable from source text. Relationship-associated chunks stay focused and link to a parent section when the broader section is too large to copy—requiring the consumer to resolve the link. Trade-off/boundary: these patterns can combine; none substitutes for faithful structure. Misconception: “prepend the whole document title and summary to every chunk.” Decision: pick the lightest context-preservation mode that makes units interpretable for the need, and verify the consumer actually uses enrichment or links.

### What the Interviewer Is Testing
Context-preservation design.

### Common Weak Answer
"Prepend the whole document title and summary to every chunk."

### Canonical Lesson
- ID: `RET-03.03`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/03-Structure-Context-Preservation-and-Chunk-Comparison.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q9 — Why

### Question
Why might storing parent identifiers fail to improve interpretation?

### Expected Answer
A parent relationship stored only in metadata helps only if the consuming system resolves it and knows when to fetch it. Mechanism: if the application never loads the parent, ambiguity remains in the retrieved unit; likewise, a heading path like “Limits” may not disambiguate which setting’s limit is meant. Trade-off/boundary: relationship-associated design shifts work to the consumer contract—chunking alone cannot guarantee interpretation. Misconception: “metadata always restores context.” Decision: verify end-to-end that parent/context fields are fetched and applied, or switch to self-contained/context-enriched text when resolution is unreliable.

### What the Interviewer Is Testing
End-to-end thinking about context.

### Common Weak Answer
"Metadata always restores context."

### Canonical Lesson
- ID: `RET-03.03`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/03-Structure-Context-Preservation-and-Chunk-Comparison.md`

### Difficulty
`senior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q10 — Scenario

### Question
A configuration table is chunked by row, and answers about "timeout" keep citing values without units or column meaning. What do you change?

### Expected Answer
Row-only chunks lost header semantics, so numeric values are uninterpretable without column meaning and units. Mechanism: preserve table structure—keep header↔row relationships (group related rows, or carry column labels with each row), and/or associate each row chunk with table identity and caption, keeping enrichment faithful to the source. Trade-off/boundary: bigger chunk size alone may still omit headers or mix unrelated tables. Misconception: “use a bigger chunk size.” Decision: redesign table chunking for header fidelity, confirm the downstream consumer uses the added context, and re-inspect outputs on representative table passages before re-indexing broadly.

### What the Interviewer Is Testing
Content-type-specific structure handling.

### Common Weak Answer
"Use a bigger chunk size."

### Canonical Lesson
- ID: `RET-03.03`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/03-Structure-Context-Preservation-and-Chunk-Comparison.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q11 — Failure Analysis

### Question
How do you compare two chunking outputs without confusing tidiness with quality, and what can that comparison not claim?

### Expected Answer
Compare chunking systems on the same representative sources—including long sections, tables, lists, code, and multi-paragraph procedures—scoring contextual completeness, boundary quality, redundancy, and interpretability with concrete examples, then record the decision and revisit triggers. Mechanism: treat the comparison as an inspection of retrieval-unit representations, not as a retrieval-effectiveness experiment. Trade-off/boundary: uniform sizes look tidy but can still destroy meaning; rank-quality claims and controlled A/B methodology belong to RET-10. Misconception: “pick the most uniform chunk sizes.” Decision: choose the strategy that preserves needed context on hard samples, and defer effectiveness claims until evaluation on the retrieval task.

### What the Interviewer Is Testing
Disciplined inspection with ownership humility.

### Common Weak Answer
"Pick the one with the most uniform chunk sizes."

### Canonical Lesson
- ID: `RET-03.03`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/03-Structure-Context-Preservation-and-Chunk-Comparison.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
Retrieval for a policy question returns an incomplete passage. Which chunking hypotheses are in scope, and which belong elsewhere?

### Expected Answer
In-scope chunking hypotheses: a boundary that split a condition from an amount, granularity that is too fine, lost structural context, or unresolved parent links. Elsewhere: extraction dropped text (RET-02); index missing/stale entries (RET-04); filters or query transformation (RET-07); candidate generation or ranking effects (RET-08/09); cross-stage root cause with evidence (RET-11). Trade-off/boundary: chunking can explain incomplete units but not the whole failure chain. Misconception: “re-chunk everything and see if it improves.” Decision: confirm unit incompleteness on source-aligned inspection first; only then change chunking, and hand off when the unit is complete in the corpus/index but still fails later stages.

### What the Interviewer Is Testing
Ownership-aware reasoning.

### Common Weak Answer
"Re-chunk everything and see if it improves."

### Canonical Lesson
- ID: `RET-03.README`
- Path: `docs/04-RET/RET-03-Chunking-and-Document-Structure/README.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`
