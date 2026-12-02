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
A unit is a small piece of behavior—typically a function, method, or class collaboration—tested in isolation from slow or external dependencies. A good unit test is fast, deterministic, independent of other tests’ order, asserts observable outcomes rather than private internals, and fails for one clear reason under a readable name. Trade-off: extreme isolation can miss integration bugs (covered by other test levels). Misconception: “a test that calls a function and checks it doesn’t crash.” Decision: write the test that would catch the regression you fear; if setup requires half the system, reconsider whether this belongs at unit level.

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
Unit tests verify isolated logic quickly with minimal dependencies; integration tests exercise real component boundaries—application code with a database, queue, or HTTP peer—so wiring and contracts are proven. Prefer many cheap unit tests for branching logic and fewer, slower integration tests where interactions matter. Misconception: “integration tests are just bigger unit tests.” Trade-off: too few integration tests leave contract bugs; too many make the suite slow and flaky. Decision: place each risk at the cheapest level that can catch it; keep CI feedback fast by not duplicating every unit scenario as an integration case. Full CI/CD design is out of ENG-08 ownership.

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
Mocks (and other doubles) isolate code from slow, nondeterministic, or hard-to-trigger dependencies and let you assert interactions at true boundaries. Overuse couples tests to call sequences and internals, makes refactors brittle, and lets suites pass while real integrations are broken. Prefer fakes or real components when they are cheap and stable; mock where the cost of the real dependency outweighs the risk of over-specification. Misconception: “mock every dependency so tests are pure.” Decision: mock at architectural boundaries you own; do not mock the unit under test’s close collaborators into a script of the implementation.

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
A stub returns canned responses so the unit can proceed without caring how. A fake is a simplified working implementation—such as an in-memory repository—that behaves enough like the real thing for tests. A mock records interactions and verifies calls, arguments, or ordering. Choose by need: state setup, behavioral stand-in, or interaction verification. Misconception: using the three terms interchangeably. Boundary: naming varies by framework, but the roles remain. Decision: start with the simplest double that expresses the contract; escalate to mocks only when the interaction itself is the requirement under test.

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
Gather evidence first—logs, inputs, environment, frequency, and last known-good—then look for correlating conditions and narrow reproduction. Form one hypothesis at a time, change one variable, and verify whether the failure mode matches. Confirm the fix addresses root cause, not just a symptom. If timing or shared mutable state is suspected, escalate analysis to ENG-10. Misconception: scattering prints and rerunning until something fails. Decision: instrument for observability of the suspected path before random edits; treat “cannot reproduce” as incomplete evidence, not absence of a bug. Production incident process is PROD-owned.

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
A symptom fix hides the failure—e.g., catching and swallowing an error or retrying blindly—while the underlying defect remains and resurfaces under different inputs or timing. Root-cause analysis identifies the actual broken invariant or logic and corrects it. A regression test encodes the failing scenario so the defect cannot return silently. Misconception: “if the error stops appearing, it’s fixed.” Decision: before merging a mitigation, ask what still must be true; add a test that fails without the real fix. Symptom mitigations may be temporary if labeled and paired with a follow-up root-cause task.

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
Useful logs use appropriate levels, timestamps, stable structure, and correlation/request IDs, and they record meaningful events and errors with enough cause context to act. Mechanism: without correlation and stable fields, you cannot reconstruct a single request across components. Avoid secrets, credentials, tokens, and unnecessary personal data—logs leak. Excessive debug noise buries signal and raises storage cost. Misconception: “log everything at debug.” Boundary: production observability platforms deepen outside ENG-08; here the discipline is what developers emit. Decision: log decisions and failures at boundaries; sample or omit high-volume success paths; scrub sensitive fields by default.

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
Measure first: reproduce under representative load and data, profile or time where wall-clock goes—CPU, I/O, locks, or downstream calls—and name the dominant bottleneck. Only then optimize that path and re-measure to confirm improvement. Guessing (cache everything, rewrite languages) wastes effort on non-bottlenecks and can add complexity without gain. Misconception: jumping to a fashionable optimization. Trade-off: measurement takes time up front but prevents thrashing. Decision: establish a baseline latency/throughput number, change one thing, compare. Distributed tracing in production is PROD; ENG-08 owns the measurement-before-change habit for developers.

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
Formatting mechanically normalizes layout so diffs stay about meaning. Linting applies style and smell rules—unused imports, suspicious patterns—often with auto-fixes. Static analysis examines code without executing it, often more deeply (types, data-flow, possible nulls or unreachable paths). Tools overlap in practice but answer different questions. Misconception: “they all just check style.” Decision: run a formatter universally; enable lints the team will enforce; add deeper static checks where defect classes justify noise. Wire them into the local/dev workflow; CI ownership of gates is adjacent but not ENG-08’s full domain.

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
Triage the backlog: separate defect-class rules from stylistic noise, auto-fix or batch-fix cheap items, tune or disable low-value rules with written justification, and enforce the agreed subset so output is trusted again. Mechanism: once developers learn that warnings are ignored, real defects hide in the noise. Ignoring or turning the tool off wastes signal; drowning in unowned warnings does the same. Misconception: “turn the linter off.” Decision: ratchet—fail new violations while retiring old ones—or baseline and pay down by directory. Ownership of the rule set must be explicit or noise returns.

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
Latency is the time to complete one operation; throughput is how many operations complete per unit time. Batching or deeper queues can raise throughput while increasing per-item wait; shrinking queues for low latency can under-utilize capacity and cut throughput. They are related but not synonyms for “speed.” Misconception: treating both as the same metric. Decision: state which SLO matters for the use case (interactive p99 latency vs batch jobs per hour) before optimizing, and measure both so a “win” on one does not silently regress the other. No fabricated numeric claims.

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
Line coverage shows which statements executed, not whether behavior was asserted, whether oracles were strong, or whether the right scenarios—including edge cases and integrations—were chosen. Gaps include weak asserts, over-mocking that hides broken real wiring, and untested cross-component paths. Coverage is a diagnostic signal, not a quality certificate. Misconception: “we need 100% coverage.” Decision: after a production bug, add a regression test that would have failed, then ask which suite level should own that risk—don’t just chase the coverage percentage.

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
