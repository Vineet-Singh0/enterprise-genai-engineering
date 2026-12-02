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
Candidate generation assembles a bounded set of potentially relevant items from one or more retrieval sources; final ranking orders items available to the ranker. Mechanism: generation controls membership of the pool; ranking controls order among members—so a ranker cannot select an item absent from its input set. Trade-off/boundary: hybrid fusion and depth decisions are RET-08; ordering/reranking mechanics are RET-09. Misconception: “hybrid search just means better ranking.” Decision: design and debug membership (who enters the pool) separately from ordering (who rises to the top), and never treat ranking as a substitute for missing candidates.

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
Lexical sources excel on exact terms, IDs, and terminology; dense sources can recover semantic matches under vocabulary mismatch (mechanics owned by RET-05/06). Mechanism: complementarity exists only if unique candidates from the second source are useful for the workload’s query classes—correlated or noisy sources can add latency and duplicates without relevant coverage. Trade-off/boundary: hybrid is a measured assembly choice, not a default upgrade. Misconception: “two retrievers are always better than one.” Decision: adopt a second source only after unique-relevant contribution evidence justifies cost and fusion complexity.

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
Keep a single retriever when it covers important query types adequately, an added source contributes little unique relevant coverage, or latency/cost/complexity is unjustified. Mechanism: hybrid adds identity resolution, fusion assumptions, and operational surface area that must pay for themselves in relevant coverage. Trade-off/boundary: revisit when representative queries show systematic gaps another source could fill—and verify with relevance evidence (methodology: RET-10). Misconception: defaulting to hybrid for resume appeal. Decision: stay single-path until measured misses demonstrate a complementary failure mode the second source uniquely fixes.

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
Rank-based fusion combines positions (e.g., RRF) and avoids assuming shared score scales, but discards score magnitude. Score-based fusion can preserve magnitude when scores are compatible or carefully normalized, but is risky when retriever scores are incomparable—scale differences can dominate fused order. Mechanism: choose fusion assumptions from what the channel scores actually mean. Trade-off/boundary: neither fusion method is a relevance probability; formal comparison belongs to RET-10. Misconception: “just average the scores.” Decision: prefer rank-based fusion when score scales differ; use score-based only with proven normalization and comparable semantics.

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
Under standard RRF with \(k=60\), the score is \(1/(60+1)+1/(60+4)=1/61+1/64\approx0.032\). Mechanism: it is a sum of reciprocal-rank contributions across lists—not a probability of relevance—and interpretation depends on \(k\), list count, and optional weights. Absolute magnitude is not comparable across runs that differ in list count, depth, or weights unless those settings are documented with the score. Trade-off/boundary: changing \(k\) reshapes how deep ranks contribute; do not treat the number as calibrated confidence for thresholds. Misconception: treating RRF as calibrated confidence. Decision: report RRF as a fusion rank signal only, and evaluate fused ordering against judgments rather than absolute score cutoffs.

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
Do not assume \(k\) is the root cause when fused RRF underperforms dense alone. Mechanism: compare per-source rankings vs fused top results on failing queries; inspect lexical unique entrants and relevance labels; check complementarity vs correlation; verify IDs/ranks/provenance; compare individual baselines and alternative fusion under the same eval set (RET-10). Trade-off/boundary: retuning \(k\) can mask a noisy or non-complementary second source. Misconception: “increase \(k\) until it looks better.” Decision: fix or remove non-contributing sources and validate fusion assumptions before parameter sweeps.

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
Larger candidate sets do not imply better relevant coverage. Mechanism: inspect unique contributions from the added source; check whether those uniques contain relevant items; verify whether the baseline already held key relevants; check survival into downstream ranking; separate coverage failures from ordering failures; weigh quality evidence against operational cost. Trade-off/boundary: membership gains that never reach the user-visible top ranks are RET-09 issues after pool membership is proven. Misconception: “hybrid must be working because we retrieve more docs.” Decision: require unique-relevant contribution and end-to-end quality evidence before celebrating candidate volume.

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
Investigate membership before increasing depth. Mechanism: check index eligibility/filters; inspect each source list for the ID; verify source depths; validate identity mapping and dedup rules; confirm whether the ID ever entered the combined pool; distinguish missing membership (RET-08, possibly upstream RET-05/06/07) from present-but-misordered (RET-09). Trade-off/boundary: increasing depth without evidence is not a diagnosis and can add noise. Misconception: “just retrieve top-500 from every source.” Decision: prove where the ID disappears in the assembly path; only then raise depth if the failure is genuine depth truncation of a contributing source.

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
No—set size alone does not decide quality. Mechanism: greater depth can raise the chance of including relevants but also adds noise, latency, and ranking cost for every extra candidate. Justify depth per stage budget—candidate generation versus downstream ranking—using coverage metrics rather than raw pool size, because extras that never improve relevant membership only tax later stages. Trade-off/boundary: decide depth using relevant-item coverage evidence, overlap/unique contribution analysis, and operational budgets—not “higher \(k\) is safer.” Misconception: “higher \(k\) is always safer.” Decision: raise depth only when measured relevant coverage improves enough to justify latency/cost, and stop when additional depth mostly adds non-relevant uniques.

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
Preserve source provenance after fusion and deduplication so each candidate remains attributable to contributing sources and ranks. Mechanism: provenance enables tracing which source/rank contributed an ID, diagnosing noisy sources, auditing fusion behavior, and reproducing experiments when weights or depths change. Trade-off/boundary: losing provenance collapses hybrid debugging into opaque ID lists and blocks per-source contribution analysis. Misconception: “only the final IDs matter.” Decision: retain per-candidate source/rank (and optional score) metadata through fusion and dedup as a required observability contract for every hybrid path.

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
Yes—adding a retriever can increase relevant coverage while harming top-ranked relevance. Mechanism: new sources can inject irrelevant candidates that accumulate fusion score and displace better items near the top of the fused list. Trade-off/boundary: coverage of relevant IDs and quality of fused top ranks are different objectives; measure both (formal comparison in RET-10). Misconception: “more sources can only help.” Decision: evaluate fused top quality separately from pool coverage, and down-weight or gate noisy sources when they improve membership but degrade top ranks.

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
Attribute by membership first. Mechanism: if known relevants never appear in the fused candidate pool, it is a candidate-generation/coverage failure (RET-08; possibly upstream RET-05/06/07). If they appear in the pool but land too low after ordering, it is ranking/reranking (RET-09). Trade-off/boundary: confusing the two leads to wrong fixes—raising depth cannot fix a ranker that buries present IDs, and retuning a ranker cannot recover absent IDs. Misconception: blaming “the model” without checking membership. Decision: always answer with pool-membership evidence before proposing ranking or model changes.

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
Weighted RRF is a hypothesis, not a mandate. Mechanism: stratify by query type; compare standard RRF, weighted RRF, and single-source baselines under the same judgments (RET-10). If relative value varies by query class, query-dependent routing or fusion may be warranted—only with measured benefit justifying complexity. Trade-off/boundary: global weights can help one class while hurting another. Misconception: picking weights from intuition and shipping. Decision: adopt weighted or routed fusion only after stratified evidence shows net gain over simpler fusion and singles.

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
