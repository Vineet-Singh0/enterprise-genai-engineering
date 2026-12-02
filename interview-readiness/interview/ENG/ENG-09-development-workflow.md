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
The software development lifecycle is the set of activities that carry a change from understanding need through specification, planning, implementation, validation, and delivery (and often operation/feedback). Feedback loops matter because failed validation, discovered constraints, or changed requirements send work back to earlier stages—treating the process as a single forward pass hides reality. Misconception: “requirements → code → test → deploy, once.” Boundary: ENG-09 owns the workflow mindset; Git mechanics are ENG-04 and CI/CD platforms are elsewhere. Decision: design work so each stage can fail cheaply and return with evidence rather than pushing uncertainty downstream.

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
A requirement states what the change must achieve—the intent and constraints in stakeholder language. Acceptance criteria are specific, verifiable conditions that decide when that requirement is done, turning intent into checks you can demo or automate. Without criteria, “done” stays political. Misconception: treating them as the same feature list. Trade-off: overly vague criteria invite rework; overly narrow ones miss the real need. Decision: refuse to start implementation until at least a draft of measurable acceptance exists, and refine criteria when exploration reveals better measures. Testing how you verify them deepens in ENG-08.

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
Clarify what “faster” means: which operation or user path, current baseline, target, and who is affected; write measurable acceptance criteria; list constraints (correctness, cost) and unknowns; document assumptions explicitly. Only then break into tasks. Coding against an unmeasurable slogan invites thrashing because “done” cannot be checked. Misconception: “optimize the obvious slow parts” immediately. Boundary: profiling technique is ENG-08; here the skill is turning ambiguity into a contract. Decision: if stakeholders cannot name a metric, propose one (e.g., p95 latency for a named endpoint) and get agreement before spending implementation capacity.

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
Decompose by outcome into small, independently verifiable steps; map dependencies and order; pull risky or unknown items forward so learning happens early. A well-formed task has a clear result, bounded size, and an explicit check for completion—not “implement backend.” Misconception: listing every file you might edit as a plan. Trade-off: tasks too large hide risk; tasks too tiny create overhead. Decision: if you cannot state how you will know a task is done, split or clarify it before starting. Track dependencies so blocked work is visible.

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
Small increments yield fast feedback: a failure points at the latest small change, making localization and rollback cheap. Big-bang delivery combines many unknowns so failures are hard to attribute and costly to reverse. Incremental work keeps the system closer to runnable and makes progress visible to reviewers. Misconception: “both end the same.” Boundary: test design is ENG-08; commit/PR size discipline is ENG-04—ENG-09 owns the implementation rhythm. Decision: ship thin vertical slices that meet a slice of acceptance criteria rather than horizontal layers that cannot be validated until the end.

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
Run the system first; find the entry point for the target behavior; trace the call path; read nearby tests and docs; locate the narrowest sensible change point. Confirm understanding with a small experiment or failing test before editing broadly. Do not attempt to read the entire repository. Misconception: “read everything first” or “search-and-edit the first match.” Decision: time-box exploration, write down the path you found, and validate with a teammate if ownership is unclear. Environment setup to even run the app is ENG-05; exploration strategy is ENG-09.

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
Impact analysis before edit—tracing callers, shared helpers, and global/config state—would have revealed hidden consumers. Searching usages, reading tests around shared modules, and running a broader suite expose side effects that unit tests of the edited function miss. The failure came from changing a shared contract without mapping dependents. Misconception: “bad luck; just add more tests next time” without changing exploration habits. Decision: for shared code, require a usage search and targeted regression coverage of known callers before merge; prefer narrow, local changes when possible.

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
Dependency resolution determines and fetches the exact libraries and versions the project declares (often via lock files). A build transforms source plus those dependencies into a runnable artifact (compile, bundle, package). Undeclared or drifting dependencies make builds unrepeatable even when source is unchanged; a correct resolve with a broken build step still yields nothing runnable. Misconception: “build means compile; deps are whatever is installed.” Decision: commit lockfiles where the ecosystem supports them, and treat resolve + build as one reproducible pipeline. Environment isolation details deepen in ENG-05.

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
Compare declared versus actual inputs: toolchain and dependency versions, lock files, configuration, build commands, and OS/platform. Find what is undeclared or differs, then encode it so the next machine matches. “Works on my machine” is a missing declaration, not a personal talent—the workflow failed to capture an input. Misconception: “tell them to reinstall.” Boundary: hands-on env tooling is ENG-05; ENG-09 frames the reproducibility diagnosis in the workflow. Decision: reproduce on a clean environment, diff inputs, then update docs/lockfiles/scripts so both machines share one recipe and the failure cannot recur silently.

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
Stale docs mislead readers and erase design intent; updating documentation is part of finishing the change, not optional cleanup. Change traceability links a modification to its reason (requirement or issue), its implementation (commits/PRs), and affected docs so later engineers can reconstruct why something exists. Misconception: “code is self-documenting.” Decision: require issue links and doc touchpoints in the definition of done for non-trivial changes. Git/PR mechanics that carry those links are ENG-04; ENG-09 owns why the linkage matters in the workflow.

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
Weigh frequency, manual effort, and human error risk against the cost to build and maintain automation. Automate only after the process is understood and stable—otherwise you encode a bad process and make it harder to change. Automation needs clear failure handling, logging, and an owner who will fix it when it breaks. Misconception: “automate everything as early as possible.” Boundary: full CI/CD pipeline design and deployment platforms are outside ENG-09. Decision: automate high-frequency, error-prone, well-specified steps first; leave rare exploratory work manual until patterns stabilize and the ROI is clear.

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
Clarify requirements and acceptance criteria; break into tasks; explore affected code; implement in increments with validation; resolve dependency/build issues as they appear; update docs and traceability records; automate only stable repetitive steps. Loop back when exploration falsifies assumptions, validation fails, or requirements change—do not push forward on a broken premise. Misconception: a purely linear checklist with no feedback. Boundary: hand off Git review detail to ENG-04, tests to ENG-08, env to ENG-05, and deployment CI to other domains. Decision: stop and re-plan at each failed gate rather than accumulating debt until release.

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
