---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - AGT-09.01
  - AGT-09.02
  - AGT-09.03
  - AGT-09.README
concepts_recalled:
  - Single-agent vs multi-agent architecture
  - Delegation, supervision, and coordination
  - Multi-agent state, communication, failure, and termination
---

# Cheatsheet — AGT-09 Multi-Agent Systems

> **Mode:** compress · Does **not** own agent-to-agent protocol design (AGT-08 / A2A), durable workflow mechanics (AGT-06), or safety strategy (AGT-11)

## Chapter

`AGT-09` — Multi-Agent Systems

## Core Definition

- **Multi-agent system:** multiple agents with distinct responsibilities cooperating toward a goal.
- **Delegation:** assigning a responsibility, with a contract (responsibility, context, expected result, completion criteria, failure handling).
- **Supervision:** checking that delegated work is progressing and acceptable.
- **Coordination:** keeping independent responsibilities aligned (sequencing, dependencies, handoffs, aggregation, conflicts).

## Mental Model / Execution Flow

```text
Goal → split by responsibility → delegate (contract) → agents execute
  → supervise → aggregate / resolve conflicts → complete → terminate
Core test: architectural benefit must justify coordination cost.
```

```text
Local state → shared state → coordination state
Sent → delivered → processed → accepted → completed
```

**Boundary:** AGT-09 owns *why and how multiple agents divide and coordinate work*. AGT-08 (A2A) owns the interoperability protocol agents use to talk across boundaries. Multi-agent design does not require any particular protocol.

## Key Distinctions

| Keep separate | Why |
|---|---|
| Multi-agent architecture vs A2A protocol | Division of responsibility ≠ wire interoperability (AGT-08) |
| Delegation vs supervision vs coordination | Assign vs monitor vs align |
| Timeout vs proof of failure | Agent may be slow, not dead |
| Completion vs termination | Work done ≠ system stopped cleanly |
| Shared visibility vs shared ownership | Seeing state ≠ owning it |
| Deadlock vs livelock | Stuck waiting vs busy without progress |
| Specialization vs artificial splitting | Justified by independence, not novelty |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Add specialists | Isolation, clearer ownership | Communication and context-transfer cost |
| Hierarchical supervisor | Central control | Coordinator bottleneck |
| Peer-to-peer | Flexibility | Hidden coupling, conflict |
| Parallel specialists | Throughput | Aggregation and conflict complexity |
| Single agent | Simpler debugging | May overload one responsibility |

## Failure Modes

- Agent explosion; artificial specialization
- Circular delegation / delegation loops
- Excessive handoffs and repeated context transfer
- Blind retry of failed delegate
- Shared-state chaos; stale shared state
- Failure propagating across agents
- Unbounded spawning; no termination condition
- Consensus everywhere

## Interview Traps

- “More agents = better”
- “Multi-agent requires A2A”
- “Timeout means the other agent failed”
- Re-teaching protocol details from AGT-08

## High-Value Interview Questions

1. When is multi-agent justified over single-agent?
2. What belongs in a delegation contract?
3. How do you terminate a multi-agent system safely?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Single vs multi-agent | [`docs/05-AGT/AGT-09-Multi-Agent-Systems/01-Single-Agent-vs-Multi-Agent-Architecture.md`](../../../docs/05-AGT/AGT-09-Multi-Agent-Systems/01-Single-Agent-vs-Multi-Agent-Architecture.md) | Compressed |
| Delegation / coordination | [`docs/05-AGT/AGT-09-Multi-Agent-Systems/02-Delegation-Supervision-and-Agent-Coordination.md`](../../../docs/05-AGT/AGT-09-Multi-Agent-Systems/02-Delegation-Supervision-and-Agent-Coordination.md) | Compressed |
| State / failure / termination | [`docs/05-AGT/AGT-09-Multi-Agent-Systems/03-Multi-Agent-State-Communication-Failure-and-Termination.md`](../../../docs/05-AGT/AGT-09-Multi-Agent-Systems/03-Multi-Agent-State-Communication-Failure-and-Termination.md) | Compressed |
| Boundaries | [`docs/05-AGT/AGT-09-Multi-Agent-Systems/Readme.md`](../../../docs/05-AGT/AGT-09-Multi-Agent-Systems/Readme.md) | Boundaries |

## Notes

- Foundations → AGT-01. Runtime → AGT-02. Workflows → AGT-06. Approvals → AGT-07. Protocols/A2A → AGT-08. Eval → AGT-10. Safety → AGT-11. Synthesis → AGT-12.
