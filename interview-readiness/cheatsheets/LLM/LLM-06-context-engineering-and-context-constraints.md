---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - LLM-06.01
  - LLM-06.02
  - LLM-06.03
  - LLM-06.04
  - LLM-06.05
  - LLM-06.06
  - LLM-06.07
  - LLM-06.08
  - LLM-06.README
concepts_recalled:
  - Context fundamentals and model input
  - Composition selection and token budgets
  - Ordering long conversation and compression
  - Context constraints and failure modes
---

# Cheatsheet — LLM-06 Context Engineering and Context Constraints

> **Mode:** compress · Does **not** own generation loops (LLM-05), retrieval pipelines (RET), or agent memory (AGT-04)

## Chapter

`LLM-06` — Context Engineering and Context Constraints

## Core Definition

- **Context engineering:** decide what information the model receives this inference step, how it’s organized, and how it’s kept within constraints.
- **Complete model input ≠ prompt string alone:** instructions, user input, history, retrieved evidence, tool results, structured fields—as the interface allows.
- **Learned knowledge vs supplied information:** weights vs what you put in now.
- **Selection criteria:** relevance, authority, freshness, completeness, task fit—more tokens ≠ better.
- **Token budget / context window:** capacity is finite; allocation is an engineering decision.
- **Ordering / utilization:** position and organization can affect what gets used—test, don’t mythologize.
- **Compression:** trim/summarize with fidelity risk; protect decisions, constraints, evidence.
- **Failures:** overflow, truncation, missing evidence, contradictions, stale instructions—diagnose without blaming context for every error.

## Mental Model

```text
Task → select information → transform/compress
  → fit budget/constraints → assemble order
  → generate (LLM-05) → inspect outcomes
  → compare alternatives; record decisions
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Prompt vs full model input vs app state | Different scopes of “what the system knows” |
| Context design vs decoding config | What you supply ≠ how tokens are sampled |
| Retrieved evidence suitability vs RET pipelines | Include/exclude evidence ≠ build retriever |
| Conversational continuity vs AGT memory architecture | History selection ≠ agent memory system |
| Context reduction vs model compression (LLM-09) | Input shrinking ≠ weight quantization |
| Context hypothesis vs every model failure (LLM-07) | Not all bugs are context bugs |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| More history/evidence | Coverage | Noise, cost, contradiction, truncation |
| Aggressive summarization | Fits budget | Lost qualifiers/constraints/sources |
| Front-load instructions | Salience (sometimes) | Neglect later evidence if untested |
| Strict budgets | Predictable cost/latency | Forced omissions |
| Include tool/retrieval dumps raw | Fidelity | Bloat; bury the signal |

## Common Failure Modes

- Context overflow/silent truncation dropping critical constraints
- Stale or conflicting instructions in long threads
- Irrelevant retrieved text drowning the task (selection failure; retrieval quality → RET)
- Summaries that drop negations, numbers, or policy boundaries
- Assuming “lost in the middle” lore without a controlled ordering test

## Interview Traps

- “Just stuff the whole corpus into context”
- “Bigger window solves context engineering”
- Re-teaching RAG indexing as context design
- Blaming sampling temperature for missing evidence in the prompt

## High-Value Interview Questions

1. What do you include/exclude when the budget is tight?
2. How do you test an ordering hypothesis?
3. How do you tell context failure from generation or retrieval failure?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Fundamentals / input | [`01-Context-Fundamentals-and-Model-Input.md`](../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/01-Context-Fundamentals-and-Model-Input.md) | Compressed |
| Selection | [`02-Context-Composition-and-Information-Selection.md`](../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/02-Context-Composition-and-Information-Selection.md) | Compressed |
| Budgets | [`03-Context-Windows-and-Token-Budgeting.md`](../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/03-Context-Windows-and-Token-Budgeting.md) | Compressed |
| Ordering / history / compression | [`04`](../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/04-Context-Ordering-and-Information-Utilization.md)–[`06`](../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/06-Context-Compression-and-Information-Fidelity.md) | Compressed |
| Failures / workflow | [`07`](../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/07-Context-Constraints-and-Failure-Modes.md)–[`08`](../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/08-Context-Engineering-Workflows-and-Practical-Lab.md) | Compressed |
| Scope | [`README.md`](../../../docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/README.md) | Boundaries |

## Notes

- Generation loop → LLM-05. Retrieval systems → RET. Agent orchestration/memory → AGT. Serving/ops → PROD. Governance → ENT.
