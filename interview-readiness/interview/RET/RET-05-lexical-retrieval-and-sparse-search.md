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
An inverted index maps analyzed terms to postings (document/unit IDs and often positions) so the system can locate matching candidates by term lookup instead of scanning the corpus. Mechanism: query terms resolve to postings lists that are intersected/unioned under Boolean or match constraints, producing a candidate set before sparse ranking. Trade-off/boundary: the index is the substrate for lexical candidate discovery; BM25 scoring and dense/hybrid channels are separate concerns (RET-05 ranking vs RET-06/08). Misconception: “a reverse dictionary of words” with no postings or candidate-lookup role. Decision: design and debug lexical retrieval around postings coverage and analyzer consistency, not around reading every document at query time.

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
Lexical matching operates on analyzed terms, not raw display text. Mechanism: tokenization, normalization, stemming/lemmatization, stop-word removal, or wrong field choice can remove or rewrite the surface word so query and index term spaces no longer intersect—even though a human reading the source sees the word. Trade-off/boundary: ranking cannot recover a document that never entered the candidate set; dense paraphrase recovery is RET-06/08, not the first lexical check. Misconception: jumping to “BM25 scored it too low.” Decision: dump analyzer output and confirm postings for the expected unit before changing scores, synonyms, or models.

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
Debug phrase misses as a match-path problem before changing ranking. Mechanism: confirm phrase requirements (adjacency/order/window), inspect analyzed query tokens and indexed positions for the expected document, verify field scope, and check whether tokenization/stemming broke adjacency or positional postings. Distinguish “no match” from “matched but ranked outside the returned window.” Trade-off/boundary: synonyms or vectors may mask the bug without fixing phrase semantics. Misconception: immediately adding synonyms or switching to vectors. Decision: restore phrase matchability on the intended field with consistent analysis; only then consider ranking or alternate retrievers.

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
Matching decides which documents enter the candidate set via term/Boolean/phrase constraints; ranking scores those matching documents (e.g., BM25) to order them. Mechanism: if a relevant unit never matches, no amount of `k1`/`b` tuning can surface it; if it matches but ranks poorly, scoring/query construction is the lever. Trade-off/boundary: production incidents must be classified as candidate-missing versus order-wrong before changing parameters. Misconception: treating “search score” as one undifferentiated step. Decision: prove postings hit (or miss) first; tune sparse ranking only after the document is known to be in the match set.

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
BM25 saturates term frequency (`k1`) so endless repetition yields diminishing returns, and uses length normalization (`b`) to reduce bias toward longer documents. Mechanism: scores are comparative within a query and collection/analyzer configuration—they are not calibrated probabilities and are not automatically comparable across collections or heavily altered analysis setups. Trade-off/boundary: treating BM25 as a universal confidence for fusion or thresholds without normalization/calibration is unsafe (hand off fusion design to RET-08). Misconception: “higher BM25 always means more relevant everywhere.” Decision: use BM25 for within-query ranking under a fixed contract; do not interpret raw scores as probabilities or cross-system relevance certificates.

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
Prefer lexical when exact identifiers, error codes, product names, or strong terminology overlap are the primary relevance signals and auditability of term matches matters. Mechanism: inverted matching gives predictable, inspectable hits for those query classes with lower dependence on embedding contracts. Trade-off/boundary: the choice is inappropriate when main failures are vocabulary mismatch/paraphrase with little term overlap—then dense (RET-06) or hybrid candidate generation (RET-08) becomes relevant; do not re-teach dense internals here. Misconception: “lexical is outdated; always use embeddings.” Decision: pick lexical as the primary channel for identifier/term-heavy workloads, and escalate to dense/hybrid only when measured misses are paraphrase-dominated.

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
No—do not tune `k1` first. Mechanism: verify the document is indexed and eligible; then whether analyzed query terms hit its postings (candidate match); only if it matches but ranks poorly inspect scoring/`k1`/`b`, field boosts, or query construction. Trade-off/boundary: local traces diagnose stage failures; formal metric claims and experiment design belong to RET-10. Misconception: sweeping BM25 parameters on anecdotes. Decision: follow index → analysis/match → rank order, changing one layer at a time and recording the retrieval contract so parameter changes are attributable.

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
Distinguish by comparing analyzed query terms with the document’s indexed terms under the configured analyzers. Mechanism: analyzer problems show unintended transformations or query/index analyzer asymmetry (terms rewritten or dropped contrary to intent); vocabulary mismatch means analysis behaved as configured, but query and document use different terminology so postings never meet. Trade-off/boundary: interventions differ—fix analysis/config versus synonyms/query strategy/other retrievers (RET-06/08). Misconception: calling every miss “tokenization is broken.” Decision: dump both analysis paths; repair asymmetric analysis first, and only then address true vocabulary gaps with controlled expansion or another channel.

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
Synonym expansion helps when controlled expansions recover known term variants without flooding false positives into the match set. Mechanism: each synonym is an additional match path—ambiguous or over-broad maps raise irrelevant candidates and can drown true hits in ranking. Trade-off/boundary: validate on positive and negative queries; treat synonyms as explicit, testable configuration, not a free recall boost. Misconception: “add all synonyms from a thesaurus.” Decision: ship narrow, reviewed synonym groups with regression queries, and reject expansions that improve recall anecdotes while harming precision on known negatives.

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
Investigate identifier-sensitive lexical design before changing channels. Mechanism: check hyphen/tokenization that splits IDs, analyzers that stem or normalize identifiers, wrong field (body vs dedicated id field), and whether IDs need a keyword/exact field whose query analysis matches indexed ID terms. Trade-off/boundary: hybrid fusion (RET-08) or vectors for IDs is usually the wrong first move when exact match should be trivial. Misconception: “enable vector search for IDs.” Decision: provide an exact/keyword path for identifiers with matching query analysis, verify postings for sample IDs, then reconsider other retrievers only if ID search still fails for non-tokenization reasons.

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
Once lexical matching places the relevant doc in the candidate set, remaining answer failures are usually outside RET-05. Mechanism: candidate assembly/fusion → RET-08; final ordering → RET-09; formal quality claims → RET-10; generation/context use → `LLM-06`. Trade-off/boundary: RET-05 can claim the lexical match/rank stage behaves as configured; it does not alone establish RAG answer quality or prove hybrid necessity. Misconception: “lexical search is fixed, so the whole RAG system is fixed.” Decision: hand off with evidence that the unit is present in lexical candidates, and let owning chapters test fusion, ranking, evaluation, and generation next.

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
Validate BM25 changes with disciplined local comparison, without inventing a private evaluation standard. Mechanism: record a baseline, use a fixed representative query set (including known misses/non-matches), change one relevant variable, compare ranked outputs and stage traces, and document remaining uncertainty. Trade-off/boundary: for controlled metrics, judgment policies, and benchmark claims, escalate to RET-10. Misconception: “ship if demos look better.” Decision: accept a config change only after reproducible before/after traces on the fixed set, and treat metric-certified rollout as a RET-10 concern.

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
Ordinary term queries typically check term presence (with optional scoring) without requiring adjacency or order. Mechanism: phrase/proximity needs positional postings (or equivalent) to enforce sequence or window constraints; AND/OR on terms alone can return documents that mention the words separately in unrelated spans. Trade-off/boundary: phrase constraints improve precision for exact wording needs but can miss valid paraphrases—dense/hybrid may complement later. Misconception: “just AND the terms; that is a phrase.” Decision: use phrase/proximity query types when the need requires contiguous wording, and verify positional index support rather than approximating with Boolean term filters.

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
