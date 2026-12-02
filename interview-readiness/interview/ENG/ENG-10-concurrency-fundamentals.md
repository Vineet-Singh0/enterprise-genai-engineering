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
Concurrency structures a program so multiple tasks can make overlapping progress—often by interleaving on one core via scheduling. Parallelism means tasks literally execute at the same wall-clock time on multiple cores or processors. A system can be concurrent without being parallel; concurrency is about composition and overlapping lifetimes, parallelism about simultaneous execution. Misconception: “they both just mean doing many things at once.” Decision: when someone asks for “more concurrency,” ask whether they need overlapping I/O waits, true multi-core speedup, or both—the design choices diverge. Distributed multi-machine parallelism is outside ENG-10’s local concurrency focus.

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
When multiple tasks read and write the same data, observed correctness depends on interleaving order, which varies across runs. One task can see another’s partial update and break invariants that each task preserves alone. Eliminating sharing, eliminating mutation, or serializing access removes entire bug classes. Misconception: “threads are just hard” without naming shared state. Trade-off: sharing can be efficient but demands synchronization discipline. Decision: prefer immutability or single-owner data first; introduce shared mutability only with an explicit invariant and protection plan.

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
A data race is unsynchronized conflicting access to the same memory location with at least one write—undefined or unpredictable at the memory level. A race condition is any correctness failure that depends on timing or ordering; e.g., two requests both check “seat available” then both book it, even if each memory access is individually synchronized. Data races often cause race conditions, but race conditions can exist without data races when the logic’s check-then-act is not atomic as a business operation. Misconception: treating the terms as synonyms. Decision: fix data races with proper synchronization; fix logical races by making the whole critical business step atomic or redesigning the protocol.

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
`+=` is a read-modify-write sequence, not an atomic operation: both threads can read the same value, increment locally, and write back, losing an update. That lost-update interleaving explains totals below two million. Fixes include protecting the critical section with a lock/mutex, using an atomic increment primitive, or avoiding sharing via per-thread counters merged at the end. Misconception: adding `sleep` or blaming the language runtime as “buggy.” Decision: choose atomics for simple counters; use locks when the critical section spans multiple fields; prefer isolation when sharing is accidental.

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
Atomicity means an operation appears to take effect indivisibly—observers never see intermediate states. Mutual exclusion means only one task executes a critical section at a time. A lock provides exclusion, which helps achieve atomicity for a compound update only if every access to the shared data uses the same lock and the lock spans the entire check-then-act sequence. Misconception: “a lock makes everything safe.” Decision: audit all readers/writers of the state; if any path bypasses the lock or the lock is too narrow, exclusion does not protect the invariant. Prefer smaller critical sections that still cover the whole invariant.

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
Thread 1 holds A and waits for B while thread 2 holds B and waits for A—circular wait, classic deadlock (with hold-and-wait). Prevention: impose a global lock acquisition order, reduce the number of locks held at once, avoid blocking I/O while holding locks, or use timed lock attempts with defined recovery. Misconception: “restart when it hangs” as the design. Boundary: distributed deadlocks and consensus locks are out of ENG-10. Decision: document lock order in the module that owns the shared resources; review new lock sites against that order before merge.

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
In deadlock, tasks are blocked waiting on each other and make no progress. In starvation, a task remains runnable (or repeatedly denied) but never obtains a needed resource because others keep winning. In livelock, tasks stay active and keep reacting to each other—busy, not blocked—yet accomplish no useful work. Misconception: collapsing all three into “the program is stuck.” Decision: diagnose by whether threads are blocked versus spinning and whether some tasks progress while others never do; choose prevention (ordering, fairness, backoff) that matches the failure mode.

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
Prefer immutability; confine mutable data to one task/thread; give each piece of state a single owner; exchange results via messages or queues so ownership transfers clearly. Where sharing is unavoidable, shrink the shared region and protect its invariants explicitly—thread safety is a design property, not a late patch of locks. Misconception: “wrap everything in a global lock.” Trade-off: message passing can add latency/copying versus fine-grained sharing. Decision: draw an ownership diagram first; introduce locks only for the remaining shared mutables you cannot eliminate. Broker/infrastructure messaging platforms are referenced, not re-owned here.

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
Shared-memory coordination is direct and low-overhead for large in-process structures but requires careful synchronization and invites races and deadlocks. Message passing reduces shared mutability and clarifies ownership, at the cost of copying or serialization, queue latency, ordering concerns, and backpressure management. Choose from data size, coupling, and failure behavior—not slogans. Misconception: “message passing is always safer, so always use it.” Decision: use shared memory for tightly coupled in-process hot paths with disciplined sync; use messages when isolation and clearer ownership outweigh copy cost. Distributed brokers deepen outside ENG-10.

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
The producer outpaces the consumer; an unbounded queue absorbs the imbalance, so memory grows and items wait longer—latency spikes are a symptom of buffering overload, not mysterious slowdown. Introduce backpressure: bound the queue, block or reject producers when full, and scale or speed consumers. Unbounded buffering hides overload until resource exhaustion. Misconception: “add more memory.” Decision: make queue depth a first-class metric and fail loud at a bound; tune producer rate and consumer concurrency together. Production capacity planning is PROD; ENG-10 owns the backpressure mechanism.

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
Classify the bottleneck: many waiting I/O operations suit async event loops or a thread pool; CPU-bound work needs true parallelism—often multiple processes when a language runtime has a global lock. Isolation and fault containment favor processes over threads. Weigh shared-state needs, creation overhead, and complexity; blocking calls inside async code stall the loop and defeat the model. Misconception: “always use async—it’s modern.” Decision: measure whether the work is wait-bound or compute-bound, then pick the model that matches; mix deliberately (e.g., process pool for CPU inside an async service) rather than by fashion.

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
Suspect a timing-dependent race: logging changes scheduling and can mask the interleaving. Identify shared mutable state, enumerate plausible orderings, and force reproduction with stress, controlled delays, or schedule hooks rather than hoping. Passing runs only sample some interleavings; they are not a proof over all schedules. Misconception: “run it more; if it passes, it’s fine.” Decision: use ENG-08 tooling (logs, bisect, tests) in support of concurrency reasoning—tools help gather evidence but do not replace interleaving analysis. Fix by making the critical section correct, then add a stress/regression test aimed at the race.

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
Measure first: find the bottleneck and whether the work is parallelizable or mostly waiting on a single resource. Weigh expected gain against complexity, shared-state risk, deadlock potential, and harder testing. If sequential code meets requirements or the bottleneck is not parallelizable, do not add concurrency. If you proceed, minimize shared mutability, document invariants, and plan concurrency-aware tests. Misconception: “more threads is always faster.” Decision: require a profiled rationale and a safety plan before accepting threads; otherwise optimize the sequential hot path or I/O. Process/thread basics from ENG-01 inform isolation, but correctness ownership is ENG-10.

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
