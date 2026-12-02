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
Attributes conflict: higher performance can reduce readability, extreme flexibility can hurt simplicity, strong security can slow delivery. Engineers prioritize attributes from the system’s actual requirements and justify what they sacrifice. “Maximize all” is not a design.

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
DRY guards against duplicated knowledge, KISS against needless complexity, YAGNI against speculative features. Conflict example: removing duplication via a heavy generic abstraction violates KISS/YAGNI; two similar-looking code paths with different reasons to change should often stay separate.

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
Separation of concerns divides a system so distinct responsibilities live in distinct units. Abstraction exposes a simpler interface while hiding implementation detail. They reinforce each other, but one is about partitioning responsibility and the other about what is exposed.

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
Tightly coupled units depend on each other’s internals, so a change ripples and can’t be tested in isolation. Low cohesion shows when a module holds unrelated responsibilities, has vague names such as “utils,” or changes for many unrelated reasons.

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
It violates SRP and couples business logic to infrastructure, making it hard to test and change. Separate responsibilities, depend on abstractions for persistence and notification, and inject them. Improve incrementally under tests, only introducing abstractions that solve a real change or testing need.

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
OCP aims to extend behavior without modifying existing code, typically through substitutable implementations. LSP ensures subtypes can replace their base type without breaking callers’ expectations; otherwise extensions break OCP-style designs. Typical violation: a subclass that throws on an inherited method or strengthens preconditions.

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
Dependency inversion is a design principle: high-level policy depends on abstractions, not concrete details. Dependency injection is a technique where a component receives its dependencies from outside. DI can implement DIP but doesn’t guarantee it; a container isn’t required.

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
Injected collaborators can be replaced with test doubles, so units are tested without real databases or networks. Costs include more wiring, indirection, and—if overused or container-driven—hidden object graphs. Use it where dependencies vary or need isolation.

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
Layered architecture stacks responsibilities, often with dependencies flowing downward. Clean architecture enforces a dependency rule where outer details (frameworks, UI, databases) depend inward on domain/use cases. Both add structure and cost; for a small, stable application, extra layers add pass-through code without benefit.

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
Start from the problem: identify a recurring, recognizable pain such as varying creation logic or swappable behavior, then check whether the pattern’s cost is justified by actual requirements. Patterns provide shared vocabulary but add indirection; applying one without the problem is over-engineering.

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
Refactoring preserves externally observable behavior while improving structure. Safety comes from tests that pin existing behavior, small steps, and re-running checks after each change. Without tests, add characterization tests first or limit the scope. Mixing refactoring with feature changes obscures regressions.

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
Weigh impact (how much it slows or endangers work), risk, how often the affected area changes, and cost to fix. Prioritize debt in high-churn or high-risk areas and make it visible. Accepting debt is reasonable when it is deliberate, bounded, documented, and buys needed delivery speed with a plan to repay.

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
