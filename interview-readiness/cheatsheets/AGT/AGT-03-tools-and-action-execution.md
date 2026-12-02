---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-03.01
  - AGT-03.02
  - AGT-03.03
  - AGT-03.README
concepts_recalled:
  - Tool definitions contracts and capability boundaries
  - Tool selection routing and execution
  - Tool failures side effects idempotency
---

# Cheatsheet — AGT-03 Tools & Action Execution

> **Mode:** compress · Does **not** own runtime loops (AGT-02), MCP/A2A (AGT-08), or safety strategy (AGT-11)

## Chapter

`AGT-03` — Tools & Action Execution

## Core Definition

- **Tool:** external capability behind a defined interface/contract.
- **Contract:** inputs, validation, outputs, errors, side-effect semantics—not just a function name.
- **Capability boundary:** what the tool may do (narrower usually safer/auditable).
- **Invocation ≠ execution:** selecting/calling is not the same as the external operation completing.
- **Result is an observation:** success/payload is not automatically a trustworthy business fact.

## Mental Model

```text
Define contract/schema/boundary
  → discover available tools
  → select & build args
  → validate → invoke
  → external execution
  → result / error / partial
  → observe (runtime consumes; AGT-02)
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Interface vs contract | Shape ≠ full behavioral expectations |
| Schema-valid vs safe/allowed | Structure ≠ auth/business constraints |
| Selection vs planning | Which tool now ≠ whether the plan is right (AGT-05) |
| Tool failure vs model decision failure | Bad args/unavailable tool ≠ wrong goal choice |
| Retryable vs safe to retry | Network retry ≠ duplicate side effects |
| Tool engineering vs protocols | Local contracts (AGT-03) vs interoperable exposure (AGT-08) |
| Tool mechanics vs safety strategy | How to invoke/handle ≠ AGT-11 containment |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Narrow tools | Smaller blast radius | More tools to manage |
| Broad “do anything” tools | Fewer definitions | Hard to authorize/audit; huge failure surface |
| Aggressive retries | Survive flakiness | Duplicate charges/writes without idempotency |
| Rich error contracts | Diagnosable failures | Implementation cost |

## Failure Modes

- Malformed/unauthorized args after “schema OK”
- Unavailable / timed-out / rate-limited tools
- Partial or ambiguous success semantics
- Side-effecting retries without idempotency keys
- Treating tool output as ground truth without provenance/trust checks

## Interview Traps

- “JSON Schema valid ⇒ safe to run”
- “success ⇒ business outcome achieved”
- Confusing tool retry policy with AGT-11 recovery strategy
- Turning every integration into MCP (AGT-08) when a local tool contract suffices

## High-Value Interview Questions

1. Why prefer narrow capability boundaries?
2. How do you distinguish tool failure from decision failure?
3. When is retry unsafe even if the error looks transient?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Contracts / boundaries | [`docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/01-Tool-Definitions-Contracts-and-Capability-Boundaries.md) | Compressed |
| Selection / invocation | [`docs/05-AGT/AGT-03-Tools-and-Action-Execution/02-Tool-Selection-Routing-and-Execution.md`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/02-Tool-Selection-Routing-and-Execution.md) | Compressed |
| Failures / side effects / idempotency | [`docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/03-Tool-Failures-Side-Effects-Idempotency-and-Invocation-Boundaries.md) | Compressed |
| Out of scope | [`docs/05-AGT/AGT-03-Tools-and-Action-Execution/Readme.md`](../../../docs/05-AGT/AGT-03-Tools-and-Action-Execution/Readme.md) | Boundaries |

## Notes

- Runtime loop → AGT-02. Approvals → AGT-07. Interop protocols → AGT-08. Safety/containment → AGT-11. Prod security stacks → PROD/ENT.
