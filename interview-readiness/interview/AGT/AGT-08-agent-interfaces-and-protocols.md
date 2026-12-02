---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-08.01
  - AGT-08.02
  - AGT-08.03
  - AGT-08.README
concepts_tested:
  - Capability interfaces and interoperability
  - MCP tool interoperability
  - A2A agent-to-agent interoperability
---

# Interview Set — Agent Interfaces, MCP & A2A (AGT-08)

> **Mode:** test · Canonical teaching remains in AGT-08  
> Not multi-agent architecture (AGT-09), not tool-contract depth (AGT-03), not safety program (AGT-11).

## Source Note

- **Adapted / deepened** from AGT-08 interview sections.
- **New IR framing** for protocol selection and anti-maturity-ladder traps.

---

## Q1 — Definition

### Question
What is interoperability, and how does it differ from mere connectivity?

### Expected Answer
Interoperability means independently bounded systems communicate and behave correctly through compatible interfaces, contracts, and semantics. Connectivity (network reachability) is necessary but insufficient—systems must also agree on meaning, behavior, identity, and relevant security boundaries.

### What the Interviewer Is Testing
Interop vs plumbing.

### Common Weak Answer
“If they can HTTP each other, they’re interoperable.”

### Canonical Lesson
- ID: `AGT-08.01`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/01-Agent-Capability-Interfaces-and-Interoperability.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why are interface contracts important for independently developed systems?

### Expected Answer
Contracts encode shared expectations for structure and behavior (inputs, outputs, errors, semantics), reducing ambiguity and allowing implementations to evolve independently. Without contracts, integrations depend on implicit assumptions that break under change.

### What the Interviewer Is Testing
Contract motivation.

### Common Weak Answer
“Contracts are just documentation.”

### Canonical Lesson
- ID: `AGT-08.01`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/01-Agent-Capability-Interfaces-and-Interoperability.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Definition

### Question
Is MCP an agent-to-agent protocol? What problem does it primarily address?

### Expected Answer
No. MCP addresses capability/tool interoperability between an AI application/agent and externally exposed capabilities (tools/resources/prompts-style exposure). Agent-to-agent interoperability is the focus of A2A.

### What the Interviewer Is Testing
MCP vs A2A participant boundary.

### Common Weak Answer
“MCP connects agents to agents.”

### Canonical Lesson
- ID: `AGT-08.02`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/02-Model-Context-Protocol-MCP-and-Tool-Interoperability.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q4 — Scenario

### Question
An enterprise agent needs access to external tools but does not need another autonomous agent. What interoperability boundary would you design, and why?

### Expected Answer
Design a capability/tool interoperability boundary (MCP-style or equivalent protocol/direct capability interface): expose discoverable, contracted capabilities to the agent/application. Do not introduce A2A or multi-agent architecture unless independent agent systems must collaborate. Tool invocation mechanics still rest on AGT-03 contracts locally.

### What the Interviewer Is Testing
Fit-for-purpose boundary selection.

### Common Weak Answer
“Stand up A2A and multiple agents for tools.”

### Canonical Lesson
- ID: `AGT-08.02` / `AGT-08.README`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/02-Model-Context-Protocol-MCP-and-Tool-Interoperability.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q5 — Trade-off

### Question
When would you prefer a direct API over a standardized interoperability protocol?

### Expected Answer
Prefer a direct API when the integration is narrow, participants are known/coordinated, and ecosystem discovery isn’t needed—protocol complexity isn’t justified. Prefer a standardized protocol when independent implementations, discovery, or broader interoperability matter.

### What the Interviewer Is Testing
Protocol selection restraint.

### Common Weak Answer
“Always use the newest protocol standard.”

### Canonical Lesson
- ID: `AGT-08.01`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/01-Agent-Capability-Interfaces-and-Interoperability.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q6 — Why

### Question
Does capability discovery imply trust or authorization?

### Expected Answer
No. Discovery reveals advertised capabilities; trust and permission require separate identity, authentication, authorization, provenance, policy, and validation. Treating discovery as permission expands blast radius.

### What the Interviewer Is Testing
Discovery ≠ authorization.

### Common Weak Answer
“If it’s listed, the agent can call it.”

### Canonical Lesson
- ID: `AGT-08.01`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/01-Agent-Capability-Interfaces-and-Interoperability.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q7 — Failure Analysis

### Question
If two MCP implementations share a protocol version, are they guaranteed interoperable? What failure mode remains?

### Expected Answer
No. Version compatibility ≠ semantic compatibility. Peers may accept the same fields while disagreeing on meaning/behavior (e.g., status values). Diagnose with contract tests and explicit semantics—not version strings alone.

### What the Interviewer Is Testing
Semantic incompatibility awareness.

### Common Weak Answer
“Same version means it works.”

### Canonical Lesson
- ID: `AGT-08.02`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/02-Model-Context-Protocol-MCP-and-Tool-Interoperability.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q8 — Architecture

### Question
Does adopting A2A mean you must design a multi-agent architecture?

### Expected Answer
No. A2A is an interoperability mechanism for independent agent systems to communicate. Whether the product *should* be multi-agent is an AGT-09 architecture decision. You can have A2A available without concluding multi-agent is required—and multi-agent design needs more than a protocol.

### What the Interviewer Is Testing
AGT-08 ↔ AGT-09 boundary; anti-maturity ladder.

### Common Weak Answer
“A2A means we’re multi-agent now.”

### Canonical Lesson
- ID: `AGT-08.03` / `AGT-08.README`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/03-Agent-to-Agent-Interoperability-and-A2A.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q9 — Scenario

### Question
Two product teams each run an autonomous support agent that must hand off a case with identity and status. Which AGT-08 pattern applies, and what must the contract cover beyond “send a message”?

### Expected Answer
Agent-to-agent interoperability (A2A-style): discovery/identity, structured task/message semantics, responses/status, context exchange, async behavior, and trust boundaries. “Send a message” without contracts invites semantic drift. Multi-agent coordination patterns beyond interop remain AGT-09.

### What the Interviewer Is Testing
When A2A is the right boundary.

### Common Weak Answer
“Expose both as MCP tools to each other.”

### Canonical Lesson
- ID: `AGT-08.03`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/03-Agent-to-Agent-Interoperability-and-A2A.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q10 — How

### Question
How would you handle protocol version incompatibility between peers?

### Expected Answer
Identify supported versions and any compatibility mode; then negotiate, operate backward-compatibly, coexist versions, migrate, or upgrade in a controlled way. Strategy depends on protocol guarantees—don’t silently assume forward compatibility.

### What the Interviewer Is Testing
Evolution/compatibility engineering.

### Common Weak Answer
“Force everyone onto latest tonight.”

### Canonical Lesson
- ID: `AGT-08.01`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/01-Agent-Capability-Interfaces-and-Interoperability.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q11 — Distinctions

### Question
How do AGT-03 tool contracts and AGT-08 interoperability protocols differ in the question they answer?

### Expected Answer
AGT-03: how an agent defines, selects, invokes, and handles a tool/action at the action boundary. AGT-08: how capabilities/systems expose and consume capabilities through interoperable interfaces/protocols across system boundaries. You still need local contracts; protocols don’t replace tool engineering—or automatically require A2A.

### What the Interviewer Is Testing
AGT-03 ↔ AGT-08 clarity.

### Common Weak Answer
Treating MCP as a substitute for tool contracts.

### Canonical Lesson
- ID: `AGT-08.README`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q12 — Failure Analysis

### Question
Why is schema compatibility alone insufficient for interoperability?

### Expected Answer
Systems can share schemas while interpreting fields/operations differently (semantic incompatibility). Behavioral expectations, identity/authz, and error semantics must also align. Schema match can hide production-breaking disagreements.

### What the Interviewer Is Testing
Structural vs semantic compatibility.

### Common Weak Answer
“OpenAPI match means done.”

### Canonical Lesson
- ID: `AGT-08.01`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/01-Agent-Capability-Interfaces-and-Interoperability.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q13 — Architecture / Boundary

### Question
Where do identity/authorization concerns in AGT-08 stop, and when do you point to AGT-11, PROD, or ENT instead?

### Expected Answer
AGT-08 covers protocol/interface-level identity, authn/authz boundaries, capability exposure, message validation, compatibility, and protocol failures. Broader agent safety/containment/recovery → AGT-11. Infrastructure/ops security → PROD. Enterprise governance/compliance/org access policy → ENT. Don’t absorb those into an MCP/A2A cheatsheet answer.

### What the Interviewer Is Testing
Layered ownership under security questions.

### Common Weak Answer
Turning AGT-08 into a full enterprise security curriculum.

### Canonical Lesson
- ID: `AGT-08.README`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q14 — Why

### Question
Does MCP replace underlying REST/service APIs?

### Expected Answer
No. Existing APIs often remain underneath an MCP server. MCP adds a standardized capability interoperability boundary rather than deleting the underlying service interfaces.

### What the Interviewer Is Testing
Protocol layering realism.

### Common Weak Answer
“MCP replaces all APIs.”

### Canonical Lesson
- ID: `AGT-08.02`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/02-Model-Context-Protocol-MCP-and-Tool-Interoperability.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q15 — Scenario

### Question
A teammate proposes the roadmap “adopt MCP, then A2A, then multi-agent” as maturity stages. How do you correct this?

### Expected Answer
Reject the ladder. Interoperability fundamentals branch into capability interop (MCP) and agent-to-agent interop (A2A) as different participant boundaries—not sequential maturity. Multi-agent architecture is a separate AGT-09 decision. Choose each based on need, not fashion progression.

### What the Interviewer Is Testing
Curriculum’s explicit anti-pattern.

### Common Weak Answer
Agreeing the ladder is best practice.

### Canonical Lesson
- ID: `AGT-08.README`
- Path: `docs/05-AGT/AGT-08-Agent-Interfaces-and-Protocols/Readme.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`
