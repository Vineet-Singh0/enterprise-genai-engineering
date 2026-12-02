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
Context engineering decides which information the model receives for a given inference step, how it’s organized, and how it fits constraints. Complete model input may include instructions, user content, history, retrieved evidence, tool results, and structured fields—not only one prompt field—depending on the interface. Trade-off: oversimplifying Scope of context vs casual “prompting.” hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Context engineering means writing better prompts. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Irrelevant, conflicting, stale, or redundant information can waste budget, bury critical facts, and create contradictions. Quality of selection beats volume. Token cost and truncation risk also rise with indiscriminate stuffing. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Bigger context windows remove the need to select. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion. Prefer reversible evidence over labels when defending Anti-stuffing judgment.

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
Relevance to the task, authority/trustworthiness, freshness, completeness of needed evidence, and fit within budget/constraints. Also resolve conflicts deliberately rather than dumping opposing instructions together. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Include anything that might help. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion. Prefer reversible evidence over labels when defending Selection rubric. Reference neighboring chapters only; do not absorb their implementation depth.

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
Prioritize non-negotiable task instructions and the current user need; then highest-value evidence; compress or drop low-value history. Allocation is task-specific—measure token use and protect constraints that define success. Don’t spend the budget on duplicates. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Always keep full chat history first. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Ordering can matter, but treat position sensitivity as a hypothesis to test for your model/task—not a universal law. Run controlled order swaps with fixed content and evaluate task outcomes. Don’t rearrange blindly without evidence. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Memorizing a blog claim as curriculum fact for every model. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Check whether the policy still appears in selected history, whether summarization dropped it, whether newer instructions conflict, and whether truncation removed it. Preserve decisions/constraints/evidence explicitly in compact state rather than hoping raw logs survive. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Only swapping the base model. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Compression/fidelity failure: transformation discarded critical qualifiers. Context reduction must protect constraints, numbers, negations, and source-critical facts—or keep them verbatim outside the summary. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Summaries are always lossless enough. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion. Prefer reversible evidence over labels when defending Fidelity under compression. Reference neighboring chapters only; do not absorb their implementation depth.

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
Context: required info absent, truncated, contradictory, or poorly selected/ordered in the input. Generation: inputs contain the constraint but decoding/stopping/structure handling breaks output. Retrieval: evidence never retrieved or wrong candidates before context assembly (RET owns pipeline). Inspect the actual assembled input first. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: Blaming “the LLM” with no input inspection. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
LLM-06 decides whether/how retrieved text is selected, ordered, budgeted, and preserved in the model input. RET owns retrieval pipelines, indexing, ranking, and retrieval evaluation. Don’t redesign ANN indexes inside a context-engineering answer. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Explaining hybrid fusion as context engineering. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
LLM-06 focuses on what enters a given model input under token/interface constraints (history selection, compression, continuity of decisions). AGT-04 owns broader agent state/memory architecture. Overlap in “what to remember” is a reference relationship—not ownership transfer. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Equating chat history trimming with a full agent memory system. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Learned knowledge is in parameters; supplied information is in this step’s input. Operational fixes differ: missing facts may need context/retrieval, not fine-tuning; wrong behavior from conflicting instructions is a context conflict. Don’t “train” to fix an omitted policy paragraph. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Assuming every knowledge gap requires fine-tuning. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Same task and success criteria; deliberate single-variable changes; record token usage, whether critical facts survived, model/interface details, observations, and limitations. Goal is decision quality for this task—not a universal “best context” claim. Trade-off: oversimplifying Experimental comparison hygiene (LLM-06.08) hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Changing retrieval, prompt, and model together then picking a favorite. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
Models also fail from generation config, capability limits, evaluation mismatch, tool errors, or retrieval misses. Over-attributing to context creates wrong fixes (endless prompt stuffing). Form competing hypotheses and test with the assembled input and other owners’ evidence. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “If the model is wrong, the prompt was wrong. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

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
