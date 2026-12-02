---
artifact_type: cheatsheet
mode: compress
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
concepts_recalled:
  - Statistical to neural language modeling
  - Model classification dimensions
  - Pretrained vs instruction-tuned models
  - Capability vs reliability
  - Access, open weights, multimodal, ecosystem change
---

# Cheatsheet — LLM-01 Evolution and Landscape of Language Models

> **Mode:** compress · Does **not** own training (LLM-02), transformer mechanics (AIF-06/07), systematic selection (LLM-10), or serving/governance (PROD/ENT)

## Chapter

`LLM-01` — Evolution and Landscape of Language Models

## Core Definition

- **Language model:** estimates probabilities over sequences or continuations.
- **Statistical / n-gram:** counts over a limited preceding context; bigger n gives more context but worse sparsity.
- **Neural LM:** learned parameters and representations share patterns across examples; no correctness guarantee.
- **Classification dimensions:** architecture, purpose, training stage, specialization, modality, access method—independent axes.
- **Base vs instruction-tuned:** instruction tuning changes parameters through training; prompting changes only the input.
- **Capability ≠ reliability:** fluent output is not evidence of correctness.
- **Access terms:** hosted API, downloadable weights, open-weight, open-source are different claims; licensing is separate.
- **Ecosystem facts:** names, versions, pricing, interfaces, availability change; concepts last longer.

## Mental Model

```text
counts (n-gram) → learned parameters (neural) → attention/Transformers
  → large-scale pretraining → instruction tuning / adaptation
Classify on independent axes; confirm fit with workload-specific evidence
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Architecture vs purpose | Decoder-only is not “the chat model”; labels are abstractions, not rules |
| Generative vs embedding vs reranking models | Different roles in one system |
| Pretraining vs instruction tuning vs alignment | Alignment is broader than instruction tuning |
| Input vs output modality support | Support must be checked per combination |
| Open weights vs open source | Weights ≠ data, code, or unrestricted rights |
| History vs mechanics | LLM-01 gives motivation; mechanics live in AIF/LLM-02+ |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Hosted API | Simple integration | Provider dependency, service constraints |
| Self-hosted weights | Control | Infra, security, maintenance burden |
| General-purpose model | Broad coverage | Not a universal quality ranking |
| Multimodal model | Fewer components | Not better on every task |
| Pipeline of specialists | Per-component control | Integration complexity |

## Common Failure Modes

- Treating fluent output or a large context window as proof of correctness
- Assuming an instruct/chat label guarantees safety or reliability
- Equating “open weights” with open source or free-to-use commercially
- Hard-coding model names, versions, or provider quirks without migration tests
- Assuming multimodal support covers every input/output combination
- Choosing by size or demos instead of workload evidence

## Interview Traps

- “Larger or newer is always better”
- “Instruction tuning is just prompting”
- “Open weights means open source”
- Re-teaching attention or Transformer internals (AIF-07 owns it)
- Quoting current rankings or prices as durable facts

## High-Value Interview Questions

1. Why did language modeling move from n-grams to neural models, and what did it *not* fix?
2. How do base and instruction-tuned models differ, and what remains unguaranteed?
3. How do you classify a model without conflating architecture, purpose, and modality?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Evolution | [`01`](../../../docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/01-Evolution-of-Language-Modeling.md) · [`02`](../../../docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/02-From-Neural-Language-Models-to-Modern-LLMs.md) | Compressed |
| Families / tuning | [`03`](../../../docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/03-Modern-Language-Model-Families.md) · [`04`](../../../docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/04-Pretrained-and-Instruction-Tuned-Models.md) | Compressed |
| Capabilities / limits | [`05`](../../../docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/05-Model-Capabilities-Limitations-and-Misconceptions.md) | Compressed |
| Access / multimodal / ecosystem | [`06`](../../../docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/06-Model-Access-Distribution-and-Open-Weights.md)–[`08`](../../../docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/08-Model-Ecosystem-and-Engineering-Implications.md) | Compressed |
| Scope | [`Readme.md`](../../../docs/03-LLM/LLM-01-Evolution-and-Landscape-of-Language-Models/Readme.md) | Boundaries |

## Notes

- Training → LLM-02. Tokenization → LLM-03. Generation → LLM-05. Behavior/failures → LLM-07. Evaluation → LLM-08. Selection → LLM-10. Transformers → AIF-07. Deployment/governance → PROD/ENT.
