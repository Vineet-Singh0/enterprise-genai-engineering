---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENG-02.01
  - ENG-02.02
  - ENG-02.03
  - ENG-02.04
  - ENG-02.05
  - ENG-02.06
  - ENG-02.07
  - ENG-02.08
  - ENG-02.09
  - ENG-02.10
  - ENG-02.11
  - ENG-02.12
  - ENG-02.13
  - ENG-02.14
  - ENG-02.15
  - ENG-02.16
  - ENG-02.17
  - ENG-02.README
concepts_recalled:
  - Data types variables and expressions
  - Control flow functions and modules
  - Exceptions files and object-oriented design
  - Collections iterators comprehensions and functional style
  - Python environments and best practices
---

# Cheatsheet — ENG-02 Programming Foundations

> **Mode:** compress · Python is the reference language. Does **not** own design principles (ENG-03), testing/linting practice (ENG-08), or environment setup depth (ENG-05)

## Chapter

`ENG-02` — Programming Foundations

## Core Definition

- **Variable/type:** name bound to a value; in Python, names reference objects—mutability matters.
- **Expression vs statement:** values vs actions; precedence governs evaluation.
- **Control flow / function / module:** branching/loops; parameterized returns + scope; file/namespace imports.
- **Exceptions / OOP / collections:** deliberate error recovery; classes as state+behavior; list/dict/set/tuple by access pattern.
- **Iterators/generators:** lazy one-pass sequences; avoid materializing everything.
- **Virtual environment:** per-project dependency isolation.
- **Functional style (`.14`):** pure functions + immutability + higher-order transforms when they clarify data flow; Python is multi-paradigm—predictability, not purity religion.
- **Best practices (`.17`):** code is read more than written—clear names, small units, explicit > implicit (PEP 8); maintainability judgment, not style trivia.

## Mental Model

```text
Values (mutable/immutable) → expressions → control flow → functions → modules
  → exceptions handled at the right level → structures fit the operation mix
  → readable code: clear names, small units, isolated dependencies
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Name vs object | Rebinding ≠ mutating; aliasing surprises |
| Mutable vs immutable | Shared mutation causes hidden bugs |
| `==` vs `is` | Equality vs identity |
| List vs tuple vs set vs dict | Order/mutability/uniqueness/lookup differ |
| Iterable vs iterator vs generator | Reusable source vs one-pass cursor vs lazy producer |
| Comprehension vs generator expression | Eager collection vs lazy stream |
| Inheritance vs composition | "is-a" coupling vs "has-a" flexibility |
| Pure function vs side effect | Same I/O, no hidden mutation vs I/O/state change |
| ENG-02 OOP basics vs ENG-03 SOLID/patterns | Language mechanics vs design judgment |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Generators | Low memory, lazy | One pass; harder to debug/reuse |
| Comprehensions | Concise | Unreadable when nested/side-effectful |
| Inheritance | Reuse | Tight coupling, fragile hierarchies |
| Broad `except` | "Robustness" | Hides defects, swallows real errors |
| Dict/set lookup | Fast membership | Memory overhead, unordered semantics (set) |
| Functional style | Predictability | Awkward for stateful workflows |

## Common Failure Modes

- Mutable default argument shared across calls
- Aliasing: mutating a list "copy" that is the same object
- Catching `Exception` and continuing silently
- Modifying a collection while iterating it
- Reusing an exhausted iterator/generator
- Unclosed files (no context manager) or wrong encoding
- Circular imports and unclear package boundaries
- Installing into the global environment, breaking other projects

## Interview Traps

- "Python passes by value" / "by reference" without nuance (object references bound to names)
- "Tuples are just immutable lists"
- Using lists for membership-heavy lookups
- Treating best practices as style trivia rather than maintainability
- Answering ENG-02 questions with design-pattern dumps (ENG-03 owns those)

## High-Value Interview Questions

1. Why does a mutable default argument misbehave, and how do you fix it?
2. When do you choose a generator over a list?
3. How does exception handling differ from returning error codes, and what is a swallowed-exception anti-pattern?
4. Which collection would you choose for fast membership tests, and why?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Programs / types / operators | [`01-Programming-Fundamentals.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/01-Programming-Fundamentals.md) · [`02-Variables-and-Data-Types.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/02-Variables-and-Data-Types.md) · [`03-Operators-and-Expressions.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/03-Operators-and-Expressions.md) | Compressed |
| Control flow / functions | [`04-Control-Flow.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/04-Control-Flow.md) · [`05-Functions.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/05-Functions.md) | Compressed |
| Modules / exceptions / files | [`06-Modules-and-Packages.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/06-Modules-and-Packages.md) · [`07-Exception-Handling.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/07-Exception-Handling.md) · [`08-File-Handling.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/08-File-Handling.md) | Compressed |
| OOP | [`09-Object-Oriented-Programming.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/09-Object-Oriented-Programming.md) · [`15-Advanced-Object-Oriented-Programming.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/15-Advanced-Object-Oriented-Programming.md) | Compressed |
| Data structures / collections | [`10-Introduction-to-Data-Structures.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/10-Introduction-to-Data-Structures.md) · [`11-Collections-in-Python.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/11-Collections-in-Python.md) | Compressed |
| Iterators / comprehensions / functional | [`12-Iterators-and-Generators.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/12-Iterators-and-Generators.md) · [`13-Comprehensions.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/13-Comprehensions.md) · [`14-Functional-Programming.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/14-Functional-Programming.md) | Compressed |
| Environments / best practices | [`16-Virtual-Environments-and-Package-Management.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/16-Virtual-Environments-and-Package-Management.md) · [`17-Python-Best-Practices.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/17-Python-Best-Practices.md) | Compressed |
| Scope | [`docs/01-ENG/ENG-02-Programming-Foundations/README.md`](../../../docs/01-ENG/ENG-02-Programming-Foundations/README.md) | Boundaries |

## Notes

- Design principles/SOLID/patterns → ENG-03. Testing, linting, formatting → ENG-08. Environment isolation depth → ENG-05. Concurrency → ENG-10. Later domains reuse these foundations; do not turn ENG-02 answers into GenAI discussion.
