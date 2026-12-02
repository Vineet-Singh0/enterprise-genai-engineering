---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-12.01
  - AGT-12.02
  - AGT-12.03
  - AGT-12.README
concepts_recalled:
  - Agent architecture selection and trade-offs
  - End-to-end agent system design
  - Design review and architecture validation
---

# Cheatsheet — AGT-12 Agent Architecture & Design Review

> **Mode:** compress · **Synthesis chapter**: integrates AGT-01–AGT-11 and does **not** re-own their mechanics; does **not** own production readiness (PROD-12) or enterprise architecture/governance (ENT)

## Chapter

`AGT-12` — Agent Architecture & Design Review

## Core Definition

- **Architecture selection:** choosing the simplest architecture that satisfies requirements, constraints, and risk, with explicit trade-offs.
- **End-to-end design:** composing selected components with defined responsibilities, interfaces, authority, state/data ownership, and failure paths.
- **Design review:** examining decisions, assumptions, boundaries, and risks.
- **Validation:** gathering evidence that architectural claims hold (claim → evidence → conclusion).

## Mental Model / Execution Flow

```text
Problem → requirements → constraints → options → trade-offs → selection (ADR)
  → end-to-end design (execution plane + control plane)
  → review (findings, severity) → validation (evidence)
  → outcome: approved | approved with changes | rejected | deferred
```

Option spectrum: deterministic workflow → LLM-assisted workflow → single agent → bounded loop → planner/executor → supervisor → multi-agent → hybrid workflow + agent. Do not use an agent when requirements do not justify one.

**Boundary:** AGT-12 asks *which architecture, composed how, and is it validated?* Mechanisms stay with their owning chapters; AGT-12 references them and reviews integration, not internals.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Synthesis vs re-teaching | Reference chapter mechanisms; judge the composition |
| Hard constraints vs optimization criteria | Constraints eliminate options; criteria rank them |
| Review vs validation | Examine reasoning vs gather evidence |
| Architecture vs framework | Decide framework-neutrally first |
| Execution plane vs control plane | Doing work vs governing it |
| Normal path vs failure path | Failure paths are part of the architecture |
| Decision vs implementation noise | ADRs capture rationale, not code detail |
| Feasibility claim vs validated claim | Unproven assumptions need evidence |
| AGT-12 vs PROD-12 vs ENT | Agent architecture coherence ≠ production readiness ≠ enterprise fit |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Simpler architecture | Predictability, lower cost | Less adaptability |
| More autonomous architecture | Flexibility | Control, safety, eval burden |
| Hybrid workflow + agent | Bounded flexibility | Boundary design complexity |
| Heavy upfront review | Fewer late surprises | Delay; over-design |
| Prototype validation | Real evidence | Cost; unrepresentative scope |

## Failure Modes

- Architecture chosen framework-first or trend-first
- Agent used where a workflow suffices
- Undefined authority/ownership at component boundaries
- Failure and recovery semantics missing
- Unstated assumptions never validated
- Safety, human control, evaluation, observability bolted on late
- Hidden coupling and single points of failure
- Review findings without severity or traceability to requirements

## Interview Traps

- “Start with the most capable architecture”
- “Add multi-agent for scalability”
- “Review = checklist tick-through”
- Re-explaining chapter internals instead of integrating them

## High-Value Interview Questions

1. How do you justify (or reject) an agent for a given problem?
2. What belongs in an architecture decision record?
3. What evidence validates an architectural claim?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Selection / trade-offs | [`docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/01-Agent-Architecture-Selection-and-Trade-offs.md`](../../../docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/01-Agent-Architecture-Selection-and-Trade-offs.md) | Compressed |
| End-to-end design | [`docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/02-End-to-End-Agent-System-Design.md`](../../../docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/02-End-to-End-Agent-System-Design.md) | Compressed |
| Review / validation | [`docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/03-Agent-Design-Review-and-Architecture-Validation.md`](../../../docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/03-Agent-Design-Review-and-Architecture-Validation.md) | Compressed |
| Boundaries | [`docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/Readme.md`](../../../docs/05-AGT/AGT-12-Agent-Architecture-and-Design-Review/Readme.md) | Boundaries |

## Notes

- Synthesizes AGT-01 foundations, AGT-02 runtime, AGT-03 tools, AGT-04 memory, AGT-05 planning, AGT-06 workflows, AGT-07 approvals, AGT-08 protocols, AGT-09 multi-agent, AGT-10 eval, AGT-11 safety—without re-owning any of them.
- **AGT-12:** is the agent architecture technically coherent and appropriate?
- **PROD-12:** is the system production-ready (ops evidence, failure paths, capacity)?
- **ENT:** is it compatible with enterprise architecture, governance, risk, security, economics, and resilience?
