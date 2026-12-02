---
artifact_type: cheatsheet
mode: compress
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
concepts_recalled:
  - Inference lifecycle and autoregressive loop
  - Prefill decode and KV cache
  - Decoding strategies and stopping conditions
  - Structured generation streaming and reproducibility
---

# Cheatsheet — LLM-05 Inference and Text Generation

> **Mode:** compress · Does **not** own transformers (AIF-07), context engineering (LLM-06), or serving infra (PROD-03)

## Chapter

`LLM-05` — Inference and Text Generation

## Core Definition

- **Inference:** run a trained model to produce outputs; distinct from training/updating weights.
- **Autoregressive loop:** logits → (optional probs) → select token → append → repeat until stop.
- **Prefill vs decode:** process prompt once (prefill); then generate tokens iteratively (decode).
- **KV cache:** reuse prior key/value state to avoid recomputing attention over the full prefix each step.
- **Decoding controls:** greedy, temperature, top-k, top-p, repetition controls—change selection, not “understanding.”
- **Stopping:** EOS, stop sequences, max tokens, finish reasons—know normal stop vs truncation.
- **Structured generation:** schema constraints need validation; prompting alone is not a guarantee.
- **Streaming:** incremental delivery; partial outputs are incomplete by definition.

## Mental Model

```text
Trained model + config
  → prepare input tokens
  → prefill
  → decode loop (select → append → stop check)
  → decode text / stream chunks
Diagnose: config vs stop vs sampling vs structured validation
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Training vs inference | Learning weights ≠ generating tokens |
| Logits / probs / token IDs / text | Different representations in the pipeline |
| Prefill vs decode cost | Different compute profiles |
| Sampling knobs vs model quality | Controls ≠ capability upgrade |
| Prompt-for-JSON vs validated structure | Soft hope ≠ hard constraint |
| Tool-call **request** vs tool **execution** | Model may emit tool name/args as output; AGT runtime validates, authorizes, and executes—generation ≠ the external action already happened |
| Generation mechanics vs context design | LLM-05 loop ≠ LLM-06 what to put in |
| Inference vs PROD serving | Mechanics ≠ batching/deploy/ops stacks |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Greedy decoding | Deterministic-ish, sharp | Repetition; less diversity |
| Higher temperature / nucleus | Diversity | Drift, nonsense, instability |
| Low max tokens | Cost/latency control | Truncated answers |
| Strict structured decoding | Machine-usable outputs | Constraint failures; poorer free-form |
| Streaming UX | Perceived latency | Partial JSON / early user actions |

## Common Failure Modes

- Hitting max tokens and mistaking truncation for “model refused”
- Assuming seed ⇒ bit-identical reproducibility across stacks
- Treating streamed partial structured output as complete
- Tuning temperature to fix a context/evidence problem (wrong owner: LLM-06/RET)
- Confusing KV-cache/prefill behavior with “the model forgot” without inspecting inputs

## Interview Traps

- “Temperature makes the model smarter”
- “Just ask for JSON and it will always be valid”
- Explaining attention math as if this chapter owns AIF-07
- Equating API `max_tokens` with context-window engineering (LLM-06)

## High-Value Interview Questions

1. Prefill vs decode—what differs and why does KV cache help?
2. When is greedy decoding preferable to sampling?
3. Why isn’t prompting sufficient for structured outputs?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Inference lifecycle | [`01-Inference-Fundamentals-and-Execution-Lifecycle.md`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/01-Inference-Fundamentals-and-Execution-Lifecycle.md) | Compressed |
| Autoregressive loop | [`02-The-Autoregressive-Next-Token-Generation-Loop.md`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/02-The-Autoregressive-Next-Token-Generation-Loop.md) | Compressed |
| Prefill / KV cache | [`03-Prefill-Decoding-and-Key-Value-Caching.md`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/03-Prefill-Decoding-and-Key-Value-Caching.md) | Compressed |
| Decoding / stopping | [`04-Decoding-Strategies-and-Token-Selection.md`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/04-Decoding-Strategies-and-Token-Selection.md) · [`05-Generation-Configuration-and-Stopping-Conditions.md`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/05-Generation-Configuration-and-Stopping-Conditions.md) | Compressed |
| Structured / streaming / failures | [`06`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/06-Structured-Generation-and-Output-Constraints.md)–[`08`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/08-Determinism-Reproducibility-and-Generation-Failures.md) | Compressed |
| Scope | [`README.md`](../../../docs/03-LLM/LLM-05-Inference-and-Text-Generation/README.md) | Boundaries |

## Notes

- Transformers → AIF-07. Tokenization → LLM-03. Context contents/budgets → LLM-06. Serving/batching → PROD-03. Retrieval evidence supply → RET. Tool/action execution → AGT (LLM owns the generated request only).
