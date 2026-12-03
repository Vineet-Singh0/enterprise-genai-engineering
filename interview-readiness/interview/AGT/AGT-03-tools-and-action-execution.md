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
A tool is an externally executed capability accessed through a defined interface and contract. Reasoning may select an action, but the tool boundary determines what can be requested, how inputs are validated, what external operation runs, and what result or error returns—outside the model’s internal text generation. That separation is the mechanism for controlling side effects and attributing failures. The trade-off of blurring the boundary is treating model text as if it already “did” the action. Misconception: “a tool is just a function the model calls” with no contract. Decision cue: design every capability so selection, validation, execution, and observation are explicit stages—not free-form generation that hopes an API happens.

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
Narrow tools shrink the capability surface and blast radius, which simplifies validation, authorization, auditing, and side-effect reasoning. A single general tool reduces definition count but expands possible behaviors, failure modes, and unintended operations. The mechanism is purpose-specific contracts with constrained inputs rather than an open interpreter. The trade-off is more tools to maintain versus fewer, riskier mega-tools. Misconception: one `run_anything` tool is “cleaner.” Decision cue: choose tool granularity from requirements and risk—prefer the smallest capability that satisfies the need without inventing a general remote-execution surface.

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
The interface describes how the capability is accessed—operation name, argument shape, and return shape. The contract defines expected external behavior: input constraints, outputs, meaningful errors, timeouts, and side-effect semantics (what may change in the world). Interface is part of the contract surface; the contract covers more than invocation shape. The failure mode of treating JSON Schema alone as the whole contract is structurally valid but semantically unsafe calls. Decision cue: write contracts that answer “what happens if I call this twice?” and “what does success mean?”—not only “what fields are required.”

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
Not necessarily. Schema checks structural validity of arguments; it does not prove authorization, business constraints, resource ownership, or semantic correctness. A request can be well-formed and still forbidden or harmful. Broader safety and policy beyond the tool contract may involve AGT-11 / ENT / PROD—do not pretend schema equals permission. Trade-off: treating schema validation as a safety gate is fast and still allows well-formed but unauthorized or harmful calls—authz and business rules must follow (AGT-11/ENT/PROD as needed).
Misconception: “validated JSON means go.” Decision cue: after schema validation, enforce authz and business rules, then execute; treat schema as a necessary filter, never a sufficient safety gate.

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
Selection chooses among *available, allowed* tools that match the immediate capability need under catalog metadata and authorization constraints. Planning (AGT-05) decides whether the overall approach or goal decomposition is still right. Bounding selection means a discoverable catalog, authz-filtered options, and rejecting unknown or incompatible tools rather than inventing calls. The trade-off of unbounded selection is hallucinated APIs and silent privilege expansion. Misconception: the planner may emit any API string it imagines. Decision cue: filter the catalog first, select within it, and escalate or fail closed when no compatible tool exists.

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
A tool failure lives on the invocation/execution path—validation errors, unavailable tool, timeout, rate limit, malformed result, or execution exception—despite a coherent intended action. A decision failure is choosing the wrong tool for the goal, taking an unnecessary action, or ignoring observations. Inspect arguments, availability, and error contracts first, then decision and continuation traces (runtime: AGT-02). Misconception: blaming “the LLM” for every failed HTTP call. Decision cue: if the intended tool and args were correct but the external path failed, fix the tool/contract/retry story; if the wrong capability was chosen, fix selection, context, or planning—not the healthy endpoint.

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
Side effects—writes, charges, messages—make duplicate invocations harmful even when the first attempt’s outcome is ambiguous. Transient errors tempt retries, but without idempotency keys or deduplication semantics, retries can double-apply effects. Design contracts and retry policy together: classify operations as safe/unsafe to retry and encode how ambiguous outcomes are observed. Broader recovery strategy belongs to AGT-11. Trade-off: automatic retries reduce transient user-visible errors while doubling write/charge/message side effects unless idempotency and outcome observation are in the contract (recovery policy → AGT-11).
Misconception: “always retry three times.” Decision cue: for any write-like tool, require an idempotency story before enabling automatic retries from the agent runtime.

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
You can conclude only what the contract defines `success` to mean—often accept/execute acknowledgment, not full business completion or truth of the payload. Still verify result semantics, completeness, provenance/trust expectations, and whether the runtime observation is sufficient for continuation. The mechanism is contract-defined success codes, not English optimism. Misconception: “success means the user’s goal is done.” Decision cue: map `success` to concrete postconditions in the contract; if postconditions are weaker than the goal, require additional checks or follow-on steps before claiming completion.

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
It exposes a huge capability surface: unintended reads and writes, difficult authorization, large blast radius from bad arguments, and weak auditability of intent. Prefer purpose-specific capabilities with constrained inputs and clearer side-effect profiles so each call maps to a reviewable business action. The trade-off is less ad-hoc flexibility for much stronger control. Misconception: “SQL is flexible so it’s a good tool.” Decision cue: if you cannot state the allowed operations and data scope in the contract, split the mega-tool into narrower, authorize-able capabilities.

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
Do not invent calls. Fail closed or route to a safe fallback: report unavailable or incompatible capability, avoid guessing schemas, and surface a structured error observation for the runtime. Protocol discovery (AGT-08) may advertise capabilities, but local invocation still requires a valid contract match. The trade-off of aggressive guessing is occasional recovery and frequent unsafe or broken invocations. Misconception: hallucinate parameters until something works. Decision cue: if the tool is unknown or the contract does not match, stop selection and escalate—never synthesize a call shape from memory of similar APIs.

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
AGT-03 still defines contracts, invocation, and failure handling for the action boundary. When policy requires human gates before side effects, that architecture is AGT-07. When the concern is unsafe continuation, containment, or excessive agency, AGT-11 owns the strategy. Keep the question as a boundary: implement tool mechanics here; do not re-teach approval or safety frameworks inside AGT-03. Misconception: expanding tool chapters into a full safety program. Decision cue: if the design conversation shifts from “how do we invoke and observe this tool?” to “who must approve?” or “how do we contain harm?”, you have crossed into AGT-07 or AGT-11.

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
A solid AGT-03 contract is necessary locally—inputs, outputs, errors, side effects, idempotency. Cross-host standardized discovery, exposure, and protocol boundaries (for example MCP-style capability interop) are AGT-08 concerns. Don’t confuse “we have a Python function” with ecosystem interoperability, and don’t jump to A2A when you need shared capability access rather than another agent. Misconception: wrap everything in A2A because “enterprise.” Decision cue: if multiple runtimes must discover and invoke the same capability safely, add AGT-08 protocol design on top of the AGT-03 contract—not instead of it.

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
Is the operation idempotent? Can the caller safely retry with the same idempotency key? How are ambiguous or partial outcomes represented in the observation? What should the runtime consume before continuing? AGT-03 owns these action-boundary answers; durable workflow compensation may involve AGT-06; broader recovery policy is AGT-11. Misconception: “retry until success appears,” which can double-apply effects. Decision cue: encode ambiguous-timeout semantics in the contract first; only then choose retry, poll, compensate, or escalate—never treat timeout as a clean failure without a duplicate-risk analysis.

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
