---
artifact_type: interview-question-set
mode: test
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
concepts_tested:
  - Context fundamentals and model input
  - Composition selection and token budgets
  - Ordering long conversation and compression
  - Context constraints and failure modes
---

# Interview Set — Context Engineering and Context Constraints (LLM-06)

> **Mode:** test · Canonical teaching remains in LLM-06  
> Generation loops (LLM-05), retrieval systems (RET), agent memory (AGT) referenced only.

## Source Note

- Adapted/deepened from LLM-06 Knowledge Check themes.
- Focus on selection, budgets, fidelity, and failure attribution.

---

## Q1 — Definition

### Question
What is context engineering, and how does “complete model input” differ from a single prompt string?

### Expected Answer
Context engineering decides which information the model receives for a given inference step, how it is organized, and how it fits interface and token constraints. Mechanism: complete model input can include instructions, user content, history, retrieved evidence, tool results, and structured fields—not only one “prompt” string—depending on the API/chat template. Trade-off/boundary: “writing better prompts” is a subset; selection, ordering, and budgeting are first-class. Misconception: “Context engineering means writing better prompts.” Decision: define the full assembled input for the call, then engineer its contents under explicit constraints.

### What the Interviewer Is Testing
Scope of context vs casual “prompting.”

### Common Weak Answer
“Context engineering means writing better prompts.”

### Canonical Lesson
- ID: `LLM-06.01`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/01-Context-Fundamentals-and-Model-Input.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why doesn’t “more context” automatically improve results?

### Expected Answer
Irrelevant, conflicting, stale, or redundant information can waste budget, bury critical facts, and create contradictions the model must resolve. Mechanism: selection quality beats volume—indiscriminate stuffing raises token cost and truncation risk without guaranteeing better use of what matters. Trade-off/boundary: larger context windows raise capacity; they do not remove the need to choose and organize. Misconception: “Bigger context windows remove the need to select.” Decision: include only information that earns its tokens against the task criteria, and measure whether critical facts remain usable.

### What the Interviewer Is Testing
Anti-stuffing judgment.

### Common Weak Answer
“Bigger context windows remove the need to select.”

### Canonical Lesson
- ID: `LLM-06.02`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/02-Context-Composition-and-Information-Selection.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
What criteria should guide including vs excluding a piece of information from context?

### Expected Answer
Include information based on task relevance, authority/trustworthiness, freshness, completeness of needed evidence, and fit within budget and hard constraints. Mechanism: when sources conflict, resolve deliberately—do not dump opposing instructions together and hope the model arbitrates correctly. Trade-off/boundary: “might help” is too weak a bar when tokens are scarce and contradictions are costly. Misconception: “Include anything that might help.” Decision: apply an explicit include/exclude rubric and keep a compact record of why critical items were kept.

### What the Interviewer Is Testing
Selection rubric.

### Common Weak Answer
“Include anything that might help.”

### Canonical Lesson
- ID: `LLM-06.02`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/02-Context-Composition-and-Information-Selection.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
How do you allocate a tight token budget across instructions, user input, history, and evidence?

### Expected Answer
Prioritize non-negotiable task instructions and the current user need, then highest-value evidence; compress or drop low-value history before cutting requirements. Mechanism: measure actual token use, protect constraints that define success, and avoid spending budget on duplicates. Trade-off/boundary: allocation is task-specific—full chat history is rarely the highest-value spend under pressure. Misconception: “Always keep full chat history first.” Decision: write a budget policy that ranks sections by failure cost, then enforce it with measured token accounting.

### What the Interviewer Is Testing
Budget engineering.

### Common Weak Answer
“Always keep full chat history first.”

### Canonical Lesson
- ID: `LLM-06.03`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/03-Context-Windows-and-Token-Budgeting.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Engineering Judgment

### Question
A teammate asserts that important facts must always be placed at the beginning because of “lost in the middle.” How do you respond as an LLM-06 engineer?

### Expected Answer
Ordering can affect utilization, but “lost in the middle” is a hypothesis to test for your model and task—not a universal law. Mechanism: run controlled order swaps with fixed content and evaluate task outcomes before committing to a positional policy. Trade-off/boundary: rearranging blindly can trade one failure mode for another and should not be elevated to curriculum fact from a blog claim. Misconception: memorizing a blog claim as true for every model. Decision: treat position effects as empirical; adopt an ordering rule only after measured benefit on your workload.

### What the Interviewer Is Testing
Evidence over lore.

### Common Weak Answer
Memorizing a blog claim as curriculum fact for every model.

### Canonical Lesson
- ID: `LLM-06.04`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/04-Context-Ordering-and-Information-Utilization.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q6 — Scenario

### Question
A multi-turn support bot starts violating an earlier policy decision after many turns. What context-state issues do you investigate?

### Expected Answer
Check whether the policy still appears in the selected history, whether summarization dropped it, whether newer instructions conflict, and whether truncation removed it. Mechanism: long conversations lose constraints unless decisions are preserved explicitly in compact state rather than hoped-for survival of raw logs. Trade-off/boundary: swapping the base model does not fix missing or overwritten context state. Misconception: only swapping the base model. Decision: persist critical decisions/constraints as first-class context objects and verify they remain in the assembled input each turn.

### What the Interviewer Is Testing
Long-conversation state management.

### Common Weak Answer
Only swapping the base model.

### Canonical Lesson
- ID: `LLM-06.05`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/05-Long-Conversation-and-Context-State-Management.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q7 — Failure Analysis

### Question
You summarize history to fit the window and the model misses a numeric limit and a negation (“must not”). What failed?

### Expected Answer
This is a compression/fidelity failure: the transform discarded critical qualifiers such as numeric limits and negations (“must not”). Mechanism: reduction must protect source-critical facts—keep them verbatim outside the summary or in structured fields—because fluent summaries can silently omit constraints while sounding complete. Trade-off/boundary: summaries are lossy by design; “fits the window” is not success if requirements disappear. Misconception: “Summaries are always lossless enough.” Decision: define a protected-fact checklist for compression and verify those items survive in the assembled input before shipping the reduced context.

### What the Interviewer Is Testing
Fidelity under compression.

### Common Weak Answer
“Summaries are always lossless enough.”

### Canonical Lesson
- ID: `LLM-06.06`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/06-Context-Compression-and-Information-Fidelity.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q8 — Debugging

### Question
How do you distinguish a context failure from a generation-config failure (LLM-05) or a retrieval failure (RET)?

### Expected Answer
Context failure: required information is absent, truncated, contradictory, or poorly selected/ordered in the assembled input. Generation failure: the constraint is present but decoding/stopping/structure handling breaks the output. Retrieval failure: wrong or missing candidates before context assembly (RET owns that pipeline). Mechanism: inspect the actual assembled input first to separate these owners. Trade-off/boundary: blaming “the LLM” without input inspection collapses distinct fixes. Misconception: blaming the model with no input inspection. Decision: dump the assembled input, then route to LLM-06, LLM-05, or RET based on what is missing vs mishandled.

### What the Interviewer Is Testing
Cross-domain attribution.

### Common Weak Answer
Blaming “the LLM” with no input inspection.

### Canonical Lesson
- ID: `LLM-06.07`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/07-Context-Constraints-and-Failure-Modes.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q9 — Architecture / Boundary

### Question
Where does LLM-06 stop and RET begin when an answer cites “retrieved documents”?

### Expected Answer
LLM-06 decides whether and how retrieved text is selected, ordered, budgeted, and preserved inside the model input for a given call. Mechanism: RET owns retrieval pipelines, indexing, ranking, and retrieval evaluation that produce candidate evidence before that assembly step. Trade-off/boundary: do not redesign ANN indexes, chunking schemes, or hybrid fusion inside a context-engineering answer—those are retrieval-system concerns. Misconception: explaining hybrid fusion as context engineering. Decision: take retrieved snippets as inputs to selection/budgeting here; send retrieval-quality and index-design questions to RET.

### What the Interviewer Is Testing
LLM-06 ↔ RET boundary.

### Common Weak Answer
Explaining hybrid fusion as context engineering.

### Canonical Lesson
- ID: `LLM-06.README`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/README.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q10 — Architecture / Boundary

### Question
How does conversational context management in LLM-06 differ from agent memory architecture in AGT-04?

### Expected Answer
LLM-06 focuses on what enters a given model input under token and interface constraints—history selection, compression, and continuity of decisions for that call. Mechanism: AGT-04 owns broader agent state/memory architecture across tools, episodes, and long-lived stores. Trade-off/boundary: overlap in “what to remember” is a reference relationship, not ownership transfer. Misconception: equating chat-history trimming with a full agent memory system. Decision: keep LLM-06 answers inside assembled-input management; route persistent agent memory design to AGT.

### What the Interviewer Is Testing
LLM ↔ AGT boundary.

### Common Weak Answer
Equating chat history trimming with a full agent memory system.

### Canonical Lesson
- ID: `LLM-06.05`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/05-Long-Conversation-and-Context-State-Management.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q11 — Comparison

### Question
Distinguish learned model knowledge from inference-time supplied information—why does the distinction matter operationally?

### Expected Answer
Learned knowledge lives in parameters; supplied information lives only in this step’s input. Mechanism: operational fixes differ—missing facts often need context/retrieval, while conflicting instructions are a context conflict; neither is automatically a fine-tuning problem. Trade-off/boundary: do not “train” to fix an omitted policy paragraph that should have been in the input. Misconception: assuming every knowledge gap requires fine-tuning. Decision: ask whether the needed information was in weights or should have been in context, then choose retrieval/context vs adaptation accordingly.

### What the Interviewer Is Testing
Weights vs context.

### Common Weak Answer
Assuming every knowledge gap requires fine-tuning.

### Canonical Lesson
- ID: `LLM-06.01`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/01-Context-Fundamentals-and-Model-Input.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q12 — Scenario

### Question
Two context designs disagree on a factual QA task. What does a defensible LLM-06 comparison require?

### Expected Answer
Use the same task and success criteria; change one context variable at a time; record token usage, whether critical facts survived, model/interface details, observations, and limitations. Mechanism: the goal is decision quality for this task—not a universal “best context” claim. Trade-off/boundary: changing retrieval, prompt, and model together makes winners uninterpretable. Misconception: changing retrieval, prompt, and model together then picking a favorite. Decision: run a controlled A/B of context designs with logged assemblies before declaring which composition wins.

### What the Interviewer Is Testing
Experimental comparison hygiene (LLM-06.08).

### Common Weak Answer
Changing retrieval, prompt, and model together then picking a favorite.

### Canonical Lesson
- ID: `LLM-06.08`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/08-Context-Engineering-Workflows-and-Practical-Lab.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q13 — Why

### Question
Why must context-related diagnosis avoid claiming that every model failure is a context failure?

### Expected Answer
Models also fail from generation config, capability limits, evaluation mismatch, tool errors, or retrieval misses. Mechanism: over-attributing to context produces wrong fixes such as endless prompt stuffing when the assembled input was already adequate. Trade-off/boundary: form competing hypotheses and test with the assembled input plus other owners’ evidence (LLM-05/07, RET, AGT). Misconception: “If the model is wrong, the prompt was wrong.” Decision: prove a context defect with input inspection before rewriting context; otherwise escalate to the matching owner.

### What the Interviewer Is Testing
Diagnostic humility (LLM-06 ↔ LLM-07 boundary awareness).

### Common Weak Answer
“If the model is wrong, the prompt was wrong.”

### Canonical Lesson
- ID: `LLM-06.07`
- Path: `docs/03-LLM/LLM-06-Context-Engineering-and-Context-Constraints/07-Context-Constraints-and-Failure-Modes.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`
