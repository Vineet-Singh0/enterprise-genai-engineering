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
Four categories solve different problems: inference-time interventions change how an existing model is used without updating weights; weight adaptation modifies parameters; model compression reduces representation or computation while accepting possible capability loss; inference performance/resource work targets compute, memory, latency, and throughput. Mechanism: each changes a different lever—usage, parameters, representation, or runtime resources—so they are not interchangeable labels for “make it better.” Trade-off/boundary: pick the category that matches the diagnosed limitation. Misconception: “Optimization means fine-tuning.” Decision: name the failure mode first, then choose the matching category before picking a technique.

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
Try inference-time options first: clearer instructions, examples, generation configuration, and output constraints or application validation. Mechanism: establish a baseline, state a hypothesis, make one controlled change, and evaluate against acceptance criteria. Trade-off/boundary: stop when criteria are met, returns diminish, or evidence shows the problem needs another intervention category—weight adaptation is not an automatic next step after one prompt failure. Misconception: “Prompting failed once, so fine-tune.” Decision: exhaust least-invasive sufficient fixes with measured checks before opening an adaptation project.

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
Formatting often responds to instruction/example/validation changes; missing information is often better solved by supplying evidence (retrieval, owned by RET) than by adapting weights; a capability gap may justify adaptation or a different model (LLM-10) after evidence; resource constraints point to compression or performance work. Mechanism: diagnosis selects the category—one tool for everything is the failure mode. Trade-off/boundary: do not fine-tune to paper over retrieval or serving problems. Misconception: one tool for everything. Decision: map each symptom to its category, then only escalate to weight adaptation when inference-time and selection alternatives fail measured checks.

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
Full fine-tuning updates broad parameters at higher training and artifact cost. LoRA trains low-rank updates, cutting trainable parameters and optimizer state. QLoRA pairs LoRA with a quantized frozen base to reduce base-weight memory. Adapters insert trainable modules; prompt/prefix tuning learns continuous prompts that steer behavior without updating original weights. Mechanism: methods differ in capacity, resources, artifacts, compatibility, and runtime behavior. Trade-off/boundary: none is universally equal to full fine-tuning at lower cost. Misconception: “LoRA is just a cheaper, equally good fine-tune.” Decision: choose by required capacity and resource envelope, then validate on held-out task metrics—not by PEFT brand preference.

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
Falling training loss is not proof of application-level improvement or non-regression. Mechanism: investigate data relevance/correctness/coverage, loss masking and target construction, overfitting to the adaptation set, distribution shift, and behavioral regression on protected tasks users still need. Trade-off/boundary: use validation for checkpoint/stopping decisions without repeatedly tuning on the reserved test set, and accept adaptation only if measured benefits justify the added complexity. Misconception: “Train for more epochs.” Decision: stop optimizing train loss, run held-out and regression evals, and diagnose data/objective issues before another training round.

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
Dataset construction defines what adaptation can learn, so the target behavior must be explicit before collecting examples. Mechanism: train/validation/test partitions must reflect the intended generalization claim and stay separated—without that, you cannot judge coverage or support claims about unseen cases. Trade-off/boundary: “collect everything then split randomly” often leaks related cases and blurs what success means. Misconception: “Collect as many examples as possible, then split randomly.” Decision: write the target behavior and split policy first, then build data that can falsify or support that claim.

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
Distinguish weight storage from total execution memory; numeric representation is both a resource and a behavior decision, so evaluate quality on the workload. Mechanism: do not infer speed from bit width, sparsity, or parameter count—measure latency/throughput in the intended execution environment and check compatibility of the final combined candidate. Trade-off/boundary: choose by explicit requirements, not maximum compression. Misconception: “Fewer bits means faster and the same accuracy.” Decision: accept quantization only after measured quality and performance meet the stated constraints in the target runtime.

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
Quantization restricts numerical representation (post-training with calibration, or quantization-aware training). Pruning removes selected parameters/structures; realized speedups depend on representation and execution support. Distillation trains a smaller student from teacher signals. Selecting an already-smaller model may meet requirements without compression. Mechanism: each path trades capability, resources, and compatibility differently. Trade-off/boundary: “make it smaller” is not one method. Misconception: “They all just make the model smaller.” Decision: pick the method that matches the binding constraint—memory, compute pattern, or capability—and validate the resulting candidate.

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
Separate prefill from decode, and TTFT from inter-token latency and throughput; long prompts stress prefill and KV-cache growth even when decode streaming looks fine. Mechanism: diagnose whether compute or memory is limiting before choosing an optimization, and treat any compression speedup as a hypothesis to measure. Trade-off/boundary: loop mechanics are LLM-05; production schedulers/serving stacks are PROD. Misconception: “Add GPUs” or “reduce temperature.” Decision: instrument TTFT vs decode metrics by prompt length, then optimize the prefill/memory bottleneck rather than sampling knobs.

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
Batching can raise aggregate utilization and throughput while increasing memory use (including cached state) and often individual-request latency. Mechanism: throughput must be interpreted against a defined workload mix; higher concurrency is not free speed for every user waiting on a single request. Trade-off/boundary: evaluate gains against quality, latency SLOs, and compatibility, and record experiment details so results are reproducible. Misconception: “More batching is always better.” Decision: optimize for the metric you care about—p95 latency versus throughput—under representative concurrency, not for maximum batch size alone.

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
Diagnose the problem and constraints; select candidates that address the actual limitation; eliminate infeasible options before ranking preferences; prefer a sufficiently simple intervention. Mechanism: match measurements to the objective, separate expected from observed results, treat negative/inconclusive outcomes as evidence, document the decision, and stop when requirements are met or further work lacks expected value. Trade-off/boundary: evaluation methodology detail is LLM-08; do not default to the most advanced technique. Misconception: “Use the most advanced technique available.” Decision: justify adaptation only with a measured gap that simpler interventions cannot close under stated stopping criteria.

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
Define task, hypothesis, and acceptance criteria first; establish a reproducible baseline; validate data quality, label consistency, and split integrity; keep prompt refinement separate from the primary adaptation comparison; predefine validation/checkpoint policy. Mechanism: evaluate task quality, compliance, regressions, and resource cost on held-out data; preserve configuration and rationale. Trade-off/boundary: a good outcome is a decision—including a negative result—not “adapter scores higher on train”; success ≠ production readiness (PROD). Misconception: “Train an adapter and show it scores higher on the training examples.” Decision: ship the decision record from held-out evidence, not the training-curve screenshot.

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
LLM-09 owns model-level optimization/adaptation decisions and the resource reasoning behind them (prefill/decode cost, KV-cache memory, compression trade-offs). Mechanism: production serving schedulers, continuous batching implementation, deployment, and fine-tuning pipelines are PROD; evaluation methodology/statistics are LLM-08; choosing among candidate models is LLM-10. Trade-off/boundary: answering “faster inference” with a serving-cluster design leaves LLM-09’s ownership. Misconception: answering “faster inference” with a serving-cluster design. Decision: keep model-level levers here and hand serving implementation, eval design, and selection workflow to their owners.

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
