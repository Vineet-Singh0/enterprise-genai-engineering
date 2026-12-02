---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-03.01
  - AGT-03.02
  - AGT-03.03
  - AGT-03.README
concepts_tested:
  - Tool definitions contracts and capability boundaries
  - Tool selection routing and execution
  - Tool failures side effects idempotency
---

# Interview Set — Tools & Action Execution (AGT-03)

> **Mode:** test · Canonical teaching remains in AGT-03  
> Runtime (AGT-02), protocols (AGT-08), approvals (AGT-07), safety (AGT-11) referenced only.

## Source Note

- **Adapted / deepened** from AGT-03 interview sections.
- **New IR framing** for failure attribution and cross-boundary scenarios.

---

## Q1 — Definition

### Question
What is a tool in an agent system, and why does it create an action boundary between reasoning and external execution?

### Expected Answer
A tool is an externally executed capability accessed through a defined interface/contract. Reasoning may select an action, but the tool boundary determines what can be requested, how it is validated, what external operation runs, and what result/error returns—outside the model’s internal text generation.

### What the Interviewer Is Testing
Action-boundary understanding.

### Common Weak Answer
“A tool is just a function the model calls.”

### Canonical Lesson
- ID: `AGT-03.01`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why should an agent expose narrow tools instead of one highly general-purpose tool?

### Expected Answer
Narrow tools shrink capability surface and blast radius, simplifying validation, authorization, auditing, and side-effect reasoning. A general tool reduces definition count but expands possible behaviors and failures. Choose from requirements, not convenience.

### What the Interviewer Is Testing
Capability-boundary judgment.

### Common Weak Answer
“One `run_anything` tool is cleaner.”

### Canonical Lesson
- ID: `AGT-03.01`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Definition

### Question
What is the difference between a tool interface and a tool contract?

### Expected Answer
The interface describes how the capability is accessed (operation shape). The contract defines expected external behavior: input constraints, outputs, meaningful errors, and side-effect semantics. Interface is part of the contract surface; the contract covers more than invocation shape.

### What the Interviewer Is Testing
Contract completeness.

### Common Weak Answer
Treating JSON schema alone as the whole contract.

### Canonical Lesson
- ID: `AGT-03.01`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q4 — Failure Analysis

### Question
A request passes JSON Schema validation. Is it safe to execute?

### Expected Answer
Not necessarily. Schema checks structural validity. The request may still violate authorization, business constraints, resource ownership, or semantic rules. Safety/policy beyond the tool contract may involve AGT-11 / ENT / PROD—do not pretend schema equals permission.

### What the Interviewer Is Testing
Structure vs authorization/semantics.

### Common Weak Answer
“Validated JSON means go.”

### Canonical Lesson
- ID: `AGT-03.01`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q5 — How

### Question
How should tool selection be bounded, and how does selection differ from planning?

### Expected Answer
Selection chooses among *available, allowed* tools matching the immediate capability need under metadata/availability constraints. Planning (AGT-05) decides whether the overall approach/goal decomposition is still right. Bounding selection means discoverable catalog, authz-filtered options, and rejecting unknown/incompatible tools rather than inventing calls.

### What the Interviewer Is Testing
Selection discipline vs planning ownership.

### Common Weak Answer
“The planner picks any API string it imagines.”

### Canonical Lesson
- ID: `AGT-03.02`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/02-Tool-Selection-Routing-and-Execution.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `new-ir`

---

## Q6 — Debugging

### Question
How do you distinguish a tool failure from a model decision failure?

### Expected Answer
Tool failure: invocation/execution path—validation errors, unavailable tool, timeout, rate limit, malformed result, execution exception—despite a coherent intended action. Decision failure: wrong tool chosen for the goal, unnecessary action, or ignoring observations. Inspect args, availability, error contracts, then decision/continuation traces (runtime: AGT-02).

### What the Interviewer Is Testing
Attribution across reasoning vs action boundary.

### Common Weak Answer
Blaming “the LLM” for every failed HTTP call.

### Canonical Lesson
- ID: `AGT-03.02` / `AGT-03.03`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q7 — Why

### Question
Why does side-effectful tool design change agent architecture, and why doesn’t “retryable” mean “safe to retry”?

### Expected Answer
Side effects (writes, charges, messages) make duplicate invocations harmful. Transient errors tempt retries, but without idempotency keys/dedup semantics, retries can double-apply effects. Design contracts and retry policy together; broader recovery strategy belongs to AGT-11.

### What the Interviewer Is Testing
Idempotency and retry hygiene.

### Common Weak Answer
“Always retry three times.”

### Canonical Lesson
- ID: `AGT-03.03`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q8 — Scenario

### Question
A tool returns `success`. What can you conclude, and what must you still verify?

### Expected Answer
Only what the contract defines `success` to mean—possibly accept/execute ack, not full business completion or truth of payload. Verify result semantics, completeness, provenance/trust expectations, and whether the runtime observation is sufficient for continuation.

### What the Interviewer Is Testing
Success-semantics skepticism.

### Common Weak Answer
“Success means the user’s goal is done.”

### Canonical Lesson
- ID: `AGT-03.01` / `AGT-03.03`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q9 — Trade-off

### Question
Why is `execute_any_database_query` often a poor tool boundary?

### Expected Answer
It exposes a huge capability surface: unintended reads/writes, hard authorization, large blast radius from bad args, and weak auditability. Prefer purpose-specific capabilities with constrained inputs and clearer side-effect profiles.

### What the Interviewer Is Testing
Boundary design critique.

### Common Weak Answer
“SQL is flexible so it’s a good tool.”

### Canonical Lesson
- ID: `AGT-03.01`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q10 — How

### Question
How should an agent handle unknown or incompatible tools at selection/invocation time?

### Expected Answer
Do not invent calls. Fail closed or route to a safe fallback: report unavailable/incompatible capability, avoid partial guesses of schemas, and surface a structured error observation. Protocol discovery (AGT-08) may advertise capabilities, but local invocation still requires a valid contract match.

### What the Interviewer Is Testing
Fail-closed selection.

### Common Weak Answer
“Hallucinate parameters until something works.”

### Canonical Lesson
- ID: `AGT-03.02`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/02-Tool-Selection-Routing-and-Execution.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `new-ir`

---

## Q11 — Architecture / Boundary

### Question
When does a high-risk tool action leave AGT-03 and require human approval design (AGT-07) or safety containment (AGT-11)?

### Expected Answer
AGT-03 still defines contracts, invocation, and failure handling. When policy requires human gates before side effects, that architecture is AGT-07. When the concern is unsafe continuation, containment, or excessive agency, AGT-11 owns the strategy. Keep the question as a boundary: implement tool mechanics here; do not re-teach approval/safety frameworks.

### What the Interviewer Is Testing
Ownership humility under risk.

### Common Weak Answer
Expanding AGT-03 into a full safety program.

### Canonical Lesson
- ID: `AGT-03.README`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q12 — Scenario

### Question
You need the same payment tool callable from multiple agent hosts across teams. Is improving the local tool contract enough, or when do you need AGT-08 interoperability thinking?

### Expected Answer
A solid AGT-03 contract is necessary locally. Cross-host standardized discovery/exposure and protocol boundaries (e.g., MCP-style capability interop) are AGT-08 concerns. Don’t confuse “we have a Python function” with ecosystem interoperability—or jump to A2A when you need capability access, not another agent.

### What the Interviewer Is Testing
AGT-03 ↔ AGT-08 boundary.

### Common Weak Answer
“Just wrap it in A2A because enterprise.”

### Canonical Lesson
- ID: `AGT-03.README`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/Readme.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q13 — Failure Analysis

### Question
A side-effecting tool times out after the client cannot tell whether the write landed. What failure-handling questions must the contract and caller answer?

### Expected Answer
Is the operation idempotent? Can the caller safely retry with the same idempotency key? How are ambiguous/partial outcomes represented? What observation should the runtime consume? AGT-03 owns these action-boundary answers; durable workflow compensation may involve AGT-06; broader recovery policy AGT-11.

### What the Interviewer Is Testing
Ambiguous side-effect failure design.

### Common Weak Answer
“Retry until success appears.”

### Canonical Lesson
- ID: `AGT-03.03`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`
