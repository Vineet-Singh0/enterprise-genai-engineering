---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - LLM-01.01
  - LLM-01.02
  - LLM-01.03
  - LLM-01.04
  - LLM-01.05
  - LLM-01.06
  - LLM-01.07
  - LLM-01.08
  - LLM-01.README
concepts_tested:
  - Statistical to neural language modeling
  - Model classification dimensions
  - Pretrained vs instruction-tuned models
  - Capability vs reliability
  - Access, open weights, multimodal, ecosystem change
---

# Interview Set — Evolution and Landscape of Language Models (LLM-01)

> **Mode:** test · Canonical teaching remains in LLM-01  
> Training (LLM-02), transformers (AIF-07), selection method (LLM-10), serving/governance (PROD/ENT) referenced only.

## Source Note

- Curriculum-driven reasoning questions spanning LLM-01.01–08.
- Emphasizes classification and claim-checking over model trivia; no current rankings or prices.

---

## Q1 — Definition

### Question
What is a language model, and what did n-gram models assume?

### Expected Answer
A language model estimates probabilities over sequences or continuations of discrete tokens. Mechanism: n-gram models condition the next-token distribution on a fixed window of preceding tokens and estimate those conditionals from observed counts (with smoothing for sparse events). Trade-off/boundary: the Markov assumption makes estimation tractable but caps usable context and hurts generalization to unseen n-grams. Misconception: “It’s a chatbot that predicts the next word,” with no probabilistic or context-window framing. Decision: state the LM as a conditional distribution over sequences, then name the n-gram context limit as the historical baseline before neural models.

### What the Interviewer Is Testing
Basic definition and historical baseline.

### Common Weak Answer
“It’s a chatbot that predicts the next word,” with no probabilistic or context-limit framing.

### Canonical Lesson
- ID: `LLM-01.01`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/01-Evolution-of-Language-Modeling.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why did n-gram models struggle, and why did neural language models help?

### Expected Answer
N-grams fail mainly from data sparsity: larger \(n\) adds context but multiplies unseen histories, so count estimates collapse, and discrete symbols share no parameters across related tokens. Mechanism: neural LMs learn shared continuous representations and parameters that transfer statistical strength across similar contexts. Trade-off/boundary: better generalization still does not imply unlimited context, grounded truth, or reliable task compliance. Misconception: “Neural models understand language; n-grams don’t.” Decision: explain the sparsity/representation failure first, then credit shared parameters—not anthropomorphic “understanding”—as the reason neural models scaled further.

### What the Interviewer Is Testing
Motivation for the transition without overclaiming.

### Common Weak Answer
“Neural models understand language, n-grams don’t.”

### Canonical Lesson
- ID: `LLM-01.01`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/01-Evolution-of-Language-Modeling.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
Summarize the path from neural language models to modern LLMs without re-teaching attention.

### Expected Answer
Early neural and recurrent LMs introduced learned representations and sequential state, but parallelism and long-range dependency handling remained bottlenecks. Mechanism: attention-based Transformers provided a scalable compute pattern; modern LLM capability then emerged from the joint stack of architecture, large-scale pretraining data, compute, and training methods—not architecture alone. Trade-off/boundary: attention/Transformer mechanics belong to AIF-06/07; LLM-01 owns the historical synthesis and capability framing. Misconception: reciting attention equations or crediting architecture alone for “why LLMs work.” Decision: narrate representation → scalable architecture → scale of data/compute/methods, and stop before deriving attention math.

### What the Interviewer Is Testing
Historical synthesis with correct ownership boundaries.

### Common Weak Answer
Reciting attention equations or crediting architecture alone.

### Canonical Lesson
- ID: `LLM-01.02`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/02-From-Neural-Language-Models-to-Modern-LLMs.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `new-ir`

---

## Q4 — Comparison

### Question
How do you classify a model without conflating architecture, purpose, and modality?

### Expected Answer
Classify along independent dimensions: architecture family, purpose (generative, embedding, reranking, classification), training stage, specialization, modality, and access method. Mechanism: encoder-only / decoder-only / encoder–decoder are useful abstractions that often correlate with roles, but they are not hard rules that fix purpose. Trade-off/boundary: labels describe a candidate; they do not replace workload evaluation or selection methodology (LLM-10). Misconception: “Decoder-only means chat model; encoder-only means embeddings.” Decision: score a model on each dimension separately, then verify fitness on the actual task instead of inferring capability from one label.

### What the Interviewer Is Testing
Multidimensional classification.

### Common Weak Answer
“Decoder-only means chat model; encoder-only means embeddings.”

### Canonical Lesson
- ID: `LLM-01.03`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/03-Modern-Language-Model-Families.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q5 — Definition

### Question
What is the difference between a base model and an instruction-tuned model, and how does instruction tuning differ from prompting?

### Expected Answer
A base (pretrained) model is optimized primarily for next-token modeling and often continues text rather than answering instructions. Mechanism: instruction tuning is additional parameter-updating training on instruction–response data that changes learned behavior; prompting only changes the inference-time input and leaves weights unchanged. Trade-off/boundary: instruct/chat labels are imperfect clues—they improve usability tendencies but do not certify correctness or policy compliance. Misconception: “Instruction tuning is a fancy system prompt.” Decision: treat base vs instruct as a training-stage distinction, and treat prompting as an inference-time control that cannot substitute for that stage.

### What the Interviewer Is Testing
Training-stage vs inference-time distinction.

### Common Weak Answer
“Instruction tuning is a fancy system prompt.”

### Canonical Lesson
- ID: `LLM-01.04`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/04-Pretrained-and-Instruction-Tuned-Models.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — Failure Analysis

### Question
A team says “it’s an instruct model, so it will follow our formatting and safety rules.” What is wrong with this?

### Expected Answer
Instruction tuning improves instruction-following tendencies but does not guarantee formatting fidelity, safety, or policy compliance under your constraints. Mechanism: “instruct/chat/aligned” are marketing and training-stage labels, not enforceable contracts; residual failure modes remain under distribution shift and conflicting instructions. Trade-off/boundary: critical rules need application-level validation/enforcement and task-specific evaluation—not reliance on the model card label. Misconception: “Instruct models are trained to obey, so it’s fine.” Decision: demote the label to a weak prior, then require explicit acceptance tests and non-model controls for hard formatting and safety rules.

### What the Interviewer Is Testing
Label skepticism and control placement.

### Common Weak Answer
“Instruct models are trained to obey, so it’s fine.”

### Canonical Lesson
- ID: `LLM-01.04`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/04-Pretrained-and-Instruction-Tuned-Models.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q7 — Why

### Question
Why is capability not the same as reliability, and how should verification effort be set?

### Expected Answer
Capability is that a behavior can appear under some conditions; reliability is consistent, requirement-meeting behavior under the conditions that matter. Mechanism: fluent outputs can still be unsupported, and a large context window does not guarantee correct use of that context—so demos and single successes underprove production fitness. Trade-off/boundary: verification effort should scale with failure consequences via output validation, source checks, and application controls; retrieval can supply evidence but does not guarantee faithful use. Misconception: “If the demo worked, it’s reliable.” Decision: separate “can do X” from “reliably does X here,” then set verification proportional to downside risk.

### What the Interviewer Is Testing
Risk-proportionate skepticism.

### Common Weak Answer
“If the demo worked, it’s reliable.”

### Canonical Lesson
- ID: `LLM-01.05`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/05-Model-Capabilities-Limitations-and-Misconceptions.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q8 — Comparison

### Question
Distinguish hosted API access, downloadable weights, open-weight models, and open-source models.

### Expected Answer
Hosted APIs expose model use through a provider service. Downloadable weights are the learned parameters you can load and run yourself (often with additional artifacts). Mechanism: open-weight means weights are distributed; it does not imply open training data, open source code, or unrestricted commercial rights—those require separate license and terms review. Trade-off/boundary: access method, distribution rights, and operational ownership are distinct dimensions; do not collapse them. Misconception: “Open weights means open source and free for any use.” Decision: name the access channel first, then verify license/terms before assuming you can self-host, modify, or redistribute.

### What the Interviewer Is Testing
Precise access and rights terminology.

### Common Weak Answer
“Open weights means open source and free for any use.”

### Canonical Lesson
- ID: `LLM-01.06`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/06-Model-Access-Distribution-and-Open-Weights.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q9 — Trade-off

### Question
Self-hosting an open-weight model vs calling a hosted API: what must you weigh at the landscape level?

### Expected Answer
Self-hosting can increase control over runtime and data path, but it also transfers infrastructure, reliability, security, and maintenance ownership to you—it is not automatically cheaper or more private. Mechanism: hosted APIs reduce operational burden while adding provider dependency, rate/region/feature constraints, and service-change risk. Trade-off/boundary: landscape framing weighs workload, cost shape, operational maturity, data constraints, and permitted use; systematic selection is LLM-10 and serving detail is PROD. Misconception: “Self-hosting is cheaper and more private.” Decision: choose the access model from constraints and ownership capacity, not from a default preference for open weights or APIs.

### What the Interviewer Is Testing
Balanced framing and boundary awareness.

### Common Weak Answer
“Self-hosting is cheaper and more private.”

### Canonical Lesson
- ID: `LLM-01.06`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/06-Model-Access-Distribution-and-Open-Weights.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `new-ir`

---

## Q10 — Scenario

### Question
A product wants to “add image understanding” by switching to a multimodal model. What do you check before committing?

### Expected Answer
Confirm the exact input/output modality combination you need—image understanding is not identical to image generation, OCR, or document layout parsing. Mechanism: multimodal models still have modality-specific constraints and preprocessing requirements; an integrated model is optional versus a pipeline of specialized components. Trade-off/boundary: modality support is eligibility, not proven task reliability—evaluate on real images, failure cases, and latency/cost before replacing a text-only stack. Misconception: “It’s multimodal, so images are covered.” Decision: verify documented modality contract and workload evidence first; only then commit to swapping the production model family.

### What the Interviewer Is Testing
Modality scoping and evidence-based adoption.

### Common Weak Answer
“It’s multimodal, so images are covered.”

### Canonical Lesson
- ID: `LLM-01.07`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/07-Multimodal-Language-Model-Landscape.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q11 — Engineering Judgment

### Question
Your provider announces a newer model version. How do you handle the upgrade, and which facts do you treat as durable?

### Expected Answer
Separate durable concepts (architecture ideas, classification dimensions, access models, capability/reliability distinctions) from fast-changing facts (names, versions, pricing, context limits, APIs). Mechanism: a new version can change quality, formatting, tool behavior, and compatibility even under a similar brand name, so prior demos are stale evidence. Trade-off/boundary: track model identity/version as a dependency, regression-test on the workload before cutover, and isolate provider-specific details behind interfaces where practical. Misconception: “Swap to the newest model; newer is better.” Decision: treat upgrades as controlled migrations with acceptance tests—not default replacements based on release notes.

### What the Interviewer Is Testing
Ecosystem-change discipline.

### Common Weak Answer
“Swap to the newest model; newer is better.”

### Canonical Lesson
- ID: `LLM-01.08`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/08-Model-Ecosystem-and-Engineering-Implications.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
Where does LLM-01 stop? Route these questions: how loss is optimized, how tokens are produced, how to pick a model, how to deploy it.

### Expected Answer
LLM-01 owns history, classification dimensions, broad capability/limit framing, access terminology, multimodal landscape, and ecosystem-change discipline. Mechanism: route training objectives and loss optimization to LLM-02; tokenization to LLM-03; generation/decoding to LLM-05; systematic selection to LLM-10; Transformer mechanics to AIF-07; deployment/ops to PROD; governance to ENT. Trade-off/boundary: landscape answers orient and classify—they should not absorb training, serving, or selection deep dives. Misconception: answering every follow-up from memory inside “landscape.” Decision: give the ownership map explicitly and stop once the question leaves classification/history into mechanism or operations.

### What the Interviewer Is Testing
Ownership map across the curriculum.

### Common Weak Answer
Answering every item from memory inside “landscape.”

### Canonical Lesson
- ID: `LLM-01.README`
- Path: `docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
