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
A model computes predictions. A serving system exposes it through an interface and runtime, loads and manages the model, handles concurrent requests via admission/queues/scheduling, executes inference, and returns responses or streams. It makes the model usable under production traffic.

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
Loading model weights into memory (and accelerator) is expensive and distinct from inference. Cold replicas add large first-request latency and delay readiness; warm replicas serve immediately. This affects restarts, version changes, replica additions, and readiness definition.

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
Request enters the serving interface; admission and concurrency limits decide if it proceeds; it may queue; routing selects a serving target; scheduling assigns a worker, possibly batching; inference executes; response returns or streams. Stages vary by system.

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
Inference consumes limited memory and compute; unlimited concurrency causes contention, memory exhaustion, and latency collapse. Unbounded queues hide overload, inflate wait time, and serve stale requests. Bounded queues and concurrency limits make pressure explicit; reliability-oriented policy lives in PROD-06.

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
Throughput and accelerator efficiency improve by grouping compatible requests, but requests wait to form batches (latency), batch size has limits, and variable-length inputs reduce compatibility. Concurrency and batching are different mechanisms. Deep optimization belongs to PROD-08.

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
It delivers incremental results, improving perceived responsiveness, but holds connections and worker resources longer and creates partial-failure cases. Serving must manage the lifecycle of long-lived responses. It concerns delivery mechanics, not token generation internals (LLM-05).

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
Capability, request type, model version, latency requirement, cost, and resource needs. Routing chooses *which serving target* is appropriate; load balancing distributes across equivalent replicas of the same target.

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
Routing selects the best target under normal conditions based on request and policy. Fallback is a reliability decision to use an alternate path when a target fails or degrades, with its own contract and quality risks (PROD-06). They can share mechanisms but have different intent and ownership.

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
Embedded: simple, low network hop, couples app and model resources. Dedicated service: isolation and independent tuning/scaling, more components. External provider: low operational burden, but dependency, limited control, and quota/cost exposure. Choose by workload, control, and constraints.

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
Serving: concurrency limits, admission, queue behavior, batching, and routing options. Adding capacity belongs to PROD-07, shedding/backpressure policy to PROD-06, tuning efficiency to PROD-08, and signals to PROD-05. Identify the serving mechanism first, then hand off.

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
Describe serving concerns: interface, loading, concurrency, queues, batching, streaming, routing, topology. Reference sampling, decoding, and context handling as generation mechanics owned by LLM-05, and mention only how they affect serving (variable output length, memory) without re-teaching them.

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
