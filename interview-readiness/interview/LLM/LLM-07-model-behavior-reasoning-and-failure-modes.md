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
Observable behavior is what occurred at a defined interface, judged against a clear requirement. Mechanism: interpretation asks what the evidence supports; attribution asks which factors caused it—jumping straight to a cause skips that chain and often invents internal cognition the output cannot establish. Trade-off/boundary: slogans like “the model got confused” are interpretations posing as diagnoses. Misconception: “The model got confused,” offered as the diagnosis. Decision: record the observed output and requirement first, then separate supported interpretation from causal claims that need further evidence.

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
These are different properties: factual correctness = truth of claims; reasoning quality = validity of links from inputs/constraints to conclusions; instruction compliance = meeting stated requirements; calibration = whether confidence matches correctness across cases; consistency = stability under defined conditions. Mechanism: success on one does not imply the others, and a single correct example proves none. Trade-off/boundary: “accuracy” as a catch-all hides which property failed. Misconception: “Accuracy covers all of it.” Decision: name the property under test before choosing checks, metrics, or mitigations.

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
Locally plausible steps can still yield a wrong final answer when assumptions are hidden or inferences are invalid. Mechanism: length and confidence are not quality measures, and a user-facing explanation is not necessarily a faithful record of internal computation. Trade-off/boundary: verify the solution against the original requirements using external computation or authoritative evidence where appropriate—do not trust “shown work” alone. Misconception: “If it shows its work, the work is right.” Decision: check the final claim against independent verification, then inspect which step introduced the break if needed.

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
Model-generated self-checking is not automatically independent verification—it can share the same blind spots and failure modes. Mechanism: it can be a cheap extra signal, but high-consequence tasks need verification that targets the actual risk (computation, authoritative sources, schema/business validators). Trade-off/boundary: match verification strength to failure consequences; self-check alone is insufficient for critical gates. Misconception: “Yes, ask it to double-check and it’s verified.” Decision: allow self-check as a soft signal only; require independent checks when false acceptance is costly.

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
Do not assume a single label: factual correctness, evidential support, grounding, and attribution are distinct. Mechanism: a citation supports grounding only when the cited source actually supports the claim; RAG improves access to information but does not guarantee correct use. Trade-off/boundary: inspect the supplied evidence, claim, and source scope/freshness; retrieval-quality specifics belong to RET. Misconception: “It has a citation, so it’s grounded.” Decision: open the cited span, compare claim to evidence, then attribute to generation misuse, missing evidence, or retrieval miss based on what you find.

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
Treat uncertainty, clarification, retrieval, and abstention as valid outcomes rather than forcing an answer when evidence is thin or conflicting. Mechanism: weigh source authority, freshness, version, and scope, and preserve an explicit claim–evidence link so unsupported claims are not presented as settled facts. Trade-off/boundary: verification must match what the available evidence can actually establish—guessing the “most likely” answer can manufacture false confidence. Misconception: “Always give the most likely answer.” Decision: prefer ask/retrieve/abstain policies for weak or conflicting evidence, especially for high-stakes enterprise claims where a wrong answer is worse than no answer.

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
Instruction compliance, structural validity, and factual/business correctness are distinct layers of acceptance. Mechanism: schema checks catch syntax and shape but not rule violations inside otherwise valid fields—so validators must also enforce hard business constraints, ideally independently of the model that produced the JSON. Trade-off/boundary: structured-output mechanics belong to LLM-05; judging whether the filled fields meet the stated contract is LLM-07. Misconception: “Valid JSON means it followed the instructions.” Decision: keep schema validation and business-rule validation as separate gates, and fail closed when a required business rule is violated even if the object parses.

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
Attempted actions, completed actions, and verified outcomes must be reported as distinct states to the user and to logs. Mechanism: a generated claim or tool-call request is model output—not execution or authorization—so application controls must confirm side effects before any user-facing success language. Trade-off/boundary: tool execution detail belongs to AGT; LLM-07 owns the behavioral reporting failure of stating completion without proof. Misconception: “Prompt it to be more careful about saying it’s done.” Decision: gate completion claims on verified system state (receipts, status APIs), not on fluent model assertions alone.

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
Consistency compares outputs at a task-appropriate level (exact text, meaning, or final decision) under specified conditions; repeatability measures agreement and does not establish correctness. Calibration relates expressed confidence to correctness across groups of cases. Correctness needs its own check against ground truth or requirements. Mechanism: variation can come from generation, prompts, context, config, tools, or app state. Trade-off/boundary: agreement ≠ truth. Misconception: “Run it 5 times; if it agrees, it’s right.” Decision: measure each property with the right test and never treat repeatability as a correctness substitute.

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
Reconstruct the actual execution path: assembled context, retrieval, tool results, model output, validation, and post-processing, plus model/version and generation config. Mechanism: form competing hypotheses and test them—the component where failure is visible may not be where it was introduced. Trade-off/boundary: a successful replay supports a hypothesis but does not prove the original cause; claim only what evidence supports. Misconception: “Rewrite the system prompt and see if it improves.” Decision: freeze a reproducible case packet and attribute before changing prompts, models, or retrieval.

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
Mitigation should follow diagnosis and address the diagnosed mechanism; prefer the narrowest adequate intervention. Mechanism: compare against a documented baseline on the target failure and neighboring cases, run targeted regression checks for compensating failures, and remember that valid structure or lower variability still does not prove correctness. Trade-off/boundary: state what was verified and what remains uncertain. Misconception: “It passes now, ship it.” Decision: require baseline-vs-fix evidence plus regression coverage before calling the fix production-ready.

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
LLM-07 covers characterizing and investigating observed behavior: reproduce a failure, classify symptoms, attribute causes, mitigate, and compare to a documented baseline. Mechanism: LLM-08 owns formal evaluation methodology—datasets, metrics, benchmarks, and statistical interpretation across suites of cases. Trade-off/boundary: LLM-07 builds diagnostic habit for individual incidents; it is not an evaluation platform, regression harness, or leaderboard workflow. Misconception: “Both are just testing the model.” Decision: use LLM-07 for case-level diagnosis and hand off to LLM-08 when you need systematic, reproducible evaluation evidence for a release or comparison decision.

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
