---
artifact_type: cheatsheet
mode: compress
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
concepts_recalled:
  - Concurrency vs parallelism and shared state
  - Race conditions data races and synchronization
  - Deadlock starvation and livelock
  - Thread safety and task communication
  - Concurrency models failure analysis and design decisions
---

# Cheatsheet — ENG-10 Concurrency Fundamentals

> **Mode:** compress · Does **not** own OS scheduler internals, language-specific tutorials, lock-free algorithms, distributed consensus/locks/transactions, message-broker infrastructure, K8s/worker orchestration, or production performance/observability

## Chapter

`ENG-10` — Concurrency Fundamentals

## Core Definition

- **Concurrency:** multiple tasks making overlapping progress; **parallelism:** tasks executing simultaneously.
- **Shared mutable state:** the root of most concurrency bugs.
- **Race condition:** correctness depends on timing/interleaving. **Data race:** conflicting unsynchronized accesses to the same memory, at least one a write.
- **Critical section / mutual exclusion:** code touching shared state that only one task may run at a time; **lock** enforces it; **atomic operation** is indivisible.
- **Deadlock:** tasks wait on each other forever. **Starvation:** a task never gets resources. **Livelock:** tasks keep reacting but make no progress.
- **Thread safety:** correct behavior under concurrent use (immutability, confinement, ownership, synchronization).
- **Message passing/queues:** coordinate by exchanging work instead of sharing state; **backpressure** limits producers.

## Mental Model

```text
Tasks interleave → shared mutable state + unsafe interleaving = bug
Reduce risk in order:
  1. avoid sharing (confine / immutable / message passing)
  2. else protect invariants (locks / atomics, consistent lock ordering)
  3. then verify with execution traces, not hope
Choose model by workload: threads, processes, or async (I/O-bound vs CPU-bound)
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Concurrency vs parallelism | Overlap in time vs simultaneous execution |
| Process vs thread vs async task | Isolation/memory sharing/scheduling differ |
| Race condition vs data race | Timing-dependent logic bug vs unsynchronized conflicting access |
| Atomicity vs mutual exclusion | Indivisible op vs exclusive section |
| Synchronization vs communication | Coordinating access vs exchanging work |
| Deadlock vs starvation vs livelock | Different ways progress stops |
| Thread-safe vs correct | Safe concurrent use ≠ meets requirements |
| ENG-10 conceptual vs distributed locks/consensus | Single-program reasoning vs distributed coordination |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Coarse lock | Simple, safe | Contention, poor scaling |
| Fine-grained locks | Concurrency | Deadlock risk, complexity |
| Threads | Shared memory, CPU use (language-dependent) | Races, debugging difficulty |
| Processes | Isolation | Communication cost, memory |
| Async I/O | Many waits cheaply | Blocking call stalls loop; CPU work unsuited |
| Message passing | Less shared state | Ordering, queue growth, latency |
| Unbounded queues | Never block producers | Memory growth, hidden overload |

## Common Failure Modes

- Check-then-act / read-modify-write without protection (lost updates)
- Inconsistent lock acquisition order → deadlock
- Holding a lock during slow I/O or callbacks
- Assuming `a += 1` or a collection operation is atomic
- Blocking call inside async code freezing all tasks
- Producer outrunning consumer with no backpressure
- "Fixing" a race with sleeps or retries (hides it)
- Adding concurrency where sequential code was fast enough

## Interview Traps

- "Concurrency and parallelism are the same"
- "Python/another language makes races impossible" (language-dependent claims without nuance)
- "Add a lock everywhere"
- "It passed 100 runs, so no race"
- "More threads means faster"
- Drifting into distributed locks/consensus or broker design (out of scope)

## High-Value Interview Questions

1. Race condition vs data race — give an example of each.
2. How can a deadlock occur, and how do you prevent it?
3. When would you choose async over threads or processes?
4. How would you redesign code to avoid shared mutable state?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Concurrency / execution models | [`docs/01-ENG/ENG-10-Concurrency-Fundamentals/01-Concurrency-Fundamentals.md`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/01-Concurrency-Fundamentals.md) · [`02-Execution-Models-and-Shared-State.md`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/02-Execution-Models-and-Shared-State.md) | Compressed |
| Races / synchronization | [`03-Race-Conditions-and-Data-Races.md`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/03-Race-Conditions-and-Data-Races.md) · [`04-Synchronization-Fundamentals.md`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/04-Synchronization-Fundamentals.md) | Compressed |
| Deadlocks / thread safety | [`05-Deadlocks-and-Related-Problems.md`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/05-Deadlocks-and-Related-Problems.md) · [`06-Thread-Safety-and-Safe-Shared-State-Design.md`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/06-Thread-Safety-and-Safe-Shared-State-Design.md) | Compressed |
| Communication / models | [`07-Communication-and-Coordination-Between-Tasks.md`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/07-Communication-and-Coordination-Between-Tasks.md) · [`08-Concurrency-Models-and-Practical-Trade-offs.md`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/08-Concurrency-Models-and-Practical-Trade-offs.md) | Compressed |
| Failure analysis / decisions | [`09-Concurrency-Failure-Analysis.md`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/09-Concurrency-Failure-Analysis.md) · [`10-Concurrency-Design-Decisions-and-Engineering-Practices.md`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/10-Concurrency-Design-Decisions-and-Engineering-Practices.md) | Compressed |
| Scope | [`docs/01-ENG/ENG-10-Concurrency-Fundamentals/Readme.md`](../../../docs/01-ENG/ENG-10-Concurrency-Fundamentals/Readme.md) | Boundaries |

## Notes

- Process/thread basics → ENG-01; testing/debugging/profiling of failures → ENG-08. Production workloads → PROD; larger systems and distributed coordination → ENT/later domains.
