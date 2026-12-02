---
artifact_type: interview-question-set
mode: test
status: legacy
alias_of: interview/RET/RET-06-dense-retrieval.md
canonical_chapter: RET-06
canonical_lessons:
  - RET-06.01
  - RET-06.02
  - RET-06.03
  - RET-10.01
  - RET-10.02
  - RET-08.01
  - LLM-06.02
concepts_tested:
  - Dense retrieval
  - ANN vs exact search
  - Retrieval evaluation
  - Candidate generation vs ranking
  - Context selection for generation
---

# Interview Set — Dense Retrieval & RAG Retrieval Behavior (LEGACY)

> **LEGACY / NON-CANONICAL for RET-06.**  
> This file is a historical **RAG composite** interview bank. It is **not** the canonical RET-06 interview set.  
> **Canonical RET-06 interview:** [`RET-06-dense-retrieval.md`](RET-06-dense-retrieval.md)  
> Preserved for reference only — do not treat as chapter-owned `test` coverage for RET-06.

> **Mode:** test · Does **not** teach theory from scratch · Point answers back to canonical lessons  
> **Related lab:** `labs/RET-LLM/end-to-end-rag-mini/`

## Q1 — Definition

### Question
What is dense retrieval, and what must be true about query and document vectors for it to be valid?

### Expected Answer
Dense retrieval encodes queries and documents into continuous vectors and retrieves by similarity. Validity requires **embedding compatibility**: vectors must live in a comparable space (compatible encoders / embedding contract). Similarity search without that contract is undefined engineering.

### What the Interviewer Is Testing
Whether the candidate knows dense retrieval is a system contract, not “embeddings magic.”

### Common Weak Answer
“We convert text to vectors and find nearest neighbors” — with no mention of compatibility or task relevance.

### Canonical Lesson
- ID: `RET-06.01`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — Why

### Question
Why might an organization keep a lexical baseline even after deploying dense retrieval?

### Expected Answer
Lexical methods remain strong for exact identifiers, rare tokens, and auditable term matching; they are cheaper to reason about and provide a complementary failure profile. Dense retrieval can miss exact string matches that BM25 finds. Keeping a lexical baseline also supports hybrid candidate generation and regression comparison.

### What the Interviewer Is Testing
Motivation for complementarity, not fashion-driven replacement.

### Common Weak Answer
“Dense is always better semantically, so lexical is obsolete.”

### Canonical Lesson
- ID: `RET-05.03` / `RET-08.01`
- Path: `docs/04-RET/RET-05-Lexical-Retrieval-and-Sparse-Search/03-Lexical-Use-Cases-Failure-Modes-and-Tuning.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q3 — How

### Question
How would you compare an ANN index configuration against an exact nearest-neighbor reference?

### Expected Answer
Fix the embedding space and query set. Run exact search as reference neighbor sets. Measure how often ANN recovers those neighbors (ANN recall / overlap), plus latency and resource cost. Interpret ANN misses as approximation error, not automatically as relevance failure. Only then decide whether ANN params are acceptable for the workload.

### What the Interviewer Is Testing
Correct experimental framing of exact vs ANN.

### Common Weak Answer
“We looked at user satisfaction after enabling HNSW” with no exact reference.

### Canonical Lesson
- ID: `RET-06.02`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/02-Exact-Search-Approximate-Search-and-ANN.md`

### Difficulty
`senior`

### Tags
- type: `how`

---

## Q4 — Trade-off

### Question
You can raise `k` (candidates) or switch to a larger embedding model. How do you decide?

### Expected Answer
State the bottleneck: if relevant docs are missing from the candidate set, raising `k` or improving candidate generation may help; if candidates are present but ordering/context use fails, model/ranking/context changes matter more. Larger embedders cost latency/money and can change the space (re-index). Choose using measured retrieval metrics + operational cost, not vibes.

### What the Interviewer Is Testing
Trade-off reasoning tied to failure location.

### Common Weak Answer
Always pick the larger model.

### Canonical Lesson
- ID: `RET-06.03`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/03-Vector-Search-Tuning-and-Dense-Retrieval-Diagnostics.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q5 — Debugging

### Question
Production RAG answers suddenly cite irrelevant docs after a model upgrade. Outline your diagnosis order.

### Expected Answer
1) Confirm whether retrieval candidates changed (compare top-k before/after). 2) Check embedding compatibility / re-index completeness. 3) Separate retrieval failure from generation/context misuse. 4) Use labeled queries and metrics (e.g., hit-rate@k) before changing prompts. 5) Only then tune ANN/index or prompts.

### What the Interviewer Is Testing
Layered debugging: retrieval vs generation.

### Common Weak Answer
Immediately rewrite the system prompt.

### Canonical Lesson
- ID: `RET-11.01`
- Path: `docs/04-RET/RET-11-Retrieval-Diagnostics-and-Optimization/01-Retrieval-Failure-Taxonomy-and-Triage.md`

### Difficulty
`senior`

### Tags
- type: `debugging`

---

## Q6 — Scenario

### Question
A support corpus mixes policy PDFs and ticket IDs. Users search both “password reset policy” and “INC-10422”. What retrieval design do you propose and why?

### Expected Answer
Use hybrid candidate generation: lexical for IDs/exact tokens; dense for paraphrased policy questions; merge/dedupe candidates (RET-08). Evaluate with query strata covering both types (RET-10). Do not force one retriever to solve both failure modes.

### What the Interviewer Is Testing
Scenario design with complementary retrievers.

### Common Weak Answer
“One big embedding model will handle both.”

### Canonical Lesson
- ID: `RET-08.01`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/01-Candidate-Generation-and-Retriever-Complementarity.md`

### Difficulty
`mid`

### Tags
- type: `scenario`

---

## Q7 — Architecture

### Question
Where should dense retrieval sit relative to ranking and generation in a RAG service boundary?

### Expected Answer
Retrieval produces a candidate set; ranking/reranking orders for the consumer; generation uses selected context under token budgets. Keep interfaces explicit so failures can be attributed (candidate miss vs bad order vs bad generation). Ownership: RET for retrieval/ranking concerns; LLM for generation/context use; PROD for serving/ops.

### What the Interviewer Is Testing
Clean stage boundaries.

### Common Weak Answer
One monolithic “RAG call” with no stage metrics.

### Canonical Lesson
- ID: `RET-01.03` / `LLM-06.02`
- Path: `docs/04-RET/RET-01-Retrieval-Problem-Formulation-and-System-Fundamentals/03-Retrieval-Pipeline-and-System-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `architecture`

---

## Q8 — Failure analysis

### Question
Offline dense hit-rate@10 improved, but grounded answer quality did not. Name two plausible explanations.

### Expected Answer
(1) Retrieved docs are topically similar but lack answerable evidence. (2) Context packing/ordering drops or buries the supporting span (LLM context constraints). Also possible: metric labels misaligned with answerability; generation ignores citations. Fix requires distinguishing retrieval relevance from downstream use.

### What the Interviewer Is Testing
Metric–outcome mismatch reasoning.

### Common Weak Answer
“Then embeddings are broken” only.

### Canonical Lesson
- ID: `RET-10.02` / `LLM-06.02`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`

---

## Q9 — Evaluation design

### Question
What makes a retrieval experiment unfair when comparing two dense configurations?

### Expected Answer
Changing multiple factors at once; leaking test queries into training/index tuning; inconsistent corpora/encoders; judging with different label policies; reporting only one metric; ignoring latency/cost. Fair tests need controlled baselines, fixed judgments, and clear evaluation questions.

### What the Interviewer Is Testing
Experimental hygiene (RET-10).

### Common Weak Answer
“We A/B tested in prod for a day.”

### Canonical Lesson
- ID: `RET-10.03`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/03-Baselines-Controlled-Experiments-and-Ablations.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q10 — Trade-off (ops)

### Question
ANN lowers p95 latency 3× but ANN-neighbor overlap vs exact falls sharply on rare queries. What do you recommend?

### Expected Answer
Segment traffic: exact or higher-fidelity retrieval for rare/high-risk queries; ANN for head traffic if metrics allow. Or tune ANN / increase ef/candidates where overlap is weak. Do not accept a global latency win that silently fails critical queries without a measured risk decision.

### What the Interviewer Is Testing
Risk-aware performance trade-offs.

### Common Weak Answer
Ship ANN everywhere because average latency improved.

### Canonical Lesson
- ID: `RET-06.02`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/02-Exact-Search-Approximate-Search-and-ANN.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q11 — Debugging (lab-linked)

### Question
In a local RAG lab, switching the query encoder to a different hash space drops hit-rate@5 to near zero while documents are unchanged. What failed?

### Expected Answer
Embedding/index **compatibility**: query vectors are no longer comparable to document vectors. Re-encode queries with the same contract as the index, or rebuild the index in the new space. This is a classic dense-retrieval contract break.

### What the Interviewer Is Testing
Concrete compatibility failure recognition.

### Common Weak Answer
“Need more training data.”

### Canonical Lesson
- ID: `RET-06.01`
- Path: `docs/04-RET/RET-06-Dense-Retrieval-and-Vector-Search/01-Dense-Retrieval-and-Embedding-Compatibility.md`

### Related Lab
- `labs/RET-LLM/end-to-end-rag-mini/`

### Difficulty
`junior`

### Tags
- type: `debugging`

---

## Q12 — Context selection

### Question
You retrieve 20 dense hits but the context window only fits 4 chunks. What principles guide selection?

### Expected Answer
Optimize for **answerability and diversity of evidence**, not raw similarity alone; prefer higher-ranked/relevant spans; avoid near-duplicate chunks; preserve provenance. This is context composition under constraints (LLM-06), consuming retrieval outputs without changing retrieval ownership.

### What the Interviewer Is Testing
Boundary between retrieval and context engineering.

### Common Weak Answer
“Stuff the top-20 truncated arbitrarily.”

### Canonical Lesson
- ID: `LLM-06.02`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/02-Context-Composition-and-Information-Selection.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
