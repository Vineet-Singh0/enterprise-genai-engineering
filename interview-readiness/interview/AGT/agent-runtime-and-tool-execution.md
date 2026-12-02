---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-02.01
  - AGT-02.02
  - AGT-02.03
  - AGT-03.01
  - AGT-03.02
  - AGT-03.03
  - AGT-08.01
concepts_tested:
  - Agent runtime loop
  - Bounded autonomy
  - Tool contracts
  - Side effects and retries
  - Protocol vs local tool boundary
---

# Interview Set — Agent Runtime & Tool Execution

> **Mode:** test · Canonical teaching remains in AGT-02/03  
> **Related lab:** `labs/AGT/agent-runtime-tool-loop-mini/`

## Q1 — Definition

### Question
What is an agent runtime loop, and what four stages typically repeat until termination?

### Expected Answer
A runtime loop is the harness that repeatedly coordinates work: **Decision → Action → Observation → Continuation**, until a termination condition stops the run. It is about execution control over time, not planning theory or model internals.

### What the Interviewer Is Testing
Whether the candidate separates runtime mechanics from “the LLM.”

### Common Weak Answer
“The model keeps generating tokens until it finishes.”

### Canonical Lesson
- ID: `AGT-02.01` / `AGT-02.02`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/01-Agent-Runtime-Harness-and-Execution-Loop.md`

### Difficulty
`junior`

### Tags
- type: `definition`

---

## Q2 — Why

### Question
Why is bounded autonomy an engineering requirement rather than a product preference?

### Expected Answer
Without explicit budgets, timeouts, cancellation, and stop rules, agents can loop, amplify side effects, and spend unbounded cost. Bounds make failure modes containable and observable. Autonomy without bounds is an incomplete control system.

### What the Interviewer Is Testing
Safety/cost control motivation.

### Common Weak Answer
“Users might get annoyed if it runs too long.”

### Canonical Lesson
- ID: `AGT-02.03`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`

### Difficulty
`mid`

### Tags
- type: `why`

---

## Q3 — How

### Question
After a tool returns an observation, what must the runtime decide, and what evidence should that decision use?

### Expected Answer
It must decide **continue vs terminate** (and possibly which next action). Evidence includes task progress, repeated-cycle detection, remaining budget, error class, and policy. Continuation is not automatic just because the model wants another call.

### What the Interviewer Is Testing
Continuation as an explicit control decision.

### Common Weak Answer
“Always call the model again.”

### Canonical Lesson
- ID: `AGT-02.02`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/02-Agent-Decision-Action-Observation-and-Continuation.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q4 — Trade-off

### Question
You can raise `max_steps` from 5 to 50 to improve task completion. What do you trade, and how would you decide?

### Expected Answer
Higher completion chance vs higher cost, latency, and side-effect exposure. Decide using failure analysis: if tasks fail from insufficient steps with clear progress, raising may help; if failures are no-progress loops or unsafe tools, raising amplifies harm. Measure completion, step usage, and incident rate—don’t guess.

### What the Interviewer Is Testing
Budget trade-offs with evidence.

### Common Weak Answer
“Always maximize steps for intelligence.”

### Canonical Lesson
- ID: `AGT-02.03`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q5 — Debugging

### Question
Logs show the agent calling the same tool with the same arguments five times and getting the same error. What failed, and where do you intervene?

### Expected Answer
Likely **no-progress / missing termination or recovery policy** at runtime, possibly plus poor tool-error handling. Intervene in runtime continuation rules (detect repeated cycle, stop or escalate), and at the tool boundary (surface structured errors). Do not only “improve the prompt.”

### What the Interviewer Is Testing
Layered diagnosis: runtime vs tool vs model.

### Common Weak Answer
“The model is dumb; fine-tune it.”

### Canonical Lesson
- ID: `AGT-02.03` / `AGT-03.03`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`

### Difficulty
`senior`

### Tags
- type: `debugging`

---

## Q6 — Scenario

### Question
An agent must create a payment refund (side-effecting) and also fetch order status (read-only). How should tool contracts and runtime policy differ?

### Expected Answer
Refund tool needs strict schema, authorization, idempotency keys, and cautious retries; status fetch can be safer to retry. Runtime should require stronger confirmation/budget for side-effecting tools. Treat tools as capability boundaries with different risk classes—not one generic “function call.”

### What the Interviewer Is Testing
Side effects and contract design.

### Common Weak Answer
“Same retry policy for all tools.”

### Canonical Lesson
- ID: `AGT-03.01` / `AGT-03.03`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md`

### Difficulty
`senior`

### Tags
- type: `scenario`

---

## Q7 — Architecture

### Question
Where does a local in-process tool registry end and MCP-style capability interoperability begin?

### Expected Answer
Local registry/execution is the **tool/action boundary inside one system** (AGT-03). MCP addresses **capability/tool interoperability across independent systems** via protocol interfaces (AGT-08). Using MCP does not replace runtime loops or local contract validation; it changes how capabilities are discovered and exposed across boundaries.

### What the Interviewer Is Testing
AGT-03 vs AGT-08 ownership boundary.

### Common Weak Answer
“MCP is just another name for tools.”

### Canonical Lesson
- ID: `AGT-08.01` / `AGT-03.01`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/01-Agent-Capability-Interfaces-and-Interoperability.md`

### Difficulty
`mid`

### Tags
- type: `architecture`

---

## Q8 — Failure analysis

### Question
A run terminates with “budget exhausted” but the last observations show steady progress toward the goal. What are two plausible interpretations?

### Expected Answer
(1) Budget too tight for a legitimate long task. (2) Progress signals are misleading (busywork that looks like progress). Response differs: raise budget with monitoring vs improve progress metrics / stop criteria. Don’t assume exhaustion always means “needs more steps.”

### What the Interviewer Is Testing
Nuanced termination diagnosis.

### Common Weak Answer
“Just remove the budget.”

### Canonical Lesson
- ID: `AGT-02.03`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`

---

## Q9 — How (tools)

### Question
Walk through selecting and invoking a tool safely once the runtime has decided an action is needed.

### Expected Answer
Discover available tools → select by capability/contract fit → validate arguments against schema → invoke → capture structured result or typed failure → feed observation to runtime. Skip any of validation/result structuring and failures become ambiguous.

### What the Interviewer Is Testing
AGT-03 execution path discipline.

### Common Weak Answer
“Pass the JSON the model emitted straight to the API.”

### Canonical Lesson
- ID: `AGT-03.02`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/02-Tool-Selection-Routing-and-Execution.md`

### Difficulty
`mid`

### Tags
- type: `how`

---

## Q10 — Trade-off (retries)

### Question
When should a runtime retry a failed tool call, and when should it refuse?

### Expected Answer
Retry transient, idempotent, or explicitly safe operations. Refuse or escalate on validation errors, auth failures, non-idempotent side effects without keys, or repeated identical failures. Retries are a policy at the action boundary, not a default.

### What the Interviewer Is Testing
Retry safety judgment.

### Common Weak Answer
“Exponential backoff always.”

### Canonical Lesson
- ID: `AGT-03.03`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md`

### Difficulty
`senior`

### Tags
- type: `trade-off`

---

## Q11 — Debugging (lab-linked)

### Question
In a local agent lab, the run stops with `unknown_tool` even though the model/decision text named a plausible tool. What failed?

### Expected Answer
Selection/routing against the **registry contract** failed—name mismatch, missing registration, or decision not mapped to a registered tool. Fix registry/routing/validation; don’t treat it as model creativity. This is an action-boundary failure.

### What the Interviewer Is Testing
Concrete tool-boundary debugging.

### Common Weak Answer
“Hallucination; ignore it.”

### Canonical Lesson
- ID: `AGT-03.01`
- Path: `docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md`

### Related Lab
- `labs/AGT/agent-runtime-tool-loop-mini/`

### Difficulty
`junior`

### Tags
- type: `debugging`

---

## Q12 — Scenario (boundaries)

### Question
Product wants “smarter agents” by adding web search, shell, and refund APIs in one loop with no max steps. What do you challenge first?

### Expected Answer
Challenge missing **bounded autonomy** and undifferentiated **capability risk**. Require step/time budgets, per-tool authz, contracts, and side-effect policies before adding power. Intelligence without control boundaries is an incident generator.

### What the Interviewer Is Testing
Architecture pushback with AGT-02/03 principles.

### Common Weak Answer
“Agree and add a better model.”

### Canonical Lesson
- ID: `AGT-02.03` / `AGT-03.01`
- Path: `docs/05-AGT/AGT-02-Agent-Runtime-Loops-and-Bounded-Autonomy/03-Termination-Policies-and-Bounded-Autonomy.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
