---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-02.01
  - RET-02.02
  - RET-02.03
  - RET-02.README
concepts_tested:
  - Extraction, normalization, and output validation
  - Identity, metadata, and provenance
  - Corpus quality, freshness, and lifecycle
---

# Interview Set — Document Ingestion & Retrieval-Oriented Processing (RET-02)

> **Mode:** test · Canonical teaching remains in RET-02  
> Chunking (RET-03) and index lifecycle (RET-04) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from RET-02 lesson content and completion criteria.
- **New IR framing** for scenario, trade-off, and boundary questions.

---

## Q1 — Definition

### Question
What is the difference between extraction and normalization, and why keep them separate?

### Expected Answer
Extraction recovers usable content and structure from a source format. Normalization applies controlled transformations (line endings, control characters, recoverable encoding issues) for consistency. They fail differently: a parser can succeed while losing content, and normalization cannot recover what extraction dropped. Separate stages let you diagnose which boundary failed.

### What the Interviewer Is Testing
Stage separation and failure localization.

### Common Weak Answer
"Both are just text cleaning."

### Canonical Lesson
- ID: `RET-02.01`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/01-Document-Extraction-and-Normalization.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why is "the extraction function returned successfully" not evidence of valid output?

### Expected Answer
Success only means no exception. Output can be empty, truncated, reordered, or missing tables. Validate the result: presence, completeness (expected pages/sections), structure, integrity, and transformation safety. A 12-page PDF yielding 9 pages of text should be flagged, with the caveat that page counts can mislead (blank pages, parser reporting).

### What the Interviewer Is Testing
Output-based validation mindset.

### Common Weak Answer
"If no errors are thrown, accept it."

### Canonical Lesson
- ID: `RET-02.01`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/01-Document-Extraction-and-Normalization.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Trade-off

### Question
How conservative should normalization be? Give an example where aggressive cleanup hurts retrieval.

### Expected Answer
Aim for consistent representation, not aggressive cleaning. Removing all line breaks can merge paragraphs; collapsing whitespace can damage tables or code; deduplicating repeated lines can delete legitimate content. Apply transformations only with validation that meaning is preserved, and match processing effort to the cost of information loss for that source.

### What the Interviewer Is Testing
Awareness that cleanup is lossy.

### Common Weak Answer
"Strip everything non-alphanumeric."

### Canonical Lesson
- ID: `RET-02.01`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/01-Document-Extraction-and-Normalization.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q4 — Why

### Question
Why should document identity be distinct from filename, URL, and storage location?

### Expected Answer
A document can move without becoming a new logical document, and unrelated sources can reuse the same filename. Use a logical document ID, a source-version ID, and a processed-representation ID, with namespaces to avoid collisions. Identity gives stable traceability across moves, revisions, and reprocessing.

### What the Interviewer Is Testing
Identity design.

### Common Weak Answer
"Use the file path as the key."

### Canonical Lesson
- ID: `RET-02.02`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/02-Metadata-Identity-and-Provenance.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q5 — Definition / Distinctions

### Question
Distinguish source metadata, ingestion metadata, and provenance. Why must their semantics be explicit?

### Expected Answer
Source metadata describes the document per its source (title, author, publication date). Ingestion metadata describes processing (timestamp, pipeline version, status). Provenance records origin and the path to the processed form, supporting traceability but not proving accuracy or authority. A source modification time and an ingestion time are different events and must not share an ambiguous field.

### What the Interviewer Is Testing
Metadata hygiene.

### Common Weak Answer
"Metadata is any extra field."

### Canonical Lesson
- ID: `RET-02.02`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/02-Metadata-Identity-and-Provenance.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — How

### Question
How would you handle missing, invalid, and conflicting metadata values?

### Expected Answer
Optional and missing: preserve the missing state; do not invent a value. Required and missing: reject or quarantine per explicit policy. Invalid: flag or reject by type, format, or range. Conflicting: apply a documented source-of-truth rule or route for resolution rather than silently taking the latest. Also validate relationships, e.g. a representation pointing at a source version that does not belong to its stated document.

### What the Interviewer Is Testing
Policy-based validation.

### Common Weak Answer
"Fill defaults so the pipeline does not fail."

### Canonical Lesson
- ID: `RET-02.02`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/02-Metadata-Identity-and-Provenance.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q7 — Debugging

### Question
A retrieved passage looks wrong. How do you trace which source and version produced it?

### Expected Answer
Follow explicit relationships: processed-representation ID → derived-from source-version ID → logical document ID → source location and acquisition/processing history. Do not infer from naming conventions or matching titles; if the link or version is uncertain, record the uncertainty. Traceability tells you origin and history, not whether the source is correct.

### What the Interviewer Is Testing
Provenance as an investigation tool.

### Common Weak Answer
"Search the filename in the repo."

### Canonical Lesson
- ID: `RET-02.02`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/02-Metadata-Identity-and-Provenance.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q8 — Definition / Distinctions

### Question
How do you distinguish duplicates, distinct versions, and conflicting documents?

### Expected Answer
Duplicates are the same content ingested repeatedly (compare stable identities, then investigate similarity). Versions are successive states of one logical document and must keep distinct source-version IDs. Conflicts are active documents giving incompatible guidance, needing authority rules or owner review. Similarity alone is not proof of duplication; documents may differ by jurisdiction or effective date.

### What the Interviewer Is Testing
Corpus-quality judgment.

### Common Weak Answer
"Hash the text and drop matches."

### Canonical Lesson
- ID: `RET-02.03`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/03-Corpus-Quality-Freshness-and-Lifecycle.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q9 — Why

### Question
Why can a recent processing timestamp coexist with a stale answer? Which freshness states are involved?

### Expected Answer
Source freshness (content reflects the source's latest state), processing freshness (representation reflects the current source version), and index freshness (retrieval infrastructure exposes the current processed content) can diverge. A recent processing time does not prove the source is current, and a current source does not prove it is retrievable. RET-02 owns source/processing condition; index publication and consistency are RET-04.

### What the Interviewer Is Testing
Layered freshness thinking and ownership.

### Common Weak Answer
"Re-run the pipeline daily."

### Canonical Lesson
- ID: `RET-02.03`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/03-Corpus-Quality-Freshness-and-Lifecycle.md`

### Difficulty
`senior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q10 — Trade-off

### Question
How would you separate blocking conditions from warnings in a corpus readiness decision, and what are the costs of getting it wrong?

### Expected Answer
Be risk-based. Blocking: missing required identity, unusable structure, unresolved critical authority conflict. Warnings: low-impact formatting issues under a documented exception policy. Too strict slows ingestion and creates review backlog; too lax lets corrupted or unauthorized-authority content become available. Where automation cannot judge authority, route for review rather than assume trust. Make blocks, warnings, and exceptions observable.

### What the Interviewer Is Testing
Risk-based acceptance design.

### Common Weak Answer
"A single quality score above a threshold."

### Canonical Lesson
- ID: `RET-02.03`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/03-Corpus-Quality-Freshness-and-Lifecycle.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q11 — Scenario

### Question
A policy PDF is replaced by a revised file at a new URL, and an old version is retired. What should ingestion guarantee, and what is outside its guarantee?

### Expected Answer
Establish continuity of the logical document despite the URL change, assign a new source-version ID, process and validate the new version, keep older representations linked to their own version, and ensure retired content does not remain available as current. If continuity cannot be established, record the uncertainty. Whether the search index actually stopped serving the old version is verified through RET-04 lifecycle checks.

### What the Interviewer Is Testing
Lifecycle handling without owning indexing.

### Common Weak Answer
"Overwrite the old record with the new file."

### Canonical Lesson
- ID: `RET-02.02` / `RET-02.03`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/03-Corpus-Quality-Freshness-and-Lifecycle.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q12 — Architecture / Boundary

### Question
Retrieval quality dropped after a new batch of documents. Which ingestion-side evidence would you check, and which hypotheses belong to other chapters?

### Expected Answer
Ingestion-side: extraction validation outcomes, structure preservation, identity/version links, metadata completeness, duplicates/conflicts, and lifecycle state. Chunk boundaries and context loss → RET-03; index entries, stale or missing state → RET-04; query/filter and ranking effects → RET-07/RET-09; methodical cross-stage diagnosis → RET-11. RET-02 can only establish corpus readiness, not retrieval effectiveness.

### What the Interviewer Is Testing
Ownership-aware diagnosis.

### Common Weak Answer
"The embeddings must be bad."

### Canonical Lesson
- ID: `RET-02.README`
- Path: `docs/04-RET/RET-02-Document-Ingestion-and-Retrieval-Oriented-Processing/README.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`
