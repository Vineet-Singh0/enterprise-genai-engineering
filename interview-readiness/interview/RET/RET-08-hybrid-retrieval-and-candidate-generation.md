---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-08.01
  - RET-08.02
  - RET-08.03
  - RET-08.README
concepts_tested:
  - Candidate generation and retriever complementarity
  - Retrieval fusion and candidate combination
  - Candidate depth deduplication and coverage
---

# Interview Set — Hybrid Retrieval & Candidate Generation (RET-08)

> **Mode:** test · Canonical teaching remains in RET-08  
> Lexical/dense internals (RET-05/06), ranking (RET-09), and formal eval (RET-10) are referenced only.

## Source Note

- **Adapted / deepened** from RET-08 interview-preparation sections.
- **New IR framing** for architecture boundaries and failure attribution.

---

## Q1 — Definition

### Question
What is candidate generation, and how does it differ from final ranking?

### Expected Answer
Candidate generation assembles a bounded set of potentially relevant items from one or more retrieval sources. Final ranking orders items available to the ranker. Generation controls membership; ranking controls order among members. A ranker cannot select an item absent from its input set.

### What the Interviewer Is Testing
Core pipeline boundary (RET-08 vs RET-09).

### Common Weak Answer
“Hybrid search just means better ranking.”

### Canonical Lesson
- ID: `RET-08.01`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/01-Candidate-Generation-and-Retriever-Complementarity.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why might lexical and dense retrieval complement each other, and why is complementarity not automatic?

### Expected Answer
Lexical sources excel on exact terms/IDs/terminology; dense sources can recover semantic matches under vocabulary mismatch (mechanics owned by RET-05/06). Complementarity exists only if unique candidates are useful for the workload. Correlated or noisy sources can add cost without relevant coverage.

### What the Interviewer Is Testing
Motivation without “hybrid always wins.”

### Common Weak Answer
“Two retrievers are always better than one.”

### Canonical Lesson
- ID: `RET-08.01`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/01-Candidate-Generation-and-Retriever-Complementarity.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Trade-off

### Question
When would you keep a single retriever instead of introducing hybrid candidate generation?

### Expected Answer
Keep one source when it covers important query types adequately, an added source contributes little unique relevant coverage, or latency/cost/complexity is unjustified. Revisit when representative queries show systematic gaps another source could fill—and verify with relevance evidence (measurement methodology: RET-10).

### What the Interviewer Is Testing
Engineering restraint.

### Common Weak Answer
Defaulting to hybrid for resume appeal.

### Canonical Lesson
- ID: `RET-08.01`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/01-Candidate-Generation-and-Retriever-Complementarity.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q4 — Definition

### Question
What is the difference between rank-based and score-based fusion, and when is each risky?

### Expected Answer
Rank-based fusion combines positions (e.g., RRF) and avoids assuming shared score scales, but discards score magnitude. Score-based fusion can preserve magnitude when scores are compatible/normalized, but is risky when retriever scores are incomparable—scale differences can dominate.

### What the Interviewer Is Testing
Fusion assumption literacy.

### Common Weak Answer
“Just average the scores.”

### Canonical Lesson
- ID: `RET-08.02`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/02-Retrieval-Fusion-and-Candidate-Combination.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q5 — How

### Question
A candidate is rank 1 in one list and rank 4 in another. Using standard RRF with \(k=60\), what is its score, and what does that number not mean?

### Expected Answer
\(1/(60+1)+1/(60+4)=1/61+1/64\approx0.032\). It is a sum of reciprocal-rank contributions—not a probability of relevance. Interpretation depends on \(k\), list count, and optional weights.

### What the Interviewer Is Testing
RRF mechanics + non-probabilistic interpretation.

### Common Weak Answer
Treating RRF as calibrated confidence.

### Canonical Lesson
- ID: `RET-08.02`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/02-Retrieval-Fusion-and-Candidate-Combination.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q6 — Failure Analysis

### Question
Offline evaluation shows fused RRF results worse than dense alone. What do you investigate before retuning \(k\)?

### Expected Answer
Compare per-source rankings vs fused top results on failing queries; inspect lexical unique entrants and relevance labels; check complementarity vs correlation; verify IDs/ranks/provenance; compare individual baselines and alternative fusion under the same eval set (RET-10). Do not assume \(k\) is the root cause.

### What the Interviewer Is Testing
Diagnosis before knob-turning.

### Common Weak Answer
“Increase k until it looks better.”

### Canonical Lesson
- ID: `RET-08.02`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/02-Retrieval-Fusion-and-Candidate-Combination.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q7 — Scenario

### Question
A hybrid system returns more candidates than the lexical baseline, but users report no improvement. How do you reason about this?

### Expected Answer
Inspect unique contributions from the added source; check whether they contain relevant items; verify whether the baseline already held key relevants; check survival into downstream ranking; separate coverage from ordering failures; weigh quality evidence vs operational cost. Larger sets ≠ more relevant coverage.

### What the Interviewer Is Testing
Coverage vs size; stage attribution.

### Common Weak Answer
“Hybrid must be working because we retrieve more docs.”

### Canonical Lesson
- ID: `RET-08.01` / `RET-08.03`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/01-Candidate-Generation-and-Retriever-Complementarity.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q8 — Debugging

### Question
A relevant document is missing from the final output of a hybrid pipeline. Describe investigation steps before increasing candidate depth.

### Expected Answer
Check index eligibility/filters; inspect each source list for the ID; verify source depths; validate identity mapping/dedup rules; confirm whether it ever entered the combined pool; distinguish missing membership (RET-08) from present-but-misordered (RET-09). Increasing depth without evidence is not a diagnosis.

### What the Interviewer Is Testing
Layered candidate-set debugging.

### Common Weak Answer
“Just retrieve top-500 from every source.”

### Canonical Lesson
- ID: `RET-08.03`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/03-Candidate-Depth-Deduplication-and-Coverage.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q9 — Trade-off

### Question
Is a candidate set of 100 items necessarily better than one of 20? What trade-offs decide depth?

### Expected Answer
No. Depth can raise chance of including relevants but also adds noise, latency, and ranking cost. Decide using relevant-item coverage evidence, overlap/unique contribution analysis, and operational budgets—not set size alone.

### What the Interviewer Is Testing
Depth economics.

### Common Weak Answer
“Higher k is always safer.”

### Canonical Lesson
- ID: `RET-08.03`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/03-Candidate-Depth-Deduplication-and-Coverage.md`

### Difficulty
`junior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q10 — Why

### Question
Why preserve source provenance after fusion and deduplication?

### Expected Answer
Provenance enables tracing which source/rank contributed a candidate, diagnosing noisy sources, auditing fusion behavior, and reproducing experiments. Losing provenance collapses hybrid debugging into opaque lists.

### What the Interviewer Is Testing
Observability of candidate assembly.

### Common Weak Answer
“Only the final IDs matter.”

### Canonical Lesson
- ID: `RET-08.03`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/03-Candidate-Depth-Deduplication-and-Coverage.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q11 — Architecture

### Question
Can adding a retriever reduce top-ranked relevance even if it increases candidate coverage? How is that possible?

### Expected Answer
Yes. New sources can inject irrelevant candidates that accumulate fusion score and displace better items near the top. Coverage of relevant IDs and quality of fused top ranks are different objectives; measure both (RET-10 for formal comparison).

### What the Interviewer Is Testing
Coverage vs ranking-quality tension under fusion.

### Common Weak Answer
“More sources can only help.”

### Canonical Lesson
- ID: `RET-08.02`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/02-Retrieval-Fusion-and-Candidate-Combination.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q12 — Failure Analysis

### Question
How do you tell a candidate-set failure from a ranking failure in an interview-style root-cause answer?

### Expected Answer
If known relevants never appear in the fused candidate pool, it is a candidate-generation/coverage failure (RET-08; possibly upstream RET-05/06/07). If they appear in the pool but land too low after ordering, it is ranking/reranking (RET-09). Confusing the two leads to wrong fixes.

### What the Interviewer Is Testing
Attribution clarity across chapter boundaries.

### Common Weak Answer
Blaming “the model” without checking membership.

### Canonical Lesson
- ID: `RET-08.README` / `RET-08.03`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/README.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q13 — Scenario

### Question
Lexical performs well on exact technical terms; dense performs better on paraphrases. Should you immediately adopt globally weighted RRF?

### Expected Answer
Weighted RRF is a hypothesis, not a mandate. Stratify by query type; compare standard RRF, weighted RRF, and singles under the same judgments (RET-10). If relative value varies by query class, query-dependent routing/fusion may be warranted—only with measured benefit justifying complexity.

### What the Interviewer Is Testing
Evidence-gated complexity.

### Common Weak Answer
Picking weights from intuition and shipping.

### Canonical Lesson
- ID: `RET-08.02`
- Path: `docs/04-RET/RET-08-Hybrid-Retrieval-and-Candidate-Generation/02-Retrieval-Fusion-and-Candidate-Combination.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`
