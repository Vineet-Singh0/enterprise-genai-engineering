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
Interoperability means independently bounded systems communicate and behave correctly through compatible interfaces, contracts, and semantics. Connectivity—network reachability—is necessary but insufficient: systems must also agree on meaning, behavior, identity, and relevant security boundaries. The mechanism is shared contracts plus compatible runtime behavior, not open ports. Trade-off: declaring interop from HTTP reachability alone ships plumbing that breaks when semantics, identity, or authz disagree under real calls.
Misconception: “if they can HTTP each other, they’re interoperable.” Decision cue: when assessing an integration, verify semantic and authz alignment in addition to transport; if only connectivity exists, you have plumbing, not interop.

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
Contracts encode shared expectations for structure and behavior—inputs, outputs, errors, and semantics—reducing ambiguity and allowing implementations to evolve independently. Without contracts, integrations depend on implicit assumptions that break under change. The trade-off of skipping contracts is faster first demos and fragile multi-team evolution.
Misconception: “contracts are just documentation.” Decision cue: treat contracts as testable agreements between producers and consumers; version and validate them rather than relying on tribal knowledge of “how the other service works.”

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
No. MCP addresses capability/tool interoperability between an AI application or agent and externally exposed capabilities—tools, resources, and related exposure patterns. Agent-to-agent interoperability is the focus of A2A. Confusing the participant boundary leads to the wrong protocol and architecture. Ownership: MCP-style tool/capability interop vs A2A agent-to-agent interop vs local tool contracts (AGT-03)—wrong participant boundary picks the wrong protocol.
Misconception: “MCP connects agents to agents.” Decision cue: if the peer is a capability provider, think MCP-style tool interop; if the peer is an independent agent system, think A2A—and keep local tool contracts in AGT-03 either way.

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
Design a capability/tool interoperability boundary—MCP-style or an equivalent protocol/direct capability interface—that exposes discoverable, contracted capabilities to the agent or application. Do not introduce A2A or multi-agent architecture unless independent agent systems must collaborate. Tool invocation mechanics still rest on AGT-03 contracts locally. Trade-off: introducing A2A/multi-agent for simple tool access adds coordination surface you do not need—match the boundary to capability participants (local contracts → AGT-03).
Misconception: “stand up A2A and multiple agents for tools.” Decision cue: match the boundary to participants—capability access does not require agent-to-agent collaboration.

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
Prefer a direct API when the integration is narrow, participants are known and coordinated, and ecosystem discovery is not needed—protocol complexity is not justified. Prefer a standardized protocol when independent implementations, discovery, or broader interoperability matter across teams or vendors. Trade-off: standardized protocols buy independent evolution and discovery at complexity cost; direct APIs stay thinner when participants are few and coordinated.
Misconception: “always use the newest protocol standard.” Decision cue: choose the thinnest interface that meets the participant and evolution needs; adopt MCP/A2A when those needs are real, not as fashion.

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
No. Discovery reveals advertised capabilities; trust and permission require separate identity, authentication, authorization, provenance, policy, and validation. The mechanism that keeps systems safe is a second gate after discovery—not assuming the catalog is a grant. Treating discovery as permission expands blast radius because “listed” becomes “callable.” Trade-off: treating discovery catalogs as grants expands blast radius; advertised ≠ authorized until identity/authz/policy gates run.
Misconception: “if it’s listed, the agent can call it.” Decision cue: filter discovered capabilities through authz before selection, and treat discovery catalogs as untrusted advertisements until validated.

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
No. Version compatibility is not semantic compatibility. Peers may accept the same fields while disagreeing on meaning or behavior—for example status values or side-effect expectations. Diagnose with contract tests and explicit semantics, not version strings alone. Trade-off: matching protocol versions looks green while semantic mismatches on status or side effects still break production—contract tests beat version strings.
Misconception: “same version means it works.” Decision cue: when interop fails despite matching versions, compare behavioral contracts and run cross-implementation tests on the disputed semantics.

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
No. A2A is an interoperability mechanism for independent agent systems to communicate. Whether the product *should* be multi-agent is an AGT-09 architecture decision. You can have A2A available without concluding multi-agent is required—and multi-agent design needs more than a protocol. Trade-off: adopting A2A without an AGT-09 multi-agent justification adds protocol surface without proving responsibility splits earn their coordination cost.
Misconception: “A2A means we’re multi-agent now.” Decision cue: separate protocol adoption from architecture justification; choose multi-agent only when responsibility splits earn their coordination cost.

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
Agent-to-agent interoperability (A2A-style) applies: discovery/identity, structured task/message semantics, responses/status, context exchange, async behavior, and trust boundaries. “Send a message” without contracts invites semantic drift. Multi-agent coordination patterns beyond interop remain AGT-09. Ownership: A2A-style contracts cover agent-to-agent handoff semantics; multi-agent coordination patterns beyond interop stay in AGT-09; MCP is for capability exposure, not agent-as-tool theater.
Misconception: expose both agents as MCP tools to each other. Decision cue: if both peers are autonomous agent systems handing off work, design A2A contracts; keep MCP for capability exposure, not for pretending agents are tools.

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
Identify supported versions and any compatibility mode; then negotiate, operate backward-compatibly, coexist versions, migrate, or upgrade in a controlled way. Strategy depends on protocol guarantees—don’t silently assume forward compatibility. The trade-off of forced upgrades is breakage; the trade-off of endless dual-support is cost—so publish matrices and migrate deliberately.
Misconception: “force everyone onto latest tonight.” Decision cue: publish compatibility matrices, detect peer versions at handshake, and choose a controlled migration path rather than hoping versions “mostly work.”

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
AGT-03 answers how an agent defines, selects, invokes, and handles a tool/action at the action boundary. AGT-08 answers how capabilities and systems expose and consume capabilities through interoperable interfaces/protocols across system boundaries. You still need local contracts; protocols don’t replace tool engineering—or automatically require A2A. Ownership: AGT-03 owns local tool/action contracts; AGT-08 owns cross-boundary exposure/protocols—MCP does not replace tool engineering.
Misconception: treating MCP as a substitute for tool contracts. Decision cue: design solid AGT-03 contracts first; add AGT-08 when cross-host discovery and standardized exposure are required.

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
Systems can share schemas while interpreting fields and operations differently—semantic incompatibility. Behavioral expectations, identity/authz, and error semantics must also align. Schema match can hide production-breaking disagreements that only appear under real side effects. Trade-off: OpenAPI/schema match can hide divergent field meaning, errors, and side-effect expectations that only appear when effects land.
Misconception: “OpenAPI match means done.” Decision cue: complement schema checks with behavioral contract tests and explicit semantics for status, errors, and side effects before declaring interop complete.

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
AGT-08 covers protocol/interface-level identity, authn/authz boundaries, capability exposure, message validation, compatibility, and protocol failures. Broader agent safety, containment, and recovery → AGT-11. Infrastructure/ops security → PROD. Enterprise governance, compliance, and org access policy → ENT. Don’t absorb those into an MCP/A2A cheatsheet answer. Ownership: stay at protocol/interface identity and validation here; system safety → AGT-11, platform security → PROD, enterprise IAM/governance → ENT.
Misconception: turning AGT-08 into a full enterprise security curriculum. Decision cue: stay at the interface/protocol layer here; hand off when the question becomes system safety, platform hardening, or enterprise IAM governance.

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
No. Existing APIs often remain underneath an MCP server. MCP adds a standardized capability interoperability boundary for agents/applications rather than deleting the underlying service interfaces. The mechanism is layering: MCP adapts and exposes; services still implement. Trade-off: treating MCP as a full API replacement abandons underlying service contracts and reliability; keep services as implementation, MCP as exposure/interop.
Misconception: “MCP replaces all APIs.” Decision cue: keep owning the underlying service contracts and reliability; treat MCP as an exposure/interop layer on top when agent hosts need standardized discovery and invocation.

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
Reject the ladder. Interoperability fundamentals branch into capability interop (MCP) and agent-to-agent interop (A2A) as different participant boundaries—not sequential maturity. Multi-agent architecture is a separate AGT-09 decision. Choose each based on need, not fashion progression. Trade-off: a maturity ladder (MCP→A2A→multi-agent) invents false sequence; choose participant boundaries and responsibility splits by need, with multi-agent justified in AGT-09.
Misconception: agreeing the ladder is best practice. Decision cue: ask which participant boundary and which responsibility split are required now; adopt only the interfaces and architecture that those answers justify.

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
