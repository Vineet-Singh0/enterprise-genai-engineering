---
artifact_type: interview-question-set
mode: test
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
concepts_tested:
  - Computing system components and CPU execution
  - Memory hierarchy and program execution model
  - Operating system responsibilities
  - Processes threads filesystems and I/O
---

# Interview Set — Computer Science Fundamentals (ENG-01)

> **Mode:** test · Canonical teaching remains in ENG-01  
> Linux usage (ENG-05), concurrency correctness (ENG-10), and database internals (ENG-07) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from ENG-01 lesson interview sections.
- **New IR framing** for execution tracing, bottleneck attribution, and boundary questions.

---

## Q1 — Definition

### Question
What is the difference between a program and a process?

### Expected Answer
A program is a passive set of instructions and data stored on disk. A process is a running instance: it has an address space, CPU state, open resources, and an OS-managed lifecycle. One program can back many processes, each with independent state.

### What the Interviewer Is Testing
Precision on static vs running entities.

### Common Weak Answer
“They’re the same thing; a process is just a program.”

### Canonical Lesson
- ID: `ENG-01.04`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/04-Program-Execution-Model.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — How

### Question
Describe how a CPU executes an instruction, and why registers and caches matter.

### Expected Answer
The CPU fetches an instruction, decodes it, executes it, and writes results back, repeating continuously. Registers hold operands immediately; caches keep recently used memory close so the CPU avoids slow trips to RAM. Throughput depends heavily on how often data is found nearby.

### What the Interviewer Is Testing
Basic CPU execution model and the link to memory speed.

### Common Weak Answer
“The CPU just runs the code line by line.”

### Canonical Lesson
- ID: `ENG-01.02`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/02-CPU-Architecture.md`

### Difficulty
`junior`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q3 — Why

### Question
Why does a memory hierarchy exist instead of using one large, fast memory?

### Expected Answer
Fast memory is expensive and small; large memory is cheaper but slower. A hierarchy exploits locality—programs reuse nearby and recently used data—so most accesses hit fast levels while capacity and cost stay practical. It is an economic and physical compromise, not an accident.

### What the Interviewer Is Testing
Understanding the reason behind the design, not just the layers.

### Common Weak Answer
Listing registers, cache, RAM, disk with no reason for the layering.

### Canonical Lesson
- ID: `ENG-01.03`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/03-Memory-Hierarchy.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q4 — Scenario

### Question
Two loops do identical arithmetic over the same large array, but one traverses it sequentially and the other jumps around. Why might their speeds differ sharply?

### Expected Answer
Sequential access exhibits spatial locality: cache lines fetched once serve several elements. Scattered access causes frequent cache misses and slow memory fetches. The instruction count is the same; time differs because data movement dominates.

### What the Interviewer Is Testing
Applying locality to explain performance, not just defining it.

### Common Weak Answer
“They do the same work so they must take the same time.”

### Canonical Lesson
- ID: `ENG-01.03`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/03-Memory-Hierarchy.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q5 — How

### Question
Trace what happens from launching a program to its first instruction running.

### Expected Answer
The OS locates the executable, creates a process and address space, loads code/data (often lazily), sets up stack and initial state, and schedules it on a CPU. Execution begins at the entry point; on exit the OS reclaims memory and handles. Each step involves the OS, not just the CPU.

### What the Interviewer Is Testing
End-to-end execution model and OS role.

### Common Weak Answer
“The code is just loaded and runs.”

### Canonical Lesson
- ID: `ENG-01.04`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/04-Program-Execution-Model.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q6 — Definition

### Question
What are the main responsibilities of an operating system, and why can’t applications just access hardware directly?

### Expected Answer
The OS manages CPU scheduling, memory, files, devices, and isolation. Direct hardware access by every application would allow conflicts, corruption, and security violations. The OS arbitrates shared resources and exposes safer abstractions such as files and processes.

### What the Interviewer Is Testing
Resource management and protection as the OS purpose.

### Common Weak Answer
“The OS is the thing with the GUI and apps.”

### Canonical Lesson
- ID: `ENG-01.05`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/05-Operating-System-Responsibilities.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q7 — Comparison

### Question
Compare processes and threads. When would you prefer each?

### Expected Answer
Processes have separate address spaces: strong isolation and fault containment, but costlier creation and communication. Threads share an address space: cheaper and easy to share data, but a bug or unsynchronized access affects siblings. Prefer processes for isolation and independence; threads for lightweight cooperation on shared data, accepting ENG-10’s correctness burden.

### What the Interviewer Is Testing
Trade-off reasoning and awareness of shared-state risk.

### Common Weak Answer
“Threads are faster so always use threads.”

### Canonical Lesson
- ID: `ENG-01.06`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/06-Processes-and-Threads.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q8 — Why

### Question
Why can one thread crash an entire process, but one process crashing usually does not crash others?

### Expected Answer
Threads share the process’s address space and resources, so memory corruption or an unhandled fatal fault in one can bring down the whole process. Processes are isolated by the OS, which contains the failure to that process. This is the isolation-vs-sharing trade-off in practice.

### What the Interviewer Is Testing
Isolation model understanding.

### Common Weak Answer
“Threads are less stable than processes.”

### Canonical Lesson
- ID: `ENG-01.06`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/06-Processes-and-Threads.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `new-ir`

---

## Q9 — Definition

### Question
What does a filesystem provide on top of raw storage?

### Expected Answer
It maps human-meaningful names and hierarchies to data blocks, tracks metadata (size, permissions, timestamps), manages allocation and free space, and offers file operations. Storage devices only expose blocks; the filesystem gives them structure and meaning.

### What the Interviewer Is Testing
Abstraction layer comprehension.

### Common Weak Answer
“It’s where files are stored on disk.”

### Canonical Lesson
- ID: `ENG-01.07`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/07-Filesystems.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q10 — Trade-off

### Question
What does buffered I/O gain, and what risk does it introduce?

### Expected Answer
Buffering batches data to reduce expensive device interactions, improving throughput. The risk is that data accepted by a write call may not be durable yet, so a crash or power loss can lose it, and other readers may see stale data. Durability-critical code must flush or sync explicitly.

### What the Interviewer Is Testing
I/O cost awareness and durability caution.

### Common Weak Answer
“Buffering is always faster and has no downside.”

### Canonical Lesson
- ID: `ENG-01.08`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/08-IO-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q11 — Debugging

### Question
A program is slow but CPU usage is low. How do you reason about the cause using ENG-01 concepts?

### Expected Answer
Low CPU suggests the program is waiting: on disk, network, or other devices (I/O-bound), blocked on memory pressure/paging, or waiting for another process or thread. Check where time is spent and whether the process is blocked, rather than optimizing computation. Measurement tooling belongs to ENG-08.

### What the Interviewer Is Testing
Bottleneck attribution before optimization.

### Common Weak Answer
“Rewrite the algorithm to be faster.”

### Canonical Lesson
- ID: `ENG-01.08`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/08-IO-Fundamentals.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q12 — Failure Analysis

### Question
A machine has plenty of free disk but processes are being killed or slowing sharply. Which ENG-01 distinctions help explain this?

### Expected Answer
RAM and storage are different resources. Exhausted memory can trigger paging/swapping (very slow) or OS termination of processes, regardless of free disk space. The OS manages memory per process, so diagnosis requires looking at memory use and limits, not storage capacity.

### What the Interviewer Is Testing
Distinguishing memory from storage and OS resource management.

### Common Weak Answer
“There’s free disk, so resources must be fine.”

### Canonical Lesson
- ID: `ENG-01.03` / `ENG-01.05`
- Path: `docs/01-ENG/ENG-01-Computer-Science-Fundamentals/03-Memory-Hierarchy.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`
