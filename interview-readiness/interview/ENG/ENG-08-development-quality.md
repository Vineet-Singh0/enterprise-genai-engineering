---
artifact_type: interview-question-set
mode: test
canonical_lessons:
  - ENG-08.01
  - ENG-08.02
  - ENG-08.03
  - ENG-08.04
  - ENG-08.05
  - ENG-08.06
  - ENG-08.07
  - ENG-08.08
  - ENG-08.09
  - ENG-08.10
  - ENG-08.README
concepts_tested:
  - Unit integration and mocking
  - Debugging logging and profiling
  - Static analysis formatting and linting
  - Performance fundamentals
---

# Interview Set — Development Quality (ENG-08)

> **Mode:** test · Canonical teaching remains in ENG-08  
> Production observability, CI/CD, and concurrency failure analysis (ENG-10) are referenced, not re-owned.

## Source Note

- **Adapted / deepened** from ENG-08 lesson interview sections.
- **New IR framing** for test-strategy trade-offs, systematic debugging, and measurement discipline.

---

## Q1 — Definition

### Question
What makes a good unit test, and what is a “unit” in unit testing?

### Expected Answer
A unit is a small piece of behavior—often a function or class—tested in isolation. A good unit test is fast, deterministic, independent of other tests, checks observable behavior rather than internals, and fails for one clear reason with a readable name.

### What the Interviewer Is Testing
Test quality criteria beyond “it passes.”

### Common Weak Answer
“A test that calls a function and checks it doesn’t crash.”

### Canonical Lesson
- ID: `ENG-08.01`
- Path: `docs/01-ENG/ENG-08-Development-Quality/01-Unit-Testing.md`

### Difficulty
`junior`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q2 — Comparison

### Question
How do unit tests and integration tests differ, and how would you balance them?

### Expected Answer
Unit tests verify isolated logic quickly; integration tests verify that real components—such as application code and a database—work together across boundaries. Use many unit tests for logic and fewer integration tests for contracts and wiring, accepting slower, heavier checks where interactions matter.

### What the Interviewer Is Testing
Test-strategy judgment.

### Common Weak Answer
“Integration tests are just bigger unit tests.”

### Canonical Lesson
- ID: `ENG-08.01` / `ENG-08.02`
- Path: `docs/01-ENG/ENG-08-Development-Quality/02-Integration-Testing.md`

### Difficulty
`mid`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q3 — Trade-off

### Question
When does mocking help, and when does it make tests worse?

### Expected Answer
Mocks isolate code from slow, nondeterministic, or hard-to-trigger dependencies and let you assert interactions. Overuse couples tests to implementation, makes refactoring painful, and lets tests pass while the real integration is broken. Prefer fakes or real components when cheap; mock at true boundaries.

### What the Interviewer Is Testing
Nuance about test doubles.

### Common Weak Answer
“Mock every dependency so tests are pure.”

### Canonical Lesson
- ID: `ENG-08.03`
- Path: `docs/01-ENG/ENG-08-Development-Quality/03-Mocking.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `adapted-curriculum`

---

## Q4 — Comparison

### Question
Distinguish a stub, a fake, and a mock.

### Expected Answer
A stub returns canned responses; a fake is a simplified working implementation (such as an in-memory store); a mock records and verifies interactions such as calls and arguments. Choose by what the test needs: state, behavior, or interaction verification.

### What the Interviewer Is Testing
Test-double precision.

### Common Weak Answer
Using the three terms interchangeably.

### Canonical Lesson
- ID: `ENG-08.03`
- Path: `docs/01-ENG/ENG-08-Development-Quality/03-Mocking.md`

### Difficulty
`junior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q5 — Debugging

### Question
Describe your process for debugging an intermittent failure you cannot reproduce on demand.

### Expected Answer
Gather evidence (logs, inputs, environment, frequency), look for correlating conditions, narrow the reproduction, form one hypothesis at a time and test it, and verify the fix addresses the root cause. If timing or shared state is suspected, escalate to ENG-10 analysis. Avoid random edits.

### What the Interviewer Is Testing
Systematic method.

### Common Weak Answer
“Add print statements everywhere and rerun until it fails.”

### Canonical Lesson
- ID: `ENG-08.04`
- Path: `docs/01-ENG/ENG-08-Development-Quality/04-Debugging.md`

### Difficulty
`senior`

### Tags
- type: `debugging`
- origin: `new-ir`

---

## Q6 — Why

### Question
Why is fixing the symptom different from fixing the root cause, and how does a regression test help?

### Expected Answer
A symptom fix hides the failure (for example, catching an error) while the underlying defect remains and resurfaces elsewhere. Establishing the root cause lets you correct the actual flaw. A regression test pins the failing scenario so it cannot silently return.

### What the Interviewer Is Testing
Root-cause thinking.

### Common Weak Answer
“If the error stops, it’s fixed.”

### Canonical Lesson
- ID: `ENG-08.04`
- Path: `docs/01-ENG/ENG-08-Development-Quality/04-Debugging.md`

### Difficulty
`mid`

### Tags
- type: `why`
- origin: `adapted-curriculum`

---

## Q7 — How

### Question
What makes application logs useful, and what should never be logged?

### Expected Answer
Useful logs have appropriate levels, timestamps, stable structure, and context such as request or correlation IDs, and they record meaningful events and errors with causes. Avoid secrets, credentials, and unnecessary personal data. Too much noise buries signal and increases cost.

### What the Interviewer Is Testing
Logging discipline and data-safety awareness.

### Common Weak Answer
“Log everything at debug level.”

### Canonical Lesson
- ID: `ENG-08.05`
- Path: `docs/01-ENG/ENG-08-Development-Quality/05-Logging.md`

### Difficulty
`mid`

### Tags
- type: `how`
- origin: `adapted-curriculum`

---

## Q8 — Scenario

### Question
An endpoint is slow. Before changing any code, what do you do?

### Expected Answer
Measure: reproduce under representative conditions, profile to find where time goes (CPU, I/O, dependencies), and identify the dominant bottleneck. Optimize that, then re-measure to confirm improvement. Guessing risks effort on parts that are not the bottleneck.

### What the Interviewer Is Testing
Measurement before optimization.

### Common Weak Answer
“Add caching” or “rewrite it in a faster language.”

### Canonical Lesson
- ID: `ENG-08.06` / `ENG-08.10`
- Path: `docs/01-ENG/ENG-08-Development-Quality/06-Profiling.md`

### Difficulty
`mid`

### Tags
- type: `scenario`
- origin: `new-ir`

---

## Q9 — Comparison

### Question
How do static analysis, linting, and formatting differ?

### Expected Answer
Formatting mechanically normalizes code layout. Linting checks code against rules and suspicious patterns. Static analysis examines code without running it, often more deeply (types, data flow, possible defects). They overlap in tooling but answer different questions.

### What the Interviewer Is Testing
Clean boundaries between code-quality tools.

### Common Weak Answer
“They all just check style.”

### Canonical Lesson
- ID: `ENG-08.07` / `ENG-08.08` / `ENG-08.09`
- Path: `docs/01-ENG/ENG-08-Development-Quality/07-Static-Analysis.md`

### Difficulty
`junior`

### Tags
- type: `comparison`
- origin: `adapted-curriculum`

---

## Q10 — Trade-off

### Question
A team’s linter reports hundreds of warnings and developers have started ignoring it. What do you do?

### Expected Answer
Triage: separate real defect-class rules from stylistic noise, fix or auto-fix what is cheap, tune or disable rules with justification, and enforce the agreed set consistently so signal is trusted. Blanket suppression or ignoring output wastes the tool’s value.

### What the Interviewer Is Testing
Pragmatic tool adoption.

### Common Weak Answer
“Turn the linter off.”

### Canonical Lesson
- ID: `ENG-08.09`
- Path: `docs/01-ENG/ENG-08-Development-Quality/09-Linting.md`

### Difficulty
`mid`

### Tags
- type: `trade-off`
- origin: `new-ir`

---

## Q11 — Definition

### Question
Distinguish latency from throughput, and explain why improving one can hurt the other.

### Expected Answer
Latency is time to complete one operation; throughput is operations completed per unit time. Batching can raise throughput while increasing per-item latency; reducing queueing for low latency may waste capacity. State which matters for the use case before optimizing.

### What the Interviewer Is Testing
Performance vocabulary and trade-offs.

### Common Weak Answer
“Both mean speed.”

### Canonical Lesson
- ID: `ENG-08.10`
- Path: `docs/01-ENG/ENG-08-Development-Quality/10-Performance-Fundamentals.md`

### Difficulty
`mid`

### Tags
- type: `definition`
- origin: `adapted-curriculum`

---

## Q12 — Failure Analysis

### Question
All tests pass and coverage is 95%, yet a bug reaches users. What does this say about test suites and coverage metrics?

### Expected Answer
Coverage shows which lines executed, not whether behavior was asserted or the right cases were chosen. Gaps include missing edge cases, weak assertions, over-mocking that hides integration failures, and untested interactions. Treat coverage as a diagnostic signal, not a quality guarantee.

### What the Interviewer Is Testing
Healthy skepticism about metrics.

### Common Weak Answer
“We need 100% coverage.”

### Canonical Lesson
- ID: `ENG-08.01` / `ENG-08.02`
- Path: `docs/01-ENG/ENG-08-Development-Quality/01-Unit-Testing.md`

### Difficulty
`senior`

### Tags
- type: `failure-analysis`
- origin: `new-ir`
