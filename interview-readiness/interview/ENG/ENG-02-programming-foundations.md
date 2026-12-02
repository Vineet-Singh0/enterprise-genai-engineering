---
artifact_type: interview-question-set
mode: test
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
concepts_tested:
  - Data types variables and expressions
  - Control flow functions and modules
  - Exceptions files and object-oriented design
  - Collections iterators comprehensions and functional style
  - Python environments and best practices
---

# Interview Set — Programming Foundations (ENG-02)

> **Mode:** test · Canonical teaching remains in ENG-02  
> Design principles (ENG-03), quality tooling (ENG-08), and environment setup (ENG-05) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from ENG-02 lesson interview sections.
- **New IR framing** for Python semantics pitfalls and failure-analysis questions.

---

## Q1 — Definition

### Question
In Python, what is the difference between a name, an object, and a value, and why does it matter for assignment?

### Expected Answer
A name is a label in a namespace bound to an object; the object carries identity, type, and value. Assignment rebinds the name to an object—it does not copy into a “box.” Two names can alias one mutable object, so mutating through one is visible through the other; rebinding one name does not rebind the other. The trade-off of this model is flexible sharing at the cost of aliasing bugs. Misconception: “a variable is a box that stores a value,” which fails for mutables and function arguments. Decision: when unexpected shared mutation appears, ask which names still reference the same object before blaming “pass by reference” folklore.

### What the Interviewer Is Testing
Python’s reference model, which underlies aliasing bugs.

### Common Weak Answer
“A variable is a box that stores a value.”

### Canonical Lesson
- ID: `ENG-02.02`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/02-Variables-and-Data-Types.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Comparison

### Question
What is the difference between `==` and `is`, and when is each appropriate?

### Expected Answer
`==` asks whether values compare equal under the type’s equality rules; `is` asks whether two names refer to the identical object (same identity). Use `==` for ordinary value comparisons; use `is` for known singletons such as `None` (and similarly `True`/`False` when identity is the contract). Relying on `is` for numbers or strings depends on interning and other interpreter optimizations and is unreliable across values and versions. Misconception: “`is` is just a faster `==`.” Decision: default to `==`; reach for `is` only when identity—not value—is what the code means.

### What the Interviewer Is Testing
Equality vs identity precision.

### Common Weak Answer
“They’re the same; `is` is just faster.”

### Canonical Lesson
- ID: `ENG-02.03`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/03-Operators-and-Expressions.md`

### Difficulty
`junior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q3 — Debugging

### Question
A function `add_item(x, items=[])` appends to `items` and returns it. Calls without an argument return growing lists. Why, and how do you fix it?

### Expected Answer
Default argument expressions are evaluated once at function definition time, not per call. The single list object is therefore reused across calls that omit `items`, so appends accumulate—an aliasing trap, not a language “bug.” Fix with `items=None` and create a fresh list inside the function when the parameter is `None` (or require an explicit list). Boundary: immutable defaults are safe; mutable defaults are the hazard. Misconception: copying at every call without understanding the shared default. Decision: treat any mutable default as a smell in review; prefer sentinel `None` plus local construction.

### What the Interviewer Is Testing
Function semantics and mutability awareness.

### Common Weak Answer
“It’s a Python bug; copy the list every time.”

### Canonical Lesson
- ID: `ENG-02.05`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/05-Functions.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q4 — Why

### Question
Why is catching a broad `Exception` and continuing usually a bad practice?

### Expected Answer
A bare or broad catch swallows programming errors and unexpected states, so execution continues with missing or corrupted data and the real failure appears later, far from the cause. Prefer catching specific exceptions you can handle meaningfully, restore invariants, and log or re-raise with context for everything else. Trade-off: narrow catches force you to name failure modes; overly narrow ones miss legitimate recoverable errors. Misconception: “catch everything so the program never crashes.” Decision: at API boundaries, translate known failures; inside business logic, fail fast on unexpected exceptions unless you have an explicit recovery policy. Broader quality/test practice is ENG-08.

### What the Interviewer Is Testing
Deliberate error-handling judgment.

### Common Weak Answer
“It’s fine because the program won’t crash.”

### Canonical Lesson
- ID: `ENG-02.07`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/07-Exception-Handling.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q5 — How

### Question
Why prefer a context manager (`with`) for file handling, and what can go wrong without one?

### Expected Answer
A context manager guarantees teardown—closing the file and flushing buffers—on both normal exit and exceptions, via the protocol’s enter/exit hooks. Without `with` (or an equivalent `try`/`finally`), descriptors leak, buffered writes may never reach disk, and locks or OS descriptor limits can be hit under load or error paths. Also specify text encoding explicitly for portable behavior across platforms. Misconception: “`with` is just shorter syntax.” Decision: open files (and similar resources) with `with` by default; only manage lifecycle manually when you intentionally outlive the block and still ensure cleanup. Lower-level durability trade-offs echo ENG-01 I/O.

### What the Interviewer Is Testing
Resource lifecycle discipline.

### Common Weak Answer
“`with` is just shorter syntax.”

### Canonical Lesson
- ID: `ENG-02.08`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/08-File-Handling.md`

### Difficulty
`junior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q6 — Trade-off

### Question
How do you choose among a list, tuple, set, and dict for a task?

### Expected Answer
Choose from the access pattern: list for ordered, mutable sequences and indexing; tuple for fixed records that may need to be hashable; set for uniqueness and fast membership; dict for key→value lookup. Using a list for repeated membership scans is linear in size; hashed structures give near-constant average lookups at higher memory cost and with hashability constraints. Misconception: “use a list for everything.” Boundary: asymptotic talk here is qualitative—no fabricated timing claims. Decision: state the operations (append, membership, keyed get, immutability) first, then pick the structure; change the choice when profiling shows the access pattern was wrong.

### What the Interviewer Is Testing
Data-structure selection from access patterns.

### Common Weak Answer
“Use a list for everything.”

### Canonical Lesson
- ID: `ENG-02.10` / `ENG-02.11`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/11-Collections-in-Python.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q7 — Comparison

### Question
What is the difference between an iterable, an iterator, and a generator?

### Expected Answer
An iterable can produce an iterator (via `iter`)—lists, strings, and many custom types qualify. An iterator yields successive items under the iteration protocol and is consumed as it advances. A generator is a convenient iterator created by a function that `yield`s, computing values lazily on demand. Iterators and generators are typically one-pass; exhausted ones do not rewind. Misconception: “they’re all just things you can `for`-loop over,” which collapses the protocol. Decision: expose an iterable API to callers; use generators when you want lazy production without building a full intermediate collection.

### What the Interviewer Is Testing
Iteration protocol clarity.

### Common Weak Answer
“They’re all just things you can loop over.”

### Canonical Lesson
- ID: `ENG-02.12`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/12-Iterators-and-Generators.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q8 — Trade-off

### Question
When would you use a generator instead of building a list, and what do you give up?

### Expected Answer
Prefer a generator for large or unbounded streams you process once: memory stays bounded and values can start flowing before the whole sequence exists. You give up random access, cheap `len`, and reuse—an exhausted generator yields nothing—and debugging can be harder than inspecting a concrete list. Lists win when you need multiple passes, indexing, or materialization for APIs that demand a sequence. Misconception: “generators are always faster.” Decision: if the pipeline is single-pass and memory-sensitive, stream with a generator; if callers need a reusable collection, build a list (or cache explicitly).

### What the Interviewer Is Testing
Lazy vs eager evaluation judgment.

### Common Weak Answer
“Generators are always faster.”

### Canonical Lesson
- ID: `ENG-02.12` / `ENG-02.13`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/12-Iterators-and-Generators.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q9 — Definition

### Question
In Python OOP, what is the difference between a class and an object (instance), and what problem does encapsulation solve?

### Expected Answer
A class is the blueprint defining attributes and behavior; an object is a concrete instance of that class with its own state. Encapsulation groups related state and behavior and hides internals behind a controlled interface so callers depend on the public contract, not on implementation details that may change. Without it, data and functions scatter, invariants break, and safe change becomes hard. Misconception: “a class is just a file” or “encapsulation only means private variables.” Boundary: deep composition-versus-inheritance and SOLID-style design judgment belong to ENG-03; here the baseline is class/instance vocabulary and why interfaces matter. Decision: expose a small public surface; keep mutating internals private to the type.

### What the Interviewer Is Testing
Core OOP vocabulary: class vs instance and encapsulation.

### Common Weak Answer
“A class is just a file, and encapsulation means private variables.”

### Canonical Lesson
- ID: `ENG-02.09`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/09-Object-Oriented-Programming.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q10 — Failure Analysis

### Question
A loop removes items from a list while iterating over that same list and skips some elements. Explain the failure and a safer approach.

### Expected Answer
Removing an element shifts later items left while the iterator’s position advances, so the next element after a deletion is skipped—mutation and iteration fight each other. Safer patterns: build a new list with a comprehension or filter; iterate over a shallow copy while mutating the original; or collect indices/items to delete and apply removals afterward. Misconception: blaming “Python’s `for` loop” instead of the mutation contract. Boundary: some collections document different iteration rules; lists’ shifting behavior is the classic trap. Decision: never mutate a collection’s structure while iterating it directly; prefer immutable-style rebuild when clarity matters more than in-place micro-savings.

### What the Interviewer Is Testing
Reasoning about iteration and mutation interaction.

### Common Weak Answer
“Python’s `for` loop is unreliable.”

### Canonical Lesson
- ID: `ENG-02.04` / `ENG-02.11`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/11-Collections-in-Python.md`

### Difficulty
`mid`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q11 — Scenario

### Question
Two projects on one machine need different versions of the same library, and installing one breaks the other. What is the cause and what practice prevents it?

### Expected Answer
Both projects share one global interpreter environment, so installing a package version for one overwrites the other. Per-project virtual environments isolate site-packages; declare dependencies (e.g., requirements or lock files) so installs are reproducible across machines. Misconception: “reinstall whenever you switch projects.” Boundary: ENG-02 introduces the language/runtime practice; deeper shell, path, and OS environment isolation is owned by ENG-05—hand off rather than expand into full Linux setup. Decision: create and activate a venv per project before installing; never assume the system Python’s packages are a shared playground.

### What the Interviewer Is Testing
Dependency isolation understanding without scope creep.

### Common Weak Answer
“Reinstall the library whenever you switch projects.”

### Canonical Lesson
- ID: `ENG-02.16`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/16-Virtual-Environments-and-Package-Management.md`

### Difficulty
`junior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q12 — Why

### Question
Why do module and package boundaries matter, and what problem do circular imports signal?

### Expected Answer
Modules and packages group related code behind explicit imports so names stay local, public surfaces stay clear, and changes ripple less. Circular imports usually signal tangled responsibilities—A needs B at import time and B needs A—often from misplaced shared types or too-early coupling. Fix by extracting shared code, inverting a dependency, or deferring an import to a function body only as a last resort. Misconception: “move the import inside the function and ignore the design smell.” Decision: treat cycles as architecture feedback; restructure boundaries first. Broader design principles for coupling live in ENG-03.

### What the Interviewer Is Testing
Code organization reasoning.

### Common Weak Answer
“Move the import inside the function and move on.”

### Canonical Lesson
- ID: `ENG-02.06`
- Path: `docs/01-ENG/ENG-02-Programming-Foundations/06-Modules-and-Packages.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `new-ir`
