---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-12.01
  - AGT-12.02
  - AGT-12.03
  - AGT-12.README
concepts_tested:
  - Agent architecture selection and trade-offs
  - End-to-end agent system design
  - Design review and architecture validation
---

# Interview Set — Agent Architecture & Design Review (AGT-12)

> **Mode:** test · Synthesis chapter  
> Earlier AGT mechanisms are referenced to judge composition, not re-taught.

## Source Note

- **Adapted / deepened** from AGT-12 lesson content and review checklists.
- **New IR framing** for design-defense and review-style questions.

---

## Q1 — Why

### Question
Why should architecture selection start from requirements rather than a framework or pattern?

### Expected Answer
Requirements and constraints determine which architectures are viable; frameworks and trending patterns are implementation choices. Starting framework-first embeds assumptions and unnecessary complexity before the problem is understood. Select from problem, requirements, workload, and risk, then compare alternatives explicitly. Trade-off: framework-first selection embeds complexity and assumptions before requirements are known—shortlist only after must-haves and risks are written.
Misconception: “pick the most popular agent framework.” Decision cue: write the must-haves and risks first; only then shortlist architectures and frameworks that can satisfy them.

### What the Interviewer Is Testing
Requirements-driven reasoning.

### Common Weak Answer
“Pick the most popular agent framework.”

### Canonical Lesson
- ID: `AGT-12.01`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/01-Agent-Architecture-Selection-and-Trade-offs.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q2 — How

### Question
How do you decide whether a problem needs an agent at all?

### Expected Answer
Check whether the path is known (workflow), whether runtime action selection and adaptation are required, and whether added autonomy, cost, and risk are justified. If a deterministic or LLM-assisted workflow meets requirements, do not use an agent. Foundations live in AGT-01; this is the architecture-level decision. Trade-off: defaulting to agents for flexibility pays runtime, eval, and safety overhead that a deterministic or LLM-assisted workflow may not need (foundations → AGT-01).
Misconception: “agents are more flexible, so default to one.” Decision cue: require a clear need for goal-directed action selection under observations before paying for agent runtime, evaluation, and safety overhead.

### What the Interviewer Is Testing
Justification of agency.

### Common Weak Answer
“Agents are more flexible, so default to one.”

### Canonical Lesson
- ID: `AGT-12.01`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/01-Agent-Architecture-Selection-and-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q3 — Definition

### Question
Distinguish hard constraints from optimization criteria in architecture selection.

### Expected Answer
Hard constraints—compliance, latency ceilings, required approvals—eliminate options outright; they are binary gates, not soft preferences. Optimization criteria—cost, flexibility, simplicity—rank only the remaining options after those gates. Mixing them lets a high-scoring option violate a must-have and still “win” a weighted matrix. Trade-off: one weighted score matrix can “win” an option that violates a hard constraint—filter binary must-haves first, then optimize among survivors.
Misconception: “score everything on one weighted matrix.” Decision cue: filter by hard constraints first, then optimize among survivors; never let a weighted score override a hard no.

### What the Interviewer Is Testing
Decision-framework rigor.

### Common Weak Answer
“Score everything on one weighted matrix.”

### Canonical Lesson
- ID: `AGT-12.01`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/01-Agent-Architecture-Selection-and-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
Compare a bounded single agent, a planner/executor architecture, and a multi-agent supervisor for a moderately complex task.

### Expected Answer
A bounded single agent is simplest and easiest to debug. Planner/executor separates strategy from action, helping when planning needs review but adding interfaces. A supervisor with multiple agents suits independently owned or parallel responsibilities but adds coordination cost. Choose the least complex that meets requirements; justify each step up. Trade-off: each step up (planner/executor, multi-agent) buys separation or parallelism at interface and coordination cost—start bounded single-agent until a named need forces complexity.
Misconception: “multi-agent is the most scalable.” Decision cue: start single and bounded; add planner/executor or multi-agent only when a named responsibility or review need cannot be met otherwise.

### What the Interviewer Is Testing
Complexity-budget judgment.

### Common Weak Answer
“Multi-agent is the most scalable.”

### Canonical Lesson
- ID: `AGT-12.01`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/01-Agent-Architecture-Selection-and-Trade-offs.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — How

### Question
What should an architecture decision record (ADR) contain?

### Expected Answer
An ADR should contain context, problem, options, decision, rationale, trade-offs, assumptions, and rejected alternatives. It captures decisions and reasoning, not implementation noise, and states when to revisit the decision. The mechanism is durable decision memory for future change. Trade-off: an ADR that only diagrams the winner loses rejected alternatives and revisit triggers—the durable value is decision memory under changing assumptions.
Misconception: “a diagram of the chosen design.” Decision cue: if rejected alternatives and revisit triggers are missing, the ADR is incomplete—add them before calling the decision recorded.

### What the Interviewer Is Testing
Decision documentation.

### Common Weak Answer
“A diagram of the chosen design.”

### Canonical Lesson
- ID: `AGT-12.01`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/01-Agent-Architecture-Selection-and-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q6 — Architecture

### Question
How do you structure an end-to-end agent design to keep responsibilities clear?

### Expected Answer
Define component responsibilities, interfaces, and authority boundaries; separate execution plane from control plane; assign state and data ownership; trace data flow and authority; place human control, safety, evaluation, and observability as architectural elements; and design failure paths alongside the normal path. The goal is composition clarity, not re-teaching every earlier chapter. Misconception: “model in the middle, tools around it.” Decision cue: for each major concern, name an owner component and an interface; if ownership is “the model,” redesign until control and execution are separable.

### What the Interviewer Is Testing
Composition without re-teaching chapters.

### Common Weak Answer
“Model in the middle, tools around it.”

### Canonical Lesson
- ID: `AGT-12.02`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/02-End-to-End-Agent-System-Design.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q7 — Why

### Question
Why are failure paths part of the architecture rather than an afterthought?

### Expected Answer
Retry, partial completion, recovery semantics, and escalation affect component boundaries, state ownership, and authority. Designing only the happy path yields unclear behavior under failure. Reviewing failure paths early exposes missing ownership and unsafe continuation. Trade-off: deferring failure paths to “later” leaves ownership and unsafe continuation undefined exactly when retries and partial completion matter most.
Misconception: “add error handling at the end.” Decision cue: require failure-path diagrams and owners in the same design pack as the happy path before approving the architecture.

### What the Interviewer Is Testing
Failure-path thinking.

### Common Weak Answer
“Add error handling at the end.”

### Canonical Lesson
- ID: `AGT-12.02`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/02-End-to-End-Agent-System-Design.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q8 — Definition

### Question
Distinguish architecture review from architecture validation.

### Expected Answer
Review examines decisions, assumptions, boundaries, interfaces, and risks through reasoning and inspection. Validation gathers evidence—prototypes, failure and safety tests, evaluation results—that architectural claims hold. A review can approve a design whose claims remain unvalidated. Trade-off: treating review agreement as validation skips evidence—prototypes, failure/safety tests, and eval results must still support architectural claims.
Misconception: “they’re the same meeting.” Decision cue: leave review with open claims marked for validation evidence; do not treat verbal agreement as proof the system behaves as claimed.

### What the Interviewer Is Testing
Reasoning vs evidence.

### Common Weak Answer
“They’re the same meeting.”

### Canonical Lesson
- ID: `AGT-12.03`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/03-Agent-Design-Review-and-Architecture-Validation.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q9 — How

### Question
How do you validate an architectural claim such as “the agent recovers safely from tool timeouts”?

### Expected Answer
Use claim → evidence → conclusion: define the claim, choose evidence matched to the risk (failure injection, prototype, evaluation cases), judge evidence quality, and state a conclusion with limits. Unsupported claims remain assumptions. Trade-off: demo optimism accepts recovery claims without ambiguous failure injection; match evidence strength to risk before concluding the architecture recovers safely.
Misconception: “it looked fine in a demo.” Decision cue: for timeout recovery, require injected ambiguous failures and observed recovery policy—not a single happy demo—before accepting the claim.

### What the Interviewer Is Testing
Evidence-driven validation.

### Common Weak Answer
“It looked fine in a demo.”

### Canonical Lesson
- ID: `AGT-12.03`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/03-Agent-Design-Review-and-Architecture-Validation.md`

### Difficulty
`senior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q10 — Scenario

### Question
In a design review, a proposal gives the agent broad write access with no approval or failure-recovery plan. How do you respond?

### Expected Answer
Raise a high-severity finding: authority and capability exceed need, and failure and human-control paths are missing. Request scoped capabilities, defined approval/escalation boundaries, recovery semantics, and validation evidence—referencing AGT-07 and AGT-11 rather than redesigning them in review. Outcome: approved with changes or rejected pending fixes. Trade-off: approving broad write access “and monitoring later” converts missing least-privilege and recovery into production incidents—treat those as blockers (AGT-07/AGT-11).
Misconception: “looks flexible; approve and monitor.” Decision cue: treat missing least-privilege and recovery as blockers, not polish items, when irreversible writes are in scope.

### What the Interviewer Is Testing
Review judgment with severity and traceability.

### Common Weak Answer
“Looks flexible; approve and monitor.”

### Canonical Lesson
- ID: `AGT-12.03`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/03-Agent-Design-Review-and-Architecture-Validation.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q11 — Trade-off

### Question
How do you balance thorough design review against delivery speed?

### Expected Answer
Make review risk-driven: deeper scrutiny and validation for high-impact, irreversible, or novel components; lighter review for low-risk ones. Use severity to separate blockers from improvements, and choose outcomes—approved, approved with changes, rejected, deferred—deliberately. The trade-off of equal-depth review is either shipping delay on low risk or under-review of high harm.
Misconception: “review everything equally.” Decision cue: allocate review depth by harm potential; never spend equal time on cosmetic concerns and irreversible write paths.

### What the Interviewer Is Testing
Proportional review.

### Common Weak Answer
“Review everything equally.”

### Canonical Lesson
- ID: `AGT-12.03`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/03-Agent-Design-Review-and-Architecture-Validation.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q12 — Architecture

### Question
When should you revisit an architecture decision?

### Expected Answer
Revisit when key assumptions break, requirements or risk change, evaluation or incident evidence contradicts claims, or cost and complexity outgrow benefit. Record assumptions in the ADR so triggers are explicit, and plan for evolution and compatibility. Trade-off: freezing ADRs forever ignores broken assumptions; living decisions with named revisit triggers change when evidence contradicts claims, not only in crises.
Misconception: “never change it once approved.” Decision cue: treat ADRs as living decisions with named revisit triggers; schedule a revisit when evidence contradicts an assumption rather than waiting for a crisis.

### What the Interviewer Is Testing
Architecture evolution.

### Common Weak Answer
“Never change it once approved.”

### Canonical Lesson
- ID: `AGT-12.01`
- Path: `docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/01-Agent-Architecture-Selection-and-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`
