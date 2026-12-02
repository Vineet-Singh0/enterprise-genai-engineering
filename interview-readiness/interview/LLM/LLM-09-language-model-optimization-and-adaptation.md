---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - LLM-09.01
  - LLM-09.02
  - LLM-09.03
  - LLM-09.04
  - LLM-09.05
  - LLM-09.06
  - LLM-09.07
  - LLM-09.08
  - LLM-09.README
concepts_tested:
  - Four optimization categories
  - Inference-time interventions
  - Full fine-tuning and PEFT
  - Compression and inference resource trade-offs
  - Optimization decision framework
---

# Interview Set — Language Model Optimization and Adaptation (LLM-09)

> **Mode:** test · Canonical teaching remains in LLM-09  
> Generation mechanics (LLM-05), evaluation method (LLM-08), selection (LLM-10), serving (PROD) referenced only.

## Source Note

- Curriculum-driven reasoning questions spanning LLM-09.01–08.
- No invented speedups or accuracy figures; claims are conditional on measurement.

---

## Q1 — Definition

### Question
What are the four categories of optimization and adaptation, and what distinguishes them?

### Expected Answer
Inference-time interventions change how an existing model is used without updating weights. Weight adaptation modifies parameters. Model compression reduces representation or computation requirements while accounting for capability loss. Inference performance/resource optimization addresses compute, memory, latency, and throughput. They solve different problems and are not interchangeable. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Optimization means fine-tuning. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Problem-first categorization.

### Common Weak Answer
“Optimization means fine-tuning.”

### Canonical Lesson
- ID: `LLM-09.01`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/01-Optimization-and-Adaptation-Foundations.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Trade-off

### Question
Output format is inconsistent. What do you try before fine-tuning, and when do you stop?

### Expected Answer
Inference-time options: instruction refinement, examples, generation configuration, and output constraints/application validation. Establish a baseline, state a hypothesis, make a controlled change, evaluate. Stop when acceptance criteria are met, when diminishing returns appear, or when the problem needs another intervention category. Weight adaptation is not an automatic next step. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Prompting failed once, so fine-tune. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Least-invasive-sufficient reasoning.

### Common Weak Answer
“Prompting failed once, so fine-tune.”

### Canonical Lesson
- ID: `LLM-09.02`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/02-Inference-Time-Interventions-and-Adaptation-Decisions.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q3 — Comparison

### Question
Different problems: missing information, a capability limitation, a formatting problem, a resource constraint. Which intervention category fits each?

### Expected Answer
They require different investigations: formatting often responds to instruction/example/validation changes; missing information may be better solved by supplying evidence (retrieval, owned by RET) than adapting weights; a capability gap may justify adaptation or a different model (LLM-10) after evidence; resource constraints point to compression or performance work. Diagnose first. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “One tool for everything. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Diagnosis before treatment.

### Common Weak Answer
One tool for everything.

### Canonical Lesson
- ID: `LLM-09.02`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/02-Inference-Time-Interventions-and-Adaptation-Decisions.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `new-ir`

---

## Q4 — Comparison

### Question
Compare full fine-tuning, LoRA, QLoRA, adapters, and prompt/prefix tuning.

### Expected Answer
Full fine-tuning updates broad parameters, with higher training and artifact costs. LoRA uses low-rank trainable updates, reducing trainable parameters and optimizer state. QLoRA combines LoRA with a quantized frozen base to reduce base-weight memory. Adapters add trainable task modules; prompt and prefix tuning learn representations that influence behavior without updating original weights. They differ in capacity, resources, artifacts, compatibility, and runtime behavior; none is universally best. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “LoRA is just a cheaper, equally good fine-tune. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Method distinctions and honesty about trade-offs.

### Common Weak Answer
“LoRA is just a cheaper, equally good fine-tune.”

### Canonical Lesson
- ID: `LLM-09.03`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/03-Fine-Tuning-and-Parameter-Efficient-Adaptation.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q5 — Failure Analysis

### Question
A fine-tune’s training loss dropped sharply, but users see no improvement and some tasks got worse. Why?

### Expected Answer
Falling training loss isn’t proof of application-level improvement. Investigate data relevance/correctness/consistency/coverage, loss masking and target construction, overfitting, distribution shift, and behavioral regression. Use validation evidence for checkpoint/stopping decisions without repeatedly tuning on the reserved test set, and accept only if benefits justify complexity. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Train for more epochs. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Adaptation data/generalization reasoning.

### Common Weak Answer
“Train for more epochs.”

### Canonical Lesson
- ID: `LLM-09.04`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/04-Adaptation-Data-Training-Configuration-and-Generalization.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q6 — Why

### Question
Why define the target behavior and split structure before building an adaptation dataset?

### Expected Answer
Dataset construction defines what the adaptation can learn; partitions must reflect the intended generalization claim, with training, validation, and test roles kept separate. Without a defined target, example relevance and coverage can’t be judged; without independent splits, results can’t support claims about unseen cases. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Collect as many examples as possible, then split randomly. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Data-first adaptation discipline.

### Common Weak Answer
“Collect as many examples as possible, then split randomly.”

### Canonical Lesson
- ID: `LLM-09.04`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/04-Adaptation-Data-Training-Configuration-and-Generalization.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q7 — Trade-off

### Question
Your 4-bit-quantized candidate uses less memory. What else must you verify before adopting it?

### Expected Answer
Distinguish weight storage from total execution memory; numeric representation is both a resource and a behavior decision, so evaluate quality. Don’t infer speed from bit width, sparsity, or parameter count—measure in the intended execution environment. Consider compatibility, and validate the final combined candidate. Choose by explicit requirements, not maximum compression. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Fewer bits means faster and the same accuracy. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Compression skepticism.

### Common Weak Answer
“Fewer bits means faster and the same accuracy.”

### Canonical Lesson
- ID: `LLM-09.05`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/05-Model-Compression-and-Representation-Efficiency.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q8 — Comparison

### Question
Quantization, pruning, distillation, smaller-model selection: how do they differ?

### Expected Answer
Quantization restricts numerical representation (post-training with calibration, or quantization-aware training). Pruning removes selected parameters or structures; actual benefit depends on representation and execution implementation. Distillation trains a smaller student using teacher-derived signals. Using an existing smaller model may already meet requirements. Each carries capability-resource-compatibility trade-offs. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “They all just make the model smaller. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Method literacy.

### Common Weak Answer
“They all just make the model smaller.”

### Canonical Lesson
- ID: `LLM-09.05`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/05-Model-Compression-and-Representation-Efficiency.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q9 — Scenario

### Question
Time-to-first-token is poor for long prompts, while streaming speed is fine. How do you reason about it?

### Expected Answer
Separate prefill from decode, and TTFT from inter-token latency and throughput; account for input length, output length, and KV-cache growth. Diagnose the limiting resource (compute vs memory) before choosing an optimization, and treat any speedup from compression as a hypothesis to verify. Mechanics are LLM-05; production schedulers and serving stacks are PROD. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: Add GPUs” or “reduce temperature. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Metric separation and bottleneck-first diagnosis.

### Common Weak Answer
“Add GPUs” or “reduce temperature.”

### Canonical Lesson
- ID: `LLM-09.06`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/06-Inference-Performance-and-Resource-Trade-offs.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q10 — Why

### Question
Why does batching/concurrency not simply “make inference faster”?

### Expected Answer
It can improve aggregate resource utilization and throughput, but can increase memory requirements (including cached state) and individual-request latency. Throughput must be interpreted with its workload definition. Evaluate benefits against quality and compatibility, and record experiment details. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “More batching is always better. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Latency vs throughput trade-off.

### Common Weak Answer
“More batching is always better.”

### Canonical Lesson
- ID: `LLM-09.06`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/06-Inference-Performance-and-Resource-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q11 — Engineering Judgment

### Question
Walk through how you would justify (or reject) adaptation for a task, including stopping criteria.

### Expected Answer
Diagnose the problem and constraints; select candidates that address the actual limitation; eliminate infeasible ones before comparing preferences; prefer a sufficiently simple intervention. Match measurements to the objective; separate theoretical expectation from observed results; treat negative and inconclusive results as evidence; document the decision; stop when requirements are met or further work isn’t worth its expected value. Methodology details are LLM-08. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Use the most advanced technique available. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Decision framework application.

### Common Weak Answer
“Use the most advanced technique available.”

### Canonical Lesson
- ID: `LLM-09.07`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/07-Optimization-Trade-offs-and-Engineering-Decision-Framework.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q12 — Scenario

### Question
Design a small controlled adaptation experiment and say what a good outcome looks like.

### Expected Answer
Define the task, hypothesis, and acceptance criteria first; establish a reproducible baseline; validate data quality, label consistency, and split integrity; keep prompt refinement separate from the primary adaptation comparison; predefine validation/checkpoint policy; evaluate task quality, output compliance, regressions, and resource cost on held-out data; preserve configuration and rationale. The adapter is an artifact; the outcome is the decision, and a negative result is acceptable. A successful experiment is not production readiness (PROD). Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Train an adapter and show it scores higher on the training examples. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Experiment design and honest interpretation.

### Common Weak Answer
“Train an adapter and show it scores higher on the training examples.”

### Canonical Lesson
- ID: `LLM-09.08`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/08-Controlled-Adaptation-Experiment-and-Practical-Lab.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q13 — Architecture / Boundary

### Question
Where does LLM-09 stop and PROD (serving) begin, and how does it relate to LLM-08 and LLM-10?

### Expected Answer
LLM-09 owns model-level optimization and adaptation decisions and the resource reasoning behind them (prefill/decode cost, KV-cache memory, compression trade-offs). Production serving schedulers, continuous batching implementation, deployment, and fine-tuning pipelines are PROD. Evaluation methodology and statistics are LLM-08; choosing among candidate models is LLM-10. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: Answering “faster inference” with a serving-cluster design. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
LLM-09 ↔ PROD/LLM-08/LLM-10 boundaries.

### Common Weak Answer
Answering “faster inference” with a serving-cluster design.

### Canonical Lesson
- ID: `LLM-09.README`
- Path: `docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
