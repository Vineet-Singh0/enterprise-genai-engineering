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
Extraction recovers usable content and structure from a source format; normalization applies controlled transforms (line endings, control characters, recoverable encoding issues) for consistent representation afterward. Mechanism: keep stages separate because they fail differently—a parser can “succeed” while dropping tables or pages, and normalization cannot invent content extraction never produced. Trade-off/boundary: RET-02 owns getting faithful, consistent text/structure into the corpus; unit sizing is RET-03 and index publication is RET-04. Misconception: treating both as undifferentiated “text cleaning.” Decision: diagnose extraction completeness before changing normalization rules, and only apply transforms that preserve meaning under validation.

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
A successful return only means no exception was thrown; it does not certify that the output is complete or faithful. Mechanism: validate the artifact—presence of content, expected pages/sections, structure preservation, integrity checks, and transformation safety—because empty, truncated, reordered, or table-stripped text can accompany a green exit code. Trade-off/boundary: page-count heuristics help but can mislead (blank pages, parser reporting quirks), so combine structural expectations with spot checks. Misconception: “no errors thrown ⇒ accept.” Decision: treat extraction as incomplete until output-based validation passes, and quarantine or fail closed when completeness or structure checks fail.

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
Normalize for consistent representation, not maximal cleanup—every aggressive transform is a potential information loss. Mechanism: stripping all line breaks can merge paragraphs and destroy section cues; collapsing whitespace can damage tables or code; deduplicating “repeated” lines can delete legitimate content. Trade-off/boundary: match processing aggressiveness to the cost of loss for that source type; chunking later (RET-03) cannot recover destroyed structure. Misconception: “strip everything non-alphanumeric.” Decision: apply only transforms with validation that meaning and structure are preserved, and prefer reversible or narrowly scoped rules when retrieval quality depends on layout cues.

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
Location and filename are mutable labels, not stable identity: a document can move without becoming a new logical object, and unrelated sources can share a filename. Mechanism: maintain a logical document ID, a source-version ID, and a processed-representation ID, namespaced to avoid collisions, so moves, revisions, and reprocessing remain traceable. Trade-off/boundary: identity design is RET-02; whether the index points at the correct representation is RET-04. Misconception: “use the file path as the key.” Decision: key corpus records on logical/version/representation IDs and treat path/URL as attributes that may change without rewriting history.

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
Source metadata describes the document as provided by its origin (title, author, publication date); ingestion metadata describes processing (timestamp, pipeline version, status); provenance records origin and the path to the processed form for traceability—not proof of accuracy or authority. Mechanism: keep field semantics explicit so a source modification time is never confused with an ingestion time under one ambiguous “date.” Trade-off/boundary: provenance supports audit and debugging; authority/applicability criteria remain part of the retrieval problem (RET-01). Misconception: “metadata is any extra field.” Decision: name fields by event type, document which system owns each, and reject pipelines that overwrite source facts with processing timestamps.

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
Handle metadata defects with explicit policy, not silent invention. Mechanism: optional-and-missing → preserve the missing state; required-and-missing → reject or quarantine; invalid → flag/reject by type, format, or range; conflicting → apply a documented source-of-truth rule or route for resolution rather than silently taking “latest.” Also validate relationships (e.g., a representation pointing at a source version that does not belong to its stated document). Trade-off/boundary: defaults that keep the pipeline green can poison filters and ranking later (RET-07/09). Misconception: “fill defaults so ingestion never fails.” Decision: encode required vs optional fields, conflict rules, and quarantine paths so bad metadata is observable and does not become fake authority.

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
Trace through explicit identity links rather than guesswork from titles or filenames. Mechanism: follow processed-representation ID → derived-from source-version ID → logical document ID → source location and acquisition/processing history; if any link or version is uncertain, record that uncertainty instead of inventing continuity. Trade-off/boundary: provenance explains origin and history; it does not prove the source is correct or authoritative—that remains a relevance/criteria question (RET-01) plus corpus quality judgment. Misconception: “search the filename in the repo.” Decision: require durable representation→version→document links in ingestion so wrong-passage incidents can be rooted to a specific source version quickly.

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
Duplicates are the same content ingested repeatedly; versions are successive states of one logical document; conflicts are active documents that give incompatible guidance. Mechanism: compare stable identities first, then investigate content similarity; keep distinct source-version IDs for versions; route conflicts to authority rules or owner review rather than auto-merging. Trade-off/boundary: similarity alone is not proof of duplication—documents may differ by jurisdiction or effective date and must both remain. Misconception: “hash the text and drop matches.” Decision: classify before acting—dedupe true duplicates, version supersessions with lifecycle rules, and escalate genuine authority conflicts instead of silently dropping content.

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
Freshness is layered: source freshness (content reflects the source’s latest state), processing freshness (representation reflects the current source version), and index freshness (retrieval infrastructure exposes that processed content)—and these can diverge. Mechanism: a recent processing timestamp can mean you reprocessed an already-stale source, or a current source was processed but never published to the serving index. Trade-off/boundary: RET-02 owns source/processing condition; index publication and consistency are RET-04. Misconception: “re-run the pipeline daily” as a complete freshness strategy. Decision: diagnose which freshness layer failed before changing schedules, and verify index exposure separately from ingestion timestamps.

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
Separate blocks from warnings with a risk-based readiness policy, not a single quality score. Mechanism: block on missing required identity, unusable structure, or unresolved critical authority conflict; warn on low-impact formatting issues under a documented exception policy; where automation cannot judge authority, route for review. Trade-off/boundary: too strict creates backlog and delayed corpus coverage; too lax lets corrupted or unauthorized content become retrievable. Misconception: “one quality score above a threshold.” Decision: make blocks, warnings, and exceptions observable, and tie readiness gates to failure cost for the task rather than pipeline convenience.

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
Ingestion should preserve logical-document continuity across the URL change, mint a new source-version ID, process and validate the new version, keep older representations linked to their own versions, and ensure retired content is not marked as current. Mechanism: if continuity cannot be established, record uncertainty rather than silently merging identities. Trade-off/boundary: whether the search index actually stopped serving the old version is verified through RET-04 lifecycle/consistency checks—outside RET-02’s sole guarantee. Misconception: “overwrite the old record with the new file.” Decision: version explicitly, retire deliberately, and hand index-serving verification to RET-04 while RET-02 proves corpus identity and lifecycle state.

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
Check ingestion-side evidence that the new batch is corpus-ready before blaming retrieval methods. Mechanism: review extraction validation outcomes, structure preservation, identity/version links, metadata completeness, duplicates/conflicts, and lifecycle state for the batch; compare batch provenance and readiness diffs against the prior corpus so the quality drop can be tied to the new documents rather than a coincidental query-time change. Trade-off/boundary: chunk boundary/context loss → RET-03; missing/stale index entries → RET-04; query/filter or ranking effects → RET-07/09; methodical cross-stage diagnosis → RET-11. Misconception: “the embeddings must be bad.” Decision: establish corpus readiness facts first; only after RET-02 checks pass should investigation escalate to unit, index, or query-time chapters.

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
