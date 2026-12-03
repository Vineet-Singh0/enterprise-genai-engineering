---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - LLM-05.01
  - LLM-05.02
  - LLM-05.03
  - LLM-05.04
  - LLM-05.05
  - LLM-05.06
  - LLM-05.07
  - LLM-05.08
  - LLM-05.09
  - LLM-05.README
concepts_tested:
  - Inference lifecycle and autoregressive loop
  - Prefill decode and KV cache
  - Decoding strategies and stopping conditions
  - Structured generation streaming and reproducibility
---

# Interview Set — Inference and Text Generation (LLM-05)

> **Mode:** test · Canonical teaching remains in LLM-05  
> Context design (LLM-06), transformers (AIF-07), serving (PROD-03) referenced only.

## Source Note

- Curriculum-driven reasoning questions spanning LLM-05.01–08.
- Emphasizes lifecycle diagnosis over API trivia.

---

## Q1 — Definition

### Question
What is inference for a language model, and how does it differ from training?

### Expected Answer
Inference runs a trained model with fixed parameters to produce outputs for new inputs. Training updates those parameters from data under an objective. Mechanism: decoding knobs (temperature, top-p, max tokens) change how tokens are selected from a frozen model—they do not retrain weights. Trade-off/boundary: confusing the two creates false expectations that generation config can “teach” new knowledge. Misconception: “Inference is just running ChatGPT,” with no lifecycle distinction. Decision: state whether parameters are being updated; if not, diagnose with generation/lifecycle tools, not training narratives.

### What the Interviewer Is Testing
Training vs inference separation.

### Common Weak Answer
“Inference is just running ChatGPT,” with no lifecycle distinction.

### Canonical Lesson
- ID: `LLM-05.01`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/01-Inference-Fundamentals-and-Execution-Lifecycle.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `new-ir`

---

## Q2 — How

### Question
Walk through one step of the autoregressive next-token loop: what representations appear, and what gets appended?

### Expected Answer
Given the current token sequence, the model emits next-token logits over the vocabulary. Mechanism: optionally convert logits to probabilities, select one token ID by a decoding rule, append that ID to the sequence, check stopping conditions, and repeat. Trade-off/boundary: keep logits, probabilities, token IDs, and decoded text as distinct objects—mixing them hides where failures live. Misconception: “The model writes a sentence all at once.” Decision: diagnose completions one step at a time: scores → selection → append → stop, then decode IDs to text only at the end of the loop.

### What the Interviewer Is Testing
Loop mechanics clarity.

### Common Weak Answer
“The model writes a sentence all at once.”

### Canonical Lesson
- ID: `LLM-05.02`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/02-The-Autoregressive-Next-Token-Generation-Loop.md`

### Difficulty
`junior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q3 — Why

### Question
Why distinguish prefill from decode, and what problem does a KV cache address?

### Expected Answer
Prefill processes the prompt prefix in bulk; decode generates new tokens step by step with a different compute profile. Mechanism: a KV cache stores prior key/value attention states so each decode step need not recompute attention over the entire growing prefix from scratch—trading memory for repeated compute savings. Trade-off/boundary: serving systems care about this split for latency and memory; the cache stores model states, not user-facing prompt text. Misconception: “KV cache stores the prompt text for the user.” Decision: explain prefill vs decode via compute shape, then describe KV cache as reused attention state under a memory cost.

### What the Interviewer Is Testing
Prefill/decode + KV cache purpose.

### Common Weak Answer
“KV cache stores the prompt text for the user.”

### Canonical Lesson
- ID: `LLM-05.03`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/03-Prefill-Decoding-and-Key-Value-Caching.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
When would you choose greedy decoding over temperature/top-p sampling, and when is greedy inappropriate?

### Expected Answer
Prefer greedy when stability, reproducibility, and low-variance completions matter more than diversity. Mechanism: greedy always picks the top-scoring token; temperature/top-p sampling reshapes or truncates the distribution to increase variety at the cost of variance and new failure modes. Trade-off/boundary: sampling does not increase model capability—only selection stochasticity—and greedy can lock into repetitive loops on some tasks. Misconception: “Higher temperature always improves answers.” Decision: default to greedy for deterministic pipelines; enable sampling only when diversity is a requirement you can evaluate.

### What the Interviewer Is Testing
Decoding strategy judgment.

### Common Weak Answer
“Higher temperature always improves answers.”

### Canonical Lesson
- ID: `LLM-05.04`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/04-Decoding-Strategies-and-Token-Selection.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Failure Analysis

### Question
An answer looks “cut off.” How do you distinguish max-token truncation from an intentional stop (EOS/stop sequence)?

### Expected Answer
Inspect finish reason / termination metadata and the configured max-token and stop settings before rewriting prompts or models. Mechanism: hitting max tokens is truncation of an unfinished sequence; EOS or an explicit stop sequence is normal completion under the generation contract. Trade-off/boundary: truncation is a configuration/limit issue; treating it as refusal or “model dumbness” sends you to the wrong fix. Misconception: immediately raising temperature or changing the model. Decision: read finish reason first—if truncated, raise/reallocate token budget or redesign for shorter outputs; if stopped, investigate content quality elsewhere.

### What the Interviewer Is Testing
Stopping-condition diagnosis.

### Common Weak Answer
Immediately raising temperature or changing the model.

### Canonical Lesson
- ID: `LLM-05.05`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/05-Generation-Configuration-and-Stopping-Conditions.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q6 — Why

### Question
Why is “please respond in JSON” insufficient as a structured-generation strategy in production?

### Expected Answer
Natural-language instructions bias the model toward structured text but do not enforce schema validity, closed brackets, or typed fields. Mechanism: production systems need validation and/or constrained decoding, plus a defined path for invalid outputs (retry, repair, fail closed). Trade-off/boundary: soft prompt instructions are not hard contracts—especially under streaming or tool-call payloads. Misconception: “Good models always return valid JSON if asked.” Decision: treat schema compliance as an engineered constraint with validators, not as a prompt courtesy.

### What the Interviewer Is Testing
Structured output realism.

### Common Weak Answer
“Good models always return valid JSON if asked.”

### Canonical Lesson
- ID: `LLM-05.06`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/06-Structured-Generation-and-Output-Constraints.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q7 — Scenario

### Question
A UI streams tokens and a client parses JSON as chunks arrive, then crashes. What LLM-05 concepts explain the failure?

### Expected Answer
Streaming delivers partial token sequences; a JSON object is often syntactically invalid until enough of the stream has arrived—and may remain invalid if generation fails. Mechanism: clients must buffer and validate against completion/finish metadata rather than treating each chunk as a finished document. Trade-off/boundary: this is an output-semantics issue in generation/streaming, not primarily a network bug. Misconception: blaming “the network” without considering partial structure. Decision: parse only after a complete, validated payload (or use incremental parsers designed for partial JSON), keyed off stream termination.

### What the Interviewer Is Testing
Streaming semantics.

### Common Weak Answer
Blaming “the network” without considering partial structure.

### Canonical Lesson
- ID: `LLM-05.07`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/07-Streaming-Generation-and-Output-Semantics.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q8 — Engineering Judgment

### Question
A teammate claims setting a random seed makes generation bit-identical everywhere. How do you respond?

### Expected Answer
A seed can reduce sampling variance under a fixed software/hardware/config stack, but it does not guarantee bit-identical outputs across implementations, parallel kernels, or library versions. Mechanism: nondeterminism can enter through floating-point reductions, batching, and sampling paths even with a seed set. Trade-off/boundary: treat reproducibility as conditional—document environment, seeds, and known limits rather than promising universal determinism. Misconception: “Seed = identical forever on all platforms.” Decision: require same stack + recorded config for replay tests, and design acceptance criteria that tolerate residual variance when stacks differ.

### What the Interviewer Is Testing
Determinism limits.

### Common Weak Answer
“Seed = identical forever on all platforms.”

### Canonical Lesson
- ID: `LLM-05.08`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/08-Determinism-Reproducibility-and-Generation-Failures.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q9 — Debugging

### Question
Outputs are repetitive and low quality after a config change. What generation-side checks do you run before rewriting prompts (LLM-06) or swapping models?

### Expected Answer
Inspect decoding settings (temperature, top-p, penalties), max tokens/stop configuration, whether sampling was unintentionally enabled, and finish reasons. Mechanism: compare against a greedy baseline with the same input to see whether the config alone explains the degradation. Trade-off/boundary: escalate to context content (LLM-06) or model selection only after generation config is ruled in or out. Misconception: immediately changing the system prompt and the model together. Decision: freeze the input, revert or isolate one decoding knob family, and re-test before broader changes.

### What the Interviewer Is Testing
Config-first generation debugging.

### Common Weak Answer
Immediately changing the system prompt and the model together.

### Canonical Lesson
- ID: `LLM-05.04` / `LLM-05.08`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/08-Determinism-Reproducibility-and-Generation-Failures.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q10 — Architecture / Boundary

### Question
Where does LLM-05 stop relative to PROD-03 serving and AGT tool execution when the model emits a structured tool-call request?

### Expected Answer
LLM-05 owns generation mechanics: producing tokens/structured outputs, including a model-emitted tool-call request as generated content (schema-shaped arguments). Mechanism: that request is still model output—not an executed side effect—until an outer system authorizes and invokes it. Trade-off/boundary: AGT owns tool authorization/execution/observation; PROD-03 owns serving infrastructure (batching, deployment, operational performance) for running generation—not tool side effects. Misconception: “The model calling tools is just inference,” or treating cluster autoscaling as inference fundamentals. Decision: discuss decoding/structured generation here; route execution and serving design to AGT and PROD.

### What the Interviewer Is Testing
LLM-05 ↔ PROD-03 and LLM-05 ↔ AGT boundary: tool-call **request** (generation) vs tool **execution**.

### Common Weak Answer
“The model calling tools is just inference” / launching into cluster autoscaling as “inference fundamentals.”

### Canonical Lesson
- ID: `LLM-05.README`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/README.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q11 — Comparison

### Question
How should an engineer mentally separate logits, probabilities, token IDs, and decoded text when diagnosing a bad completion?

### Expected Answer
Logits are raw next-token scores; probabilities are a transformed distribution some samplers use; token IDs are the discrete selections; decoded text is the tokenizer’s rendering of those IDs. Mechanism: a failure can sit in scoring, selection, stopping, or decode-to-text even when “the words look wrong.” Trade-off/boundary: collapsing all four into generic “model output” blocks diagnosis. Misconception: treating all four as interchangeable. Decision: locate the stage that first diverges from expectation—scores, chosen ID, stop reason, or decoded string—before changing prompts or models.

### What the Interviewer Is Testing
Representation hygiene in the loop.

### Common Weak Answer
Treating all four as interchangeable “model output.”

### Canonical Lesson
- ID: `LLM-05.02`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/02-The-Autoregressive-Next-Token-Generation-Loop.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
The model “ignores” a constraint that was never included in the input. Is that primarily an LLM-05 generation failure or an LLM-06 context failure?

### Expected Answer
If the constraint never entered the model input, it is primarily a context/selection failure (LLM-06)—generation cannot use absent information. Mechanism: LLM-05 applies once the assembled input and decoding configuration are set; sampler tweaks cannot recover omitted requirements. Trade-off/boundary: attribute carefully—missing input vs present-but-violated constraint need different owners. Misconception: turning up temperature to “make it listen.” Decision: inspect the assembled input for the constraint first; only then debug decoding if the constraint was present and still violated.

### What the Interviewer Is Testing
LLM-05 ↔ LLM-06 attribution.

### Common Weak Answer
Turning up temperature to “make it listen.”

### Canonical Lesson
- ID: `LLM-05.README`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/README.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q13 — Scenario

### Question
You must compare two decoding configs scientifically. What experimental hygiene does LLM-05 expect?

### Expected Answer
Fix model, tokenizer, and input where possible; change one decoding-config family at a time; record identities, parameters, finish reasons, and limitations. Mechanism: bounded, repeated comparisons beat anecdote—don’t claim unverified latency/quality numbers or declare winners from one sample. Trade-off/boundary: generation experiments answer selection-config questions; they are not full model-selection or serving benchmarks. Misconception: tweaking five knobs and declaring a winner from one sample. Decision: write a one-variable comparison plan with logged configs before interpreting which decoder is better.

### What the Interviewer Is Testing
Controlled generation experimentation.

### Common Weak Answer
Tweaking five knobs and declaring a winner from one sample.

### Canonical Lesson
- ID: `LLM-05.09`
- Path: `docs/03-LLM/LLM-05-Inference-and-Text-Generation/09-Inspecting-Generation-Systems-in-Practice.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`
