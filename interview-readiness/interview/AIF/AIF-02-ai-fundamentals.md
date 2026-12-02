---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AIF-02.01
  - AIF-02.02
  - AIF-02.03
  - AIF-02.04
  - AIF-02.README
concepts_tested:
  - AI, machine learning, and deep learning relationships
  - Symbolic versus statistical approaches
  - Problem formulation, search, reasoning, and knowledge representation
  - AI problem types and system lifecycle
---

# Interview Set — AI Fundamentals (AIF-02)

> **Mode:** test · Canonical teaching remains in AIF-02  
> ML methodology (AIF-03), neural networks (AIF-04), transformers (AIF-07), and agent/production engineering are referenced only.

## Source Note

- **Reasoning questions** authored for interview readiness from lesson concepts.
- Emphasizes approach selection, formulation, and system-level thinking rather than algorithm detail.

---

## Q1 — Definition

### Question
How do AI, machine learning, and deep learning relate?

### Expected Answer
AI is the broad field of systems performing tasks associated with intelligent behavior. ML is an approach within it that learns behavior from data or experience. Deep learning is a subset of ML using deep neural networks. They are nested, not synonyms, and not all AI is learned.

### What the Interviewer Is Testing
Clear conceptual hierarchy.

### Common Weak Answer
Using the three terms interchangeably.

### Canonical Lesson
- ID: `AIF-02.01`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/01-AI-Concepts-and-Evolution.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `new-ir`

---

## Q2 — Why

### Question
Why do rules, search, statistical learning, and deep learning still coexist instead of the newest replacing the rest?

### Expected Answer
Each fits different requirements: rules for explicit policy and auditability, search for structured exploration, learned models for patterns hard to specify. Newer approaches add capability but not universal superiority, and bring data, cost, and reliability concerns. Choose from requirements and evidence.

### What the Interviewer Is Testing
Judgment over hype.

### Common Weak Answer
“Deep learning made the older approaches obsolete.”

### Canonical Lesson
- ID: `AIF-02.01`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/01-AI-Concepts-and-Evolution.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q3 — Comparison

### Question
Compare symbolic and statistical AI for a concrete problem and say what each fails at.

### Expected Answer
Symbolic encodes explicit knowledge and rules: transparent and enforceable, but brittle and costly to maintain as cases grow. Statistical learns patterns from data: flexible for fuzzy inputs, but data-dependent and not guaranteed correct or well-calibrated. Match the approach to whether the knowledge can be stated or only demonstrated.

### What the Interviewer Is Testing
Trade-off reasoning.

### Common Weak Answer
Declaring one approach better in general.

### Canonical Lesson
- ID: `AIF-02.02`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/02-Symbolic-and-Statistical-AI.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `new-ir`

---

## Q4 — Scenario

### Question
A support assistant must never grant refunds outside policy, but uses a learned model to interpret requests. How do you design responsibility?

### Expected Answer
Use the learned component for interpretation and the explicit rules for mandatory conditions. A prediction is not a guarantee, so policy enforcement should not rely solely on a model's output. This is a justified hybrid: separate responsibilities, accept the integration cost.

### What the Interviewer Is Testing
Hybrid design with enforced constraints.

### Common Weak Answer
“Prompt or train the model to follow the policy.”

### Canonical Lesson
- ID: `AIF-02.02`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/02-Symbolic-and-Statistical-AI.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q5 — How

### Question
How do you formulate a problem before choosing a solution, and how do constraints differ from objectives?

### Expected Answer
Define states, actions, transitions, goal, and constraints, plus an objective when options differ in quality. Constraints define what is allowed; objectives define what is preferred. Formulation makes the target precise so approaches can be compared fairly.

### What the Interviewer Is Testing
Formulation discipline.

### Common Weak Answer
Naming an algorithm without a goal or constraints.

### Canonical Lesson
- ID: `AIF-02.03`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/03-Search-Reasoning-and-Knowledge-Representation.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `new-ir`

---

## Q6 — Comparison

### Question
What separates search from reasoning, and how can they work together?

### Expected Answer
Search explores possible states or solutions; reasoning derives conclusions from available information (deduction, induction, abduction). Together, reasoning can prune or justify options while search explores them. Keep the responsibilities distinct when diagnosing a failure.

### What the Interviewer Is Testing
Conceptual separation.

### Common Weak Answer
Treating them as the same “thinking” step.

### Canonical Lesson
- ID: `AIF-02.03`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/03-Search-Reasoning-and-Knowledge-Representation.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `new-ir`

---

## Q7 — Why

### Question
Why is knowledge representation an engineering decision rather than a storage detail?

### Expected Answer
How facts, rules, and relationships are structured determines what a system can infer, how it can be updated, and how errors surface. Poor or incomplete representation limits reasoning no matter how good the algorithm is.

### What the Interviewer Is Testing
System-level thinking about information structure.

### Common Weak Answer
“It is just how we store data.”

### Canonical Lesson
- ID: `AIF-02.03`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/03-Search-Reasoning-and-Knowledge-Representation.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q8 — Failure Analysis

### Question
A system correctly solves its stated problem but users are unhappy. What do you suspect first?

### Expected Answer
The formulation or represented information may be wrong: a correct algorithm can solve the wrong problem. Re-examine goals, constraints, objective, and requirements with users before tuning methods.

### What the Interviewer Is Testing
Algorithmic correctness versus problem correctness.

### Common Weak Answer
Swapping to a more advanced model.

### Canonical Lesson
- ID: `AIF-02.03`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/03-Search-Reasoning-and-Knowledge-Representation.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q9 — Scenario

### Question
A product shows recommendations from a catalog based on a question. Which problem types are involved, and why does naming them matter?

### Expected Answer
Likely several: search/retrieval to find items, ranking to order them, perhaps classification of intent, and possibly generation for explanations. Naming each clarifies its inputs, outputs, and failure consequences so approach and evaluation are chosen per component.

### What the Interviewer Is Testing
Problem classification and decomposition.

### Common Weak Answer
Calling the whole thing “one AI model.”

### Canonical Lesson
- ID: `AIF-02.04`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/04-AI-Problem-Types-and-System-Lifecycle.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q10 — Why

### Question
Why is the AI lifecycle iterative, and why is a model not the whole system?

### Expected Answer
Evaluation findings feed back into requirements, data, and approach; deployment does not guarantee continued suitability. The system includes data, interfaces, safeguards, and workflows, so outcomes depend on all of them, not just the model.

### What the Interviewer Is Testing
Lifecycle and systems perspective.

### Common Weak Answer
“Train, deploy, done.”

### Canonical Lesson
- ID: `AIF-02.04`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/04-AI-Problem-Types-and-System-Lifecycle.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q11 — Engineering Judgment

### Question
How do you decide whether a problem needs AI at all?

### Expected Answer
Define the requirement and failure cost, try the simplest adequate option (rules or deterministic logic), and add AI only when it delivers value that justifies cost, uncertainty, and operational burden. High-risk decisions demand stronger safeguards and validation.

### What the Interviewer Is Testing
Restraint and justification.

### Common Weak Answer
“We should use the latest model.”

### Canonical Lesson
- ID: `AIF-02.04`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/04-AI-Problem-Types-and-System-Lifecycle.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `new-ir`

---

## Q12 — Failure Analysis

### Question
A demo impressed stakeholders. What do you challenge before treating it as evidence the system is ready?

### Expected Answer
Capabilities are task-dependent and can fail under unfamiliar conditions. Ask about representative inputs, failure consequences, evaluation on the full task, and controls around the model. A demo shows possibility, not reliability.

### What the Interviewer Is Testing
Evidence discipline.

### Common Weak Answer
“It worked well, so ship it.”

### Canonical Lesson
- ID: `AIF-02.01`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/01-AI-Concepts-and-Evolution.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q13 — Architecture / Boundary

### Question
In an AIF-02 discussion, someone asks how to prevent overfitting or how attention works. How do you handle it?

### Expected Answer
Recognize the question belongs elsewhere: generalization and evaluation to AIF-03, neural-network training to AIF-04, attention to AIF-07. AIF-02 provides the framing—problem type, approach choice, lifecycle—and refers to the specialist pillar for depth.

### What the Interviewer Is Testing
Scope recognition.

### Common Weak Answer
Giving shallow, mixed explanations of every topic.

### Canonical Lesson
- ID: `AIF-02.README`
- Path: `docs/02-AIF/AIF-02-AI-Fundamentals/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`
