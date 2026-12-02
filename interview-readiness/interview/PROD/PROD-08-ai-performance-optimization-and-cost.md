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
Relevant dimensions include end-to-end latency, time to first token, time between tokens or generation rate, total generation latency, and dependency latency such as retrieval or tools. Different products emphasize different slices—interactive chat often cares about time to first token; batch jobs care about completion time. Summarize with percentiles, not averages, because AI latency is heavy-tailed. “Average response time” alone is insufficient. Decision cue: name which latency dimension maps to the user promise, then instrument and optimize that dimension with percentile targets.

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
Variable prompt and output lengths, queueing, batching waits, and dependency variance create long tails. Averages can look healthy while a meaningful fraction of users experience slow or timed-out requests. Percentiles (such as p95/p99) and distribution views reveal the tail that drives experience, capacity headroom, and error budgets. "Averages are fine if they're low" ignores that shape and understates risk for interactive AI. Decision cue: report and gate on percentiles for user-facing paths; use averages only as secondary context, never as the sole success metric for latency.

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
Decompose end-to-end latency into stages—queue wait, retrieval, prompt construction, time to first token, generation, post-processing, and other dependencies—using traces or timed spans. Identify the dominant stage, check saturation and queueing there, then form an optimization hypothesis. Technique choice comes after bottleneck identification, not before. "Switch to a smaller model" without stage evidence is premature and may attack the wrong cost. Decision cue: attribute most of the eight seconds to a named stage; only then select an optimization that attacks that stage under a representative workload.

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
Throughput and latency often trade off: raising concurrency can increase throughput until resources saturate, after which queueing inflates latency and tails worsen. High utilization is not the same as efficiency; operating near saturation produces poor percentiles even when averages look acceptable. Understanding the operating region matters more than maximizing a single metric. “Higher utilization is always better” is false. Decision cue: find the concurrency region where throughput rises without unacceptable tail latency, and treat that—not max utilization—as the target operating point.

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
Measure a baseline under a representative workload; identify whether the bottleneck is compute-bound, memory-bound, queueing, or dependency-bound; form a hypothesis; change one relevant factor at a time; remeasure; and validate the trade-off against latency, cost, and required quality. Optimization is hypothesis-driven, not a checklist of techniques applied together. Applying quantization, batching, and caching at once without measurement confounds results. Keep a written hypothesis so the next experiment stays falsifiable. Decision cue: refuse to ship an "optimization" that cannot show before/after evidence on the bottleneck stage and a quality gate.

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
Larger static, dynamic, or continuous batching can improve accelerator efficiency and throughput by amortizing overhead across requests, but waiting to form batches adds latency and can worsen tails—especially with heterogeneous lengths that reduce packing efficiency. Tune against latency budgets and real mix. Serving owns the batching mechanism (PROD-03); PROD-08 owns efficiency trade-offs. "Bigger batches are better" ignores the latency budget users feel. Decision cue: increase batching only while measured percentile latency stays inside product limits for the actual length distribution.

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
Fitness depends on cacheability—repeated or similar requests—achievable hit rate, freshness and invalidation rules, and correctness risk if stale answers are unacceptable. Good hit rates cut latency and cost; poor hit rates add complexity without gain. Caching everything without a keying and invalidation story creates silent wrongness or policy risk. If correctness under stale hits is unclear, treat caching as a product risk, not only a perf win. Decision cue: estimate hit rate on production-like traffic, define freshness requirements, and only then invest in cache layers whose keys and TTLs match those constraints.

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
When bottleneck analysis shows memory or compute limits that a smaller footprint would relieve, and quality evaluation confirms results remain acceptable for the product. Check precision and hardware compatibility so the change actually runs efficiently on the target stack. Efficiency gains are not free if quality regresses—validation belongs with PROD-11 evidence, not assumption. "It's free speedup" is the misconception. Decision cue: require a measured efficiency win on the bottleneck plus a passed quality gate before promoting quantization or a smaller model.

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
A trustworthy benchmark states a clear question and baseline, uses a representative workload and length distribution, separates warm-up from steady state, repeats for variance, reports percentiles, compares one change at a time, and is reproducible. Benchmark the intended operating region, not only maximum throughput; open-loop load helps reveal queueing instead of hiding it. A quick tokens-per-second note is not enough for a ship decision. Decision cue: refuse decisions based on unreproducible single runs; require the comparison protocol before accepting an optimization claim.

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
Evaluate unit economics (cost per successful request, not only per token), latency percentiles that users feel, and quality evidence across segments and failure modes. Performance and cost gains are not improvements if required quality declines; acceptance evidence is owned with PROD-11. "Cheaper and faster, so ship" skips multidimensional acceptance and can hide segment harm. Document the quality bar you refused to trade away before celebrating the cost savings. Decision cue: ship only when cost/latency gains and quality gates both pass—or limit exposure (canary/shadow) until segment-level quality risk is understood.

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
Benchmarking in PROD-08 is controlled comparison to decide optimizations and cost-performance trade-offs. Observability (PROD-05) designs live operational evidence. Capacity work (PROD-07) asks how much load fits and how capacity adapts. PROD-08 asks how efficiently a given workload runs and whether a change is worth its cost and quality risk. Calling it all "monitoring and load testing" blurs ownership across chapters. Decision cue: use observability to spot symptoms, capacity to size supply, and PROD-08 experiments to choose efficiency changes with measured trade-offs.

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
