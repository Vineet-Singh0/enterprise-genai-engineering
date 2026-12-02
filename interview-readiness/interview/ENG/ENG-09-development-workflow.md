---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENG-09.01
  - ENG-09.02
  - ENG-09.03
  - ENG-09.04
  - ENG-09.05
  - ENG-09.06
  - ENG-09.07
  - ENG-09.08
  - ENG-09.README
concepts_tested:
  - Lifecycle requirements and acceptance criteria
  - Task breakdown and incremental implementation
  - Working with existing codebases
  - Dependency and build workflow
  - Documentation traceability and workflow automation
---

# Interview Set — Development Workflow (ENG-09)

> **Mode:** test · Canonical teaching remains in ENG-09  
> Git workflow (ENG-04), environment setup (ENG-05), testing (ENG-08), and full CI/CD/deployment are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from ENG-09 lesson interview sections.
- **New IR framing** for ambiguity handling, unfamiliar-code scenarios, and automation judgment.

---

## Q1 — Definition

### Question
What is the software development lifecycle, and why are feedback loops part of it?

### Expected Answer
It is the set of activities that carry a change from understanding the need through specification, planning, implementation, validation, and delivery. Feedback loops matter because new information—failed validation, discovered constraints, changed requirements—sends work back to earlier stages; treating it as strictly linear hides that.

### What the Interviewer Is Testing
Lifecycle as iterative system.

### Common Weak Answer
“Requirements, code, test, deploy — in that order, once.”

### Canonical Lesson
- ID: `ENG-09.01`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/01-Software-Development-Lifecycle.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Comparison

### Question
What is the difference between a requirement and an acceptance criterion?

### Expected Answer
A requirement states what the change must achieve; acceptance criteria are specific, verifiable conditions that determine when it is done. Criteria turn intent into something testable and reduce disagreement about completion.

### What the Interviewer Is Testing
Precision about “done.”

### Common Weak Answer
“They’re the same; just a list of features.”

### Canonical Lesson
- ID: `ENG-09.02`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/02-Requirements-and-Acceptance-Criteria.md`

### Difficulty
`junior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q3 — Scenario

### Question
You are asked to “make search faster.” How do you turn that into work you can start?

### Expected Answer
Clarify what “faster” means (which operation, current baseline, target, who is affected), define measurable acceptance criteria, identify constraints and unknowns, and ask or document assumptions. Only then break down tasks. Starting to code against an unmeasurable request invites rework.

### What the Interviewer Is Testing
Handling ambiguity.

### Common Weak Answer
“Start optimizing the obvious slow parts.”

### Canonical Lesson
- ID: `ENG-09.02`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/02-Requirements-and-Acceptance-Criteria.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q4 — How

### Question
How do you break a feature into tasks, and what makes a task well-formed?

### Expected Answer
Decompose by outcome into small, independently verifiable steps; identify dependencies and order; surface risky or unknown items early. A good task has a clear result, bounded size, and a way to check completion. Avoid tasks like “implement backend” that hide uncertainty.

### What the Interviewer Is Testing
Decomposition and dependency awareness.

### Common Weak Answer
“List every file I’ll edit.”

### Canonical Lesson
- ID: `ENG-09.03`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/03-Task-Breakdown-and-Work-Planning.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q5 — Why

### Question
Why implement incrementally instead of writing the whole feature and then testing?

### Expected Answer
Small steps give fast feedback, so a failure points to the latest small change. Big-bang changes combine many unknowns, making failures hard to localize and rollback costly. Incremental work keeps the system runnable and progress visible.

### What the Interviewer Is Testing
Feedback-loop reasoning.

### Common Weak Answer
“It’s just a habit; both end up the same.”

### Canonical Lesson
- ID: `ENG-09.04`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/04-Incremental-Implementation-Workflow.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q6 — Scenario

### Question
You join a team and must change behavior in a codebase you have never seen. What is your approach?

### Expected Answer
Run it first, find the entry point for the behavior, trace the path through code, read relevant tests, and locate the narrowest sensible change point. Confirm understanding with a small experiment or test before editing. Don’t try to read everything.

### What the Interviewer Is Testing
Targeted exploration strategy.

### Common Weak Answer
“Read the whole repo first,” or “search and edit the first match.”

### Canonical Lesson
- ID: `ENG-09.05`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/05-Working-with-Existing-Codebases.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q7 — Failure Analysis

### Question
A change looks correct and tests pass, but it breaks an unrelated feature after merge. How could exploring the codebase differently have prevented that?

### Expected Answer
Tracing callers and shared code before editing would reveal hidden consumers and shared state. Searching usages, reading tests around the area, and running the broader suite expose side effects. The failure came from changing code without understanding who depends on it.

### What the Interviewer Is Testing
Impact analysis.

### Common Weak Answer
“It was just bad luck; add more tests next time.”

### Canonical Lesson
- ID: `ENG-09.05`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/05-Working-with-Existing-Codebases.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`

---

## Q8 — Comparison

### Question
What is the difference between dependency resolution and a build, and why do both matter for a runnable result?

### Expected Answer
Dependency resolution determines and obtains the exact libraries and versions required; a build transforms source plus dependencies into a runnable artifact. Undeclared or drifting dependencies make builds unrepeatable even when the source is unchanged.

### What the Interviewer Is Testing
Build workflow understanding.

### Common Weak Answer
“Build means compile; dependencies are whatever is installed.”

### Canonical Lesson
- ID: `ENG-09.06`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/06-Dependency-and-Build-Workflow.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q9 — Debugging

### Question
A project builds on your machine but fails on a teammate’s. How do you investigate from a workflow perspective?

### Expected Answer
Compare declared versus actual inputs: tool and dependency versions, lock files, configuration, build steps, and platform. Find what is undeclared or differs, then declare it so builds are repeatable. Environment setup specifics are owned by ENG-05.

### What the Interviewer Is Testing
Reproducibility diagnosis.

### Common Weak Answer
“Tell them to reinstall.”

### Canonical Lesson
- ID: `ENG-09.06`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/06-Dependency-and-Build-Workflow.md`

### Difficulty
`mid`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q10 — Why

### Question
Why does documentation need to change with the code, and what is change traceability?

### Expected Answer
Stale documentation misleads readers and loses intent. Traceability links a change to its reason (requirement or issue), its implementation, and affected docs, so later engineers can understand why it exists. Updating docs is part of finishing the change, not an afterthought.

### What the Interviewer Is Testing
Maintenance mindset.

### Common Weak Answer
“Code is self-documenting.”

### Canonical Lesson
- ID: `ENG-09.07`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/07-Documentation-and-Change-Traceability.md`

### Difficulty
`junior`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q11 — Trade-off

### Question
How do you decide whether a repetitive task is worth automating?

### Expected Answer
Compare frequency, manual effort, and error risk against the cost of building and maintaining automation. Ensure the process is understood and stable first; otherwise you automate a bad process. Automation needs clear failure handling, logging, and ownership. Full CI/CD design is outside this scope.

### What the Interviewer Is Testing
Automation judgment.

### Common Weak Answer
“Automate everything as early as possible.”

### Canonical Lesson
- ID: `ENG-09.08`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/08-Development-Workflow-Automation.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q12 — Architecture

### Question
Walk through how you would carry a non-trivial change from request to completion, naming where you loop back.

### Expected Answer
Clarify requirements and acceptance criteria; break into tasks; explore affected code; implement incrementally with validation; resolve dependency or build issues as they appear; update docs and records; automate repetitive steps. Loop back when exploration reveals wrong assumptions, validation fails, or requirements change.

### What the Interviewer Is Testing
Integrated workflow reasoning.

### Common Weak Answer
A linear list of steps with no feedback or decision points.

### Canonical Lesson
- ID: `ENG-09.01` / `ENG-09.README`
- Path: `docs/01-ENG/ENG-09-Development-Workflow/Readme.md`

### Difficulty
`senior`

### Tags
- type: `architecture`
- origin: `new-ir`
