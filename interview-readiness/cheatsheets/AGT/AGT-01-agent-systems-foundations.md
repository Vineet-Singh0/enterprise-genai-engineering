---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-01.01
  - AGT-01.02
  - AGT-01.03
  - AGT-01.README
concepts_recalled:
  - Agent definition and system boundaries
  - Agent vs LLM application, workflow, and RAG
  - Agent system composition and responsibility boundaries
---

# Cheatsheet — AGT-01 Agent Systems Foundations

> **Mode:** compress · Does **not** own runtime loops (AGT-02), tool engineering (AGT-03), memory (AGT-04), planning (AGT-05), workflows (AGT-06), approvals (AGT-07), multi-agent (AGT-09), eval (AGT-10), or safety (AGT-11)

## Chapter

`AGT-01` — Agent Systems Foundations

## Core Definition

- **Agent:** goal-directed system responsibility that decides actions within its authority and uses observations from an environment to guide behavior.
- **Agent system:** the whole architecture that produces agentic behavior—model plus surrounding components—not the model alone.
- **Environment:** external world, systems, and conditions the agent acts on and observes.
- **Bounded autonomy:** autonomy exercised inside explicitly defined limits and responsibilities (foundational concept only; runtime enforcement is AGT-02).

## Mental Model / Execution Flow

```text
Goal → Decision → Action → Environment → Observation → Decision …
```

Conceptual, not a claim that every implementation follows exactly this sequence.

Diagnostic: **who decides what happens next, and on what basis?**

```text
LLM app    → model interaction is the main pattern
RAG        → retrieval supplies external information
Workflow   → designed orchestration fixes paths
Agent      → system picks actions and responds to observations
```

These compose: agent + RAG, agent + workflow, workflow containing an agent.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Agent vs LLM | A model is one component; the agent system adds goal, action, observation, authority |
| Agent vs tool | Tool is an interface to a capability; agent is the decision responsibility |
| Capability vs authorization | Being able to act ≠ being permitted to act |
| Autonomy vs intelligence | Autonomy is an engineering property, not a smartness score |
| RAG / state / automation vs agent | None alone defines agency |
| Workflow vs agent | Not “static vs dynamic”; question is who selects the next step |
| Context vs state vs memory | Named here only; owned by AGT-04 |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| More autonomy | Handles open-ended tasks | Less predictability and control |
| Fixed workflow | Predictable, testable | Brittle to novel situations |
| Explicit components | Clear ownership | More moving parts |
| Combined responsibilities | Simplicity | Blurred boundaries |

## Failure Modes

- “Agent = LLM + tools” definition hides authority, boundary, and feedback
- Adding an agent where a workflow or LLM call suffices
- Boundary unclear → nobody owns external failures or side effects
- Capability mistaken for authorization
- Conceptual loop treated as the universal implementation

## Interview Traps

- “Any RAG or tool-using app is an agent”
- “Workflow and agent are opposites”
- “More autonomy is always better”
- Re-teaching runtime, planning, or safety internals instead of naming the boundary

## High-Value Interview Questions

1. What makes a system agentic rather than an LLM application?
2. Can a workflow contain an agent, and an agent use a workflow?
3. When is an agent unjustified?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Definition / boundaries | [`docs/05-AGT/AGT-01-Agent-Systems-Foundations/01-Agent-Definition-and-System-Boundaries.md`](../../../docs/05-AGT/AGT-01-Agent-Systems-Foundations/01-Agent-Definition-and-System-Boundaries.md) | Compressed |
| Agent vs other patterns | [`docs/05-AGT/AGT-01-Agent-Systems-Foundations/02-Agent-vs-LLM-Applications-Workflows-and-RAG-Systems.md`](../../../docs/05-AGT/AGT-01-Agent-Systems-Foundations/02-Agent-vs-LLM-Applications-Workflows-and-RAG-Systems.md) | Compressed |
| Composition | [`docs/05-AGT/AGT-01-Agent-Systems-Foundations/03-Agent-Architecture-and-System-Composition.md`](../../../docs/05-AGT/AGT-01-Agent-Systems-Foundations/03-Agent-Architecture-and-System-Composition.md) | Compressed |
| Boundaries | [`docs/05-AGT/AGT-01-Agent-Systems-Foundations/Readme.md`](../../../docs/05-AGT/AGT-01-Agent-Systems-Foundations/Readme.md) | Boundaries |

## Notes

- Foundations only. Runtime → AGT-02. Tools → AGT-03. Memory → AGT-04. Planning → AGT-05. Workflows → AGT-06. Approvals → AGT-07. Protocols → AGT-08. Multi-agent → AGT-09. Eval → AGT-10. Safety → AGT-11. Synthesis → AGT-12.
