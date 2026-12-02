---
artifact_type: cheatsheet
mode: compress
canonical_lessons:
  - ENG-01.01
  - ENG-01.02
  - ENG-01.03
  - ENG-01.04
  - ENG-01.05
  - ENG-01.06
  - ENG-01.07
  - ENG-01.08
  - ENG-01.README
concepts_recalled:
  - Computing system components and CPU execution
  - Memory hierarchy and program execution model
  - Operating system responsibilities
  - Processes threads filesystems and I/O
---

# Cheatsheet — ENG-01 Computer Science Fundamentals

> **Mode:** compress · Does **not** own Linux command usage (ENG-05), concurrency correctness (ENG-10), database internals (ENG-07), or production performance engineering

## Chapter

`ENG-01` — Computer Science Fundamentals

## Core Definition

- **Computing system:** hardware (CPU, memory, storage, I/O devices) plus software (OS, programs) cooperating to execute instructions.
- **CPU:** fetch → decode → execute instructions; registers and caches sit closest to it.
- **Memory hierarchy:** registers → cache → RAM → storage; faster is smaller and costlier. Locality makes it work.
- **Program execution:** a stored program is loaded, given an address space, scheduled on a CPU, and cleaned up on exit.
- **OS:** manages CPU time, memory, files, devices, and isolation between programs.
- **Process vs thread:** a process owns an address space and resources; threads are execution paths sharing that space.
- **Filesystem:** organizes persistent data into named files/directories over block storage.
- **I/O:** data movement between CPU/memory and devices; far slower than computation, so waiting dominates.

## Mental Model

```text
Program (on disk) → loaded → process (address space + resources)
  → scheduled onto CPU → instructions fetch/decode/execute
  → data moves registers ⇄ cache ⇄ RAM ⇄ storage/devices
  → OS mediates every shared resource (CPU, memory, files, devices)
Slowness question: compute-bound, memory-bound, or I/O-bound?
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Program vs process | Static file vs running instance with state |
| Process vs thread | Isolation vs shared address space |
| Memory (RAM) vs storage | Volatile/fast vs persistent/slower |
| Cache vs RAM | Hardware-managed speed layer vs main memory |
| User mode vs OS/kernel services | Programs request resources; the OS decides |
| Filesystem vs underlying storage device | Naming/structure vs raw blocks |
| ENG-01 concepts vs Linux/ENG-10 usage | Foundation vs practical command use / concurrency correctness |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Larger/more caches | Fewer slow memory trips | Cost, complexity, coherence concerns |
| Processes | Isolation, fault containment | Heavier creation, costlier communication |
| Threads | Cheap sharing, lighter | Shared-state hazards (see ENG-10) |
| Buffered I/O | Fewer slow device calls | Delayed visibility; data loss on crash |
| OS abstraction (files, processes) | Portability, safety | Overhead, hidden costs |

## Common Failure Modes

- Optimizing CPU work when the program is actually waiting on I/O
- Assuming memory access cost is uniform (ignoring locality/cache effects)
- Treating a thread as isolated from sibling threads
- Assuming a write is durable once the call returns (buffering)
- Confusing memory exhaustion with storage exhaustion
- Equating "program" with "process" when reasoning about resource use

## Interview Traps

- "More threads always means faster"
- "RAM and disk are just different sizes of the same thing"
- "The CPU runs my Python code directly"
- Reciting definitions without tracing what happens when a program starts
- Pulling in GenAI/GPU talk when the question is plain CS foundations

## High-Value Interview Questions

1. What happens between launching a program and its first instruction running?
2. Why does the memory hierarchy exist, and how does locality make it effective?
3. How do processes and threads differ in isolation, cost, and failure impact?
4. Why is I/O-bound work diagnosed differently from CPU-bound work?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| System overview / CPU | [`docs/01-ENG/ENG-01-Computer-Science-Fundamentals/01-Computing-Systems-Overview.md`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/01-Computing-Systems-Overview.md) · [`02-CPU-Architecture.md`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/02-CPU-Architecture.md) | Compressed |
| Memory hierarchy | [`docs/01-ENG/ENG-01-Computer-Science-Fundamentals/03-Memory-Hierarchy.md`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/03-Memory-Hierarchy.md) | Compressed |
| Program execution | [`docs/01-ENG/ENG-01-Computer-Science-Fundamentals/04-Program-Execution-Model.md`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/04-Program-Execution-Model.md) | Compressed |
| OS responsibilities | [`docs/01-ENG/ENG-01-Computer-Science-Fundamentals/05-Operating-System-Responsibilities.md`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/05-Operating-System-Responsibilities.md) | Compressed |
| Processes / threads | [`docs/01-ENG/ENG-01-Computer-Science-Fundamentals/06-Processes-and-Threads.md`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/06-Processes-and-Threads.md) | Compressed |
| Filesystems / I/O | [`07-Filesystems.md`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/07-Filesystems.md) · [`08-IO-Fundamentals.md`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/08-IO-Fundamentals.md) | Compressed |
| Scope | [`docs/01-ENG/ENG-01-Computer-Science-Fundamentals/README.md`](../../../docs/01-ENG/ENG-01-Computer-Science-Fundamentals/README.md) | Boundaries |

## Notes

- ENG-01 owns the conceptual foundations; Linux usage → ENG-05, concurrency correctness → ENG-10, storage engines → ENG-07. Later domains (PROD, LLM) reuse these concepts without re-teaching them.
