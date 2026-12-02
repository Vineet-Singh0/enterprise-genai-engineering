---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-08.01
  - PROD-08.02
  - PROD-08.03
  - PROD-08.README
concepts_tested:
  - Latency decomposition and tail latency
  - Bottleneck-first optimization
  - Batching, caching, quantization trade-offs
  - Benchmark design and cost-performance decisions
---

# Interview Set — AI Performance, Optimization & Cost (PROD-08)

> **Mode:** test · Canonical teaching remains in PROD-08  
> Vendor-neutral: name runtimes/hardware only as optional examples.

## Q1 — Definition

### Question
Which latency dimensions matter for a streaming LLM service?

### Expected Answer
End-to-end latency, time to first token, time between tokens, total generation latency, and dependency latency (retrieval, tools). Different workloads care about different ones; summarize with percentiles, not averages.

### What the Interviewer Is Testing
AI-specific performance vocabulary.

### Common Weak Answer
“Average response time.”

### Canonical Lesson
- ID: `PROD-08.01`
- Path: `docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/01-AI-Latency-Throughput-and-Performance-Analysis.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — Why (tail latency)

### Question
Why are averages misleading for AI latency?

### Expected Answer
Variable prompt and output lengths, queueing, and dependencies create long tails. Averages hide the slow requests users notice. Percentiles (p95/p99) and distributions reveal tail behavior that drives experience and budgets.

### What the Interviewer Is Testing
Tail-latency awareness.

### Common Weak Answer
“Averages are fine if they’re low.”

### Canonical Lesson
- ID: `PROD-08.01`
- Path: `docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/01-AI-Latency-Throughput-and-Performance-Analysis.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q3 — How (diagnosis)

### Question
A request takes 8 seconds. How do you find where time goes?

### Expected Answer
Decompose end-to-end latency into stages: queue wait, retrieval, prompt construction, time to first token, generation, post-processing, dependencies. Identify the dominant stage, check saturation/utilization/queueing, then form an optimization hypothesis. Bottleneck first, technique second.

### What the Interviewer Is Testing
Bottleneck-first reasoning.

### Common Weak Answer
“Switch to a smaller model.”

### Canonical Lesson
- ID: `PROD-08.01`
- Path: `docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/01-AI-Latency-Throughput-and-Performance-Analysis.md`

### Difficulty
`senior`

### Tags
- type: `how`

---

## Q4 — Concept

### Question
What is the relationship between latency, throughput, concurrency, and utilization?

### Expected Answer
Throughput and latency often trade off; concurrency raises throughput until saturation, after which queueing inflates latency. High utilization isn’t efficiency; operating near saturation produces poor tails. Understand the operating region.

### What the Interviewer Is Testing
Queueing intuition.

### Common Weak Answer
“Higher utilization is always better.”

### Canonical Lesson
- ID: `PROD-08.01`
- Path: `docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/01-AI-Latency-Throughput-and-Performance-Analysis.md`

### Difficulty
`senior`

### Tags
- type: `definition`

---

## Q5 — Process

### Question
Describe an evidence-driven inference optimization loop.

### Expected Answer
Measure baseline; identify bottleneck (e.g., compute- vs memory-bound); form hypothesis; change relevant factors one at a time; measure again; validate the trade-off against latency, cost, and required quality. Optimization is hypothesis-driven, not technique-driven.

### What the Interviewer Is Testing
Method over tricks.

### Common Weak Answer
“Apply quantization, batching, and caching.”

### Canonical Lesson
- ID: `PROD-08.02`
- Path: `docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/02-Inference-Optimization-and-Resource-Efficiency.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q6 — Trade-off (batching)

### Question
How do batching strategies affect throughput and tail latency?

### Expected Answer
Larger or dynamic/continuous batching improves accelerator efficiency and throughput but adds waiting and can hurt tail latency; variable-length requests complicate batch efficiency. Tune against latency budgets and workload mix. Serving mechanics are PROD-03.

### What the Interviewer Is Testing
Optimization trade-off reasoning.

### Common Weak Answer
“Bigger batches are better.”

### Canonical Lesson
- ID: `PROD-08.02`
- Path: `docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/02-Inference-Optimization-and-Resource-Efficiency.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q7 — Trade-off (caching)

### Question
What determines whether caching is a good optimization for an AI workload?

### Expected Answer
Cacheability (repeated or similar requests), hit rate, freshness and invalidation requirements, and correctness risk. Caching reduces latency and cost when hit rates are good but introduces staleness and complexity.

### What the Interviewer Is Testing
Cacheability reasoning.

### Common Weak Answer
“Cache everything.”

### Canonical Lesson
- ID: `PROD-08.02`
- Path: `docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/02-Inference-Optimization-and-Resource-Efficiency.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`

---

## Q8 — Trade-off (quantization)

### Question
When is quantization or a smaller model justified?

### Expected Answer
When bottleneck analysis shows memory or compute limits and quality evaluation confirms acceptable results; check precision/hardware compatibility. It trades efficiency for possible quality loss, so it needs validation (PROD-11), not assumption.

### What the Interviewer Is Testing
Quality-aware optimization.

### Common Weak Answer
“It’s free speedup.”

### Canonical Lesson
- ID: `PROD-08.02`
- Path: `docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/02-Inference-Optimization-and-Resource-Efficiency.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q9 — Benchmark design

### Question
What makes a performance benchmark trustworthy?

### Expected Answer
Clear question and baseline, representative workload and length distribution, warm-up vs steady state, repetition and variance, percentile reporting, controlled one-change comparison, and reproducibility. Benchmark the operating region, not only the maximum. Open-loop load avoids hiding queueing.

### What the Interviewer Is Testing
Experimental rigor.

### Common Weak Answer
“Run a quick load test and note tokens per second.”

### Canonical Lesson
- ID: `PROD-08.03`
- Path: `docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/03-Performance-Benchmarking-and-Cost-Performance-Trade-offs.md`

### Difficulty
`senior`

### Tags
- type: `how`

---

## Q10 — Scenario (cost-performance)

### Question
A cheaper model cuts cost 40% and latency 30%. How do you decide whether to ship it?

### Expected Answer
Evaluate unit economics (cost per successful request, not just per token), latency percentiles, and quality evidence; consider segments and failure modes. Performance/cost gains don’t count as improvement if required quality declines; acceptance evidence is PROD-11.

### What the Interviewer Is Testing
Quality-performance-cost judgment.

### Common Weak Answer
“Cheaper and faster, so ship.”

### Canonical Lesson
- ID: `PROD-08.03`
- Path: `docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/03-Performance-Benchmarking-and-Cost-Performance-Trade-offs.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q11 — Boundary

### Question
How does PROD-08 benchmarking differ from PROD-05 observability and PROD-07 capacity work?

### Expected Answer
Benchmarking is controlled comparison for optimization decisions; observability (PROD-05) is live evidence design; capacity (PROD-07) is how much load fits and scales. PROD-08 asks how efficiently a given workload runs and whether the change is worth its cost.

### What the Interviewer Is Testing
Boundary discipline.

### Common Weak Answer
“It’s all monitoring and load testing.”

### Canonical Lesson
- ID: `PROD-08.README`
- Path: `docs/06-PROD/PROD-08-AI-Performance-Optimization-and-Cost/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
