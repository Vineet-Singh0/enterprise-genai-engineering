---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-05.01
  - RET-05.02
  - RET-05.03
  - RET-05.README
concepts_tested:
  - Term matching and inverted indexes
  - Sparse scoring and BM25 behavior
  - Lexical failure modes and tuning
---

# Interview Set — Lexical Retrieval & Sparse Search (RET-05)

> **Mode:** test · Canonical teaching remains in RET-05  
> Dense/hybrid/eval methodology are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from curriculum interview sections in RET-05.01–03.
- **New IR framing** for trade-off, debugging, and boundary questions.

---

## Q1 — Definition

### Question
What is an inverted index in lexical retrieval, and what engineering job does it do that scanning documents cannot?

### Expected Answer
An inverted index maps terms to postings (documents/positions) so the system can locate matching candidates via term lookup instead of scanning the corpus. It supports Boolean/term composition and is the substrate for candidate matching before sparse ranking.

### What the Interviewer Is Testing
Whether the candidate understands the retrieval data structure, not just “search uses keywords.”

### Common Weak Answer
“It’s a reverse dictionary of words” with no postings/candidate-lookup role.

### Canonical Lesson
- ID: `RET-05.01`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/01-Term-Matching-and-Inverted-Indexes.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why can a query fail even when the expected word appears in the original document text?

### Expected Answer
Matching happens on analyzed terms, not raw display text. Tokenization, normalization, stemming, stop words, or field choice can remove or rewrite the term so query and index paths no longer intersect. Trace analyzer output and postings before blaming ranking.

### What the Interviewer Is Testing
Analysis/index path reasoning vs surface-string intuition.

### Common Weak Answer
“BM25 scored it too low” as the first explanation.

### Canonical Lesson
- ID: `RET-05.01`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/01-Term-Matching-and-Inverted-Indexes.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
How would you debug a phrase query that unexpectedly returns no results?

### Expected Answer
Confirm phrase requirements (positions/order), inspect analyzed query tokens and indexed positions for the expected document, check field scope, and verify whether tokenization/stemming broke adjacency. Distinguish “no match” from “matched but ranked out of the returned window.”

### What the Interviewer Is Testing
Structured lexical debugging.

### Common Weak Answer
Immediately adding synonyms or switching to vectors.

### Canonical Lesson
- ID: `RET-05.01`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/01-Term-Matching-and-Inverted-Indexes.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q4 — Definition / Distinctions

### Question
What is the difference between lexical matching and lexical ranking, and why does that distinction matter in production incidents?

### Expected Answer
Matching decides which documents enter the candidate set via term/Boolean constraints. Ranking scores matching documents (e.g., BM25). Incidents caused by missing candidates cannot be fixed by score tuning; ranking incidents assume the document already matched.

### What the Interviewer Is Testing
Stage separation for diagnosis.

### Common Weak Answer
Treating “search score” as one undifferentiated step.

### Canonical Lesson
- ID: `RET-05.02`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/02-Sparse-Scoring-and-BM25-Behavior.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q5 — Why

### Question
Why does BM25 saturate term frequency (`k1`) and normalize for document length (`b`), and what goes wrong if you treat raw BM25 scores as calibrated probabilities?

### Expected Answer
Saturation limits the benefit of repeated terms; length normalization reduces bias toward longer documents. Raw BM25 scores are comparative within a query/collection configuration—they are not probabilities and are not automatically comparable across collections or heavily altered analyzer setups.

### What the Interviewer Is Testing
BM25 behavioral intuition and score interpretation discipline.

### Common Weak Answer
“Higher BM25 always means more relevant everywhere.”

### Canonical Lesson
- ID: `RET-05.02`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/02-Sparse-Scoring-and-BM25-Behavior.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q6 — Trade-off

### Question
When would you choose lexical retrieval over dense retrieval for a workload, and what failure mode would make that choice inappropriate?

### Expected Answer
Prefer lexical when exact identifiers, error codes, product names, or terminology overlap are primary relevance signals and auditability of term matches matters. The choice is inappropriate when the main failures are vocabulary mismatch/paraphrase with little term overlap—then dense (RET-06) or hybrid candidate generation (RET-08) becomes relevant. Do not re-teach dense internals here; name the boundary.

### What the Interviewer Is Testing
Fit-to-workload judgment and ownership-aware boundaries.

### Common Weak Answer
“Lexical is outdated; always use embeddings.”

### Canonical Lesson
- ID: `RET-05.03`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/03-Lexical-Use-Cases-Failure-Modes-and-Tuning.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `new-ir`

---

## Q7 — Debugging

### Question
A relevant document is absent from results. Should you tune `k1` first? Walk through your decision tree.

### Expected Answer
No. First verify the document is indexed and eligible, then whether analyzed query terms hit its postings (candidate match). Only if it matches but ranks poorly should you inspect scoring/`k1`/`b`, field boosts, or query construction. Formal metric claims belong to RET-10; local traces can diagnose stage failures.

### What the Interviewer Is Testing
Failure localization before parameter fiddling.

### Common Weak Answer
Sweeping BM25 parameters on anecdotes.

### Canonical Lesson
- ID: `RET-05.02` / `RET-05.03`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/03-Lexical-Use-Cases-Failure-Modes-and-Tuning.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q8 — How

### Question
How do you distinguish an analyzer problem from a vocabulary mismatch when diagnosing a lexical miss?

### Expected Answer
Inspect analyzed query terms and the document’s indexed terms. Analyzer problems show unintended transformations or query/index analyzer asymmetry. Vocabulary mismatch means analysis behaved as configured, but query and document use different terminology. Interventions differ: fix analysis/config vs synonyms/query strategy/other retrievers.

### What the Interviewer Is Testing
Diagnostic precision.

### Common Weak Answer
Calling every miss “tokenization is broken.”

### Canonical Lesson
- ID: `RET-05.03`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/03-Lexical-Use-Cases-Failure-Modes-and-Tuning.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q9 — Trade-off

### Question
When can synonym expansion help, and when does it reduce search quality?

### Expected Answer
Helps when controlled expansions recover known term variants without flooding false positives. Hurts when synonyms are ambiguous/over-broad, raising irrelevant matches. Validate on positive and negative queries; treat synonyms as explicit testable configuration, not a free recall boost.

### What the Interviewer Is Testing
Precision/recall trade-off under lexical expansion.

### Common Weak Answer
“Add all synonyms from a thesaurus.”

### Canonical Lesson
- ID: `RET-05.03`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/03-Lexical-Use-Cases-Failure-Modes-and-Tuning.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q10 — Scenario

### Question
Support tickets often include ticket IDs like `INC-10482`. Users search by ID and get zero hits, while natural-language searches mostly work. What lexical design issues do you investigate first?

### Expected Answer
Identifier tokenization (hyphen splits), analyzer choices that stem/normalize IDs, wrong field (body vs id field), and whether IDs need a dedicated keyword/exact field. Confirm query analysis matches indexed ID terms. Avoid jumping to hybrid fusion (RET-08) before fixing exact-match path.

### What the Interviewer Is Testing
Identifier-sensitive lexical engineering.

### Common Weak Answer
“Enable vector search for IDs.”

### Canonical Lesson
- ID: `RET-05.01` / `RET-05.03`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/03-Lexical-Use-Cases-Failure-Modes-and-Tuning.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q11 — Architecture / Boundary

### Question
You fix lexical matching so the relevant doc enters the candidate set, but end-to-end answer quality is still poor. Which chapters own the next hypotheses, and what do you not claim from RET-05 alone?

### Expected Answer
Candidate assembly/fusion → RET-08; final ordering → RET-09; formal quality claims → RET-10; generation/context use → `LLM-06` (context assembly under constraints—do not re-teach here). RET-05 can claim the lexical match/rank stage behaves as configured; it does not alone establish RAG answer quality or hybrid necessity.

### What the Interviewer Is Testing
System-boundary awareness.

### Common Weak Answer
“Lexical search is fixed, so the whole RAG system is fixed.”

### Canonical Lesson
- ID: `RET-05.README`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q12 — Failure Analysis

### Question
How would you evaluate a proposed BM25 configuration change without pretending you own full RET-10 methodology in this chapter?

### Expected Answer
Use a recorded baseline, fixed representative query set (including known misses/non-matches), change one relevant variable, compare ranked outputs and stage traces, and document remaining uncertainty. For controlled metrics, judgment policies, and benchmark claims, escalate to RET-10 rather than inventing a private eval standard.

### What the Interviewer Is Testing
Practical validation discipline + ownership humility.

### Common Weak Answer
“Ship if demos look better.”

### Canonical Lesson
- ID: `RET-05.02` / `RET-05.03`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/02-Sparse-Scoring-and-BM25-Behavior.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q13 — Why

### Question
Why might an ordinary term query be insufficient when the user needs an exact phrase or proximity constraint?

### Expected Answer
Term queries typically check term presence (possibly with scoring) without requiring adjacency/order. Phrase/proximity needs positional postings (or equivalent) to enforce sequence/window constraints. Using term OR/AND alone can return documents that mention the words separately.

### What the Interviewer Is Testing
Query-type semantics.

### Common Weak Answer
“Just AND the terms; that is a phrase.”

### Canonical Lesson
- ID: `RET-05.01`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/01-Term-Matching-and-Inverted-Indexes.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`
