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
AI is the broad field of systems performing tasks associated with intelligent behavior. ML is an approach within it that learns behavior from data or experience. Deep learning is a subset of ML using deep neural networks. They are nested, not synonyms, and not all AI is learned—rules, search, and planning remain AI without being ML. Misconception: using the three terms interchangeably. Decision cue: when someone says “AI,” ask whether they mean any intelligent system, a learned model, or specifically a deep network—then scope the design and evaluation accordingly.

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
Each fits different requirements: rules for explicit policy and auditability, search for structured exploration, learned models for patterns hard to specify by hand. Newer approaches add capability but not universal superiority, and bring data, cost, and reliability concerns. Choose from requirements and evidence, not recency. Trade-off: defaulting to the newest paradigm maximizes novelty while discarding auditability, structured search, or low-data constraints that older methods still own.
Misconception: “deep learning made the older approaches obsolete.” Decision cue: match approach to constraint—if you need enforceable policy, keep rules; if you need pattern recognition from examples, consider learning—and hybridize when both are needed.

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
Symbolic encodes explicit knowledge and rules: transparent and enforceable, but brittle and costly to maintain as cases grow. Statistical learns patterns from data: flexible for fuzzy inputs, but data-dependent and not guaranteed correct or well-calibrated. Match the approach to whether the knowledge can be stated or only demonstrated. Misconception: declaring one approach better in general. Decision cue: if correctness must be proven against written policy, lean symbolic for that slice; if the signal lives in messy examples, lean statistical—and name what each side will fail at.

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
Use the learned component for interpretation and the explicit rules for mandatory conditions. A prediction is not a guarantee, so policy enforcement should not rely solely on a model’s output. This is a justified hybrid: separate responsibilities and accept the integration cost. Trade-off: putting policy only in the model is flexible and hard to audit; an enforceable symbolic gate is stricter but keeps non-negotiable rules outside prediction error.
Misconception: “prompt or train the model to follow the policy” as the only control. Decision cue: put non-negotiable policy in an enforceable symbolic layer; let the model propose interpretations that the policy layer can accept or reject.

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
Define states, actions, transitions, goal, and constraints, plus an objective when options differ in quality. Constraints define what is allowed; objectives define what is preferred among allowed options. Formulation makes the target precise so approaches can be compared fairly. Trade-off: jumping to algorithms before stating constraints vs objectives makes competing solutions incomparable—formulation is what makes a wrong answer falsifiable.
Misconception: naming an algorithm without a goal or constraints. Decision cue: write the formulation first; refuse algorithm debates until constraints and objectives are explicit enough to falsify a wrong solution.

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
Search explores possible states or solutions; reasoning derives conclusions from available information—deduction, induction, or abduction. Together, reasoning can prune or justify options while search explores them. Keep the responsibilities distinct when diagnosing a failure. Trade-off: collapsing search and reasoning into one “thinking” blob makes failures unattributable—you cannot tell whether exploration or inference broke.
Misconception: treating them as the same “thinking” step. Decision cue: if the system fails by missing alternatives, inspect search; if it fails by drawing invalid conclusions from known facts, inspect reasoning—and design interfaces so each can improve the other without merging into one opaque blob.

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
How facts, rules, and relationships are structured determines what a system can infer, how it can be updated, and how errors surface. Poor or incomplete representation limits reasoning no matter how good the algorithm is. The trade-off of a richer representation is expressiveness versus maintenance and consistency cost. Misconception: “it is just how we store data.” Decision cue: choose a representation by asking what inferences and updates you must support; if the structure cannot express a needed relation, no search algorithm will invent it.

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
The formulation or represented information may be wrong: a correct algorithm can solve the wrong problem. Re-examine goals, constraints, objective, and requirements with users before tuning methods. The failure mode of skipping that check is optimizing a system that users never wanted. Trade-off: jumping to a stronger model can raise scores on the wrong objective while leaving the unmet user need untouched.
Misconception: swapping to a more advanced model first. Decision cue: validate that the stated problem matches user success criteria; only after formulation is corrected should you revisit algorithms or model capacity.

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
Likely several: search/retrieval to find items, ranking to order them, perhaps classification of intent, and possibly generation for explanations. Naming each clarifies its inputs, outputs, and failure consequences so approach and evaluation are chosen per component. Trade-off: treating the product as one opaque model hides which stage failed; decompose into retrieval, ranking, classification, or generation with per-stage metrics.
Misconception: calling the whole thing “one AI model.” Decision cue: decompose the product into problem types with separate success metrics; do not let a single end-to-end score hide which stage failed.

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
Evaluation findings feed back into requirements, data, and approach; deployment does not guarantee continued suitability as data and context drift. The system includes data, interfaces, safeguards, and workflows, so outcomes depend on all of them, not just the model. Trade-off: treating deploy as done freezes a snapshot while data and context drift; the system includes data, interfaces, safeguards, and workflows—not only the model artifact.
Misconception: “train, deploy, done.” Decision cue: plan for monitoring and iteration loops at design time, and evaluate the full system—not only offline model scores—before calling readiness.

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
Define the requirement and failure cost, try the simplest adequate option (rules or deterministic logic), and add AI only when it delivers value that justifies cost, uncertainty, and operational burden. High-risk decisions demand stronger safeguards and validation. Trade-off: AI can buy flexibility when rules fail, but it imports evaluation, failure-mode, and ops cost that a deterministic baseline may not need.
Misconception: “we should use the latest model.” Decision cue: write a non-AI baseline first; adopt AI only when measured lift clears the cost and risk bar for the failure modes you care about.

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
Capabilities are task-dependent and can fail under unfamiliar conditions. Ask about representative inputs, failure consequences, evaluation on the full task, and controls around the model. A demo shows possibility, not reliability—especially when the demo set is curated. Trade-off: demo cherry-picking maximizes stakeholder excitement while systematically underestimating failure rate on representative inputs.
Misconception: “it worked well, so ship it.” Decision cue: require a defined evaluation set, failure analysis, and operational controls before converting demo enthusiasm into a readiness claim.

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
Recognize the question belongs elsewhere: generalization and evaluation to AIF-03, neural-network training to AIF-04, attention to AIF-07. AIF-02 provides the framing—problem type, approach choice, lifecycle—and refers to the specialist pillar for depth. Ownership: AIF-02 frames problem type and approach choice; overfitting/eval → AIF-03, training mechanics → AIF-04, attention → AIF-07—mixing them produces shallow, un-ownable answers.
Misconception: giving shallow, mixed explanations of every topic. Decision cue: answer with the correct chapter handoff; stay in AIF-02 for formulation and approach selection, not for deep training or architecture mechanics.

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
