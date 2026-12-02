---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-04.01
  - AGT-04.02
  - AGT-04.03
  - AGT-04.README
concepts_recalled:
  - Agent state, context, and lifecycle
  - Execution context management
  - Agent memory retention, retrieval, and lifecycle
---

# Cheatsheet — AGT-04 State, Context & Memory

> **Mode:** compress · Does **not** own LLM context-window engineering (LLM-06), retrieval engineering (RET), workflow durability (AGT-06), or safety (AGT-11)

## Chapter

`AGT-04` — State, Context & Memory

## Core Definition

- **State:** what is currently true about the execution (task, step, status, pending work).
- **Context:** information selected for the *current* step’s decision.
- **Memory:** information deliberately retained for potential future use.
- **Lifecycle:** input → state → context assembly → execution → state update → retention decision → retain or discard.

## Mental Model / Execution Flow

```text
Observed info
  → current state
  → context assembly (relevance + freshness + authority + scope + budget)
  → execution
  → state update
  → retention decision → memory (scoped, with provenance)
  → future recall → applicability check → candidate context
```

Three questions: *What is happening?* → state. *What does this step need?* → context. *What should stay useful later?* → memory.

**Boundary:** AGT-04 owns agent execution-context assembly and memory lifecycle. LLM-06 owns context-window constraints and prompt/context engineering for model calls.

## Key Distinctions

| Keep separate | Why |
|---|---|
| State vs memory | Execution condition ≠ retained knowledge |
| Context vs memory | Memory can supply context; it is not context |
| Available vs selected | Available information is not automatically context |
| Freshness vs authority | Recent ≠ trustworthy |
| Compaction vs truncation vs omission | Lossy summary vs mechanical cut vs deliberate exclusion |
| Recall vs applicability/validity | Retrieved memory may be stale, out of scope, or wrong |
| Expiration vs deletion | Different lifecycle operations |
| Memory retrieval vs Retrieval Engineering | Related, not the same discipline |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Larger context | More evidence | Noise, cost, missed priority |
| Aggressive compaction | Fits budget | Information loss |
| Broad retention | Richer recall | Stale/conflicting memories, privacy exposure |
| Narrow scope | Fewer wrong recalls | Missed useful reuse |

## Failure Modes

- Accumulating everything as context
- Truncation dropping critical constraints silently
- Treating every stored value as memory
- Stale or conflicting memories injected without validation
- Missing provenance → cannot correct or expire
- No correction/delete path
- Context and state conflated → unreconstructable behavior

## Interview Traps

- “Memory = vector database”
- “More context is always better”
- “Long-lived means permanent”
- Re-teaching context-window mechanics (LLM-06)

## High-Value Interview Questions

1. How do state, context, and memory differ?
2. Why is context assembled, not accumulated?
3. What makes a memory safe to recall into context?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| State / lifecycle | [`docs/05-AGT/AGT-04-State-Context-and-Memory/01-Agent-State-Context-and-Lifecycle.md`](../../../docs/05-AGT/AGT-04-State-Context-and-Memory/01-Agent-State-Context-and-Lifecycle.md) | Compressed |
| Context management | [`docs/05-AGT/AGT-04-State-Context-and-Memory/02-Context-Engineering-and-Execution-Context-Management.md`](../../../docs/05-AGT/AGT-04-State-Context-and-Memory/02-Context-Engineering-and-Execution-Context-Management.md) | Compressed |
| Memory | [`docs/05-AGT/AGT-04-State-Context-and-Memory/03-Agent-Memory-Retention-Retrieval-and-Lifecycle.md`](../../../docs/05-AGT/AGT-04-State-Context-and-Memory/03-Agent-Memory-Retention-Retrieval-and-Lifecycle.md) | Compressed |
| Boundaries | [`docs/05-AGT/AGT-04-State-Context-and-Memory/Readme.md`](../../../docs/05-AGT/AGT-04-State-Context-and-Memory/Readme.md) | Boundaries |

## Notes

- Context-window constraints → LLM-06. Runtime → AGT-02. Planning → AGT-05. Durable workflow state → AGT-06. Eval → AGT-10. Safety → AGT-11.
