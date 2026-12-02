---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-07.01
  - PROD-07.02
  - PROD-07.03
  - PROD-07.README
concepts_tested:
  - Capacity modeling and bottlenecks
  - Autoscaling signals and delay
  - Concurrency, queues, GPU resources
  - Load, burst, and scaling-failure validation
---

# Interview Set — Scaling & Capacity Engineering (PROD-07)

> **Mode:** test · Canonical teaching remains in PROD-07  
> Vendor-neutral: name autoscalers/hardware only as optional examples.

## Q1 — Definition

### Question
What is the difference between capacity and scaling?

### Expected Answer
Capacity is how much workload the system can handle; scaling is how that capacity changes as demand changes. Capacity planning estimates required resources; scaling strategies (horizontal, vertical, autoscaling) adapt them.

### What the Interviewer Is Testing
Core vocabulary.

### Common Weak Answer
“Scaling means adding servers.”

### Canonical Lesson
- ID: `PROD-07.01`
- Path: `docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — How (capacity model)

### Question
How would you estimate capacity for an LLM-backed API?

### Expected Answer
Characterize demand (request rate, concurrency, input size, output length), measure processing time and per-replica throughput under realistic mix, choose a capacity unit, identify the limiting resource (compute, memory, GPU memory, dependency quota), and add headroom and stated assumptions. Revisit as workload changes.

### What the Interviewer Is Testing
Workload-based capacity reasoning.

### Common Weak Answer
“Peak requests per second ÷ one server’s RPS.”

### Canonical Lesson
- ID: `PROD-07.01`
- Path: `docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/01-AI-Capacity-Planning-and-Scaling-Models.md`

### Difficulty
`senior`

### Tags
- type: `how`

---

## Q3 — Why (bottleneck)

### Question
Why can CPU or GPU utilization alone mislead capacity decisions?

### Expected Answer
The real limit may be GPU memory, queueing, memory bandwidth, network, concurrency limits, or a downstream/provider quota. Utilization says busy, not what constrains throughput. Find the limiting resource, then size and pick signals.

### What the Interviewer Is Testing
Bottleneck identification.

### Common Weak Answer
“Scale when GPU hits 80%.”

### Canonical Lesson
- ID: `PROD-07.01` / `PROD-07.02`
- Path: `docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/02-Autoscaling-Capacity-Concurrency-Queues-and-GPU-Resources.md`

### Difficulty
`senior`

### Tags
- type: `why`

---

## Q4 — Architecture (autoscaling)

### Question
How would you choose an autoscaling signal for GPU inference?

### Expected Answer
Match the signal to the bottleneck and workload: queue depth/wait time or concurrency often reflect load better than CPU or request rate; GPU utilization alone is weak. Consider scaling delay, target utilization, min/max bounds, cooldowns. Treat autoscaling as a control loop with lag.

### What the Interviewer Is Testing
Signal-policy-mechanism reasoning.

### Common Weak Answer
“CPU-based autoscaling.”

### Canonical Lesson
- ID: `PROD-07.02`
- Path: `docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/02-Autoscaling-Capacity-Concurrency-Queues-and-GPU-Resources.md`

### Difficulty
`senior`

### Tags
- type: `architecture`

---

## Q5 — Trade-off (warm capacity)

### Question
Compare scale-to-zero with maintaining warm capacity.

### Expected Answer
Scale-to-zero cuts idle cost but incurs cold-start and model-load latency, risking user-visible delay or queue growth. Warm capacity or pre-provisioned pools reduce latency and absorb bursts at idle cost. Choose by workload latency tolerance and burst behavior.

### What the Interviewer Is Testing
Cost vs latency trade-off.

### Common Weak Answer
“Scale to zero saves money, so always do it.”

### Canonical Lesson
- ID: `PROD-07.02`
- Path: `docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/02-Autoscaling-Capacity-Concurrency-Queues-and-GPU-Resources.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`

---

## Q6 — Concept (concurrency/queues)

### Question
How do concurrency limits and queues interact with capacity?

### Expected Answer
Concurrency limits bound in-flight work; beyond a point more concurrency doesn’t add useful throughput and may degrade latency. Queues absorb bursts but queue growth is a capacity signal and adds wait. Concurrency isn’t capacity; neither is a queue.

### What the Interviewer Is Testing
Systems-level reasoning.

### Common Weak Answer
“Increase concurrency to handle more load.”

### Canonical Lesson
- ID: `PROD-07.02`
- Path: `docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/02-Autoscaling-Capacity-Concurrency-Queues-and-GPU-Resources.md`

### Difficulty
`senior`

### Tags
- type: `how`

---

## Q7 — Scenario (burst)

### Question
A 10× burst lasts three minutes; your new GPU replicas take five minutes to be ready. What happens and what are your options?

### Expected Answer
Scaling delay exceeds burst duration, so autoscaling arrives too late: queues grow, latency and errors rise. Options: warm/pre-provisioned capacity, higher minimum, predictive scaling, bounded queues and shedding (PROD-06), and validate through burst tests.

### What the Interviewer Is Testing
Scaling-delay awareness.

### Common Weak Answer
“Autoscaling will handle it.”

### Canonical Lesson
- ID: `PROD-07.03`
- Path: `docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/03-Load-Testing-Burst-Traffic-and-Scaling-Failure.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q8 — How (validation)

### Question
How do you prove a scaling strategy works?

### Expected Answer
Run representative load, stress, burst, endurance, concurrency, and saturation tests in a valid environment, measure tail latency, errors, queue growth/drain, scaling delay, cold starts, and dependency limits. Compare behavior to targets and reproduce results.

### What the Interviewer Is Testing
Experiment design.

### Common Weak Answer
“Run a load test at peak RPS.”

### Canonical Lesson
- ID: `PROD-07.03`
- Path: `docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/03-Load-Testing-Burst-Traffic-and-Scaling-Failure.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q9 — Failure analysis

### Question
Describe under-scaling, over-scaling, and oscillation, and the evidence of each.

### Expected Answer
Under-scaling: persistent queue growth, rising tail latency/errors with limits unmet. Over-scaling: low utilization and idle cost. Oscillation: repeated scale up/down cycles with unstable latency, often from poor signals, aggressive scale-down, or missing cooldown.

### What the Interviewer Is Testing
Failure pattern recognition.

### Common Weak Answer
“Just tune the thresholds.”

### Canonical Lesson
- ID: `PROD-07.03`
- Path: `docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/03-Load-Testing-Burst-Traffic-and-Scaling-Failure.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`

---

## Q10 — Debugging (dependency limits)

### Question
You scale out replicas but throughput doesn’t improve. What do you check?

### Expected Answer
Whether the real bottleneck is downstream: provider quotas, vector store/database limits, shared network, or max bounds. Check queue and concurrency behavior and whether added replicas are actually ready. Dependency constraints cap usable capacity.

### What the Interviewer Is Testing
Capacity beyond the service.

### Common Weak Answer
“Add more replicas.”

### Canonical Lesson
- ID: `PROD-07.01` / `PROD-07.03`
- Path: `docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/03-Load-Testing-Burst-Traffic-and-Scaling-Failure.md`

### Difficulty
`senior`

### Tags
- type: `debugging`

---

## Q11 — Boundary

### Question
How does PROD-07 differ from PROD-08 and PROD-06?

### Expected Answer
PROD-07: how much workload fits and how capacity adapts. PROD-08: how efficiently a workload runs (latency, throughput, cost). PROD-06: how the system behaves under failure and overload (shedding, backpressure). Scaling is not a substitute for optimization or overload protection.

### What the Interviewer Is Testing
Boundary discipline.

### Common Weak Answer
“They’re all performance.”

### Canonical Lesson
- ID: `PROD-07.README`
- Path: `docs/06-PROD/PROD-07-Scaling-and-Capacity-Engineering/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
