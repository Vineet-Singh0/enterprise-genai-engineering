---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-04.01
  - AGT-04.02
  - AGT-04.03
  - AGT-04.README
concepts_tested:
  - Agent state, context, and lifecycle
  - Execution context management
  - Agent memory retention, retrieval, and lifecycle
---

# Interview Set — State, Context & Memory (AGT-04)

> **Mode:** test · Canonical teaching remains in AGT-04  
> LLM context-window engineering (LLM-06), workflows, and safety are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from AGT-04 lesson interview sections.
- **New IR framing** for cross-chapter boundaries and memory hygiene scenarios.

---

## Q1 — Definition

### Question
Define state, context, and memory in an agent system and explain how they differ.

### Expected Answer
State is what is currently true about execution (task, step, status, pending work). Context is the information selected for the current step’s decision. Memory is information deliberately retained for potential future use. They interact—memory can supply context, state informs context—but have different purposes and lifecycles.

### What the Interviewer Is Testing
Vocabulary precision.

### Common Weak Answer
“They’re all the conversation history.”

### Canonical Lesson
- ID: `AGT-04.01`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/01-Agent-State-Context-and-Lifecycle.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — How

### Question
Walk through the lifecycle from an incoming event to a future context.

### Expected Answer
Input/event → current state → context assembly → execution → state update → retention decision → retain or discard → possibly recalled later as candidate context. Each handoff is a distinct decision point that can be inspected.

### What the Interviewer Is Testing
Lifecycle separation of responsibilities.

### Common Weak Answer
“Append everything to the prompt.”

### Canonical Lesson
- ID: `AGT-04.01`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/01-Agent-State-Context-and-Lifecycle.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q3 — Why

### Question
Why is context assembled rather than accumulated?

### Expected Answer
Information relevant to one step may be noise for another. Assembly selects by relevance, freshness, authority, and scope, then prioritizes and orders under a budget. Accumulation grows unbounded, buries critical constraints, and raises cost and error rates.

### What the Interviewer Is Testing
Selection discipline.

### Common Weak Answer
“More context gives better answers.”

### Canonical Lesson
- ID: `AGT-04.02`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/02-Context-Engineering-and-Execution-Context-Management.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q4 — Boundary

### Question
What does AGT-04 own about context versus LLM-06?

### Expected Answer
AGT-04 owns how an agent assembles and manages execution context across steps—what state and memory feed each decision. LLM-06 owns context engineering and constraints for model calls generally (window limits, prompt composition). Reference LLM-06; do not re-teach it here.

### What the Interviewer Is Testing
Chapter-boundary clarity.

### Common Weak Answer
“They’re the same topic.”

### Canonical Lesson
- ID: `AGT-04.02` / `AGT-04.README`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/02-Context-Engineering-and-Execution-Context-Management.md`

### Difficulty
`senior`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q5 — Definition

### Question
Distinguish compaction, truncation, and omission.

### Expected Answer
Compaction reduces size by summarizing or condensing, risking loss. Truncation is mechanical cutting that can remove critical content arbitrarily. Omission is a deliberate engineering decision to exclude information judged irrelevant. Only omission is intentional selection.

### What the Interviewer Is Testing
Awareness of information-loss modes.

### Common Weak Answer
“They all mean shrinking the prompt.”

### Canonical Lesson
- ID: `AGT-04.02`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/02-Context-Engineering-and-Execution-Context-Management.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — Trade-off

### Question
How do freshness and authority differ when selecting context, and what happens when they conflict?

### Expected Answer
Freshness is recency; authority is trustworthiness or source standing. A recent but low-authority item may contradict an older authoritative one. Prioritize by task needs, keep provenance, and flag conflicts rather than silently preferring the newest.

### What the Interviewer Is Testing
Multi-criteria context selection.

### Common Weak Answer
“Always use the latest information.”

### Canonical Lesson
- ID: `AGT-04.02`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/02-Context-Engineering-and-Execution-Context-Management.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q7 — Definition

### Question
What is agent memory, and is it a database technology?

### Expected Answer
Memory is retained information intended for future use—a conceptual responsibility, not a storage technology. Retention should be intentional and policy-driven, with scope, provenance, and lifecycle metadata. Many storage choices can implement it.

### What the Interviewer Is Testing
Responsibility over technology.

### Common Weak Answer
“Memory is a vector store.”

### Canonical Lesson
- ID: `AGT-04.03`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/03-Agent-Memory-Retention-Retrieval-and-Lifecycle.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q8 — Why

### Question
Why is recall not enough to put a memory into context?

### Expected Answer
A recalled memory may be stale, out of scope, conflicting, or wrong. Applicability (does it fit this task?) and validity (is it still true?) are separate checks. Recalled memory is candidate context, not automatically final context.

### What the Interviewer Is Testing
Recall vs applicability.

### Common Weak Answer
“If it was retrieved, it’s relevant.”

### Canonical Lesson
- ID: `AGT-04.03`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/03-Agent-Memory-Retention-Retrieval-and-Lifecycle.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q9 — Debugging

### Question
An agent applies a user preference that changed months ago. Where do you investigate?

### Expected Answer
Check retention (was the original recorded with provenance and timestamp?), update/correction paths (was the change captured?), conflict handling between old and new, expiry policy, and applicability checks at recall. The fix is lifecycle management, not only a better prompt.

### What the Interviewer Is Testing
Memory lifecycle diagnosis.

### Common Weak Answer
“Tell the model to ignore old data.”

### Canonical Lesson
- ID: `AGT-04.03`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/03-Agent-Memory-Retention-Retrieval-and-Lifecycle.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q10 — Trade-off

### Question
Is more memory better? How do you decide what to retain?

### Expected Answer
No. Excess memory raises staleness, conflict, privacy, and noise risk. Retain what has plausible future value under explicit policy and scope; discard or expire the rest. Expiration (becomes invalid) and deletion (removed) are distinct lifecycle operations.

### What the Interviewer Is Testing
Retention policy judgment.

### Common Weak Answer
“Store everything; storage is cheap.”

### Canonical Lesson
- ID: `AGT-04.03`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/03-Agent-Memory-Retention-Retrieval-and-Lifecycle.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q11 — Scenario

### Question
A long-running task loses a key user constraint after context is compacted. How do you prevent recurrence?

### Expected Answer
Treat the constraint as state or high-priority context rather than something recoverable only from history. Define what compaction must preserve, track provenance, and make context reconstructable from authoritative state/memory when the active set changes. Evaluate selection against the current objective.

### What the Interviewer Is Testing
Loss-aware compaction design.

### Common Weak Answer
“Use a bigger context window.”

### Canonical Lesson
- ID: `AGT-04.02`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/02-Context-Engineering-and-Execution-Context-Management.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q12 — Misconception

### Question
Is workflow checkpoint state the same as agent memory?

### Expected Answer
No. Execution state tracks where the task is; memory holds information retained for future use. Durable persistence of workflow progress is AGT-06; memory lifecycle is AGT-04. Persisting something does not make it memory.

### What the Interviewer Is Testing
State vs memory vs durability.

### Common Weak Answer
“Anything persisted is memory.”

### Canonical Lesson
- ID: `AGT-04.01` / `AGT-04.03`
- Path: `docs/05-AGT/AGT-04-State-Context-and-Memory/01-Agent-State-Context-and-Lifecycle.md`

### Difficulty
`mid`

### Tags
- type: `misconception`
- origin: `new-ir`
