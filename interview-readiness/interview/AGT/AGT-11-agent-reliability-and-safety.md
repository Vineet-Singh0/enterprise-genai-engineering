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
No. Agents can fail through the model, tools, planning, state, context, dependencies, and execution. Treating all failure as a model problem leads to prompt changes that do not fix tool, state, or dependency issues. The mechanism of good reliability work is classifying the failure surface before choosing a fix. Trade-off: prompt-only fixes for every incident miss tool, state, planning, and dependency failures—classify the surface with evidence before choosing remediation.
Misconception: “it hallucinated; improve the prompt.” Decision cue: map the failing symptom to a category with evidence; only then choose prompt, tool, state, planning, or dependency remediation.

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
Detection notices abnormal behavior. Diagnosis classifies and investigates with evidence. Recovery selects a response—retry, fallback, repair, escalate, contain, or terminate. Detection alone is insufficient; recovery decisions need evidence and classification, and recovery includes more than retry. The trade-off of collapsing the three into “alert then retry” is fast reaction and repeated unsafe or useless retries.
Misconception: “detect the error and retry.” Decision cue: implement the three stages explicitly so alerts do not auto-retry every anomaly without diagnosis.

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
Not blindly. A timeout is not proof of failure—the operation may have succeeded and the response was lost. Retry is conditional and bounded: determine outcome via status check or reconciliation, consider reversibility and risk, and retry only if justified. Idempotency-key mechanics are AGT-03; the recovery policy choice is AGT-11. Trade-off: fire-and-forget retries on timed-out writes can double-apply effects; reconcile first (idempotency mechanics → AGT-03; policy → AGT-11).
Misconception: “retry three times.” Decision cue: treat ambiguous side-effect timeouts as uncertain until reconciled; never default to fire-and-forget retries on writes.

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
Failure type, evidence quality, side effects already taken, reversibility, uncertainty, risk, available alternatives, and recovery budget. From those inputs the result may be retry, fallback, repair, escalation, containment, or termination. The mechanism is a decision policy, not a single default. Trade-off: a single default recovery (always retry/fallback) ignores side effects, reversibility, and evidence quality—encode a matrix by failure class and risk.
Misconception: “always fall back to a default response.” Decision cue: encode a recovery matrix keyed by failure class and risk; require evidence before choosing retry over contain/escalate.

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
Execution correctness means the operation technically succeeded. Execution safety means it was allowed, bounded, and safe to perform. State correctness means state accurately represents information. State safety means state is trustworthy and safe to continue from. Correct but unsafe—or accurate but untrusted—cases exist. Trade-off: equating technical success with safety lets forbidden-but-successful actions continue; gate on correctness and safety for both execution and state trust.
Misconception: “if it succeeded, it was safe.” Decision cue: gate continuation on both axes—do not continue from correct-looking state that is untrusted, and do not treat a successful forbidden action as a success.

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
Use layered controls: model guidance, capability restriction, action validation, authorization, approval where warranted, execution isolation, post-action validation, monitoring, containment, and termination. No single layer is a complete guarantee; each catches failures others miss. The trade-off of fewer layers is simplicity versus single-point failure—especially when a prompt alone is treated as the safety program.
Misconception: “a strong system prompt” as the safety program. Decision cue: map each high-risk action to multiple independent controls, and verify that a prompt failure alone cannot complete a dangerous effect.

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
Excessive agency is capability or authority beyond what the task requires. Capability is what can be done; authority is what may be done. Apply minimum necessary capability and authority, explicit action boundaries, and risk-appropriate controls. Delegation must not escalate authority beyond the delegator’s grant. Trade-off: surplus tools feel future-proof while expanding excessive agency; start from task needs and treat unused capability as a safety defect.
Misconception: “give it all tools so it can adapt.” Decision cue: start from task needs and strip unused capabilities; treat surplus tools as a safety defect, not future-proofing.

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
AGT-03 owns how tools are defined: contracts, capability boundaries, selection, failure semantics, idempotency, and invocation. AGT-11 owns safety controls over agent behavior using those tools: authority limits, excessive-agency prevention, independent system control, and containment. A well-defined tool can still be unsafe to expose broadly. Ownership: AGT-03 owns tool contracts and invocation semantics; AGT-11 owns whether/how far/under what authority those tools may be used, plus containment.
Misconception: “a good tool schema makes it safe.” Decision cue: keep contract engineering in AGT-03; ask AGT-11 questions when deciding whether, how far, and under what authority a tool may be used.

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
No. Approval (AGT-07) is one layer. Safety also needs capability restriction, independent authorization and enforcement, validation, monitoring, and containment. Humans can be fatigued or under-informed, so a gate without technical enforcement is incomplete. Ownership: AGT-07 designs human gates; AGT-11 requires independent technical controls so fatigued or under-informed reviewers are not the only defense.
Misconception: “yes, a human reviews every action.” Decision cue: use AGT-07 for human control design, and insist on independent AGT-11 controls that still protect the system when humans err.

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
Tool and retrieved output is data, not authority. The model’s resulting proposal must pass independent system control—authorization and action boundaries—rather than being trusted because the model produced it. Untrusted input should not be able to widen authority. Trade-off: prompt “ignore instructions” is brittle against content-borne authority grabs; enforce capabilities and destinations in the control plane so retrieved text cannot widen permissions.
Misconception: “add ‘ignore malicious instructions’ to the prompt” as the primary control. Decision cue: enforce external-email capability and destinations in the control plane so content-borne instructions cannot grant new permissions.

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
Repeated unsafe behavior should trigger containment, escalation, or termination—not further retries. Treat the block as authoritative, record the pattern, and prevent continuation from unsafe state. Runtime stop mechanics are AGT-02; safety policy decides when to apply them. Trade-off: burning step budget on repeated blocked unsafe attempts delays containment; escalate from soft deny to hard contain/terminate (stop mechanics → AGT-02).
Misconception: “let it retry until the step limit.” Decision cue: on repeated blocked unsafe attempts, escalate from soft deny to hard contain/terminate immediately rather than burning the budget.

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
More autonomy is not inherently better. Apply stronger controls to irreversible or high-risk actions—tighter capability, explicit validation, authorization, approval where warranted, post-action checks—while allowing low-risk reversible actions more freedom. Match control intensity to risk. Trade-off: blocking every side effect stalls useful work; under-controlling irreversible actions concentrates harm—assign control packages by reversibility and impact.
Misconception: “block every action that has side effects.” Decision cue: classify actions by reversibility and impact, then assign control packages proportionally so safety spend concentrates where harm is hard to undo.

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
