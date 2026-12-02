---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENG-03.01
  - ENG-03.02
  - ENG-03.03
  - ENG-03.04
  - ENG-03.05
  - ENG-03.06
  - ENG-03.07
  - ENG-03.08
  - ENG-03.09
  - ENG-03.10
  - ENG-03.README
concepts_tested:
  - Quality attributes and design principles
  - Separation of concerns coupling and cohesion
  - SOLID and dependency injection
  - Layered and clean architecture and design patterns
  - Refactoring and technical debt
---

# Interview Set — Software Engineering Principles (ENG-03)

> **Mode:** test · Canonical teaching remains in ENG-03  
> Testing practice (ENG-08), Git workflow (ENG-04), and production/enterprise architecture (PROD/ENT) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from ENG-03 lesson interview sections.
- **New IR framing** for trade-off defense, over-engineering, and debt prioritization.

---

## Q1 — Trade-off

### Question
Why are software quality attributes described as trade-offs rather than a checklist to maximize?

### Expected Answer
Quality attributes conflict under real constraints: pushing latency can harm readability; extreme flexibility can destroy simplicity; strong security controls can slow delivery. Engineers prioritize from the system’s actual requirements and stakeholders, then explicitly justify what they deprioritize. “Maximize all of them” is not a design—it hides the hard choices. Misconception: listing scalable, secure, fast, and maintainable as if they were free and simultaneous. Boundary: production SLOs and enterprise architecture deepen elsewhere (PROD/ENT); ENG-03 owns the judgment frame. Decision: name the top attributes for this context, state the accepted sacrifices, and revisit when requirements change.

### What the Interviewer Is Testing
Explicit trade-off reasoning.

### Common Weak Answer
“A good system is scalable, secure, fast, and maintainable.”

### Canonical Lesson
- ID: `ENG-03.01`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/01-Software-Quality-Attributes.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q2 — Comparison

### Question
What do DRY, KISS, and YAGNI each guard against, and when can they conflict?

### Expected Answer
DRY guards against duplicated knowledge that must change together; KISS against needless complexity; YAGNI against speculative features and abstractions. They conflict when “removing duplication” invents a heavy generic layer that violates KISS/YAGNI, or when two similar-looking paths have different reasons to change and should stay separate (accidental similarity ≠ shared knowledge). Misconception: expanding the acronyms and stopping, or treating DRY as “never repeat a line.” Decision: ask whether duplication is knowledge duplication, whether complexity buys a present requirement, and whether the abstraction has more than one real use case today.

### What the Interviewer Is Testing
Principle awareness with judgment.

### Common Weak Answer
Expanding the acronyms and stopping.

### Canonical Lesson
- ID: `ENG-03.02`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/02-Software-Design-Principles.md`

### Difficulty
`junior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q3 — Definition

### Question
Distinguish separation of concerns from abstraction.

### Expected Answer
Separation of concerns partitions a system so distinct responsibilities live in distinct units—e.g., parsing vs policy vs persistence—so each can change for its own reasons. Abstraction exposes a simpler interface while hiding implementation detail, reducing what callers must know. They reinforce each other (a concern often presents an abstract boundary) but are not the same: one is about how you slice responsibility, the other about what you expose. Misconception: “both mean splitting code into classes.” Decision: when a change is painful, ask whether concerns are mixed or whether the interface leaks internals—and fix the matching problem.

### What the Interviewer Is Testing
Conceptual precision.

### Common Weak Answer
“Both mean splitting code into classes.”

### Canonical Lesson
- ID: `ENG-03.03`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/03-Separation-of-Concerns-and-Abstraction.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q4 — Why

### Question
Why does high coupling make change risky, and how do you tell cohesion is low?

### Expected Answer
High coupling means units depend on each other’s internals or concrete details, so a local change ripples, tests cannot isolate the unit, and regressions spread. Low cohesion shows when a module juggles unrelated responsibilities, carries vague names like “utils” or “manager,” or changes for many unrelated reasons. Coupling and cohesion are evaluation tools, not slogans. Misconception: “coupling bad, cohesion good” without observables. Decision: before a risky change, map dependencies and reasons-to-change; split low-cohesion modules and depend on narrower interfaces where ripple risk is highest.

### What the Interviewer Is Testing
Applying coupling/cohesion as evaluation tools.

### Common Weak Answer
“Coupling is bad, cohesion is good.”

### Canonical Lesson
- ID: `ENG-03.04`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/04-Coupling-and-Cohesion.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q5 — Scenario

### Question
A class creates its own database client, applies business rules, formats responses, and sends emails. How would you analyze and improve it?

### Expected Answer
The class mixes multiple reasons to change—persistence, domain rules, presentation, notification—violating SRP and coupling policy to infrastructure, which blocks focused tests. Separate responsibilities, depend on abstractions for persistence and notification, and inject those collaborators. Improve incrementally under tests; introduce only abstractions that unlock a real change or isolation need. Misconception: immediately splitting into ten classes and interfaces for everything. Boundary: DI mechanics deepen in ENG-03.06; test tooling is ENG-08. Decision: extract the hardest-to-test seam first (usually I/O), keep the domain pure, and stop when further layers do not buy changeability.

### What the Interviewer Is Testing
Applying principles to concrete code without over-engineering.

### Common Weak Answer
“Split it into ten classes with interfaces for everything.”

### Canonical Lesson
- ID: `ENG-03.05` / `ENG-03.06`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/05-SOLID-Principles.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q6 — Comparison

### Question
How do the Liskov Substitution Principle and the Open/Closed Principle relate, and what is a typical LSP violation?

### Expected Answer
OCP aims to extend behavior without modifying trusted existing code, usually by plugging in new implementations behind a stable abstraction. LSP ensures subtypes can replace their base type without breaking callers’ behavioral expectations; without LSP, “extensions” shatter OCP-style designs because callers cannot trust substitutions. Typical LSP violations: a subclass that throws on an inherited method, strengthens preconditions, or weakens postconditions. Misconception: reciting the two definitions with no link. Decision: before adding a subtype for extension, check whether existing clients’ assumptions still hold; if not, redesign the abstraction rather than force inheritance.

### What the Interviewer Is Testing
Depth on SOLID relationships.

### Common Weak Answer
Reciting the definitions separately with no link.

### Canonical Lesson
- ID: `ENG-03.05`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/05-SOLID-Principles.md`

### Difficulty
`senior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q7 — Comparison

### Question
What is the difference between dependency injection and the dependency inversion principle?

### Expected Answer
Dependency inversion is a design principle: high-level policy should depend on abstractions, not on concrete low-level details. Dependency injection is a construction technique: a component receives its collaborators from outside rather than creating them. DI can help implement DIP but does not guarantee it—you can inject concrete classes and still invert nothing. A DI container is optional wiring, not the principle. Misconception: treating DI and DIP as synonyms. Decision: first define abstractions that policy owns; then inject implementations at the composition root. Reach for a container only when manual wiring becomes error-prone.

### What the Interviewer Is Testing
Commonly confused terminology.

### Common Weak Answer
“They’re the same thing.”

### Canonical Lesson
- ID: `ENG-03.05` / `ENG-03.06`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/06-Dependency-Injection.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q8 — Why

### Question
How does dependency injection improve testability, and what costs does it introduce?

### Expected Answer
When collaborators are injected, tests can supply doubles instead of real databases, networks, or clocks, so units exercise policy in isolation and fail for clear reasons. Costs include more explicit wiring, indirection, and—if overused or driven by a heavy container—opaque object graphs that are hard to navigate. Misconception: “DI always makes everything better.” Boundary: DI is a design/testability tool here; CI and test frameworks are ENG-08. Decision: inject where dependencies vary across environments or must be isolated in tests; keep trivial value objects and pure helpers constructed locally when injection adds noise without leverage.

### What the Interviewer Is Testing
Benefit and cost awareness.

### Common Weak Answer
“DI makes everything better and is always needed.”

### Canonical Lesson
- ID: `ENG-03.06`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/06-Dependency-Injection.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q9 — Architecture

### Question
Compare layered and clean architecture. When might layers be overkill?

### Expected Answer
Layered architecture stacks responsibilities (e.g., presentation, application, domain, infrastructure) with dependencies typically flowing downward. Clean architecture emphasizes a dependency rule: outer details (UI, frameworks, databases) depend inward on domain and use cases, not the reverse. Both add structure and ceremony. For a small, stable application with few change drivers, extra layers become pass-through code without payoff. Misconception: “more layers / clean architecture is always cleaner.” Decision: introduce boundaries where concrete change rates or test isolation demands them; keep a simple structure until those pressures appear. Enterprise-scale topology is out of ENG-03 ownership.

### What the Interviewer Is Testing
Architectural judgment about scale and context.

### Common Weak Answer
“Clean architecture is always better; more layers means cleaner.”

### Canonical Lesson
- ID: `ENG-03.07`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/07-Layered-and-Clean-Architecture.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q10 — Trade-off

### Question
How do you decide whether to apply a design pattern?

### Expected Answer
Start from a recurring, recognizable pain—varying creation logic, swappable algorithms, needing to notify many listeners—then check whether a named pattern’s structure and vocabulary justify the indirection for actual requirements. Patterns aid communication among engineers but add types and call paths; applying one without the problem is over-engineering. Misconception: naming favorite patterns or “using patterns to look professional.” Decision: write the simplest clear design first; introduce a pattern when duplication or variation is real and the pattern’s forces match—not because a catalog entry exists.

### What the Interviewer Is Testing
Problem-first pattern selection.

### Common Weak Answer
Naming favorite patterns, or “use patterns to look professional.”

### Canonical Lesson
- ID: `ENG-03.08`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/08-Design-Patterns.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q11 — How

### Question
What makes a refactoring “safe”, and what role do tests play?

### Expected Answer
Refactoring improves structure while preserving externally observable behavior. Safety comes from characterization or regression tests that pin current behavior, small steps, and re-running checks after each change so regressions are attributable. Without tests, add characterization coverage first or tightly limit scope. Mixing feature work with refactoring obscures whether a break came from intent or accident. Misconception: “rewrite it cleanly and see if it works.” Decision: separate refactor commits/PRs from behavior changes (ENG-04 workflow helps), keep steps reversible, and stop if tests cannot yet lock the contract.

### What the Interviewer Is Testing
Behavior preservation discipline.

### Common Weak Answer
“Rewrite it cleanly and see if it works.”

### Canonical Lesson
- ID: `ENG-03.09`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/09-Refactoring.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q12 — Scenario

### Question
Your team has a backlog of technical-debt items and one sprint of capacity. How do you prioritize, and when is accepting debt reasonable?

### Expected Answer
Prioritize by impact on delivery speed and defect risk, how often the area changes, blast radius, and cost to fix now versus later. Prefer debt in high-churn or high-risk paths; make items visible with owners and triggers. Accepting debt is reasonable when it is deliberate, time-bounded, documented, and buys needed delivery with a repayment plan—not when it is invisible neglect. Misconception: “fix all debt immediately” or “ignore it until production breaks.” Decision: spend the sprint on the few items that unblock current roadmap risk; schedule the rest; refuse “cleanup” that does not reduce real friction.

### What the Interviewer Is Testing
Debt as a managed trade-off.

### Common Weak Answer
“Fix all debt immediately” or “ignore it until it breaks.”

### Canonical Lesson
- ID: `ENG-03.10`
- Path: `docs/01-ENG/ENG-03-Software-Engineering-Principles/10-Technical-Debt.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`
