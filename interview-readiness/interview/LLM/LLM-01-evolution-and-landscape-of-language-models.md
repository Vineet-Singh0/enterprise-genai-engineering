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
A language model estimates probabilities over sequences or continuations. N-gram models condition predictions on a bounded number of preceding tokens using observed counts. That gives a clear probabilistic foundation but limits context and generalization. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “It’s a chatbot that predicts the next word, with no probabilistic or context-limit framing. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Larger n adds context but worsens data sparsity; unseen sequences get poor estimates, and sparse discrete representations do not encode relationships between symbols. Neural models learn shared parameters and representations that generalize across examples. They still do not guarantee correctness or unlimited context. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Neural models understand language, n-grams don’t. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Neural and recurrent models introduced learned representations and sequential processing, with parallelism and long-range dependency challenges. Attention and Transformers created a scalable architecture. Large-scale pretraining, data, compute, and training methods jointly produced modern capabilities. Mechanics belong to AIF-06/07. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Reciting attention equations or crediting architecture alone. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Use independent dimensions: architecture family, purpose (generative, embedding, reranking, classification), training stage, specialization, modality, access method. Encoder-only/decoder-only/encoder–decoder associations are useful abstractions, not rules. Labels describe a model; they do not replace task evaluation. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Decoder-only means chat model; encoder-only means embeddings. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
A base (pretrained) model has not necessarily had instruction-oriented adaptation and may simply continue text. Instruction tuning uses additional training to improve responses to instructions, changing learned parameters. Prompting changes only the input at inference time. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Instruction tuning is a fancy system prompt. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Instruction tuning improves usability but does not guarantee correctness, safety, or reliable compliance. Labels like instruct, chat, or aligned are imperfect clues. Critical rules need application-level validation and enforcement, plus task-specific evaluation. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Instruct models are trained to obey, so it’s fine. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
A model may demonstrate a capability yet fail inconsistently; fluent text can contain unsupported claims, and a large context window does not guarantee accurate use of context. Verification should scale with the consequences of failure, using output validation, source checks, and application controls. Retrieval can supply evidence but does not guarantee a faithful answer. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “If the demo worked, it’s reliable. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Hosted APIs provide use of a model through a service. Downloadable weights are learned parameters you can run yourself, though other artifacts may be required. Open-weight means weights are distributed; it does not establish open training data, source code, or unrestricted usage rights. Licensing and terms must be checked per distribution. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Open weights means open source and free for any use. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Self-hosting offers potential control but brings infrastructure, reliability, security, and maintenance responsibilities; it is not automatically cheaper or more private. Hosted APIs simplify integration but add provider dependency and service-specific constraints. Decide using workload, cost, operational maturity, data requirements, and permitted use; systematic comparison is LLM-10, serving specifics are PROD. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Self-hosting is cheaper and more private. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Input and output modality support are separate properties; check the exact combination in documentation. Consider modality constraints and preprocessing, and whether a pipeline of specialized components fits better than an integrated model. Multimodal support does not guarantee task reliability, so evaluate on the real workload. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “It’s multimodal, so images are covered. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Treat durable concepts (architecture ideas, classification dimensions, access models) separately from fast-changing details (names, versions, pricing, context limits, interfaces). Upgrades can change quality and compatibility, so track versions and dependencies, test before replacing a production model, isolate provider-specific details where practical, and plan migration. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Swap to the newest model; newer is better. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
LLM-01 owns history, classification, broad capabilities and limits, access terminology, and ecosystem orientation. Training objectives → LLM-02; tokenization → LLM-03; generation → LLM-05; systematic model selection → LLM-10; transformer mechanics → AIF-07; deployment and operations → PROD; governance → ENT. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: Answering every item from memory inside “landscape. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
