---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-11.01
  - AGT-11.02
  - AGT-11.03
  - AGT-11.README
concepts_tested:
  - Agent failure modes and recovery strategies
  - Execution and state safety
  - Excessive agency and tool boundaries
---

# Interview Set — Agent Reliability & Safety (AGT-11)

> **Mode:** test · Canonical teaching remains in AGT-11  
> Tool contracts (AGT-03), human approval (AGT-07), and runtime termination (AGT-02) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from AGT-11 lesson interview sections.
- **New IR framing** for safety-vs-tool-contract and safety-vs-approval boundaries.

---

## Q1 — Definition

### Question
Is agent failure only model failure? Give the categories of failure you consider.

### Expected Answer
No. Agents can fail through the model, tools, planning, state, context, dependencies, and execution. Treating all failure as a model problem leads to prompt changes that do not fix tool, state, or dependency issues.

### What the Interviewer Is Testing
Failure-surface breadth.

### Common Weak Answer
“It hallucinated; improve the prompt.”

### Canonical Lesson
- ID: `AGT-11.01`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/01-Agent-Failure-Modes-and-Recovery-Strategies.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Definition

### Question
Distinguish failure detection, diagnosis, and recovery.

### Expected Answer
Detection notices abnormal behavior. Diagnosis classifies and investigates with evidence. Recovery selects a response. Detection alone is insufficient; recovery decisions need evidence and classification, and recovery includes more than retry.

### What the Interviewer Is Testing
Failure-handling pipeline.

### Common Weak Answer
“Detect the error and retry.”

### Canonical Lesson
- ID: `AGT-11.01`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/01-Agent-Failure-Modes-and-Recovery-Strategies.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q3 — Scenario

### Question
A side-effecting operation times out. Should the agent retry?

### Expected Answer
Not blindly. A timeout is not proof of failure—the operation may have succeeded and the response was lost. Retry is conditional and bounded: determine outcome (status check, reconciliation), consider reversibility and risk, and retry only if justified. Idempotency-key mechanics are AGT-03.

### What the Interviewer Is Testing
Uncertainty with side effects.

### Common Weak Answer
“Retry three times.”

### Canonical Lesson
- ID: `AGT-11.01`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/01-Agent-Failure-Modes-and-Recovery-Strategies.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q4 — How

### Question
What inputs drive the choice of recovery strategy?

### Expected Answer
Failure type, evidence, side effects, reversibility, uncertainty, risk, available alternatives, and recovery budget. The result may be retry, fallback, repair, escalation, containment, or termination.

### What the Interviewer Is Testing
Structured recovery selection.

### Common Weak Answer
“Always fall back to a default response.”

### Canonical Lesson
- ID: `AGT-11.01`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/01-Agent-Failure-Modes-and-Recovery-Strategies.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q5 — Definition

### Question
Distinguish execution correctness from execution safety, and state correctness from state safety.

### Expected Answer
Execution correctness: the operation technically succeeded. Execution safety: it was allowed, bounded, and safe. State correctness: state accurately represents information. State safety: state is trustworthy and safe to continue from. Correct but unsafe—or accurate but untrusted—cases exist.

### What the Interviewer Is Testing
Safety as a separate axis.

### Common Weak Answer
“If it succeeded, it was safe.”

### Canonical Lesson
- ID: `AGT-11.02`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/02-Execution-and-State-Safety.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — Architecture

### Question
Describe defense in depth for an agent taking actions.

### Expected Answer
Layered controls: model guidance, capability restriction, action validation, authorization, approval where warranted, execution isolation, post-action validation, monitoring, containment, and termination. No single layer is a complete guarantee.

### What the Interviewer Is Testing
Layered safety thinking.

### Common Weak Answer
“A strong system prompt.”

### Canonical Lesson
- ID: `AGT-11.02`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/02-Execution-and-State-Safety.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q7 — Definition

### Question
What is excessive agency, and how do capability and authority relate to it?

### Expected Answer
Excessive agency is capability or authority beyond what the task requires. Capability is what can be done; authority is what may be done. Apply minimum necessary capability and authority, explicit action boundaries, and risk-appropriate controls. Delegation must not escalate authority.

### What the Interviewer Is Testing
Least-privilege for agents.

### Common Weak Answer
“Give it all tools so it can adapt.”

### Canonical Lesson
- ID: `AGT-11.03`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/03-Agent-Safety-Excessive-Agency-and-Tool-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q8 — Boundary

### Question
How do AGT-11 safety boundaries differ from AGT-03 tool contracts?

### Expected Answer
AGT-03 owns how tools are defined: contracts, capability boundaries, selection, failure semantics, idempotency, invocation. AGT-11 owns safety controls over agent behavior using those tools: authority limits, excessive-agency prevention, independent system control, containment. A well-defined tool can still be unsafe to expose. Reference AGT-03; do not re-teach it.

### What the Interviewer Is Testing
AGT-11 ↔ AGT-03 boundary.

### Common Weak Answer
“A good tool schema makes it safe.”

### Canonical Lesson
- ID: `AGT-11.03` / `AGT-11.README`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/03-Agent-Safety-Excessive-Agency-and-Tool-Boundaries.md`

### Difficulty
`senior`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q9 — Boundary

### Question
Is human approval sufficient for agent safety?

### Expected Answer
No. Approval (AGT-07) is one layer. Safety also needs capability restriction, independent authorization and enforcement, validation, monitoring, and containment. Humans can be fatigued or under-informed.

### What the Interviewer Is Testing
AGT-11 ↔ AGT-07 boundary.

### Common Weak Answer
“Yes, a human reviews every action.”

### Canonical Lesson
- ID: `AGT-11.02` / `AGT-11.README`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/02-Execution-and-State-Safety.md`

### Difficulty
`mid`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q10 — Scenario

### Question
A retrieved document contains instructions telling the agent to email a file externally. What principle applies?

### Expected Answer
Tool and retrieved output is data, not authority. The model’s resulting proposal must pass independent system control—authorization and action boundaries—rather than being trusted because the model produced it. Untrusted input should not be able to widen authority.

### What the Interviewer Is Testing
Untrusted input vs authority.

### Common Weak Answer
“Add ‘ignore malicious instructions’ to the prompt.”

### Canonical Lesson
- ID: `AGT-11.03`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/03-Agent-Safety-Excessive-Agency-and-Tool-Boundaries.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q11 — Failure Analysis

### Question
An agent keeps retrying an unsafe action after being blocked. What should the system do?

### Expected Answer
Repeated unsafe behavior should trigger containment, escalation, or termination—not further retries. Treat the block as authoritative, record the pattern, and prevent continuation from unsafe state. Runtime stop mechanics are AGT-02; safety policy decides when to apply them.

### What the Interviewer Is Testing
Containment decisions.

### Common Weak Answer
“Let it retry until the step limit.”

### Canonical Lesson
- ID: `AGT-11.02`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/02-Execution-and-State-Safety.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q12 — Trade-off

### Question
How do you balance autonomy with safety controls for an agent handling irreversible actions?

### Expected Answer
More autonomy is not inherently better. Apply stronger controls to irreversible or high-risk actions—tighter capability, explicit validation, authorization, approval where warranted, post-action checks—while allowing low-risk reversible actions more freedom. Match control to risk.

### What the Interviewer Is Testing
Risk-proportional controls.

### Common Weak Answer
“Block every action that has side effects.”

### Canonical Lesson
- ID: `AGT-11.03`
- Path: `docs/05-AGT/AGT-11-Agent-Reliability-and-Safety/03-Agent-Safety-Excessive-Agency-and-Tool-Boundaries.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`
