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
Metrics answer specific claims under assumptions; they are not self-justifying goals. Mechanism: starting with “what decision/claim must evidence support?” determines populations, query design, judgment policy, and which metric is fit for that claim. Without that claim, teams often optimize the wrong cutoff or population and ship with misleading confidence in a convenient score. Trade-off/boundary: metric-first evaluation often measures something convenient rather than something decision-relevant, producing tidy numbers with weak shipping implications. Misconception: “we always report nDCG@10.” Decision: write the evaluation question and success claim first, then select metrics, cutoffs, and query strata that can support or refute that claim.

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
Logs reflect observed traffic—often dominated by easy/common queries—and can miss rare but critical scenarios, privacy-restricted cases, or underrepresented failure modes. Mechanism: use a workload track for production-like claims and a coverage track for critical strata, without conflating membership counts or overstating population claims. Trade-off/boundary: a pure log sample can look “real” while systematically under-testing high-cost failures. Misconception: “random sample from logs is enough for everything.” Decision: design dual tracks with explicit membership rules so workload realism and critical coverage are both evidenced.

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
Relevance is a query–document relationship because the same document can satisfy one information need and fail another (scope, locale, constraints). Mechanism: binary suits clear accept/reject tasks; graded suits ranking usefulness differences; if using binary metrics on graded labels, define the threshold up front and apply it consistently. Trade-off/boundary: corpus “goodness” is not a label. Misconception: “relevant documents are the good ones in the corpus.” Decision: define the judgment unit as (query, document) under a rubric, then choose binary vs graded to match the product decision being measured.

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
Unjudged means unknown under the current pool—not proven irrelevant. Mechanism: pooling concentrates labels on documents retrieved by participating systems, which can favor those systems and under-credit methods that surface novel relevant docs outside the pool. When a system retrieves outside the pool, schedule additional judgments or report incomplete-label bias explicitly rather than silently treating unknowns as zeros. Trade-off/boundary: incomplete coverage requires explicit policy and caution in claims. Misconception: “if it’s not labeled relevant, treat it as zero.” Decision: state pooling/coverage policy in the report, avoid silent zero-filling of unjudged docs, and qualify comparisons when novel retrievals are systematically under-labeled.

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
Choose metrics by the product claim they support. Mechanism: Precision@K measures purity among top-K; Recall@K measures fraction of known relevants recovered in top-K; MRR measures how soon the first relevant appears; nDCG measures graded usefulness with position discount. Trade-off/boundary: conflicting moves across metrics are informative, not a bug—map each to a decision (“first hit matters” vs “coverage of all policies”). Misconception: listing formulas without decision mapping. Decision: pick the metric set that can refute or support the stated evaluation question, and report disagreements rather than averaging them away.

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
MRR can rise if the first relevant moves earlier without increasing how many known relevants appear within K. Mechanism: that pattern suggests ordering/early-rank improvement more than broader coverage of the relevant set. Trade-off/boundary: do not market an MRR-only lift as a recall or coverage win; diagnose whether the change mainly reordered already-present relevants. Misconception: “all metrics moved, so everything improved” (or treating any single metric as universal quality). Decision: interpret metric disagreement as evidence about which failure mode changed, and pair claims with the matching metric construct.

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
ANN recall measures recovery of exact-neighbor sets under approximation (RET-06 fidelity). Relevance recall measures recovery of judged relevant items. Mechanism: a system can have high ANN recall and poor relevance, or the reverse, depending on embedding quality and labels. Trade-off/boundary: reports must name which construct was measured; RET-10 owns relevance constructs, while ANN fidelity remains a RET-06 diagnostic. Misconception: using “recall” without saying of what. Decision: label every recall claim as ANN-vs-exact or relevance-vs-judgments, and never treat neighbor fidelity as task success.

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
Rerankers reorder provided candidates (RET-09); they cannot invent IDs absent from the pool. Mechanism: missing membership is a candidate-generation failure (RET-08; possibly RET-05/06/07 upstream). Eval can surface recall@k or coverage gaps that prove the ID never entered the pool, but the fix still belongs to candidate generation or upstream stages—not to a different metric. Trade-off/boundary: RET-10 owns measuring/comparing coverage and quality claims; it does not replace fixing assembly—diagnosis workflows deepen in RET-11. Misconception: “better eval metrics will make missing docs appear.” Decision: measure coverage separately from ranking quality, attribute missing IDs to membership owners, and use RET-10 to evidence the failure—not to “score” it away.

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
Simple baselines show basic competitiveness; production baselines answer whether the change improves the system you operate. Mechanism: changing multiple components without a design that separates effects destroys attribution—you cannot defensibly assign the metric delta to one intervention. If multiple changes are unavoidable, use planned ablations or factorials against a frozen production baseline so interactions are measured rather than guessed after the fact. Trade-off/boundary: beating BM25 is not the same as beating today’s serving stack. Misconception: “any improvement over BM25 is enough to ship.” Decision: always compare against the production baseline under controlled single-factor (or planned factorial) changes so shipping claims are attributable.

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
Ablate a hybrid channel under controlled fusion settings. Mechanism: disable/enable the channel while keeping weights, normalization, disabled-channel behavior, and fallback policy explicit and constant unless those are the factors under test; separately testing “channel presence” vs “relative influence” prevents false attribution. Trade-off/boundary: record empty-result handling consistently so disabled channels do not silently change semantics. Misconception: turning a channel off while also retuning RRF weights “to be fair.” Decision: change one factor family at a time and document the held-constant fusion contract for the ablation.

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
Offline metric gains are necessary evidence for many shipping decisions but insufficient alone. Mechanism: offline sets may miss live workload mix, user behavior, shared-resource effects, latency/cost constraints, and operational failure modes. Trade-off/boundary: offline evidence supports readiness claims only with stated limitations; online/shadow studies and ops guardrails address different evidence types (PROD owns runtime ops concerns). Misconception: “nDCG went up 2% so we deploy.” Decision: pair offline wins with explicit limitation statements and the additional live/ops evidence your adoption risk requires.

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
Deterministic reproducibility is not probability sampling. Mechanism: a fixed seed makes selection repeatable; it does not by itself establish a probability design, unbiased estimator, or valid population inference from the log. Trade-off/boundary: checksum-stable ranking is good for re-runs, but claims of statistical randomness need an explicit sampling design and evidence. Misconception: equating “seeded shuffle” with “random representative sample.” Decision: document the sampling design separately from reproducibility controls, and only claim randomness or representativeness when that design actually supports the population inference.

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
A reproducible benchmark report must make the comparison re-runnable and interpretable. Mechanism: include evaluation questions/claims; query set plus strata/membership; corpus snapshot; judgment rubric/labels and pooling policy; metrics plus cutoffs/thresholds; system configs/versions; baselines and controls; operational measurements if claimed; limitations and non-claims. Name corpus/index snapshot IDs and judgment versions so re-runs can detect silent drift, and state what the comparison does not claim. Trade-off/boundary: without these, metric tables are not engineering evidence. Misconception: a screenshot of a leaderboard score. Decision: treat the report checklist as a gate—do not accept comparative claims that omit the elements needed to reproduce or bound them.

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
RET-10 evaluates retrieval quality, judgments, metrics, and retrieval experiments; AGT-10 owns agent behavioral evaluation/testing. Mechanism: if the failure is tool-use loops, autonomy bounds, or agent task success, reference AGT-10 rather than forcing agent outcomes into retrieval metrics. Trade-off/boundary: RAG answer quality also needs LLM-side context/generation considerations beyond retrieval metrics alone. Misconception: treating “eval” as one universal dashboard. Decision: keep retrieval claims under RET-10 and escalate agent/behavior claims to AGT-10 with a clear hand-off of what was already measured about retrieval.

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
You may conclude constraint behavior improved under the tested cases; you may not claim relevance quality improved. Mechanism: a reproducible benchmark report must keep constructs separate, state each claim’s evidence scope, and list explicit non-claims—metric tables alone do not license a broader “quality” conclusion. Trade-off/boundary: offline retrieval metrics also do not establish full answer quality. Misconception: “quality is up because filters work.” Decision: report constraint and relevance results as separate claims with separate evidence, and refuse to conflate security/eligibility wins with relevance wins.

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
