---
artifact_type: cheatsheet
mode: compress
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
concepts_recalled:
  - Quality attributes and design principles
  - Separation of concerns coupling and cohesion
  - SOLID and dependency injection
  - Layered and clean architecture and design patterns
  - Refactoring and technical debt
---

# Cheatsheet — ENG-03 Software Engineering Principles

> **Mode:** compress · Does **not** own testing practice (ENG-08), Git/review workflow (ENG-04), or production/enterprise architecture (PROD/ENT)

## Chapter

`ENG-03` — Software Engineering Principles

## Core Definition

- **Quality attributes:** maintainability, testability, reliability, performance, scalability, security (foundational) — competing goals, not a checklist.
- **Design principles:** DRY, KISS, YAGNI, composition over inheritance, design for change.
- **Separation of concerns / abstraction:** give each unit one reason to exist; expose interfaces, hide details.
- **Coupling vs cohesion:** how much units depend on each other vs how well a unit's contents belong together. Aim for low coupling, high cohesion.
- **SOLID:** SRP, OCP, LSP, ISP, DIP — aids for managing responsibilities and dependencies.
- **Dependency injection:** supply collaborators from outside instead of constructing them inside.
- **Layered/clean architecture:** organize responsibilities; clean architecture points dependencies inward.
- **Design patterns:** named solutions to recurring problems.
- **Refactoring:** restructure code without changing observable behavior.
- **Technical debt:** compromises that accrue "interest" in future change cost.

## Mental Model

```text
Requirements + quality attributes (with explicit trade-offs)
  → boundaries (concerns, abstractions, coupling/cohesion)
  → structure (SOLID, DI, layers/clean dependency rule)
  → patterns only where a recognizable problem exists
  → evolve safely (refactor under tests) and manage debt deliberately
Test: is this change easier because of the design?
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Dependency injection vs dependency inversion (DIP) | Technique of supplying deps vs principle about abstraction direction |
| Abstraction vs separation of concerns | Hiding detail vs splitting responsibilities |
| Coupling vs cohesion | Between units vs within a unit |
| Layered vs clean architecture | Layer stacking vs inward-pointing dependency rule |
| Refactoring vs rewriting/feature change | Behavior preserved vs behavior altered |
| Intentional vs accidental debt | Conscious trade-off vs unmanaged mess |
| Principle vs rule | Guidance with trade-offs, not universal law |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Extra abstraction/interfaces | Flexibility, testability | Indirection, over-engineering |
| DRY everywhere | Single source of truth | Premature coupling of unlike things |
| More layers | Clear responsibilities | Boilerplate, pass-through code |
| Applying patterns | Shared vocabulary | Pattern-for-pattern's-sake complexity |
| Taking on debt | Faster delivery now | Compounding change cost |
| Large refactor | Cleaner structure | Regression risk without tests |

## Common Failure Modes

- Class doing construction, business logic, formatting, and notifications (god object)
- Interface per class "for SOLID" with a single implementation
- Inheritance used for reuse, breaking substitutability (LSP violation)
- Layers leaking: UI logic in data access, framework types in domain
- Refactoring without tests, silently changing behavior
- Debt tracked nowhere, so prioritization is by whoever complains loudest
- Applying a pattern before the problem exists

## Interview Traps

- Reciting SOLID acronyms without examples or trade-offs
- "Dependency injection = a DI framework/container"
- "Clean architecture means more layers"
- "All technical debt is bad"
- Using GenAI/LLM architecture examples to avoid explaining the principle

## High-Value Interview Questions

1. How do dependency injection and dependency inversion differ?
2. Give an example where a SOLID principle would cause over-engineering.
3. How do you refactor safely, and what must stay constant?
4. How would you prioritize a list of technical-debt items?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Quality / principles | [`docs/01-ENG/ENG-03-Software-Engineering-Principles/01-Software-Quality-Attributes.md`](../../../docs/01-ENG/ENG-03-Software-Engineering-Principles/01-Software-Quality-Attributes.md) · [`02-Software-Design-Principles.md`](../../../docs/01-ENG/ENG-03-Software-Engineering-Principles/02-Software-Design-Principles.md) | Compressed |
| Concerns / abstraction / coupling | [`03-Separation-of-Concerns-and-Abstraction.md`](../../../docs/01-ENG/ENG-03-Software-Engineering-Principles/03-Separation-of-Concerns-and-Abstraction.md) · [`04-Coupling-and-Cohesion.md`](../../../docs/01-ENG/ENG-03-Software-Engineering-Principles/04-Coupling-and-Cohesion.md) | Compressed |
| SOLID / DI | [`05-SOLID-Principles.md`](../../../docs/01-ENG/ENG-03-Software-Engineering-Principles/05-SOLID-Principles.md) · [`06-Dependency-Injection.md`](../../../docs/01-ENG/ENG-03-Software-Engineering-Principles/06-Dependency-Injection.md) | Compressed |
| Architecture / patterns | [`07-Layered-and-Clean-Architecture.md`](../../../docs/01-ENG/ENG-03-Software-Engineering-Principles/07-Layered-and-Clean-Architecture.md) · [`08-Design-Patterns.md`](../../../docs/01-ENG/ENG-03-Software-Engineering-Principles/08-Design-Patterns.md) | Compressed |
| Refactoring / debt | [`09-Refactoring.md`](../../../docs/01-ENG/ENG-03-Software-Engineering-Principles/09-Refactoring.md) · [`10-Technical-Debt.md`](../../../docs/01-ENG/ENG-03-Software-Engineering-Principles/10-Technical-Debt.md) | Compressed |
| Scope | [`docs/01-ENG/ENG-03-Software-Engineering-Principles/README.md`](../../../docs/01-ENG/ENG-03-Software-Engineering-Principles/README.md) | Boundaries |

## Notes

- Each chapter owns its detail: coupling/cohesion in 04, SOLID in 05, DI in 06 — chapter 02 only states principles generally. Testing → ENG-08; production/enterprise architecture → PROD/ENT. Later domains apply these without re-teaching.
