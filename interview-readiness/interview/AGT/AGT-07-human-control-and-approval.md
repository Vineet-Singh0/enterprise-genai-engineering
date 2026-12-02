---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-07.01
  - AGT-07.02
  - AGT-07.README
concepts_tested:
  - Human-in-the-loop and intervention patterns
  - Approval boundaries, escalation, and high-risk actions
---

# Interview Set — Human Control & Approval (AGT-07)

> **Mode:** test · Canonical teaching remains in AGT-07  
> Agent safety (AGT-11), tools (AGT-03), and durable workflows (AGT-06) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from AGT-07 lesson interview sections.
- **New IR framing** for approval-vs-safety boundary questions.

---

## Q1 — Definition

### Question
Distinguish human-in-the-loop (HITL) from human-on/over-the-loop (HOTL).

### Expected Answer
HITL places a human at a defined decision or action control point—the flow depends on their participation. HOTL lets the agent act autonomously while a human monitors and can intervene. Human-over-the-loop supervises broader autonomous behavior at a higher level.

### What the Interviewer Is Testing
Control-pattern vocabulary.

### Common Weak Answer
“They’re the same: a human is involved.”

### Canonical Lesson
- ID: `AGT-07.01`
- Path: `docs/05-AGT/AGT-07-Human-Control-and-Approval/01-Human-in-the-Loop-and-Intervention-Patterns.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Definition

### Question
Explain the difference between oversight, intervention, and takeover.

### Expected Answer
Oversight is a human observing behavior or results. Intervention is the human’s ability to affect or interrupt behavior. Takeover is the human becoming the active operator of the task. Redirection and override are further forms of authorized control.

### What the Interviewer Is Testing
Degrees of human control.

### Common Weak Answer
“Oversight means a human can stop it.”

### Canonical Lesson
- ID: `AGT-07.01`
- Path: `docs/05-AGT/AGT-07-Human-Control-and-Approval/01-Human-in-the-Loop-and-Intervention-Patterns.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q3 — How

### Question
What design questions should you answer when adding a human control point?

### Expected Answer
What can the agent do autonomously; what needs observation or intervention; when intervention occurs; the human’s authority; what happens after approval and after rejection; what happens if the human is unavailable; synchronous vs asynchronous; granularity; and whether it risks approval fatigue.

### What the Interviewer Is Testing
Structured control design.

### Common Weak Answer
“Add an approve button before important actions.”

### Canonical Lesson
- ID: `AGT-07.01`
- Path: `docs/05-AGT/AGT-07-Human-Control-and-Approval/01-Human-in-the-Loop-and-Intervention-Patterns.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q4 — Why

### Question
Why does approval fatigue matter, and how do you reduce it?

### Expected Answer
Too many low-value prompts train reflexive approval, defeating the control. Reduce it with risk-based control decisions (autonomous for low risk, approval for high risk), appropriate intervention granularity, and presenting enough context for a meaningful decision.

### What the Interviewer Is Testing
Human-factors awareness.

### Common Weak Answer
“Train users to read carefully.”

### Canonical Lesson
- ID: `AGT-07.01` / `AGT-07.02`
- Path: `docs/05-AGT/AGT-07-Human-Control-and-Approval/01-Human-in-the-Loop-and-Intervention-Patterns.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q5 — Definition

### Question
Distinguish approval, authorization, and enforcement.

### Expected Answer
Approval: did the appropriate human permit this proposed action? Authorization: is the action permitted within defined authority and scope? Enforcement: what technically prevents execution when permission is absent? Approval without enforcement is only a convention. Enterprise identity, access policy, and compliance authorization programs belong to **ENT** (not AGT-07)—AGT-07 owns human control gates for agent actions, not enterprise IAM/governance design.

### What the Interviewer Is Testing
Layered permission model and AGT-07 ↔ ENT hand-off.

### Common Weak Answer
“Approval means it’s authorized, so it just runs.” / Treating AGT-07 as enterprise access governance.

### Canonical Lesson
- ID: `AGT-07.02`
- Path: `docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — Boundary

### Question
Does adding human approval make an agent safe? What belongs in AGT-07 vs AGT-11?

### Expected Answer
No. AGT-07 owns when and how humans decide, intervene, and escalate. AGT-11 owns the broader safety strategy—failure containment, excessive agency, capability restriction, independent system control. A human gate is one layer of defense; reviewers can err, tire, or lack context. Reference AGT-11; do not re-teach it.

### What the Interviewer Is Testing
AGT-07 ↔ AGT-11 boundary.

### Common Weak Answer
“Human approval covers safety.”

### Canonical Lesson
- ID: `AGT-07.02` / `AGT-07.README`
- Path: `docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md`

### Difficulty
`senior`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q7 — How

### Question
How do you decide which actions need human approval?

### Expected Answer
Assess risk of the proposed action—impact, reversibility, scope, uncertainty—then choose autonomous, conditional, or human approval. High-risk or irreversible actions warrant approval; low-risk reversible ones can proceed. Revisit as evidence accumulates.

### What the Interviewer Is Testing
Risk-based control decision.

### Common Weak Answer
“Ask a human for anything involving data.”

### Canonical Lesson
- ID: `AGT-07.02`
- Path: `docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q8 — Definition

### Question
What is escalation, and how does it differ from approval?

### Expected Answer
Escalation transfers a decision or situation to the appropriate human authority, often when the agent is uncertain, blocked, or beyond its boundary. Approval is a yes/no on a specific proposal. Escalation needs clear ownership of who receives it.

### What the Interviewer Is Testing
Escalation semantics.

### Common Weak Answer
“Escalation means asking for approval louder.”

### Canonical Lesson
- ID: `AGT-07.02`
- Path: `docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q9 — Scenario

### Question
An approval request sits unanswered for hours. What should the system do?

### Expected Answer
Define behavior in advance: timeout, escalate to another authority, or fail safe by not executing—never default to proceeding. Preserve the pending proposal and context, and handle staleness if conditions change. Durable pause/resume is AGT-06.

### What the Interviewer Is Testing
Human-unavailability design.

### Common Weak Answer
“Proceed after a timeout.”

### Canonical Lesson
- ID: `AGT-07.01` / `AGT-07.02`
- Path: `docs/05-AGT/AGT-07-Human-Control-and-Approval/01-Human-in-the-Loop-and-Intervention-Patterns.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q10 — Failure Analysis

### Question
A human approved an action, but the executed action differed from what was shown. What failed?

### Expected Answer
The approval was not bound to the exact proposed action and enforcement did not verify it at execution. Approval must apply to a defined action within scope, and enforcement must prevent execution outside it. Add action-binding and re-check at execution.

### What the Interviewer Is Testing
Approval-to-enforcement integrity.

### Common Weak Answer
“The user should have read it more carefully.”

### Canonical Lesson
- ID: `AGT-07.02`
- Path: `docs/05-AGT/AGT-07-Human-Control-and-Approval/02-Approval-Boundaries-Escalation-and-High-Risk-Actions.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q11 — Trade-off

### Question
Synchronous versus asynchronous approval: how do you choose?

### Expected Answer
Synchronous gives an immediate decision with fresh context but blocks execution. Asynchronous keeps the system moving but risks stale context and longer waits. Choose by action urgency, risk, and whether the agent can safely do other work meanwhile.

### What the Interviewer Is Testing
Control-point timing judgment.

### Common Weak Answer
“Always synchronous for safety.”

### Canonical Lesson
- ID: `AGT-07.01`
- Path: `docs/05-AGT/AGT-07-Human-Control-and-Approval/01-Human-in-the-Loop-and-Intervention-Patterns.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`
