---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENT-06.01
  - ENT-06.02
  - ENT-06.03
  - ENT-06.README
concepts_tested:
  - Enterprise AI integration patterns and system boundaries
  - AI platforms, shared services, gateways and Enterprise AI Control Architecture
  - Interoperability, identity-context propagation and enterprise interfaces
---

# Interview Set — Enterprise AI Integration & Platform Architecture (ENT-06)

> **Mode:** test · Canonical teaching remains in ENT-06  
> Capability architecture (ENT-01), authorization governance (ENT-04), providers (ENT-07), resilience (ENT-09), PROD referenced only.

## Source Note

- Adapted/deepened from ENT-06 lesson interview themes and platform-boundary reasoning.
- Scenarios are hypothetical; no vendor products; no fabricated metrics.

---

## Q1 — Definition

### Question
What does enterprise AI integration involve beyond connecting systems?

### Expected Answer
Enterprise AI integration is more than connectivity: it sets system and capability boundaries, ownership, coupling and dependency, interaction style, change propagation, and failure-domain implications. An integration decision determines who owns the boundary, how changes ripple, and how failures spread—so it is an architecture and ownership decision, not just an API call. Trade-off: “just connect” speed creates hidden coupling and unclear ownership. Misconception: “call the model API from the application.” Decision: design the boundary contract (ownership, interaction, failure domain) before wiring endpoints.

### What the Interviewer Is Testing
Integration as boundary and ownership reasoning.

### Common Weak Answer
“Call the model API from the application.”

### Canonical Lesson
- ID: `ENT-06.01`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/01-Enterprise-AI-Integration-Patterns-and-System-Boundaries.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Trade-off

### Question
When would you choose synchronous versus asynchronous or event-driven integration for an AI capability?

### Expected Answer
Choose **synchronous** integration for interactive, bounded-latency use where the caller needs the result now—accepting coupled availability/latency and cascade risk. Choose **asynchronous/event-driven** for long-running or high-volume work, decoupling producers from consumers at the cost of complexity and delayed visibility. Decide from interaction need, ownership, failure-domain tolerance, and change propagation—not preference. Broker implementation is out of scope. Trade-off: sync simplicity versus async isolation. Misconception: “event-driven is always more scalable.” Decision: match pattern to interaction and blast-radius tolerance, then document ownership of retries and failure handling.

### What the Interviewer Is Testing
Pattern choice justified by coupling and failure domains.

### Common Weak Answer
“Event-driven is always more scalable.”

### Canonical Lesson
- ID: `ENT-06.01`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/01-Enterprise-AI-Integration-Patterns-and-System-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q3 — Comparison

### Question
Compare embedding AI inside each application with offering it as a shared enterprise capability.

### Expected Answer
**Embedded** AI favors local fit, speed, and ownership but risks duplication, inconsistent controls, and drift. **Shared** enterprise capabilities favor reuse and consistent governance hooks but introduce coupling, a shared failure domain, platform bottleneck risk, and change-compatibility burden. Choose by reuse value, ownership clarity, domain specificity, and tolerance for coupling. Operating-model rationale is ENT-01; integration consequences are ENT-06. Trade-off: duplication versus shared blast radius. Misconception: “shared is always better.” Decision: share where reuse and control consistency dominate; keep embedded where domain context and failure isolation dominate.

### What the Interviewer Is Testing
Shared vs embedded with explicit consequences.

### Common Weak Answer
“Shared is always better—avoid duplication.”

### Canonical Lesson
- ID: `ENT-06.01`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/01-Enterprise-AI-Integration-Patterns-and-System-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q4 — Architecture / Boundary

### Question
What should an enterprise AI platform provide centrally, and what should remain with domains?

### Expected Answer
Centralize what yields enterprise-wide value: shared AI capabilities, common access, routing, governance and policy-enforcement integration points, usage controls and metering, capability registration, and tenant/domain boundaries. Keep domain-specific logic, context, and decisions with the domain. A strong platform has the clearest sustainable boundaries—not the most centralization. Centralization is a trade-off, not an objective. Trade-off: platform completeness versus domain agility. Misconception: “put everything AI-related in the platform team.” Decision: centralize shared control and reuse seams; federate domain decisions and context, and revisit as consumers diverge.

### What the Interviewer Is Testing
Platform/domain responsibility split.

### Common Weak Answer
“Put everything AI-related in the platform team.”

### Canonical Lesson
- ID: `ENT-06.02`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/02-AI-Platforms-Shared-Services-Gateways-and-Control-Planes.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q5 — Definition

### Question
What is Enterprise AI Control Architecture, and how does it differ from an infrastructure control plane?

### Expected Answer
**Enterprise AI Control Architecture** is enterprise-level coordination of identity context, policy integration, routing, governance, usage, capability registration, and shared AI capabilities across AI systems—it coordinates AI capabilities. An **infrastructure control plane** (for example container orchestration) manages workloads, resources, and desired state. Different problem, different abstraction level; names overlap but concepts do not. Trade-off: conflating them produces infra-centric “AI platforms” that miss governance hooks. Misconception: “it’s our Kubernetes control plane for AI.” Decision: design AI control concerns explicitly; reuse infra planes for workloads without treating them as Control Architecture.

### What the Interviewer Is Testing
The ENT-06 term and its disambiguation.

### Common Weak Answer
“It's our Kubernetes control plane for AI workloads.”

### Canonical Lesson
- ID: `ENT-06.02`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/02-AI-Platforms-Shared-Services-Gateways-and-Control-Planes.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — Comparison

### Question
How is an AI gateway different from the platform and from the Control Architecture?

### Expected Answer
An **AI gateway** is an architectural boundary through which AI requests or capabilities pass—an integration/control point, more than a reverse proxy. The **platform** is the broader set of reusable capabilities. **Control Architecture** is the coordination model across identity context, policy, routing, governance, usage, and registration; a gateway may implement parts of it. Treating the gateway as the whole platform leaves gaps in registration, governance hooks, and domain boundaries. Trade-off: gateway-centric designs look complete while missing platform seams. Misconception: “a gateway is just a proxy with rate limits.” Decision: place gateway as a control point inside a broader platform and Control Architecture.

### What the Interviewer Is Testing
Layered distinctions.

### Common Weak Answer
“A gateway is just a proxy with rate limits.”

### Canonical Lesson
- ID: `ENT-06.02`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/02-AI-Platforms-Shared-Services-Gateways-and-Control-Planes.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q7 — Scenario

### Question
Three business domains each call different model endpoints directly, and governance hooks are inconsistently applied. What platform/control architecture change would you consider, and what would you keep federated?

### Expected Answer
Introduce shared routing and policy-enforcement integration points (for example through a gateway), capability registration for discovery, usage controls/metering, and governance hooks so enforcement is uniform. Keep domain-specific prompts, workflows, and decisions federated, with explicit platform/domain responsibility boundaries—and weigh choke-point and bottleneck risk. Which providers to route to is ENT-07; authorization rules are ENT-04; metering analysis is ENT-08. Trade-off: uniformity versus platform bottleneck. Misconception: “mandate one provider and one team.” Decision: centralize control and discovery seams; leave domain logic federated under clear ownership.

### What the Interviewer Is Testing
Applied platform design with restraint.

### Common Weak Answer
“Mandate one provider and one team.”

### Canonical Lesson
- ID: `ENT-06.02`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/02-AI-Platforms-Shared-Services-Gateways-and-Control-Planes.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q8 — Trade-off

### Question
What are the risks of centralizing AI capabilities in a shared platform?

### Expected Answer
Centralizing AI capabilities gains reuse, consistent controls, and simpler governance integration, but risks platform bottleneck, coupling, expanded blast radius, domain friction and bypass, and pressure to evolve shared capabilities without breaking consumers. Mitigate with explicit boundaries, compatibility and evolution strategies, and federated options where local context dominates. Trade-off: centralization buys consistency at the cost of queue latency and shared failure domains unless seams and exceptions are designed. Misconception: “centralization removes duplication, so there is no downside.” Decision: centralize where reuse and control dominate; keep federated paths where local context or blast-radius limits demand it; state compatibility and ownership seams before forcing consolidation.

### What the Interviewer Is Testing
Balanced platform judgment.

### Common Weak Answer
“Centralization removes duplication, so there is no downside.”

### Canonical Lesson
- ID: `ENT-06.02`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/02-AI-Platforms-Shared-Services-Gateways-and-Control-Planes.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q9 — Why

### Question
Why is connectivity not the same as interoperability for AI capabilities?

### Expected Answer
Connectivity is not interoperability: systems can exchange messages yet misinterpret them. Interoperability needs shared meaning—an interface contract (inputs, outputs, semantics, errors, context, ownership, lifecycle), preserved identity/security context, trust assumptions, and compatible expectations. AI capabilities add behavioral compatibility concerns: outputs can change in meaning or quality while the schema stays intact. Trade-off: schema-only contracts understate behavioral break risk. Misconception: “we have a REST API, so we’re interoperable.” Decision: define semantic and behavioral contracts, version them, and test consumer impact—not only transport connectivity.

### What the Interviewer Is Testing
Semantic and behavioral interoperability.

### Common Weak Answer
“We have a REST API, so we're interoperable.”

### Canonical Lesson
- ID: `ENT-06.03`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/03-AI-Interoperability-Identity-Propagation-and-Enterprise-Interfaces.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q10 — Failure Analysis

### Question
An AI service passes requests downstream using its own service identity, and a downstream system grants broader access than the end user should have. What is the architectural failure, and who owns which part?

### Expected Answer
Identity and security context were not intentionally propagated (or were trusted blindly): original identity and immediate-caller identity were conflated across a trust boundary, so the downstream system authorized the AI service’s broader access. ENT-06 owns architecture for carrying and validating context across integration boundaries; ENT-04 owns authorization semantics and what is permitted. Trade-off: service-identity simplicity versus end-user entitlement fidelity. Misconception: “use OAuth tokens everywhere” without boundary design. Decision: define what context crosses each boundary, how it is verified, and how it is enforced.

### What the Interviewer Is Testing
ENT-04/ENT-06 split on identity propagation.

### Common Weak Answer
“Use OAuth tokens everywhere.”

### Canonical Lesson
- ID: `ENT-06.03`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/03-AI-Interoperability-Identity-Propagation-and-Enterprise-Interfaces.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q11 — Engineering Judgment

### Question
A shared AI capability changes its output behavior but keeps its schema. How should interface evolution be governed?

### Expected Answer
Treat semantic and behavioral changes as potentially breaking even when schema is unchanged. Version and communicate behavior expectations, define compatibility and deprecation policy, notify and test affected consumers, and account for lifecycle differences across independently evolving systems. Versioning alone does not guarantee compatibility. Whether the change needs governance reassessment is ENT-02. Trade-off: schema-only versioning lets behavioral breaks propagate silently across consumers. Misconception: “schema unchanged, so it’s not a breaking change.” Decision: version and communicate behavior contracts, run consumer notification and compatibility tests, and escalate to ENT-02 only when governance assumptions may also break.

### What the Interviewer Is Testing
Interface evolution beyond schema.

### Common Weak Answer
“Schema unchanged, so it's not a breaking change.”

### Canonical Lesson
- ID: `ENT-06.03`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/03-AI-Interoperability-Identity-Propagation-and-Enterprise-Interfaces.md`

### Difficulty
`senior`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`

---

## Q12 — Architecture / Boundary

### Question
How would you separate ENT-06 from ENT-01, ENT-04 and ENT-07 when presenting a platform design?

### Expected Answer
ENT-01 covers capability architecture and operating-model principles. ENT-06 covers integration boundaries, shared platform and Control Architecture, interoperability, and context propagation. ENT-04 covers authorization governance and semantics. ENT-07 covers which models/providers are strategically suitable; ENT-06 only supplies routing/integration mechanisms. Avoid Kubernetes, broker, or OAuth tutorials. Trade-off: one “platform design” that absorbs security and vendors fails ownership tests. Misconception: platform architecture covers security, vendors, and infrastructure in one answer. Decision: present integration and Control Architecture here; hand neighbors their questions without infra deep-dives.

### What the Interviewer Is Testing
Boundary discipline and Control Architecture ≠ infrastructure plane.

### Common Weak Answer
“Platform architecture covers security, vendors and infrastructure in one design.”

### Canonical Lesson
- ID: `ENT-06.README`
- Path: `docs/07-ENT/ENT-06-Enterprise-AI-Integration-and-Platform-Architecture/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`
