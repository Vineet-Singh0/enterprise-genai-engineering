---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - LLM-02.01
  - LLM-02.02
  - LLM-02.03
  - LLM-02.04
  - LLM-02.05
  - LLM-02.06
  - LLM-02.README
concepts_recalled:
  - Training objective, loss, gradients, parameters
  - Pretraining data
  - Generalization and overfitting
  - SFT, instruction tuning, preference training
  - How training shapes learned behavior
---

# Cheatsheet — LLM-02 Training and Learned Behavior

> **Mode:** compress · Does **not** own ML/optimization foundations (AIF-03/04), inference (LLM-05), evaluation method (LLM-08), or adaptation practice (LLM-09)

## Chapter

`LLM-02` — Language Model Training and Learned Behavior

## Core Definition

- **Training:** optimize parameters from data under an objective; **inference** normally uses parameters without updating them.
- **Objective / loss / gradients:** objective defines the target; loss measures mismatch; gradients guide updates.
- **Next-token prediction:** central objective for many autoregressive LMs; it does not specify every behavior.
- **Pretraining:** broad learned patterns from a corpus; effective data may differ from raw data after filtering and sampling.
- **Generalization vs overfitting:** lower training loss is not proof of better unseen-data behavior.
- **SFT / instruction tuning:** supervised demonstrations (instruction tuning is a kind of SFT); loss masking controls which tokens are supervised.
- **Preference training:** learns from relative judgments; RLHF often uses a reward model plus policy optimization (PPO); DPO optimizes preference pairs directly.
- **Learned behavior:** parameters + training signals + inference context + runtime conditions.

## Mental Model

```text
data + objective + architecture + optimizer → parameters
parameters + input context → observed behavior
Pretraining → SFT → preference training; each can shift earlier behavior
Training metrics ≠ application quality → validate separately
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Training vs inference | Prompt content does not ordinarily update weights |
| Data exposure vs capability | Seen ≠ reliably recalled or reasoned over |
| SFT vs preference training | Demonstrations vs comparative judgments |
| RAG vs SFT | Supplies information vs shapes learned tendencies |
| Training loss vs validation vs task quality | Different evidence |
| Data quality vs data governance | Technical suitability ≠ rights/compliance (ENT) |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Aggressive filtering/dedup | Cleaner signal | Drops useful examples |
| Longer training | Lower training loss | Overfitting; wasted cost |
| Full fine-tune vs PEFT | Broad change vs fewer trainable params | Resources vs capacity (details LLM-09) |
| Preference optimization | Favored response style | Reward misspecification and hacking |
| Later training stages | Target behavior | Regressions in earlier behavior |

## Common Failure Modes

- Reading falling training loss as success
- Assuming data in the corpus guarantees accurate recall
- Blaming “training” for a failure without ruling out prompt, retrieval, generation, or app logic
- Bad loss masks or low-quality demonstrations teaching the wrong target
- Reward hacking: high reward without the intended behavior
- Fine-tuning gains on one task with silent regressions elsewhere

## Interview Traps

- “More parameters means more reliable behavior”
- “RLHF always means PPO”
- “Put the fact in the prompt and the model has learned it”
- “Learned preferences replace runtime controls”
- Deriving backprop in detail (AIF-04 owns it)

## High-Value Interview Questions

1. Why isn’t lower training loss enough evidence of a better model?
2. How do SFT and preference-based training differ, and what can go wrong with each?
3. How would you attribute a bad behavior to training without overclaiming?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Objectives / data | [`01`](../../../docs/03-LLM/LLM-02-Training-and-Learned-Behavior/01-Language-Model-Training-Foundations-and-Objectives.md) · [`02`](../../../docs/03-LLM/LLM-02-Training-and-Learned-Behavior/02-Pretraining-and-Training-Data.md) | Compressed |
| Dynamics / generalization | [`03`](../../../docs/03-LLM/LLM-02-Training-and-Learned-Behavior/03-Training-Dynamics-Generalization-and-Overfitting.md) | Compressed |
| SFT / preferences | [`04`](../../../docs/03-LLM/LLM-02-Training-and-Learned-Behavior/04-Supervised-Fine-Tuning-and-Instruction-Tuning.md) · [`05`](../../../docs/03-LLM/LLM-02-Training-and-Learned-Behavior/05-Preference-Based-Training-and-Alignment.md) | Compressed |
| Behavioral synthesis | [`06`](../../../docs/03-LLM/LLM-02-Training-and-Learned-Behavior/06-How-Training-Shapes-Learned-Behavior.md) | Compressed |
| Scope | [`Readme.md`](../../../docs/03-LLM/LLM-02-Training-and-Learned-Behavior/Readme.md) | Boundaries |

## Notes

- ML/optimization foundations → AIF-03/04. Transformers → AIF-07. Inference → LLM-05. Failure analysis → LLM-07. Evaluation → LLM-08. Adaptation experiments → LLM-09. Governance/data rights → ENT.
