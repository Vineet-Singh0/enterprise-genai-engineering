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
Capacity is how much workload the system can handle under defined assumptions—requests, concurrency, token volume, or other units—given its current resources and limits. Scaling is how that capacity changes as demand changes: horizontal or vertical growth, autoscaling policies, and warm pools. Capacity planning estimates what you need; scaling strategies adapt supply over time. “Scaling means adding servers” is incomplete without the capacity model those servers provide. Decision cue: state capacity in workload units first, then describe how and when the system adds or removes that capacity.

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
Characterize demand (arrival rate, concurrency, input size, output length mix), measure processing time and per-replica throughput under a realistic mix, choose a capacity unit, identify the limiting resource (compute, host memory, GPU memory, dependency quota), and add headroom with stated assumptions. Revisit when workload mix shifts. Dividing peak RPS by one server’s RPS ignores length mix and cold starts. Decision cue: build a simple model from measured bottleneck throughput × replicas × headroom, then validate it under representative load before trusting it for launches.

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
The true limit may be GPU memory, queueing delay, memory bandwidth, network, concurrency caps, or a downstream provider quota—none of which “utilization looks fine/busy” fully captures. Utilization indicates busyness, not which resource constrains useful throughput or tail latency. Scaling on GPU at an arbitrary threshold can waste money or miss the real ceiling. Decision cue: find the limiting resource with saturation and queueing evidence, then size capacity and choose autoscaling signals against that bottleneck—not against a favorite utilization chart alone.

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
Match the signal to the bottleneck and workload: queue depth, wait time, or in-flight concurrency often track user pain better than CPU or raw request rate; GPU utilization alone is a weak primary signal for many inference stacks. Also set min/max bounds, target levels, cooldowns, and account for scaling delay including model load. Treat autoscaling as a lagged control loop. CPU-based policies are a common default failure. Decision cue: pick the metric that rises when users wait, verify it under load tests, and ensure new replicas become warm before you count them as capacity.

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
Scale-to-zero cuts idle cost but incurs cold-start and model-load latency, so short bursts can produce user-visible delay or queue growth before capacity appears. Warm capacity or pre-provisioned pools absorb bursts and protect latency at the price of idle spend. Choice follows latency tolerance, burst shape, and cost constraints—not a universal rule. “Always scale to zero to save money” ignores interactive SLOs. Decision cue: if cold-start time exceeds acceptable burst wait, keep a warm floor; if workload is sparse and latency-tolerant, scale-to-zero can be rational.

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
Concurrency limits bound in-flight work so each replica stays in a useful operating region; past a point, more concurrency does not add throughput and inflates latency via contention. Queues absorb short bursts but convert excess demand into wait time; growing queues are a capacity signal, not free capacity. Neither higher concurrency nor a longer queue creates more compute. Decision cue: size concurrency for efficient throughput, bound queues to protect latency, and treat sustained queue growth as evidence you need more capacity or shedding—not just larger buffers.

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
Scaling delay exceeds burst duration, so reactive autoscaling arrives after the peak: queues grow, tail latency and errors rise, then idle capacity may appear too late. Options include warm or pre-provisioned capacity, higher minimums, predictive scaling when patterns exist, bounded queues with shedding (PROD-06), and validating these choices with burst tests. Believing “autoscaling will handle it” without comparing delay to burst length is the failure. Decision cue: if ready-time > typical burst length, do not rely on reactive scale-out alone for that SLO.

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
Run representative load, stress, burst, endurance, concurrency, and saturation tests in an environment that matches production constraints, measuring tail latency, errors, queue growth and drain, scaling delay, cold starts, and dependency limits. Compare results to targets and reproduce them. A single peak-RPS run without burst or cold-start coverage is insufficient proof. Decision cue: write a validation matrix tying each scaling claim (absorb burst, drain queues, respect max) to a test that can falsify it before launch or major traffic events.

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
Under-scaling shows persistent queue growth, rising tail latency or errors, and unmet capacity targets despite demand. Over-scaling shows chronically low utilization and idle cost with little latency benefit. Oscillation shows repeated scale-up/down cycles and unstable latency, often from noisy signals, aggressive scale-down, or missing cooldown. “Just tune thresholds” without diagnosing the pattern misses root causes. Decision cue: classify the failure from queue, latency, and replica-count time series, then fix signal, policy, or floor/ceiling—not all three at once without a hypothesis.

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
Check whether the real bottleneck is downstream: provider quotas, vector store or database limits, shared network, or configured max bounds. Confirm new replicas are actually ready and receiving traffic, and inspect queue/concurrency behavior for saturation elsewhere. Dependency constraints cap usable capacity regardless of replica count. Adding more replicas without this check wastes money and can amplify load on the true bottleneck. Scale the bottleneck you can prove, not the replica count that is easiest to change. Decision cue: if local utilization falls while throughput stays flat, hunt for an external ceiling before further scale-out.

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
PROD-07 asks how much workload fits and how capacity adapts—planning, autoscaling, and scaling validation. PROD-08 asks how efficiently a given workload runs—latency, throughput, and cost optimization of the work itself. PROD-06 asks how the system behaves under failure and overload—shedding, backpressure, timeouts. Scaling is not a substitute for efficiency work or overload protection. Calling them all “performance” loses ownership. Decision cue: choose capacity levers for demand mismatch, optimization for wasteful work, and reliability controls when the system must survive overload gracefully.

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
