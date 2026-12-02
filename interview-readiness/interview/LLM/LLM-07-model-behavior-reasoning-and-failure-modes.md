---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - LLM-07.01
  - LLM-07.02
  - LLM-07.03
  - LLM-07.04
  - LLM-07.05
  - LLM-07.06
  - LLM-07.07
  - LLM-07.README
concepts_tested:
  - Observable behavior vs attribution
  - Reasoning limits and verification
  - Hallucination, grounding, factuality
  - Instruction compliance, consistency, calibration
  - Failure attribution and mitigation
---

# Interview Set — Model Behavior, Reasoning, and Failure Modes (LLM-07)

> **Mode:** test · Canonical teaching remains in LLM-07  
> Evaluation method (LLM-08), generation (LLM-05), context (LLM-06), retrieval (RET), agents (AGT) referenced only.

## Source Note

- Curriculum-driven reasoning questions spanning LLM-07.01–07.
- Emphasizes evidence-proportional diagnosis over taxonomy recitation.

---

## Q1 — Definition

### Question
What does “observable behavior” mean, and why separate observation, interpretation, and attribution?

### Expected Answer
Observable behavior is what occurred at a defined interface, judged against a clear requirement. Interpretation asks what the evidence supports; attribution asks which factors caused it. Jumping to a plausible cause skips evidence and assumes internal cognition the output cannot establish. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “The model got confused, offered as the diagnosis. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Epistemic discipline.

### Common Weak Answer
“The model got confused,” offered as the diagnosis.

### Canonical Lesson
- ID: `LLM-07.01`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/01-Model-Behavior-Fundamentals.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Comparison

### Question
Distinguish factual correctness, reasoning quality, instruction compliance, calibration, and consistency.

### Expected Answer
They answer different questions: truth of claims; validity of links from inputs and constraints to conclusions; satisfaction of task requirements; match between confidence and correctness across cases; stability under defined conditions. Success on one does not imply the others, and a single correct example proves none. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Accuracy covers all of it. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Multi-property thinking.

### Common Weak Answer
“Accuracy covers all of it.”

### Canonical Lesson
- ID: `LLM-07.01`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/01-Model-Behavior-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q3 — Why

### Question
Why can a long, step-by-step explanation still be wrong, and what should you verify?

### Expected Answer
Locally correct steps can still yield a wrong final answer; hidden assumptions and invalid inferences are distinct failures; length and confidence are not quality measures; a user-facing explanation is not necessarily a faithful record of internal computation. Verify the solution against the original requirements, using external computation or authoritative evidence where appropriate. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “If it shows its work, the work is right. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Reasoning-limit awareness.

### Common Weak Answer
“If it shows its work, the work is right.”

### Canonical Lesson
- ID: `LLM-07.02`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/02-Reasoning-Capabilities-and-Limitations.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
Can you use the model to verify its own answer? When is that acceptable?

### Expected Answer
Model-generated self-checking is not automatically independent verification—it may share the same blind spots. It can be a cheap extra signal, but choose verification that directly targets the task’s failure risks (e.g., computation, authoritative sources, validators) in proportion to consequences. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Yes, ask it to double-check and it’s verified. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Verification independence.

### Common Weak Answer
“Yes, ask it to double-check and it’s verified.”

### Canonical Lesson
- ID: `LLM-07.02`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/02-Reasoning-Capabilities-and-Limitations.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `new-ir`

---

## Q5 — Failure Analysis

### Question
A RAG assistant cites a document but the claim isn’t in it. Is this hallucination, a grounding failure, or a retrieval failure?

### Expected Answer
Do not assume. Factual correctness, evidential support, grounding, and attribution are distinct; citations support traceability only when the source supports the claim. RAG improves access to information but doesn’t guarantee correct use. Inspect the actual evidence supplied, the claim, and source scope/freshness to attribute; retrieval quality specifics belong to RET. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “It has a citation, so it’s grounded. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Grounding vs citation vs retrieval.

### Common Weak Answer
“It has a citation, so it’s grounded.”

### Canonical Lesson
- ID: `LLM-07.03`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/03-Factuality-Hallucination-and-Grounding.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q6 — Engineering Judgment

### Question
When evidence is insufficient or conflicting, what should an enterprise assistant do?

### Expected Answer
Treat uncertainty, clarification, retrieval, and abstention as valid outcomes rather than forcing an answer. Consider source authority, freshness, version, and scope; preserve the claim–evidence link. Match verification to the properties it can actually establish. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Always give the most likely answer. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Handling insufficient evidence.

### Common Weak Answer
“Always give the most likely answer.”

### Canonical Lesson
- ID: `LLM-07.03`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/03-Factuality-Hallucination-and-Grounding.md`

### Difficulty
`mid`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q7 — Scenario

### Question
The model returns schema-valid JSON, but a field violates a stated business rule. What does this show about validation?

### Expected Answer
Instruction compliance, output validity, and factual correctness are distinct; syntax and schema checks are necessary but insufficient. Distinguish hard constraints from preferences and validate the properties that matter, ideally independently of the model. (Structured-output mechanics belong to LLM-05.) Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Valid JSON means it followed the instructions. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Contract compliance vs syntax.

### Common Weak Answer
“Valid JSON means it followed the instructions.”

### Canonical Lesson
- ID: `LLM-07.04`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/04-Instruction-Following-and-Constraint-Compliance.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q8 — Failure Analysis

### Question
A tool-enabled assistant says “I’ve cancelled the order,” but nothing changed. What distinction is missing?

### Expected Answer
Attempted actions, completed actions, and verified outcomes must be reported distinctly. A generated request or claim is model output, not execution or authorization; boundaries should be enforced through application controls. Execution detail belongs to AGT. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Prompt it to be more careful about saying it’s done. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Action reporting and boundary control.

### Common Weak Answer
“Prompt it to be more careful about saying it’s done.”

### Canonical Lesson
- ID: `LLM-07.04`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/04-Instruction-Following-and-Constraint-Compliance.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q9 — Comparison

### Question
Consistency vs calibration vs correctness: how does each get tested, and what does a repeatability test not tell you?

### Expected Answer
Consistency compares outputs by the task-appropriate level (exact text, meaning, or final decision) under specified conditions; repeatability measures agreement and does not establish correctness. Calibration relates confidence to correctness across groups of cases. Correctness needs its own check. Variation can come from generation, prompts, context, configuration, tools, or application state. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Run it 5 times; if it agrees, it’s right. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Property-specific measurement.

### Common Weak Answer
“Run it 5 times; if it agrees, it’s right.”

### Canonical Lesson
- ID: `LLM-07.05`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/05-Consistency-Calibration-and-Behavioral-Variation.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q10 — Debugging

### Question
An LLM feature gives a bad answer in production. Outline attribution before touching the prompt.

### Expected Answer
Reconstruct the actual execution path: context, retrieval, tool results, model output, validation, post-processing, plus model/version and configuration. Form competing hypotheses and test them. The component where failure is visible may not be where it was introduced; error introduction, propagation, and containment can differ. A successful replay supports a hypothesis but doesn’t prove the original cause; claim only what evidence supports. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Rewrite the system prompt and see if it improves. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Evidence-based attribution.

### Common Weak Answer
“Rewrite the system prompt and see if it improves.”

### Canonical Lesson
- ID: `LLM-07.06`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/06-Observable-Failure-Patterns-and-Attribution.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q11 — Scenario

### Question
You applied a prompt fix and the failing case now passes. How do you decide it is a real mitigation?

### Expected Answer
Mitigation should follow diagnosis and address the diagnosed mechanism; the narrowest adequate intervention is preferable. Compare against a documented baseline on the target failure and neighboring cases, run targeted regression checks for compensating failures, and note that valid structure doesn’t imply correctness and lower variability doesn’t imply better correctness. State what was verified and what remains uncertain. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “It passes now, ship it. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
Mitigation verification.

### Common Weak Answer
“It passes now, ship it.”

### Canonical Lesson
- ID: `LLM-07.07`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/07-Failure-Mitigation-and-Practical-Inspection.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
Where does LLM-07 stop and LLM-08 begin?

### Expected Answer
LLM-07 covers characterizing and investigating observed behavior: reproduce a failure with a focused test, classify symptoms, attribute, mitigate, compare to a baseline. LLM-08 owns formal evaluation methodology—datasets, metrics, benchmarks, statistical interpretation. LLM-07 produces a diagnostic habit, not an evaluation platform. Trade-off: collapsing this into a slogan hides when the opposite choice is better and usually leads to the wrong next fix. Misconception: “Both are just testing the model. Decision: state the claim with its mechanism, keep ownership boundaries explicit, and name the check that would reverse the conclusion.

### What the Interviewer Is Testing
LLM-07 ↔ LLM-08 boundary.

### Common Weak Answer
“Both are just testing the model.”

### Canonical Lesson
- ID: `LLM-07.README`
- Path: `docs/03-LLM/LLM-07-Model-Behavior-Reasoning-and-Failure-Modes/README.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
