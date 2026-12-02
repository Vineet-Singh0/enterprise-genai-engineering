---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-08.01
  - AGT-08.02
  - AGT-08.03
  - AGT-08.README
concepts_recalled:
  - Capability interfaces and interoperability
  - MCP tool interoperability
  - A2A agent-to-agent interoperability
---

# Cheatsheet — AGT-08 Interfaces, MCP & A2A

> **Mode:** compress · Not an MCP/A2A SDK guide · Not multi-agent architecture (AGT-09)

## Chapter

`AGT-08` — Agent Interfaces & Protocols

## Core Definition

- **Interoperability:** independently bounded systems communicate correctly via compatible interfaces, contracts, and semantics—not mere connectivity.
- **Capability interface:** access a capability without depending on its internals.
- **MCP:** capability/tool interoperability — AI app/agent ↔ externally exposed capabilities.
- **A2A:** agent-to-agent interoperability — independent agent systems ↔ agent systems.
- Neither MCP nor A2A alone defines a multi-agent architecture.

## Mental Model

```text
Interoperability fundamentals (contracts, discovery, identity, versioning)
        ├── Capability / tool interop  → MCP
        └── Agent ↔ agent interop      → A2A

NOT a maturity ladder: MCP → A2A → Multi-Agent
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Connectivity vs interoperability | Network path ≠ shared meaning/behavior |
| Schema match vs semantic compatibility | Same fields, different meanings |
| Discovery vs trust/authorization | Found ≠ permitted |
| MCP vs A2A | Capability boundary vs agent-system boundary |
| A2A vs multi-agent design (AGT-09) | Can talk ≠ should be multi-agent |
| Tool contracts (AGT-03) vs protocol interop | Local tool use ≠ ecosystem protocol exposure |
| Protocol identity/authz vs AGT-11 safety | Interface trust ≠ full safety strategy |
| Protocol layer vs PROD/ENT | Interop contracts ≠ infra ops / enterprise governance |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Standardized protocol (MCP/A2A) | Shared discovery/contracts across implementations | Complexity vs narrow direct API |
| Direct API | Simpler for known, owned integrations | Custom glue; weaker ecosystem interop |
| Broad capability exposure | Flexibility | Larger attack/blast surface; policy burden |
| Strict versioning / evolution | Safer upgrades | Migration cost; coexistence burden |

## Failure Modes

- Treating discovery as authorization
- Version-compatible but semantically incompatible peers
- Context leakage across trust boundaries
- Assuming A2A implies multi-agent is required
- Replacing underlying service APIs mentally with “the protocol” (APIs often remain underneath)

## Interview Traps

- “MCP is agent-to-agent”
- “MCP → A2A → multi-agent maturity”
- Protocol trivia without contract/boundary reasoning
- Confusing AGT-03 tool invocation with AGT-08 interop design

## High-Value Interview Questions

1. Agent needs external tools, not another agent—what boundary?
2. When prefer direct API over a protocol?
3. Why doesn’t A2A force a multi-agent architecture?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Interop foundations | [`docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/01-Agent-Capability-Interfaces-and-Interoperability.md`](../../../docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/01-Agent-Capability-Interfaces-and-Interoperability.md) | Compressed |
| MCP | [`docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/02-Model-Context-Protocol-MCP-and-Tool-Interoperability.md`](../../../docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/02-Model-Context-Protocol-MCP-and-Tool-Interoperability.md) | Compressed |
| A2A | [`docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/03-Agent-to-Agent-Interoperability-and-A2A.md`](../../../docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/03-Agent-to-Agent-Interoperability-and-A2A.md) | Compressed |
| Boundaries | [`docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/Readme.md`](../../../docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/Readme.md) | Boundaries |

## Notes

- Multi-agent architecture → AGT-09. Evaluation → AGT-10. Broader safety → AGT-11. Ops/governance → PROD/ENT.
