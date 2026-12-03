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
HITL places a human at a defined decision or action control point—the flow depends on their participation before the agent may proceed. HOTL (human-on/over-the-loop) lets the agent act autonomously while a human monitors and can intervene; “over-the-loop” emphasizes supervising broader autonomous behavior at a higher level. The mechanism difference is whether human participation is a required gate versus optional oversight with intervention rights. Misconception: treating them as identical because “a human is involved.” Decision cue: if the system cannot advance without a human decision, you designed HITL; if it can advance under monitoring with interrupt authority, you designed HOTL—name the pattern explicitly in the control design.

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
Oversight is a human observing behavior or results without necessarily changing them. Intervention is the human’s ability to affect or interrupt behavior—redirect, pause, override. Takeover is the human becoming the active operator of the task. These are degrees of control, not synonyms. Trade-off: dashboards that only watch look like control while providing no intervention or takeover path when behavior must change.
Misconception: “oversight means a human can stop it,” which collapses observation into intervention. Decision cue: specify which degree each control point supports, and ensure tooling actually enables intervention and takeover—not dashboards that only watch.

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
Answer: what the agent may do autonomously; what needs observation or intervention; when intervention occurs; the human’s authority; what happens after approval and after rejection; what happens if the human is unavailable; synchronous versus asynchronous timing; granularity; and whether the design risks approval fatigue. The mechanism is designing a control contract, not sprinkling approve buttons. Misconception: “add an approve button before important actions” without unavailability or rejection paths. Decision cue: if you cannot answer unavailability and rejection behavior, the control point is incomplete—finish the policy before shipping the UI.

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
Too many low-value prompts train reflexive approval, which defeats the control. Reduce fatigue with risk-based decisions—autonomous for low risk, approval for high risk—appropriate intervention granularity, and enough context for a meaningful human decision. The trade-off of over-gating is slower systems and weaker human attention exactly when risk is high. Misconception: “train users to read carefully” as the primary fix. Decision cue: measure approval volume and rubber-stamp rates; if humans approve without reading, raise the bar for what requires a gate and improve the decision packet.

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
Approval asks: did the appropriate human permit this proposed action? Authorization asks: is the action permitted within defined authority and scope? Enforcement asks: what technically prevents execution when permission is absent? Approval without enforcement is only a convention. Enterprise identity, access policy, and compliance authorization programs belong to **ENT**—AGT-07 owns human control gates for agent actions, not enterprise IAM/governance design. Misconception: “approval means it’s authorized, so it just runs.” Decision cue: bind approval to a specific action, check authorization, and enforce at execution time—never treat a UI click as the only control.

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
No. AGT-07 owns when and how humans decide, intervene, and escalate. AGT-11 owns the broader safety strategy—failure containment, excessive agency, capability restriction, independent system control. A human gate is one layer of defense; reviewers can err, tire, or lack context. Ownership: AGT-07 designs when/how humans decide and escalate; AGT-11 owns independent safety containment—HITL is one layer, not the safety program.
Misconception: “human approval covers safety.” Decision cue: design approval flows here, then insist on independent safety controls in AGT-11 rather than treating HITL as a complete safety program.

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
Assess risk of the proposed action—impact, reversibility, scope, and uncertainty—then choose autonomous, conditional, or human approval. High-risk or irreversible actions warrant approval; low-risk reversible ones can proceed under policy. Revisit thresholds as evidence accumulates from incidents and near-misses. Trade-off: approving everything involving data creates reviewer fatigue and delay; never approving irreversible actions creates uncontained blast radius—map classes via a risk rubric.
Misconception: “ask a human for anything involving data.” Decision cue: maintain a risk rubric that maps action classes to control modes, and update it from operational evidence rather than from fear alone.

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
Escalation transfers a decision or situation to the appropriate human authority—often when the agent is uncertain, blocked, or beyond its boundary. Approval is a yes/no on a specific proposal. Escalation needs clear ownership of who receives it and what happens if they are unavailable. Trade-off: treating escalation as louder approval stalls ambiguous cases in unlabeled queues; separate triggers, owners, and SLAs from routine yes/no gates.
Misconception: “escalation means asking for approval louder.” Decision cue: define escalation triggers, owners, and SLAs separately from routine approval gates so ambiguous situations do not stall as unlabeled “pending approvals.”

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
Define behavior in advance: timeout, escalate to another authority, or fail safe by not executing—never default to proceeding. Preserve the pending proposal and context, and handle staleness if conditions change while waiting. Durable pause/resume mechanics may use AGT-06; the control policy for human unavailability is AGT-07. Trade-off: auto-proceeding after timeout is convenient and unsafe; predefine fail-safe, escalate, or durable wait policies (pause mechanics may use AGT-06).
Misconception: “proceed after a timeout.” Decision cue: encode an unavailability policy with fail-safe default and escalation path before the first production wait teaches you that humans sleep.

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
The approval was not bound to the exact proposed action, and enforcement did not verify the binding at execution. Approval must apply to a defined action within scope, and enforcement must prevent execution outside that approved content. Add action-binding (hash/id of the proposal) and re-check at execution time. Misconception: blaming the user for not reading carefully. Decision cue: if approved payload and executed payload can diverge, treat it as a control integrity bug—fix binding and enforcement before adding more UI warnings.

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
Synchronous approval gives an immediate decision with fresh context but blocks execution. Asynchronous approval keeps the system moving or waiting durably but risks stale context and longer waits. Choose by action urgency, risk, and whether the agent can safely do other work meanwhile. Trade-off: synchronous gates maximize freshness for irreversible acts but block progress; async durable waits (often AGT-06) buy human time at stale-context risk.
Misconception: “always synchronous for safety.” Decision cue: use synchronous gates when freshness and immediacy matter for irreversible actions; use asynchronous waits when humans need time and the workflow can pause safely (often with AGT-06 durability).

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
