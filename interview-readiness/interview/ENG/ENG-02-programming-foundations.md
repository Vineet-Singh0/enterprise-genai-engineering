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
A name is a label bound to an object; the object holds the value and type. Assignment rebinds the name rather than copying the object. Two names can reference one object, so mutating through one is visible through the other.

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
`==` tests value equality; `is` tests object identity. Use `==` for comparing values and `is` for singletons such as `None`. Relying on `is` for numbers or strings depends on interpreter details and is unreliable.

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
Default values are evaluated once at function definition, so the same list object is reused across calls. Fix with `items=None` and create a new list inside the function when it is `None`. The root cause is a shared mutable default.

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
It hides defects and unexpected states, so code proceeds with corrupted or missing data and failures surface later, far from the cause. Catch specific exceptions you can handle meaningfully, let others propagate, and log or re-raise with context.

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
A context manager guarantees cleanup—closing the file and flushing buffers—even when exceptions occur. Without it, handles can leak, buffered data may not be written, and file locks or descriptor limits may be hit. Also specify encoding explicitly for portable text.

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
Choose by operations: list for ordered, mutable sequences; tuple for fixed, hashable records; set for uniqueness and fast membership; dict for key-based lookup. Using a list for repeated membership checks costs linear time, while hashing structures give near-constant lookups at higher memory cost.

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
An iterable can produce an iterator (e.g., a list). An iterator yields successive items and is consumed as it goes. A generator is a convenient iterator produced by a function using `yield`, computing values lazily. Iterators and generators are one-pass.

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
Use a generator for large or unbounded streams processed once, since it keeps memory low and starts producing immediately. You give up random access, `len`, and reuse—an exhausted generator yields nothing—plus debugging is slightly harder. Use a list when you need repeated passes or indexing.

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
A class is the blueprint defining attributes and behavior; an object is a concrete instance of that class with its own state. Encapsulation groups related state and behavior and hides internal details behind a controlled interface so callers depend on the public contract, not on implementation. Without it, scattered data and functions become hard to reason about and change safely. Advanced composition-vs-inheritance judgment belongs later; this is the OOP baseline.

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
Removal shifts later elements left while the iterator’s index advances, so the next element is skipped. Safer: build a new list via a comprehension or iterate over a copy, or collect indices/items and remove afterward. The bug stems from mutating a collection during iteration.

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
Both share a global environment, so one version replaces the other. A per-project virtual environment isolates dependencies, with declared requirements for reproducibility. The deeper treatment of environment isolation and setup is owned by ENG-05.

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
Modules and packages group related code behind clear imports so changes stay local and names do not collide. Circular imports signal tangled dependencies or misplaced responsibilities; fix by restructuring (extract shared code, invert a dependency) rather than hacking import order.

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
