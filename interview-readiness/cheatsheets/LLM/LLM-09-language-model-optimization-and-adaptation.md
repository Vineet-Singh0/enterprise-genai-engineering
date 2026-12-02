---
artifact_type: cheatsheet
mode: compress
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
concepts_recalled:
  - Four optimization categories
  - Inference-time interventions
  - Full fine-tuning and PEFT
  - Compression and inference resource trade-offs
  - Optimization decision framework
---

# Cheatsheet — LLM-09 Language Model Optimization and Adaptation

> **Mode:** compress · Does **not** own training foundations (LLM-02), generation mechanics (LLM-05), evaluation method (LLM-08), model selection (LLM-10), or production serving/deployment (PROD)

## Chapter

`LLM-09` — Language Model Optimization and Adaptation

## Core Definition

- **Four categories:** inference-time interventions (weights unchanged), weight adaptation, model compression, inference performance/resource optimization.
- **Inference-time interventions:** instruction refinement, examples, generation configuration, output constraints/validation.
- **Full fine-tuning:** broad parameter updates. **PEFT:** smaller trainable set or added components.
- **LoRA:** low-rank trainable updates; **QLoRA:** LoRA on a quantized frozen base; **adapters** and **prompt/prefix tuning** add trainable components without rewriting base weights.
- **Adaptation quality:** relevance, correctness, consistency, coverage of data; train/validation/test roles; loss masking validated.
- **Compression:** quantization, pruning, distillation, or choosing a smaller model.
- **Inference cost vocabulary:** prefill, decode, TTFT, inter-token latency, throughput, KV-cache memory.
- **Decision rule:** diagnose the limitation → least invasive *sufficient* intervention → baseline + held-out evidence.

## Mental Model

```text
observed limitation + constraints
  → inference-time change? → weight adaptation? → compression? → resource tuning?
  each: hypothesis → baseline → controlled change → held-out result → decision
Stop when requirements are met or returns diminish
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Prompting vs fine-tuning | Input change vs parameter change |
| Missing information vs capability gap vs format problem | Different fixes (retrieval is RET) |
| Weight storage vs total execution memory | KV cache and activations add memory |
| Bit width/sparsity vs actual speed | Speed must be measured |
| TTFT vs inter-token latency vs throughput | Different objectives |
| Adapter artifact vs engineering result | Artifact ≠ proof of success |
| Model-level trade-offs vs PROD serving | Schedulers/infrastructure are PROD-owned |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Inference-time change | Cheap, reversible | May not fix a capability gap |
| Full fine-tune | Broad adaptation | Cost, overfitting, artifact size |
| LoRA/QLoRA | Lower trainable/optimizer/base memory | Capacity, compatibility limits |
| Quantization | Less weight memory | Capability loss; unverified speedup |
| Distillation / smaller model | Lower resource use | Quality gap to teacher/larger |
| Batching/concurrency | Utilization | Memory and per-request latency |

## Common Failure Modes

- Fine-tuning by reflex after one failed prompt
- Reporting training loss as improvement; tuning on the test set
- Weak data, bad loss masks, or label inconsistency
- Regressions elsewhere after adaptation
- Assuming compression speeds up without benchmarking the real environment
- Optimizing one metric while violating a latency/memory constraint

## Interview Traps

- “Fine-tuning teaches the model new facts reliably”
- “4-bit always means 4× faster”
- “LoRA changes nothing about the base model’s limits”
- “Bigger model fixes it”
- Designing a serving platform (PROD) or re-teaching the decode loop (LLM-05)

## High-Value Interview Questions

1. How do you decide between prompting, retrieval, fine-tuning, and compression?
2. Compare full fine-tuning, LoRA, and QLoRA.
3. How would you test whether adaptation actually helped?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Foundations / interventions | [`01`](../../../docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/01-Optimization-and-Adaptation-Foundations.md) · [`02`](../../../docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/02-Inference-Time-Interventions-and-Adaptation-Decisions.md) | Compressed |
| Fine-tuning / data | [`03`](../../../docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/03-Fine-Tuning-and-Parameter-Efficient-Adaptation.md) · [`04`](../../../docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/04-Adaptation-Data-Training-Configuration-and-Generalization.md) | Compressed |
| Compression / performance | [`05`](../../../docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/05-Model-Compression-and-Representation-Efficiency.md) · [`06`](../../../docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/06-Inference-Performance-and-Resource-Trade-offs.md) | Compressed |
| Decision / experiment | [`07`](../../../docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/07-Optimization-Trade-offs-and-Engineering-Decision-Framework.md) · [`08`](../../../docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/08-Controlled-Adaptation-Experiment-and-Practical-Lab.md) | Compressed |
| Scope | [`Readme.md`](../../../docs/03-LLM/LLM-09-Language-Model-Optimization-and-Adaptation/Readme.md) | Boundaries |

## Notes

- Prefill/decode/KV mechanics → LLM-05. Training background → LLM-02. Evaluation method → LLM-08. Model choice → LLM-10. Serving/batching infrastructure → PROD. Transformer internals → AIF-07.
