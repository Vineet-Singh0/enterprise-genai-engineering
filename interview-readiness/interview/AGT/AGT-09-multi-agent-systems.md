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
Legitimate reasons: specialization, responsibility separation, independent execution, isolation, independent ownership, meaningful parallelism, or different operational constraints. The question is why more than one agent is needed, not how to add agents. Benefit must justify coordination cost.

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
When responsibilities are tightly coupled, dependencies are frequent, communication and repeated context transfer would be costly, debugging matters, or no measurable benefit from splitting exists. Splitting for artificial specialization adds cost without gain.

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
No. AGT-09 decides how responsibilities are divided, delegated, supervised, and coordinated. AGT-08 covers interoperability protocols such as A2A for agents across boundaries. A multi-agent system can be built without any specific protocol, and adopting a protocol does not justify the multi-agent design.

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
The responsibility being delegated, the context needed, the expected result, completion criteria, and failure handling. Without these, delegation is ambiguous and the delegator cannot supervise or know when to accept or retry.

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
Delegation asks who should perform a responsibility. Supervision asks whether delegated work is progressing and acceptable. Coordination asks how independent responsibilities remain aligned—sequencing, dependencies, handoffs, aggregation, and conflict or resource resolution.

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
This looks like circular delegation or excessive handoffs. Inspect delegation contracts, completion criteria, and routing. Add explicit ownership, handoff limits, and loop detection, and clarify who may finalize.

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
The agent may be slow, the message delayed, or the work completed with a lost response. Treating timeout as certain failure risks duplicate work or conflicting effects. Distinguish sent, delivered, processed, accepted, and completed, and verify before retry or reassign.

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
Local state belongs to one agent; shared state is visible to several; coordination state tracks delegation, progress, and dependencies. Visibility lets agents see data; ownership defines who may change it. Without ownership, shared state invites conflicting writes.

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
Detect via supervision, classify the failure, and avoid blind retry. Retry, reassign, degrade, or escalate according to the delegation contract. Prevent propagation by isolating dependents, marking affected work, and keeping coordination state accurate.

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
Deadlock: agents wait on each other and make no progress. Livelock: agents stay active but make no progress. Completion means the goal’s work is done; termination means the whole system, including delegates, has stopped cleanly. Both need explicit conditions.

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
Hierarchical: a supervisor delegates and aggregates—clear control, coordinator bottleneck risk. Peer-to-peer: agents interact directly—flexible, risks hidden coupling and conflict. Pipeline: sequential specialists—simple flow, limited adaptation. No pattern is universally superior; choose by dependency structure and failure needs.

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
