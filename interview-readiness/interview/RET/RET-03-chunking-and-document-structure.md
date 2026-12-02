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
Granularity is the level of detail a retrieval unit represents. A document may hold several topics or procedures; returning the whole thing can bury the useful part, while very small units can lose context. Suitability depends on content and information needs, not size alone.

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
Small chunks can separate facts from conditions, prerequisites, or qualifiers. Large chunks can combine unrelated material and make the needed portion harder to isolate, or exceed downstream limits. A larger coherent unit is not necessarily unfocused, and a small self-contained fact is not necessarily incomplete. Determine the minimum useful unit and required context for the information need.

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
Treat content types separately. For each, identify expected information needs, the minimum useful content unit, context that must stay available, and hard limits. Form a granularity hypothesis, inspect representative outputs, refine the objective before tweaking parameters, and record the decision and rationale. Do not assume one configuration fits all types.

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
Size compliance measures length, not meaning. Fixed windows ignore logical boundaries, so they can split a condition from its action, a heading from its content, or a table from its header. Token-based splitting aligns size with a tokenizer but still does not preserve meaning. Fixed-size is simple and predictable and can fit some content; the issue is assuming size equals quality.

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
Recursive tries ordered separators and falls back to smaller ones; it respects preferred boundaries but does not understand meaning. Structure-aware uses explicit organization (headings, sections) and works well when structure is reliable, but needs handling for oversized units. Semantic uses meaning/topic-change signals and helps where structure is weak, at the cost of complexity and potentially unstable boundaries. Prefer structure-aware when the source has trustworthy structure, such as well-formed technical docs.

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
Look at the source and the chunks: which condition or steps got separated, and is the boundary wrong or the unit too small? Overlap helps only with short passages crossing a boundary; it does not preserve a multi-chunk procedure, reattach headings, or fix lost structure, and it adds storage, tokens, and near-duplicate results. Start with the smallest overlap that plausibly fixes an observed problem, otherwise fix segmentation.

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
Define the fallback explicitly: split at the next-best boundary in a defined separator order, then at sentence or token limits as a last resort, avoiding splits inside atomic items where possible. Record strategy, size measurement (tokenizer), overlap, separator order, structure assumptions, and rules version so chunk generation can be reproduced. Inspect size distributions, not only averages.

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
Self-contained: short facts interpretable alone, at the cost of larger or repetitive units. Context-enriched: add a small label such as a heading path when a little structural information resolves ambiguity; the label must be accurate and distinguishable from source text. Relationship-associated: keep focused chunks linked to a parent section when the broader section is too large to copy; the consumer must resolve the link. These can be combined.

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
A relationship that exists only in metadata helps only if the consuming system resolves it and knows when to use it. If the application never fetches the parent, the original ambiguity stays. Also, a heading path may not resolve ambiguity by itself, for example a "limit" with no named setting. Verify downstream use, not just stored fields.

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
Rows lost their headers, so values are uninterpretable. Preserve table structure: keep header and row relationships (group related rows, or carry column labels with each row), or associate each row chunk with its table and caption. Keep enrichment faithful to the source. Check whether a downstream consumer actually uses the added context, and re-inspect outputs against representative table passages.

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
Run both on the same representative source, including long sections, tables, lists, code, and multi-paragraph procedures. Score contextual completeness, boundary quality, redundancy, and interpretability with concrete examples, then record the decision and triggers to revisit it. The comparison inspects chunk representations; it does not establish retrieval effectiveness. Rank-quality claims and controlled comparisons belong to RET-10.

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
In scope: boundary splitting a condition from an amount, granularity too fine, context loss, unresolved parent links. Elsewhere: extraction dropped the text (RET-02), index missing or stale entries (RET-04), filters or query transformation (RET-07), candidate or ranking effects (RET-08/RET-09), and cross-stage root cause with evidence (RET-11). Chunking can explain why units are incomplete but not the whole failure.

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
