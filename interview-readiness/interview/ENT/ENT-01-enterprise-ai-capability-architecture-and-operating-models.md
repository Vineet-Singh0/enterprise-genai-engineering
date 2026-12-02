---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENT-01.01
  - ENT-01.02
  - ENT-01.03
  - ENT-01.README
concepts_tested:
  - Enterprise AI capabilities and architectural boundaries
  - Centralized federated and hybrid operating models
  - Architecture principles trade-offs and decisions
---

# Interview Set — Enterprise AI Capability Architecture & Operating Models (ENT-01)

> **Mode:** test · Canonical teaching remains in ENT-01  
> Governance (ENT-02), integration (ENT-06), providers/economics (ENT-07/08) referenced only.

## Source Note

- Adapted from ENT-01 boundary/decision themes.
- Scenario reasoning prioritized at mid/senior levels.

---

## Q1 — Definition

### Question
What is an enterprise AI capability, and how does it differ from an AI application or technical component?

### Expected Answer
An enterprise AI **capability** is an organizational ability to deliver defined AI outcomes with clear boundaries, ownership, and consumers—not merely a deployed model or API. Applications realize or consume capabilities; products package them for users; components (models, indexes, services) are implementation pieces inside the capability. Mixing these grains causes wrong reuse decisions (sharing a component as if it were a capability), unclear ownership, and brittle architecture. A common misconception is “we have a capability because the model endpoint exists.” Decide grain by what outcomes, boundaries, and owners must be stable for the enterprise—then place apps and components underneath that contract.

### What the Interviewer Is Testing
Capability grain.

### Common Weak Answer
“Capability means we deployed a model API.”

### Canonical Lesson
- ID: `ENT-01.01`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why do poorly defined capability and architectural boundaries create enterprise problems?

### Expected Answer
Poorly defined capability and architectural boundaries create overlapping ownership, hidden coupling, duplicated platforms, and blame gaps when failures cross teams. Boundaries answer what belongs inside, what is shared versus domain-specific, where interfaces sit, and where responsibility changes. Without them, every change becomes a negotiation and every outage becomes an argument. The trade-off is that over-drawn boundaries slow legitimate collaboration, while under-drawn ones make “shared” mean “nobody owns it.” A misconception is that boundaries are org-chart bureaucracy rather than architecture contracts. Decide boundaries from consumers, change frequency, and failure domains—not from slogans about platforms or autonomy.

### What the Interviewer Is Testing
Boundary necessity.

### Common Weak Answer
“Boundaries are org-chart bureaucracy.”

### Canonical Lesson
- ID: `ENT-01.01`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Comparison

### Question
When would a shared AI capability be preferable to a domain-specific one, and when is the reverse true?

### Expected Answer
Prefer a **shared** AI capability when multiple domains have similar needs and the value of reuse, consistency, and specialized central expertise outweighs local fit costs. Prefer **domain-specific** when workflows, data sensitivity, latency, or optimization goals diverge enough that forced sharing creates coupling, queue bottlenecks, or poor product fit. The mechanism is matching capability grain to consumer similarity and change coupling—not maximizing centralization. Boundary: shared ownership of the capability does not erase domain ownership of how it is used. Misconception: “everything should be a shared platform.” Decide from consumers, interface stability, and tolerance for shared failure domains—document what remains domain-owned.

### What the Interviewer Is Testing
Shared vs domain judgment.

### Common Weak Answer
“Everything should be a shared platform.”

### Canonical Lesson
- ID: `ENT-01.01`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q4 — Trade-off

### Question
Compare centralized, federated, and hybrid AI operating models: what does each optimize, and what fails if chosen blindly?

### Expected Answer
**Centralized** operating models optimize standardization, reuse, and control, but risk bottlenecks and poor domain fit when every change waits on one team. **Federated** models optimize autonomy and speed, but risk fragmentation, duplicated stacks, and uneven quality without shared contracts. **Hybrid** seeks shared platforms with domain ownership of local capabilities—and fails when seams, decision authority, and exception paths stay ambiguous. The mechanism is distributing who builds, who owns outcomes, and who can decide at the edge. Misconception: “large enterprises must be centralized.” Select from scarce expertise, need for consistency, domain diversity, and delivery latency—make hybrid seams explicit if you choose that path.

### What the Interviewer Is Testing
Operating-model conditions.

### Common Weak Answer
“Large enterprises must be centralized.”

### Canonical Lesson
- ID: `ENT-01.02`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/02-Centralized-Federated-and-Hybrid-AI-Operating-Models.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q5 — Scenario

### Question
An enterprise wants one centralized AI platform for every business unit. What architectural and operating-model questions would you ask before approving that design?

### Expected Answer
Before approving “one platform for every unit,” interrogate structure and operating-model fitness: which capabilities are truly shared versus domain-specific; how much unit needs diverge; who owns platform versus domain responsibilities; what standardization costs local optimization; what coupling and shared failure domains appear; and how exceptions are handled. Do not approve on branding alone. Trade-off: central platforms buy consistency at the cost of edge autonomy unless seams are designed. Misconception: centralization is automatically enterprise best practice. Decision: approve only when shared needs dominate and ownership/exception paths are clear. Governance approvals live in ENT-02—keep this answer on architecture and ops-model fit.

### What the Interviewer Is Testing
Pre-approval architecture interrogation.

### Common Weak Answer
Immediately endorsing centralization as enterprise best practice.

### Canonical Lesson
- ID: `ENT-01.02` / `ENT-01.01`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/02-Centralized-Federated-and-Hybrid-AI-Operating-Models.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q6 — Definition

### Question
How do architecture principles, rules, and constraints differ when defending an enterprise AI design?

### Expected Answer
**Principles** guide judgment when options are open; **rules** are more prescriptive norms the enterprise expects teams to follow; **constraints** are hard limits (regulatory, capacity, contractual, dependency) that remove options. Defensible architecture cites which of these apply, which options were considered, and why the chosen path fits—without elevating preferences into fake constraints. Trade-off: too many rules calcify design; too few leave decisions unreviewable. Misconception: using “principle,” “rule,” and “constraint” interchangeably. Decision: classify each force explicitly, then show how the design satisfies constraints, respects rules, and reflects principles under stated trade-offs.

### What the Interviewer Is Testing
Decision vocabulary.

### Common Weak Answer
Using “principle,” “rule,” and “constraint” interchangeably.

### Canonical Lesson
- ID: `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/03-Enterprise-AI-Architecture-Principles-Boundaries-and-Decisions.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q7 — How

### Question
How would you structure the defense of an enterprise AI architecture decision in an interview?

### Expected Answer
Structure the defense as: state the capability or problem; list credible options; name principles, constraints, and decision criteria; make trade-offs explicit (reuse vs coupling, standardization vs flexibility, central control vs autonomy); state the choice and its consequences; note what was deferred to other owners (governance ENT-02, integration ENT-06, providers ENT-07). The mechanism is comparable options under explicit criteria—not a single diagram. Trade-off: depth without absorbing neighbor chapters. Misconception: “we followed industry standard architecture.” Decision: prefer rationale and consequences over fashion, and show which criteria would reverse the choice.

### What the Interviewer Is Testing
Decision defense method.

### Common Weak Answer
“We followed industry standard architecture.”

### Canonical Lesson
- ID: `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/03-Enterprise-AI-Architecture-Principles-Boundaries-and-Decisions.md`

### Difficulty
`senior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q8 — Architecture / Boundary

### Question
How is an enterprise AI architecture decision different from an enterprise AI governance decision?

### Expected Answer
An **architecture** decision (ENT-01) decides what capabilities, components, boundaries, and relationships should exist and how work is operated across the enterprise. A **governance** decision (ENT-02) decides who is accountable, who holds decision rights, who approves, and how control persists over the lifecycle. They interact—architecture shapes what must be governed; governance constrains what architecture may ship—but they answer different questions. Trade-off: conflating them produces either ungoverned platforms or approval theater without structural clarity. Misconception: “governance is architecture with approvals.” Decision: defend structure and operating-model fit in ENT-01; hand accountability, approvals, and lifecycle control to ENT-02 without re-teaching that chapter.

### What the Interviewer Is Testing
ENT-01 ↔ ENT-02 boundary.

### Common Weak Answer
“Governance is architecture with approvals.”

### Canonical Lesson
- ID: `ENT-01.README`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/Readme.md`

### Difficulty
`mid`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q9 — Architecture / Boundary

### Question
Where does ENT-01 stop and ENT-06 begin when someone proposes “shared platforms, gateways, and control planes”?

### Expected Answer
ENT-01 may identify the **need** for shared capabilities and where they sit in the operating model (central, domain, or hybrid). ENT-06 owns enterprise integration depth: shared platform interfaces, interoperability, gateways, and Enterprise AI Control Architecture. Stop ENT-01 once capability placement and ownership seams are clear; do not expand into interface contracts, identity-context propagation, or control-plane design. Trade-off: naming “platform” in ENT-01 without ENT-06 leaves integration ownership ambiguous. Misconception: explaining Kubernetes or API gateways as ENT-01 content. Decision: use ENT-01 for what/where/who-operates at capability grain; hand how systems integrate and coordinate to ENT-06.

### What the Interviewer Is Testing
ENT-01 ↔ ENT-06 boundary.

### Common Weak Answer
Explaining Kubernetes control planes as ENT-01 content.

### Canonical Lesson
- ID: `ENT-01.README` / `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`

---

## Q10 — Failure Analysis

### Question
A “shared AI capability” becomes a bottleneck and domains build shadow stacks. What ENT-01 failure modes are plausible?

### Expected Answer
Plausible ENT-01 failure modes: over-centralization without hybrid seams; unclear shared versus domain boundaries; standardization that blocks legitimate local needs; missing operating-level decision authority at the edge. Domains build shadow stacks when the shared capability cannot meet local constraints at acceptable latency or fit. Trade-off: adding central headcount without fixing boundaries often enlarges the bottleneck. Misconception: “domains are non-compliant—force them onto the platform.” Decision: reassess which capabilities must be shared, which should be domain-owned, and where hybrid exception paths belong—then realign ownership before enforcing consolidation.

### What the Interviewer Is Testing
Operating-model failure diagnosis.

### Common Weak Answer
“Domains are non-compliant; force them onto the platform.”

### Canonical Lesson
- ID: `ENT-01.02`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/02-Centralized-Federated-and-Hybrid-AI-Operating-Models.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q11 — Scenario

### Question
Two options: (A) one enterprise embedding/search capability used by all products; (B) each product owns its retrieval stack. What ENT-01 criteria would you use—without redesigning RET algorithms?

### Expected Answer
Use ENT-01 criteria: compare shared reuse and consistency against domain-specific access patterns, data boundaries, and coupling; clarify the capability grain (enterprise search/embedding capability versus product UX); and note operating-model implications for who owns SLOs, change, and exceptions. Do not redesign RET algorithms or ANN tuning here—retrieval mechanics stay in RET. Provider lock-in implications may touch ENT-07; keep this answer on structure and ops trade-offs. Misconception: treating ANN/ranking debate as the architecture answer. Decision: choose shared when consumer needs and contracts are similar enough; choose product-owned stacks when domains diverge and shared failure domains are unacceptable.

### What the Interviewer Is Testing
Capability decision under AI-specific context without absorbing RET.

### Common Weak Answer
Deep ANN/ranking debate as the architecture answer.

### Canonical Lesson
- ID: `ENT-01.01` / `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/01-Enterprise-AI-Capabilities-and-Architectural-Boundaries.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q12 — Trade-off

### Question
Explain the trade-off between reuse and coupling in enterprise AI architecture decisions.

### Expected Answer
**Reuse** reduces duplication and concentrates scarce expertise; **coupling** means changes, outages, and version constraints in a shared capability ripple across consumers. Good architectural boundaries preserve intentional reuse while limiting accidental coupling—stable interfaces, clear ownership, and explicit versioning of shared contracts. Trade-off: maximizing reuse without bounding shared dependencies creates enterprise-wide blast radius. Misconception: “reuse is always good.” Decision: share where consumer needs and change rates align; keep domain-local what would force frequent cross-team negotiation or incompatible SLOs; state what coupling you accept and how you will contain it.

### What the Interviewer Is Testing
Reuse/coupling judgment.

### Common Weak Answer
“Reuse is always good.”

### Canonical Lesson
- ID: `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/03-Enterprise-AI-Architecture-Principles-Boundaries-and-Decisions.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q13 — Engineering Judgment

### Question
Why must an architecture decision state consequences, not only the chosen option?

### Expected Answer
Stating consequences reveals what was traded away (autonomy, speed, flexibility, local optimization) and what new dependencies, failure domains, and follow-on obligations appear. Without consequences, “decisions” are preferences dressed as architecture. Interview-quality defense shows awareness of impacts across teams and later ENT concerns (governance, integration, providers, economics) without re-teaching those chapters. Trade-off: consequence analysis adds rigor but must stay proportional to the decision. Misconception: listing a diagram or vendor pattern without impacts. Decision: always pair the chosen option with what it costs, what it unlocks, and which assumptions would force a revisit.

### What the Interviewer Is Testing
Consequence-aware architecture judgment.

### Common Weak Answer
Listing a diagram without impacts.

### Canonical Lesson
- ID: `ENT-01.03`
- Path: `docs/07-ENT/ENT-01-Enterprise-AI-Capability-Architecture-and-Operating-Models/03-Enterprise-AI-Architecture-Principles-Boundaries-and-Decisions.md`

### Difficulty
`mid`

### Tags
- type: `engineering-judgment`
- origin: `adapted-curriculum`
