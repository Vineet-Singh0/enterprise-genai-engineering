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
State is what is currently true about execution—task identity, step, status, pending work. Context is the information selected for the current step’s decision. Memory is information deliberately retained for potential future use across steps or sessions. They interact—memory can supply context, and state informs context assembly—but they have different purposes and lifecycles. The misconception is treating them as “the conversation history.” Decision cue: when debugging wrong behavior, ask whether the run’s condition was wrong (state), the decision lacked the right inputs (context), or retained facts were stale/incorrect (memory)—then fix the owning lifecycle.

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
The lifecycle is: input/event → current state → context assembly → execution → state update → retention decision → retain or discard → possibly recall later as candidate context. Each handoff is a distinct decision point that can be inspected and failed independently. The mechanism prevents “append everything” from becoming the only architecture. The trade-off of skipping retention decisions is unbounded history and polluted future context. Misconception: treating the prompt as an append-only log. Decision cue: instrument each handoff so you can see what entered context, what changed in state, and what was retained—then tune policies where evidence shows loss or noise.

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
Information relevant to one step may be noise for another. Assembly selects by relevance, freshness, authority, and scope, then prioritizes and orders under a budget. Accumulation grows unbounded, buries critical constraints, and raises cost and error rates. The trade-off is that assembly requires policy and engineering, while accumulation feels simpler until quality collapses. Misconception: “more context gives better answers.” Decision cue: for each step, define what must be present, what is optional, and what must be excluded—then assemble to that contract rather than dumping history.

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
AGT-04 owns how an agent assembles and manages *execution* context across steps—what state and memory feed each decision in the agent lifecycle. LLM-06 owns context engineering and constraints for model calls generally—window limits, packing, and prompt composition techniques. They meet at the model call, but ownership differs: agent information lifecycle versus model-call packaging. Misconception: treating them as the same topic and re-teaching window tricks inside AGT-04. Decision cue: discuss what information the agent should carry between steps here; hand window and packing details to LLM-06 by reference.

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
Compaction reduces size by summarizing or condensing content, which risks loss of nuance. Truncation is mechanical cutting that can remove critical content arbitrarily when a budget is hit. Omission is a deliberate engineering decision to exclude information judged irrelevant for this step. Only omission is intentional selection; compaction and truncation are size-reduction modes that can destroy constraints. Misconception: “they all mean shrinking the prompt.” Decision cue: prefer omission by policy; if you must compact, define what must survive; treat truncation as a last resort with explicit risk acknowledgment.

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
Freshness is recency; authority is trustworthiness or source standing. A recent but low-authority item may contradict an older authoritative source. Selection should prioritize by task needs, keep provenance visible, and flag conflicts rather than silently preferring the newest. The trade-off of always-latest is speed of update versus correctness under contested facts. Misconception: “always use the latest information.” Decision cue: when freshness and authority conflict, surface both with provenance and choose per task policy—never hide the conflict inside an opaque summary.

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
Memory is retained information intended for future use—a conceptual responsibility, not a storage technology. Retention should be intentional and policy-driven, with scope, provenance, and lifecycle metadata. Many backends can implement it: databases, files, vector indexes, or caches. Trade-off: equating memory with a vector store picks a retrieval medium before defining retention policy—scope, provenance, and lifecycle should drive storage choice.
The misconception is “memory is a vector store,” which confuses retrieval medium with the retention responsibility. Decision cue: first define what to retain, for whom, for how long, and under what update rules; only then choose storage that can enforce those policies.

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
A recalled memory may be stale, out of scope, conflicting, or simply wrong for this task. Applicability (does it fit?) and validity (is it still true?) are separate checks after retrieval. Recalled memory is *candidate* context, not automatically final context. The trade-off of auto-injecting recalls is convenience versus silent error propagation. Misconception: “if it was retrieved, it’s relevant.” Decision cue: after recall, run applicability/validity filters and provenance checks before assembly; if checks fail, omit or flag rather than force the memory into the decision.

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
Investigate retention first: was the original preference recorded with provenance and timestamp? Then check update/correction paths—was the change captured?—conflict handling between old and new, expiry policy, and applicability checks at recall. The fix is lifecycle management, not only a better prompt. Trade-off: prompt instructions to “ignore old prefs” leave stale retained facts winning at recall; fix provenance, update precedence, and expiry in the lifecycle.
Misconception: “tell the model to ignore old data.” Decision cue: if timestamps show an outdated preference still winning, fix update precedence and expiry; if the new preference was never retained, fix the write path before touching selection prompts.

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
No. Excess memory raises staleness, conflict, privacy, and noise risk. Retain what has plausible future value under explicit policy and scope; discard or expire the rest. Expiration (becomes invalid) and deletion (removed) are distinct lifecycle operations. The trade-off of storing everything is cheap disks versus expensive wrong decisions.
Misconception: “storage is cheap, so keep all.” Decision cue: write retention rules that name purpose, scope, TTL, and correction path; if you cannot justify future use, do not retain.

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
Treat the constraint as state or high-priority context rather than something recoverable only from conversational history. Define what compaction must preserve, track provenance, and make context reconstructable from authoritative state or memory when the active set changes. Evaluate selection against the current objective so loss is detectable. Trade-off: a larger context window delays loss but does not make compaction-safe; non-negotiable constraints need durable state/memory with preserve-on-compact rules.
Misconception: “use a bigger context window.” Decision cue: promote non-negotiable constraints into durable state/memory with preserve-on-compact rules, then verify reconstruction after every compaction path.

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
No. Execution state tracks where the task is; memory holds information retained for future use beyond mere progress. Durable persistence of workflow progress is AGT-06; memory lifecycle—what to keep, expire, and recall—is AGT-04. Persisting something does not make it memory. Ownership: resume-the-run persistence is workflow/execution state (AGT-06); inform-future-decisions retention is memory lifecycle (AGT-04)—one blob store for both blurs both APIs.
Misconception: “anything persisted is memory.” Decision cue: ask whether the data’s purpose is resume-the-run (workflow/execution state) or inform-future-decisions (memory); design storage and APIs to match that purpose rather than one blob store for both.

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
