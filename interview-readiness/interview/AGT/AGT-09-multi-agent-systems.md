---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - AGT-09.01
  - AGT-09.02
  - AGT-09.03
  - AGT-09.README
concepts_tested:
  - Single-agent vs multi-agent architecture
  - Delegation, supervision, and coordination
  - Multi-agent state, communication, failure, and termination
---

# Interview Set — Multi-Agent Systems (AGT-09)

> **Mode:** test · Canonical teaching remains in AGT-09  
> A2A protocol design (AGT-08), workflows (AGT-06), and safety (AGT-11) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from AGT-09 lesson interview sections.
- **New IR framing** for multi-agent vs A2A boundary questions.

---

## Q1 — Why

### Question
Why would you use more than one agent?

### Expected Answer
Legitimate reasons include specialization, responsibility separation, independent execution, isolation, independent ownership, meaningful parallelism, or different operational constraints. The question is why more than one agent is needed, not how to add agents. Benefit must justify coordination cost—communication, state, failure propagation, and debugging complexity. Trade-off: more agents add specialization potential while multiplying communication, state, failure propagation, and debugging cost—split only for a named responsibility boundary.
Misconception: “multiple agents are smarter together.” Decision cue: name a concrete responsibility or constraint that a single agent cannot hold cleanly; if you cannot, keep one agent.

### What the Interviewer Is Testing
Justification discipline.

### Common Weak Answer
“Multiple agents are smarter together.”

### Canonical Lesson
- ID: `AGT-09.01`
- Path: `docs/05-AGT/AGT-09-Multi-Agent-Systems/01-Single-Agent-vs-Multi-Agent-Architecture.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q2 — Trade-off

### Question
When is a single agent the better choice?

### Expected Answer
Prefer a single agent when responsibilities are tightly coupled, dependencies are frequent, communication and repeated context transfer would be costly, debugging clarity matters, or no measurable benefit from splitting exists. Splitting for artificial specialization adds coordination cost without gain. Trade-off: artificial specialization for “scale” creates handoff tax without isolation benefit; collapse until a real ownership or constraint boundary appears.
Misconception: “multi-agent scales better, always.” Decision cue: if frequent handoffs and shared context dominate the design, collapse into one agent until a real isolation or ownership boundary appears.

### What the Interviewer Is Testing
Restraint.

### Common Weak Answer
“Multi-agent scales better, always.”

### Canonical Lesson
- ID: `AGT-09.01`
- Path: `docs/05-AGT/AGT-09-Multi-Agent-Systems/01-Single-Agent-vs-Multi-Agent-Architecture.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q3 — Boundary

### Question
Is multi-agent architecture the same as using the A2A protocol?

### Expected Answer
No. AGT-09 decides how responsibilities are divided, delegated, supervised, and coordinated. AGT-08 covers interoperability protocols such as A2A for agents across boundaries. A multi-agent system can be built without any specific protocol, and adopting a protocol does not justify the multi-agent design. Ownership: AGT-09 justifies responsibility splits; AGT-08 supplies interop (e.g., A2A)—protocol adoption neither implies nor validates multi-agent architecture.
Misconception: “multi-agent just means agents talking over A2A.” Decision cue: justify the architecture in AGT-09 terms first; choose A2A only when independent agent systems need a standardized interop boundary.

### What the Interviewer Is Testing
AGT-09 ↔ AGT-08 boundary.

### Common Weak Answer
“Multi-agent just means agents talking over A2A.”

### Canonical Lesson
- ID: `AGT-09.01` / `AGT-09.README`
- Path: `docs/05-AGT/AGT-09-Multi-Agent-Systems/01-Single-Agent-vs-Multi-Agent-Architecture.md`

### Difficulty
`mid`

### Tags
- type: `boundary`
- origin: `new-ir`

---

## Q4 — Definition

### Question
What belongs in a delegation contract?

### Expected Answer
A delegation contract should include the responsibility being delegated, the context needed, the expected result, completion criteria, and failure handling. Without these, delegation is ambiguous and the delegator cannot supervise or know when to accept, retry, or reassign. The mechanism is explicit ownership transfer with measurable done-ness. Trade-off: prompt-only handoffs are quick and leave supervision impossible—without completion and failure criteria, the delegator cannot accept, retry, or reassign.
Misconception: “send the sub-agent a prompt.” Decision cue: if you cannot state completion and failure criteria, you are not ready to delegate—write the contract before routing work.

### What the Interviewer Is Testing
Delegation rigor.

### Common Weak Answer
“Send the sub-agent a prompt.”

### Canonical Lesson
- ID: `AGT-09.02`
- Path: `docs/05-AGT/AGT-09-Multi-Agent-Systems/02-Delegation-Supervision-and-Agent-Coordination.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q5 — Definition

### Question
Distinguish delegation, supervision, and coordination.

### Expected Answer
Delegation asks who should perform a responsibility. Supervision asks whether delegated work is progressing and acceptable. Coordination asks how independent responsibilities remain aligned—sequencing, dependencies, handoffs, aggregation, and conflict or resource resolution. They are related control concerns, not one synonym. Trade-off: collapsing assign/monitor/align into one “manager tells others” mechanism produces fire-and-forget handoffs with no progress or conflict visibility.
Misconception: “all three mean the manager agent tells others what to do.” Decision cue: design separate mechanisms for assign, monitor, and align—otherwise you get fire-and-forget handoffs with no progress visibility.

### What the Interviewer Is Testing
Responsibility vocabulary.

### Common Weak Answer
“All three mean the manager agent tells others what to do.”

### Canonical Lesson
- ID: `AGT-09.02`
- Path: `docs/05-AGT/AGT-09-Multi-Agent-Systems/02-Delegation-Supervision-and-Agent-Coordination.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q6 — Debugging

### Question
Two agents keep handing the same task back and forth. What do you inspect and change?

### Expected Answer
This pattern looks like circular delegation or excessive handoffs. Inspect delegation contracts, completion criteria, and routing rules to see why neither agent considers the work finished. Add explicit ownership, handoff limits, and loop detection, and clarify who may finalize the work. Trade-off: prompt-only “stop looping” fails when completion criteria and ownership are undefined—fix contracts, handoff limits, and loop detectors from traces.
Misconception: “tell the agents to stop” without structural fixes. Decision cue: if traces show A→B→A with incomplete completion criteria, fix ownership and loop detectors before tuning prompts.

### What the Interviewer Is Testing
Anti-pattern recognition.

### Common Weak Answer
“Tell the agents to stop.”

### Canonical Lesson
- ID: `AGT-09.02`
- Path: `docs/05-AGT/AGT-09-Multi-Agent-Systems/02-Delegation-Supervision-and-Agent-Coordination.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `adapted-curriculum`

---

## Q7 — Why

### Question
Why is a timeout not proof that another agent failed?

### Expected Answer
The peer may be slow, the message delayed, or the work completed with a lost response. Treating timeout as certain failure risks duplicate work or conflicting effects. Distinguish sent, delivered, processed, accepted, and completed, and verify before retry or reassign. Trade-off: treating timeout as failure launches duplicate owners; verifying status/idempotency costs time but prevents conflicting side effects.
Misconception: “if it doesn’t respond, it failed—reassign.” Decision cue: on timeout, check status/idempotency before launching a second owner of the same responsibility.

### What the Interviewer Is Testing
Uncertainty in distributed coordination.

### Common Weak Answer
“If it doesn’t respond, it failed—reassign.”

### Canonical Lesson
- ID: `AGT-09.03`
- Path: `docs/05-AGT/AGT-09-Multi-Agent-Systems/03-Multi-Agent-State-Communication-Failure-and-Termination.md`

### Difficulty
`senior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q8 — Definition

### Question
Distinguish local, shared, and coordination state, and shared visibility from shared ownership.

### Expected Answer
Local state belongs to one agent; shared state is visible to several; coordination state tracks delegation, progress, and dependencies. Visibility lets agents see data; ownership defines who may change it. Without ownership, shared state invites conflicting writes. Trade-off: shared visibility without single-writer (or explicit concurrency) ownership invites conflicting writes that local state would have prevented.
Misconception: “shared state means everyone can edit.” Decision cue: for every shared datum, name a single writer (or explicit concurrency protocol); grant others read visibility without default write rights.

### What the Interviewer Is Testing
State-ownership clarity.

### Common Weak Answer
“Shared state means everyone can edit.”

### Canonical Lesson
- ID: `AGT-09.03`
- Path: `docs/05-AGT/AGT-09-Multi-Agent-Systems/03-Multi-Agent-State-Communication-Failure-and-Termination.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q9 — Scenario

### Question
A sub-agent fails mid-task. How do you contain the failure so it doesn’t cascade?

### Expected Answer
Detect via supervision, classify the failure, and avoid blind retry. Retry, reassign, degrade, or escalate according to the delegation contract. Prevent propagation by isolating dependents, marking affected work, and keeping coordination state accurate. Broader safety containment strategy may reference AGT-11; multi-agent containment starts with accurate coordination state. Trade-off: global restarts feel decisive and amplify blast radius; quarantine the failed responsibility, update coordination state, then apply the contract’s recovery (broader containment → AGT-11).
Misconception: “restart all agents.” Decision cue: quarantine the failed responsibility, update dependents, then apply the contract’s recovery action—never fan out a global restart as the first move.

### What the Interviewer Is Testing
Failure propagation control.

### Common Weak Answer
“Restart all agents.”

### Canonical Lesson
- ID: `AGT-09.03`
- Path: `docs/05-AGT/AGT-09-Multi-Agent-Systems/03-Multi-Agent-State-Communication-Failure-and-Termination.md`

### Difficulty
`senior`

### Tags
- type: `scenario`
- origin: `adapted-curriculum`

---

## Q10 — Definition

### Question
Distinguish deadlock from livelock, and completion from termination.

### Expected Answer
Deadlock: agents wait on each other and make no progress. Livelock: agents stay active but make no progress—busy without advancement. Completion means the goal’s work is done; termination means the whole system, including delegates, has stopped cleanly. Both completion and termination need explicit conditions. Trade-off: equating completion with termination leaves delegates running after the goal is done—or stops the system while work remains unfinished.
Misconception: “done and stopped are the same.” Decision cue: define completion criteria for the goal and separate termination criteria that stop all delegates; add detectors for wait-cycles and no-progress activity.

### What the Interviewer Is Testing
Termination semantics.

### Common Weak Answer
“Done and stopped are the same.”

### Canonical Lesson
- ID: `AGT-09.03`
- Path: `docs/05-AGT/AGT-09-Multi-Agent-Systems/03-Multi-Agent-State-Communication-Failure-and-Termination.md`

### Difficulty
`senior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q11 — Architecture

### Question
Compare hierarchical, peer-to-peer, and pipeline multi-agent patterns.

### Expected Answer
Hierarchical: a supervisor delegates and aggregates—clear control, with coordinator bottleneck risk. Peer-to-peer: agents interact directly—flexible, with risks of hidden coupling and conflict. Pipeline: sequential specialists—simple flow, limited mid-stream adaptation. No pattern is universally superior; choose by dependency structure and failure needs. Trade-off: hierarchical control clarifies authority but bottlenecks; peer flexibility hides coupling; pipelines simplify flow but limit mid-stream adaptation—match pattern to dependency/failure needs.
Misconception: “hierarchical is always best.” Decision cue: map dependencies and failure domains first, then pick the pattern whose control and failure properties match—not the one that looks most “agentic.”

### What the Interviewer Is Testing
Pattern trade-offs.

### Common Weak Answer
“Hierarchical is always best.”

### Canonical Lesson
- ID: `AGT-09.01`
- Path: `docs/05-AGT/AGT-09-Multi-Agent-Systems/01-Single-Agent-vs-Multi-Agent-Architecture.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `adapted-curriculum`
