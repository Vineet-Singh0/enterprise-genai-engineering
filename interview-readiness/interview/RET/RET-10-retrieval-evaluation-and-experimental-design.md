---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - RET-10.01
  - RET-10.02
  - RET-10.03
  - RET-10.04
  - RET-10.README
concepts_tested:
  - Evaluation questions and test queries
  - Relevance judgments and retrieval metrics
  - Baselines controlled experiments and ablations
  - Reproducible retrieval benchmarks
---

# Interview Set — Retrieval Evaluation & Experimental Design (RET-10)

> **Mode:** test · Canonical teaching remains in RET-10  
> Does not re-own retriever implementation (RET-05/06), candidate assembly (RET-08), or agent eval (AGT-10).

## Source Note

- **Adapted / deepened** from RET-10 interview-preparation prompts.
- **New IR framing** for metric selection, confounding, and cross-domain boundaries.

---

## Q1 — Definition / Why

### Question
Why should retrieval evaluation begin with evaluation questions rather than choosing a metric?

### Expected Answer
Metrics answer specific claims under assumptions. Starting with “what decision/claim must evidence support?” determines populations, query design, judgment policy, and which metric is fit. Metric-first evaluation often measures something convenient rather than something decision-relevant.

### What the Interviewer Is Testing
Claim-driven experimental framing.

### Common Weak Answer
“We always report nDCG@10.”

### Canonical Lesson
- ID: `RET-10.01`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/01-Retrieval-Evaluation-Questions-and-Test-Queries.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q2 — Trade-off

### Question
Why is a production query log not automatically a representative evaluation set, and how would you combine workload and coverage selection?

### Expected Answer
Logs reflect observed traffic (often dominated by easy/common queries) and can miss rare but critical scenarios, privacy-restricted cases, or underrepresented failure modes. Use a workload track for production-like claims and a coverage track for critical strata—without conflating membership counts or overstating claims.

### What the Interviewer Is Testing
Sampling/representativeness judgment.

### Common Weak Answer
“Random sample from logs is enough for everything.”

### Canonical Lesson
- ID: `RET-10.01`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/01-Retrieval-Evaluation-Questions-and-Test-Queries.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q3 — Definition

### Question
Why is relevance a query–document relationship rather than a property of a document, and when would you prefer binary vs graded judgments?

### Expected Answer
The same document can satisfy one information need and fail another (scope, locale, constraints). Binary suits clear accept/reject tasks; graded suits ranking usefulness differences. If using binary metrics on graded labels, define the threshold up front and apply it consistently.

### What the Interviewer Is Testing
Judgment design literacy.

### Common Weak Answer
“Relevant documents are the good ones in the corpus.”

### Canonical Lesson
- ID: `RET-10.02`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q4 — Why

### Question
Why is an unjudged document not equivalent to a non-relevant document, and how can judgment pooling bias system comparisons?

### Expected Answer
Unjudged means unknown under the current pool—not proven irrelevant. Pooling concentrates labels on documents retrieved by participating systems, which can favor those systems and under-credit methods that surface novel relevant docs outside the pool. Incomplete coverage requires explicit policy and caution in claims.

### What the Interviewer Is Testing
Judgment-coverage pitfalls.

### Common Weak Answer
“If it’s not labeled relevant, treat it as zero.”

### Canonical Lesson
- ID: `RET-10.02`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md`

### Difficulty
`senior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q5 — How / Metric Selection

### Question
When would you choose Precision@K vs Recall@K vs MRR vs nDCG, and what claim does each support?

### Expected Answer
Precision@K: purity among top-K. Recall@K: fraction of known relevants recovered in top-K. MRR: how soon the first relevant appears. nDCG: graded usefulness with position discount. Choose based on the product decision (e.g., “first hit matters” vs “coverage of all policies”). Conflicting moves across metrics are informative, not a bug.

### What the Interviewer Is Testing
Metric–claim fit.

### Common Weak Answer
Listing formulas without decision mapping.

### Canonical Lesson
- ID: `RET-10.02`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q6 — Failure Analysis

### Question
Why can MRR improve while Recall@K stays unchanged? What does that tell you about the system change?

### Expected Answer
MRR can rise if the first relevant moves earlier without increasing how many known relevants appear within K. That suggests ordering/early-rank improvement more than broader coverage of the relevant set. Do not market it as a recall win.

### What the Interviewer Is Testing
Interpreting metric disagreement.

### Common Weak Answer
“All metrics moved, so everything improved.”

### Canonical Lesson
- ID: `RET-10.02`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q7 — Distinctions

### Question
What is the difference between ANN recall and relevance recall, and why must they not be conflated in an experiment report?

### Expected Answer
ANN recall measures recovery of exact-neighbor sets under approximation (RET-06 fidelity). Relevance recall measures recovery of judged relevant items. A system can have high ANN recall and poor relevance, or vice versa depending on embedding quality and labels. Reports must name which construct was measured.

### What the Interviewer Is Testing
Construct validity across RET-06/10 boundary.

### Common Weak Answer
Using “recall” without saying of what.

### Canonical Lesson
- ID: `RET-10.02` / `RET-10.README`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q8 — Architecture / Boundary

### Question
Why can a reranker not recover a document missing from the candidate set, and which chapter owns fixing membership vs measuring the failure?

### Expected Answer
Rerankers reorder provided candidates (RET-09). Missing membership is a candidate-generation failure (RET-08; possibly RET-05/06/07 upstream). RET-10 owns measuring/comparing coverage and quality claims; it does not replace fixing assembly. Diagnosis workflows deepen in RET-11.

### What the Interviewer Is Testing
Cross-chapter attribution with eval ownership preserved.

### Common Weak Answer
“Better eval metrics will make missing docs appear.”

### Canonical Lesson
- ID: `RET-10.02`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/02-Relevance-Judgments-and-Retrieval-Metrics.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q9 — Experimental Design

### Question
Why is a production baseline necessary even if a simple baseline already exists, and what goes wrong if you change multiple components at once?

### Expected Answer
Simple baselines show basic competitiveness; production baselines answer whether the change improves the system you operate. Changing multiple components without a design that separates effects destroys attribution—you cannot defensibly assign the metric delta to one intervention.

### What the Interviewer Is Testing
Baseline purpose + confound control.

### Common Weak Answer
“Any improvement over BM25 is enough to ship.”

### Canonical Lesson
- ID: `RET-10.03`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/03-Baselines-Controlled-Experiments-and-Ablations.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q10 — Debugging / Ablation

### Question
How would you ablate a hybrid retrieval channel without confounding fusion weights or score calibration?

### Expected Answer
Disable/enable the channel under controlled fusion settings: keep weights, normalization, disabled-channel behavior, and fallback policy explicit and constant unless those are the factors under test. Separately testing “channel presence” vs “relative influence” prevents false attribution. Record empty-result handling consistently.

### What the Interviewer Is Testing
Ablation hygiene for hybrid systems (RET-08 measured by RET-10).

### Common Weak Answer
Turning a channel off while also retuning RRF weights “to be fair.”

### Canonical Lesson
- ID: `RET-10.03`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/03-Baselines-Controlled-Experiments-and-Ablations.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q11 — Trade-off

### Question
Why is an offline metric improvement insufficient by itself for production adoption?

### Expected Answer
Offline sets may miss live workload mix, user behavior, shared-resource effects, latency/cost constraints, and operational failure modes. Offline evidence supports shipping readiness claims only with stated limitations; online/shadow studies and ops guardrails address different evidence types (PROD owns runtime ops concerns).

### What the Interviewer Is Testing
Limits of offline eval.

### Common Weak Answer
“nDCG went up 2% so we deploy.”

### Canonical Lesson
- ID: `RET-10.03`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/03-Baselines-Controlled-Experiments-and-Ablations.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q12 — Scenario

### Question
A teammate says fixed-seed deterministic ranking of log queries creates a statistically random sample. What is missing?

### Expected Answer
Deterministic reproducibility ≠ probability sampling. A fixed seed makes selection repeatable; it does not by itself establish a probability design, unbiased estimator, or valid population inference. Claims of statistical randomness need an explicit sampling design and evidence—not just checksum-stable ranking.

### What the Interviewer Is Testing
Reproducibility vs sampling validity (RET-10.01).

### Common Weak Answer
Equating “seeded shuffle” with “random representative sample.”

### Canonical Lesson
- ID: `RET-10.01`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/01-Retrieval-Evaluation-Questions-and-Test-Queries.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q13 — How

### Question
What must a reproducible retrieval benchmark report include so another engineer can re-run and interpret the same comparison?

### Expected Answer
Evaluation questions/claims; query set + strata/membership; corpus snapshot; judgment rubric/labels + pooling policy; metrics + cutoffs/thresholds; system configs/versions; baselines and controls; operational measurements if claimed; limitations and non-claims. Without these, metric tables are not engineering evidence.

### What the Interviewer Is Testing
Reproducible reporting completeness (RET-10.04).

### Common Weak Answer
A screenshot of a leaderboard score.

### Canonical Lesson
- ID: `RET-10.04`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/04-Reproducible-Retrieval-Benchmark-and-Report.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `new-ir`

---

## Q14 — Architecture / Cross-Domain

### Question
How does RET-10 differ from AGT-10 evaluation, and when would you reference AGT-10 instead of expanding a retrieval benchmark?

### Expected Answer
RET-10 evaluates retrieval quality, judgments, metrics, and retrieval experiments. AGT-10 owns agent behavioral evaluation/testing. If the failure is tool-use loops, autonomy bounds, or agent task success, reference AGT-10 rather than forcing agent outcomes into retrieval metrics. RAG answer quality also needs LLM-side context/generation considerations beyond retrieval metrics alone.

### What the Interviewer Is Testing
Domain boundary discipline.

### Common Weak Answer
Treating “eval” as one universal dashboard.

### Canonical Lesson
- ID: `RET-10.README`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/README.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q15 — Failure Analysis

### Question
Constraint correctness (e.g., tenant isolation) improved in tests, but relevance metrics are flat. What conclusions are and are not supported?

### Expected Answer
You may conclude constraint behavior improved under the tested cases; you may not claim relevance quality improved. A reproducible benchmark report must keep constructs separate, state each claim’s evidence scope, and list explicit non-claims—metric tables alone do not license a broader “quality” conclusion. Offline retrieval metrics also do not establish full answer quality.

### What the Interviewer Is Testing
Report-backed claim discipline and construct separation (RET-10.04).

### Common Weak Answer
“Quality is up because filters work.”

### Canonical Lesson
- ID: `RET-10.04`
- Path: `docs/04-RET/RET-10-Retrieval-Evaluation-and-Experimental-Design/04-Reproducible-Retrieval-Benchmark-and-Report.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`
