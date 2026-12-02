---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - PROD-03.01
  - PROD-03.02
  - PROD-03.03
  - PROD-03.README
concepts_tested:
  - Model serving and inference lifecycle
  - Concurrency, queues, batching, streaming
  - Model routing and serving architecture
  - Serving vs reliability/scaling/optimization/LLM-05 boundaries
---

# Interview Set — Production Model & AI Serving (PROD-03)

> **Mode:** test · Canonical teaching remains in PROD-03  
> Vendor-neutral: name serving frameworks only as optional examples.  
> Scope note: serving ≠ LLM-05 generation mechanics.

## Q1 — Definition

### Question
What is the difference between a model and a production serving system?

### Expected Answer
A model computes predictions given inputs. A production serving system makes that model usable under traffic: it exposes an interface, loads and versions the model, applies admission and concurrency controls, queues and schedules work, executes inference, and returns complete or streamed responses. Serving owns the request lifecycle around the model, not just a thin HTTP wrapper. The weak answer is “wrap the model in an API.” Decision cue: if you cannot explain loading, concurrency limits, and what happens under overload, you are describing a model call—not a serving system.

### What the Interviewer Is Testing
Serving responsibilities beyond inference.

### Common Weak Answer
“Wrap the model in an API.”

### Canonical Lesson
- ID: `PROD-03.01`
- Path: `docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/01-Production-Inference-and-Model-Serving.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q2 — Why

### Question
Why does cold vs warm serving matter?

### Expected Answer
Loading weights into memory (and onto accelerators) is a distinct, often expensive phase from running inference. Cold replicas incur large first-request or readiness latency; warm replicas can serve immediately once traffic arrives. This distinction shapes restart behavior, version rollouts, scale-out lag, and how readiness probes are defined—process up is not the same as model ready. The misconception treats cold start as “just container start.” Decision cue: for any scale or release plan, ask whether new capacity is warm enough for the latency budget before counting it as available serving capacity.

### What the Interviewer Is Testing
Model-loading awareness.

### Common Weak Answer
“Cold start is just the container starting.”

### Canonical Lesson
- ID: `PROD-03.01`
- Path: `docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/01-Production-Inference-and-Model-Serving.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q3 — How (request lifecycle)

### Question
Walk through the lifecycle of one inference request in a serving system.

### Expected Answer
A request enters the serving interface; admission and concurrency limits decide accept versus reject or delay; it may wait in a queue; routing selects a serving target; scheduling assigns a worker and may form a batch; inference executes; the response returns as a full payload or a stream. Exact stages vary by topology, but the mental model must include admission and queuing—not only “model forward pass.” The weak answer skips everything between client and weights. Decision cue: when latency spikes, map time onto these stages before changing the model or claiming a capacity problem.

### What the Interviewer Is Testing
End-to-end serving mental model.

### Common Weak Answer
“Request goes to the model, returns a result.”

### Canonical Lesson
- ID: `PROD-03.01` / `PROD-03.02`
- Path: `docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q4 — Why (bounds)

### Question
Why are unlimited concurrency and unbounded queues unsafe for inference?

### Expected Answer
Inference consumes limited memory and compute; unlimited concurrency drives contention, memory exhaustion, and latency collapse as work piles onto saturated workers. Unbounded queues hide overload, inflate wait time, and may eventually serve requests that are already useless to the user. Bounded concurrency and queues make pressure visible and force an explicit policy. Detailed shedding and backpressure policy live in PROD-06; serving must still expose the limits. The weak pattern is “queue everything so nothing fails.” Decision cue: prefer early, clear rejection or delay over silent unbounded wait when resources are finite.

### What the Interviewer Is Testing
Serving limits and admission.

### Common Weak Answer
“Queue everything so nothing fails.”

### Canonical Lesson
- ID: `PROD-03.02`
- Path: `docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md`

### Difficulty
`senior`

### Tags
- type: `why`

---

## Q5 — Trade-off (batching)

### Question
What do you trade when you enable dynamic batching?

### Expected Answer
Dynamic batching groups compatible in-flight requests to improve accelerator utilization and throughput, but introduces wait-for-batch latency, size limits, and reduced efficiency when inputs have incompatible shapes or lengths. Concurrency control and batching are different levers—raising concurrency is not the same as forming better batches. Deep efficiency tuning belongs to PROD-08; serving owns the mechanism and its latency trade-off. The misconception is “batching is always faster.” Decision cue: enable or tune batching only when measured throughput gains justify the added wait against the product’s latency budget and request mix.

### What the Interviewer Is Testing
Latency–throughput trade-off.

### Common Weak Answer
“Batching is always faster.”

### Canonical Lesson
- ID: `PROD-03.02`
- Path: `docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q6 — Architecture (streaming)

### Question
What does streaming change at the serving level?

### Expected Answer
Streaming delivers incremental tokens or chunks so users perceive progress sooner, but it holds connections and worker resources for the duration of generation and creates partial-failure and cancellation cases the serving layer must handle. It is a delivery and lifecycle concern, not a claim that inference math is faster, and it is distinct from token-generation internals owned by LLM-05. The weak answer equates streaming with faster inference. Decision cue: adopt streaming when perceived latency matters, and design timeouts, backpressure, and cleanup for long-lived responses rather than treating them like short request/response calls.

### What the Interviewer Is Testing
Serving interaction pattern vs generation mechanics.

### Common Weak Answer
“Streaming is faster inference.”

### Canonical Lesson
- ID: `PROD-03.02`
- Path: `docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/02-Concurrency-Queues-Batching-and-Streaming.md`

### Difficulty
`mid`

### Tags
- type: `architecture`

---

## Q7 — Concept (routing)

### Question
What can influence a model routing decision, and how is it different from load balancing?

### Expected Answer
Routing chooses *which serving target* fits the request—capability, request type, model or version, latency or cost policy, resource needs—under normal policy. Load balancing distributes work across equivalent replicas of an already chosen target. The mechanisms may share infrastructure, but the decision criteria differ: policy fit versus replica health and fairness. Treating round-robin as “routing” collapses that distinction and hides policy mistakes when backends are not equivalent. Decision cue: if two backends are not interchangeable for the request’s requirements, you need routing policy first; only then balance across healthy replicas of the selected target.

### What the Interviewer Is Testing
Routing semantics.

### Common Weak Answer
“Routing is round-robin.”

### Canonical Lesson
- ID: `PROD-03.03`
- Path: `docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/03-Model-Routing-and-Serving-Architecture.md`

### Difficulty
`mid`

### Tags
- type: `definition`

---

## Q8 — Boundary

### Question
How do routing and reliability fallback differ?

### Expected Answer
Routing selects the preferred target under normal conditions from request attributes and policy. Fallback is a reliability decision to switch to an alternate path when a target fails or degrades, carrying its own contract, quality, and capacity risks—owned with PROD-06. Mechanisms may look similar (another model endpoint), but intent and ownership differ: preference versus recovery. The misconception is “fallback is just routing to another model.” Decision cue: document normal routing separately from failure fallback, including what quality and SLO commitments change when fallback engages.

### What the Interviewer Is Testing
Curriculum boundary discipline.

### Common Weak Answer
“Fallback is just routing to another model.”

### Canonical Lesson
- ID: `PROD-03.03` / `PROD-03.README`
- Path: `docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`

---

## Q9 — Architecture comparison

### Question
Compare embedded, dedicated, and external-provider serving.

### Expected Answer
Embedded serving keeps the model in-process or co-located: simple and low hop cost, but couples app and model resource lifecycles. A dedicated serving service isolates tuning and scaling at the cost of more components and network hops. An external provider minimizes operational burden while exposing dependency, quota, cost, and limited control. Choice follows workload, control needs, and constraints—not a universal ranking. The weak answer asserts “dedicated is always best.” Decision cue: pick the topology that matches isolation and control requirements you can operate, and name the dependency risks you accept.

### What the Interviewer Is Testing
Serving-architecture trade-offs.

### Common Weak Answer
“Dedicated is always best.”

### Canonical Lesson
- ID: `PROD-03.03`
- Path: `docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/03-Model-Routing-and-Serving-Architecture.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q10 — Scenario

### Question
Latency spikes at peak: queue depth grows and workers are saturated. Which concerns stay in serving and which move to other chapters?

### Expected Answer
Stay in serving for concurrency limits, admission, queue behavior, batching settings, and routing options that change how work is accepted and scheduled. Hand off capacity addition to PROD-07, shedding and backpressure policy to PROD-06, efficiency tuning to PROD-08, and signal design to PROD-05. Identify the serving-stage mechanism first so you do not “scale out” as a reflex. Decision cue: if workers are saturated and queues grow, decide whether to tighten admission, change batching/routing, add capacity, or shed—explicitly naming which chapter’s lever you are pulling.

### What the Interviewer Is Testing
Boundary-aware diagnosis.

### Common Weak Answer
“Scale out.”

### Canonical Lesson
- ID: `PROD-03.README`
- Path: `docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/Readme.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q11 — Boundary (LLM-05)

### Question
An interviewer asks how you’d “serve an LLM.” How do you keep serving separate from generation mechanics?

### Expected Answer
Answer with serving concerns: interface, model loading and readiness, concurrency and queues, batching, streaming delivery, routing, and topology. Mention sampling, decoding, and context handling only as generation mechanics owned by LLM-05, and only insofar as they affect serving (variable output length, memory pressure, long-lived streams). Do not turn the answer into a decoding lecture. Decision cue: if the discussion drifts into temperature or beam search, redirect to how those choices change serving resource lifetime and latency—then stop at the chapter boundary.

### What the Interviewer Is Testing
Scope discipline between serving and generation.

### Common Weak Answer
Lengthy explanation of decoding strategies.

### Canonical Lesson
- ID: `PROD-03.README`
- Path: `docs/06-PROD/PROD-03-Production-Model-and-AI-Serving/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
