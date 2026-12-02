---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-09.01
  - RET-09.02
  - RET-09.03
  - RET-09.README
concepts_tested:
  - Score semantics, comparability, and ordering
  - Reranking strategies and cross-encoder trade-offs
  - Top-K selection, ranking errors, and determinism
---

# Interview Set — Ranking, Reranking & Relevance Optimization (RET-09)

> **Mode:** test · Canonical teaching remains in RET-09  
> Candidate generation/fusion (RET-08), evaluation methodology (RET-10), and root-cause diagnosis (RET-11) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from RET-09 interview-preparation prompts and self-assessments.
- **New IR framing** for trade-off, debugging, and boundary questions.

---

## Q1 — Definition

### Question
Distinguish retrieval score, ranking score, relevance judgment, and calibrated probability.

### Expected Answer
A retrieval score is a method's estimate of match under its own mechanism. A ranking score is whatever value a ranking stage uses to order candidates: raw, transformed, combined, or a reranker output. A relevance judgment is an assessment under a judgment procedure, and can itself be incomplete. A calibrated probability needs calibration evidence for a population and task. A score of 0.8 is not automatically an 80% chance of relevance.

### What the Interviewer Is Testing
Score semantics discipline.

### Common Weak Answer
"A score is the probability the document is relevant."

### Canonical Lesson
- ID: `RET-09.01`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/01-Candidate-Scores-and-Relevance-Ordering.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why can't you compare a lexical score of 12.4 with a dense score of 0.89, even if both are in the same range?

### Expected Answer
Methods differ in scale, distribution, direction, and meaning; a matching numerical range does not imply matching semantics. Within-method ordering can be reliable while cross-method magnitude is meaningless. Min-max normalization changes scale but does not calibrate, and depends on the candidate set. Cross-source combination mechanics are RET-08; here the lesson is not to treat raw values as comparable.

### What the Interviewer Is Testing
Score comparability and normalization-vs-calibration.

### Common Weak Answer
"Normalize to 0–1 and compare."

### Canonical Lesson
- ID: `RET-09.01`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/01-Candidate-Scores-and-Relevance-Ordering.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Debugging

### Question
A known-relevant document is not in the final results. How do you tell a ranking problem from a candidate problem?

### Expected Answer
Trace it: was it retrieved, did it pass filters, did it reach the reranker, what rank/score did it get, and was it cut by K, a threshold, or tie-breaking? Never retrieved means the fix is upstream (candidate generation, RET-08); retrieved but low or cut means ranking or selection. Reranker complexity does not fix missing coverage. Systematic cross-stage diagnosis methodology is RET-11.

### What the Interviewer Is Testing
Failure localization at the ranking boundary.

### Common Weak Answer
"Use a bigger reranker."

### Canonical Lesson
- ID: `RET-09.01` / `RET-09.03`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/03-Top-K-Decisions-Ranking-Errors-and-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q4 — Definition / Distinctions

### Question
Compare bi-encoders and cross-encoders, and explain why a two-stage design exists.

### Expected Answer
A bi-encoder encodes query and document independently, so document vectors can be precomputed and searched at scale; it does not model fine token-level interaction and similarity is not always task relevance. A cross-encoder processes the pair jointly for a richer relevance score but must run per query–candidate pair, so it is impractical across a whole collection. First stage chooses what deserves attention; the reranker decides order among those. Vector search mechanics are RET-06.

### What the Interviewer Is Testing
Architecture rationale at conceptual level.

### Common Weak Answer
"Cross-encoders are just better embeddings."

### Canonical Lesson
- ID: `RET-09.02`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/02-Reranking-Strategies-and-Cross-Encoders.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q5 — Trade-off

### Question
When does reranking help, and when does it not?

### Expected Answer
It helps when the pool has reasonable coverage but poor ordering. It helps little when relevant documents are routinely absent, first-stage ranking already meets requirements, the reranker is misaligned with the domain or relevance definition, truncation drops decisive evidence, the pool is near-duplicates, or cost exceeds benefit. Measure incremental benefit before enabling it; evaluation methodology is RET-10.

### What the Interviewer Is Testing
Cost-benefit judgment instead of reflexive complexity.

### Common Weak Answer
"A reranker always improves precision."

### Canonical Lesson
- ID: `RET-09.02`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/02-Reranking-Strategies-and-Cross-Encoders.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q6 — Failure Analysis

### Question
Your reranker call times out in production. What should the serving layer do?

### Expected Answer
Decide by contract: return a controlled error, or use the first-stage ordering as a documented fallback, or bounded retries for known-transient failures. Don't hide persistent defects: log failure reasons, monitor fallback rate, distinguish invalid requests from serving failures, and never convert malformed scores into arbitrary defaults. Also track candidate counts, pair counts, truncation, latency, and model versions.

### What the Interviewer Is Testing
Operational robustness of ranking stages.

### Common Weak Answer
"Catch the exception and return unranked results silently."

### Canonical Lesson
- ID: `RET-09.02`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/02-Reranking-Strategies-and-Cross-Encoders.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q7 — Definition / Distinctions

### Question
Explain candidate depth, reranking depth, and final K. Why not tune them together?

### Expected Answer
Candidate depth is how many candidates reach earlier stages; reranking depth is how many are scored by the reranker; final K is how many are retained after selection, which may differ from the number placed in an LLM prompt. Raising final K does not recover candidates excluded earlier; raising reranking depth does not guarantee more relevant candidates; a deeper pool adds cost and may add low-quality candidates. Tune each by its own bottleneck.

### What the Interviewer Is Testing
Clarity about pipeline knobs.

### Common Weak Answer
"K is just how many results to return."

### Canonical Lesson
- ID: `RET-09.03`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/03-Top-K-Decisions-Ranking-Errors-and-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q8 — Trade-off

### Question
Compare fixed-K, threshold, and hybrid selection. What fallback is needed if the consumer must always receive at least one result?

### Expected Answer
Fixed-K gives predictable cost but retains weak candidates when all scores are low and cuts near the boundary. Threshold drops weak candidates but may return zero and depends on score scale/calibration. Hybrid caps at K with a minimum score. "At least one" conflicts with a minimum relevance requirement, so an explicit fallback or an explicit empty outcome is needed. Token budgets need budget-aware selection downstream.

### What the Interviewer Is Testing
Policy design with explicit trade-offs.

### Common Weak Answer
"Use a threshold of 0.7."

### Canonical Lesson
- ID: `RET-09.03`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/03-Top-K-Decisions-Ranking-Errors-and-Trade-offs.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q9 — Why

### Question
Why does a small score change near rank K matter more than one at rank 80, and what does explicit tie-breaking add?

### Expected Answer
Selection magnifies changes at the boundary: swapping ranks 3 and 4 with K=3 changes the final set, while a swap at 80/81 with K=10 does not. Implicit ties follow incidental input order; a stable secondary key (e.g., a stable ID) makes selection reproducible for a given candidate set. It does not make the whole system deterministic since upstream retrieval, model inference, and configuration can still change.

### What the Interviewer Is Testing
Boundary sensitivity and reproducibility.

### Common Weak Answer
"Ties are rare, ignore them."

### Canonical Lesson
- ID: `RET-09.03`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/03-Top-K-Decisions-Ranking-Errors-and-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q10 — Scenario

### Question
Your RAG pipeline returns ten chunks, and eight are near-identical passages. Where does the problem sit, and what do you consider?

### Expected Answer
Distinguish duplicate IDs (exact check) from redundant content (needs an explicit content-level policy). Near-duplicates consume selection capacity regardless of ranking quality. Decide which stage owns redundancy handling (candidate dedupe is RET-08; selection-time diversity is RET-09), and weigh diversity against relevance and cost. Evaluate changes with RET-10 methodology and watch downstream token budgets.

### What the Interviewer Is Testing
Selection capacity and ownership.

### Common Weak Answer
"Increase K so more unique results appear."

### Canonical Lesson
- ID: `RET-09.03`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/03-Top-K-Decisions-Ranking-Errors-and-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q11 — Architecture / Boundary

### Question
What should you not claim from RET-09 when reporting that a new reranker "improved ranking"?

### Expected Answer
RET-09 establishes mechanisms and decisions, not measurement. Controlled metrics, judgments, baselines, and ablations are RET-10; explaining why it helped or hurt in a segment, and regression validation, is RET-11; candidate coverage claims are RET-08. Report observed behavior and state the evidence needed rather than asserting improvement from a few queries or higher raw scores.

### What the Interviewer Is Testing
Ownership humility and evidence discipline.

### Common Weak Answer
"The top results look better."

### Canonical Lesson
- ID: `RET-09.README`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/README.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q12 — Design

### Question
Design a ranking stage that combines lexical, dense, and a business signal. What do you make explicit?

### Expected Answer
For each signal: what property it captures, direction, scale, missing-value behavior, and bias risk. A weighted sum encodes assumptions; weights are not percentages of relevance. Normalization depends on the candidate set and does not calibrate. Make tie-breaking explicit, validate numeric types, and record versions. Candidate combination is upstream (RET-08); how to prove the signal mix helps is RET-10.

### What the Interviewer Is Testing
Signal-combination reasoning.

### Common Weak Answer
"Weight them 0.5/0.3/0.2."

### Canonical Lesson
- ID: `RET-09.01`
- Path: `docs/04-RET/RET-09-Ranking-Reranking-and-Relevance-Optimization/01-Candidate-Scores-and-Relevance-Ordering.md`

### Difficulty
`senior`

### Tags
- type: `design`
- origin: `new-ir`
