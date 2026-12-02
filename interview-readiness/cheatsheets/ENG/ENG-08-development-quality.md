---
artifact_type: cheatsheet
mode: compress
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
concepts_recalled:
  - Unit integration and mocking
  - Debugging logging and profiling
  - Static analysis formatting and linting
  - Performance fundamentals
---

# Cheatsheet — ENG-08 Development Quality

> **Mode:** compress · Does **not** own production observability/monitoring, CI/CD pipelines, or advanced performance engineering (PROD); concurrency failure analysis is ENG-10

## Chapter

`ENG-08` — Development Quality

## Core Definition

- **Unit test:** verifies an isolated unit of behavior, fast and deterministic.
- **Integration test:** verifies that real components work together across a boundary.
- **Mock/test double:** a stand-in (stub, fake, mock, spy) that controls a dependency during a test.
- **Debugging:** reproduce → isolate → hypothesize → verify → fix root cause.
- **Logging:** record runtime events with level, context, and structure for later diagnosis.
- **Profiling:** measure where time/resources are spent in a running program.
- **Static analysis:** inspect code without executing it (types, dataflow, suspicious patterns).
- **Formatting:** consistent layout, mechanically applied.
- **Linting:** rule-based detection of violations and suspicious patterns.
- **Performance fundamentals:** latency, throughput, bottlenecks; measure before optimizing.

## Mental Model

```text
Does it behave as expected?      → unit / integration tests (mocks control deps)
Why did it behave incorrectly?   → debugging (+ logs as evidence)
Where is time/resources spent?   → profiling → bottleneck → optimize → re-measure
Can issues be caught without running? → static analysis / linting
Is it consistent?                → formatting
Different questions, different tools — not interchangeable.
```

## Key Distinctions

| Keep separate | Why |
|---|---|
| Unit vs integration test | Isolation vs real interaction |
| Mock vs stub vs fake | Verifies interaction vs canned answers vs working lightweight impl |
| Debugging vs logging vs profiling | Cause-finding vs recording events vs measuring cost |
| Static analysis vs linting vs formatting | Deep inspection vs rule checks vs style layout |
| Latency vs throughput | Time per request vs work per unit time |
| Test passing vs correctness | Tests only check what they assert |
| ENG-08 practices vs PROD observability | Dev-time diagnosis vs production monitoring |

## Important Trade-offs

| Choice | Gains | Risks |
|---|---|---|
| Heavy mocking | Fast, isolated tests | Tests pass while real integration breaks; brittle to refactors |
| Integration tests | Realistic confidence | Slower, flakier, harder to diagnose |
| Verbose logging | Diagnosability | Noise, cost, sensitive-data leakage |
| Strict lint rules | Consistency, early catches | Friction, false positives, rule fatigue |
| Early optimization | Speed gains | Complexity with no measured benefit |

## Common Failure Modes

- Tests that assert implementation details, breaking on every refactor
- Mocking everything, so no test touches real behavior
- Flaky tests (time, order, shared state, external services) eroding trust
- Debugging by random edits instead of reproducing and isolating
- Logging secrets/PII, or logs without context (no IDs, no levels)
- Optimizing without profiling; micro-optimizing a non-bottleneck
- Linters suppressed wholesale instead of fixing or tuning rules
- Treating coverage percentage as quality

## Interview Traps

- "100% coverage means well-tested"
- "Mocks make tests better"
- "Linting and formatting are the same thing"
- "Add logging everywhere" / "print debugging is always wrong"
- "Optimize the loop" without measurement
- Drifting into production monitoring stacks or GenAI evaluation

## High-Value Interview Questions

1. How do unit and integration tests differ, and how do you split effort between them?
2. When is mocking harmful?
3. Walk through your debugging process for an intermittent failure.
4. How do you decide what to optimize?

## Canonical Lessons

| Concept | Canonical Lesson | Usage |
|---|---|---|
| Unit / integration / mocking | [`docs/01-ENG/ENG-08-Development-Quality/01-Unit-Testing.md`](../../../docs/01-ENG/ENG-08-Development-Quality/01-Unit-Testing.md) · [`02-Integration-Testing.md`](../../../docs/01-ENG/ENG-08-Development-Quality/02-Integration-Testing.md) · [`03-Mocking.md`](../../../docs/01-ENG/ENG-08-Development-Quality/03-Mocking.md) | Compressed |
| Debugging / logging / profiling | [`04-Debugging.md`](../../../docs/01-ENG/ENG-08-Development-Quality/04-Debugging.md) · [`05-Logging.md`](../../../docs/01-ENG/ENG-08-Development-Quality/05-Logging.md) · [`06-Profiling.md`](../../../docs/01-ENG/ENG-08-Development-Quality/06-Profiling.md) | Compressed |
| Static analysis / formatting / linting | [`07-Static-Analysis.md`](../../../docs/01-ENG/ENG-08-Development-Quality/07-Static-Analysis.md) · [`08-Formatting.md`](../../../docs/01-ENG/ENG-08-Development-Quality/08-Formatting.md) · [`09-Linting.md`](../../../docs/01-ENG/ENG-08-Development-Quality/09-Linting.md) | Compressed |
| Performance | [`10-Performance-Fundamentals.md`](../../../docs/01-ENG/ENG-08-Development-Quality/10-Performance-Fundamentals.md) | Compressed |
| Scope | [`docs/01-ENG/ENG-08-Development-Quality/Readme.md`](../../../docs/01-ENG/ENG-08-Development-Quality/Readme.md) | Boundaries |

## Notes

- ENG-08 owns dev-time quality practice; design for testability → ENG-03; concurrency failure analysis → ENG-10; production monitoring/CI/CD → PROD. Later domains reuse these practices without re-teaching them.
