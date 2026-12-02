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
Inference uses a trained model’s fixed parameters to produce outputs for new inputs. Training updates parameters from data. Confusing them leads to wrong expectations about what decoding knobs can change. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Inference is just running ChatGPT, with no lifecycle distinction. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Given the current token sequence, the model produces next-token logits; optionally convert to probabilities; select a token ID; append it to the sequence; check stopping; repeat. Keep logits, probabilities, token IDs, and decoded text conceptually separate. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “The model writes a sentence all at once. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Prefill processes the prompt prefix; decode generates new tokens one (or few) at a time with different compute profiles. KV cache stores prior key/value states so decode doesn’t recompute attention over the entire growing prefix from scratch each step—saving repeated work, with memory trade-offs. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “KV cache stores the prompt text for the user. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Prefer greedy when stability/reproducibility and sharp, low-variance completions matter. Inappropriate when diversity is required or greedy collapses into repetitive, low-quality loops. Sampling increases diversity but adds variance and failure modes; it does not raise model capability. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Higher temperature always improves answers. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Inspect finish reason / termination metadata and configured limits. Max-token exhaustion is truncation; EOS/stop sequences are normal completion. Don’t reinterpret truncation as refusal or “model dumbness” without checking configuration. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Immediately raising temperature or changing the model. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion. Prefer reversible evidence over labels when defending Stopping-condition diagnosis.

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
Prompting biases toward structured text but does not guarantee schema compliance, closed brackets, or type constraints. Production needs validation and/or constrained decoding, plus handling of invalid outputs. Soft instructions ≠ hard contracts. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Good models always return valid JSON if asked. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Streaming delivers partial outputs; structured objects may be invalid until the stream completes (or may never be valid). Clients must buffer/validate, not treat every chunk as a finished document. Stream termination and finish metadata matter. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: Blaming “the network” without considering partial structure. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Seeds can reduce variance under fixed software/hardware/config, but do not guarantee cross-stack reproducibility (implementations, parallel ops, sampling paths). Treat reproducibility as conditional; document environment and limits. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Seed = identical forever on all platforms. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion. Prefer reversible evidence over labels when defending Determinism limits.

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
Inspect decoding settings (temperature/top-p/penalties), max tokens/stop config, whether sampling was unintentionally enabled, and finish reasons. Compare against a greedy baseline. Only then escalate to context content or model selection. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Immediately changing the system prompt and the model together. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion. Prefer reversible evidence over labels when defending Config-first generation debugging.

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
LLM-05 owns **generation mechanics**: producing tokens/structured outputs, including a model-emitted **tool-call request** as generated content (schema-shaped JSON/arguments). That request is still model output—not an executed side effect. **AGT** (tools/action execution) owns whether/how the request is authorized, invoked, and observed. **PROD-03** owns production serving infrastructure (batching, deployment, operational performance stacks) for running generation, not tool side effects. Discuss decoding/structured generation here; don’t turn the answer into serving design or agent orchestration. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “The model calling tools is just inference / launching into cluster autoscaling as “inference fundamentals. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Logits are raw next-token scores; probabilities are a transformed distribution used by some samplers; token IDs are discrete selections; text is the tokenizer decode of IDs. Failures can sit in selection, stopping, or decoding-to-text—not only “the words look wrong.” Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: Treating all four as interchangeable “model output. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
If the constraint never entered the model input, it’s a context/selection problem (LLM-06)—generation can’t use absent information. LLM-05 applies once inputs and decoding config are set. Attribute carefully before tuning samplers. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: Turning up temperature to “make it listen. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Fix model/tokenizer/input where possible; change one config family at a time; record identity, parameters, finish reasons, and limitations; don’t claim unverified measurements. Prefer bounded comparisons over anecdote. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Tweaking five knobs and declaring a winner from one sample. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion. Prefer reversible evidence over labels when defending Controlled generation experimentation.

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
