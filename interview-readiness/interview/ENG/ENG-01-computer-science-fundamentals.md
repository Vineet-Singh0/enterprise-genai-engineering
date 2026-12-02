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
A program is a passive artifact: instructions and data residing on storage. A process is a live execution of that program under OS control—own address space, CPU register state, open handles, and a lifecycle from creation through termination. One program can spawn many processes, each with independent memory and resources, so bugs or state in one need not affect another. The common misconception is treating “program” and “process” as synonyms; that blurs static vs running entities. When diagnosing crashes, leaks, or “the app won’t start,” reason about process state and OS management, not merely the binary on disk. Concurrency correctness inside a process is ENG-10’s concern, not ENG-01’s.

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
The CPU repeatedly fetches an instruction, decodes it, executes it, and writes results back. Registers sit at the top of the hierarchy and hold operands and control state with the lowest latency; caches keep recently or nearby memory contents close so most accesses avoid slow trips to main memory. Throughput therefore depends as much on data locality as on arithmetic. The boundary: a correct instruction stream still stalls if working sets thrash caches. The misconception is “the CPU just runs lines of code”—that skips the memory path that often dominates wall time. When performance matters, ask whether the bottleneck is compute or data movement before rewriting algorithms.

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
Fast memory is physically costly and capacity-limited; large memory is cheaper per bit but slower. A hierarchy—registers, caches, RAM, secondary storage—exploits temporal and spatial locality so most accesses hit fast levels while overall capacity and cost stay practical. It is an economic and physical compromise, not an arbitrary layering. The trade-off: miss rates and page faults can erase the benefit when locality is poor. Listing layer names without explaining locality is the weak answer. Decision cue: design and measure for locality first; only then consider buying more RAM or changing storage tiers.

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
Sequential traversal exhibits spatial locality: a cache line fetched once serves several consecutive elements, so most accesses hit. Scattered access causes frequent cache and TLB misses and forces repeated trips to slower memory, so wall time diverges even when instruction counts match. Data movement, not arithmetic, dominates. The misconception—“same work means same time”—ignores the hierarchy. Boundary: microbenchmarks that fit in cache can hide this until production data sizes grow. Decision: prefer contiguous layouts and sequential access patterns when performance is I/O- or memory-bound; profile miss behavior before blaming the algorithm’s flop count.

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
The OS locates the executable, creates a process and virtual address space, maps or loads code and data (often lazily via demand paging), initializes stack and registers, and schedules the process onto a CPU. Execution begins at the entry point; on exit the OS reclaims memory and file descriptors. Every step involves OS mediation—not “the CPU just loads the file.” The boundary: details of loaders and dynamic linking vary by platform, but the process model is shared. Misconception: treating launch as a single opaque “run” step. When startups fail, distinguish missing binaries, mapping/permission errors, and post-entry crashes; environment and shell tooling deepen in ENG-05.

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
The OS manages CPU scheduling, memory allocation and protection, filesystems, device access, and isolation between programs. If every application touched hardware directly, concurrent use would cause conflicts, corruption, and security breaches—no trusted arbiter for shared resources. The OS therefore exposes safer abstractions (processes, files, sockets) and mediates privileged operations. Trade-off: mediation adds overhead and policy constraints versus raw hardware control. Misconception: equating the OS with a GUI or app store. Decision: when debugging resource or permission failures, ask which OS abstraction and policy is involved before blaming application logic alone.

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
Processes own separate address spaces: strong isolation and fault containment, but higher creation and IPC cost. Threads share a process address space: cheaper context and easy shared-memory cooperation, but unsynchronized access or a fatal fault can corrupt or kill siblings. Prefer processes when isolation, independent lifecycle, or separate resource limits matter; prefer threads for lightweight parallelism over shared in-memory structures—accepting ENG-10’s synchronization burden. Misconception: “threads are always faster, so always use threads.” Decision: choose isolation vs sharing from failure domains and communication needs, not from a default fashion.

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
Threads share one address space and process-wide resources, so memory corruption, an unhandled fatal signal, or resource exhaustion in one thread can tear down the whole process. Distinct processes are isolated by the OS: separate address spaces and resource accounting contain a crash to that process (barring shared external resources). This is the isolation-versus-sharing trade-off in practice. Misconception: “threads are inherently less stable”—stability follows the sharing model, not mystique. Decision: when failure containment matters more than cheap shared memory, favor process boundaries; when sharing is required, invest in ENG-10-style synchronization and fault handling inside the process.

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
Raw devices expose addressable blocks; a filesystem maps hierarchical names to those blocks, tracks metadata (size, permissions, timestamps, ownership), manages allocation and free space, and offers file and directory operations. It turns opaque storage into a structured, permissioned namespace applications can reason about. Trade-off: filesystem policy and journaling add overhead and failure modes (corruption, mount issues) beyond bare block I/O. Misconception: “the filesystem is just where files sit on disk”—that skips the abstraction layer. Decision: when diagnosing missing files or permission errors, separate path/namespace issues from device capacity and block-level health; Linux path tooling lives in ENG-05.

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
Buffering batches small reads and writes into fewer, larger device operations, cutting syscall and device overhead and often improving throughput. The risk: a successful write call may only update a buffer—data is not yet durable—so crashes or power loss can lose recent writes, and other processes may read stale views until flush. Durability-critical paths must `flush`/`fsync` (or equivalent) deliberately. Misconception: “buffering is always faster with no downside.” Decision: choose buffering for throughput-sensitive bulk I/O; force sync at commit points for crash consistency. Database durability mechanisms deepen in ENG-07, not here.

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
Low CPU with high latency usually means the process is waiting: blocked on disk or network I/O, stalled under memory pressure and paging, or waiting on another process/thread or lock. Attribute the bottleneck—compute versus waiting on the hierarchy or devices—before rewriting algorithms. Measurement tooling and profiling practice belong to ENG-08; ENG-01 supplies the mental model. Misconception: immediately “optimize the algorithm” when the CPU is idle. Decision: confirm whether the process is runnable or blocked, identify which resource it awaits, then optimize that path (I/O batching, locality, reducing waits)—not speculative CPU micro-optimizations.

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
RAM and disk are different resources. Exhausted physical memory can force heavy swapping (orders-of-magnitude slowdown) or trigger the OS to terminate processes, even when disk free space is abundant. The OS accounts memory per process and may enforce limits independent of storage capacity. Misconception: “free disk means resources are fine.” Boundary: disk-full failures look different (write errors, failed creates); do not conflate them with OOM. Decision: inspect memory use, swap activity, and process limits first; only then consider storage. Database buffer/cache behavior is ENG-07; Linux tooling for inspection is ENG-05.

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
