---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENG-10.01
  - ENG-10.02
  - ENG-10.03
  - ENG-10.04
  - ENG-10.05
  - ENG-10.06
  - ENG-10.07
  - ENG-10.08
  - ENG-10.09
  - ENG-10.10
  - ENG-10.README
concepts_tested:
  - Concurrency vs parallelism and shared state
  - Race conditions data races and synchronization
  - Deadlock starvation and livelock
  - Thread safety and task communication
  - Concurrency models failure analysis and design decisions
---

# Interview Set — Concurrency Fundamentals (ENG-10)

> **Mode:** test · Canonical teaching remains in ENG-10  
> Distributed locks/consensus, broker infrastructure, and production workload operations are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from ENG-10 lesson interview sections.
- **New IR framing** for interleaving traces, model selection, and failure analysis.

---

## Q1 — Definition

### Question
What is the difference between concurrency and parallelism?

### Expected Answer
Concurrency is structuring work so multiple tasks make overlapping progress, possibly on one core by interleaving. Parallelism is tasks literally executing at the same time on multiple cores. A program can be concurrent without being parallel; concurrency is about structure, parallelism about execution.

### What the Interviewer Is Testing
Core vocabulary precision.

### Common Weak Answer
“They both mean doing many things at once.”

### Canonical Lesson
- ID: `ENG-10.01`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/01-Concurrency-Fundamentals.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Why

### Question
Why is shared mutable state the central difficulty in concurrent programs?

### Expected Answer
When multiple tasks read and write the same data, correctness depends on the order of their operations, which varies between runs. Invariants can be observed or broken mid-update. Eliminating sharing or mutation removes whole classes of bugs.

### What the Interviewer Is Testing
Root-cause framing.

### Common Weak Answer
“Threads are just hard.”

### Canonical Lesson
- ID: `ENG-10.02`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/02-Execution-Models-and-Shared-State.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q3 — Comparison

### Question
Explain race condition versus data race, with an example of each.

### Expected Answer
A data race is unsynchronized conflicting access to the same memory with at least one write. A race condition is any correctness failure depending on timing—for example, two requests checking “seat available” then both booking it, even if each access is individually synchronized. A data race often causes a race condition, but a program can have a race condition without a data race.

### What the Interviewer Is Testing
Precise distinction.

### Common Weak Answer
Treating the terms as synonyms.

### Canonical Lesson
- ID: `ENG-10.03`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/03-Race-Conditions-and-Data-Races.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q4 — Scenario

### Question
Two threads each run `counter += 1` a million times on a shared counter, and the final value is less than two million. Explain, and give two fixes.

### Expected Answer
The increment is read-modify-write, not atomic: both threads read the same value, increment, and write back, losing an update. Fix by protecting the section with a lock, using an atomic increment, or redesigning to avoid sharing (per-thread counters merged at the end).

### What the Interviewer Is Testing
Tracing an interleaving and offering sound fixes.

### Common Weak Answer
“Add `sleep`” or “Python is just buggy.”

### Canonical Lesson
- ID: `ENG-10.03` / `ENG-10.04`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/03-Race-Conditions-and-Data-Races.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q5 — Comparison

### Question
How do atomicity and mutual exclusion differ, and when is a lock insufficient?

### Expected Answer
Atomicity means an operation appears indivisible; mutual exclusion means only one task is in a critical section at a time. A lock provides exclusion, but it only protects invariants if every access to the shared data uses it and the lock covers the whole compound operation (check-then-act).

### What the Interviewer Is Testing
Synchronization depth.

### Common Weak Answer
“A lock makes everything safe.”

### Canonical Lesson
- ID: `ENG-10.04`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/04-Synchronization-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q6 — Failure Analysis

### Question
Two threads each acquire locks A and B in opposite order and the system hangs. Explain the failure and how to prevent it.

### Expected Answer
Thread 1 holds A and waits for B while thread 2 holds B and waits for A—circular wait, a deadlock. Prevent it with a consistent global lock order, holding fewer locks, avoiding blocking calls while holding locks, or using timeouts with proper recovery.

### What the Interviewer Is Testing
Deadlock conditions and prevention.

### Common Weak Answer
“Restart the program when it hangs.”

### Canonical Lesson
- ID: `ENG-10.05`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/05-Deadlocks-and-Related-Problems.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `adapted-curriculum`

---

## Q7 — Comparison

### Question
Distinguish deadlock, starvation, and livelock.

### Expected Answer
In deadlock, tasks are blocked waiting on each other indefinitely. In starvation, a task is runnable but never gets the resource because others keep getting it. In livelock, tasks stay active, reacting to each other, but make no useful progress.

### What the Interviewer Is Testing
Progress-failure taxonomy.

### Common Weak Answer
“They all mean the program is stuck.”

### Canonical Lesson
- ID: `ENG-10.05`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/05-Deadlocks-and-Related-Problems.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q8 — Architecture

### Question
How would you design shared state to minimize concurrency risk before reaching for locks?

### Expected Answer
Prefer immutability, confine data to one task or thread, give each piece of state a single owner, and exchange data via messages or queues. Where sharing is unavoidable, keep the shared region small and protect its invariants explicitly. Thread safety is a design property, not a patch.

### What the Interviewer Is Testing
Design-first thinking.

### Common Weak Answer
“Wrap everything in a global lock.”

### Canonical Lesson
- ID: `ENG-10.06`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/06-Thread-Safety-and-Safe-Shared-State-Design.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`

---

## Q9 — Trade-off

### Question
What are the trade-offs between shared-memory coordination and message passing?

### Expected Answer
Shared memory is direct and low-overhead but requires careful synchronization and invites races. Message passing reduces shared state and clarifies ownership, but adds copying, latency, ordering concerns, and queue management. Choose based on data size, coupling, and failure behavior.

### What the Interviewer Is Testing
Coordination style judgment.

### Common Weak Answer
“Message passing is always safer, so use it.”

### Canonical Lesson
- ID: `ENG-10.07`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/07-Communication-and-Coordination-Between-Tasks.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q10 — Failure Analysis

### Question
A producer-consumer pipeline works at low load but memory grows and latency spikes under heavy load. Diagnose it.

### Expected Answer
The producer outpaces the consumer and an unbounded queue absorbs the difference, growing memory and delay. Introduce backpressure: bound the queue, block or reject producers, and scale or speed up consumers. Unbounded buffering hides overload until it fails.

### What the Interviewer Is Testing
Backpressure understanding.

### Common Weak Answer
“Add more memory.”

### Canonical Lesson
- ID: `ENG-10.07`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/07-Communication-and-Coordination-Between-Tasks.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q11 — Trade-off

### Question
How do you choose between threads, processes, and async I/O for a workload?

### Expected Answer
Classify the workload: I/O-bound with many waits suits async or threads; CPU-bound work benefits from true parallelism, often via processes depending on the language runtime; isolation needs favor processes. Consider shared-state needs, overhead, and complexity. Blocking calls in async code stall the event loop.

### What the Interviewer Is Testing
Model selection by workload.

### Common Weak Answer
“Always use async—it’s modern.”

### Canonical Lesson
- ID: `ENG-10.08`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/08-Concurrency-Models-and-Practical-Trade-offs.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q12 — Debugging

### Question
A bug appears roughly once in a thousand runs and vanishes when you add logging. How do you investigate, and why is “it passed 100 runs” not proof?

### Expected Answer
Suspect a timing-dependent race: logging perturbs timing. Identify shared state, enumerate plausible interleavings, and reproduce deterministically by forcing the schedule (delays, stress, controlled hooks) or tracing events. Passing runs only sample some interleavings; correctness needs reasoning about all of them. Tools from ENG-08 support, not replace, this.

### What the Interviewer Is Testing
Controlled investigation of nondeterminism.

### Common Weak Answer
“Run it more; if it passes, it’s fine.”

### Canonical Lesson
- ID: `ENG-10.09`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/09-Concurrency-Failure-Analysis.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q13 — Scenario

### Question
A teammate proposes adding threads to speed up a slow feature. How do you decide whether concurrency is justified?

### Expected Answer
Measure first to find the bottleneck and whether the work can be split. Weigh expected gain against added complexity, shared-state risk, and testing difficulty. If sequential code meets requirements or the bottleneck isn’t parallelizable, don’t add concurrency; if you do, document invariants and minimize shared state.

### What the Interviewer Is Testing
Engineering judgment on necessity.

### Common Weak Answer
“More threads is always faster.”

### Canonical Lesson
- ID: `ENG-10.10`
- Path: `docs/01-ENG/ENG-10-Concurrency-Fundamentals/10-Concurrency-Design-Decisions-and-Engineering-Practices.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `new-ir`
